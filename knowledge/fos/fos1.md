# Administration Guide

FortiOS 7.6.6 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/064bd6bb6b55eab60852c261e7fe017298a3eb80be3d4c5c60f33a044f8001e2.jpg)


FORTINET DOCUMENT LIBRARY 

https://docs.fortinet.com 

FORTINET VIDEO LIBRARY 

https://video.fortinet.com 

FORTINET BLOG 

https://blog.fortinet.com 

CUSTOMER SERVICE & SUPPORT 

https://support.fortinet.com 

FORTINET TRAINING & CERTIFICATION PROGRAM 

https://www.fortinet.com/training-certification 

FORTINET TRAINING INSTITUTE 

https://training.fortinet.com 

FORTIGUARD LABS 

https://www.fortiguard.com 

END USER LICENSE AGREEMENT 

https://www.fortinet.com/doc/legal/EULA.pdf 

FEEDBACK 

Email: techdoc@fortinet.com 

# TABLE OF CONTENTS

# Change Log 28

# Getting started 29

Summary of steps 29 

Setting up FortiGate for management access 31 

Logging in to FortiOS GUI 32 

Registering FortiGate 35 

Completing the FortiGate Setup wizard 42 

Configuring basic settings 43 

Configuring a firewall policy 48 

Backing up the configuration 48 

Troubleshooting your installation 49 

Using the GUI 50 

Connecting using a web browser 51 

Menus 51 

Tables 52 

Entering values 57 

GUI-based global search 59 

Loading artifacts from a CDN 61 

Accessing additional support resources 61 

Command palette 62 

Recovering missing graphical components 68 

Using the CLI 70 

Connecting to the CLI 70 

CLI basics 73 

Command syntax 79 

Subcommands 82 

Permissions 85 

Configuration and management 85 

FortiExplorer Go 86 

Migrating a configuration with FortiConverter 86 

Accessing Fortinet Developer Network 92 

Terraform: FortiOS as a provider 95 

Product registration with FortiCare 100 

FortiCare and FortiGate Cloud login 100 

FortiCare Register button 103 

Transfer a device to another FortiCloud account 105 

Deregistering a FortiGate 106 

FortiGate models 107 

Differences between models 107 

Low encryption models 108 

LEDs 108 

Proxy-related features not supported on FortiGate 2 GB RAM models 111 

GUI features not supported on FortiGate 2 GB RAM models 113 

FGR-70G/70F/70F-3G4G GPIO/DIO module 

Default SD-WAN configuration on FortiGate models with two WAN ports 116 

NEW 

FortiData 118 

Connecting FortiData to FortiGate 119 

FortiSASE-Sovereign NEW 121 

Enabling FortiSASE-Sovereign 

Disabling FortiSASE-Sovereign 123 

FortiTelemetry 123 

Configuring a FortiTelemetry Controller 125 

# Dashboards and Monitors

Using dashboards 127 

Using widgets 129 

Widgets 131 

Viewing device dashboards in the Security Fabric 133 

Creating a fabric system and license dashboard 134 

Example 134 

Dashboards 135 

Resetting the default dashboard template 136 

Status dashboard 136 

Security dashboard 140 

Network dashboard 141 

Assets & Identities 151 

WiFi dashboard 159 

Agentless VPN monitor 165 

Monitors 166 

Non-FortiView monitors 166 

FortiView monitors 166 

FortiView monitors 167 

Adding FortiView monitors 169 

Using the FortiView interface 172 

Enabling FortiView from devices 

FortiView sources 177 

FortiView Sessions 179 

FortiView Top Source and Top Destination Firewall Objects monitors 181 

Viewing top websites and sources by category 183 

Cloud application view 185 

Application risk levels 195 

Adding FortiTelemetry monitors 196 

# Network 199

Interfaces 199 

Interface settings 202 

Physical interface 226 

VLAN 227 

Aggregation and redundancy 242 

Loopback interface 252 

Software switch 253 

Hardware switch 256 

Zone 265 

Virtual wire pair 267 

Enhanced MAC VLAN 274 

VXLAN 277 

DNS 316 

Important DNS CLI commands 316 

DNS domain list 321 

FortiGate DNS server 323 

DDNS 343 

DNS latency information 348 

DNS over TLS and HTTPS 350 

Transparent conditional DNS forwarder 354 

Interfaces in non-management VDOMs as the source IP address of the DNS 

conditional forwarding server 358 

DNS session helpers 360 

DNS troubleshooting 362 

Explicit and transparent proxies 363 

Explicit web proxy 364 

FTP proxy 368 

Transparent proxy 372 

Proxy policy addresses 375 

Proxy policy security profiles 382 

Explicit proxy authentication 386 

Transparent web proxy forwarding 393 

Transparent web proxy forwarding over IPv6 397 

Upstream proxy authentication in transparent proxy mode 400 

Multiple dynamic header count 401 

Restricted SaaS access 404 

Explicit proxy and FortiGate Cloud Sandbox 413 

Proxy chaining 416 

WAN optimization SSL proxy chaining 421 

Agentless NTLM authentication for web proxy 430 

Multiple LDAP servers in Kerberos keytabs and agentless NTLM domain 

controllers 433 

Learn client IP addresses 434 

Explicit proxy authentication over HTTPS 436 

mTLS client certificate authentication 438 

CORS protocol in explicit web proxy when using session-based, cookie-

enabled, and captive portal-enabled SAML authentication 443 

Display CORS content in an explicit proxy environment 447 

HTTP connection coalescing and concurrent multiplexing for explicit proxy 449 

Secure explicit proxy 451 

Secure explicit proxy with client certificates 454 

Explicit proxy logging 456 

Configuring fast fallback for explicit proxy 467 

Forward HTTPS requests to a web server without the need for an HTTP 

CONNECT message 470 

Specifying outgoing interface and VRF for a web proxy forward server or 

isolator server 472 

Isolator servers in proxy policies 474 

IPAM 478 

IPAM introduction 479 

Advanced configurations 484 

Configuration examples 487 

Diagnostics 496 

DHCP servers and relays 497 

Default DHCP server for entry-level FortiGates 497 

Basic configuration 498 

DHCP options 502 

DHCP addressing mode on an interface 510 

VCI pattern matching for DHCP assignment 513 

DHCP shared subnet 515 

Multiple DHCP relay servers 517 

DHCP smart relay on interfaces with a secondary IP 518 

FortiGate DHCP works with DDNS to allow FQDN connectivity to leased IP addresses 521 

Static routing 521 

Routing concepts 522 

Policy routes 537 

Equal cost multi-path 542 

Dual internet connections 546 

Dynamic routing 552 

RIP 554 

OSPF 575 

BGP 593 

BFD 653 

Routing objects 664 

Multicast 675 

Multicast routing and PIM support 675 

Configuring multicast forwarding 678 

Using IPS inspection for multicast UDP traffic 685 

Including denied multicast sessions in the session table 688 

FortiExtender 689 

WAN extension mode 689 

LAN extension mode 690 

Maximum FortiExtender devices supported per mode 690 

Adding a FortiExtender 690 

LTE modems 692 

Automatic LTE connection establishment 693 

Direct IP support for LTE/4G 693 

Cellular interface support for IPv6 696 

Active SIM card switching 699 

Airplane mode and LTE/BLE 707 

Upgrade LTE modem firmware directly from FortiGuard 709 

LLDP reception 711 

Virtual routing and forwarding 714 

Implementing VRF 714 

VRF routing support 715 

Route leaking between VRFs with BGP 725 

Route leaking between multiple VRFs 728 

VRF with IPv6 739 

IBGP and EBGP support in VRF 743 

Support cross-VRF local-in and local-out traffic for local services 745 

Support specific VRF ID for local-out traffic 748 

NetFlow 755 

Verification and troubleshooting 757 

NetFlow templates 758 

NetFlow on FortiExtender and tunnel interfaces 770 

Allow multiple NetFlow collectors 774 

Netflow sampling 780 

Filter NetFlow sampling 782 

sFlow 787 

Configuring sFlow 787 

Link monitor 793 

Link monitor with route updates 794 

Enable or disable updating policy routes when link health monitor fails 795 

Add weight setting on each link health monitor server 798 

SLA link monitoring for dynamic IPsec and SSL VPN tunnels 801 

IPv6 804 

IPv6 overview 805 

IPv6 quick start 806 

Neighbor discovery proxy 809 

IPv6 address assignment 811 

NAT66, NAT46, NAT64, and DNS64 827 

DHCPv6 relay 839 

IPv6 tunneling 840 

IPv6 Simple Network Management Protocol 852 

Dynamic routing in IPv6 855 

IPv6 configuration examples 857 

FortiGate LAN extension 912 

Example CLI configuration 912 

Example GUI configuration 919 

DHCP client mode for inter-VDOM links 924 

FortiGate secure edge to FortiSASE 925 

WiFi access point with internet connectivity 929 

SCTP packets with zero checksum on the NP7 platform 937 

Industrial Connectivity 938 

Sample configuration to convert IEC 60870-5-101 serial to IEC 60870-5- 

104 TCP/IP transport 940 

Sample configuration to convert Modbus serial to Modbus TCP 941 

Diagnostics 942 

Using the packet capture tool 942 

Persistent packet captures 946 

Using the debug flow tool 949 

SD-WAN 954 

SD-WAN overview 954 

SD-WAN components and design principles 955 

SD-WAN designs and architectures 957 

SD-WAN quick start 958 

Underlay 959 

Overlay 960 

Routing 960 

Security 961 

SD-WAN 961 

Results 964 

Configuring SD-WAN in the CLI 966 

SD-WAN members and zones 969 

Topology 969 

Configuring SD-WAN member interfaces 970 

Configuring SD-WAN zones 972 

Using SD-WAN zones 974 

Specify an SD-WAN zone in static routes and SD-WAN rules 976 

Defining a preferred source IP for local-out egress interfaces on SD-WAN 

members 981 

Specify SD-WAN zones in some policies 983 

SD-WAN performance SLA 985 

Performance SLA overview 986 

Link health monitor 991 

Monitoring performance SLA 994 

Passive WAN health measurement 999 

Passive health-check measurement by internet service and application 1005 

Mean opinion score calculation and logging in performance SLA health 

checks 1009 

SD-WAN application monitor using FortiMonitor 1012 

Classifying SLA probes for traffic prioritization 1017 

SD-WAN rules 1022 

SD-WAN rules overview 1023 

Implicit rule 1031 

Strategy 1036 

SDN dynamic connector addresses in SD-WAN rules 1061 

Application steering using SD-WAN rules 1063 

DSCP tag-based traffic steering in SD-WAN 1077 

ECMP support for the longest match in SD-WAN rule matching 1084 

Override quality comparisons in SD-WAN longest match rule matching 1087 

Internet service and application control steering 1090 

Use maximize bandwidth to load balance traffic between ADVPN shortcuts1100 

Use SD-WAN rules to steer multicast traffic 1107 

Use SD-WAN rules for WAN link selection with load balancing 1128 

SD-WAN Underlay Bandwidth and Quality Monitoring service 1136 

Application performance and configuration 1136 

Speed tests 1136 

Application performance and configuration 1138 

Speed tests 1156 

Overlay 1203 

VPN 1203 

ADVPN 1209 

ADVPN 2.0 1268 

Self-healing and application protection 1308 

Routing 1338 

Routing overview 1339 

Advanced BGP settings 1346 

Local out traffic 1380 

Security 1387 

Advanced configuration 1388 

HA 1388 

SD-WAN configuration portability 1402 

SD-WAN segmentation over a single overlay 1408 

SD-WAN segmentation over a single overlay using IPv6 1425 

Copying the DSCP value from the session original direction to its reply direction 1433 

Matching BGP extended community route targets in route maps 1437 

SD-WAN multi-PoP multi-hub large scale design and failover 1443 

SD-WAN traffic shaping and QoS 1462 

Troubleshooting SD-WAN 1468 

Tracking SD-WAN sessions 1468 

Understanding SD-WAN related logs 1468 

SD-WAN related diagnose commands 1472 

Using SNMP to monitor health check 1477 

SD-WAN cloud on-ramp 1480 

Configuring the VPN overlay between the HQ FortiGate and cloud FortiGate-VM 1481 

Configuring the VPN overlay between the HQ FortiGate and AWS native VPN gateway 1486 

Configuring the VIP to access the remote servers 1490 

Configuring the SD-WAN to steer traffic between the overlays 1492 

Verifying the traffic 1496 

# Zero Trust Network Access 1504

Zero Trust Network Access introduction 1504 

ZTNA application gateway and IP/MAC based access control 1504 

ZTNA telemetry, tags, and policy enforcement 1505 

Application gateway 1505 

Basic ZTNA configuration components 1506 

Basic ZTNA configuration 1507 

Establish device identity and trust context with FortiClient EMS 1519 

SSL certificate based authentication 1528 

Full versus simple ZTNA policies 1530 

Types of security posture tags 1536 

ZTNA advanced configurations 1542 

Access control of unmanageable and unknown devices 1542 

HTTP2 connection coalescing and concurrent multiplexing for ZTNA 1548 

Fabric integration with FortiGSLB 1551 

ZTNA agentless web-based application access 1555 

ZTNA configuration examples 1565 

ZTNA HTTPS access proxy example 1566 

ZTNA HTTPS access proxy with basic authentication example 1577 

ZTNA TCP forwarding access proxy example 1585 

ZTNA TCP forwarding access proxy with FQDN example 1592 

ZTNA SSH access proxy example 1595 

ZTNA application gateway with SAML authentication example 1602 

ZTNA application gateway with SAML and MFA using FortiAuthenticator example 1607 

Secure LDAP connection from FortiAuthenticator with zero trust tunnel example 1624 

ZTNA IP MAC based access control example 1625 

ZTNA IPv6 examples 

ZTNA Zero Trust application gateway example 1639 

ZTNA SaaS application access control with Inline CASB 1640 

ZTNA application gateway with KDC to access shared drives 1647 

Custom replacement message for ZTNA virtual hosts 1653 

ZTNA single sign-on with Entra ID 1656 

ZTNA troubleshooting and debugging commands 1665 

Troubleshooting usage and output 1666 

ZTNA troubleshooting scenarios 1671 

ZTNA access control 1671 

IP/MAC based access control 1673 

Other useful CLI commands 1675 

ZTNA troubleshooting with error messages 1676 

Correlating with FortiGate ZTNA event logs 1677 

Additional Examples 1678 

Policy and Objects 1685 

Policies 1685 

Firewall policy 1686 

NGFW policy 1712 

Local-in policy 1729 

DoS policy 1745 

Telemetry policy 1753 

Access control lists 1755 

Interface policies 1756 

Source NAT 1757 

Destination NAT 1784 

Examples and policy actions 1809 

Address objects 1873 

Address Types 1873 

Address Group 1875 

Subnet 1876 

Dynamic policy — Fabric devices 1877 

IP range 1879 

FQDN addresses 1880 

Using wildcard FQDN addresses in firewall policies 1881 

Geography based addresses 1884 

IPv6 geography-based addresses 1887 

Wildcard addressing 1889 

Interface subnet 1891 

Address group 1893 

Address folders 1894 

Allow empty address groups 1896 

Address group exclusions 1896 

FSSO dynamic address subtype 1898 

ClearPass integration for dynamic address objects 1901 

FortiNAC tag dynamic address 1905 

FortiVoice tag dynamic address 1905 

MAC address-based policies 1908 

ISDB well-known MAC address list 1911 

IPv6 MAC addresses and usage in firewall policies 1912 

RSSO dynamic address subtype 1914 

ISDB record for SOCaaS 1917 

Telemetry addresses and address groups 1919 

Protocol options 1926 

Log oversized files 1926 

RPC over HTTP 1926 

Protocol port mapping 1926 

Common options 1927 

Web options 1928 

Email options 1928 

Stripping the X-Forwarded-For value in the HTTP header 1929 

Traffic shaping 1932 

Configuration methods 1933 

Traffic shaping policy 1934 

Traffic shaping policies 1935 

Traffic shaping profiles 1944 

Traffic shapers 1955 

Global traffic prioritization 1972 

DSCP matching and DSCP marking 1976 

Examples 1983 

Internet Services 2002 

Using Internet Service in a policy 2003 

Using custom Internet Service in policy 2007 

Using extension Internet Service in policy 2009 

Global IP address information database 2012 

IP reputation filtering 2014 

Internet service groups in policies 2016 

Allow creation of ISDB objects with regional information 2022 

Internet service customization 2024 

Look up IP address information from the Internet Service Database page 2025 

Internet Service Database on-demand mode 2026 

Enabling the ISDB cache in the FortiOS kernel 2029 

ISDB FQDN groups 2030 

# Security Profiles 2036

Inspection modes 2037 

Flow mode inspection (default mode) 2037 

Proxy mode inspection 2037 

Inspection mode feature comparison 2038 

Proxy-based inspection for email protocols supported on models with 2 GB RAM NEW 2042 

AI protection 2049 

Protecting GenAI access using web filter 2050 

Protecting GenAI access using application control 2052 

Protecting GenAI Access using DLP 2057 

Antivirus 2065 

Antivirus introduction 2065 

Advanced configurations 2093 

Configuration examples 2121 

Web filter 2138 

Web filter introduction 2138 

Advanced CLI configuration 2169 

Configuration examples 2189 

Video filter 2200 

Configuring a video filter profile 2200 

YouTube API key 2201 

Filtering based on FortiGuard categories 2201 

Filtering based on YouTube channel 2206 

Filtering based on title 2208 

Filtering based on description 2209 

Configuring a video filter keyword list 2211 

Replacement messages displayed in blocked videos 2213 

DNS filter 2214 

DNS filter behavior in proxy mode 2215 

FortiGuard DNS rating service 2216 

Configuring a DNS filter profile 2216 

FortiGuard category-based DNS domain filtering 2221 

Botnet C&C domain blocking 2225 

DNS safe search 2229 

Local domain filter 2231 

DNS translation 2235 

Applying DNS filter to FortiGate DNS server 2240 

DNS inspection with DoT and DoH 2241 

DNS over QUIC and DNS over HTTP3 for transparent and local-in DNS modes 2245 

Troubleshooting for DNS filter 2250 

Telemetry profile 2253 

Predefined applications 2255 

Creating telemetry profiles 2255 

Application control 2257 

Configuring an application sensor 2258 

Application matching signature priority 2259 

Basic category filters and overrides 2261 

Excluding signatures in application control profiles 2266 

Port enforcement check 2268 

Protocol enforcement 2269 

SSL-based application detection over decrypted traffic in a sandwich topology 2271 

Matching multiple parameters on application control signatures 2272 

Application signature dissector for DNP3 2275 

Domain fronting protection 2275 

Inline CASB 2277 

Inline CASB examples 2278 

Intrusion prevention 2305 

Signature-based defense 2307 

Configuring an IPS sensor 2310 

IPS configuration options 2313 

SCTP filtering capabilities 2319 

Diameter protocol inspection 2322 

IPS signature filter options 2326 

IPS with botnet C&C IP blocking 2330 

IPS signatures for the operational technology security service 2334 

IPS sensor for IEC 61850 MMS protocol 2335 

IPS Modbus TCP decoder 2337 

AI and ML-based IPS detection 2339 

Support Ethernet layer protocols in the IPS engine 2342 

File filter 2346 

Configuring a file filter profile 2348 

Supported file types 2353 

Email filter 2355 

Protocol comparison between email filter inspection modes 2356 

Configuring an email filter profile 2357 

Local-based filters 2357 

FortiGuard-based filters 2365 

Third-party-based filters 2367 

Filtering order 2368 

Protocols and actions 2370 

Configuring webmail filtering 2371 

Spam email header 2372 

VoIP solutions 2373 

General use cases 2373 

NAT46 and NAT64 for SIP ALG 2377 

SIP message inspection and filtering 2385 

SIP ALG and SIP session helper 2391 

SIP pinholes 2398 

SIP over TLS 2401 

Voice VLAN auto-assignment 2402 

Scanning MSRP traffic 2404 

ICAP 2408 

ICAP configuration example 2409 

ICAP response filtering 2411 

Secure ICAP clients 2413 

ICAP scanning with SCP and FTP 2415 

Domain name in XFF with ICAP 2417 

Selective forwarding to ICAP server 2422 

Web application firewall 2425 

Protecting a server running web applications 2425 

Data loss prevention 2427 

Protocol comparison between DLP inspection modes 2428 

Archiving 2429 

Logging and blocking files by file name 2429 

DLP techniques 2430 

Basic DLP settings 2431 

Advanced DLP configurations 2437 

DLP fingerprinting 2440 

FortiGuard DLP service 2445 

Sensitivity labels 2449 

Exact data matching 2457 

DLP examples 2465 

Virtual patching 2501 

OT and IoT device detection 2502 

Virtual patching profiles 2502 

Virtual patching signatures 

License and entitlement information 2506 

OT virtual patching basic examples 2507 

OT and IoT virtual patching on NAC policies 2513 

SSL & SSH Inspection 2516 

Configuring an SSL/SSH inspection profile 2517 

Certificate inspection 2520 

Deep inspection 2523 

Protecting an SSL server 2527 

Handling SSL offloaded traffic from an external decryption device 2527 

SSH traffic file scanning 2530 

Redirect to WAD after handshake completion 2532 

HTTP/2 support in proxy mode SSL inspection 2532 

Define multiple certificates in an SSL profile in replace mode 2534 

Disabling the FortiGuard IP address rating 2536 

Block or allow ECH TLS connections 2537 

Configuring certificate probe failure option 2547 

Custom signatures 2548 

Configuring custom signatures 2548 

Blocking applications with custom signatures 2550 

Filters for application control groups 2553 

Application groups in traffic shaping policies 2556 

Overrides 2559 

Web rating override 2559 

Using local and remote categories 2568 

Web profile override 2570 

IP ban 2574 

IP ban using the CLI 2575 

IP ban using security profiles 2576 

Configuring the persistency for a banned IP list 2579 

Profile groups 2580 

# IPsec VPN 2583

General IPsec VPN configuration 2583 

Network topologies 2584 

Phase 1 configuration 2584 

Phase 2 configuration 2609 

Post-Quantum readiness 2613 

VPN security policies 2632 

Blocking unwanted IKE negotiations and ESP packets with a local-in policy2635 

Configurable UDP port for IKE 2636 

IPsec VPN IP address assignments 2639 

Renaming IPsec tunnels 2643 

Encapsulate ESP packets within TCP headers 2645 

GUI warnings for IKE-TCP port conflicts 2652 

Site-to-site VPN 2654 

FortiGate-to-FortiGate 2655 

FortiGate-to-third-party 2699 

Remote access 2726 

FortiGate as dialup client 2727 

FortiClient as dialup client 2736 

Configure FortiClient SIA for IPsec VPN tunnels 2744 

Add FortiToken multi-factor authentication 2753 

Add LDAP user authentication 2754 

iOS device as dialup client 2756 

IKE Mode Config clients 2763 

L2TP over IPsec 2769 

Tunneled Internet browsing 2773 

Dialup IPsec VPN with certificate authentication 2779 

SAML-based authentication for FortiClient remote access VPNs 2789 

Enhancing IPsec security using EMS SN verification 2811 

IPsec split DNS 2811 

Dialup IPsec VPN using custom TCP port 2812 

IPsec DNS suffix 2823 

SSL VPN to dial-up VPN migration 2825 

SSL VPN tunnel mode to IPsec VPN migration 2825 

LDAP authentication with IKEv2 using UDP or TCP as transport 2849 

Using single or multiple user groups for user authentication 2862 

Enforcing security posture tag match before dial-up IPsec VPN 

connection 2864 

IPsec IKEv2 VPN 2FA with EAP and certificate authentication 2871 

Aggregate and redundant VPN 2876 

Manual redundant VPN configuration 2876 

OSPF with IPsec VPN for network redundancy 2879 

IPsec VPN in an HA environment 2888 

Packet distribution and redundancy for aggregate IPsec tunnels 2894 

Packet distribution for aggregate dial-up IPsec tunnels using location ID 2906 

Packet distribution for aggregate static IPsec tunnels in SD-WAN 2911 

Packet distribution for aggregate IPsec tunnels using weighted round robin 2916 

Redundant hub and spoke VPN 2917 

ADVPN 2924 

IPsec VPN wizard hub-and-spoke ADVPN support 2924 

ADVPN with BGP as the routing protocol 2928 

ADVPN with OSPF as the routing protocol 2938 

ADVPN with RIP as the routing protocol 2948 

UDP hole punching for spokes behind NAT 2958 

Fabric Overlay Orchestrator 2961 

Prerequisites 2961 

Network topology 2962 

Using the Fabric Overlay Orchestrator 2963 

SPA easy configuration key for FortiSASE 2981 

Fabric Overlay Orchestrator Topology dashboard widget for hub FortiGates 2984 

Other VPN topics 2987 

VPN and ASIC offload 2987 

Encryption algorithms 2998 

Fragmenting IP packets before IPsec encapsulation 3006 

Configure DSCP for IPsec tunnels 3006 

Defining gateway IP addresses in IPsec with mode-config and DHCP 3009 

Windows IKEv2 native VPN with user certificate 3010 

IPsec IKE load balancing based on FortiSASE account information 3024 

IPsec SA key retrieval from a KMS server using KMIP 3026 

Securely exchange serial numbers between FortiGates connected with IPsec VPN 3038 

Multiple interface monitoring for IPsec 3042 

Cross-validation for IPsec VPN 3049 

VPN IPsec troubleshooting 3051 

Understanding VPN related logs 3051 

IPsec related diagnose commands 3053 

Agentless VPN 3065 

Agentless VPN portal configurations 3067 

Quick Connection tool 3068 

RDP sessions 3069 

Agentless VPN bookmarks 3070 

Configuring bookmarks 3070 

Configuring group-based Agentless VPN bookmarks 3072 

Agentless VPN for remote users 3073 

Sample topology 3073 

Sample configuration 3073 

Customizing the RDP display size 3077 

Example 3077 

Showing the Agentless VPN web portal login page in the browser's language 3081 

Agentless VPN custom landing page 3082 

Example 3082 

Agentless VPN protocols 3087 

TLS 1.3 support 3087 

SMBv2 support 3088 

Agentless VPN security best practices 3088 

Agentless VPN settings 3089 

Authentication 3091 

Authorization 3093 

Agentless VPN authentication 3096 

Agentless VPN with LDAP user authentication 3096 

Agentless VPN with LDAP user password renew 3102 

Agentless VPN with certificate authentication 3108 

Agentless VPN with LDAP-integrated certificate authentication 3114 

Agentless VPN for remote users with MFA and user sensitivity 

Agentless VPN with FortiToken mobile push authentication 3130 

Agentless VPN with RADIUS on FortiAuthenticator 3136 

Agentless VPN with RADIUS and FortiToken mobile push on 

FortiAuthenticator 3141 

Agentless VPN with RADIUS password renew on FortiAuthenticator 3146 

Agentless VPN with RADIUS on Windows NPS 3151 

Agentless VPN with multiple RADIUS servers 3157 

Agentless VPN with local user password policy 3168 

Agentless VPN multi-realm 3174 

NAS-IP support per Agentless VPN realm 3180 

Agentless VPN with Okta as SAML IdP 3182 

Agentless VPN with Microsoft Entra SSO integration 3188 

Disable the clipboard for Agentless VPN RDP connections 3188 

Example 3188 

Post-Quantum Cryptography for Agentless VPN New 3193 

Use Case 1: FIPS-CC compliance customer 3194 

Use Case 2: Normal mode customer testing PQC 3196 

Agentless VPN troubleshooting 3197 

Debug commands 3197 

Troubleshooting common issues 3198 

# User & Authentication 3200

User definition, groups, and settings 3201 

Users 3201 

User groups 3203 

Authentication settings 3211 

Retail environment guest access 3216 

Customizing complexity options for the local user password policy 3219 

Basic authentication with cached client certificates 3223 

LDAP servers 3225 

Configuring an LDAP server 3225 

Enabling Active Directory recursive search 3229 

Configuring LDAP dial-in using a member attribute 3230 

Configuring wildcard admin accounts 3231 

Configuring least privileges for LDAP admin account authentication in Active Directory 3233 

Tracking users in each Active Directory LDAP group 3234 

Tracking rolling historical records of LDAP user logins 3237 

Configuring client certificate authentication on the LDAP server 3240 

RADIUS servers 3243 

Configuring a RADIUS server 3244 

Using multiple RADIUS servers 3247 

RADIUS AVPs and VSAs 3250 

RADIUS VSAs for captive portal redirects 3252 

Restricting RADIUS user groups to match selective users on the RADIUS server 3254 

Configuring RADIUS SSO authentication 3255 

Trigger RADIUS authentication with DNS and ICMP queries 3261 

RSA ACE (SecurID) servers 3264 

Support for Okta RADIUS attributes filter-Id and class 3268 

Sending multiple RADIUS attribute values in a single RADIUS Access-Request 3270 

Traffic shaping based on dynamic RADIUS VSAs 3271 

RADIUS Termination-Action AVP in wired and wireless scenarios 3279 

Configuring a RADSEC client 3283 

RADIUS integrated certificate authentication for Agentless VPN 3287 

SAML 3290 

Usage 3291 

Identity providers 3291 

Response and assertion signing 3291 

Example 3292 

Configuring SAML SSO 3292 

Agentless VPN with FortiAuthenticator as a SAML IdP 3297 

IPsec VPN with SAML IdP 3302 

Outbound firewall authentication with Microsoft Entra ID as a SAML IdP 3302 

SAML authentication in a proxy policy 3313 

SAML authentication in a proxy policy using SCIM 3317 

Local entries for SAML users 3326 

Per-Session SAML authentication logging and logout support for ZTNA and explicit proxy users New 3330 

TACACS+ servers 3336 

SCIM servers 3338 

Example 3341 

Bearer token authentication for SCIM servers 3345 

Example 3346 

FortiTokens 3348 

FortiToken Mobile quick start 3350 

FortiIdentity Cloud 3358 

Registering hard tokens 3358 

Managing FortiTokens 3361 

FortiToken Mobile Push 3363 

Synchronizing LDAP Active Directory users to FortiIdentity Cloud using 3365 

the two-factor filter 

Enable the FortiIdentity Cloud free trial directly from the FortiGate 3369 

FortiGuard distribution of updated Apple certificates for push notifications 3371 

Configure FTM push with dynamic IP handling in the GUI 3372 

Troubleshooting and diagnosis 3374 

PKI 3378 

Configuring a PKI user 3378 

Using the SAN field for LDAP-integrated certificate authentication 3382 

FSSO 3386 

FSSO polling connector agent installation 3389 

FSSO using Syslog as source 3392 

Managing collector agent connection failures 3395 

Configuring FSSO firewall authentication 3397 

Include usernames in logs 3403 

Install and configure FSSO Agent 3404 

Configure the FortiGate 3406 

Log, monitor, and report examples 3408 

# Wireless configuration 3412

# Switch Controller 3413

# System 3414

Basic system settings 3414 

Advanced system settings 3414 

Operating modes 3415 

Administrators 3417 

Local authentication 3418 

Remote authentication for administrators 3420 

Administrator account options 3423 

REST API administrator 3430 

SSO administrators 3432 

FortiCloud SSO 3432 

Allowing the FortiGate to override FortiCloud SSO administrator user permissions 3433 

Password policy 3438 

Public key SSH access 3443 

Separating the SSHD host key from the administration server certificate 3445 

Restricting SSH and Telnet jump host capabilities 3446 

Restricting local administrator logins through the console 3447 

Remote administrators with TACACS+ VSA attributes 3449 

Administrator profiles 3454 

super_admin profile 3454 

Creating customized profiles 3454 

Controlling CLI system permissions 3455 

Displaying execute commands for custom system permissions 3456 

Editing profiles 3457 

Deleting profiles 3457 

Firmware & Registration 3457 

About firmware installations 3459 

Firmware labels 3460 

Upgrading individual devices 3466 

Upgrading all devices 3469 

Registering devices 3473 

Enabling automatic firmware upgrades 3474 

Upgrade prompt when a critical vulnerability is detected upon login 3484 

Viewing firmware upgrade reports 3486 

Authorizing devices 3490 

Firmware upgrade notifications 3492 

Downloading a firmware image 3493 

Testing a firmware version 3493 

Installing firmware from system reboot 3495 

Restoring from a USB drive 3497 

Using controlled upgrades 3498 

Downgrading individual device firmware 3499 

Downloading the EOS support package for supported Fabric devices 3501 

How the FortiGate firmware license works 3505 

Enhanced firmware upgrade management for extension devices 3508 

Settings 3512 

Default administrator password 3513 

Changing the host name 3514 

Setting the system time 3515 

Configuring ports 3519 

Setting the idle timeout time 3520 

Setting the password policy 3521 

Changing the view settings 3521 

Setting the administrator password retries and lockout time 3522 

TLS configuration 3522 

Controlling return path with auxiliary session 3523 

Email alerts 3527 

Using configuration save mode 

Trusted platform module support 3533 

Using the default certificate for HTTPS administrative access 3536 

Configure TCP NPU session delay globally 3540 

Virtual Domains 3542 

VDOM overview 3542 

General configurations 3547 

Configuring global profiles 3556 

Backing up and restoring configurations in multi-VDOM mode 3557 

Inter-VDOM routing configuration example: Internet access 3561 

Inter-VDOM routing configuration example: Partial-mesh VDOMs 3571 

High Availability 3585 

FortiGate Clustering Protocol (FGCP) 3585 

FortiGate Session Life Support Protocol (FGSP) 3585 

VRRP 3586 

FGCP 3586 

FGSP 3698 

Standalone configuration synchronization 3758 

VRRP 3763 

Session failover 3779 

SNMP 3786 

Basic configuration 3786 

MIB files 3790 

Access control for SNMP 3791 

Important SNMP traps 3793 

SNMP traps and automation-stitch notifications for DIO module 3796 

SNMP examples 3799 

Replacement messages 3809 

Modifying replacement messages 3809 

Replacement message images 3811 

Replacement message groups 3812 

FortiGuard 3816 

License Information widget 3816 

Licenses widget 3819 

Anycast 3820 

Configuring FortiGuard updates 3822 

Using a proxy server to connect to the FortiGuard Distribution Network 3823 

Manual updates 3824 

Automatic updates 3825 

Scheduled updates 3825 

Sending malware statistics to FortiGuard 3826 

Update server location 3827 

Filtering 3828 

Online security tools 3830 

Anycast and unicast services 3830 

Using FortiManager as a local FortiGuard server 3831 

Cloud service communication statistics 3834 

IoT detection service 3835 

FortiAP query to FortiGuard IoT service to determine device details 3841 

FortiGate Cloud / FDN communication through an explicit proxy 3841 

FDS-only ISDB package in firmware images 3843 

Licensing in air-gap environments 3844 

License expiration 3845 

FortiGate GovRamp support 3847 

Disable all cloud communication 3850 

AMQP-powered subscription notifications for FortiGuard 3851 

Feature visibility 3855 

Certificates 3856 

Automatically provision a certificate 3858 

Generate a new certificate 3863 

Regenerate default certificates 3864 

Import a certificate 3865 

Generate a CSR 3867 

CA certificate 3870 

Remote certificate 3871 

Certificate revocation list 3871 

Export a certificate 3872 

Uploading certificates using an API 3873 

Procuring and importing a signed SSL certificate 3878 

Microsoft CA deep packet inspection 3880 

Administrative access using certificates 3885 

Creating certificates with XCA 3886 

Enrollment over Secure Transport for automatic certificate management 3893 

ACME External Account Binding support 3904 

Security 3908 

BIOS-level signature and file integrity checking 3908 

Real-time file system integrity checking 3912 

Running a file system check automatically 3916 

Built-in entropy source 3917 

FortiGate VM unique certificate 3918 

Closed network VM license security 3919 

Encrypt configuration files in the eCryptfs file system 3921 

FIPS-CC mode and OpenSSL FIPS provider 3921 

Enhanced administrator password security 3923 

Configuration scripts 3925 

Workspace mode 3926 

Custom languages 3928 

RAID 3929 

FortiGate encryption algorithm cipher suites 3933 

HTTPS access 3933 

SSH access 3934 

Agentless VPN 3936 

Additional features 3939 

Other Products 3941 

Conserve mode 3943 

Proxy inspection in conserve mode 3944 

Flow inspection in conserve mode 3944 

Diagnostics 3945 

Using APIs 3946 

Token-based authentication 3946 

Best Practices 3946 

Making an API call to retrieve information from the FortiGate 3947 

Configuration backups and reset 3952 

Backing up and restoring configurations from the GUI 3952 

Backing up and restoring configurations from the CLI 3955 

Configuration revision 3959 

Restore factory defaults 3961 

Secure file copy 3961 

Fortinet Support Tool for capturing incidents 3962 

Fortinet Security Fabric 3969 

Components 3969 

Security Fabric connectors 3973 

Configuring the root FortiGate and downstream FortiGates 3974 

Configuring logging and analytics 3983 

Configuring FortiClient EMS 3995 

Synchronizing FortiClient ZTNA tags 4017 

Configuring LAN edge devices 4020 

Configuring central management 4022 

Configuring sandboxing 4027 

Connecting to FortiTelemetry agents 4037 

Connecting to FortiData 4042 

Configuring supported connectors 4046 

Allowing FortiDLP Agent communication through the FortiGate 4065 

Using the Security Fabric 4065 

Dashboard widgets 4066 

Topology 4067 

Asset Identity Center page 4074 

OT asset visibility and network topology 4079 

KEV information in IoT/OT vulnerabilities 4086 

WebSocket for Security Fabric events 4090 

Deploying the Security Fabric 4091 

Deploying the Security Fabric in a multi-VDOM environment 4099 

Other Security Fabric topics 4105 

Configuring the Security Fabric with SAML 4124 

Configuring single-sign-on in the Security Fabric 4124 

CLI commands for SAML SSO 4130 

SAML SSO with pre-authorized FortiGates 4131 

Navigating between Security Fabric members with SSO 4132 

Integrating FortiAnalyzer management using SAML SSO 4134 

Integrating FortiManager management using SAML SSO 4136 

Advanced option - FortiGate SP changes 4137 

Security rating 4138 

Security Controls 4138 

Vulnerabilities 4143 

Security Fabric score 4145 

Security rating insights 4146 

Logging the security rating 4148 

Security rating visibility 4148 

Security rating tooltip controls New 4153 

Automation stitches 4155 

Creating automation stitches 4156 

Triggers 4172 

Actions 4196 

Public and private SDN connectors 4263 

Getting started with public and private SDN connectors 4265 

AliCloud SDN connector using access key 4269 

AWS SDN connector using access keys 4272 

Azure SDN connector using service principal 4277 

Cisco ACI SDN connector using a standalone connector 4280 

Import IPv6 addresses from an APIC controller 4282 

Retrieve IPv6 dynamic addresses from Cisco ACI SDN connector 4287 

ClearPass endpoint connector via FortiManager 4288 

GCP SDN connector using service account 4292 

IBM Cloud SDN connector using API keys 4294 

Kubernetes (K8s) SDN connectors 4297 

Nuage SDN connector using server credentials 4318 

Nutanix SDN connector using server credentials 4321 

OCI SDN connector using certificates 4323 

OpenStack SDN connector using node credentials 4326 

SAP SDN connector 4330 

VMware ESXi SDN connector using server credentials 4333 

VMware NSX-T Manager SDN connector using NSX-T Manager credentials 4335 

Multiple concurrent SDN connectors 4338 

Filter lookup in SDN connectors 4342 

Support for wildcard SDN connectors in filter configurations 4345 

Endpoint/Identity connectors 4347 

Fortinet single sign-on agent 4347 

Poll Active Directory server 4348 

Symantec endpoint connector 4349 

RADIUS single sign-on agent 4356 

Exchange Server connector 4360 

External feeds 4364 

External resources file format 4365 

External resource entry limit 4366 

Configuring an external feed 4367 

FortiGuard category external feed 4378 

IP address external feed 4381 

Domain name external feed 4384 

MAC address external feed 4387 

Malware hash external feed 4389 

External feed connectors per VDOM 4391 

STIX format for external feeds 4395 

Using the AusCERT malicious URL feed with an API key 4397 

Apply external feed connectors as source addresses in central SNAT 4401 

Generic connector for importing addresses 4405 

External feed update method example 4405 

Push API update method example 4408 

Troubleshooting 4412 

Viewing a summary of all connected FortiGates in a Security Fabric 4412 

Diagnosing automation stitches 4415 

Log and Report 4419 

Viewing event logs 4419 

System Events log page 4422 

Security Events log page 4427 

Reports page 4431 

FortiAnalyzer 4431 

FortiGate Cloud 4433 

Local 4433 

Log settings and targets 4434 

Global Settings 4435 

Local Logs 4436 

Threat Weight 4436 

Configuring logs in the CLI 4438 

Logging to FortiAnalyzer 4440 

FortiAnalyzer log caching 4440 

Configuring multiple FortiAnalyzers (or syslog servers) per VDOM 4443 

Configuring multiple FortiAnalyzers on a FortiGate in multi-VDOM mode 4445 

Switching to an alternate FortiAnalyzer if the main FortiAnalyzer is unavailable 4448 

Advanced and specialized logging 4452 

Logs for the execution of CLI commands 4453 

Log buffer on FortiGates with an SSD disk 4454 

Source and destination UUID logging 4456 

Configuring and debugging the free-style filter 4458 

Logging the signal-to-noise ratio and signal strength per client 4460 

RSSO information for authenticated destination users in logs 4463 

Destination user information in UTM logs 4466 

Message ID in UTM logs 4470 

Log fields for long-live sessions 4471 

Generate unique user name for anonymized logs 4473 

Configuring syslog overrides for VDOMs 4476 

Logging MAC address flapping events 4479 

Incorporating endpoint device data in the web filter UTM logs 4480 

Logging detection of duplicate IPv4 addresses 4481 

Including zone information fields in logs 4486 

Local in and local out logging 4489 

Sample logs by log type 4490 

Troubleshooting 4514 

Log-related diagnostic commands 4514 

Backing up log files or dumping log messages 4520 

SNMP OID for logs that failed to send 4522 

# WAN optimization 4526

Features 4526 

Protocol optimization 4526 

Byte caching 4526 

Compression 4526 

SSL offloading 4527 

WAN optimization and HA 4527 

Secure tunneling 4527 

Prerequisites 4527 

Disk usage 4528 

Overview 4529 

Client/server architecture 4529 

Profiles 4530 

Peers and authentication groups 4531 

Tunnels 4532 

Transparent mode 4534 

Protocol optimization 4535 

Cache service and video caching 4536 

Manual and active-passive 4537 

Monitoring performance 4538 

System and feature operation with WAN optimization 4539 

Best practices 4541 

Example topologies 4542 

In-path WAN optimization topology 4542 

Out-of-path WAN optimization topology 4542 

Topology for multiple networks 4543 

Configuration examples 4543 

Manual (peer-to-peer) WAN optimization configuration example 4545 

Active-passive WAN optimization configuration example 4549 

Secure tunneling configuration example 4554 

Testing and troubleshooting the configuration 4560 

VM 4563 

Amazon Web Services 4563 

Microsoft Azure 4563 

Google Cloud Platform 4563 

OCI 4564 

AliCloud 4564 

Private cloud 4564 

VM license 4564 

Uploading a license file 4565 

License activation and validation 4566 

VM license types 4568 

Applying a FortiFlex token 4569 

Consuming a new vCPU 4569 

CLI troubleshooting 4569 

Customizing the FortiFlex license token activation retry parameters 4572 

Permanent trial mode for FortiGate-VM 4573 

PF and VF SR-IOV driver and virtual SPU support 4577 

Using OCI IMDSv2 4579 

FIPS cipher mode for AWS, Azure, OCI, and GCP FortiGate-VMs 4582 

Cloud-init 4584 

TPM support for FortiGate-VM 4586 

Hyperscale firewall 4595 

Troubleshooting 4596 

Troubleshooting methodologies 4597 

Verify user permissions 4597 

Establish a baseline 4597 

Create a troubleshooting plan 4599 

Connectivity Fault Management 4600 

Example 4602 

Troubleshooting scenarios 4603 

System date and time settings 4605 

Checking the hardware connections 4606 

Checking FortiOS network settings 4607 

Checking CPU and memory resources 4609 

Troubleshooting high CPU usage 4612 

Checking the modem status 4616 

Running ping and traceroute 4617 

Checking the logs 4622 

Verifying routing table contents in NAT mode 4623 

Verifying the correct route is being used 4623 

Verifying the correct firewall policy is being used 4624 

Checking the bridging information in transparent mode 4624 

Checking wireless information 4626 

Performing a sniffer trace or packet capture 4627 

Debugging the packet flow 4629 

Testing a proxy operation 4634 

Displaying detail Hardware NIC information 4634 

Performing a traffic trace 4640 

Using a session table 4640 

Finding object dependencies 4648 

Diagnosing NPU-based interfaces 4649 

Identifying the XAUI link used for a specific traffic stream 4651 

Running the TAC report 4652 

Using the process monitor 4652 

Computing file hashes 4654 

Other commands 4657 

FortiGuard troubleshooting 4661 

View open and in use ports 4666 

IPS and AV engine version 4667 

print tablesize 4668 

CLI troubleshooting cheat sheet 4669 

CLI error codes 4669 

Additional resources 4669 

Fortinet Document Library 4670 

Release notes 4670 

Fortinet Video Library 4670 

Fortinet Community 4670 

Fortinet Training Institute 4670 

Fortinet Support 4671 

# Change Log

<table><tr><td>Date</td><td>Change Description</td></tr><tr><td>2026-01-28</td><td>Initial release.</td></tr><tr><td>2026-03-05</td><td>Updated Embedded SD-WAN SLA priorities in ICMP probes on page 1309 and Map SD-WAN member priorities to BGP MED attribute when spoke adverts routes using iBGP to hub on page 1321.</td></tr><tr><td>2026-03-12</td><td>Updated Proxy-related features not supported on FortiGate 2 GB RAM models on page 111.</td></tr></table>

# Getting started

FortiOS is the operating system that runs on Fortinet’s FortiGate Next-Generation Firewall (NGFW). It supports different platforms, including: 

l Physical appliances 

l Hypervisors 

l Cloud computing platforms 

FortiOS delivers security as a hybrid mesh firewall that spans a meshed topology of on-prem and cloud environments. With FortiGuard's AI-powered security services, FortiOS provides protection across the attack surface with IPS, advanced malware protection, web security, inline malware prevention, data loss prevention, and more. 

In addition, FortiOS is central to the SD-WAN solution by providing SD-WAN functionality and intelligence in a single FortiGate, a mesh of FortiGates, or integrated into a SASE environment. It is also central to the Zero Trust Network Access (ZTNA) solution by making policy decisions and applying policy enforcement based on security posture input. 

Use the following resources to get started with FortiOS: 

<table><tr><td>Task</td><td>Documentation links</td></tr><tr><td>Follow the steps to set up a new FortiGate</td><td>See Summary of steps on page 29.
If you are migrating a configuration from another vendor to FortiGate, see the Migration section of the Best Practices guide or use the FortiConverter service.</td></tr><tr><td>Learn about best practices for FortiOS</td><td>Review Basic configuration in the Best Practices guide.</td></tr><tr><td>Learn about new FortiOS features</td><td>See FortiOS New Features and FortiOS Release Notes &gt; New Features section.</td></tr><tr><td>Learn about standard practices for deploying a solution or an architecture</td><td>Go to Best Practices | 4-D Resources and review the document categories.</td></tr><tr><td>Review information about FortiOS releases, including resolved and known issues</td><td>See FortiOS Release Notes.</td></tr></table>

# Summary of steps

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/7a42fe6a1b4cebdf33c5c0ecd4f60d0fa7439730ca2e0958905abe0ab0483940.jpg)


Recent FortiGate models include a new BIOS version with a security enhancement that requires you to register your FortiGate and download the registration information to your FortiGate before you have complete access to the GUI or CLI. You must also register your FortiGate before you can upgrade its firmware. 

These steps summarize how to get your FortiGate up and running by using the GUI. For information about the Command Line Interface (CLI), see Using the CLI on page 70. 

1. Set up your FortiGate for initial management access through the GUI. See Setting up FortiGate for management access on page 31. 

# For more information

# Go to

Physical appliances, such as FortiGate 

Go to FortiGate/FortiOS Hardware Guides to view QuickStart Guides for all supported FortiGate models. 

Hypervisors, such as FortiGate-VM on ESXi, KVM, Hyper-V, and so on. 

Go to FortiGate Public Cloud or FortiGate Private Cloud and follow the deployment section of the administration guide for your hypervisor, for example, Microsoft Hyper-V Administration Guide $>$ Deployment. 

Depending on the topology and FortiGate model, internet access may not yet be configured for the FortiGate. 

2. Log in to the GUI and change your password to meet the password policy requirements. See Logging in to FortiOS GUI on page 32. 

FortiOS detects whether FortiGate has internet access to prepare for device registration to FortiCare. If no internet access is detected on recent FortiGate models, a wizard is displayed to help. See Configuring internet access for recent FortiGate models on page 34. 

3. Register the FortiGate to FortiCare: 

l For recent FortiGate models, see Registering recent FortiGate models on page 36. 

l For older FortiGate models, see Registering FortiGate models on page 39. If no internet access, FortiGate cannot be registered until later in the setup. 

4. Complete the FortiGate Setup wizard. See Completing the FortiGate Setup wizard on page 42. 

5. Complete the basic configuration steps for FortiOS if needed. After this step, all FortiGate models should have internet access. See Configuring basic settings on page 43. 

6. Configure a policy for the FortiGate to give clients behind FortiGate access to the internet. See Configuring a firewall policy on page 48. 

7. Back up the configuration. See Backing up the configuration on page 48. 

8. If necessary, troubleshoot the installation. See Troubleshooting your installation on page 49. 

After completing the Getting started section, next steps can include: 

l Getting familiar with the FortiOS GUI and CLI: 

l See Using the GUI on page 50. 

l See Using the CLI on page 70. 

l Configuring FortiOS features. The following table lists a few of the features available with FortiOS. Many additional features are available: 

# For

# Go to

Security profiles 

See antivirus, IPS, web filter, and application control. 

VPN 

See IPsec VPN on page 2583. 

Fortinet Security Fabric 

See Fortinet Security Fabric on page 3969. 

User & Authentication 

See User & Authentication on page 3200. 

<table><tr><td>For</td><td>Go to</td></tr><tr><td>Software-defined wide area network (SD-WAN)</td><td>See SD-WAN on page 954.</td></tr><tr><td>Zero Trust Network Access (ZTNA)</td><td>See Zero Trust Network Access on page 1504.</td></tr></table>

# Setting up FortiGate for management access

After you receive your FortiGate, open the box, connect the cables for management and internet access, and use a management computer to access the FortiOS GUI. 

For information about setting up FortiGate on hypervisors, such as FortiGate-VM on ESXi, KVM, Hyper-V, and so on, go to FortiGate Public Cloud or FortiGate Private Cloud and follow the deployment section of the administration guide for your hypervisor and cloud computing platform, for example, Microsoft Hyper-V Administration Guide $>$ Deployment. 

# To set up FortiGate for initial management access:

1. Unpack the FortiGate box, and locate the following items: 

l FortiGate device 

l Power cable 

l Ethernet cable 

You will also need to provide the following items: 

l Second Ethernet cable. Only one Ethernet cable is provided to connect the FortiGate to a management computer. Locate a second Ethernet cable to connect the FortiGate to a port for internet access. 

l Management computer to access the FortiOS GUI 

2. Use the power cable to connect the FortiGate to a power source. 

3. Use one Ethernet cable to connect the management port on the FortiGate to a management computer. The default interface used for management differs from model to model. On most units with a single dedicated management port, the port is named MGMT. On units with multiple management ports, the names MGMT1 and MGMT2 are used. On units without dedicated management ports, port1 is used for initial management access, and the port can be part of a virtual switch group. 

The following example is for a FortiGate 80F, which uses port1 for initial management access. For information about your FortiGate hardware model, go to FortiGate/FortiOS Hardware Guides. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/ca635b4772671728330f271577b0a3e3806779c40bf9712ef5dd2d07532de5b3.jpg)


4. Use a second Ethernet cable to connect the WAN on the FortiGate to an upstream router, switch, or modem with access to the internet. 

On some FortiGate models, dedicated WAN interface(s) labeled WAN1, WAN2, and so on are available. If no dedicated WAN interfaces are present, select an interface of your choice for the WAN connection. 

Internet access is available when the FortiGate model has addressing mode set to DHCP by default on the WAN interface, and the WAN interface is connected to a network with a DHCP server assigning the correct IP and gateway for internet access. If these conditions are not met, then internet access is not available after connecting your WAN interface. 

l For recent FortiGate models, a setup wizard is displayed after you log in to FortiOS to help configure internet access. See Configuring internet access for recent FortiGate models on page 34. 

l For older FortiGate models, see Configuring basic settings on page 43 to configure internet access. 

5. On the management computer, assign an address in the 192.168.1.0/24 network. 

6. Log in to the FortiOS GUI. See Logging in to FortiOS GUI on page 32 for next steps. 

# Logging in to FortiOS GUI

You can log in to the FortiOS GUI after completing FortiGate management access setup. See Setting up FortiGate for management access on page 31 for details. 

# To log in to FortiOS GUI:

1. In a web browser, go to https://192.168.1.99. 

By default, the management interface or the internal interface is configured to allow HTTPS access with the IP address 192.168.1.99. 

The login page is displayed in your browser. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/c21e2f663eb38c721bb36e6030c1fa0a194f2c4c4db1a87321bb1653c121edf3.jpg)


2. Log in: 

l In the Username field, enter admin. 

l leave the Password field blank. 

l Click Login. 

The Change Password dialog box is displayed. 

Starting in FortiOS 7.6.5, the password policy is enabled and enforced. You must change the admin password to meet the policy requirements. See also Password policy on page 3438. 

# Change Password

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/b3bd50d632fd24a79ef1434532505a4f7f7981731fc184c4e05dd740a1272b36.jpg)


Password must conform to the following rules: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/8ade59dafce44b26ee95fc89b9c9692bbf748e1162635b204f32911c79ccf1df.jpg)


Upper case letters 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/c2bdce2b61be2946d9023c340f4513ac224ed276e23f384a0c286692a4ab9840.jpg)


Lower case letters 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/ed7765f7e181b08d1b2a2a85a29e7aa90ffe1785fd375209c75295c12956506c.jpg)


Special characters 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/5b97db0ecd260a95ad7d0c131d321dc72a64df54096b2096da19eb2720b99272.jpg)


Numbers (0-9) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/bb48e898309ad97741f9e35be8fd1d8d9131d178f2d8f3feb68911cb9df47db2.jpg)


Minimum length 

Old password 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/2b89bcd2fbc9d1289cd990f470d813a4c540d1fcc0632ba7df0051804819a9e9.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/f51712e2bae66ae4107f616b46ca1bfe8314836c20b1bc64bbfa53f5174a02ff.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/f0f422b92a108f5a0eb4133cf9fb56c81393fa9012f013325f606cbd1e11080b.jpg)


# OK

Logout 

3. Change the password and click OK. The login page is displayed again. 

4. Log in again: 

l In the Username field, enter admin. 

l In the Password field, enter your new password. 

l Click Login. 

After you log in, FortiOS checks for an internet connection, and next steps depend on your FortiGate model: 

l For recent FortiGate models, the Detecting internet access for device registration dialog box is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/52e673a2c799ded6603d8d6d0e63516130ab13fe94754552b7a68d5831f4f3bc.jpg)


When FortiOS detects internet access, the wizard moves automatically to the next step, and you proceed to device registration. See Registering recent FortiGate models on page 36. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/ebd960f1846c2861e471192165122ddb0027b6afbf3c07d187d916d396bb1606.jpg)


When FortiOS does not detect internet access, it remains on the Detecting internet access for device registration dialog box, and you can use it to: 

l Configure internet access. See Configuring internet access for recent FortiGate models on page 34. 

l Upload an off-network license file to an air-gapped FortiGate. See Registering recent FortiGate models in an air-gapped environment on page 37. 

l For older FortiGate models, the FortiGate Setup wizard is displayed: 

l When internet access is detected, the FortiGate Setup wizard starts on the Register with FortiCare step. See Registering FortiGate models on page 39 for next steps. 

l When no internet access is detected, the FortiGate Setup wizard starts on the Migrate Config with FortiConverter step. See Completing the FortiGate Setup wizard on page 42 for next steps. 

# FortiGate Setup

$\textcircled{ i}$ Perform the following steps to complete the setup of this FortiGate. 

· Register with FortiCare 

·Migrate Config with FortiConverter 

· Automatic Patch Upgrades 

· Dashboard Setup 

# Begin

# Configuring internet access for recent FortiGate models

This section applies to FortiGate models with the latest BIOS version. For older FortiGate models, skip this step and go to Registering FortiGate on page 35. 

The Detecting internet access for device registration dialog box helps you configure internet access for the FortiGate to prepare for device registration to FortiCare. 

# To configure internet access:

1. While the Detecting internet access for device registration dialog box is displayed, use an Ethernet cable to connect the WAN port on the FortiGate to an upstream router, switch, or modem with access to the internet. 

If you have already connected an Ethernet cable, unplug the cable, and plug it in again. 

Internet access is available when the FortiGate model has addressing mode set to DHCP by default on the WAN interface, and the WAN interface is connected to a network with a DHCP server assigning the correct IP and gateway for internet access. 

2. If FortiGate does not connect to the internet, configure the interface IP address and gateway using the GUI or CLI: 

l For the GUI: 

i. Select Configure static IP. The Configure static IP dialog box is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/8c2168255e36e71f68c128f0091f80064855499479fb26ea2d3495114a87e90d.jpg)


ii. Configure the options, and click OK. 

l For the CLI, select CLI setup to configure the interface IP address and gateway: 

```txt
config system interface  
edit <interface>  
set mode static  
set ip <address> <netmask>  
next  
end  
config router static  
edit 0  
set gateway <gateway IP>  
set device <interface>  
next  
end 
```

When FortiGate connects to the internet, the GUI displays the following page: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/e3da36b9a8870a51886eddc1216f9af84684e645c22a45d69ea57544feca248d.jpg)


Your next step is to register the FortiGate to FortiCare. Go to Registering recent FortiGate models on page 36. 

# Registering FortiGate

The FortiGate, and then its service contract, must be registered to have full access to Fortinet Customer Service and Support, and FortiGuard services. The FortiGate can be registered in either the FortiGate GUI or the FortiCloud support portal. The service contract can be registered from the FortiCloud support portal. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/82ccf478051ea4b1a9cccf39eab3ae121ac7bc48b12cd2cc2498ebbe3055ca3f.jpg)


The service contract number is needed to complete registrations on the FortiCloud support portal. You can find this 12-digit number in the email that contains your service registration document (sent from do-not-reply-contract@fortinet.com) in the service entitlement summary. 

Recent FortiGate models include a new BIOS version with a security enhancement that requires you to register your FortiGate and download the registration information to your FortiGate before you have complete access to the GUI or CLI. You must also register your FortiGate before you can upgrade its firmware. 

Although it is recommended to register all FortiGate models to FortiCare, it is not required for older FortiGate models without the latest BIOS version. 

This topic contains the following sections: 

l Registering recent FortiGate models on page 36 

l Registering recent FortiGate models in an air-gapped environment on page 37 

l Registering FortiGate models on page 39 

l Registering on the FortiCloud support portal on page 40 

l Bypassing FortiCare registration on page 40 

# Registering recent FortiGate models

For recent FortiGate models with the new BIOS version, FortiCare registration is required after new GUI login. When logging in to the FortiOS GUI for the first time on a new FortiGate installation, you are directed to the FortiCare registration dialog box to register your device with FortiCare. You must register the FortiGate to FortiCare before you can access the GUI for further device configuration. 

For the list of affected devices, see Registration before device configuration FAQ. 

Until the device is registered with FortiCare, the FortiOS CLI is read-only, except for the following commands: 

l config firewall 

l config ftp-proxy 

l config router 

l config system 

l config web-proxy 

Only a subset of settings related to network configurations are supported. 

# To register recent FortiGate models with FortiCare:

1. Log in to the FortiOS GUI. The Register with FortiCare dialog box is displayed: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/0ffbb5d597bcef1589f6edceca472340413c85a84fcb4403b5e95514847db03a.jpg)


2. With FortiCloud set to Login, complete the fields, and click OK to register with FortiCare. If you do not want to register the device now, click Log Out, and register the device another time. However, you will be unable to access the GUI for further device configuration. The FortiGate Setup wizard is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/9f10d3ba45b0c69b807e57d2bbdc2c3a8852f55ec2d681613aba5dd145de4213.jpg)


3. Click Begin to continue. See Completing the FortiGate Setup wizard on page 42. 

# Registering recent FortiGate models in an air-gapped environment

This section applies to FortiGate models with the latest BIOS version. 

The FortiGate setup wizard can be used to manually upload a previously downloaded license file, allowing successful registration even when the device is unable to reach FortiCare. On FortiCare, register the FortiGate, download the license file, and use the wizard to upload the offline license file to the off-network 

FortiGate. As long as the FortiGate serial number in the license file matches the serial number of the offnetwork FortiGate, the device is considered registered. This is particularly useful for air-gapped environments where the lack of internet connectivity is by design. 

# To register an off-network FortiGate to FortiCare:

1. Go to FortiCare, log in, and register the FortiGate using the Asset Management portal. See Registering assets. 

2. From FortiCare, download the license file. See Viewing licenses and keys. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/627fbe8f4cf97ba586358a00dc777a63d15a5ce2ef7caf10889cf4a7f077491c.jpg)


3. On the off-network FortiGate, log in to FortiOS and select Upload off-network license file. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/54568e0e286fad44c42543b572bebdac8ecb201afd6aa37ad788f80139fa4f17.jpg)


4. Upload the off-network license file and click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/4109c145ed0cd511a779a465e8e2894d9b64c508703b9019c8d1ac319920bd21.jpg)


Once the upload is completed and the serial number in the license file matches the serial number of the FortiGate, the following screen is displayed: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/d74b98f82dc18550312ba5c4cd9a53a7c30066a42db0a6cdcaba685590f38b07.jpg)


5. Click OK to continue to proceed to the FortiGate Setup wizard. See Completing the FortiGate Setup wizard on page 42. 

# Registering FortiGate models

This section applies to older FortiGate models without the latest BIOS version. 

For FortiGate models connected to the internet, you have the option of registering the device with FortiCare using the Setup wizard. 

# To register FortiGate models in the GUI:

1. Connect to the FortiGate GUI. The FortiGate Setup wizard appears. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/e3f98ebd74d8377d87d001587f2a4f5d7e0ca341e99948705e39481ed81f0a64.jpg)


2. Click Begin. The Register with FortiCare step is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/1be1e75d45fdf2b2d8ffe8e674f98ebd515819e90530df85f2dc2886d86daa46.jpg)


3. Register the FortiGate to FortiCare, and click OK. The next step in the wizard is displayed. 

Complete the wizard, or click Later to complete the wizard later. See Completing the FortiGate Setup wizard on page 42 for details. 

4. Go to System $>$ FortiGuard and click Activate subscription. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/d92cc79cbdc7a5db0d76b2cc88e5375430d38001595402f0b89f6b1d6e852949.jpg)


In the CLI use exec fortiguard-log certificate-activation <code>. 

5. Enter the contract registration code from your service registration document. 

6. Click OK. 

# Registering on the FortiCloud support portal

# To register the FortiGate on the FortiCloud support portal:

FortiGates can be registered with the Register More button in the Products views. For details, see Registering assets in the FortiCloud Account Services Asset Management guide. 

# Bypassing FortiCare registration

By default, FortiGates with new BIOS are set to FortiCare registration level 2 in the BIOS, and you must register the device to FortiCare before you can access the GUI. However, you can use the BIOS menu to manually set the FortiCare registration level to 1, and then you can bypass FortiCare registration in the GUI. 

# To change the FortiCare registration level:

1. Using the console cable, connect the FortiGate unit’s console port to the serial communications (COM) port on your management computer. See Connecting to the CLI on page 70. 

2. Hard reboot the FortiGate. 

3. Press a key to interrupt the boot process when prompted: 

```txt
Boot up, boot device capacity: 28626MB. Press any key to display configuration menu... 
```

4. Enter I to access System configuration and information. 

```txt
[C]: Configure TFTP parameters.  
[R]: Review TFTP parameters.  
[T]: Initiate TFTP firmware transfer.  
[F]: Format boot device.  
[B]: Boot with backup firmware and set as default.  
[I]: System configuration and information.  
[Q]: Quit menu and continue to boot.  
[H]: Display this list of options. 
```

5. Enter C to access Set FortiCare registration. 

```txt
Enter C,R,T,F,B,I,Q,or H:  
[S]: Set serial port baudrate (will take effect on next boot).  
[R]: Set restricted mode.  
[T]: Set menu timeout.  
[U]: Set security level.  
[C]: Set FortiCare registration.  
[I]: Display system information.  
[E]: Reset system configuration.  
[M]: Display SPD information.  
[Q]: Quit menu and continue to boot.  
[H]: Display this list of options. 
```

6. Enter 1 to set Not Enforce. 

```csv
Enter S,R,T,U,C,I,E,M,Q,or H:  
[1]: Not Enforce  
[2]: Enforce  
Enter FortiCare registration setting [2]: 1 
```

# To bypass FortiCare registration in the GUI after setting FortiCare registration Level to 1 in the BIOS:

1. Ensure the FortiGate has the correct networking configuration to reach the internet, such as receiving IP and gateway addresses from DHCP. See Configuring basic settings on page 43. 

2. Log in to the FortiOS GUI. The Register with FortiCare dialog box is displayed: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/defe9f098b3e9961de7eeb370852ab7f1e8d44bdf660ce933640d6ceabc0b32b.jpg)


3. Click Later to proceed without registering the FortiGate to FortiCare. The FortiGate Setup wizard is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/c834ffe93f21586836275f03bfee647d371d65471e3bfb227af5c695b2a5f86a.jpg)


4. Click Begin to continue. See also Completing the FortiGate Setup wizard on page 42. 

# Completing the FortiGate Setup wizard

After logging in to FortiOS, meeting the password policy requirements, and registering the FortiGate to FortiCare (on some FortiGate models this is required), the FortiGate Setup wizard displays. 

After the FortiGate Setup wizard, a FortiOS video is displayed to help you get familiar with the product. 

# To complete the FortiGate Setup wizard:

1. Connect to the FortiGate GUI. The FortiGate Setup wizard appears and includes some or all of the following: 

a. Register with FortiCare 

b. Migrate Config with FortiConverter 

c. Automatic Patch Upgrades 

d. Dashboard Setup 

e. Change Your Password 

Completed steps are grayed out. For example, the Register with FortiCare step and Change your Password steps are grayed out when complete. Starting in FortiOS 7.6.5, the password policy is enabled and enforced after first login, and your password must meet the policy requirements. See Password policy on page 3438 for more information. 

# FortiGate Setup

$\textcircled{ i}$ Perform the following steps to complete the setup of this FortiGate. 

· Migrate Config with FortiConverter 

· Automatic Patch Upgrades 

· Dashboard Setup 

# Begin

2. Click Begin to start the FortiGate Setup wizard. 

3. If applicable, register the FortiGate to FortiCare, and click OK. See Registering FortiGate on page 35. Click Later to skip this step and proceed to the next step. 

The Migrate Config with FortiConverter page is displayed. 

4. Click Convert to migrate a configuration from another device to FortiGate using FortiConverter. 

Click Later to skip this step and proceed to the next step. 

Enable Don't show again to disable this option. 

The Automatic Patch Upgrades page is displayed. 

5. Decide whether to enable automatic patch upgrades, and click OK. 

The Dashboard Setup page is displayed. 

6. Choose what dashboards to display by default in FortiOS, and click OK. 

The FortiGate Setup is complete, and the FortiOS GUI is displayed. 

7. A FortiOS 7.6 What's new video is presented. Watch the video, and then click OK to proceed. 

# Configuring basic settings

Complete the following basic settings on the FortiGate to get the device up and running, if not completed already: 

1. Plan interface usage for MGMT, WAN, and LAN access, and configure the interfaces. See Planning and configuring the MGMT, WAN, and LAN interfaces on page 44. 

Starting in FortiOS 7.6.5, some FortiGate models with two WAN interfaces have a default SD-WAN configuration. See Default SD-WAN configuration on FortiGate models with two WAN ports NEW on page 116 for more information. 

2. Configure the default route. See Configuring the default route on page 46. 

3. Configure the hostname if not done when completing the FortiGate Setup wizard. See Configuring the hostname on page 47. 

4. Ensure internet and FortiGuard connectivity. See Ensuring internet and FortiGuard connectivity on page 47. 

5. Use the default certificate for HTTPs administrative access. See Using the default certificate for HTTPS administrative access on page 47. 

After configuring the basic settings, the FortiGate can access the internet and communicate with FortiGuard. Next, you can register the FortiGate with Fortinet. See Registering FortiGate on page 35. Firewall policies are also ready to be configured using the WAN and LAN interfaces. 

# Planning and configuring the MGMT, WAN, and LAN interfaces

On a typical deployment where the FortiGate NGFW is configured as an edge firewall, the administrator typically sets up access control between the LAN and WAN interface, and permanent management access either through in-band management or out-of-band management. The following sections outline steps to plan and configure your management, WAN, and LAN interfaces 

# Management access

So far the new FortiGate setup has been completed over a management interface, which is either a dedicated MGMT port named MGMT or MGMT1 or a port on the internal switch interface. 

What interface to use for FortiGate management can depend on the FortiGate model. Some FortiGate models have a dedicated MGMT interface and some do not: 

l Mid-size and high-end FortiGate models typically have a dedicated MGMT interface, and you can use the MGMT interface for FortiGate management. There is also a separate management network for accessing the FortiGate and other devices on the network. This is called out-of-band management. 

l Desktop FortiGate models typically do not have a dedicated MGMT interface. In this case, you might be using the Internal or LAN interface for FortiGate management. There is no dedicated management network, and the management traffic is shared with internal traffic. This is called in-band management. 

Following is a summary of what FortiGate models typically support in-band and out-of-band management: 

<table><tr><td>FortiGate model</td><td>MGMT interface</td><td>In-band management</td><td>Out-of-band management</td></tr><tr><td>Desktop models</td><td>No</td><td>Recommended</td><td>Not supported*</td></tr><tr><td>Mid-size models</td><td>Yes</td><td>Supported</td><td>Recommended</td></tr><tr><td>High-end models</td><td>Yes</td><td>Supported</td><td>Recommended</td></tr></table>


*Although natively the FortiGate does not support out-of-band management, you can pick an unused interface and configure it as a dedicated interface for out-of-band management. 


# WAN interface

Similar to the management interface, some models have an interface labelled WAN, WAN1, or WAN2, and other models do not. On models with dedicated WAN interface(s), the interfaces are also configured as DHCP clients. Therefore, if a DHCP server is present in the WAN network that points to the correct internet gateway, then internet access is available without further configuration. 

On models without dedicated WAN interfaces, or in situations where you choose to configure the WAN interface statically, select an interface for WAN access. Connect the interface to your upstream router, L3 switch, or modem. Then use the following steps to configure your WAN interface. 

Starting in FortiOS 7.6.5, some FortiGate models with two WAN interfaces have a default SD-WAN configuration. See Default SD-WAN configuration on FortiGate models with two WAN ports NEW on page 116 for more information. 

# To configure a WAN interface in the GUI:

1. Go to Network $>$ Interfaces. Select an interface and click Edit. 

2. (Optional) Enter an Alias, such as WAN. 

3. In the Address section, enter the IP/Netmask. 

4. In Administrative Access section, select the access options as needed. For a WAN interface, it is recommended to only allow PING. 

5. Click OK. 

# To configure a WAN interface in the CLI:

```batch
config system interface edit "port2" set ip 203.0.113.99 255.255.255.0 set allowaccess ping set alias "WAN" next end 
```

# LAN interface

On desktop and some mid-range models, a set of ports are grouped together by default in virtual switch mode for LAN access. The virtual switch interface may be called internal or lan, and it helps facilitate connecting endpoints directly to the FortiGate on the same L2 switching network. 

Endpoints connected this way will also share the same access control configured for the internal or lan interface. 

On models that lack a default LAN interface, or when you choose to configure a LAN interface manually, select an interface for LAN access. Connect this interface to an internal switch that connects to your LAN network. Then use the following steps to configure your LAN interface. 

# To configure a LAN interface in the GUI:

1. Go to Network $>$ Interfaces. Select an interface and click Edit. 

2. (Optional) Enter an Alias, such as LAN. 

3. In the Address section, enter the IP/Netmask. 

4. In Administrative Access section, select the access options as needed, such as PING. For in-band management, you may also want to allow administrative access for HTTPS and SSH. 

5. Optionally, enable DHCP Server and configure as needed. 

6. Click OK. 


To configure a LAN interface in the CLI:


```txt
config system interface
edit "port1"
set ip 192.168.10.99 255.255.255.0
set allowaccess ping https ssh
set alias "LAN"
next
end
config system dhcp server
edit 1
set dns-service default
set default-gateway 192.168.10.99
set netmask 255.255.255.0
set interface "port1"
config ip-range
edit 1
set start-ip 192.168.10.2
set end-ip 192.168.10.254
next
end
next
end 
```

# Configuring the default route

Setting the default route enables the FortiGate to route traffic through this interface and default gateway when no specific routes are found for a particular destination. The gateway address should be your upstream router or L3 switch that the FortiGate is connected to. Set the interface to be the WAN interface that the gateway is connected to. 

If the WAN interface uses DHCP for address assignment, the default route may already be learned from the DHCP server, and this step is not needed. 

# To configure the default route in the GUI:

1. Go to Network > Static Routes and click Create New. 

2. Leave the destination subnet as 0.0.0.0/0.0.0.0. This is known as a default route, since it would match any IPv4 address. 

3. Enter the Gateway Address. 

4. Select an Interface. 

5. Click OK. 


To configure the default route in the CLI:


```txt
config router static edit 0 set gateway 203.0.113.1 set device port2 
```

```txt
next end 
```

# Configuring the hostname

Setting the FortiGate’s hostname assists with identifying the device, and it is especially useful when managing multiple FortiGates. Choose a meaningful hostname as it is used in the CLI console, SNMP system name, device name for FortiGate Cloud, and to identify a member of an HA cluster. 

# To configure the hostname in the GUI:

1. Go to System $>$ Settings. 

2. Enter a name in the Host name field. 

3. Click Apply. 

# To configure the hostname in the CLI:

```txt
config system global set hostname 200F_YVR end 
```

# Ensuring internet and FortiGuard connectivity

This step is not necessary for the configuration; however, it is necessary in order to keep your FortiGate up to date against the latest threats. Updates are provided to FortiGates that are registered and make a request to the FortiGuard network to verify if there are any more recent definitions. 

Use execute ping <domain.tld> to ensure the DNS resolution is able to resolve the following FortiGuard servers: 

l fds1.fortinet.com 

l service.fortiguard.net 

l update.fortiguard.net 

You also need to ensure the necessary ports are permitted outbound in the event your FortiGate is behind a filtering device. Refer to the Ports and Protocols document for more information. 

# Using the default certificate for HTTPS administrative access

By default, the FortiGate uses the Fortinet_GUI_Server certificate for HTTPS administrative access. Administrators should download the CA certificate and install it on their PC to avoid warnings in their browser. See Using the default certificate for HTTPS administrative access on page 3536 for more information. 

# Configuring a firewall policy

When devices are behind FortiGate, you must configure a firewall policy on FortiGate to grant the devices access to the internet. In other words, a firewall policy must be in place for any traffic that passes through a FortiGate. 

# To create a firewall policy in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Click Create New. The New Policy pane is displayed. 

3. Enter a Name and configure the following necessary settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>Incoming Interface</td><td>LAN (port1)</td></tr><tr><td>Outgoing Interface</td><td>WAN (port2)</td></tr><tr><td>Source</td><td>Source IPv4 address name and address group names</td></tr><tr><td>Destination</td><td>Destination IPv4 address name and address group names</td></tr><tr><td>Service</td><td>All</td></tr></table>

# 4. Click Save.

# Backing up the configuration

Once you successfully configure the FortiGate, it is extremely important that you back up the configuration. In some cases, you may need to reset the FortiGate to factory defaults or perform a TFTP upload of the firmware, which will erase the existing configuration. In these instances, the configuration on the device must be recreated, unless a backup can be used to restore it. 

You can back up the configuration in FortiOS or YAML format. You have the option to save the configuration file in FortiOS format to various locations including the local PC and USB key. 

# To back up the configuration in FortiOS format using the GUI:

1. Click on the user name in the upper right-hand corner of the screen and select Configuration $>$ Backup. 

2. Direct the backup to your Local PC or to a USB Disk. 

The USB Disk option will not be available if no USB drive is inserted in the USB port. You can also backup to the FortiManager using the CLI. 

3. If VDOMs are enabled, indicate whether the scope of the backup is the entire FortiGate configuration (Global) or only a specific VDOM configuration (VDOM). 

If backing up a VDOM configuration, select the VDOM name from the list. 

4. Enable Encryption. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/b4f8aa3e8b55f044fbba597eae7f40924f9a419658c96a735266135c201c491d.jpg)


This is recommended to secure your backup configurations and prevent unauthorized parties from reloading your configuration. 

5. Enter a password, and enter it again to confirm it. This password will be required to restore the configuration. 

6. Click OK. 

7. When prompted, select a location on the PC or USB disk to save the configuration file. The configuration file will have a .conf extension. 

# To back up the configuration in YAML format using the GUI:

1. Click on the user name in the upper right-hand corner of the screen and select Configuration $>$ Backup. 

2. Direct the backup to your Local PC or to a USB Disk. 

3. Select YAML for the File format. 

4. Click OK. 

# Troubleshooting your installation

If your FortiGate does not function as desired after installation, try the following troubleshooting tips: 

# 1. Check for equipment issues

Verify that all network equipment is powered on and operating as expected. Refer to the QuickStart Guide for information about connecting your FortiGate to the network. 

# 2. Check the physical network connections

Check the cables used for all physical connections to ensure that they are fully connected and do not appear damaged, and make sure that each cable connects to the correct device and the correct Ethernet port on that device. 

# 3. Verify that you can connect to the internal IP address of the FortiGate

Connect to the GUI from the FortiGate’s internal interface by browsing to its IP address. From the PC, try to ping the internal interface IP address; for example, ping 192.168.1.99. If you cannot connect to the internal interface, verify the IP configuration of the PC. If you can ping the interface but can't connect to the GUI, check the settings for administrative access on that interface. Alternatively, use SSH to connect to the CLI, and then confirm that HTTPS has been enabled for Administrative Access on the interface. 

# 4. Check the FortiGate interface configurations

Check the configuration of the FortiGate interface connected to the internal network (under Network > Interfaces) and check that Addressing mode is set to the correct mode. 

# 5. Verify the security policy configuration

Go to Policy & Objects $>$ Firewall Policy and verify that the internal interface to Internet-facing interface security policy has been added and is located near the top of the policy list. Check the Active Sessions column to ensure that traffic has been processed (if this column does not appear, right-click on the table header and select Active Sessions). If you are using NAT mode, check the configuration of the policy to make sure that NAT is enabled and that Use Outgoing Interface Address is selected. 

# 6. Verify the static routing configuration

Go to Network $>$ Static Routes and verify that the default route is correct. Go to Monitor $>$ Routing Monitor and verify that the default route appears in the list as a static route. Along with the default route, you should see two routes shown as Connected, one for each connected FortiGate interface. 

# 7. Verify that you can connect to the Internet-facing interface’s IP address

Ping the IP address of the Internet-facing interface of your FortiGate. If you cannot connect to the interface, the FortiGate is not allowing sessions from the internal interface to Internet-facing interface. Verify that PING has been enabled for Administrative Access on the interface. 

# 8. Verify that you can connect to the gateway provided by your ISP

Ping the default gateway IP address from a PC on the internal network. If you cannot reach the gateway, contact your ISP to verify that you are using the correct gateway. 

# 9. Verify that you can communicate from the FortiGate to the Internet

Access the FortiGate CLI and use the command execute ping 8.8.8.8. You can also use the execute traceroute 8.8.8.8 command to troubleshoot connectivity to the Internet. 

# 10. Verify the DNS configurations of the FortiGate and the PCs

Check for DNS errors by pinging or using traceroute to connect to a domain name; for example: ping www.fortinet.com. 

If the name cannot be resolved, the FortiGate or PC cannot connect to a DNS server and you should confirm that the DNS server IP addresses are present and correct. 

# 11. Confirm that the FortiGate can connect to the FortiGuard network

Once the FortiGate is on your network, you should confirm that it can reach the FortiGuard network. First, check the Licenses widget to make sure that the status of all FortiGuard services matches the services that you have purchased. Go to System $>$ FortiGuard, and, in the Filtering section, click Test Connectivity. After a few minutes, the GUI should indicate a successful connection. Verify that your FortiGate can resolve and reach FortiGuard at service.fortiguard.net by pinging the domain name. If you can reach this service, you can then verify the connection to FortiGuard servers by running the command diagnose debug rating. This displays a list of FortiGuard IP gateways you can connect to, as well as the following information: 

l Weight: Based on the difference in time zone between the FortiGate and this server 

l RTT: Return trip time 

l Flags: D (IP returned from DNS), I (Contract server contacted), T (being timed), F (failed) 

l TZ: Server time zone 

l Curr Lost: Current number of consecutive lost packets 

l Total Lost: Total number of lost packets 

# 12. Use FortiExplorer Go if you cannot connect to the FortiGate over Ethernet

If you cannot connect to the FortiGate GUI or CLI, you may be able to connect using FortiExplorer Go. Refer to the FortiExplorer Go User Guide for more details. 

# 13. Contact Fortinet Support for assistance

If you require further assistance, visit the Fortinet Support website. 

# Using the GUI

This section presents an introduction to the graphical user interface (GUI) on your FortiGate. 

The following topics are included in this section: 

l Connecting using a web browser 

l Menus 

l Tables 

l Entering values 

l GUI-based global search 

l Loading artifacts from a CDN on page 61 

l Accessing additional support resources on page 61 

l Command palette on page 62 

l Recovering missing graphical components on page 68 

For information about using the dashboards, see Dashboards and Monitors on page 127. 

# Connecting using a web browser

In order to connect to the GUI using a web browser, an interface must be configured to allow administrative access over HTTPS or over both HTTPS and HTTP. By default, an interface has already been set up that allows HTTPS access with the IP address 192.168.1.99. 

Browse to https://192.168.1.99 and enter your username and password. If you have not changed the admin account’s password, use the default user name, admin, and leave the password field blank. 

The GUI will now display in your browser, and you will be required to provide a password for the administrator account. 

# To use a different interface to access the GUI:

1. Go to Network $>$ Interfaces and edit the interface you wish to use for access. Take note of its assigned IP address. 

2. In Administrative Access, select HTTPS, and any other protocol you require. You can also select HTTP, although this is not recommended as the connection is insecure. 

3. Click OK. 

4. Browse to the IP address using your chosen protocol. 

The GUI will now be displayed in your browser. 

# Menus

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/241e3b9ecc85636f4ec712e3c8c1d7d4df21b498b50cc3c40119e70c67ed17b9.jpg)


If you believe your FortiGate model supports a menu that does not appear in the GUI, go to System $>$ Feature Visibility and ensure the feature is enabled. For more information, see Feature visibility on page 3855. 

The GUI contains the following main menus, which provide access to configuration options for most FortiOS features: 

<table><tr><td>Dashboard</td><td>The dashboard displays various widgets and monitors that display important system information and allow you to configure some system options. For more information, see Dashboards and Monitors on page 127.</td></tr><tr><td>Network</td><td>Options for networking, including configuring system interfaces and routing options. For more information, see Network on page 199.</td></tr><tr><td>Policy &amp; Objects</td><td>Configure firewall policies, protocol options, and supporting content for policies, including schedules, firewall addresses, and traffic shapers. For more information, see Policy and Objects on page 1685.</td></tr><tr><td>Security Profiles</td><td>Configure your FortiGate&#x27;s security features, including Antivirus, Web Filter, and Application Control. For more information, see Security Profiles on page 2036.</td></tr><tr><td>VPN</td><td>Configure options for IPsec and Agentless virtual private networks (VPNs). For more information, see IPsec VPN on page 2583 and Agentless VPN on page 3065.</td></tr><tr><td>User &amp; Authentication</td><td>Configure user accounts, groups, and authentication methods, including external authentication and single sign-on (SSO).</td></tr><tr><td>WiFi &amp; Switch Controller</td><td>Configure the unit to act as a wireless network controller, managing the wireless Access Point (AP) functionality of FortiWiFi and FortiAP units. On certain FortiGate models, this menu has additional features allowing for FortiSwitch units to be managed by the FortiGate. For more information, see Wireless configuration on page 3412 and Switch Controller on page 3413.</td></tr><tr><td>System</td><td>Configure system settings, such as administrators, HA, FortiGuard, and certificates. For more information, see System on page 3414.</td></tr><tr><td>Security Fabric</td><td>Access the physical topology, logical topology, automation, and settings of the Fortinet Security Fabric. For more information, see Fortinet Security Fabric on page 3969.</td></tr><tr><td>Log &amp; Report</td><td>Configure logging and alert email as well as reports. For more information, see Log and Report on page 4419.</td></tr></table>

# Tables

Many GUI pages contain tables of information that can be filtered and customized to display specific information in a specific way. Some tables allow content to be edited directly on that table, or rows to be copied and pasted. 

# Filters

Filters are used to locate a specific set of information or content in a table. They can be particularly useful for locating specific log entries. The filtering options vary, depending on the type of information in the table. 

Depending on the table content, you can apply filters using the filter bar, a column filter, or based on a cell's content. Some tables allow filtering based on regular expressions. 

Administrators with read and write access can define filters. Multiple filters can be applied at one time. 

# To manually create a filter:

1. Click the add filter button, , in the table search bar. A list of the fields available for filtering is shown. 

2. Select the field to filter by. 

3. Enter the value to filter by, adding modifiers as needed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/2def19e8af7d387624dcb20cfbf9c3c60fc8d16aaf543247507602702a67696f.jpg)


4. Click Apply. 

# To create a column filter:

1. Click the filter icon on the right side of the column header. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/568a4d670d315872c974d4aa09e4ed834a4ddd8dc56f1ffaad5bbd64979577d8.jpg)


2. Choose a filter type from the available options. 

3. Enter the filter text, or select from the available values. 

4. Click Apply. 

# To create a filter based on a cell's content:

1. Right-click a cell in the table. 

2. Select Filter by [column name] and configure a filtering option from the menu. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/aa25369bde1127e65cada32a0ab848716a71cfb6ea37677595072f5c211472c3.jpg)


# To remove all filters:

1. Right-click a column header, or click the gear icon on the left side of the header row that appears when hovering the cursor over the headers. 

2. Select Remove All Filters. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/7c1303aff28811b4cae15e97b64c012d0fdcc132c6eff11721726e1bc4a787a7.jpg)


# Column settings

Columns can be rearranged, resized, and added or removed from tables. 

# To add or remove columns:

1. Right-click a column header, or click the gear icon on the left side of the header row that appears when hovering the cursor over the headers. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/995a8f0286d4412fad424554ff3b98ddb7a599db55ab7d694d164746e14aa6cd.jpg)


2. Select columns to add or remove. 

3. Click Apply. 

# To rearrange the columns in a table:

1. Click and drag the column header. 

# To resize a column:

1. Click and drag the right border of the column header. 

# To resize a column to fit its contents:

1. Click filter icon on the right side of the column header and select Resize to Contents. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/898cd131478b4de0772fbb4a707dd5ecb9d7328d8d6a0d41ec0dfb72def11450.jpg)


# To resize all of the columns in a table to fit their content:

1. Right-click a column header, or click the gear icon on the left side of the header row that appears when hovering the cursor over the headers. 

2. Click Best Fit Columns. 

# To reset a table to its default view:

1. Right-click a column header, or click the gear icon on the left side of the header row that appears when hovering the cursor over the headers. 

2. Click Reset Table. 

# Editing objects

In some tables, parts of a configuration can be edited directly in the table. For example, you can add security profiles to an existing firewall policy. For the firewall policy, click the Security Profiles cell to display, and then click the edit icon. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/2455d343e28bf7e8392874a73c1078e97eb67689c3ffe038f8723f3804d6f640.jpg)


# Copying rows

In some tables, rows can be copied and pasted using the right-click menu. For example, a policy can be duplicated. 

# To copy a row:

1. Right-click the policy, and select Copy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/9f37753b71ae05299fcc907596daa96e61b8171f7b5ecba29b1ced7431ee3523.jpg)


2. Right-click the policy, and select Paste $>$ Above or Paste > Below. 

# Downloading tables

For applicable tables, the content can be downloaded as a CSV or JSON file. 

# To download the table contents:

1. Click the gear icon on the left side of the header row that appears when hovering the cursor over the headers. 

2. Select $E x p o r t > C S V$ or Export > JSON. 

3. Choose the program to open the file with, or save the file to the management computer. 

# Entering values

Numerous fields in the GUI and CLI require text strings or numbers to be entered when configuring the FortiGate. When entering values in the GUI, you will be prevented from entering invalid characters, and a warning message will be shown explaining what values are not allowed. If invalid values are entered in a CLI command, the setting will be rejected when you apply it. 

l Text strings on page 57 

l Numbers on page 59 

# Text strings

Text strings are used to name entities in the FortiGate configuration. For example, the name of a firewall address, administrator, or interface are all text strings. 

The following characters cannot be used in text strings, as they present cross-site scripting (XSS) vulnerabilities: 

l " - double quotes 

l ' - single quote 

l > - greater than 

l < - less than 

Most GUI text fields prevent XSS vulnerable characters from being added. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/b99cd61a8eb6869aa68075ea2371be4896c0650fd126e9465b5a18aaeec46ef3.jpg)


VDOM names and hostnames can only use numbers (0-9), letters (a-z and A-Z), dashes, and underscores. 

The tree CLI command can be used to view the number of characters allowed in a name field. For example, entering the following commands show that a firewall address name can contain up to 79 characters, while its FQDN can contain 255 characters: 

```markdown
# tree firewall address
-- [address] --*name (79)
| - uuid
| - subnet
| - type
| - route-tag (0,4294967295)
| - sub-type
| - clearpass-spt
| - [macaddr] --*macaddr (127)
| - start-ip
| - end-ip
| - fqdn (255)
| - country (2)
| - wildcard-fqdn (255)
| - cache-ttl (0,86400)
| - wildcard
| - sdn (35)
| - [fsso-group] --*name (511)
| - interface (35)
| - tenant (35)
| - organization (35)
| - epg-name (255)
| - subnet-name (255)
| - sdn-tag (15)
| - policy-group (15)
| - obj-tag (255)
| - obj-type
| - tag-detection-level (15)
| - tag-type (63)
| - dirty
| - hw-vendor (35)
| - hw-model (35)
| - os (35)
| - sw-version (35) 
```

```txt
- comment  
- associated-interface (35)  
- color (0,32)  
- filter  
- sdn-addr-type  
- node-ip-only  
- obj-id  
- [list] --*ip (35)  
- obj-id (127)  
+-- net-id (127)  
- [tagging] --*name (63)  
- category (63)  
+-- [tags] --*name (79)  
- allow-routing  
+- fabric-object 
```

# Numbers

Numbers are used to set sizes, rates, addresses, port numbers, priorities, and other such numeric values. They can be entered as a series of digits (without commas or spaces), in a dotted decimal format (such as IP addresses), or separated by colons (such as MAC addresses). Most numeric values use base 10 numbers, while some use hexadecimal values. 

Most GUI and CLI fields prevent invalid numbers from being entered. The CLI help text includes information about the range of values allowed for applicable settings. 

# GUI-based global search

The global search option in the GUI allows users to search for keywords appearing in objects and navigation menus to quickly access the object and configuration page. Click the magnifying glass icon in the top-left corner of the banner to access the global search. 

The global search includes the following features: 

l Keep a history of frequent and recent searches 

l Sort results by relevance (by search weight), or alphabetically in increasing or decreasing order 

l Search by category 

l Search in Security Fabric members (accessed by the Security Fabric members dropdown menu in the banner) 

l Search for dashboard widgets and monitors, and preview the widget or go directly to the monitor dashboard if it exists. 

# Examples

In this example, searching for the word ZTNA yields the following results: 

l A ZTNA server, user group, and SAML SSO server that have the ZTNA in the Name field. 

l Various ZTNA tag. 

l ZTNA navigation tree items: Policy & Objects $>$ ZTNA and Log & Report $>$ ZTNA Traffic. 

l The FortiView ZTNA Servers dashboard widget. 

CMDB objects have a higher search weight (50) than navigation objects (20), so the navigation menus and widgets appears at the bottom of the results when sorting by relevance. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/1309a823bfddde4fc43a56749a7ef361ed2d58cddb5aab076024141c25202a39.jpg)


In this example, searching for the address 10.100.88.5 yields the following results: 

l Various address objects that have a subnet of 10.100.88.5. 

l A Virtual IP/Server object, EMS, that has a mapped IP address/range with 10.100.88.5. 

l Address objects that have IP subnets of 0.0.0.0/0, which the search term falls into. 

l Address group objects that contains members addresses that have IP subnets of 0.0.0.0/0. 

Sorting by Relevance displays address objects that are more closely matched at the top (10.100.88.5), and more loosely matched at the bottom (0.0.0.0). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/e0821077869e3f42aa363eeb6d10240cf5c0554678b69db6e5daeaf7517fa84d.jpg)


# Loading artifacts from a CDN

To improve GUI performance, loading static GUI artifacts cached in CDN (content delivery network) servers closer to the user instead of the FortiGate can be enabled. This allows the GUI to load more quickly with less latency for administrators who are accessing the FortiGate remotely. Upon failure, the files fall back to loading from the FortiGate. The CDN is only used after successful administrator logins. 

# To configure loading static GUI files from a CDN:

```txt
config system global set gui-cdn-usage {enable | disable} end 
```

# Accessing additional support resources

Additional support resources can be accessed from the GUI to troubleshoot issues and get the most out of FortiOS. Online guides, FortiOS documentation, and additional support can now be accessed straight from the help menu. 

# To access support resources:

1. Click Help in the top menu. A dropdown menu is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/05697c553f8a615766e1446bfc2811d436c81066c03cdd23c45b0da6c9cc8714.jpg)


2. Select the support resource you are looking for: 

l Online Guides lists resources for help documentation and videos. 

l FortiOS <version> contains release information. 

l Additional Support contains a link to Fortinet Community and access to download the FortiCare Debug Report. 

# Command palette

The command palette is a keyboard shortcut menu that can be used to quickly navigate to GUI pages, run specific actions like opening the CLI console and restoring a system configuration, and running troubleshooting or debug commands like get system status and show arp table. 

The enhanced global search in the top header menu provides quick command palette access from the GUI and additional keyboard shortcuts. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/9baf2e8845342df3e1cdd6f0c252699ba296e5c10377e51e56816a11b74ff91c.jpg)


The following global search functions can be selected from the top header menu or by using keyboard shortcuts: 

<table><tr><td>Search function</td><td>Keyboard shortcut</td><td>Definition</td></tr><tr><td>Jump to page</td><td>ctrl + p</td><td>Quickly navigate to a new GUI page.</td></tr><tr><td>Open</td><td>ctrl + shift + p</td><td>Open a monitor in a prompt without changing the current GUI page, such as packet capture and the CLI console.</td></tr><tr><td>CLI diagnostics</td><td>ctrl + p followed by /</td><td>Run a diagnostic CLI command without the CLI console. Recently used commands are listed first. Once a command has been selected, you can search within the output, copy the output, download an output file, and run the command again.</td></tr><tr><td>Search configuration</td><td>ctrl + /</td><td>Search for and open a specific configuration in the GUI.</td></tr></table>

# To navigate to a new GUI page using the command palette:

1. Press ctrl+p (or cmd+p for Mac). The command palette is displayed with available navigation links. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/f3e4551facdad7d5b04fcfdf4dfbe15d8a2bf3409997b1e3365497705640e8d1.jpg)


2. Enter the required destination, or browse the list for it. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/115a8f15b6f97dd5bc8a2b24b15c1543122c1b9a6c46631555b15af83bf17c97.jpg)


3. Click on the location to jump to the select GUI page. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/914f133109ddd937dfff667bbba497c9c84210a94a983c2c4a3b41f8298b8a08.jpg)


# To activate an action using the command palette:

1. Press ctrl+p (or cmd+p for Mac) and then enter a >, or select the Run command tab. On supported browsers, ctrl+shift+p (or cmd $^ +$ shift $+ { \mathsf { p } }$ for Mac) can be used. 

The command palette is displayed with a runnable command list. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/0ed9f50cd22b5d0fff226185957c4bce4716eed50816a5de0ae06e05a84b2849.jpg)


2. Enter the command key word, or browse the list for the command. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/fd232ebe337f3778e124a79d676a7b0abe71cbec790d7103d12bc31e2be5b443.jpg)


3. Click the result, or press Enter, to run the action. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/aa890f9e85657771ce25e912e8742a54679ee16f767a6a46210117897ab0d00a.jpg)


# To use the Diagnostics command palette:

1. Press ctrl+p (or cmd+p for Mac) and then enter a /, or select the Diagnostics tab. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/9e606b006fe74502a6a1b8e27006e52f1bc27e3d5daa9251fb676fec56b486d4.jpg)


2. Enter the command name, or browse the list for the command. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/9cfdd36b09578d9e716134dbb0e3e8f84962e4a2a3962f6cead98fbf84b89e9b.jpg)


3. Click the result, or press Enter, to run the command. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/d455a437487c1f3e77a36835efa3a7981c5c3f84067620ffdd2c86c578ffd87c.jpg)


4. Enter a search string in the search field to search the command output. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/6f7ab3f259083621efea5a9cd89517cd474528f1672e788fd0efdc50f786d5f2.jpg)


5. Click Copy to clipboard to copy the output to the clipboard, or Download the file to download the output as a text file. 

6. Click Run to run the command again. 

# To search for a specific configuration:

# 1. Select the global search menu.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/addfaaa4b7823a805657e1732145d38018b3c157be18d2255b69406148e71eaf.jpg)


# 2. Select Search configuration.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/daef27e5be603cc2f6050a7a2c4eb8e2a692ef507a86bafd78bea652f8377411.jpg)


# 3. Enter the configuration you want and press Enter. Suggested results are displayed.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/7a8ad3f4e7b8de259ba14f004eaecd06ed2a5389fc61be620b0900fc5e21f1a3.jpg)


# 4. Enable categories to filter the results.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/63c0057d7cf0db7bf7e4c0cfb4de7bfffdd9be6d4e1f1b18df9d327ef9a4a1a6.jpg)


# 5. Select a configuration. The configuration GUI page is displayed.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/7f67e23afb18c31d32eceda18286df1f2788072282cfd0658717cae0f3ad6a3c.jpg)


# 6. Review and edit the configuration as needed.

# Recovering missing graphical components

Errors can sometimes cause the application icons, or other minor graphical components, to no longer show up in the GUI. 

For example, in the FortiView Applications monitor, the icons could be missing from the Application column. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/8c7bb7274147b8e4cfd8f88be015a2410c7d7d6cf20e18e3c3762acc7a0491bb.jpg)


The diagnose fortiguard-resources update command can be used to delete cached files and force downloads of the FortiGuard resource, including icons. 

<table><tr><td>Command</td><td>Downloaded resource</td></tr><tr><td>diagnose fortiguard-resources update sprite-map</td><td>Application icon sprite map (CSS &amp; PNG).</td></tr><tr><td>diagnose fortiguard-resources update sprite-isdb</td><td>Application icon sprite ISDB (CSS &amp; PNG).</td></tr><tr><td>diagnose fortiguard-resources update sprite-casb</td><td>Application icon sprite CASB (CSS &amp; PNG).</td></tr><tr><td>diagnose fortiguard-resources update app-info &lt;id&gt;</td><td>Application info for a given ID.</td></tr><tr><td>diagnose fortiguard-resources update ips-information &lt;id&gt;</td><td>IPS information for a given ID.</td></tr><tr><td>diagnose fortiguard-resources update wf-categories</td><td>Web filter categories.</td></tr><tr><td>diagnose fortiguard-resources update app-categories</td><td>Application categories.</td></tr><tr><td>diagnose fortiguard-resources update prefix-links</td><td>Prefix links.</td></tr><tr><td>diagnose fortiguard-resources update static-links</td><td>Static links.</td></tr><tr><td>diagnose fortiguard-resources update fortigate-end-of-support</td><td>FortiGate product life cycle information.</td></tr><tr><td>diagnose fortiguard-resources update fortiswitch-end-of-support</td><td>FortiSwitch product life cycle information.</td></tr><tr><td>diagnose fortiguard-resources update fortiap-end-of-support</td><td>FortiAP product life cycle information.</td></tr><tr><td>diagnose fortiguard-resources update fortiextender-end-of-support</td><td>FortiExtender product life cycle information.</td></tr></table>

# To recover missing application icons:

# 1. Run the update command:

```txt
# diagnose fortiguard-resources update sprite-isdb
Deleted cached resource file: sprite-isdb.css
Deleted cached resource file: sprite-isdb.png
Deleted cached resource file: sprite_map_front.css
Request URL: "https://globalproductapi.fortinet.net/v1/ref?key=spritemap&f=fos&v=2"
Host "globalproductapi.fortinet.net" resolved to "209.52.38.140"
Performing HTTP request...
Response identified resource location as "https://filestore.fortinet.com/fortiguard/isdb_logos96/sprite.tar.gz"
Host "filestore.fortinet.com" resolved to "209.52.38.129"
Performing HTTP request...
Successfully downloaded sprite-isdb.css:
Size: 18142 bytes
ETag: "5d9814eb50b0a9f8c7b0271e8c5bef39"
MD5: a0474459f96edabbc61bfae9b40a9aec
Successfully downloaded sprite-isdb.png:
Size: 294937 bytes
ETag: "5d9814eb50b0a9f8c7b0271e8c5bef39"
MD5: c98ce9dc8d3c2ae174233798f7124937 
```

# 2. Refresh the browser window. You might also need to clear your browser cache.

<table><tr><td>Application</td><td>Category</td><td>Risk</td><td>Bytes</td><td>Sessions</td></tr><tr><td>HTTPBROWSER_Firefox</td><td>Web CLIENT</td><td>830.84 MB</td><td>4,037</td><td></td></tr><tr><td>YouTube_Video.Play</td><td>Video/Audio</td><td>514.09 MB</td><td>117</td><td></td></tr><tr><td>Ubuntu.Update</td><td>Update</td><td>386.46 MB</td><td>8</td><td></td></tr><tr><td>HTTPS.BROWSER</td><td>Web Client</td><td>152.31 MB</td><td>1,114</td><td></td></tr><tr><td>Google Services</td><td>GeneralInterest</td><td>70.54 MB</td><td>726</td><td></td></tr><tr><td>udp/443</td><td></td><td>39.19 MB</td><td>70</td><td></td></tr><tr><td>YouTube</td><td>Video/Audio</td><td>34.68 MB</td><td>815</td><td></td></tr><tr><td>Reddit</td><td>SocialMedia</td><td>27.04 MB</td><td>428</td><td></td></tr></table>

# Using the CLI

The Command Line Interface (CLI) can be used in lieu of the GUI to configure the FortiGate. Some settings are not available in the GUI, and can only be accessed using the CLI. 

This section briefly explains basic CLI usage. For information about the CLI config commands, see the FortiOS CLI Reference. 

l Connecting to the CLI on page 70 

l CLI basics on page 73 

l Command syntax on page 79 

l Subcommands on page 82 

l Permissions on page 85 

# Connecting to the CLI

You can connect to the CLI using a direct console connection, SSH, the FortiExplorer Go app, or the CLI console in the GUI. 

You can access the CLI outside of the GUI in three ways: 

l Console connection: Connect your computer directly to the console port of your FortiGate. 

l SSH access: Connect your computer through any network interface attached to one of the network ports on your FortiGate. 

l FortiExplorer Go: Connect your device to the FortiExplorer Go app on your device to configure, manage, and monitor your FortiGate. See FortiExplorer Go on page 86 for details. 

To open a CLI console, click the _> icon in the top right corner of the GUI. The console opens on top of the GUI. It can be minimized and multiple consoles can be opened. On many GUI pages, the CLI console can be opened with that pages specific commands already shown by clicking Edit in CLI in the right-side gutter. 

To edit policies and objects directly in the CLI, right-click on the element and select Edit in CLI. 

# Console connection

A direct console connection to the CLI is created by directly connecting your management computer or console to the FortiGate using its DB-9 or RJ-45 console port. 

Direct console access to the FortiGate may be required if: 

l You are installing the FortiGate for the first time and it is not configured to connect to your network. 

l You are restoring the firmware using a boot interrupt. Network access to the CLI will not be available until after the boot process has completed, making direct console access the only option. 

To connect to the FortiGate console, you need: 

l A console cable to connect the console port on the FortiGate to a communications port on the computer. Depending on your device, this is one of: 

l null modem cable (DB-9 to DB-9) 

l DB-9 to RJ-45 cable (a DB-9-to-USB adapter can be used) 

l USB to RJ-45 cable 

l A computer with an available communications port 

l Terminal emulation software 

# To connect to the CLI using a direct console connection:

1. Using the console cable, connect the FortiGate unit’s console port to the serial communications (COM) port on your management computer. 

2. Start a terminal emulation program on the management computer, select the COM port, and use the following settings: 

<table><tr><td>Bits per second</td><td>9600</td></tr><tr><td>Data bits</td><td>8</td></tr><tr><td>Parity</td><td>None</td></tr><tr><td>Stop bits</td><td>1</td></tr><tr><td>Flow control</td><td>None</td></tr></table>

3. Press Enter on the keyboard to connect to the CLI. 

4. Log in to the CLI using your username and password (default: admin and no password). You can now enter CLI commands, including configuring access to the CLI through SSH. 

# SSH access

SSH access to the CLI is accomplished by connecting your computer to the FortiGate using one of its network ports. You can either connect directly, using a peer connection between the two, or through any intermediary network. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/918e09102113fb89455a7230070744ea6a739e37140b38887621badd7095576a.jpg)


If you do not want to use an SSH client and you have access to the GUI, you can access the CLI through the network using the CLI console in the GUI. 

SSH must be enabled on the network interface that is associated with the physical network port that is used. 

If your computer is not connected either directly or through a switch to the FortiGate, you must also configure the FortiGate with a static route to a router that can forward packets from the FortiGate to the computer. This can be done using a local console connection, or in the GUI. 

To connect to the FortiGate CLI using SSH, you need: 

l A computer with an available serial communications (COM) port and RJ-45 port 

l An appropriate console cable 

l Terminal emulation software 

l A network cable 

l Prior configuration of the operating mode, network interface, and static route. 

# To enable SSH access to the CLI using a local console connection:

1. Using the network cable, connect the FortiGate unit’s port either directly to your computer’s network port, or to a network through which your computer can reach the FortiGate. 

2. Note the number of the physical network port. 

3. Using direct console connection, connect and log into the CLI. 

4. Enter the following command: 

```txt
config system interface edit <interface_str> append allowaccess ssh next end 
```

Where <interface_str> is the name of the network interface associated with the physical network port, such as port1. 

5. Confirm the configuration using the following command to show the interface’s settings: 

```txt
show system interface <interface_str> 
```

For example: 

```txt
show system interface port1
config system interface
edit "port1"
set vdom "root"
set ip 192.168.1.99 255.255.255.0
set allowaccess ping https ssh
set type hard-switch
set stp enable
set role lan
set snmp-index 6
next
end 
```

# Connecting using SSH

Once the FortiGate is configured to accept SSH connections, use an SSH client on your management computer to connect to the CLI. 

The following instructions use PuTTy. The steps may vary in other terminal emulators. 

# To connect to the CLI using SSH:

1. On your management computer, start PuTTy. 

2. In the Host Name (or IP address) field, enter the IP address of the network interface that you are connected to and that has SSH access enabled. 

3. Set the port number to 22, if it is not set automatically. 

4. Select SSH for the Connection type. 

5. Click Open. The SSH client connect to the FortiGate. 

The SSH client may display a warning if this is the first time that you are connecting to the FortiGate and its SSH key is not yet recognized by the SSH client, or if you previously connected to the FortiGate using a different IP address or SSH key. This is normal if the management computer is connected directly to the FortiGate with no network hosts in between. 

6. Click Yes to accept the FortiGate's SSH key. 

The CLI displays the log in prompt. 

7. Enter a valid administrator account name, such as admin, then press Enter. 

8. Enter the administrator account password, then press Enter. 

The CLI console shows the command prompt (FortiGate hostname followed by a #). You can now enter CLI commands. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/6b632e28eb333e8616ea6d29e9b4e9283ef3cdff8cfaae2dee1bfe09d91edf01.jpg)


If three incorrect log in or password attempts occur in a row, you will be disconnected. If this occurs, wait for one minute, then reconnect and attempt to log in again. 

# CLI basics

Basic features and characteristics of the CLI environment provide support and ease of use for many CLI tasks. 

# Help

Press the question mark (?) key to display command help and complete commands. 

l Press the question mark (?) key at the command prompt to display a list of the commands available and a description of each command. 

l Enter a command followed by a space and press the question mark (?) key to display a list of the options available for that command and a description of each option. 

l Enter a command followed by an option and press the question mark (?) key to display a list of additional options available for that command option combination and a description of each option. 

l Enter a question mark after entering a portion of a command to see a list of valid complete commands and their descriptions. If there is only one valid command, it will be automatically filled in. 

# Shortcuts and key commands

<table><tr><td>Shortcut key</td><td>Action</td></tr><tr><td>?</td><td>List valid complete or subsequent commands.
If multiple commands can complete the command, they are listed with their descriptions.</td></tr><tr><td>Tab</td><td>Complete the word with the next available match.
Press multiple times to cycle through available matches.</td></tr><tr><td>Up arrow or Ctrl + P</td><td>Recall the previous command.
Command memory is limited to the current session.</td></tr><tr><td>Down arrow, or Ctrl + N</td><td>Recall the next command.</td></tr><tr><td>Left or Right arrow</td><td>Move the cursor left or right within the command line.</td></tr><tr><td>Ctrl + A</td><td>Move the cursor to the beginning of the command line.</td></tr><tr><td>Ctrl + E</td><td>Move the cursor to the end of the command line.</td></tr><tr><td>Ctrl + B</td><td>Move the cursor backwards one word.</td></tr><tr><td>Ctrl + F</td><td>Move the cursor forwards one word.</td></tr><tr><td>Ctrl + D</td><td>Delete the current character.</td></tr><tr><td>Ctrl + C</td><td>Abort current interactive commands, such as when entering multiple lines.
If you are not currently within an interactive command such as config or edit, this closes the CLI connection.</td></tr><tr><td>\ then Enter</td><td>Continue typing a command on the next line for a multiline command.
For each line that you want to continue, terminate it with a backslash (\). To complete the command, enter a space instead of a backslash, and then press Enter.</td></tr></table>

# Command tree

Enter tree to display the CLI command tree. To capture the full output, connect to your device using a terminal emulation program and capture the output to a log file. For some commands, use the tree command to view all available variables and subcommands. 

# Command abbreviation

You can abbreviate words in the command line to their smallest number of non-ambiguous characters. 

For example, the command get system status could be abbreviated to g sy stat. 

# Adding and removing options from lists

When configuring a list, the set command will remove the previous configuration. 

For example, if a user group currently includes members A, B, and C, the command set member D will remove members A, B, and C. To avoid removing the existing members from the group, the command set members A B C D must be used. 

To avoid this issue, the following commands are available: 

<table><tr><td>append</td><td>Add an option to an existing list.
For example, append member D adds user D to the user group without removing any of the existing members.</td></tr><tr><td>select</td><td>Clear all of the options except for those specified.
For example, select member B removes all member from the group except for member B.</td></tr><tr><td>unselect</td><td>Remove an option from an existing list.
For example, unselect member C removes only member C from the group, without affecting the other members.</td></tr></table>

# Environment variables

The following environment variables are support by the CLI. Variable names are case-sensitive. 

<table><tr><td>$USERFROM</td><td>The management access type (ssh, jsconsole, and so on) and the IPv4 address of the administrator that configured the item.</td></tr><tr><td>$USERNAME</td><td>The account name of the administrator that configured the item.</td></tr><tr><td>$SerialNum</td><td>The serial number of the FortiGate.</td></tr></table>

For example, to set a FortiGate device's host name to its serial number, use the following CLI command: 

```txt
config system global set hostname \$SerialNum end 
```

# Special characters

The following characters cannot be used in most CLI commands: <, >, (, ), #, ', and " 

If one of those characters, or a space, needs to be entered as part of a string, it can be entered by using a special command, enclosing the entire string in quotes, or preceding it with an escape character (backslash, \). 

To enter a question mark (?) or a tab, $C t r I + V$ or Ctrl + Shift $^ +$ - (depending on the method being used to access the CLI) must be entered first. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/58f667230ce709122a934d75f8031e934236309dcfa6dc3f3cee09fadb185769.jpg)


Question marks and tabs cannot be copied into the CLI Console or some SSH clients. They must be typed in. 

<table><tr><td>Character</td><td>Keys</td></tr><tr><td>?</td><td>Ctrl + V or Ctrl + Shift + - then ?</td></tr><tr><td>Tab</td><td>Ctrl + V then Tab</td></tr><tr><td>Space
(as part of a string value, not to end the string)</td><td>Enclose the string in single or double quotation marks:
"Security Administrator" or 'Security Administrator'. 
Precede the space with a backslash: Security\Administrator.</td></tr><tr><td>' 
(as part of a string value, not to begin or end the string)</td><td>\</td></tr><tr><td>'' 
(as part of a string value, not to begin or end the string)</td><td>\"</td></tr><tr><td>\</td><td>\</td></tr></table>

# Using grep to filter command output

The get, show, and diagnose commands can produce large amounts of output. The grep command can be used to filter the output so that it only shows the required information. 

The grep command is based on the standard UNIX grep, used for searching text output based on regular expressions. 

For example, the following command displays the MAC address of the internal interface: 

```txt
get hardware nic internal | grep Current_HWaddr
Current_HWaddr 00:09:0f:cb:c2:75 
```

The following command will display all TCP sessions that are in the session list, including the session list line number in the output: 

```txt
get system session list | grep -n tcp 
```

The following command will display all of the lines in the HTTP replacement message that contain URL or url: 

```txt
show system replacemsg http | grep -i url 
```

The following options can also be used: 

```txt
-A <num> After 
```

```txt
-B <num> Before 
```

```txt
-C <num> Context 
```

The -f option is available to support contextual output, in order to show the complete configuration. The following example shows the difference in the output when -f is used versus when it is not used: 

Without -f: 

With -f: 

```txt
show | grep ldap-group1
edit "ldap-group1"
set groups "ldap-group1" 
```

```txt
show | grep -f ldap-group1
config user group
edit "ldap-group1"
set member "pc40-LDAP"
next
end
config firewall policy
edit 2
set srcintf "port31"
set dstintf "port32"
set srcaddr "all"
set action accept
set identity-based enable
set nat enable
config identity-based-policy
edit 1
set schedule "always"
set groups "ldap-group1"
set dstaddr "all"
set service "ALL"
next
end
next
end 
```

# Language support and regular expressions

Characters such as ñ and é, symbols, and ideographs are sometimes acceptable input. Support varies depending on the type of item that is being configured. CLI commands, objects, field names, and options must use their exact ASCII characters, but some items with arbitrary names or values can be input using your language of choice. To use other languages in those cases, the correct encoding must be used. 

Input is stored using Unicode UTF-8 encoding, but is not normalized from other encodings into UTF-8 before it is stored. If your input method encodes some characters differently than in UTF-8, configured items may not display or operate as expected. 

Regular expressions are especially impacted. Matching uses the UTF-8 character values. If you enter a regular expression using a different encoding, or if an HTTP client sends a request in a different encoding, matches may not be what is expected. 

For example, with Shift-JIS, backslashes could be inadvertently interpreted as the symbol for the Japanese yen ( ¥ ), and vice versa. A regular expression intended to match HTTP requests containing monetary values with a yen symbol may not work it if the symbol is entered using the wrong encoding. 

For best results: 

l use UTF-8 encoding, or 

l use only characters whose numerically encoded values are the same in UTF-8, such as the US-ASCII characters that are encoded using the same values in ISO 8859-1, Windows code page 1252, Shift-JIS, and other encoding methods, or 

l for regular expressions that must match HTTP requests, use the same encoding as your HTTP clients. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/55351f92d1de6a1315e23206acb3ecfce4126537f190935ad5692e5332d9fc8c.jpg)


HTTP clients may send requests in encodings other than UTF-8. Encodings usually vary based on the client’s operating system or input language. If the client's encoding method cannot be predicted, you might only be able to match the parts of the request that are in English, as the values for English characters tend to be encoded identically, regardless of the encoding method. 

If the FortiGate is configured to use an encoding method other than UTF-8, the management computer's language may need to be changed, including the web browse and terminal emulator. If the FortiGate is configured using non-ASCII characters, all the systems that interact with the FortiGate must also support the same encoding method. If possible, the same encoding method should be used throughout the configuration to avoid needing to change the language settings on the management computer. 

The GUI and CLI client normally interpret output as encoded using UTF-8. If they do not, configured items may not display correctly. Exceptions include items such as regular expression that may be configured using other encodings to match the encoding of HTTP requests that the FortiGate receives. 

# To enter non-ASCII characters in a terminal emulator:

1. On the management computer, start the terminal client. 

2. Configure the client to send and receive characters using UTF-8 encoding. 

Support for sending and receiving international characters varies by terminal client. 

3. Log in to the FortiGate. 

4. At the command prompt, type your command and press Enter. 

Words that use encoded characters may need to be enclosed in single quotes ( ' ). 

Depending on your terminal client’s language support, you may need to interpret the characters into character codes before pressing Enter. For example, you might need to enter: edit '\743\601\613\743\601\652' 

5. The CLI displays the command and its output. 

# Screen paging

By default, the CLI will pause after displaying each page worth of text when a command has multiple pages of output. this can be useful when viewing lengthy outputs that might exceed the buffer of terminal emulator. 

When the display pauses and shows --More--, you can: 

l Press Enter to show the next line, 

l Press Q to stop showing results and return to the command prompt, 

l Press an arrow key, Insert, Home, Delete, End, Page Up, or Page Down to show the next few pages, 

l Press any other key to show the next page, or 

l Wait for about 30 seconds for the console to truncate the output and return to the command prompt. 

When pausing the screen is disabled, press $C t r I + C$ to stop the output and log out of the FortiGate. 

# To disable pausing the CLI output:

```txt
config system console set output standard end 
```

# To enable pausing the CLI output:

```txt
config system console set output more end 
```

# Editing the configuration file

The FortiGate configuration file can be edited on an external host by backing up the configuration, editing the configuration file, and then restoring the configuration to the FortiGate. 

Editing the configuration file can save time is many changes need to be made, particularly if the plain text editor that you are using provides features such as batch changes. 

# To edit the configuration file:

1. Backup the configuration. See Configuration backups and reset on page 3952 for details. 

2. Open the configuration file in a plain text editor that supports UNIX-style line endings. 

3. Edit the file as needed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/a5c43239dfde15454e27573d6face2a73244bc8580eaeba7556d95abada70fe6.jpg)


Do not edit the first line of the configuration file. 

This line contains information about the firmware version and FortiGate model. If you change the model number, the FortiGate will reject the configuration when you attempt to restore it. 

4. Restore the modified configuration to the FortiGate. See Configuration backups and reset on page 3952 for details. 

The FortiGate downloads the configuration file and checks that the model information is correct. If it is correct, the configuration file is loaded and each line is checked for errors. If a command is invalid, that command is ignored. If the configuration file is valid, the FortiGate restarts and loads the downloaded configuration. 

# Command syntax

When entering a command, the CLI console requires that you use valid syntax and conform to expected input constraints. It rejects invalid commands. Indentation is used to indicate the levels of nested commands. 

Each command line consists of a command word, usually followed by configuration data or a specific item that the command uses or affects. 

# Notation

Brackets, vertical bars, and spaces are used to denote valid syntax. Constraint notations, such as <address_ ipv4>, indicate which data types or string patterns are acceptable value input. 

All syntax uses the following conventions: 

<table><tr><td>Angle brackets &lt;&gt;</td><td>Indicate a variable of the specified data type.</td></tr><tr><td>Curly brackets {}</td><td>Indicate that a variable or variables are mandatory.</td></tr><tr><td>Square brackets [ ]</td><td>Indicate that the variable or variables are optional.
For example:
show system interface [&lt;name_str&gt;]To show the settings for all interfaces, you can enter show system interface
To show the settings for the Port1 interface, you can enter show system interface port1.</td></tr><tr><td>Vertical bar |</td><td>A vertical bar separates alternative, mutually exclusive options.
For example:
set protocol {ftp | sftp}
You can enter either set protocol ftp or set protocol sftp.</td></tr><tr><td>Space</td><td>A space separates non-mutually exclusive options.
For example:
set allowaccess {ping https ssh snmp http fgfm radius-acct probe-response capwap ftm}
You can enter any of the following:
set allowaccess ping
set allowaccess https ping ssh
set allowaccess http https snmp ssh ping
In most cases, to make changes to lists that contain options separated by spaces, you need to retype the entire list, including all the options that you want to apply and excluding all the options that you want to remove.</td></tr></table>

# Optional values and ranges

Any field that is optional will use square-brackets. The overall config command will still be valid whether or not the option is configured. 

Square-brackets can be used is to show that multiple options can be set, even intermixed with ranges. The following example shows a field that can be set to either a specific value or range, or multiple instances: 

```txt
config firewall service custom
set iprange <range1> [<range2> <range3> ...]
end 
```

# next

The next command is used to maintain a hierarchy and flow to CLI commands. It is at the same indentation level as the preceding edit command, to mark where a table entry finishes. 

The following example shows the next command used in the subcommand entries: 

```txt
config dlp filepattern edit <1> set name <name> set comment [comment] config entries edit <2> set filter-type {pattern | type} next 
```

After configuring table entry $< 2 >$ then entering next, the $< 2 >$ table entry is saved and the console returns to the entries prompt: 

```txt
FGT60E1Q23456789 (entries) # 
```

You can now create more table entries as needed, or enter end to save the table and return to the filepattern table element prompt. 

# end

The end command is used to maintain a hierarchy and flow to CLI commands. 

The following example shows the same command and subcommand as the next command example, except end has been entered instead of next after the subcommand: 


config dlp filepattern


```txt
edit <1> set name <name> set comment [comment] config entries edit <2> set filter-type {pattern | type} end 
```

Entering end will save the $< 2 >$ table entry and the table, and exit the entries subcommand entirely. The console returns to the filepattern table element prompt: 

# Subcommands

Subcommands are available from within the scope of some commands. When you enter a subcommand level, the command prompt changes to indicate the name of the current command scope. For example, after entering: 

```txt
config system admin 
```

the command prompt becomes: 

```txt
(admin)# 
```

Applicable subcommands are available until you exit the command, or descend an additional level into another subcommand. Subcommand scope is indicated by indentation. 

For example, the edit subcommand is only available in commands that affects tables, and the next subcommand is available only in the edit subcommand: 

```txt
config system interface edit port1 set status up next end 
```

The available subcommands vary by command. From a command prompt under the config command, subcommands that affect tables and fields could be available. 

# Table subcommands

```txt
edit <table_row> 
```

Create or edit a table value. 

In objects such as security policies, <table_row> is a sequence number. To create a new table entry without accidentally editing an existing entry, enter edit 0. The CLI will confirm that creation of entry 0, but will assign the next unused number when the entry is saved after entering end or next. 

For example, to create a new firewall policy, enter the following commands: 

```txt
config firewall policy edit0 next end 
```

To edit an existing policy, enter the following commands: 

<table><tr><td></td><td>config firewall policy
edit 27
...
next
end</td></tr><tr><td></td><td>The edit subcommand changes the command prompt to the name of the table value that is being edited, such as (27) #.</td></tr><tr><td>delete &lt;table_row&gt;</td><td>Delete a table value.
For example, to delete firewall policy 27, enter the following commands:
config firewall policy
delete 27
end</td></tr><tr><td>purge</td><td>Clear all table values.
The purge command cannot be undone. To restore purged table values, the configuration must be restored from a backup.</td></tr><tr><td>move</td><td>Move an ordered table value.
In the firewall policy table, this is equivalent to dragging a policy into a new position. It does not change the policy's ID number.
For example, to move policy 27 to policy 30, enter the following commands:
config firewall policy
move 27 to 30
end
The move subcommand is only available in tables where the order of the table entries matters.</td></tr><tr><td>clone &lt;table_row&gt; to &lt;table_row&gt;</td><td>Make a clone of a table entry.
For example, to create firewall policy 30 as a clone of policy 27, enter the following commands:
config firewall policy
clone 27 to 30
end
The clone subcommand may not be available for all tables.</td></tr><tr><td>Rename &lt;table_row&gt; to &lt;table_row&gt;</td><td>Rename a table entry.
For example to rename an administrator from Fry to Leela, enter the following commands:
config system admin
rename Fry to Leela
end</td></tr><tr><td></td><td>The rename subcommand is only available in tables where the entries can be renamed.</td></tr><tr><td>get</td><td>List the current table entries.For example, to view the existing firewall policy table entries, enter the following commands:config firewall policyget</td></tr><tr><td>show</td><td>Show the configuration.Only table entries that are not set to default values are shown.</td></tr><tr><td>end</td><td>Save the configuration and exit the current config command.</td></tr><tr><td></td><td>Purging the systeminterface or systemadmin tables does not reset default table values. This can result in being unable to connect to or log in to the FortiGate, requiring the FortiGate to be formatted and restored.</td></tr></table>

# Field subcommands

<table><tr><td>set &lt;field&gt; &lt;value&gt;</td><td>Modify the value of a field.
For example, the command set fsso enable sets the fsso field to the value enable.</td></tr><tr><td>unset</td><td>Set the field to its default value.</td></tr><tr><td>select</td><td>Clear all of the options except for those specified.
For example, if a group contains members A, B, C, and D, to remove all members except for B, use the command select member B.</td></tr><tr><td>unselect</td><td>Remove an option from an existing list.
For example, if a group contains members A, B, C, and D, to remove only member B, use the command unselect member B.</td></tr><tr><td>append</td><td>Add an option to an existing multi-option table value.</td></tr><tr><td>clear</td><td>Clear all the options from a multi-option table value.</td></tr><tr><td>get</td><td>List the configuration of the current table entry, including default and customized values.</td></tr><tr><td>show</td><td>Show the configuration. Only values that are not set to default values are shown.</td></tr><tr><td>next</td><td>Save changes to the table entry and exit the edit command so that you can configure the next table entry.</td></tr><tr><td>abort</td><td>Exit the command without saving.</td></tr><tr><td>end</td><td>Save the configuration and exit the current config command.</td></tr></table>

# Permissions

Administrator (or access) profiles control what CLI commands an administrator can access by assigning read, write, or no access to each area of FortiOS. For information, see Administrator profiles on page 3454. 

Read access is required to view configurations. Write access is required to make configuration changes. Depending on your account's profile, you may not have access to all CLI commands. To have access to all CLI commands, an administrator account with the super_admin profile must be used, such as the admin account. 

Accounts assigned the super_admin profile are similar to the root administrator account. They have full permission to view and change all FortiGate configuration options, including viewing and changing other administrator accounts. 

To increase account security, set strong passwords for all administrator accounts and change the passwords regularly. See Default administrator password on page 3513 and Password policy on page 3438 for more information. 

# Configuration and management

FortiOS can be managed through the graphical user interface (GUI) or the Command Line Interface (CLI) as well as other tools. 

<table><tr><td>For</td><td>Use</td></tr><tr><td>Direct or individual configuration</td><td>FortiOS GUI and CLI: see Using the GUI on page 50 and Using the CLI on page 70.FortiExplorer Go: see FortiExplorer Go on page 86.</td></tr><tr><td>Mass provisioning, management, and orchestration</td><td>FortiManager and FortiGate Cloud: see the FortiManager page and the FortiGate Cloud page on the Fortinet Document Library.</td></tr><tr><td>Automation</td><td>REST API accessible through Fortinet Developer Network (FNDN): see Accessing Fortinet Developer Network on page 92 and REST API administrator on page 3430.Automation tools, such as Terraform and Ansible: see Terraform: FortiOS as a provider on page 95.</td></tr><tr><td>Other tools and FortiConverter</td><td>The FortiConverter service helps you migrate a configuration from one FortiGate to another FortiGate, or from a third-party firewall to a FortiGate: see Migrating a configuration with FortiConverter on page 86.</td></tr></table>

# FortiExplorer Go

FortiExplorer Go is a free mobile application that provisions and deploys BLE capable FortiGates with the BLE Autodiscovery feature. You can also use FortiExplorer Go to remotely manage FortiGates registered to your FortiCare account and deployed in FortiGate Cloud. 

For more information, refer to the FortiExplorer Go User Guide for your respective device OS. 

# Migrating a configuration with FortiConverter

A configuration can be migrated from an older FortiGate device to a new FortiGate device directly from the FortiGate GUI, without having to access the FortiConverter portal. 

Both the source and target FortiGates must be registered under the same FortiCare account and have internet connectivity to reach the FortiConverter server. The target FortiGate must also have a valid FortiConverter license. 

In this example, FortiGate A (FGTA) is replacing FortiGate B (FGTB). The configuration is migrated using FortiConverter, but without accessing the FortiConverter portal. 

# To migrate the configuration from FGTB to FGTA in the GUI:

1. On FGTB, go to System > Settings, enable Allow FortiConverter to obtain config file once, then click Apply. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/e11ddce9da6c784ca03c9ca06512daf2485d4762ed2cae8f8c65137f29dc117e.jpg)


2. Log in to FGTA and on the GUI startup menu click Begin to start Migrate Config with FortiConverter. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/45a491dca146f3b6dbf3d0fbe5068ff251b01fb0d87c13fb5f54e6aa10d4e1b7.jpg)


3. Click Convert to start the conversion process. 

If the device does not have a FortiConverter license, a warning will be shown and the Convert button will be unclickable. The license status is shown in the GUI on the System $>$ FortiGuard page in the License Information table. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/5d3246e823d3d1beafe71658254a5cccbfa3da7126f0ad618e9a007e1ab5fa61.jpg)


You can toggle the Don't show again option and click Later to turn off reminders about the migration process. 

4. Enter the user contact information, then click Save and continue. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/9a0a5331a1126691be4e80040309d937ce800f23a473262ab1ded49b34e712fd.jpg)


The FortiConverter ticket is created. 

5. The source configuration can be uploaded from a file, or from another FortiGate. In this example, the configuration is uploaded from FGTB. 

l To upload from a file, set Source config to Upload then click Browse to locate the file. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/ac4df80763d3e7b4783b27fe157952fb5f2d352f7787bc87be8607aa83570e8f.jpg)


l To import from FGTB, set Source config to Import from source FortiGate then select the FGTB. Allow FortiConverter to obtain config file once must be enabled in System $>$ Settings on FGTB. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/41b686c05d86805af725949640465dccaa009c0dd8bd1446fa251d7001328d3d.jpg)


6. Click Save and continue, then wait for the FGTB configuration file to be uploaded to FortiConverter and processed. After the configuration is uploaded, the Allow FortiConverter to obtain config file once is automatically disabled on FGTB. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/9d27c8f64bbf9dd3828610a59eb3c9b1bc54f0d720132ed0e0ab6675f3feec13.jpg)


7. Define the interface mapping between the source and target configuration, then click Save and continue. The target interfaces are prepopulated. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/56079e18569623de8e88e3a944c7e3fe5e2a60e7e9cf12ddd88dd944e41f8f77.jpg)


8. Optionally, configure management access on the target FortiGate (FGTA), then click Save and continue. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/b336c08bbc8d3a6a2f5da5d65cb25860b5233dc1498f0372f8f759e180827275.jpg)


9. Enter conversion notes in the Comments field, then click Save and continue. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/562f466f142d839a6c192569da3a5916348e38143f0d3b46e2145e34556d1c16.jpg)


# 10. Review the content, then click Submit.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/5a4a0afcc9587e54d8986d9ecd50aab06aa42b4b87cec8247799a62eb555d656.jpg)


The conversion request is sent, an email is sent to confirm that the conversion process has started in FortiConverter, and the ticket status is shown. The estimated conversion time is one business day. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/c7c7d6e558324662cf8c41cd15c25e5f16939e453a14b52ca968c3af55a62dc4.jpg)


11. Click Done. 

When the conversion process completes, you will receive an email and a notifications in the FortiGate GUI. 

12. In the GUI, click your administrator name and select Configurations $>$ FortiConverter. The migrated configuration is shown for review, and can be downloaded. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/048dcf874c2da25ef2c714d5226c1b5f44b92875ada37f0147d3268f6da72a69.jpg)


13. Click Apply migrated config to apply the converted configuration to the FortiGate. This will cause the FortiGate to reboot. The existing configuration will be backed up before the converted configuration is applied. 

14. To manually load to configuration file: 

a. Click your administrator name and select Configuration $>$ Restore. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/7dccd073830ac929b7430144c45fe8e1423a59076503045753e2c4ba428e820a.jpg)


b. Upload the converted configuration file, then click OK. This will cause the FortiGate to reboot. 

# To see the visibility status of the FortiConverter wizard:

diagnose sys forticonverter get-prompt-visibility 

# To set the visibility status of the FortiConverter wizard:

diagnose sys forticonverter set-prompt-visibility {visible | hidden} 

# Accessing Fortinet Developer Network

The Fortinet Developer Network (FNDN) is a subscription-based community that helps administrators enhance and increase the effectiveness of Fortinet products. Administrators can access the FortiAPI forum in FNDN to help create applications that interact with Fortinet products, such as custom web portals, automated deployment and provisioning systems, and scripted tasks. FNDN makes it easy for administrators and Fortinet professionals to interact, share sample code, and upload their own tools. The FortiOS REST API documentation is available within the FortiAPI forum. 

All FNDN users must be sponsored by two Fortinet employees. The sponsors must be able to confirm the user’s identity and need for access. Approvals from both sponsors are required before access is granted to new users. The sponsors' email addresses are required to create a new FNDN account. 

Basic and licensed access options are available. Refer to the Fortinet Developer Network data sheet for more information. 

# To create an FNDN account:

1. Obtain sponsorship from two Fortinet employees. 

2. Go to the FNDN website, https://fndn.fortinet.net/. The log in page appears. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/4fc586a128857d264f0945e2f9e3d433501cede2938a771cdfbe1f19962fe54c.jpg)


Remember me 

Sign In 

3. Click Create a new account. The Sign Up page appears. 

4. Enter the information in the form fields and agree to the Terms of Use. 

# Sign Up

Email Address 

Password 大

Confirm Password 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/488b4ffeffdb63c1d780dc2afd6dc8e3173e12492bcc96d6636fa44dfc8122db.jpg)


Main Sponsor 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/e093bb658c7abc6750dbaf6fa9779f3c0e876f042127118bb53f3d21a93754af.jpg)


Supporting Sponsor 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/c21e765d338e51085c7bec6cba6a650701e96b50081937d4d051268f3d608694.jpg)


Optional:If you have an FNDN contract, you can enter the associated activation code now or anytime account. 

Activation Code 

Full name 大

Personal social profiles 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/7d2dd4d396f6fa7fe3c95776f6a63896fd6dce62574e5004604a13be9229786c.jpg)


Shipping address 大

Company name 大

Company website 大

Title in company 大

Company industry 

Company size 

Security Check 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/2d6eddb08385ba30f8cf49cdeef035435d08bc69c93d66145f91ed4a2da97cab.jpg)


I'm not a robot 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/54c1a4f630002098563e572888157634de173ccbc05d97ff32500e6a7826d133.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/5525e67658436a88886b1bd6315021fdc9602d09ba880d2e9e3eccdb03da23d8.jpg)


lagree to the Terms of Use 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/d33fe8257c3e1560f23c71e4b1d34f59340eb7b386714f4c834ddefe42bdd955.jpg)


Create my Account 

# 5. Click Create my Account.

New accounts are reviewed and approved by an FNDN administrator. After both sponsors approve the request, an FNDN administrator reviews the request and approves account access in around one business day if all requirements are met. 

# Terraform: FortiOS as a provider

Fortinet's Terraform support provides customers with more ways to efficiently deploy, manage, and automate security across physical FortiGate appliances and virtual environments. You can use Terraform to automate various IT infrastructure needs, thereby diminishing mistakes from repetitive manual configurations. 

For example, if Fortinet is releasing a new FortiOS version, your organization may require you to test a new functionality to determine how it may impact the environment before globally deploying the new version. In this case, the ability to rapidly stand up environments and test these functions prior to production environment integration provides a resource-efficient and fault-tolerant approach. 

The following example demonstrates how to use the Terraform FortiOS provider to perform simple configuration changes on a FortiGate unit. It requires the following: 

l FortiOS 6.0 or later 

l FortiOS Provider: This example uses terraform-provider-fortios 1.0.0. 

l Terraform: This example uses Terraform 0.11.14. 

l REST API administrator created on the FortiGate with the API key 

For more information, see the Terraform FortiOS Provider at https://www.terraform.io/docs/providers/fortios/index.html. 

# To create a REST API administrator:

1. On the FortiGate, go to System $>$ Administrators and click Create New $>$ REST API Admin. 

2. Enter the Username and, optionally, enter Comments. 

3. Select an Administrator Profile. 

4. We recommend that you create a new profile with minimal privileges for this terraform script: 

a. In the Administrator Profile drop down click Create New. 

b. Enter a name for the profile. 

c. Configure the Access Permissions: 

l None: The REST API is not permitted access to the resource. 

l Read: The REST API can send read requests (HTTP GET) to the resource. 

l Read/Write: The REST API can send read and write requests (HTTP GET/POST/PUT/DELETE) to the resource. 

d. Click OK. 

5. Enter Trusted Hosts to specify the devices that are allowed to access this FortiGate. 

6. Click OK. 

An API key is displayed. This key is only shown once, so you must copy and store it securely. 

# To configure FortiGate with Terraform Provider module support:

1. Download the terraform-provider-fortios file to a directory on the management computer. 

2. Create a new file with the .tf extension for configuring your FortiGate: 

```txt
root@mail:/home/terraform# ls terraform-provider-fortios_v1.0.0_x4 test=tf 
```

3. Edit the test.tf Terraform configuration file: 

In this example, the FortiGate's IP address is 10.6.30.5, and the API user token is 17b********************63ck. Your provider information must also be changed. 

```hcl
# Configure the FortiOS Provider  
provider "fortios" {  
hostname = "10.6.30.5"  
token = "17b**********63ck"  
} 
```

4. Create the resources for configuring your DNS object and adding a static route: 

```hcl
resource "fortios_system_settings_dns" "test1" {
primary = "172.16.95.16"
secondary = "8.8.8.8"
}
resource "fortios_networkingROUTE(static)" "test1" {
dst = "110.2.2.122/32"
gateway = "2.2.2.2"
blackhole = "disable"
distance = "22"
weight = "3"
priority = "3"
device = "port2"
comment = "Terraform test"
} 
```

5. Save your Terraform configuration file. 

6. In the terminal, enter terraform init to initialize the working directory. It reads the provider if the name follows the convention terraform-provider-[name]: 

```txt
root@mail:/home/terraform# terraform init   
Initializing the backend...   
Terraform has been successfully initialized!   
You may now begin working with Terraform. Try running "terraform plan" to see any changes that are required for your infrastructure. All Terraform commands should now work..   
If you ever set or change modules or backend configuration for Terraform, rerun this command to reinitialize your working directory. If you forget, other commands will detect it and remind you to do so if necessary. 
```

7. Run terraform -v to verify the version of loaded provider module: 

```txt
root@mail:/home/terraform# terraform -v Terraform v0.11.14 + provider.fortios v1.0.0 
```

8. Enter terraform plan to parse the configuration file and read from the FortiGate configuration to see what Terraform changes: 

This example create a static route and updates the DNS address. You can see that Terraform reads the DNS addresses from the FortiGate and then lists them. 

root@mail:/home/terraform# terraform plan Refreshing Terraform state in-memory prior to plan... The refreshed state will be used to calculate this plan, but will not be persisted to local or remote state storage. fortios Networking route static.test1: Refreshing state...(ID:2) fortios_system Setting_dns.test1: Refreshing state...(ID:96.45.45.45)   
An execution plan has been generated and is shown below. Resource actions are indicated with the following symbols: + create ~ update in-place Terraform will perform the following actions: $^+$ fortiosNetworkingRouteStatic.test1 id:<computed> blackhole:"disable" comment:"Terraform test" device:"port2" distance:"22" dst:"110.2.2.122/32" gateway:"2.2.2.2" priority:"3" weight:"3" \~fortios_system Setting_dns.test1 primary:"96.45.45.45" => "172.16.95.16" secondary:"208.91.112.22" => "8.8.8.8" Plan: 1 to add, 1 to change, 0 to destroy. 

Note: You didn't specify an "-out" parameter to save this plan, so Terraform can't guarantee that exactly these actions will be performed if "terraform apply" is subsequently run. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/b6c1cc6d488645fde5b15d7295ff14cc0c7c13df08f729ab3e96ce4362da93e3.jpg)


If you are running terraform-provider-fortios 1.1.0, you may see the following error: 

Error: Error getting CA Bundle, CA Bundle should be set when insecure is false. 

In this case, add the following line to the FortiOS provider configuration in the test.tf file: 

```toml
insecure = "true" 
```

9. Enter terraform apply to continue the configuration: 

```txt
root@mail:/home/terraform# terraform apply  
fortios_system Setting_dns.test1: Refreshing state... (ID: 96.45.45.45)  
fortios_networking-route-static.test1: Refreshing state... (ID: 2)  
An execution plan has been generated and is shown below.  
Resource actions are indicated with the following symbols:  
+ create  
~ update in-place  
Terraform will perform the following actions:  
+ fortios_networking-route-static.test1  
id: <computed>  
blackhole: "disable"  
comment: "Terraform test"  
device: "port2"  
distance: "22"  
dst: "110.2.2.122/32"  
gateway: "2.2.2.2"  
priority: "3"  
weight: "3"  
~ fortios_system Setting_dns.test1  
primary: "96.45.45.45" => "172.16.95.16"  
secondary: "208.91.112.22" => "8.8.8.8"  
Plan: 1 to add, 1 to change, 0 to destroy.  
Do you want to perform these actions?  
Terraform will perform the actions described above.  
Only 'yes' will be accepted to approve.  
Enter a value: yes  
fortios_networking-route-static.test1: Creating...  
blackhole: "" => "disable"  
comment: "" => "Terraform test"  
device: "" => "port2"  
distance: "" => "22"  
dst: "" => "110.2.2.122/32"  
gateway: "" => "2.2.2.2"  
priority: "" => "3"  
weight: "" => "3"  
fortios_system Setting_dns.test1: Modifying... (ID: 96.45.45.45)  
primary: "96.45.45.45" => "172.16.95.16"  
secondary: "208.91.112.22" => "8.8.8.8"  
fortios_networking-route-static.test1: Creation complete after 0s (ID: 2)  
fortios_system Setting_dns.test1: Modifications complete after 0s (ID: 172.16.95.16)  
Apply complete! Resources: 1 added, 1 changed, 0 destroyed. 
```

The FortiGate is now configured according to the configuration file. 

10. To change or delete something in the future, edit the configuration file and then apply it again. In supported cases, it deletes, adds, or updates new entries as configured. For instance, in this example you can remove the static route and revert the DNS address to its original configuration by changing the .tf file: 

a. Edit the configuration file: 

```hcl
# Configure the FortiOS Provider
provider "fortios" {
hostname = "10.6.30.5"
token = "17b**********63ck"
}
resource "fortios_system Setting_dns" "test1" {
primary = "96.45.45.45"
secondary = "208.91.112.22"
}
# resource "fortios_networking-route_static" "test1" {
# dst = "110.2.2.122/32"
# gateway = "2.2.2.2"
# blackhole = "disable"
# distance = "22"
# weight = "3"
# priority = "3"
# device = "port2"
# comment = "Terraform test"
#} 
```

b. Entering terraform apply deletes the static route that is commented out of the configuration file, and reverts the DNS address to the old address: 

```txt
root@mail:/home/terraform# terraform apply  
fortios_system Setting dns.test1: Refreshing state... (ID: 172.16.95.16)  
fortios_networking-route-static.test1: Refreshing state... (ID: 2)  
An execution plan has been generated and is shown below.  
Resource actions are indicated with the following symbols:  
~ update in-place  
- destroy  
Terraform will perform the following actions:  
- fortios_networkingROUTEStatic.test1  
~ fortios_system Setting dns.test1  
primary: "172.16.95.16" => "96.45.45.45"  
secondary: "8.8.8.8" => "208.91.112.22"  
Plan: 0 to add, 1 to change, 1 to destroy.  
Do you want to perform these actions?  
Terraform will perform the actions described above.  
Only 'yes' will be accepted to approve.  
Enter a value: yes  
fortios_networkingROUTEStatic.test1: Destroying... (ID: 2)  
fortios_system Setting dns.test1: Modifying... (ID: 172.16.95.16)  
primary: "172.16.95.16" => "96.45.45.45"  
secondary: "8.8.8.8" => "208.91.112.22"  
fortios_networkingROUTEStatic.test1: Destruction complete after 0s  
fortios_system Setting dns.test1: Modifications complete after 0s (ID: 96.45.45.45)  
Apply complete! Resources: 0 added, 1 changed, 1 destroyed. 
```

# Troubleshooting

Use the HTTPS daemon debug to begin troubleshooting why a configuration was not accepted: 

# diagnose debug enable 

# diagnose debug application httpsd -1 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/0bec16605028bb6d069a2ad2c6e2fc07cc6e740671a59b5018b24247881711f0.jpg)


The REST API 403 error means that your administrator profile does not have sufficient permissions. 

The REST API 401 error means that you do not have the correct token or trusted host. 

# Product registration with FortiCare

It is recommended to register your product with Fortinet. A FortiCare/FortiCloud account with Fortinet Technical Support (https://support.fortinet.com) is required to register products. This section describes how to register the product and includes information about other tasks performed with a FortiCare/FortiCloud account. 

l FortiCare and FortiGate Cloud login on page 100 

l FortiCare Register button on page 103 

l Transfer a device to another FortiCloud account on page 105 

l Deregistering a FortiGate on page 106 

# FortiCare and FortiGate Cloud login

With FortiCloud, FortiOS supports a unified login to FortiCare and FortiGate Cloud. The FortiGate Cloud setup is a subset of the FortiCare setup. 

l If the FortiGate is not registered, activating FortiGate Cloud will force you to register with FortiCare. 

l If a FortiGate is registered in FortiCare using a FortiCloud account, then only that FortiCloud account can be used to activate FortiGate Cloud. 

l If a different FortiCloud account was already used to activate FortiGate Cloud, then a notification asking you to migrate to FortiCloud is shown in the GUI after upgrading FortiOS. 

The CLI can be used to activate FortiGate Cloud without registration, or with a different FortiCloud account. 

# To activate FortiGate Cloud and register with FortiCare at the same time:

1. Go to Dashboard $>$ Status. 

2. In the FortiGate Cloud widget, click Not Activated $>$ Activate. 

You must register with FortiCare before activating FortiGate Cloud. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/8916a7fceb73640f8a43fd4ba45fc75061cc70c3a2070276dfcef8f5a799fa16.jpg)


3. Enter your FortiCare Email address and Password. 

4. Select your Country/Region, Reseller, and End-user type. 

5. Enable Sign in to FortiGate Cloud using the same account. 

6. Click OK. 

# To activate FortiGate Cloud from System Settings:

1. Go to System $>$ Settings. 

2. Under Single Sign-On and beside FortiGate Cloud central management, click Activate. 

System Settings 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/97f8d61ab0e9f4cb9ac0169e593f3dde228cad9427e2bf6a0d27c8f1e0bbbb40.jpg)


3. Click Apply. 

# To activate FortiGate Cloud from Fabric connectors:

1. Go to Security Fabric $>$ Fabric Connectors. 

2. Click Central Management. 

3. Set Status to Enabled, and set Type to FortiGate Cloud. FortiGate Cloud. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/3ac8a5f800cfd7027b4b6917b0424df87928b7bd33e7497709961fb8834d82ce.jpg)


4. Click OK. 

# To activate FortiGate Cloud on an already registered FortiGate:

1. Go to Dashboard $>$ Status. 

2. In the FortiGate Cloud widget, click Not Activated $>$ Activate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/f999ce5da084e338bcc161c6c20d24b5606279d8e764292d5319bb4aadb2b5d6.jpg)


3. Enter the password for the account that was used to register the FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/b7a0bbb757564b3a6e395bf7b01154ff88f9e63ec3b5e2c488781b49545a28d5.jpg)


4. Click OK. 

The FortiGate Cloud widget now shows the activated FortiCloud account. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/ac636294592fa00c28a14488952c8dbf0600e5f662342124e7ebf0b0f4c0d52b.jpg)


# To migrate from the activated FortiGate Cloud account to the registered FortiCloud account:

1. Go to System $>$ FortiGuard. 

2. Go to the Subscriptions $>$ Licensed tab. 

3. In the Support widget, click Transfer FortiGate to another account. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/23d0245be873bc73df89cf64253056fd0d3168e7a343e236e8ee450d434d8e2d.jpg)


4. Enter the Password of the current FortiCloud account. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/2fdfdde20e743cfcbee9eb200ac43d83b609ce9a69e55fdebf034f25abd61789.jpg)


5. Enter the target FortiCloud Account name and Password, then click Next. 

6. Review the information in the From and To fields, then click Transfer. 

# To activate FortiGate Cloud using an account that is not used for registration:

1. Enter the following with the credentials for the account being used to activate FortiGate Cloud: 

```txt
execute fortiguard-log login <account_id> <password> 
```

2. Check the account type: 

```txt
# diagnose fdsm contract-controller-update
Protocol=2.0|Response=202|Firmware=FAZ-4K-FW-2.50-
100|SerialNumber=FAMS00000000000|Persistent=false|ResponseItem=HomeServer:172.16.95.151:443*A
AlterServer:172.16.95.151:443*Contract:20200408*NextRequest:86400*UploadConfig:False*Management
Mode:Local*ManagementID:737941253*AccountType:multitenancy 
```

```txt
Result=Success 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/e8b85cbce5548d67bfaf4b55cc61b1ec7fe80d918e7c14648f8301a2a823e2cd.jpg)


A FortiCloud account that is not used for the support portal account cannot be used to register FortiGate. Attempting to activate FortiGate Cloud with this type of account will fail. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/58c85484bf9cb44ad3f7592c8016c6bb2acd5cd2ee61e2b8fe3ee994c92be2ee.jpg)


For FortiGates managed by FortiGate Cloud, automatic firmware patch may be enabled depending on the FortiGate Cloud version and portal in use. See the Administration Guide for the applicable FortiGate Cloud version and portal: 

l Standard Portal Administration Guide 

l 25.1.a Portal (Beta) Administration Guide 

l Premium Portal Administration Guide 

# FortiCare Register button

The FortiCare Register button is displayed in the GUI on various Fabric and device related pages and widgets. 

l To access the Register button on a topology page, click on or hover over the FortiGate device: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/6e07219adb5174a1ffb49d7e93212f7cfa6282cee59709b82f42834fa4d38833.jpg)


l To access the button from the System $>$ Firmware & Registration or System > HA page, right-click on the device name. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/e4c0561caca9bb2021163f5cd38f172ee0682628dc0de5694a6bf50b72d64786.jpg)


The Register button is also accessible from tooltips for devices on the Managed FortiAPs and Managed FortiSwitches pages. 

Clicking Register opens the Device Registration pane. If a device is already registered, the pane still opens and displays the device information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/04a2a2f3f19e2455ff83076285c6ae36fae3349d4d6e9fc0f4f919b073898ee5.jpg)


Primary and secondary HA members can be registered to FortiCare at the same time from the primary unit by using the Register button. The secondary unit will register through the HA proxy. 

In this example, a HA member is registered from the Physical Topology page. 

# To register a HA member to FortiCare:

1. On the primary unit, go to Security Fabric $>$ Physical Topology, or expand the Security Fabric widget on the Status dashboard. 

2. Hover over the HA member and click Register. The Device Registration pane opens. 

3. Select the device and click Register. 

4. Enter the required FortiCloud account information (password, country or region, reseller) and click Submit. 

5. Once the registration is complete, click Close. 

# Transfer a device to another FortiCloud account

Master account users can transfer a device from one FortiCloud/FortiCare account to another. Users can transfer a device up to three times within a twelve-month time period. If more transfers are required within the twelve-month time period, contact Technical Support to request the transfer. 

# Requirements:

To transfer an account, you must: 

l Have access to the FortiGate, as well as both the FortiCloud and FortiCare accounts. 

l Be a master account user. 

To verify if you are the master account user, log in to support.fortinet.com. Click the username, then select My Account. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/43213fbe13df3f15e200e0a6c268adf884ed1c490961c09451447fc0f2628b4c.jpg)


The Account Profile page opens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/1072300cf3a69dd464ef07facd2018df5e13f7c5e276b6846225db614f5c24c3.jpg)


# To transfer an account in the GUI:

1. Go to Dashboard $>$ Status. 

2. In the Licenses widget, click the Support link, then click Transfer FortiGate to Another Account. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/967a4b6350494fb8551c387fecade3453c31761d4c3ef1ac90cd54f4de00d662.jpg)


You can also transfer an account from System $>$ FortiGuard. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/c5039f71e77adfc78de34328cb7e7e4532626d720a6869b7fb85f1e71747ddca.jpg)


3. In the Current FortiCloud Account fields, enter the username and password for the current account. In the Target FortiCloud Account fields, enter the new username and password. 

4. Click Next. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/f12a5f7310abb482d69f8de288dc075a31e78fc5867748121eccce94f12ff7bf.jpg)


5. Review the information, then click Transfer. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/ed1df6b3d6b8a051f71b6bfd3602dc02a3beec4f201760473256512fb6eee1b6.jpg)


After the transfer is complete, the new the FortiCloud account is displayed in the Licenses widget. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/5861342be4c441e614c095ef7789dee6233905b6822cb18ee8bcd96060f69691.jpg)


# Deregistering a FortiGate

An administrator can deregister a FortiGate if the device has been registered for three or more years, using the GUI or CLI, without having to contact FortiCare administration. After the device is deregistered, all 

associated contracts are also deregistered, and all of the administrator's information is wiped. 

# To deregister the FortiGate in the GUI:

1. Go to System $>$ FortiGuard and in the FortiCare Support row select Actions $>$ Deregister FortiGate. The FortiCare Deregistration pane opens. 

2. Enter your password then click Next. 

3. Confirm the FortiGate deregistration then click Submit. If the FortiGate has been registered for less then three years, the deregistration will fail. 

# To deregister the FortiGate in the CLI:

```txt
diagnose forticare direct-registration product-deregister <accountID> <password> 
```

If the FortiGate has been registered for less then three years, the deregistration will fail: 

```txt
forticare_product_deregister:1335: Failed to get response (rc = 0, http_code = 403) Unit deregistration unsuccessful. 
```

# FortiGate models

Not all FortiGates have the same features, and some models support low encryption. This section also describes typical LEDs found on FortiGate models. 

l Differences between models on page 107 

l Low encryption models on page 108 

l LEDs on page 108 

l Proxy-related features not supported on FortiGate 2 GB RAM models on page 111 

l GUI features not supported on FortiGate 2 GB RAM models on page 113 

l FGR-70G/70F/70F-3G4G GPIO/DIO module on page 114 

# Differences between models

Not all FortiGates have the same features, particularly entry-level models (models 30 to 90). A number of features on these models are only available in the CLI. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/dd0eb9a57453f99383f2d2fead6500aba3241d80aa3423b47d0c2d004405c5b0.jpg)


Consult your model's QuickStart Guide, hardware manual, or the Feature / Platform Matrix for further information about features that vary by model. 

FortiGate models differ principally by the names used and the features available: 

l Naming conventions may vary between FortiGate models. For example, on some models the hardware switch interface used for the local area network is called lan, while on other units it is called internal. 

l Certain features are not available on all models. Additionally, a particular feature may be available only through the CLI on some models, while that same feature may be viewed in the GUI on other models. If you believe your FortiGate model supports a feature that does not appear in the GUI, go to System > Feature Visibility and confirm that the feature is enabled. For more information, see Feature visibility on page 3855. 

# Low encryption models

Some FortiGate models support a low encryption (LENC) license. With an LENC license, FortiGate devices are considered low encryption models and are identified by LENC, for example FG-100E-LENC. 

LENC models cannot use or inspect high encryption protocols, such as 3DES and AES. LENC models only use 56-bit DES encryption to work with Agentless VPN and IPsec VPN, and they are unable to perform SSL inspection. 

For a list of FortiGate models that support an LENC license, see FortiGate LENC Models. 

# LEDs

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/c0bfb0c80e400ca603fff2e9ab0614ec3c5e612a298325c4f8cd948ee2878611.jpg)


Check your device's QuickStart guide for specific LED information: FortiGate QuickStart Guides. 

The following faceplates show examples of where the LEDs are typically found on FortiGate models: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/d3b2dc543cda799e03bba60c7f9c9d87cadba43e36a85b58ce5314a5d58dd7a7.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/bc07780a80c5d5d9c3cf8988039334f35915af26014bcd6838bad426b1c20178.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/65c7c14c519c74e504f9e14a9ec102f2005c13dd62edbdc912213ada4d31b81b.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/c38edd521aa576cf19082d7380e0eabce6e0c2f683a94f8d3475b3bd0d0c8f78.jpg)


The following tables list the possible LED states and their meanings. Not all devices include every LED or support every state. 

<table><tr><td>LED</td><td>State</td><td>Description</td></tr><tr><td rowspan="2">Logo</td><td>Green or Blue</td><td>The unit is on</td></tr><tr><td>Off</td><td>The unit is off</td></tr><tr><td rowspan="4">Power (PWR)</td><td>Green</td><td>The unit is on and/or both power supplies are functioning</td></tr><tr><td>Amber or Red</td><td>Only one power supply is functional</td></tr><tr><td>Flashing Amber or Red</td><td>Power failure</td></tr><tr><td>Off</td><td>The unit is off</td></tr><tr><td rowspan="6">Status (STA)</td><td>Green</td><td>Normal</td></tr><tr><td>Flashing Green</td><td>Booting up</td></tr><tr><td>Amber</td><td>Major or minor alarm</td></tr><tr><td>Red</td><td>Major alarm</td></tr><tr><td>Flashing Amber or Red</td><td>BLE is on</td></tr><tr><td>Off</td><td>The unit is off</td></tr><tr><td rowspan="2">Bypass (BYP)</td><td>Amber</td><td>Bypass Port Pair is active</td></tr><tr><td>Off</td><td>Bypass Port Pair is off</td></tr><tr><td rowspan="3">Alarm</td><td>Red</td><td>Major alarm</td></tr><tr><td>Amber</td><td>Minor alarm</td></tr><tr><td>Off</td><td>No alarms</td></tr><tr><td rowspan="3">HA</td><td>Green</td><td>Operating in an HA cluster</td></tr><tr><td>Amber or Red</td><td>HA failover</td></tr><tr><td>Off</td><td>HA disabled</td></tr><tr><td rowspan="2">Max PoE</td><td>Green, Amber, or Red</td><td>Maximum PoE power allocated</td></tr><tr><td>Off</td><td>PoE power available or normal</td></tr><tr><td rowspan="3">PoE</td><td>Green</td><td>Power delivered</td></tr><tr><td>Flashing Green</td><td>Error or PoE device requesting power</td></tr><tr><td>Off</td><td>No PoE device connected or no power delivered</td></tr><tr><td rowspan="3">SVC</td><td>Green</td><td>SVC is on</td></tr><tr><td>Flashing Green</td><td>SVC activity</td></tr><tr><td>Off</td><td>SVC is off</td></tr><tr><td rowspan="3">3G4G, 3G / 4G</td><td>Green</td><td>3G / 4G service is on</td></tr><tr><td>Flashing Green</td><td>3G / 4G activity</td></tr><tr><td>Off</td><td>3G / 4G service is off</td></tr><tr><td rowspan="3">WiFi</td><td>Green</td><td>WiFi connected</td></tr><tr><td>Flashing Green</td><td>WiFi activity</td></tr><tr><td>Off</td><td>WiFi is off</td></tr><tr><td rowspan="3">DSL LINK/ACT</td><td>Green</td><td>DSL connected</td></tr><tr><td>Flashing Green</td><td>DSL activity</td></tr><tr><td>Off</td><td>DSL not connected</td></tr><tr><td rowspan="3">xDSL</td><td>Green</td><td>VDSL connected</td></tr><tr><td>Amber</td><td>ADSL connected</td></tr><tr><td>Off</td><td>DSL not connected</td></tr><tr><td rowspan="3">BLE</td><td>Blue</td><td>BLE on</td></tr><tr><td>Flashing Blue</td><td>BLE in discovery</td></tr><tr><td>Off</td><td>BLE off</td></tr><tr><td rowspan="2">Signed Firmware1</td><td>Green</td><td>High: Unsigned firmware blocked (default)</td></tr><tr><td>Red</td><td>Low: Unsigned firmware allowed with a warning</td></tr><tr><td>Power supplies and fans</td><td colspan="2">See your device's QuickStart guide for power supply and fan LED information: FortiGate QuickStart Guides.</td></tr></table>


1 See BIOS-level signature and file integrity checking on page 3908 for more information. 



Port LEDs


<table><tr><td>LED</td><td>State</td><td>Description</td></tr><tr><td rowspan="3">Ethernet and SFP</td><td>Solid color</td><td>Connected</td></tr><tr><td>Flashing color</td><td>Transmitting and receiving data</td></tr><tr><td>Off</td><td>No link established</td></tr><tr><td rowspan="3">Speed</td><td>Green</td><td>Connected at maximum speed</td></tr><tr><td>Amber</td><td>Connected at a midrange speed</td></tr><tr><td>Off</td><td>Not connected or connected at minimum speed</td></tr><tr><td rowspan="4">PoE</td><td>Green</td><td>PoE power on or PoE device receiving power</td></tr><tr><td>Amber</td><td>Providing power</td></tr><tr><td>Red</td><td>Connected but not powered</td></tr><tr><td>Off</td><td>PoE power off or no device receiving power</td></tr></table>

# Alarm levels

# Minor alarm

Also called an IPMI non-critical (NC) alarm, it indicates a temperature or power level outside of the normal operating range that is not considered a problem. For a minor temperature alarm, the system could respond by increasing the fan speed. A non-critical threshold can be an upper non-critical (UNC) threshold (for example, a high temperature or a high power level) or a lower non-critical (LNC) threshold (for example, a low power level). 

# Major alarm

Also called an IPMI critical or critical recoverable (CR) alarm, it indicates that the system is unable to correct the cause of the alarm, and that intervention is required. For example, the cooling system cannot provide enough cooling to reduce the temperature. It can also mean that the conditions are approaching the outside limit of the allowed operating range. A critical threshold can also be an upper critical (UC) threshold (such as a high temperature or high power level) or a lower critical (LC) threshold (such as a low power level). 

# Critical alarm

Also called an IPMI non-recoverable (NR) alarm, it indicates that the system has detected a temperature or power level that is outside of the allowed operating range and physical damage is possible. 

# Proxy-related features not supported on FortiGate 2 GB RAM models

As part of improvements to enhance performance and optimize memory usage on FortiGate models with 2 GB RAM or less, FortiOS 7.6.5 and later no longer supports most proxy-related features. For a list of affected models, see the FortiOS 7.6.6 Release Notes. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/e61e331a9447d68c75b62d6045d53724b5603e684f93dffb765ffcf52f9a2bc0.jpg)


FortiGate VMs are not affected by the size of the memory and will continue to support proxy-related features after upgrading to FortiOS 7.4.4 or later. However, it is recommended to have at least 4 GB of RAM for proper operation. 

After upgrade to FortiOS 7.6.5 or later, the following proxy features are no longer supported on impacted devices: 

l Zero Trust Network Access (ZTNA) 

This includes all ZTNA objects and functionality. However, starting with FortiOS 7.6.3, ZTNA tags in IP/MAC-based access control are now supported. For example, users can enable ztna-status, and use ztna-ems-tag and ztna-geo-tag. 

l UTM profile with proxy-based inspection mode, except for email protocols 

l Firewall policy with proxy-based inspection mode, except for email protocols 

l Explicit and transparent proxies 

l Layer 7 Virtual server load balance protocols (HTTP, HTTPS, IMAPS, POP3S, SMTPS and SSL) 

l Proxy-only UTM profiles: 

l Video Filter 

l Inline CASB 

l ICAP 

l Web application firewall (WAF) 

l SSH Filter 

l WAN optimization 

In FortiOS 7.6.0 or later, the following proxy features are no longer supported on impacted devices: 

l Within firewall profile-protocol-options, SSH and MAPI are not supported. 

l Within firewall profile-protocol-options, NNTP is still supported for flow mode, but the splice option is no longer supported. 

l Within firewall ssl-ssh-profile, SSH is not supported. 

FortiOS 7.6.5 brings back proxy-based inspection for email protocols on FortiGate models with 2 GB RAM. 

This covers the following services: 

l SMTP(s) 

l POP3(s) 

l IMAP(s) 

l NNTP 

Firewall policies can once again support proxy-based inspection mode when users select one or more of the above services in the firewall policy. See Proxy-based inspection for email protocols supported on models with 2 GB RAM NEW on page 2042 for details. 

To confirm whether your FortiGate model has 2 GB RAM or less, enter diagnose hardware sysinfo conserve in the CLI. If the total RAM value is below 2000 MB (1000 MB = 1 GB), then your device has 2 GB RAM or less. 

# Upgrading from previous firmware versions

Before starting the upgrade from a firmware version that supports proxy-related features to FortiOS 7.6.5 or later that no longer supports most proxy-related features on FortiGate 2 GB RAM models, it is crucial that you carefully review the following upgrade scenarios. The scenarios provide important information about the upgrade process and its potential impacts. Please proceed with the upgrade only after you fully understand and are comfortable with the conditions and potential outcomes outlined in these upgrade scenarios. 

<table><tr><td>Previous version</td><td>Upon upgrade to FortiOS 7.6.5 or later</td></tr><tr><td>Proxy-based inspection mode is enabled on a firewall policy.</td><td>Proxy-based inspection mode for email protocols is retained. However inspection mode for unsupported protocols is converted to flow mode.</td></tr><tr><td>Proxy-based inspection mode is enabled on a firewall policy with proxy-only UTM profiles, such as WAF applied.</td><td>Inspection mode is converted to flow mode, and the proxy-only UTM profiles are removed. Proxy-only UTM profiles are no longer supported.</td></tr><tr><td>Proxy-related settings are configured on a security profile, such as Content Disarm on an AntiVirus Profile.</td><td>The security profile is converted to flow-based, and the proxy-related setting is no longer available.</td></tr><tr><td>A proxy-only feature, such as ZTNA, explicit proxy or WAN optimization, is enabled.</td><td>The proxy-only configuration is removed.</td></tr><tr><td colspan="2">Before initiating the firmware upgrade process, it is crucial to create a backup of the current working configuration. This step ensures that you have a fallback option in case of any unforeseen issues during the upgrade.
Once you have secured a backup, you can proceed with the upgrade process. After the upgrade has been successfully completed, it is highly recommended to thoroughly review all your policies.
This review process lets you confirm that all the policies that you expect to be in place are present and will function as intended. Ensure any settings that are removed do not impact the security of your firewall policy. See the Best Practices guide for more information.</td></tr></table>

# GUI features not supported on FortiGate 2 GB RAM models

Fortinet has optimized memory usage on physical FortiGate devices with 2 GB of RAM to ensure smooth performance and reliability by adjusting memory used by some GUI features. This change prioritizes device stability and reduces the risk of performance issues. 

# Changes:

l Removed CLI Command: The gui-rest-api-cache command (under config system global) is no longer available. This command was used to enable/disable REST API result caching on FortiGate. 

l Streamlined GUI Pages: The following pages in the Security Fabric section have been removed: 

l Physical Topology 

l Logical Topology 

l Security Rating 

l Security Rating: With Security Rating page removed, security insights no longer show on pages, such as firewall policy, interface, or address object. Security rating event logs are no longer generated. However, PSIRT advisory warnings and critical vulnerability warnings are still visible in the GUI. 

l Visibility in Security Fabric topologies: Since physical FortiGate devices with 2 GB RAM do not support topology features, any downstream physical FortiGate with 2 GB RAM will not appear in the Physical Topology or Logical Topology pages of the upstream root device’s GUI, even if the upstream device has more than 2 GB of RAM. 

To verify the downstream device’s connection, use the following CLI on the upstream FortiGate instead: 

# diagnose sys csf downstream 

l Retired REST API Endpoints: The /api/v2/monitor/system/security-rating/* endpoints are no longer supported. 

These adjustments free up critical memory resources to help your FortiGate device operate more efficiently and reliably and to remain stable under typical workloads. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/ffb609b2ca47577132576ad26057b92a68af826b64ec0442cd221a59351b63e7.jpg)


These changes apply exclusively to physical FortiGate devices with 2 GB of RAM, leaving devices with higher memory unaffected. Specifically, the impacted models are: 

l FortiGate/FortiWiFi 40F and 60F series and their variants 

l FortiGate-Rugged 60F (only the 2 GB versions) 

To confirm whether your FortiGate model has 2 GB RAM, enter diagnose hardware sysinfo conserve in the CLI. If the total RAM value is around 2000 MB (1000 MB = 1 GB), then your device has 2 GB RAM. 

# FGR-70G/70F/70F-3G4G GPIO/DIO module

FortiGate Rugged 70G, 70F, 70F-3G4G include a general purpose input output (GPIO) module, also known as a digital I/O (DIO) module. This module activates a digital output when triggered by a change in any digital input. For example, the digital input can be connected to a cabinet door to monitor the open/close status or low/high voltage status, and the output can be connected to a buzzer. When the DIO module detects a change from open to closed or a voltage change from low to high, it triggers the buzzer. 

CLI for configuring DIO module alarms is available only on FortiGate Rugged 70F and FortiGate Rugged 70F-3G4G devices. 

Use the config system digital-io command to configure the input status for the DIO module to monitor: 

```tcl
config system digital-io  
set input1-detection-mode {default | voltage}  
set input2-detection-mode {default | voltage}  
set output-keep-last-state {enable | disable}  
end 
```

```txt
input1-detection-mode {default | voltage} 
```

Configure the input mode: 

l default: Detect change from open to closed or closed to open. 

l voltage: Detect change from low to high voltage or high to low voltage. 

```txt
output-keep-last-state {enable | disable} 
```

Enable/disable FortiGate to keep the alarm status after a reboot. 

Use the execute digital-io set-output command to configure the output mode when an alarm is triggered, namely, the state of the normally closed to common (NC_COM) output and the normally open to common (NO_COM) output: 

```txt
execute digital-io set-output  
alternating Alternates between default and opposite.  
default NC_COM=closed and NO_COM=open.  
opposite NC_COM=open and NO_COM=open. 
```

Use the diagnose sys digital-io state command to check the input and output status reported by the DIO module: 

```ini
# diagnose sys digital-io state
Input1: mode = default(open/closed) and state = open.
Input2: mode = voltage(low/high) and state = low.
Output: state = default, NO_COM = open, and NC_COM = closed.
output-keep-last-state: enable 
```

New commands are also available to trigger SNMP traps and automation stitches for the DIO module. See SNMP traps and automation-stitch notifications for DIO module on page 3796 for more information. 

For more information about the DIO module, see the FortiGate Rugged 70F Series QuickStart Guide and the Technical Tip: Overview of the Digital Input/Output (DIO) Module in FortiGate Rugged 70F Series community article. 

# Example

In this example, a FortiGate Rugged 70F is configured to monitor the open/close and low/high voltage status of a cabinet door, and the output is connected to a buzzer. When the status of the cabinet door changes, FortiGate triggers the buzzer 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/e4e5f872e49e76ab81cadf1d8ac1149099704008839f6c861dfd4fe2824b48cb.jpg)


# To configure the DIO module alarm:

1. Configure the input-detection mode: 

In this example, the input-detection mode for input1 is set to default and input2 is set to voltage, and the last output state is retained if FortiGate reboots. 

```txt
config system digital-io set input1-detection-mode default set input2-detection-mode voltage set output-keep-last-state enable end 
```

2. Configure the output mode: 

In this example, the output is set to default. When triggered, the output is in a default state with the normally open to common (NO_COM) output being open, and the normally closed to common (NC_COM) 

output being closed. The output is triggered when the DIO module detects a change in the status of the inputs or detects an alarm event. 

```txt
execute digital-io set-output default 
```

3. View the input/output status being reported by the DIO module: 

In this example, the default state of Input1 is open, and the default state of Input2 is low voltage, which means the cabinet door is open, and the voltage is low. 

```makefile
# diagnose sys digital-io state
Input1: mode = default(open/closed), state = open
Input2: mode = voltage(low/high), state = low
Output: state = default, NO_COM = open, NC_COM = closed
output-keep-last-state: enable 
```

4. Close the cabinet door. 

5. View the input/output status being reported by the DIO module: 

The state of Input1 has changed to closed, and the state of Input2 has changed to high voltage. 

```txt
# diagnose sys digital-io state
Input1: mode = default(open/closed), state = closed
Input2: mode = voltage(low/high), state = high
Output: state = default, NO_COM = open, NC_COM = closed
output-keep-last-state: enable 
```

The change in state triggers the buzzer. 

# Default SD-WAN configuration on FortiGate models with two WAN ports NEW

FortiGate models with two WAN ports have the following added to their default configuration: 

l Both WAN ports are set to DHCP mode. 

l An SD-WAN (sd-wan) zone is created, and both WAN ports are added as members. 

l Default firewall policy utilizes the SD-WAN zone. 

l An SLA is created, utilizing IP addresses 1.1.1.1 and 9.9.9.9 for internet connectivity evaluation. 

# To view the default configuration:

1. On a supported device, view the SD-WAN configuration: 

l An SD-WAN (sd-wan) zone is created. 

l The zone members include wan1 and wan2. 

l An SLA (Default_Ping) is created. 

```txt
show system sdwan config system sdwan set status enable config zone 
```

```txt
edit "sd-wan"   
next   
end   
config members edit 1 set interface "wan1" set zone "sd-wan" next edit 2 set interface "wan2" set zone "sd-wan" next   
end   
config health-check edit "Default_Ping" set server "1.1.1.1" "9.9.9.9" set members 0 next   
end   
end 
```

2. View the interface settings for wan1 and wan2 to see the mode is set to DHCP: 

l View settings for wan1: 

```txt
show system interface wan1   
config system interface edit "wan1" set vdom "root" set mode dhcp set allowaccess ping fgfm set type physical set role wan set snmp-index 3 config ipv6 set ip6-mode dhcp set ip6-allowaccess ping end next 
```

l View settings for wan2: 

```txt
show system interface wan2   
config system interface edit "wan2" set vdom "root" set mode dhcp set allowaccess ping set type physical set role wan set snmp-index 4 config ipv6 
```

```txt
setip6-mode dhcp setip6-allowaccess ping end next   
end 
```

3. View the default firewall policy that utilizes the SD-WAN zone. 

```txt
show firewall policy   
configfirewall policy edit1 set uuid 119c2598-b5ab-51f0-2303-861480a28741 set srcintf"lan" set dstintf"sd-wan" set action accept set srcaddr "all" set dstaddr "all" set schedule"always" set service"ALL" set nat enable next   
end 
```

# FortiData

FortiData is a data security product for discovering, classifying, and labeling files with sensitive data within your file storage system. Integration of FortiData with FortiGate lets you configure FortiGate to pass the fingerprint of transferred files to FortiData to check the label of the file. The labeling result is then returned and used for DLP processing in FortiGate policies 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/6f4a2b23f03ce818addd1287095ae862e24dea76a1e78ec50da619ee34ae7ccf.jpg)


Integration requires FortiData 7.6.1 or later and FortiOS 7.6.4 or later. See the FortiData Administration Guide for more information about FortiData. 

Following is a summary of information available to integrate FortiData with FortiOS: 

1. On FortiData, configure a fabric connector to FortiGate, and add FortiGate as an allowed device. See Connecting FortiData to FortiGate on page 119. 

2. On FortiGate, enable FortiData and establish a connection with FortiData. See Connecting to FortiData on page 4042. 

3. On FortiData, discover, classify, and label files with sensitive data in a file storage system. See the FortiData Administration Guide for information. 

4. Configure FortiGate to use the FortiData labels. See FortiData labels on page 2488. 

# Connecting FortiData to FortiGate

On FortiData 7.6.1 or later, configure a fabric connector for FortiGate, identify a TLS certificate, and configure the HTTP2 service. Add FortiGate as an allowed device in FortiData. 

After configuring the fabric connector in FortiData and adding FortiGate as an allowed device, go to FortiGate and complete the connection. See Connecting to FortiData on page 4042. 

# To configure FortiData in the GUI:

1. In FortiData on the Fabric $>$ Connector page, enable security fabric, specify the details of the FortiGate, and click SAVE. 

Fabric Connector 

C Loaded 12:21:38 

Enable Security Fabric 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/afefd3854b3c9e9ec3b4babcd5475c027fdf900f52730e46d5b0f57695a71309.jpg)


FortiGate Root IP Address 

Management IP Adress 

Port 

443 

Authorization Status 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/a7b6e4000f4dd1450c6f639fac75cb505e4661c1866e70d87313d23dc349ee18.jpg)


Pending Authorization 

CANCEL 

SAVE 

The authorization status is shown as Pending Authorized at this point as the FortiGate configuration is not complete yet. 

2. On the System $>$ Certificates page, verify that at least one TLS certificate is listed. FortiData includes a default certificate that you can use. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/52ea05cdb26c90d2083a5207c8b03774372e06a7c89f7c1d56408aaef741db3f.jpg)


3. On the Fabric $>$ HTTP2 Service page, ensure you have selected a valid certificate, which is required for the HTTPS connection between the FortiGate and FortiData. The default certificate will be used if you do not have any custom ones imported. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/700df80c88e03838c1610301c344d081cdcf625382567381a214c6d05a8adbc0.jpg)


# To add FortiGate as an allowed device in the GUI:

1. Go to Fabric $>$ HTTP2 Service. 

2. Under Settings, click ADD DEVICE. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/9c81365d6daab915a48eea174574f01328342b0a312a4f29c05cf9532074ed18.jpg)


3. From the Device Type dropdown list, select FortiGate. 

4. In the IPv4 Address / Ranges field, enter 0.0.0.0/0 to allow all IP addresses, or enter a specific IP or IP range for the FortiGate to restrict access for security reasons. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/163a82ee689e14b5daf70b802affe08bfbd86eeb9bcc91297d96fb5284485978.jpg)


5. From the Associated Scan Policies dropdown list, select the desired scan policy, or create a new one. 

6. Configure any advanced settings as needed to narrow down the file types and size to scan. 

7. Click Save. 

# FortiSASE-Sovereign

# NEW

FortiSASE-Sovereign is Fortinet’s sovereign SASE solution that offers a turnkey, private SASE service that ensures data remains within designated jurisdictions, while giving its customers complete control over their deployment locations, features, and infrastructure. See the FortiSASE-Sovereign Architecture Guide for more information. 

FortiOS 7.6.5 and later supports FortiSASE-Sovereign licensing bundles for the FortiGate 91G and 901G devices. 

After applying the FortiSASE-Sovereign license in FortiOS, the following restrictions apply: 

l The Policy & Objects pane is restricted in the GUI, and the config firewall command is restricted in the CLI. 

l The restore option is restricted in the GUI, and the exec restore command is restricted in the CLI. 

With the FortiSASE-Sovereign license installed and activated, go to the FortiSASE-Sovereign portal to complete the onboarding process. See Log on to FortiSASE-Sovereign for more information. Completion of the FortiSASE-Sovereign onboarding process enables sovereign SASE in FortiOS and further restricts the FortiOS GUI and CLI: 

l All administrator sessions are logged out of FortiOS. 

l The Network Interfaces pane becomes read-only in the GUI. 

l Configurations can no longer be restored to FortiOS using the GUI and CLI. 

After applying the license and completing the FortiSASE-Sovereign onboarding process, use FortiSASE-Sovereign to manage FortiGate configurations. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/3cbcbd0179f3b72f554f589368ba9ea588353a6a4fc5e5be83dd27aa03b5b16e.jpg)


Do not manually enable sovereign SASE in FortiOS because it will cause the FortiSASE-Sovereign onboarding process to fail. 

config system sov-sase set status enable end 

# Enabling FortiSASE-Sovereign

# To enable FortiSASE-Sovereign in the GUI:

1. In FortiOS, apply the FortiSASE-Sovereign license. 

2. Verify the license is activated by going to System $>$ FortiGuard to see the Fortinet Sovereign SASE license status. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/176bea7b4e0e4536953c5f26a1085d18dc5e97c872cb0a3c73dabeb93ef32aa9.jpg)


3. In the FortiSASE-Sovereign portal, complete the onboarding process. See Log on to FortiSASE-Sovereign for more information. 

The onboarding process enables sovereign SASE on FortiOS. 

All admin sessions are logged out of FortiOS, and a confirmation dialog box is displayed: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/e6bf0a0696b1d609037a78832d2e9f817426d4774c7ff78bf54641b1fbf09c26.jpg)


4. In FortiOS, click Confirm. 

The FortiOS GUI and CLI become restricted. 

5. Use FortiSASE-Sovereign portal for FortiGate configuration. 

# To enable FortiSASE-Sovereign in the CLI:

1. In FortiOS, apply the FortiSASE-Sovereign license. 

2. In the FortiSASE-Sovereign portal, complete the onboarding process. See Log on to FortiSASE-Sovereign for more information. 

The onboarding process enables sovereign SASE on FortiOS. 

```txt
config system sov-sase set status enable end 
```

All admin sessions are logged out of FortiOS, and the CLI becomes read-only, except for the following commands: 

```txt
config system cloud-service  
config system sdn-vpn  
config system sov-sase 
```

# Disabling FortiSASE-Sovereign

Disabling sovereign SASE forces a factory reset of the FortiGate. 

# To disable FortiSASE-Sovereign:

```txt
config system sov-sase set status disable   
end   
Sovereign SASE status will be disabled and the system will be reset to factory default state. Do you want to continue? 
```

# FortiTelemetry

FortiTelemetry provides information about the SaaS user experience based on application and network performance. FortiTelemetry agents send raw application-level and network-level metrics to FortiTelemetry Cloud for data analysis. Based on its analytics, FortiTelemetry Cloud returns to the FortiGate acting as a FortiTelemetry Controller two additional metrics: application experience score and application failure rate. FortiTelemetry Controller presents the metrics on FortiTelemetry monitor pages. 

A FortiTelemetry deployment consists of one FortiGate hardware model acting as FortiTelemetry Controller and one or more FortiTelemetry agents: 

l The FortiTelemetry Controller manages the agents by onboarding them to the Security Fabric, managing telemetry profiles and policies, and providing monitoring tools to give administrators a view of application metrics and statistics. 

l FortiTelemetry agents are on-premise FortiGate-integrated telemetry agents that continuously emulate, monitor, and detect performance metrics across SaaS applications without any user 

intervention or involvement. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/582107e4d04bfc3d30fc0a28812b1f3cabe6fb5988dd46db4b816d197e4a7d33.jpg)


Following is a summary of information available to deploy and configure FortiGate acting as a FortiTelemetry Controller: 

1. Configure a FortiGate hardware model to act as a FortiTelemetry Controller. See Configuring a FortiTelemetry Controller on page 125. 

2. Deploy FortiTelemetry agents. See the FortiTelemetry Administration Guide for details. 

3. On the FortiTelemetry Controller: 

a. Authorize automatically discovered FortiTelemetry agents. See Connecting to FortiTelemetry agents on page 4037. 

A telemetry address object is automatically created for each authorized FortiTelemetry agent. 

b. View telemetry addresses, and optionally create telemetry address groups. See Telemetry addresses and address groups on page 1919. 

c. Create a telemetry profile. See Creating telemetry profiles on page 2255. 

d. Create a Telemetry firewall policy, select telemetry addresses or address groups, and select the telemetry profile. See Telemetry policy on page 1753. 

e. Add a FortiTelemetry monitor to view the collected information. See Adding FortiTelemetry monitors on page 196. 

f. Enable system event logs for FortiTelemetry. See FortiTelemetry events on page 4440. 

For details about FortiOS CLI commands that can be used to configure the FortiTelemetry Controller, see Config CLI commands. 

For details about FortiOS CLI commands that can be used to view different properties related to FortiTelemetry, see Get and Diagnose commands. 

# Configuring a FortiTelemetry Controller

An on-premise FortiGate hardware model running FortiOS 7.6.3 or later can be configured to act as a FortiTelemetry Controller. For information about requirements, see the FortiTelemetry Administration Guide. 

You must supply and maintain the certificates used by FortiTelemetry Windows agents because they are not included by default. 

# To prepare a certificate:

1. Create a certificate authority (CA) certificate using your preferred certificate authority. 

l For details about creating a local CA certificate and user certificate using FortiAuthenticator, see Local CAs and End entities, respectively. 

l For details about creating a local CA certificate and user certificate using XCA, see Creating certificates with XCA on page 3886. 

l For details about creating a local CA certificate and user certificate using Windows Server with Active Directory Certificate Services (AD CS), see Implement and manage Active Directory Certificate Services. 

2. Upload the CA certificate on the FortiGate acting as FortiTelemetry Controller: 

a. Go to System $>$ Certificates. 

b. Click Create/Import $>$ CA Certificate. 

c. Select Type as File, and then upload the CA certificate. 

d. Click OK. Once uploaded, you will see the certificate under Remote CA Certificate. 

3. Using your certificate authority, create a user certificate, so you can import the certificate file to the Windows OS local machine that is hosting the FortiTelemetry Windows agent. The private key information is required, and the user certificate should be of the PFX or p12 file type. See the FortiTelemetry Administration Guide for details. 

# To configure the FortiTelemetry Controller:

1. Enable FortiTelemetry, and specify a data port: 

Although specified, the data port is not currently used but reserved for a future use. 

```txt
config system global set telemetry-controller enable set telemetry-data-port 35246 end 
```

2. Configure the retry interval for FortiTelemetry Cloud and the CA certificate used to validate the identity of the FortiTelemetry Windows agent: 

```txt
config telemetry-controller global  
set region global  
set retry-interval 60  
set telemetry-ca-certificates "CA_Cert_1"  
end 
```

3. Enable telemetry feature visibility in the GUI: 

```txt
config system settings set gui-fortitelemetry enable end 
```

4. Include fabric in the FortiGate interface allowaccess, and enable automatic discovery of FortiTelemetry agents: 

This example is for port2. 

```txt
config system interface edit "port2" set ip 192.168.253.99 255.255.255.0 set allowaccess ping https ssh snmp http telnet fabric set telemetry-discover enable next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/161968b9286df218ec18f893202f2a28e0f6dd0f6885f868993adc3073378377.jpg)


Ensure that the interface has an IP address configured when including fabric in the interface allowaccess setting. 

# Dashboards and Monitors

FortiOS includes predefined dashboards so administrators can easily monitor device inventory, security threats, traffic, and network health. You can customize the appearance of a default dashboard to display data pertinent to your Security Fabric or combine widgets to create custom dashboards. Many dashboards also allow you to switch views between Fabric devices. 

Each dashboard contains a set of widgets that allow you to view drilldown data and take actions to prevent threats. Use widgets to perform tasks such as viewing device inventory, creating and deleting DHCP reservations, and disconnecting dial-up users. You can add or remove widgets in a dashboard or save a widget as a standalone monitor. 

Monitors display information in both text and visual format. Use monitors to change views, search for items, view drilldown information, or perform actions such as quarantining an IP address. FortiView monitors for the top categories are located below the dashboards. All of the available widgets can be added to the tree menu as a monitor. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/24b986c519fa0595509eae4b44e433e493b8f1fdab85dd80b47257479c1525f4.jpg)


# Using dashboards

You can combine widgets to create custom dashboards. You can also use the dropdown in the tree menu to switch to another device in the Security Fabric. 

# To create a new dashboard:

1. Under Dashboard, click the Add Dashboard button. The Add Dashboard window opens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/cacf1da00bc0d6cfc0afdd10153d41596eaf6c5e5bf5136bf3303f77f63cb0b1.jpg)


2. Enter a name in the Name field and click OK. The new dashboard opens. 

# To add a widget to a dashboard:

1. In the tree menu, select a dashboard. 

2. In the banner, click Add Widget. The Add Dashboard Widget pane opens. 

3. Click the Add button next to the widget. You can use the Search field to search for a widget. Enable Show More to view more widgets in a category. 

4. Configure the widget settings, then click Add Widget. 

5. Click Close. 

6. (Optional) Click and drag the widget to the desired location in the dashboard. 

# To edit a dashboard:

1. Click the Actions menu next to the dashboard and selectEdit Dashboard. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/ed89ef25222a0bb30e39ace55910af221127968cbac5deb07efd3c3dadf444af.jpg)


2. Edit the dashboard and click OK. 

# To delete a dashboard:

1. Click the Actions menu next to the dashboard and select Delete Dashboard. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/5e88c82e4527e9fb5d5e70d9bcdf1309b501fde213ffe46656fc6508fda8376e.jpg)


2. Click Delete Dashboard . The Confirm dialog opens. 

3. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/b246a6f3a346b3174a57d050d6a72db38eb6bfeee1784dbd669d047d0aacf51e.jpg)


You cannot delete the Status dashboard. 

# To switch to another device in the Security Fabric:

1. In the tree menu, click the device name and select a Fabric device from dropdown. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/a03fad949caa9247c180cd44ab1652fa7ee89d71c95b5a1c7a75c43b861be0da.jpg)


# Using widgets

You can convert a widget to a standalone monitor, change the view type, configure tables, and filter data. 

# To save a dashboard widget as a monitor:

1. Hover over the widget and click Expand to full screen. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/77004cd3c79bfe36c5d9b8d8783329a20d8e7c7a8c1a68fedcd4afc1334ada44.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/955622b0b05c9c52fdc33f2c34516c5e9f2661d27be4cbbaac74a76a0c765c71.jpg)


Full screen mode is not supported in all widgets. 

2. In the widget, click Save as Monitor. The Add Monitor window opens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/76afd04d91dc25cbce58719393ab5b1eafe99918b7025af2fe5a244cd256515c.jpg)


3. (Optional) Enter a new name for the monitor in the Name field. 

4. Click OK. 

# To view the widget settings:

1. Click the menu dropdown at the right side of the widget and select Settings. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/af92597e9e7e94c4c496de8e1bdbae9cdd86f3075f8a296252b1e45c99b80478.jpg)


2. Configure the widget settings and click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/6117d2a38f40625d0c11e6dd229484fb0ca5bf2b4fa519d0403522181b5236f9.jpg)


The settings will vary depending on the widget. 

# To configure a table in the widget:

1. Hover over the left side of the table header and click Configure Table. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/b30917a53b7fbb2edca5af32a0762dc412548c8c0768dffac5a21062bd5fc869.jpg)


2. Configure the table options: 

<table><tr><td>Option</td><td>Description</td></tr><tr><td>Best Fit Columns</td><td>Resizes all of the columns in a table to fit their content.</td></tr><tr><td>Reset Table</td><td>Reset the table to the default view.</td></tr><tr><td>Export</td><td>Export the table data to a CSV or JSON file. Only available for applicable tables.</td></tr><tr><td>Select Columns</td><td>Adds or removes columns from the view.</td></tr></table>

3. Click Apply. 

# To filter or configure a column in a table:

1. Hover over a column heading, and click Filter/Configure Column. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/aab18cbc320c7906c4cd7de5079ea64ef5b8b917806259a7c79abb6e533eb443.jpg)


2. Configure the column options. 

<table><tr><td>Option</td><td>Description</td></tr><tr><td>Resize to Contents</td><td>Resizes the column to fit the content.</td></tr><tr><td>Group by this Column</td><td>Groups the table rows by the contents in the selected column.</td></tr></table>

3. Click Apply. 

4. To filter a column, enter a value in the Filter field, and click Apply. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/a932e428e15cf5f688a3f17e9e76c0e47d4ed1aab00161fbbbe4db0ee84dc9ad.jpg)


Filtering is not supported in all widgets. 

# Widgets

Dashboards are created per VDOM when VDOM mode is enabled. For information about VDOM mode, see Virtual Domains on page 3542. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/0d28044c91524ef72a5c9cf8c839f01e0d2e585a0dd259c8463bc0aee74f57af.jpg)


Some dashboards and widgets are not available in Multi-VDOM mode. 

The following table lists the available widgets in VDOM mode: 

<table><tr><td>Category</td><td>Widgets</td></tr><tr><td>FortiView</td><td>·FortiView Application Bandwidth
·FortiView Applications
·FortiView Cloud Applications
·FortiView Destination Interfaces
·FortiView Destination Owners
·FortiView Destinations
·FortiView Policies
·FortiView Proxy Applications
·FortiView Proxy Destinations
·FortiView Proxy Policies
·FortiView Proxy Sessions
·FortiView Proxy Sources
·FortiView Sessions
·FortiView Source Interfaces
·FortiView Sources
·FortiView VPN
·FortiView Web Categories
·FortiView Web Sites
·FortiView ZTNA Servers
·FortiView Countries/Regions
·FortiView Destination Firewall Objects
·FortiView Interface Pairs
·FortiView Search Phrases
·FortiView Servers
·FortiView Source Firewall Objects
·FortiView Sources - WAN
·FortiView Traffic Shaping</td></tr><tr><td>Security Fabric</td><td>·Fabric Connector
·FortiGate Cloud
·FortiTelemetry</td></tr><tr><td></td><td>·Security Fabric Status</td></tr><tr><td>Network</td><td>·DHCP
·DNS
·Interface Bandwidth
·IP Pool Utilization
·IPsec
·Load Balance
·Routing
·SD-WAN
·Top IP Pools by Assigned IPs</td></tr><tr><td></td><td>The Interface Bandwidth widget can monitor a maximum of 25 interfaces.</td></tr><tr><td>System</td><td>·Administrators
·Botnet Activity
·HA Status
·License Status
·System Information
·Top System Events
·Virtual Machine</td></tr><tr><td>Resource Usage</td><td>·CPU Usage
·Disk Usage
·Log Rate
·Logs Sent
·Memory Usage
·Session Rate
·Sessions</td></tr><tr><td>Security</td><td>·Advanced Threat Protection Statistics
·Assets - Vulnerabilities
·Compromised Hosts
·FortiSandbox Files
·Quarantine
·Top Endpoint Vulnerabilities
·Top Failed Authentication
·Top Threats
·Top Threats - WAN</td></tr><tr><td>User &amp;Authentication</td><td>·Assets
·Assets - FortiClient
·Firewall Users
·FortiGuard Quota
·Identities
·Matched Devices
·Top Admin Logins
·Top Cloud Users</td></tr><tr><td>WiFi</td><td>·Channel Utilization
·Clients By FortiAP
·FortiAP Status
·Historical Clients
·Interfering SSIDs
·Login Failures
·Rogue APs
·Signal Strength
·Top WiFi Clients</td></tr></table>

# Viewing device dashboards in the Security Fabric

Use the device dropdown to view the dashboards in downstream Fabric devices. You can also create dedicated device dashboards or log in and configure Fabric devices. 

To view the dashboards in Fabric devices, click the device dropdown at the left side of the page, and select a device from the list. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/02aeb769fa726d53c7292df812ff7494f0737c14bf673c077c9e37f933169ce2.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/5a1732e62155842f56b36e1322bddee5773ef53e2cde5bbe0b03452ee4c97005.jpg)


The device dropdown is available in the Status, Security, Network, Assets & Identities, and WiFi dashboards. You can also enable the dropdown when you create a dashboard. 

To log in to or configure a Fabric device, hover over the device name until the device dialog opens and then select Login or Configure. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/7cf92b77dfee330e2ab8b23d587ef84c9e8f3b1073262b5568e36d2d84d2c9fe.jpg)


# Creating a fabric system and license dashboard

Create a dashboard summary page to monitor all the Fabric devices in a single view. You can use this dashboard to monitor aspects of the devices such as system information, VPN and routing. 

# Example

The following image is an example of a Fabric System & License dashboard to monitor the System Information, Licenses, and Memory usage for Branch_Office_01 and Branch_Office_02. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/db2756e41a9aa2816a02017a942759376e9ef47dacc2740988d934460a46763e.jpg)


# To create a system dashboard:

1. Click the Add Dashboard button. The Add Dashboard window opens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/a414f27e19a33586ae355c6b9564e12408fe0018fa2d1c4b62cde3f8967577c9.jpg)


2. In the Name field, enter a name such as Fabric System & Licenses, and click OK. The new dashboard appears. 

3. In the banner, click Add Widget. The Add Dashboard Widget window opens. You can use the Search field to search for a specific widget (for example, License Status, System Information, and Memory Usage). 

4. Click the Add button next to widget. The Add Dashboard Widget window opens. 

5. In the Fabric member area, select Specify and select a device in the Security Fabric. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/b8eb4a7c68dfe7517108c7653f5a7f46ae98cad09804b3ee728237ce7cffb1b0.jpg)


6. Click Add Widget. The widget is added to the dashboard. Repeat this step for all the devices you want to view in the dashboard. 

7. (Optional) Arrange the widgets in the dashboard by Fabric device. 

# Dashboards

A dashboard is a collection of widgets that show the status of your devices, network, and Security Fabric at a glance. Widgets are condensed monitors that display a summary of the key details about your FortiGate pertaining to routing, VPN, DHCP, devices, users, quarantine, and wireless connections. 

The following dashboards are included in the dashboard templates: 

<table><tr><td>Dashboard</td><td>Default Template</td><td>Use these widgets to:</td></tr><tr><td>Status</td><td>· Comprehensive
· Optimal</td><td>· View the device serial number, licenses, and administrators
· View the status of devices in the security fabric
· Monitor CPU and Memory usage
· Monitor IPv4 and IPv6 sessions
· View VMs and Cloud devices</td></tr><tr><td>Security</td><td>·Optimal</td><td>·View compromised hosts and host scan summary
·View top threats and vulnerabilities</td></tr><tr><td>Network</td><td>·Optimal</td><td>·Monitor DHCP clients
·Monitor IPsec VPN connections
·Monitor current routing table
·Monitor SD-WAN status</td></tr><tr><td>Assets &amp; Identities</td><td>·Optimal</td><td>·View users and devices connected to the network
·Identify threats from individual users and devices
·View FortiGuard and FortiClient data
·Monitor traffic bandwidth over time</td></tr><tr><td>WiFi</td><td>·Comprehensive
·Optimal</td><td>·View FortiAP status, channel utilization, and clients
·View login failures and signal strength
·View the number of WiFi clients</td></tr></table>

# Resetting the default dashboard template

You can use the GUI to change the default dashboard template. The Optimal template contains a set of popular default dashboards and FortiView monitors. The Comprehensive template contains a set of default dashboards as well as all of the FortiView monitors. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/dc8aeea2b8a187ce723342e3aec1b1c72476327c5bf293d33e8eb973a72448ad.jpg)


Resetting the default template will delete any custom dashboards and monitors, and reset the widget settings. 

# To reset all dashboards:

1. Click the Actions menu next to Add Dashboard or Add Monitor and click Reset All Dashboards. The Dashboard Setup window opens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/0be78ab830b7c7d5bad07c5da15a95ddc207ca9ccd2969cec151bd29680c5346.jpg)


2. Select Optimal or Comprehensive and click OK. 

# Status dashboard

The Status dashboard provides an overview of your FortiGate device and the devices in your Security Fabric. If your FortiGate is a virtual machine, information about the virtual machine is also displayed in the dashboard. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/6db8a2c9f9f317f03e25df6027d616c749cc944289d537e9a659643889aec13c.jpg)


# Updating system information

The System Information widget contains links to the Settings module where you can update the System Time, Uptime, and WAN IP. 

A notification will appear in the Firmware field when a new version of FortiOS is released. Click Update firmware in System $>$ Firmware & Registration to view the available versions and update FortiOS. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/a3dc5f67521d4f909a06774a41457b1a18fae00793f978c006b365547bbd2f29.jpg)


# Viewing Fabric devices

The Security Fabric widget provides a visual overview of the devices connected to the Fabric and their connection status. Hover of a device icon to view more information about the device. 

Click a device in the Fabric to: 

l View the device in the physical or logical topology 

l Register, configure, deauthorize, or log in to the device 

l Open Diagnostics and Tools 

l View the FortiClient Monitor 

These options will vary depending on the device. 

Click Expand & Pin hidden content to view all the devices in the Fabric at once. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/523797fddc60da6a8fdf01104bbad928ce01dfa52ccb8ce4fac44b7526aacc65.jpg)


# Viewing administrators

The Administrators widget displays the active administrators and their access interface. Click the username to view the Active Administrator Sessions monitor. You can use the monitor to end an administrator's session. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/d385f1d40299b9929290ecdfd52925981a7e7e17193ff8b10e5072f3cd9256fa.jpg)


If the GUI is using the default HTTPS certificate, a warning is shown where you can download the HTTPS CA certificate or change the HTTPS server certificate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/c710685fb3fdd9760c8758bf5d7b5448d5a666efac7c572db25d44cc61b3ab0c.jpg)


# Viewing logs sent for remote logging source

The Logs Sent widget displays chart for remote logging sources (FortiAnalyzer, FortiGate Cloud, and FortiAnalyzer Cloud) sent daily. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/d3b262b1675e8c5733b5fc285014debe85277005b2f6929059068c720f81d980.jpg)


# Resource widgets

The resource widgets show the current usage statistics for CPU, Memory, and Sessions. 

Click the CPU monitor to show the per core CPU usage. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/b330cbf342ba712305d7116f16d7c967fe6ee441666103d35294a5d5f02602a1.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/d038b2033538a4e75d28383f001a88112add0ee7484c2992a32bdf40a0b8b7bb.jpg)


You can switch between IPv4, IPv6, or $I P v 4 + I P v 6$ in the Sessions monitor. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/b8b74a235d225982178faa67cf9f31497c5979e665e440e8d85b56134f72c322.jpg)


# Security dashboard

The widgets in the Security dashboard provide a snapshot of the current threats and vulnerabilities targeting your Security Fabric. 

The Security dashboard contains the following widgets: 

<table><tr><td>Widget</td><td>Description</td></tr><tr><td>Compromised Hosts by Verdict</td><td>Shows the session information for a compromised host. See Viewing session information for a compromised host on page 140.</td></tr><tr><td>Top Threats by Threat Level</td><td>Shows the top traffic sessions aggregated by threat.
You can expand the widget to view drilldown information about the Threat, Threat Category, Threat Level, Threat Score and Sessions.</td></tr><tr><td>Assets - Vulnerabilities</td><td>Shows a summary of asset vulnerabilities.</td></tr></table>

# Viewing session information for a compromised host

You can use the Compromised Hosts by Verdict widget to view the session information for a compromised host. 

# To view session information for a compromised host in the GUI:

1. Go to Dashboard $>$ Security and expand the Compromised Hosts by Verdict widget. 

<table><tr><td>Source</td><td>Device</td><td>Verdict</td><td>Threats</td><td>Endpoint ID</td><td>Last Detected Time</td></tr><tr><td>10.200.1.7</td><td>c4:57;6e:61;38:40</td><td>Compromised</td><td>1</td><td>1092</td><td>2023/05/17 10:14:39</td></tr><tr><td>10.200.1.20</td><td>00:14:c2:c9:88:67</td><td>Compromised</td><td>1</td><td>1133</td><td>2023/05/17 10:12:34</td></tr><tr><td>10.100.94.16</td><td>00:0c:29:13:63:4c</td><td>Compromised</td><td>1</td><td>1115</td><td>2023/05/17 10:02:15</td></tr><tr><td>10.200.1.10</td><td>00:14:c2:ab:bd:ac</td><td>Compromised</td><td>1</td><td>1136</td><td>2023/05/17 10:15:28</td></tr><tr><td>10.200.1.11</td><td>00:03:93:bf:1e:aa</td><td>Compromised</td><td>1</td><td>1105</td><td>2023/05/17 10:15:49</td></tr><tr><td>10.200.1.21</td><td>00:06:5b:cf:4f:21</td><td>Compromised</td><td>1</td><td>1134</td><td>2023/05/17 10:12:54</td></tr><tr><td>10.200.1.13</td><td>00:14:c2:d8:01:a8</td><td>Compromised</td><td>1</td><td>1112</td><td>2023/05/17 10:16:21</td></tr><tr><td>10.200.1.6</td><td>00:15:00:e8:27:25</td><td>Compromised</td><td>1</td><td>1088</td><td>2023/05/17 10:14:18</td></tr><tr><td>10.200.1.17</td><td>00:06:5b:74:8e:86</td><td>Compromised</td><td>1</td><td>1126</td><td>2023/05/17 10:11:39</td></tr><tr><td>10.200.1.15</td><td>00:04:1f:60:51:ee</td><td>Compromised</td><td>1</td><td>1120</td><td>2023/05/17 10:11:04</td></tr><tr><td>10.200.1.3</td><td>00:0c:29:c3xbd7</td><td>Compromised</td><td>1</td><td>1075</td><td>2023/05/17 10:13:28</td></tr><tr><td>10.200.1.18</td><td>00:04:1fc:4:9d:7c</td><td>Compromised</td><td>1</td><td>1130</td><td>2023/05/17 10:11:58</td></tr><tr><td>10.200.1.2</td><td>00:03:93:26:6ca3</td><td>Compromised</td><td>1</td><td>1073</td><td>2023/05/17 10:13:08</td></tr><tr><td>10.200.1.12</td><td>00:0c:29:40:45:d2</td><td>Compromised</td><td>1</td><td>1109</td><td>2023/05/17 10:16:04</td></tr><tr><td>10.100.94.11</td><td>00:0c:29:85:84:22</td><td>Compromised</td><td>1</td><td>1101</td><td>2023/05/17 10:08:22</td></tr></table>

2. Double-click a compromised host to view the session information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/35b93ddb6710d5bcefd160d56795e5718743efcea11a69cbb3ea32d744d56add.jpg)


3. Select a session then click View session logs to view the session logs. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/82a1c4c66806b853197c66c0481aae96370fec8382dc048e4f6e2dd872b580b2.jpg)


# Network dashboard

The widgets in the Network dashboard show information related to networking for this FortiGate and other devices connected to your Security Fabric. Use this dashboard to monitor the status of Routing, DHCP, SD-WAN, IPsec and Agentless VPN tunnels. All of the widgets in the Network dashboard can be expanded to full screen and saved as a monitor. 

The Network dashboard contains the following widgets: 

<table><tr><td>Widget</td><td>Description</td></tr><tr><td>Static &amp; Dynamic Routing</td><td>Shows the static and dynamic routes currently active in your routing table. The widget also includes policy routes, BGP neighbors and paths, and OSPF neighbors.
See Static &amp; Dynamic Routing monitor on page 142.</td></tr><tr><td>DHCP</td><td>Shows the addresses leased out by FortiGate's DHCP servers. See DHCP monitor on page 145.</td></tr><tr><td>SD-WAN</td><td>Shows a summary of the SD-WAN status, including ADVPN shortcut</td></tr><tr><td></td><td>information.</td></tr><tr><td>IPsec</td><td>Shows the connection statuses of your IPsec VPN site to site and dial-up tunnels. See IPsec monitor on page 146.</td></tr><tr><td>IP Pool Utilization</td><td>Shows IP pool utilization.</td></tr></table>

# Static & Dynamic Routing monitor

The Static & Dynamic Routing monitor displays the routing table on the FortiGate, including all static and dynamic routing protocols in IPv4 and IPv6. You can also use this monitor to view policy routes, BGP neighbors and paths, and OSPF neighbors. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/7e1d92bd45d6019672ec8cf0ba9cc7b5070699ceb11d590114720eb3b9de457e.jpg)


# To view the routing monitor in the GUI:

1. Go to Dashboard $>$ Network. 

2. Hover over the Routing widget, and click Expand to Full Screen. The Routing monitor is displayed. 

3. To view policy routes, click the monitors dropdown at the top of the page and select Policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/8df04df2a467c72d951c377bbbc7fba2123c1ed7b98f3aa051215d3888867e88.jpg)


4. To view neighbors and paths, click the monitors dropdown and select the required neighbor or path type. 

For example: 

# l BGP Neighbors

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/fd61292ad2cdc5d783cab07017de3494f582d6eec495bf3f543e499c6bb699c9.jpg)


# l BGP Paths

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/63190a26fa41d6e17593cef956a729da07e5e5dea687dd56b069ce3db9a63f77.jpg)


# 5. To filter a column:

a. Hover over the column heading, and click the Filter/Configure Column icon. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/6d1ea7f56cf58469e67feac0633ba09c93c57ecbc1c020d1d0bf30c4e0bfd240.jpg)


b. Configure the filter, then click Apply. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/72be1e39ce4715e3073fa42c107cca67f7d3900fd713a52798bd58f425c382ed.jpg)


6. (Optional) Click the Save as Monitor button to save the widget as monitor. 

# To look up a route in the GUI:

# 1. Click Route Lookup.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/70ddeb13aa0ed9d4edb9acdbbbe5cf8d56322c035b3d61ac91cdc1fb682cada9.jpg)


2. Enter an IP address in the Destination field. 

3. Configure the remaining options as needed, then click OK. 

The matching route is highlighted on the Routing monitor. 

# To view the routing table in the CLI:

```txt
get route info routing-table all 
```

# Sample output:

```txt
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP  
O - OSPF, IA - OSPF inter area  
N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2  
E1 - OSPF external type 1, E2 - OSPF external type 2  
i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area  
* - candidate default  
Routing table for VRF=0  
S* 0.0.0.0/0 [1/0] via 10.0.10.1, To-HQ-A  
[1/0] via 10.0.12.1, To-HQ-MPLS  
[1/0] via 10.10.11.1, To-HQ-B  
[1/0] via 10.100.67.1, port1  
[1/0] via 10.100.67.9, port2  
C 10.0.10.0/24 is directly connected, To-HQ-A  
C 10.0.10.2/32 is directly connected, To-HQ-A  
C 10.0.11.0/24 is directly connected, To-HQ-B  
C 10.0.11.2/32 is directly connected, To-HQ-B  
C 10.0.12.0/24 is directly connected, To-HQ-MPLS  
C 10.0.12.2/32 is directly connected, To-HQ-MPLS  
C 10.1.0.0/24 is directly connected, port3  
C 10.1.0.2/32 is directly connected, port3  
C 10.1.0.3/32 is directly connected, port3  
C 10.1.100.0/24 is directly connected, vsw.port6 
```

# To look up a firewall route in the CLI:

```txt
diagnose firewall proute list 
```

Sample output: 

```txt
list route policy info(vf=root):  
id=1(0x01) dscp_tag=0xfc 0xfc flags=0x0 tos=0x00 tos_mask=0x00 protocol=0 sport=0-0 iif=15(Branch-HQ-A) dport=0-65535 path(1) oif=15(Branch-HQ-A)  
source wildcard(1): 0.0.0.0/0.0.0.0  
destination wildcard(1): 0.0.0.0/0.0.0.0  
hit_count=0 last_used=2023-05-10 13:04:05  
id=2(0x02) dscp_tag=0xfc 0xfc flags=0x0 tos=0x00 tos_mask=0x00 protocol=0 sport=0-0 iif=16(Branch-HQ-B) dport=0-65535 path(1) oif=16(Branch-HQ-B)  
source wildcard(1): 0.0.0.0/0.0.0.0  
destination wildcard(1): 0.0.0.0/0.0.0.0  
hit_count=0 last_used=2023-05-10 13:04:05  
id=3(0x03) dscp_tag=0xfc 0xfc flags=0x0 tos=0x00 tos_mask=0x00 protocol=0 sport=0-0 iif=17(HQ-MPLS) dport=0-65535 path(1) oif=17(HQ-MPLS)  
source wildcard(1): 0.0.0.0/0.0.0.0  
destination wildcard(1): 0.0.0.0/0.0.0.0  
hit_count=0 last_used=2023-05-10 13:04:05 
```

# DHCP monitor

The DHCP monitor shows all the addresses leased out by FortiGate's DHCP servers. You can use the monitor to revoke an address for a device, or create, edit, and delete address reservations. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/bf3e45366194339de8b83649b0300f5a2f2f192e94be51fb0b1dea1e87dc0e37.jpg)


# To view the DHCP monitor:

1. Go to Dashboard $>$ Network. 

2. Hover over the DHCP widget, and click Expand to Full Screen. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/03ffbb04ac50ad546edb3a39d6a9a5e662feecaf8ff4ada2e08840953bf14bb1.jpg)


To filter or configure a column in the table, hover over the column heading and click the Filter/Configure Column button. 

# To revoke a lease:

1. Select a device in the table. 

2. In the toolbar, click Revoke, or right-click the device, and click Revoke Lease(s). The Confirm page is displayed. 

# 3. Click OK.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/fb90709087ec710220571186e77c4992713e1f81c2dc4e678f8fe61eb84dc71b.jpg)


A confirmation window opens only if there is an associated address reservation. If there is no address, the lease will be removed immediately upon clicking Revoke. 

# To create a DHCP reservation:

1. Select a server in the table. 

2. In the toolbar, click Reservation $>$ Create DHCP Reservation, or right-click the device and click Create DHCP Reservation. The Create New DHCP Reservation page is displayed. 

3. Configure the DHCP reservation settings. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/771726f2e423adac55104c50cadf943b911b8e90f7ab81d4534098ba8428e7af.jpg)


# 4. Click OK.

# To view top sources by bytes:

1. Right-click a device in the table and click Show in FortiView. The FortiView Sources by Bytes widget is displayed. 

# To view the DHCP lease list in the CLI:

# execute dhcp lease-list 

# IPsec monitor

The IPsec monitor displays all connected Site to Site VPN, Dial-up VPNs, and ADVPN shortcut tunnel information. It also includes pie charts for tunnel status and uptime, filters, and quick access to several tools. You can use the monitor to bring a phase 2 tunnel up or down or disconnect dial-up users. A notification appears in the monitor when users have not enabled two-factor authentication. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/f36551d907e78941d772eed13a9123c5d5cf644b63d5829319c56090b40b4ab5.jpg)


# To access the IPsec monitor in the GUI:

1. Use one of the following methods: 

a. Go to Dashboard $>$ Network and hover over the IPsec widget, and click Expand to Full Screen. A warning appears when an unauthenticated user is detected. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/cc303ad9bddca3da843cf25b246a0af148492518673b88b564d54706499954db.jpg)


To filter or configure a column in the table, hover over the column heading and click the Filter/Configure Column button. 

b. Go to VPN > VPN Tunnels and click View tunnel connections. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/030147e818577671c0ccfa051639035f9771da6149e65211070fcc4814d86f7d.jpg)


2. Hover over a record in the table. A tooltip displays the Phase 1 and Phase 2 interfaces. A warning appears next to a user who has not enabled two-factor authentication. 

3. Click each pie chart to filter its information. 

For example, in the VPN tunnel pie chart, click the green pie or Hub-1. A filter icon displays beside VPN tunnel, the filter text displays in the Search bar, and the table displays the filtered results too. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/1eb8f7d0239f01ea8c441da683769ab2b0db95c002b2cf8a4e27a10659077ca6.jpg)


Clear the filter by clicking the filter icon beside VPN tunnel or clicking an X in the Search bar. 

4. Configure and filter the table as required, see Tables on page 52 for more information. 

# To reset statistics:

1. Select a tunnel in the table. 

2. In the toolbar, click Reset Statistics or right-click the tunnel, and click Reset Statistics. The Confirm dialog is displayed. 

3. Click OK. 

# To bring a tunnel up:

1. Select a tunnel in the table. 

2. Click Bring Up, or right-click the tunnel, and click Bring Up. The Confirm dialog is displayed. 

3. Click OK. 

# To bring a tunnel down:

1. Select a tunnel in the table. 

2. Click Bring Down, or right-click the tunnel, and click Bring Down. The entire tunnel, a phase 2 selector, or all phase 2 selectors can be brought down. The Confirm dialog is displayed. 

3. Click OK. 

# To locate a tunnel on the VPN Map:

1. Select a tunnel in the table. 

2. Click More $>$ Locate on VPN Map, or right-click the tunnel, and click Locate on VPN Map. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/3b199d5a300dd6c5b2bec8316e476707245c633073bd0047907cb96e93589e53.jpg)


The VPN Location Map is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/c56da0d5b8ad0f0b988268178b56185382e76c453cce346260186eeb0e0f3402.jpg)


3. Click OK to close the map. 

# To view tunnel connection in FortiView:

1. In the table, select a tunnel. 

2. Click More $>$ Show in FortiView, or right-click the tunnel and click Show in FortiView. The FortiView VPN pane is displayed. 

3. Click X to close the pane. 

# To view the IPsec tunnel:

1. In the table, select a tunnel. 

2. Click More $>$ View IPsec tunnel, or right-click the tunnel and click View IPsec tunnel. The VPN Tunnels pane, filtered to the selected tunnel, is displayed. 

3. Click OK or Cancel to close the pane. 

# To view matching logs for the tunnel:

1. In the table, select a tunnel. 

2. Click More $>$ Show matching Logs, or right-click the tunnel and click Show matching logs. The Logs pane is displayed. 

3. Click OK to close the pane. 

# To view the IPsec monitor in the CLI:

# diagnose vpn tunnel list 

# Sample output:

list all ipsec tunnel in vd 0   
name=Branch-HQ-B_1 ver=2 serial=8 10.100.65.101:0->10.100.67.13:0 tun_id=10.0.11.2 tun_ id6=:10.0.0.8 dst_mtu=1500 dpd-link=on weight=1   
bound_if=7 lgwy-static/1 tun=intf mode=dial_inst/3 encaps=none/74408 options[122a8]=npu rgwy-chg frag-rfc run_state=0 role=primary acceptTraffic=1 overlay_id=0   
parent=Branch-HQ-B index=1   
proxyid_num=1 child_num=0 refcnt=5 ilast=0 olast=0 ad=s/1   
stat: rxp=1000472 txp=869913 rxb=184682116 txb=40548952   
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=1   
natt: mode=none draft=0 interval=0 remote_port=0   
fec: egress=0 ingress=0   
proxyid=Branch-HQ-B proto=0 sa=1 ref=6 serial=1 ads src: 0:0.0.0.0-255.255.255.255:0 dst: 0:0.0.0.0-255.255.255.255:0 SA: ref=3 options=20a03 type=00 soft=0 mtu=1438 expire=414/0B replaywin=2048 seqno=1bcc esn=0 replaywin_lastseq=0000201a qat=0 rekey=0 hash_search_len=1 life: type=01 bytes=0/0 timeout=1790/1800 dec: spi=b4d54183 esp=aes key=16 6735d235de02f37d26809c0e8be44bbf ah=sha1 key=20 17261a0387d9c9a33a00a47bcf260fc59150535e enc: spi=28572715 esp=aes key=16 48b8a72ae69eeee58699b43692ce1ccf1 ah=sha1 key=20 3e7a219f4da33c785302ae7b935a6c15c4cc2a2a dec: pkts/bytes=16434/3317744, enc: pkts/bytes=14230/1299224 npu_flag=00 npu_rgwy=10.100.67.13 npu_lgwy=10.100.65.101 npu_solid=3 dec_npuid=O enc_npuid $=$ O 

```txt
name=Branch-HQ-A ver=2 serial=1 10.100.64.101:0->0.0.0.0:0 tun_id=10.0.0.1 tun_id6=:10.0.0.1 dst_ctmu=0 dpd-link=on weight=1   
bound_if=3 lgwy=static/1 tun=intf mode=dialup/2 encaps=none/552 options[0228]=npu frag-rfc   
role=primary acceptTraffic=1 overlay_id=0   
proxyid_num=0 child_num=2 refcnt=4 ilast=43124593 olast=43124593 ad=/0   
stat: rxp=1860386 txp=1598633 rxb=215561858 txb=71724716   
dpd: mode=on-idle on=0 idle=60000ms retry=3 count=0 seqno=0   
natt: mode=none draft=0 interval=0 remote_port=0   
fec: egress=0 ingress=0   
run_tally=0   
name=Branch-HQ-B ver=2 serial=2 10.100.65.101:0->0.0.0.0:0 tun_id=10.0.0.2 tun_id6=:10.0.0.2 dst_ctmu=0 dpd-link=on weight=1 
```

# Assets & Identities

The Assets & Identities dashboard shows the current status of users and devices connected to your network. All of the widgets can be expanded to view as monitor. In monitor view, you can view asset details, create firewall addresses, deauthenticate users, add IP addresses, ban IP addresses, quarantine hosts, and other such tasks. 

The Assets & Identities dashboard includes the following widgets: 

<table><tr><td>Widget</td><td>Description</td></tr><tr><td>Assets</td><td>Shows information from detected addresses, devices, and users on a single page. Information is grouped by device. For more information see Assets on page 151 and Asset details on page 153.</td></tr><tr><td>Identities</td><td>Shows information from detected addresses, devices, and users on a single page. Information is grouped by user.</td></tr><tr><td>Firewall Users</td><td>Monitor users that are logged into the network.</td></tr><tr><td>Quarantine</td><td>Monitor quarantined devices.</td></tr><tr><td>Matched NAC Devices</td><td>Monitor VLANs assigned to devices by FortiSwitch NAC policies.</td></tr></table>

See also Asset Identity Center page on page 4074. 

# Assets

You can enable device detection to allow FortiOS to monitor your networks and gather information about devices operating on those networks, including: 

l MAC address 

l IP address 

l Operating system 

l Hostname 

l Username 

l Endpoint tags 

l When FortiOS detected the device and on which interface 

You can enable device detection separately on each interface in Network $>$ Interfaces. 

Device detection is intended for devices directly connected to your LAN and DMZ ports. The widget is only available when your Interface Role is LAN, DMZ or Undefined. It is not available when the role is WAN. 

# To view the assets monitor:

1. Go to Dashboard $>$ Assets & Identities. 

2. Hover over the Assets widget, and click Click to expand. The Assets monitor ope 

If you are using the Comprehensive dashboard template, go to Device Inventory Monitor. 

3. Hover over a device to display a tooltip with information and buttons. 

4. Click the Asset Details button to view the details. See Asset details on page 153. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/533155ac7474aa6ace6a17d91ce5185a6642b1909695c70a0e6215b7d26c926e.jpg)


To filter or configure a column in the table, hover over the column heading, and click Filter/Configure Column. See Assets and filtering on page 152. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/c61c774f5edd511a7f5c8e83ea3ae6c93daa01331b20fb3dcc692a4397cecaf1.jpg)


# Assets and filtering

The Assets widget contains a series of summary charts that provide an overview of the operating system, vulnerability level, status, and interfaces. You can use these clickable charts to simplify filtering among your devices. 

# To view the device inventory and apply a filter:

1. Go to Dashboard $>$ Assets & Identities. Hover over the Assets widget, and click Click to expand. The Assets monitor opens. 

l Alternatively, if you are using the Comprehensive dashboard template, go directly to Device Inventory Monitor. 

l You can also go directly to Security Fabric $>$ Asset Identity Center to view the Assets. 

2. To filter a chart, click an item in the legend or chart area. The table displays the filter results. 

3. To combine filters, hover over a column heading and click Filter/Configure Column. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/9503781682debae983f8ab6b64a5c7d4c95cac40108808b8eec7121cbfa22960.jpg)


4. Click the filter icon in the top-right corner of the chart to remove the filter. 

# Filter examples

# To filter all offline devices:

1. In the Status chart, click Offline in the legend or on the chart itself. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/cddd9a161305da7c6592e4f970d3c868b86b9d0e631d3ba2604fc4da0796f063.jpg)


# To filter all devices discovered on port2:

1. In the Interfaces chart, click port2. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/80436ba9d0b95441ce3d26e624b10f4817bc9ba0ef24d86f63f91708d677437f.jpg)


# To perform a free-style keyword search:

1. In the search bar, type in your search string. For example, Windows. A search is performed on all fields, and returns devices where Software OS contains Windows. Note that if multiple strings are entered, they are searched as a single keyword. 

# Asset details

The Asset Details pane provides comprehensive endpoint information to streamline the diagnostic process and reduce reliance on CLI commands. 

# To view the Asset Details pane:

1. Go to Dashboard $>$ Assets & Identities. 

2. Hover over the Assets widget, and click Click to Expand. The Assets monitor opens. If you are using the Comprehensive dashboard template, go to Device Inventory Monitor. 

3. Select a row to display a toolbar that includes the Asset Details button: 

You can also hover over the device to display a tooltip with the Asset Details button. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/78cf623bf75bf72468f15cf8c0eeac0fc6407667475512d5a4e92a3d023f3867.jpg)


4. Click Asset Details to display the details. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/1788104fcfe06216679f8ae3ac4ed75bf3de3b2536aedc418ad3c2778f19e986.jpg)


On the top-left of the Asset Details pane is information about the endpoint, such as MAC address, IP address, interface, and so on. The following buttons are also available for the endpoint: 

l Create $>$ Firewall Address 

l Create $>$ Firewall Policy 

l Quarantine $>$ Quarantine Host 

l Quarantine > Ban IP 

l Disassociate is available for endpoints using a WiFi interface 

l Packet capture 

On the top-right are details about the WiFi or FortiLink interface when used by the endpoint. 

Along the bottom are tabs of information, depending on the endpoint and interface used: 

<table><tr><td>Tab</td><td>Subtabs</td></tr><tr><td rowspan="4">FortiView</td><td>Applications</td></tr><tr><td>Destinations</td></tr><tr><td>Sources</td></tr><tr><td>Policies</td></tr><tr><td>Vulnerabilities/Vulnerabilities &lt;number&gt; KEVs</td><td>FortiClient IoT/OT</td></tr><tr><td>Logs</td><td>Forward Traffic ZTNA Traffic WiFi Events</td></tr><tr><td>WiFi Performance</td><td>N/A</td></tr><tr><td>NAC Policies</td><td>N/A</td></tr><tr><td>Dynamic Port Policies</td><td>N/A</td></tr></table>

Following are examples of the Asset Details pane for an endpoint named PC75_WIN using a VLAN interface: 

l The FortiView $>$ Policies tab: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/6c835383c0454d0aa26a10ca76e42b5e6bda89b15dc2fc377d0cc93828a36a1f.jpg)


l The Vulnerabilities $>$ FortiClient tab: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/71f5807aed439638a107ca2790720131735a91f883d2a5484d70c20c1826f725.jpg)


l The Dynamic Port Policies tab: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/1de1e45300b9205caa4591431395ab3640c4f6de8c425f62e264b7d4322682be.jpg)


You can also access the Asset Details pane by clicking the Asset Details button from the following GUI locations: 

l On the Dashboard $>$ Assets & Identities page: 

l Assets - Vulnerabilities 

l Assets - FortiClient 

l On the Security Fabric page: 

l Go to Physical Topology, and hover over an endpoint to display a tooltip that includes the Asset Details button. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/55fdd4a645b85b922ba6b1209d42bccf3c994105cc06c6be3bd87059aff8c884.jpg)


l Go to Asset Identity Center page. Hover over a device to display a tooltip that includes the Asset Details button, or select a row in the table to display a toolbar that includes the Asset Details button. 

l In the WiFi & Switch Controller menu: 

l Go to WiFi Clients. Hover over a device to display a tooltip that includes the Asset Details button, or select a row in the table to display a toolbar that includes the Asset Details button. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/e604260853c0e10859d3c6e9d6db7140894848c39eeb89d9d959b73258aa2289.jpg)


l Go to FortiSwitch Clients. Hover over a device to display a tooltip that includes the Asset Details button, or select a row in the table to display a toolbar that includes the Asset Details button. 

l On the Log & Report $>$ Forward Traffic page, hover over a device to display a tooltip that includes the Asset Details button: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/7515a8b2d53f96d11881a44a66270348a2642ccf74471f74b3dfdd28ccce3d1f.jpg)


# Adding MAC-based addresses to devices

Assets detected by device detection appear in the Assets widget. You can manage policies around devices by adding a new device object (MAC-based address) to a device. Once you add the MAC-based address, the device can be used in address groups or directly in policies. 

# To add a MAC-based address to a device:

1. Go to Dashboard $>$ Assets & Identities. 

2. Hover over the Assets widget, and click Click to expand. The Assets monitor opens. 

If you are using the Comprehensive dashboard template, go to Device Inventory Monitor. 

3. Click a device, then click Firewall Address $>$ Create Firewall IP Address. The New Address pane opens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/af4af2ba8bc81d783ac8d53310bbe7cf2ebfd2277ec24c36f989cea7073c5e3f.jpg)


4. In the Name field, give the device a descriptive name so that it is easy to find it in the Device column. 

# 5. Configure the MAC Address.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/f693c1e7b9a2de458981d70d1315c4871e58ff4c23922dd679fd7e24789b1355.jpg)


# 6. Click OK, then refresh the page. The MAC address icon appears in the Address column next to the device name.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/0b9a7b909a435d756d4bf7146d50e86766fe08f16710bc581732a6797fb4d445.jpg)


# Firewall Users monitor

The Firewall Users monitor displays all currently logged in firewall and proxy users. You can use the monitor to diagnose user-related logons or to highlight and deauthenticate a user. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/d79921452f47d7d8d9db0669094d3f2ec319a4efd19477f477f1c5127646e430.jpg)


# To view the firewall monitor:

1. Go to Dashboard $>$ Assets & Identities. 

2. Hover over the Firewall Users widget, and click Click to expand. If you are using the Comprehensive dashboard template, go to Firewall User Monitor. 

3. To show FSSO logons, click Show all FSSO Logons at the top right of the page. 

4. To switch to the proxy user view, click Proxy (next to the search bar). Proxy user view shows used that authenticated over ZTNA and explicit proxy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/f5aaa534e14f6e2235910e4470f6050c0f8bb2f9979a232fb2fcb8897a603972.jpg)


To filter or configure a column in the table, hover over the column heading and click the Filter/Configure Column button. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/eba3fcddc7e73d1c5857a21f2b55cc922b7f37c5c03bc3475ccc3a1897f3d405.jpg)


When the number of users exceeds 2000, the page no longer displays the search bar, filter columns, or graphs because lazily-loaded results do not support these GUI features. 

# To deauthenticate a user in the GUI:

1. Go to Dashboard $>$ Assets & Identities. 

2. Hover over the Firewall Users widget, and click Click to expand. 

3. (Optional) Use the Search field to search for a specific user. 

4. In the toolbar, click Deauthenticate, or right-click the user, and click Deauthenticate. The Confirm dialog is displayed. 

5. Click OK. 

# To view and deauthenticate firewall users in the CLI:

```perl
diagnose firewallauthlist   
#diagnosefirewallauthfilter<parameters>   
#diagnosefirewallauthclear 
```

# To view and deauthenticate proxy users in the CLI:

```txt
# diagnose wad user list
# diagnose wad user clear <ID> <IP|IPv6> <VDOM> 
```

or 

```txt
diagnose wad user clear 
```

# WiFi dashboard

The WiFi dashboard provides an overview of your WiFi network's performance, including FortiAP status, channel utilization, WiFi clients and associated information, login failures, and signal strength. 

To access the WiFi dashboard, go to Dashboard $>$ WiFi. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/8f6f6716dfb8bc56b6a3d0ca63ae5f95c1082b485c206a58298dc9a7b9793137.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/73ae4a057c84d8109c17c86913c047ccacbd9622a3a47ee91f2b247c855eabd3.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/e51c19bb3c4a9c2bddfc75a9ba81453ceb5da8735c2083c4de077817e0384c06.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/1db80c6d10794fe6981068f6fa2c3d5df36ea9ed1de861d09cbfd2cda860334b.jpg)


The WiFi dashboard can be customized per your requirements. To learn more about using and modifying dashboards and widgets, see Dashboards and Monitors on page 127. 

This section describes the following monitors available for the WiFi Dashboard: 

l FortiAP Status monitor on page 160 

l Clients by FortiAP monitor on page 162 

# FortiAP Status monitor

The FortiAP Status monitor displays the status and the channel utilization of the radios of FortiAP devices connected to a FortiGate. It also provides access to tools to diagnose and analyze connected APs. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/fbc2d1362d025438fa08c3a886d5247894a289a781bb55fab97967237f065579.jpg)


# To view the FortiAP Status monitor:

1. Go to Dashboard $>$ WiFi. 

2. Hover over the FortiAP Status widget, and click Expand to Full Screen. The FortiAP Status monitor opens. 

3. (Optional) Click Save as Monitor to save the widget as monitor. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/b40878d4e494df5ee15218f54674840d2ce178b8a6b3805c9c06e5089b3656ca.jpg)


# To view the Diagnostics and Tools menu:

1. Right-click an Access Point in the table, and click Diagnostics and Tools. The Diagnostics and Tools dialog opens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/c6667e7c7ef46e6a1367a49cfddc2e33b4895ce92378deb71155163942b22e12.jpg)


2. To monitor and analyze the FortiAP device, click on the tabs in the Diagnostics and Tools dialog, such as Clients, Spectrum Analysis, VLAN Probe, and so on. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/095b8e0e57e3f5780058e140e924c825cff9111b8a859c2cfa800c36ecd2a231.jpg)


The Diagnostics and Tools dialog is similar to the device dialog from WiFi & Switch Controller $>$ Managed FortiAPs. To learn more about the various tabs and their functions, see Spectrum analysis of FortiAP E models, VLAN probe report, and Standardize wireless health metrics. 

# Clients by FortiAP monitor

The Clients by FortiAP monitor allows you to view detailed information about the health of individual WiFi connections in the network. It also provides access to tools to diagnose and analyze connected wireless devices. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/cdaafc928c6233839b8eb9290e9fd2c523890b5dc2083fc25f4e07c474728e42.jpg)


# To view the Clients by FortiAP monitor:

1. Go to Dashboard $>$ WiFi. 

2. Hover over the Clients by FortiAP widget, and click Expand to Full Screen. The Clients by FortiAP monitor opens. 

3. (Optional) Click Save as Monitor to save the widget as monitor. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/270d68d1fa416db24f9dd708223cd36d363c5b5ec00024d3e285461c52e097ed.jpg)


# To view the summary page for a wireless client:

1. Right-click a client in the table and select Diagnostics and Tools. The Diagnostics and Tools - <device> page is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/0fc059bbe12ddbcc992af61df062f35bb7d459be25df9b99adac12e53f87bf19.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/df94ab5a62e0e281d4a9a1349c7879d0e86cb097f2371d9104e2ede10f19f4b3.jpg)


2. (Optional) Click Quarantine to quarantine the client, 

3. (Optional) Click Disassociate to disassociate the client. 

# Health status

The Status section displays the overall health for the wireless connection. The overall health of the connection is: 

l Good if the value range for all three conditions are Good 

l Fair or poor if one of the three conditions is Fair or Poor respectively. 

<table><tr><td>Condition</td><td>Value Range</td></tr><tr><td>Signal Strength</td><td>·Good &gt; -56dBm
·-56dBm &gt; Fair &gt; -75dBm
·Poor &lt; -75dBm</td></tr><tr><td>Signal Strength/Noise</td><td>·Good &gt; 39dBm
·20dBm &lt; Fair &lt; 39dBm
·Poor &lt; 20dBm</td></tr><tr><td>Band</td><td>·Good = 5G band
·Fair = 2.4G band</td></tr></table>

The summary page also has the following FortiView tabs: 

# l Performance

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/9fbc02e7cd858715f609b262be460406486fb149fd697c7b09d24a87050d38a6.jpg)


# l Applications

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/82544bfc77fd50e90073fee02ee2e26322f90958b34e48bee8ea2a283b6a46a6.jpg)


# l Destinations

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/2044c37e1aa610025a2d253903f1e4d1b5b4a3b662d8ad67d80af470be20f2a9.jpg)


# l Policies

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/c34afdff30c0f4988fbac6aaa418c5242944bda0c8fc0e85c627c1238c3b673d.jpg)


# l Logs

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/ca23832a816857f67569f9645ef68956fd41e7ecb4026fde982dd74e095230d6.jpg)


# Agentless VPN monitor

The Agentless VPN monitor displays remote user logins and active connections. You can use the monitor to disconnect a specific connection. The monitor will notify you when VPN users have not enabled two-factor authentication. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/0c8a849b51a69cc9aa9702ffc1711a486cbbeb19fc40cc7602a1632c6096211d.jpg)


# To view the Agentless VPN monitor in the GUI:

1. Go to Dashboard $>$ Agentless VPN Monitor. 

If the Agentless VPN Monitor is hidden, click $^ +$ under the Dashboard, search for Agentless VPN Monitor, and add it to the display. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/64d2f139007d4ed3036322a550b64320624391dd533ff4d3748c55e9ca50f663.jpg)


To filter or configure a column in the table, hover over the column heading and click the Filter/Configure Column button. 

# To disconnect a user:

1. Select a user in the table. 

2. In the table, right-click the user, and click End Session. The Confirm window opens. 

3. Click OK. 

# To monitor Agentless VPN users in the CLI:

# get vpn ssl monitor 

# Sample output


Agentless VPN Login Users:


```txt
Index User Group Auth Type Timeout From HTTP in/out HTTPS in/out 0 amitchell TAC 1(1) 296 10.100.64.101 3838502/11077721 0/0 1 mmiles Dev 1(1) 292 10.100.64.101 4302506/11167442 0/0 Agentless VPN sessions: Index User Group Source IP Duration I/O Bytes Tunnel/Dest IP 
```

# Monitors

FortiGate supports both FortiView and Non-FortiView monitors. FortiView monitors are driven by traffic information captured from logs and real-time data. Non-FortiView monitors capture information from various real-time state tables on the FortiGate. 

# Non-FortiView monitors

Non-FortiView monitors capture information on various state tables, such as the routes in the routing table, devices in the device inventory, DHCP leases in the DHCP lease table, connected VPNs, clients logged into the wireless network, and much more. These monitors are useful when troubleshooting the current state of the FortiGate, and to identify whether certain objects are in the state table or not. For more information, see Dashboards on page 135. 

# FortiView monitors

FortiView is the FortiOS log view tool and comprehensive monitoring system for your network. FortiView integrates real-time and historical data into a single view on your FortiGate. It can log and monitor network threats, keep track of administration activities, and more. 

Use FortiView monitors to investigate traffic activity such as user uploads and downloads, or videos watched on YouTube. You can view the traffic on the whole network by user group or by individual. FortiView displays the information in both text and visual format, giving you an overall picture of your network traffic activity so that you can quickly decide on actionable items. 

FortiView is integrated with many UTM functions. For example, you can quarantine an IP address directly in FortiView or create custom devices and addresses from a FortiView entry. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/84c4092bd405e6d941d323e0b7408c6336f156d1915e2b4990256dc03d8c24b7.jpg)


The logging range and depth will depend on the FortiGate model. 

The Optimal template contains a set of popular default dashboards and FortiView monitors. The Comprehensive template contains a set of default dashboards as well as all of the FortiView monitors. See Dashboards on page 135. 

<table><tr><td>Template</td><td>Monitors</td></tr><tr><td>Optimal</td><td>·FortiView Sources
·FortiView Destinations
·FortiView Applications
·FortiView Web Sites
·FortiView Policies
·FortiView Sessions</td></tr><tr><td>Comprehensive</td><td>·FortiView Sources
·FortiView Destinations
·FortiView Applications
·FortiView Web Sites
·FortiView Threats
·FortiView Compromised Hosts
·FortiView Policies
·FortiView Sessions
·Device Inventory Monitor
·Routing Monitor
·DHCP Monitor
·SD-WAN Monitor
·FortiGuard Quota Monitor
·IPsec Monitor
·Agentless VPN Monitor
·Firewall User Monitor
·Quarantine Monitor
·FortiClient Monitor
·FortiAP Clients Monitor
·Rogue APs Monitor</td></tr></table>

# FortiView monitors

FortiView monitors are available in the tree menu under Dashboards. The menu contains several default monitors for the top categories. Additional FortiView monitors are available as widgets that can be added to the dashboards. You can also add FortiView monitors directly to the tree menu with the Add $( + )$ button. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/1803877a02f1f2cca486c8e4a7a22ded39945d9c8870a3a6e3e53286e8fd98a7.jpg)


# Core FortiView monitors

The following default monitors are available in the tree menu: 

<table><tr><td>Dashboard</td><td>Usage</td></tr><tr><td>FortiView Sources</td><td>Displays Top Sources by traffic volume and drilldown by Source.</td></tr><tr><td>FortiView Destinations</td><td>Displays Top Destinations by traffic volume and drilldown by Destination.</td></tr><tr><td>FortiView Applications</td><td>Displays Top Applications by traffic volume and drilldown by Application.</td></tr><tr><td>FortiView Web Sites</td><td>Displays Top Websites by session count and drilldown by Domain.</td></tr><tr><td>FortiView Policies</td><td>Displays Top Policies by traffic volume and drilldown by Policy number</td></tr><tr><td>FortiView Sessions</td><td>Displays Top Sessions by traffic source and can be used to end sessions.</td></tr></table>

Usage is based on default settings. The pages may be customized further and sorted by other fields. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/1bd528f7286d1b8639b23a278098618fcc6ff62646020b8abaa464e1698b22e9.jpg)


You can quarantine a host and ban an IP from all of the core FortiView monitors. 

# FortiView AI widgets

Aggregated FortiView AI application information can be monitored in the FortiView AI Applications and FortiView AI Use Cases widgets: 

l The FortiView AI Applications widget displays top traffic sessions aggregated by AI application and includes information on Risk, AI model, Sessions, and so on. Selecting Drill Down on an Application will display specific information, such as Users, Use Cases, and Data Center Locations. 

l The FortiView AI Use Cases widget displays top traffic sessions aggregated by AI use case and includes information on Use Case, Application, Sessions, and so on. Selecting Drill Down on an 

Application will display specific information, such as Users, Applications, and Data Center Locations. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/db09780bffc61051f56f2426d913d87ce4370b8aa616dbe676a07838091759e6.jpg)


# Adding FortiView monitors

Non-core FortiView monitors are available in the Add monitor pane. You can add a FortiView widget to a dashboard or the tree menu as a monitor. 

# To add a monitor to the tree menu:

1. In the tree menu, under the monitors section, click Add Monitor $( + )$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/d4dd9265219b7f5faf1d9ec0091ff4e589ac7689ebdb693b3517fd95f171629a.jpg)


2. Click Add next to a monitor. You can use the Search field to search for a specific monitor. 

3. In the FortiGate area, select All FortiGates or Specify to select a FortiGate device in the security fabric. 

4. (Optional) In the Data Source area, select Specify and select a source device. 

5. From the Time Period dropdown, select the time period. This option is not available in all monitors. 

6. From the Sort By dropdown, select the sorting method. 

7. Click Add Monitor. The monitor is added to the tree menu. 

# Monitors by category

Usage is based on the default settings. The monitors may be customized further and sorted by other fields. 


LAN/DMZ


<table><tr><td>Widget</td><td>Sort by</td><td>Usage</td></tr><tr><td>Applications</td><td>Bytes/Sessions/Bandwidth/Packets</td><td>Displays top applications and drilldown by application.</td></tr><tr><td>Application Bandwidth</td><td>Bytes/Bandwidth</td><td>Displays bandwidth for top applications and drilldown by application.</td></tr><tr><td>Cloud Applications</td><td>Bytes/Sessions/Files(Up/Down)</td><td>Displays top cloud applications and drilldown by application.</td></tr><tr><td>Cloud Users</td><td>Bytes/Sessions/Files(Up/Down)</td><td>Displays top cloud users and drilldown by cloud user.</td></tr><tr><td>Compromised Hosts</td><td>Verdict</td><td>Displays compromised hosts and drilldown by source.</td></tr><tr><td>Countries/Regions</td><td>Bytes/Sessions/Bandwidth/Packets</td><td>Displays top countries/regions and drilldown by countries/regions.</td></tr><tr><td>Destination Firewall Objects</td><td>Bytes/Sessions/Bandwidth/Packets</td><td>Displays top destination firewall objects and drilldown by destination objects.</td></tr><tr><td>Destination Owners</td><td>Bytes/Sessions/Bandwidth/Packets</td><td>Displays top destination owners and drilldown by destination.</td></tr><tr><td>Destinations</td><td>Bytes/Sessions/Bandwidth/Packets</td><td>Displays top destinations and drilldown by destination.</td></tr><tr><td>Search Phrases</td><td>Count</td><td>Displays top search phrases and drilldown by search phrase.</td></tr><tr><td>Source Firewall Objects</td><td>Bytes/Sessions/Bandwidth/Packets</td><td>Displays top search phrases and drilldown by source object.</td></tr><tr><td>Sources</td><td>Bytes/Sessions/Bandwidth/Packets</td><td>Displays top sources and drilldown by source.</td></tr><tr><td>Threats</td><td>Threat level/Threat Score/Sessions</td><td>Displays top threats and drilldown by threat.</td></tr><tr><td>Traffic Shaping</td><td>Dropped Bytes/Bytes/Sessions/Bandwidth/Packets</td><td>Displays top traffic shaping and drilldown by shaper.</td></tr><tr><td>Web Categories</td><td>Bytes/Sessions/Bandwidth/Packets</td><td>Displays top web categories and drilldown by category.</td></tr><tr><td>Web Sites</td><td>Bytes/Sessions/Bandwidth/Packets</td><td>Displays top web sites and drilldown by domain.</td></tr><tr><td>WiFi Clients</td><td>Bytes/Sessions</td><td>Displays top WiFi clients and drilldown by source.</td></tr></table>


WAN


<table><tr><td>Widget</td><td>Sort by</td><td>Usage</td></tr><tr><td>Servers</td><td>Bytes/Sessions/Bandwidth/Packets</td><td>Displays top servers and drilldown by server address.</td></tr><tr><td>Sources</td><td>Bytes/Sessions/Bandwidth/Packets</td><td>Displays top sources and drilldown by device.</td></tr><tr><td>Threats</td><td>Threat Level/Threat Score/Sessions</td><td>Displays top threats and drilldown by threat.</td></tr></table>


All Segments


<table><tr><td>Widget</td><td>Sort by</td><td>Usage</td></tr><tr><td>Admin Logins</td><td>Configuration Changes(Logins/Failed Logins</td><td>Displays top admin logins by username.</td></tr><tr><td>Destination Interfaces</td><td>Bytes/Sessions/Bandwidth/Packets</td><td>Displays top destination interfaces by destination interface.</td></tr><tr><td>Endpoint Vulnerabilities</td><td>Severity</td><td>Displays top endpoint vulnerabilities by vulnerability name.</td></tr><tr><td>Failed Authentication</td><td>Failed Attempts</td><td>Displays top failed authentications by failed authentication source.</td></tr><tr><td>FortiSandbox Files</td><td>Submitted</td><td>Displays top FortiSandbox files by file name.</td></tr><tr><td>Interface Pairs</td><td>Bytes/Sessions/Bandwidth/Packets</td><td>Displays top interface pairs by source interface.</td></tr><tr><td>Policies</td><td>Bytes/Sessions/Bandwidth/Packets</td><td>Displays top policies by policy.</td></tr><tr><td>Source Interfaces</td><td>Bytes/Sessions/Bandwidth/Packets</td><td>Displays top source interfaces by source interface.</td></tr><tr><td>System Events</td><td>Level/Events</td><td>Displays top system events by event name.</td></tr><tr><td>VPN</td><td>Connections/Bytes</td><td>Displays top VPN connections by user.</td></tr><tr><td>Vulnerable Endpoint Devices</td><td>Detected Vulnerabilities</td><td>Displays top vulnerable endpoint devices by device.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/389a278bac255f01c43dcc122f2193545e0248d1a5a4978afa629655534f6155.jpg)


A maximum of 25 interfaces can be monitored at one time on a device. 

# Using the FortiView interface

Use the FortiView interface to customize the view and visualizations within a monitor to find the information you are looking for. The tools in the top menu bar allow you to change the time display, refresh or customize the data source, and filter the results. You can also right-click a table in the monitor to view drilldown information for an item. 

# Real-time and historical charts

Use the Time Display dropdown to select the time period to display on the current monitor. Time display options vary depending on the monitor and can include real-time information (now) and historical information (1 hour, 24 hours, and 7 days). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/7ce7f074d9105cff55664c806ce2aa5d57105e518e8c7ca85a2745fb6bb82196.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/f8f56f3596a61050311f9267f0869514de6ec27b3c45c9403cf768e722ed90da.jpg)


Disk logging or remote logging must be enabled to view historical information. 

You can create a custom time range by selecting an area in table with your cursor. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/2d78c6982c63d8747321fd0b653152a7e181e508282cc619a0245d0e99518606.jpg)


The icon next to the time period identifies the data source (FortiGate, FortiAnalyzer, or FortiGate Cloud). Hover over its icon to see a description of the chart, as well as links to the requirements. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/236ce218f74b29fb57eb679796a20428f43315bd5ae0ef32de2a3a448c86e810.jpg)


# Data source

FortiView gathers information from a variety of data sources. If neither log disk nor remote logging is configured, the data will be drawn from the FortiGate's session table, and the Time Period is set to Now. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/1b6870dedcd422811753cda8179c8dd897705f9113a9cea0d5c0c7086a633958.jpg)


Other data sources that can be configured are: 

l FortiGate 

l FortiAnalyzer 

l FortiGate Cloud 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/87ae6bb7bf1fac1e7bf846f407d607b224e405100f6a099097bfe496089c6042.jpg)


When Data Source is set to Best Available Device, FortiAnalyzer is selected when available, then FortiGate Cloud, and then FortiGate. 

# Drilldown information

Double-click or right-click an entry in a FortiView monitor and select Drill Down to Details to view additional details about the selected traffic activity. Click the Back icon in the toolbar to return to the previous view. 

You can group drilldown information into different drilldown views. For example, you can group the drilldown information in the FortiView Destinations monitor by Sources, Applications, Threats, and Policies. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/35a4d9d0c2ddc1ff1c600254ac8ddd2adb61a8ebf9ed2d4ba32cc69aede7c917.jpg)


Select an entry, then click View session logs to view the session logs. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/4a89da2110fdc85b21039d1786c203a6ba8bfcc0c5a8ebd90b2ebeff78d123af.jpg)


<table><tr><td>Graph</td><td>·The graph shows the bytes sent/received in the time frame. real time does not include a chart.
·Users can customize the time frame by selecting a time period within the graph.</td></tr><tr><td>Summary of</td><td>·Shows information such as the user/avatar, avatar/source IP, bytes, and sessions total for the time period.
·Can quarantine host (access layer quarantine) if they are behind a FortiSwitch or FortiAP.
·Can ban IP addresses, adds the source IP address into the quarantine list.</td></tr><tr><td>Tabs</td><td>·Drilling down entries in any of these tabs (except sessions tab) will take you to the underlying traffic log in the sessions tab.
·Applications shows a list of the applications attributed to the source IP. This can include scanned applications using Application Control in a firewall policy or unscanned applications.
  config log gui-display
  set fortiview-unscanned-apps enable
  end
·Destinations shows destinations grouped by IP address/FQDN.
·Threats lists the threats caught by UTM profiles. This can be from antivirus, IPS, Web Filter, Application Control, etc.
·Web Sites contains the websites which were detected either with webfilter, or through FQDN in traffic logs.
·Web Categories groups entries into their categories as dictated by the Web Filter Database.
·Policies groups the entries into which polices they passed through or were blocked by.
·View session logs shows the underlying logs (historical) or sessions (real time). Drilldowns from other tabs end up showing the underlying log located in this tab.
·Search Phrases shows entries of search phrases on search engines captured by a Web Filter UTM profile, with deep inspection enabled in firewall policy.
·More information can be shown in a toolbar while hovering over these entries.</td></tr></table>

To view matching logs or download a log, click the Security tab in the Log Details . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/b88eb86b20b4bacbce9a71b973d53fcfedf598733432e9c935003797b35452c2.jpg)


# Enabling FortiView from devices

You can enable FortiView from SSD disk, FortiAnalyzer, and FortiGate Cloud. 

# FortiView from disk

FortiView from disk is available on all FortiGates with an SSD disk. 

# Restrictions

<table><tr><td>Model</td><td>Supported view</td></tr><tr><td>Entry-level models with SSD</td><td>Five minutes and one hour</td></tr><tr><td>Mid-range models with SSD</td><td>Up to 24 hours</td></tr><tr><td>High-end models with SSD</td><td>Up to seven days
To enable seven days view:
config log setting
set fortiview-weekly-data enable
end</td></tr></table>

# Configuration

A firewall policy needs to be in place with traffic logging enabled. For optimal operation with FortiView, internal interface roles should be clearly defined as LAN. DMZ and internet facing or external interface roles should be defined as WAN. 

# To configure logging to disk:

```txt
config log disk setting set status enable end 
```

# To include sniffer traffic and local-deny traffic when FortiView from Disk:

```txt
config report setting set report-source forward-traffic sniffer-traffic local-deny-traffic end 
```

This feature is only supported through the CLI. 

# Troubleshooting

Use execute report flush-cache and execute report recreate-db to clear up any irregularities that may be caused by upgrading or cache issues. 

# Traffic logs

# To view traffic logs from disk:

1. Go to Log & Report, and select either the Forward Traffic, Local Traffic, Sniffer Traffic, or ZTNA Traffic views. 

2. In the toolbar, select Disk for the log location dropdown. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/c91a6521b0de3492335152a99464f01f5dfc1101f7e8093a72e01720d1a5e4ee.jpg)


# FortiView from FortiAnalyzer

Connect FortiGate to a FortiAnalyzer to increase the functionality of FortiView. Adding a FortiAnalyzer is useful when adding monitors such as the Compromised Hosts. FortiAnalyzer also allows you to view historical information for up to seven days. 

# Requirements

l A FortiGate or FortiOS 

l A compatible FortiAnalyzer (see Compatibility with FortiOS) 

To configure logging to the FortiAnalyzer, see Configuring FortiAnalyzer on page 3984 

# To enable FortiView from FortiAnalyzer:

1. Go to Dashboard $>$ FortiView Sources. 

2. Select a time range other than Now from the dropdown list to view historical data. 

3. In top menu, click the dropdown, and select Settings. The Edit Dashboard Widget dialog is displayed. 

a. In the Data Source area, click Specify. 

b. From the dropdown, select FortiAnalyzer, and click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/ab24d10cc62075b5e9977c077b2d5d4c32f79d17b11a582d6ffa6a81d054046b.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/46bf35aa0d9e3d9474e636933ed6763851aaf6ec9f7c9077ce15c788988bda9a.jpg)


All the historical information now comes from the FortiAnalyzer. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/3474dfe3adf84583e5a8c3d2f290ed130ea36f3ac7d03a7923e50ef8a5e9c3c3.jpg)


When Data Source is set to Best Available Device, FortiAnalyzer is selected when available, then FortiGate Cloud, and then FortiGate. 

# FortiView from FortiGate Cloud

This function requires a FortiGate that is registered and logged into a compatible FortiGate Cloud. When using FortiGate Cloud, the Time Period can be set to up to 24 hours. 

To configure logging to FortiGate Cloud, see Configuring cloud logging on page 3986. 

# To enable FortiView with log source as FortiGate Cloud:

1. Go to Dashboard $>$ FortiView Sources. 

2. In the top menu, click the dropdown, and select Settings. The Edit Dashboard Widget window opens. 

a. In the Data Source area, click Specify. 

b. From the dropdown, select FortiGate Cloud, then click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/25592d76b8d43b37752b97c4b67a64e2cbd87c47f036500ae19e917715fa376e.jpg)


You can select FortiGate Cloud as the data source for all available FortiView pages and widgets. 

# FortiView sources

The FortiView Sources monitor displays top sources sorted by Bytes, Sessions or Threat Score. The information can be displayed in real time or historical views. You can use the monitor to create or edit a firewall device address or IP address definitions, quarantine hosts, and temporarily or permanently ban IPs. 

# To add a firewall device or IP address:

1. In the table, hover over the source or device MAC address. An information window opens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/7c08ade25ee9a2e01b3663f0b8706afe97554d6c89464a1a1a10bea1d7f16ca8.jpg)


2. Click Firewall Address > Create Firewall Device Address or Firewall Address $>$ Create Firewall IP Address. The New Address pane opens. 

3. Configure the address settings as needed, then click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/0fbe558b1a56ad119c73a07693f2d36ebdfba7f98e95fa721ca6487ef3236e00.jpg)


Use the Name field to assign a descriptive name to a device so it is easier to find it in the Device column. After you finish configuring the device, refresh the page to see the new name in the monitor. 

# To quarantine a host:

1. In the table, hover over the source or device MAC address. An information window opens. 

2. Click Quarantine $>$ Quarantine Host. The Quarantine Host dialog is displayed. 

3. Configure the quarantine settings, then click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/cdb14dbc69975f4159a10170ecfa42ac1887a0e74b5e36491070c43020d77c2b.jpg)


# To ban an IP address:

1. In the table, hover over the source or device MAC address. An information window opens. 

2. Click Quarantine $>$ Ban IP . The Ban IP dialog is displayed. 

3. Configure the ban IP settings, then click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/a33b88878f22fd47d1358ad30eb191e9ae3cbd06478b31f04dc463abaa8554c4.jpg)


# FortiView Sessions

The FortiView Sessions monitor displays Top Sessions by traffic source and can be used to end sessions. 

To view the FortiView Sessions dashboard, go to Dashboard $>$ FortiView Sessions. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/8cc3897140f11c2bef2aca3cdfa4600781104cb64dac8068609eef97d0efbf53.jpg)


The session table displayed on the FortiView Sessions monitor is useful when verifying open connections. For example, if you have a web browser open to browse the Fortinet website, you would expect a session entry from your computer on port 80 to the IP address for the Fortinet website. You can also use a session table to investigate why there are too many sessions for FortiOS to process. 

You can filter the sessions displayed in the session table by setting up the available filtering options. 

# To filter sessions in the session table:

1. Click on the Add Filter button at the top of the session table. 

2. Select the required filtering option. The session table updates to the filter selection. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/455d48b0e53762a612081530c6ec4f23d04b93e924ae942b05042a802fdf337d.jpg)


3. You may add one or more filters depending upon your requirements. To add more filters, repeat the above steps for a different set of filters. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/91b7cd49c2bb7eacd3fc464098dd918fbd82a100429b7214dba3fa809aed1f93.jpg)


You can be very specific with how you use filters and target sessions based on different filter combinations. For example, you may want to view all sessions from a device with a particular IP by adding the Source $I P$ filter. Similarly, you may need to target all the sessions having a particular Destination IP and Destination Port, and so on. 

You may also view the session data in the CLI. 

# To view session data using the CLI:

# diagnose sys session list 

The session table output in the CLI is very large. You can use the supported filters in the CLI to show only the data you need. 

# To view session data with filters using the CLI:

# diagnose sys session filter <option> 

See to learn more about using the supported filters in the CLI. 

You may also decide to end a particular session or all sessions for administrative purposes. 

# To end sessions from the GUI:

1. Select the session you want to end. To select multiple sessions, hold the Ctrl or Shift key on your keyboard while clicking the sessions. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/ef51a7892bc9e397b821159b72977d17c558a79feffe62189ecae69960cb206d.jpg)


2. Click on End Sessions $>$ Selected only to end the selected sessions. 

You can also click End Sessions $>$ All Sessions to end all active sessions, or End Sessions $>$ Filtered only to end only the filtered sessions. 

3. Click OK in the confirmation dialog. 

# FortiView Top Source and Top Destination Firewall Objects monitors

The FortiView Source Firewall Objects and FortiView Destination Firewall Objects monitors leverage UUID to resolve firewall object address names for improved usability. 

# Requirements

To have a historical Firewall Objects-based view, address objects' UUIDs need to be logged. 

# To enable address object UUID logging in the CLI:

```txt
config system global set log-uuid-address enable end 
```

# To add a firewall object monitor in the GUI:

1. Click Add Monitor. The Add Monitor window opens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/5a566ceb7de35245bb21b879a3fc2698010edb94188930691058850ebadd83f1.jpg)


2. In the Search field, type Destination Firewall Objects and click the Add button next to the dashboard name. 

3. In the FortiGate area, select the FortiGate(s) from the dropdown. 

4. In the Data Source area, select Best Available Device or Specify. For information, see Using the FortiView interface on page 172. 

5. From the Time Period dropdown, select the time period. Select now for real-time information, or (1 hour, 24 hours, and 7 days) for historical information. 

6. From the Sort By dropdown, select Bytes, Sessions, Bandwidth, or Packets. 

7. Click OK. The monitor is added to the tree menu. 

# To drill down Firewall Objects:

1. Open the FortiView Source Firewall Objects or FortiView Destination Firewall Objects monitor. 

2. Select any source or destination object and click Drill down. 

3. Click the tabs to sort the sessions. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/8c3e78321b10c3f912347cb62bdbcc9e506531c305c823769a5b08db69ff3ee8.jpg)


4. Select an entry, then click View session logs to view the session logs. 

# Viewing top websites and sources by category

You can use FortiGuard web categories to populate the category fields in various FortiView monitors such as FortiView Web Categories, FortiView Websites or FortiView Sources. To view the categories in a monitor, the web filter profile must be configured to at least monitor for a FortiGuard category based on a web filter and applied to a firewall policy for outbound traffic. 

# To verify the web filter profile is monitor-only:

1. Go to Security Profiles $>$ Web Filter. 

2. Double-click a web filter that is applied to an outbound traffic firewall policy. The Edit Web Filter Profile window opens. 

3. Ensure FortiGuard Category Based Filter is enabled. 

In this example, the General Interest - Business categories are monitor-only. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/1a30202592a9f90b1c4ce292ec6b6cbc68763f7044178fe5954bfc4fba48f511.jpg)


# To create a Web categories monitor:

1. Click Add Monitor. The Add Monitor window opens. 

2. In the Search field, type FortiView Web Categories and click the Add button next to the monitor name. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/38dda48ac3b45052c67dcf13eb4765e716948faa991668bd371e6d361a823382.jpg)


3. In the FortiGate area, select the FortiGate(s) from the dropdown. 

4. In the Data Source area, click Best Available Device or Specify to select a device in the security fabric. 

5. From the Time Period dropdown, select a time period greater than Now. 

6. From the Sort By dropdown, select Browsing Time, Threat Score, Bytes, or Sessions. 

# 7. Click OK. The widget is added to the tree menu.

# Viewing the web filter category


The web filter category name appears in the Category column of the dashboard.


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/6f690c23f6a7ee41e0cb2e0ea87dfe8c542392a8aa3c712ecd9ccbbf8139bd64.jpg)



Drill down an entry in the table.


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/c10e4ccc858a9ce68a6a7065d89f3d4964252892c87815965fcface824004f45.jpg)



Click the Web Sites tab. The category name appears in the Category column.


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/661dc77858b1e2612a8a8413ef24f1b914cb1a703e4f397ae624303aa6a137e8.jpg)


Click View session logs to a view a list of the session logs. The category name appears in the Category column. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/15a9400ef0adb8d267fec8b67ba5f9d683ad3325a17077d6085bcda4928cfee8.jpg)


The category name also appears in the Category column in the FortiView Websites monitor and when drilling down in the FortiView Sources monitor. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/af0b4ba600b87e099b5ee24ed5cb0e292d0d7b529d6939c05c340c2f7f0b0bcb.jpg)


# Cloud application view

To see different cloud application views, set up the following: 

l A FortiGate with a firewall policy that uses the Application Control security profile. 

l A FortiGate with log data from the local disk or FortiAnalyzer. 

l Optional but highly recommended: SSL Inspection set to deep-inspection in the related firewall policies. 

# Viewing cloud applications

All cloud applications require SSL Inspection set to deep-inspection on the firewall policy. For example, Facebook_File.Download can monitor Facebook download behavior which requires SSL deep-inspection to parse the deep information in the network packets. 

# To view cloud applications:

1. Go to Security Profiles $>$ Application Control. 

2. Select an Application Control profile that is used by the firewall policy and click Edit. 

3. On the Edit Application Sensor page, click View Application Signatures. 

4. Hover over a column heading or the Application Signature bar. On the right, click the filter icon to filter the applications. 

Cloud applications have a cloud icon next to them. The lock icon indicates that the application requires SSL deep inspection. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/db67224c00b2e6e4ef584fefe8daac7f4f1e3d9acd16c835cf28df98d9139e5d.jpg)


5. Hover over an item to see its details. 

This example shows Gmail_Attachment.Download, a cloud application signature based sensor which requires SSL deep inspection. If any local network user behind the firewall logs into Gmail and downloads a Gmail attachment, that activity is logged. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/492c7fb22681e28d9ab9db7ff0413c19c91d44542eb50c27a15aebafc1cde31b.jpg)


# Applications with cloud behavior

Applications with cloud behavior is a superset of cloud applications. 

Some applications do not require SSL deep inspection, such as Facebook, Gmail, and YouTube. This means that if any traffic trigger application sensors for these applications, there is a FortiView cloud application view for that traffic. 

Other applications require SSL deep inspection, such as Gmail attachment, Facebook_Workplace, and so on. 

# To view applications with cloud behavior:

1. In the Application Signature page, ensure the Behavior column is displayed. If necessary, add the Behavior column. 

a. Hover over the left side of the table column headings to display the Configure Table icon. 

b. Click Configure Table and select Behavior. 

c. Click Apply. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/3d5afadd5234f156ed14a1984f80b2fd699a51462e351a879ce1e4c1d4743bc2.jpg)


2. Click the filter icon in the Behavior column and select Cloud to filter by Cloud. Then click Apply. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/0cd017f9d4d5a67f66585f6459bbc02ce5f5a5e1d433b2fd8427ed33f9930290.jpg)


3. The Application Signature page displays all applications with cloud behavior. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/947f42763ae3f10c43127046257b95bb750229cb24c1dbd7a1a69200d2b689aa.jpg)


4. Use the Search box to search for applications. For example, you can search for youtube. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/74c0bab67f3e6473b309d78d3f1175ab561a0904c7d53076d55eb453faffec8c.jpg)


5. Hover over an item to see its details. 

This example shows an application sensor with no lock icon which means that this application sensor does not require SSL deep inspection. If any local network user behind the firewall tries to navigate to the YouTube website, that activity is logged. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/83ed22d45badc9c2c462768aa97e21c9025b3e2ca904cb226d2ce838d133bdaf.jpg)


# Configuring the Cloud Applications monitor

Go to Security Profiles $>$ Application Control and edit a profile. On the Edit Application Sensor page in the Categories section, the eye icon next to a category means that category is monitored and logged. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/acf2e7cec32f4c68d9f47379db79c4247d3d7b9f28b97af5d468177c090a135b.jpg)


# To add the Cloud Applications monitor in the GUI:

1. Click Add Monitor. The Add monitor window opens. 

2. In the Search field, enter FortiView Cloud Applications and click the Add button next to the monitor. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/c72eb3a8b4bd2217292f66d7b2ec57d445d280930d3f4e834c9a62c161c37571.jpg)


3. In the FortiGate area, select the FortiGate(s) from the dropdown. 

4. In the Data Source area, click Best Available Device or Specify to select a device in the security fabric. 

5. From the Time Period dropdown, select a time period greater than Now. 

6. From the Sort By dropdown, select Bytes, Sessions, Files (Up/Down), or Videos Played. 

7. Click OK. The monitor is added to the tree menu. 

8. Open the monitor. If SSL deep inspection is enabled in the related firewall policy, then the monitor shows the additional details that are logged, such as Files (Up/Down) and Videos Played. 

l For YouTube, the Videos Played column is triggered by the YouTube_Video.Play cloud application sensor. This shows the number of local network users who logged into YouTube and played YouTube videos. 

l For Dropbox, the Files (Up/Down) column is triggered by Dropbox_File.Download and Dropbox_ File.Upload cloud application sensors. This shows the number of local network users who logged into Dropbox and uploaded or downloaded files. 

<table><tr><td>Application</td><td>Category</td><td>Risk</td><td>Bytes▼</td><td>Sessions▼</td><td>Files (Up/Down)▼</td><td>Videos Played</td></tr><tr><td>YouTube</td><td>Video/Audio</td><td>■■■</td><td>137.53 MB I</td><td>120</td><td>0</td><td>34</td></tr><tr><td>Dropbox</td><td>Storage Backup</td><td>■■■</td><td>7.34 MB I</td><td>29</td><td>1</td><td>0</td></tr><tr><td>GoogleHangouts</td><td>Collaboration</td><td>■■■</td><td>33.21 kB I</td><td>3 II</td><td>0</td><td>0</td></tr><tr><td>Facebook</td><td>Social Media</td><td>■■■</td><td>33.03 kB I</td><td>6 III</td><td>0</td><td>0</td></tr><tr><td>Skype</td><td>Collaboration</td><td>■■■</td><td>32.92 kB I</td><td>1 I</td><td>0</td><td>0</td></tr></table>

# Using the Cloud Applications monitor

# To see additional information in the Cloud Applications monitor:

1. In the tree menu, click the FortiView Cloud Applications monitor to open it. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/2ecd5d92077c73836725f7f1149c0e54b3e79f3b33c3dd7ea65f665cc428c159.jpg)


2. For details about a specific entry, double-click the entry or right-click the entry and select Drill Down to Details. 

3. To see all the sessions for an application, click Sessions. In this example, the Application Name column shows all applications related to YouTube. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/c2e5977e71104589c657aaecbe02e06ec6375c6cbb2070c8e12629ad86cc0ae9.jpg)


4. To view log details, double-click a session to display the Log Details pane. 

Sessions monitored by SSL deep inspection (in this example, Youtube_Video.Play) captured deep information such as Application User, Application Details, and so on. The Log Details pane also shows additional deep information such as application ID, Message, and so on. 

Sessions not monitored by SSL deep inspection (YouTube) did not capture the deep information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/acc2d50bfb95c5772164c5db6c2652e8f3db3e54b2cd7a1cee83dd7692416611.jpg)


5. To display a specific time period, select and drag in the timeline graph to display only the data for that time period. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/257943ff1548645b6accf2e1da9bb354ae06cc00726e25fb830cea163f5af649.jpg)


# Top application: YouTube example

# Monitoring network traffic with SSL deep inspection

This example describes how to monitor network traffic for YouTube using FortiView Applications view with SSL deep inspection. 

# To monitor network traffic with SSL deep inspection:

1. Create a firewall policy with the following settings: 

l Application Control is enabled. 

l SSL Inspection is set to deep-inspection. 

l Log Allowed Traffic is set to All Sessions. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/e34161e8e63448a543c6967838e0ccb2729c2cf213b3d039445d5d6d72838bf4.jpg)


2. Go to Security Profiles $>$ Application Control. 

3. Select a related Application Control profile used by the firewall policy and click Edit. 

4. Because YouTube cloud applications are categorized into Video/Audio, ensure the Video/Audio category is monitored. Monitored categories are indicate by an eye icon. 

5. Click View Application Signatures and hover over YouTube cloud applications to view detailed information about YouTube application sensors. 

6. Expand YouTube to view the Application Signatures associated with the application. 

<table><tr><td>Application Signature</td><td>Description</td><td>Application ID</td></tr><tr><td>YouTube_Video.Access</td><td>An attempt to access a video on YouTube.</td><td>16420</td></tr><tr><td>YouTube_Channel.ID</td><td>An attempt to access a video on a specific channel on YouTube.</td><td>44956</td></tr><tr><td>YouTubeCOMMENT.Posting</td><td>An attempt to post comments on YouTube.</td><td>31076</td></tr><tr><td>YouTube_HD Streaming</td><td>An attempt to watch HD videos on YouTube.</td><td>33104</td></tr><tr><td>YouTube_Messenger</td><td>An attempt to access messenger on YouTube.</td><td>47858</td></tr><tr><td>YouTube_Video.Play</td><td>An attempt to download and play a video from YouTube.</td><td>38569</td></tr><tr><td>YouTube_Video.Uptoad</td><td>An attempt to upload a video to YouTube.</td><td>22564</td></tr><tr><td>YouTube</td><td>An attempt to access YouTube. This application sensor does not depend on SSL deep inspection so it does not have a cloud or lock icon.</td><td>31077</td></tr><tr><td>YouTube_Channel.Access</td><td>An attempt to access a video on a specific channel on YouTube.</td><td>41598</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/32477c843f2a95dbb7d70c080ef1a45a09a81a3f55931e14579e4d23715aa07d.jpg)


To view the application signature description, click the ID link in the information window. 

7. On the test PC, log into YouTube and play some videos. 

8. On the FortiGate, go to Log & Report $>$ Security Events, select Application Control, and look for log entries for browsing and playing YouTube videos. 

In this example, note the Application User and Application Details. Also note that the Application Control ID is 38569 showing that this entry was triggered by the application sensor YouTube_Video.Play. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/9fea464d34afb9fcfad205d24f9ae5738d11cb56f74ba34c97b04605d102b6a8.jpg)


9. Go to Dashboard $>$ FortiView Applications. 

10. In the FortiView Applications monitor, double-click YouTube to view the drilldown information. 

11. Click View session logs to see all the entries for the videos played. Check the sessions for YouTube_ Video.Play with the ID 38569. 

# Monitoring network traffic without SSL deep inspection

This example describes how to monitor network traffic for YouTube using FortiView cloud application view without SSL deep inspection. 

# To monitor network traffic without SSL deep inspection:

1. Create a firewall policy with the following settings. 

l Application Control is enabled. 

l SSL Inspection is set to certificate-inspection. 

l Log Allowed Traffic is set to All Sessions. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/80ef64a12a6d07017543234c319e3e3a05c78f63591a72967624f08bf2a590ae.jpg)


2. On the test PC, log into YouTube and play some videos. 

3. On the FortiGate, go to Log & Report $>$ Security Events and look for log entries for browsing and playing YouTube videos in the Application Control card. 

In this example, the log shows only applications with the name YouTube. The log cannot show YouTube application sensors which rely on SSL deep inspection. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/9fbf273eae6b8ea5d9ecfc1eca6900942218a53109aff474c2c3fb9a08c3f15b.jpg)


4. Go to Dashboard $>$ FortiView Applications. 

The FortiView Application by Bytes monitor shows the YouTube cloud application without the video played information that requires SSL deep inspection. 

5. Double-click YouTube and click View session logs. 

These sessions were triggered by the application sensor YouTube with the ID 31077. This is the application sensor with cloud behavior which does not rely on SSL deep inspection. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/c10808a5880fec3c779993474805f3e852b46a8282a9bce904ce853db96fedbb.jpg)


# Application risk levels

Application pose different levels of risk to the network, represented by a color code. The application risk levels are shown on various FortiView monitors, such as FortiView Applications, and related GUI pages. See Cloud application view on page 185 for example. 

Applications within the same category can have different levels defined by FortiGuard analysts. Considerations may include whether an application is known to be malicious, has known vulnerabilities, or is a trusted enterprise application. 


Application risk levels


<table><tr><td>Indicator</td><td>Risk</td><td>Description</td></tr><tr><td rowspan="2">■□□□□</td><td>Risk Level 1</td><td>These applications have little to no risk level. This is the default value when no risk is specified.</td></tr><tr><td>Low</td><td>Example categories: Update, Business</td></tr><tr><td rowspan="2">■□□□□</td><td>Risk Level 2</td><td>These applications have an elevated risk level.</td></tr><tr><td>Elevated</td><td>Example categories: Game, Collaboration, Social Media, Video/Audio, VoIP, Industrial, General Interest, Network Service, Web Client, Mobile</td></tr><tr><td rowspan="2">■□□□□</td><td>Risk Level 3</td><td>These applications have a medium risk level.</td></tr><tr><td>Medium</td><td>Example categories: Email, Storage Backup, Cloud-IT</td></tr><tr><td rowspan="2">■□□□□</td><td>Risk Level 4</td><td>These applications have a high risk level.</td></tr><tr><td>High</td><td>Example categories: P2P, Remote Access</td></tr><tr><td rowspan="2">■□□□□</td><td>Risk Level 5</td><td>These applications have the highest risk level and are most prone to malware or vulnerabilities.</td></tr><tr><td>Critical</td><td>Example categories: Botnet, Proxy</td></tr></table>

# Adding FortiTelemetry monitors

This topic applies only to a FortiGate acting as a FortiTelemetry Controller with FortiTelemetry enabled on the System $>$ Feature Visibility page. For a summary of FortiTelemetry-related tasks that you can do in FortiOS, see FortiTelemetry on page 123. See also FortiTelemetry Administration Guide. 

Add FortiTelemetry monitors to view and monitor data collected by the agents and analyzed by FortiTelemetry Cloud. After FortiTelemetry Cloud analyzes the data, it returns to the FortiTelemetry Controller an application experience score and an application failure rate, which you can view in the FortiTelemetry monitor. 

# To add a FortiTelemetry monitor:

1. In the tree menu, under the monitors section, click $^ +$ (Add Monitor). The Add Monitor window opens. 

2. Under Security Fabric, click $^ +$ (Add) next to FortiTelemetry. The Add FortiTelemetry as Standalone Dashboard pane opens. 

3. Set the following options, and click OK to add the monitor: 

<table><tr><td>Name</td><td>Type a name for the monitor.</td></tr><tr><td>FortiGate</td><td>Select the FortiGate acting as the FortiTelemetry Controller.</td></tr><tr><td>Source</td><td>Select one of the following sources:
• Application
• Agent
• Source interface
• Destination interface
• Profile
• Policy</td></tr><tr><td>Time period</td><td>Select a time range for the data:
• 1 hour
• 24 hours
• 7 days</td></tr><tr><td>Sort by</td><td>Select how to sort the monitored data.</td></tr></table>

# To view FortiTelemetry data:

1. Under Dashboard, click the FortiTelemetry monitor that you added. 

2. Click the gear icon to customize what columns display: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/ac87d092fa3582dc8a780fcd8bddf6121dadbdb1b0a59e3507b3b7c9d8a12d5f.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/13f245d4582255f20f38f7f435af581551d94c85c5da09506fd0641bdbc86b55.jpg)


3. Hover over the Experience Score rating to view the experience score for each application: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/93b693fe8a4a5d6edbb40f424bcd561d0a46a73c6c099e7f68332e78dd4267ed.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/3e834367181cb385763fa64f4e244776e5320a75ed5fa6adb1bb2c611f0a7069.jpg)


4. Select the application row in the table to display a Drill Down button, and click Drill Down to view details about the agent on the Agent tab: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/ce00adfb04b87c68c3f40c730359664a8119d268516b836a7fb59d1bca7d684c.jpg)


5. You can continue drilling down to additional details. For example, select the agent to display a Drill Down button, and click Drill Down to view details about the destination interface on the Destination Interface tab, and so on. 

# Network

The following topics provide information about network settings: 

l Interfaces on page 199 

l DNS on page 316 

l Explicit and transparent proxies on page 363 

l SD-WAN on page 954 

l DHCP servers and relays on page 497 

l Static routing on page 521 

l Dynamic routing on page 552 

l Multicast on page 675 

l FortiExtender on page 689 

l LTE modems on page 692 

l Upgrade LTE modem firmware directly from FortiGuard on page 709 

l LLDP reception on page 711 

l Virtual routing and forwarding on page 714 

l NetFlow on page 755 

l sFlow on page 787 

l Link monitor on page 793 

l IPv6 on page 804 

l FortiGate LAN extension on page 912 

l SCTP packets with zero checksum on the NP7 platform on page 937 

l Diagnostics on page 942 

# Interfaces

Physical and virtual interfaces allow traffic to flow between internal networks, and between the internet and internal networks. FortiOS has options for configuring interfaces and groups of sub-networks that can scale as your organization grows. The following table lists commonly used interface types. 

<table><tr><td>Interface type</td><td>Description</td></tr><tr><td>Physical</td><td>A physical interface can be connected to with either Ethernet or optical cables. Depending on the FortiGate model, there is a varying number of Ethernet or optical physical interfaces. Some FortiGates have a grouping of interfaces labeled as lan that have a built-in switch functionality. See Physical interface on page 226 for more information.</td></tr><tr><td>VLAN</td><td>A virtual local area network (VLAN) logically divides a local area network (LAN) into distinct broadcast domains using IEEE 802.1Q VLAN tags. A VLAN interface supports VLAN tagging and is associated with a physical interface that can be connected to a device, such as a switch or a router that supports these tags. VLANs can be used on a FortiGate in NAT or transparent mode, and the FortiGate functions differently depending on the operation modeSee VLAN on page 227 for more information.</td></tr><tr><td>Aggregate</td><td>An aggregate interface uses a link aggregation method to combine multiple physical interfaces to increase throughput and to provide redundancy. FortiOS supports a link aggregation (LAG) interface using the Link Aggregation Control Protocol (LACP) based on IEEE 802.3ad/802.1ax.See Aggregation and redundancy on page 242 for more information.</td></tr><tr><td>Redundant</td><td>A redundant interface combines multiple physical interfaces where traffic only uses one of the interfaces at a time. Its primary purpose is to provide redundancy. This interface is typically used with a fully-meshed HA configuration.See Aggregation and redundancy on page 242 for more information.</td></tr><tr><td>Loopback</td><td>A loopback interface is a logical interface that is always up because it has no physical link dependency, and the attached subnet is always present in the routing table. It can be accessed through several physical or VLAN interfaces.See Loopback interface on page 252 for more information.</td></tr><tr><td>Software switch</td><td>A software switch is a virtual switch interface implemented in firmware that allows member interfaces to be added to it. Devices connected to member interfaces communicate on the same subnet, and packets are processed by the FortiGate's CPU. A software switch supports adding a wireless SSID as a member interface.See Software switch on page 253 for more information.</td></tr><tr><td>Hardware switch</td><td>A hardware switch is a virtual switch interface implemented at the hardware level that allows member interfaces to be added to it. Devices connected to member interfaces communicate on the same subnet. A hardware switch relies on specific hardware to optimize processing and supports the Spanning Tree Protocol (STP).See Hardware switch on page 256 for more information.</td></tr><tr><td>Zone</td><td>A zone is a logical group containing one or more physical or virtual interfaces. Grouping interfaces in zones can simplify firewall policy configurations.See Zone on page 265 for more information.</td></tr><tr><td>Virtual wire pair</td><td>A virtual wire pair (VWP) is an interface that acts like a virtual wire consisting of two interfaces, with an interface at each of the wire. No IP addressing is configured on a VWP, and communication is restricted between the two interfaces using firewall policies.See Virtual wire pair on page 267 for more information.</td></tr><tr><td>FortiExtender WAN extension</td><td>A FortiExtender WAN extension is a managed interface that allows a connected FortiExtender to provide WAN connectivity to the FortiGate.See FortiExtender on page 689 for more information.</td></tr><tr><td>FortiExtender LAN extension</td><td>A FortiExtender LAN extension is a managed interface that allows a connected FortiExtender to provide LAN connectivity to the FortiGate.See FortiExtender on page 689 for more information.</td></tr><tr><td>Enhanced MAC VLAN</td><td>An enhanced media access control (MAC) VLAN, or EMAC VLAN, interface allows a physical interface to be virtually subdivided into multiple virtual interfaces with different MAC addresses. In FortiOS, the EMAC VLAN functionality acts like a bridge.See Enhanced MAC VLAN on page 274 for more information.</td></tr><tr><td>VXLAN</td><td>A Virtual Extensible LAN (VXLAN) interface encapsulates layer 2 Ethernet frames within layer 3 IP packets and is used for cloud and data center networks.See VXLAN on page 277 for more information.</td></tr><tr><td>Tunnel</td><td>A tunnel virtual interface is used for IPsec interface-based or GRE tunnels and are created when configuring IPsec VPN and GRE tunnels, respectively. The tunnel interface can be configured with IP addresses on both sides of the tunnel since this is a requirement when using a tunnel interface with a dynamic routing protocol.See OSPF with IPsec VPN for network redundancy on page 2879, GRE over IPsec on page 2686, and Cisco GRE-over-IPsec VPN on page 2720 for more information.In some edge cases, users attempting to encapsulate an IPsec tunnel interface inside another (IPsec-over-IPsec) may be able to do so in the GUI. However, this is not a supported configuration.</td></tr><tr><td>WiFi SSID</td><td>A WiFi SSID interface is used to control wireless network user access to a wireless local radio on a FortiWiFi or to a wireless access point using a FortiAP. The SSID is created using the WiFi &amp; Switch Controller &gt; SSIDs page, and it appears in the Network &gt; Interfaces page once it is created.See Defining a wireless network interface (SSID) in the FortiWiFi and FortiAP Configuration Guide for more information.</td></tr><tr><td>VDOM link</td><td>A VDOM link allows VDOMs to communicate internally without using additional physical interfaces.See Inter-VDOM routing for more information.</td></tr></table>

# Interface settings

Administrators can configure both physical and virtual FortiGate interfaces in Network $>$ Interfaces. There are different options for configuring interfaces when FortiGate is in NAT mode or transparent mode. 

The available options will vary depending on feature visibility, licensing, device model, and other factors. The following list is not comprehensive. 

# To configure an interface in the GUI:

1. Go to Network $>$ Interfaces. 

2. Click Create New $>$ Interface. 

3. Configure the interface fields: 

<table><tr><td>Interface Name</td><td>Physical interface names cannot be changed.</td></tr><tr><td>Alias</td><td>Enter an alternate name for a physical interface on the FortiGate unit. This field appears when you edit an existing physical interface. The alias does not appear in logs.
The maximum length of the alias is 25 characters.</td></tr><tr><td>Type</td><td>The configuration type for the interface, such as VLAN, Software Switch, 802.3ad Aggregate, and others.</td></tr><tr><td>Interface</td><td>This field is available when Type is set to VLAN.
Select the name of the physical interface that you want to add a VLAN interface to. Once created, the VLAN interface is listed below its physical interface in the Interface list.
You cannot change the physical interface of a VLAN interface.</td></tr><tr><td>VLAN ID</td><td>This field is available when Type is set to VLAN.
Enter the VLAN ID. The VLAN ID can be any number between 1 and 4094 and must match the VLAN ID added by the IEEE 802.1Q-compliant router or switch that is connected to the VLAN subinterface.
The VLAN ID can be edited after the interface is added.</td></tr><tr><td>VRF ID</td><td>Virtual Routing and Forwarding (VRF) allows multiple routing table instances to coexist on the same router. One or more interface can have a VRF, and packets are only forwarded between interfaces with the same VRF.</td></tr><tr><td>Virtual Domain</td><td>Select the virtual domain to add the interface to.
Only administrator accounts with the super_admin profile can change the Virtual Domain.</td></tr><tr><td>Interface Members</td><td>This section can have different formats depending on the Type.
Members can be selected for some interface types:
• Software Switch or Hardware Switch: Specify the physical and wireless interfaces joined into the switch.</td></tr><tr><td></td><td>• 802.3ad Aggregate or Redundant Interface: This field includes the available and selected interface lists.</td></tr><tr><td>Role</td><td>Set the role setting for the interface. Different settings will be shown or hidden when editing an interface depending on the role:
• LAN: Used to connected to a local network of endpoints. It is default role for new interfaces.
• WAN: Used to connected to the internet. When WAN is selected, the Estimated bandwidth setting is available, and the following settings are not: DHCP server, Create address object matching subnet, Device detection, Security mode, One-arm sniffer, Dedicate to extension/fortiap modes, and Admission Control.and will show Estimated Bandwidth settings.
• DMZ: Used to connected to the DMZ. When selected, DHCP server and Security mode are not available.
• Undefined: The interface has no specific role. When selected, Create address object matching subnet is not available.</td></tr><tr><td>Estimated bandwidth</td><td>The estimated WAN bandwidth.
The values can be entered manually, or saved from a speed test executed on the interface. The values can be used in SD-WAN rules that use the Maximize Bandwidth or Best Quality strategy.</td></tr><tr><td>Traffic mode</td><td>This option is only available when Type is WiFi SSID.
• Tunnel: Tunnel to wireless controller
• Bridge: Local bridge with FortiAP's interface
• Mesh: Mesh downlink</td></tr><tr><td>Address</td><td></td></tr><tr><td>Addressing mode</td><td>Select the addressing mode for the interface.
• Manual: Add an IP address and netmask for the interface. If IPv6 configuration is enabled, you can add both an IPv4 and an IPv6 address.
• DHCP: Get the interface IP address and other network settings from a DHCP server.
• Auto-managed by IPAM: Assign subnets to prevent duplicate IP addresses from overlapping within the same Security Fabric. See IPAM on page 478.
• PPPoE: Get the interface IP address and other network settings from a PPPoE server. This option is only available on entry-level FortiGate models.
• One-Arm Sniffer: Set the interface as a sniffer port so it can be used to detect attacks. See One-arm sniffer on page 211.</td></tr><tr><td>IP/Netmask</td><td>If Addressing Mode is set to Manual, enter an IPv4 address and subnet mask for the interface. FortiGate interfaces cannot have multiple IP addresses on the same subnet.</td></tr><tr><td>IPv6 addressing mode</td><td>Select the addressing mode for the interface:</td></tr><tr><td></td><td>• Manual: Add an IP address and netmask for the interface.
• DHCP: Get the interface IP address and other network settings from a DHCP server.
• Delegated: Select an IPv6 upstream interface that has DHCPv6 prefix delegation enabled, and enter an IPv6 subnet if needed. The interface will get the IPv6 prefix from the upstream DHCPv6 server that is connected to the IPv6 upstream interface, and form the IPv6 address with the subnet configured on the interface.</td></tr><tr><td>IPv6 Address/Prefix</td><td>If Addressing Mode is set to Manual and IPv6 support is enabled, enter an IPv6 address and subnet mask for the interface. A single interface can have an IPv4 address, IPv6 address, or both.</td></tr><tr><td>Auto configure IPv6 address</td><td>Automatically configure an IPv6 address using Stateless Address Auto-configuration (SLAAC). This option is available when IPv6 addressing mode is set to Manual.</td></tr><tr><td>DHCPv6 prefix delegation</td><td>Enable/disable DHCPv6 prefix delegation, which can be used to delegate IPv6 prefixes from an upstream DHCPv6 server to another interface or downstream device. When enabled, there is an option to enable a DHCPv6 prefix hint that helps the DHCPv6 server provide the desired prefix.</td></tr><tr><td>Create address object matching subnet</td><td>This option is available and automatically enabled when Role is set to LAN or DMZ. This creates an address object that matches the interface subnet and dynamically updates the object when the IP/Netmask changes. See Interface subnet on page 1891 for more information.</td></tr><tr><td>Secondary IP Address</td><td>Add additional IPv4 addresses to this interface.</td></tr><tr><td colspan="2">Administrative Access</td></tr><tr><td>IPv4 Administrative Access</td><td>Select the types of administrative access permitted for IPv4 connections to this interface. See Configure administrative access to interfaces on page 206.</td></tr><tr><td>IPv6 Administrative Access</td><td>Select the types of administrative access permitted for IPv6 connections to this interface. See Configure administrative access to interfaces on page 206.</td></tr><tr><td>DHCP Server</td><td>Enable a DHCP server for the interface. See DHCP servers and relays on page 497.</td></tr><tr><td>Stateless Address Auto-configuration (SLAAC)</td><td>Enable to provide IPv6 addresses to connected devices using SLAAC.</td></tr><tr><td>DHCPv6 Server</td><td>Select to enable a DHCPv6 server for the interface. When enabled, you can configure DNS service settings: Delegated (delegate the DNS received from the upstream server), Same as System DNS, or Specify (up to four servers).</td></tr><tr><td></td><td>You can also enable Stateful serverto configure the DHCPv6 server to be stateful. Manually enter the IP range, or use Delegated mode to delegate IP prefixes from an upstream DHCPv6 server connected to the upstream interface.</td></tr><tr><td colspan="2">Network</td></tr><tr><td>Device Detection</td><td>Enable/disable passively gathering device identity information about the devices on the network that are connected to this interface.</td></tr><tr><td>Security Mode</td><td>Enable/disable captive portal authentication for this interface. After enabling captive portal authentication, you can configure the authentication portal, user and group access, custom portal messages, exempt sources and destinations/services, and redirect after captive portal.</td></tr><tr><td colspan="2">DSL Settings</td></tr><tr><td>Physical mode</td><td>Set to ADSL or VDSL.</td></tr><tr><td>Transfer mode</td><td>Set to PTM or ATM.
If the Transfer mode is set to ATM, the Virtual channel identification, Virtual path identification, ATM protocol, and MUX type can be configured.</td></tr><tr><td colspan="2">Traffic Shaping</td></tr><tr><td>Outbound shaping profile</td><td>Enable/disable traffic shaping on the interface. This allows you to enforce bandwidth limits on individual interfaces. See Interface-based traffic shaping profile on page 1983 for more information.</td></tr><tr><td colspan="2">Miscellaneous</td></tr><tr><td>Comments</td><td>Enter a description of the interface of up to 255 characters.</td></tr><tr><td>Status</td><td>Enable/disable the interface.
• Enabled: The interface is active and can accept network traffic.
• Disabled: The interface is not active and cannot accept traffic.</td></tr></table>

# 4. Click OK.


To configure an interface in the CLI:


```txt
config system interface edit <name> set vdom <VDOM_name> set mode {static | dhcp | pppoe} set ip <IP_address/netmask> set security-mode {none | captive-portal | 802.1X} set egress-shaping-profile <profile> set device-identification {enable | disable} set allowaccess {ping https ssh http snmp telnet fgfm radius-acct probe-response fabric ftm} set eap-suppliant {enable | disable} set eap-method {peap | tls} 
```

```txt
set eap-identity <identity>  
set eap-password <password>  
set eap-ca-cert <CA_cert>  
set eap-user-cert <user_cert>  
set secondary-IP enable  
config secondaryip  
edit 1  
set ip 9.1.1.2 255.255.255.0  
set allowaccess ping https ssh snmp http  
next  
end  
next  
end 
```

# Configure administrative access to interfaces

You can configure the protocols that administrators can use to access interfaces on the FortiGate. This helps secure access to the FortiGate by restricting access to a limited number of protocols. It helps prevent users from accessing interfaces that you don't want them to access, such as public-facing ports. 

As a best practice, you should configure administrative access when you're setting the IP address for a port. 

# To configure administrative access to interfaces in the GUI:

1. Go to Network > Interfaces. 

2. Create or edit an interface. 

3. In the Administrative Access section, select which protocols to enable for IPv4 and IPv6 Administrative Access. 

<table><tr><td>Industrial Connectivity</td><td>Allow Industrial Connectivity service access to proxy traffic between serial port and TCP/IP. 
Available with FortiGate Rugged models equipped with a serial RS-232 (DB9/RJ45) interface and when Role is set to Undefined or WAN. See Industrial Connectivity on page 938.</td></tr><tr><td>HTTPS</td><td>Allow secure HTTPS connections to the FortiGate GUI through this interface. If configured, this option is enabled automatically.</td></tr><tr><td>HTTP</td><td>Allow HTTP connections to the FortiGate GUI through this interface. This option can only be enabled if HTTPS is already enabled.</td></tr><tr><td>PING</td><td>The interface responds to pings. Use this setting to verify your installation and for testing.</td></tr><tr><td>FMG-Access</td><td>Allow FortiManager authorization automatically during the communication exchanges between FortiManager and FortiGate devices.</td></tr><tr><td>SSH</td><td>Allow SSH connections to the CLI through this interface.</td></tr><tr><td>SNMP</td><td>Allow a remote SNMP manager to request SNMP information by connecting to this interface.</td></tr><tr><td>FTM</td><td>Allow FortiToken Mobile Push (FTM) access.</td></tr><tr><td>RADIUS Accounting</td><td>Allow RADIUS accounting information on this interface.</td></tr><tr><td>Probe Response</td><td>Allow probe responses. This option can only be enabled in the CLI.</td></tr><tr><td>Security Fabric Connection</td><td>Allow Security Fabric access. This enables FortiTelemetry and CAPWAP.</td></tr><tr><td>Speed Test</td><td>Allow this interface to listen to speed test sender requests.
To allow the FortiGate to be configured as speed test server, configure the following:
config system global
set speedtest-server {enable | disable}
end
For more detail, see Running speed tests from the hub to the spokes in dial-up IPsec tunnels on page 1165.</td></tr><tr><td>SCIM</td><td>Allow SCIM access.</td></tr></table>

# Media type for interfaces that support transceiver modules

Some FortiGate models have interfaces that support a wide range of transceiver modules. These modules can generally be categorized as: 

l Short-range (SR) - designed to transmit data over a short distance (up to $3 0 0 ~ \mathsf { m }$ ) over an optical cable. 

l Long-Range (LR) - designed to transmit data over long distances (up to $1 0 ~ { \mathsf { k m } }$ ) over an optical cable. 

l Copper (CR) - designed to transmit data over various distances over a copper cable. 

When a transceiver module is inserted into the FortiGate interface, the proper media type needs to be configured in the interface settings, based on the type of transceiver: 

```txt
config system interface edit <interface> set mediatype{sr|lr|cr} next   
end 
```

The actual media types may differ between models and/or interfaces on the same model. For instance, some FortiGate models support sr4, lr4, and cr4, representing a 4-lane transceiver module. 

In any case, select the media type that matches the module. Do not use, for example, the cr type for an optical transceiver or sr/lr for a copper one. 

Additionally, the configured speed must be compatible with the chosen media type. Any mismatch between media type and speed will result in link failures or prevent the interface from coming up. FortiGate typically enforces these constraints to avoid misconfiguration, but it is best practice to verify compatibility before applying settings. 

# FEC implementations on 10G, 25G, 40G, and 100G interfaces

Only supported FEC (forward error correction) implementations are allowed to be configured on 10G, 25G, 40G, and 100G interfaces based on the speed that is selected. 

l For 1000M, 10G, or 40G interfaces, FEC is not supported and the option is disabled. 

l For 25G and 100G interfaces, FEC is automatically set to cl91-rs-fec by default. 

# To configure an interface for FEC:

```typescript
config system interface edit <name> set speed {10000full | 1000full | 100Gauto | 100Gfull | 25000auto | 25000full | 40000full} set mediatype {sr4 | lr4 | cr4} set forward-error-correction {disable | cl91-rs-fec | cl74-fc-fec} next end 
```

# Option

# Description

```txt
speed {10000full | 1000full  
| 100Gauto | 100Gfull  
| 25000auto |  
25000full | 40000full} 
```

Set the interface speed: 

l 10000full: 10G full-duplex 

l 1000full: 1000M full-duplex 

l 100Gauto: 100G auto-negotiation 

l 100Gfull: 100G full-duplex 

l 25000auto: 25G auto-negotiation 

l 25000full: 25G full-duplex 

l 40000full: 40G full-duplex 

```txt
mediatype{sr4|1r4|cr4} 
```

Set the media type to use: 

l sr4: short-range transceiver (4-lane) 

l lr4: long-range transceiver (4-lane) 

l cr4: copper transceiver (4-lane) 

```css
forward-error-correction {disable | cl91-rs-fec | cl74-fc-fec} 
```

Set the forward error correction type: 

l disable: disable forward error correction 

l cl91-rs-fec: Reed-Solomon (FEC CL91) 

l cl74-fc-fec: Firecode (FEC CL74) 

# To change the interface speed from 40G to 100G:

```txt
config system interface edit port26 set speed 100Gfull next end 
```

The speed/mediatype/FEC of port26 will be changed from 40000full/sr4/disable to 100Gfull/sr4/cl91- 

```txt
rs-fec.  
Do you want to continue? (y/n) y 
```

Since the speed changed to 100G, the mediatype setting automatically changes to sr4, and the forwarderror-correction setting automatically changes to cl91-rs-fec. When the speed was 40G, the forwarderror-correction setting was disabled. 

# Interface MTU packet size

Changing the maximum transmission unit (MTU) on FortiGate interfaces changes the size of transmitted packets. Most FortiGate device's physical interfaces support jumbo frames that are up to 9216 bytes, but some only support 9000 or 9204 bytes. 

To avoid fragmentation, the MTU should be the same as the smallest MTU in all of the networks between the FortiGate and the destination. If the packets sent by the FortiGate are larger than the smallest MTU, then they are fragmented, slowing down the transmission. Packets with the DF flag set in the IPv4 header are dropped and not fragmented . 

On many network and endpoint devices, the path MTU is used to determine the smallest MTU and to transmit packets within that size. 

l ASIC accelerated FortiGate interfaces, such as NP6, NP7, and SOC4 (np6xlite), support MTU sizes up to 9216 bytes. 

l FortiGate VMs can have varying maximum MTU sizes, depending on the underlying interface and driver. 

l Virtual interfaces, such as VLAN interfaces, inherit their MTU size from their parent interface. 

# To verify the supported MTU size:

```txt
config system interface  
edit <interface>  
set mtu-override enable  
set mtu <integer>  
next  
end 
```

# To change the MTU size:

```txt
config system interface  
edit <interface>  
set mtu-override enable  
set mtu <max bytes>  
next  
end 
```

# Maximum MTU size on a path

To manually test the maximum MTU size on a path, you can use the ping command on a Windows computer. 

For example, you can send ICMP packets of a specific size with a DF flag, and iterate through increasing sizes until the ping fails. 

l The -f option specifies the Do not Fragment (DF) flag. 

l The -l option specifies the length, in bytes, of the Data field in the echo Request messages. This does not include the 8 bytes for the ICMP header and 20 bytes for the IP header. Therefore, if the maximum MTU is 1500 bytes, then the maximum supported data size is: $1 5 0 0 - 8 - 2 0 = 1 4 7 2$ bytes. 

# To determine the maximum MTU size on a path:

1. In Windows command prompt, try a likely MTU size: 

```txt
>ping 4.2.2.1 -l 1472 -f  
Pinging 4.2.2.1 with 1472 bytes of data:  
Reply from 4.2.2.1: bytes=1472 time=41ms TTL=52  
Reply from 4.2.2.1: bytes=1472 time=42ms TTL=52  
Reply from 4.2.2.1: bytes=1472 time=103ms TTL=52  
Reply from 4.2.2.1: bytes=1472 time=38ms TTL=52  
Ping statistics for 4.2.2.1:  
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),  
Approximate round trip times in milli-seconds:  
    Minimum = 38ms, Maximum = 103ms, Average = 56ms 
```

2. Increase the size and try the ping again: 

```txt
>ping 4.2.2.1 -l 1473 -f  
Pinging 4.2.2.1 with 1473 bytes of data:  
Request timed out.  
Ping statistics for 4.2.2.1:  
    Packets: Sent = 1, Received = 0, Lost = 1 (100% loss), 
```

The second test fails, so the maximum MTU size on the path is 1472 bytes + 8-byte ICMP header + 20- byte IP header $= 1 5 0 0$ bytes 

# Maximum segment size

The TCP maximum segment size (MSS) is the maximum amount of data that can be sent in a TCP segment. The MSS is the MTU size of the interface minus the 20 byte IP header and 20 byte TCP header. By reducing the TCP MSS, you can effectively reduce the MTU size of the packet. 

The TCP MSS can be configured in a firewall policy (see Configurations in the CLI on page 1697), or directly on an interface. 

# To configure the MSS on an interface:

```txt
config system interface  
edit "wan2"  
set vdom "root"  
set mode dhcp  
set allowaccess ping fgfm  
set type physical  
set tcp-mss 1448  
set role wan 
```

next end 

# One-arm sniffer

You can use a one-arm sniffer to configure a physical interface as a one-arm intrusion detection system (IDS). Traffic sent to the interface is examined for matches to the configured security profile. The matches are logged, and then all received traffic is dropped. Sniffing only reports on attacks; it does not deny or influence traffic. 

You can also use the one-arm sniffer to configure the FortiGate to operate as an IDS appliance to sniff network traffic for attacks without actually processing the packets. To configure a one-arm IDS, enable sniffer mode on a physical interface and connect the interface to the SPAN port of a switch or a dedicated network tab that can replicate the traffic to the FortiGate. 

If the one-arm sniffer option is not available, this means the interface is in use. Ensure that the interface is not selected in any firewall policies, routes, virtual IPs, or other features where a physical interface is specified. The option also does not appear if the role is set to WAN. Ensure the role is set to LAN, DMZ, or undefined. 

One-arm sniffer supports monitoring mirrored traffic that includes VLAN-tagged, VXLAN, and GRE encapsulated packets. 

The following table lists some of the one-arm sniffer settings you can configure: 

<table><tr><td>Field</td><td>Description</td></tr><tr><td>Security Profiles</td><td>The following profiles are configurable in the GUI and CLI: 
• Antivirus
• Web filter
• Application control
• IPS
• File filter
The following profiles are only configurable in the CLI: 
• Email filter
• DLP
• IPS DoS</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/087d226b11441c04a4660b235c68cffdcdab51765c12e7e40e0cc4edb4d9fca8.jpg)


Each security profile has a predefined profile for One-Arm Sniffer called snifferprofile. The sniffer-profile can be viewed or edited from the GUI through the Edit Interface page only. Please refer to the Example configuration on page 212 for a demonstration. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/a1516f9cd3d416669b360178ed3277a4104c51fa35b3e3ec47a700dda753b08e.jpg)


The sniffer traffic log is generated by the IPS engine. If no UTM profile is enabled in the sniffer policy, then the IPS engine is not running and no sniffer traffic log is generated. If a UTM profile is enabled in the sniffer policy: 

l When Log allowed traffic is set to Security events (utm in the CLI), only security events are logged in the sniffer traffic log. 

l When Log allowed traffic is set to All sessions (all in the CLI), clean traffic and security events are logged in sniffer traffic log. 

# CPU usage and packet loss

Traffic scanned on the one-arm sniffer interface is processed by the CPU, even if there is an SPU, such as NPU or CP, present. The one-arm sniffer may cause higher CPU usage and perform at a lower level than traditional inline scanning, which uses NTurbo or CP to accelerate traffic when present. 

The absence of high CPU usage does not indicate the absence of packet loss. Packet loss may occur due to the capacity of the TAP devices hitting maximum traffic volume during mirroring, or on the FortiGate when the kernel buffer size is exceeded and it is unable to handle bursts of traffic. 

# Example configuration

The following example shows how to configure a file filter profile that blocks PDF and RAR files used in a one-arm sniffer policy. 

# To configure a one-arm sniffer policy in the GUI:

1. Go to Network $>$ Interfaces and double-click a physical interface to edit it. 

2. For Role, select either LAN, DMZ, or Undefined. 

3. For Addressing Mode, select One-Arm Sniffer. 

# Edit Interface

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/535a687782127c41f142d4bd5424a41b139a028806e2b5b56fa68dc3a9fb5121.jpg)


4. In the Security Profiles section, enable File Filter and click Edit. The Edit File Filter Profile pane opens. 

5. In the Rules table, click Create New. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/76e956daeca25555b392326570fc4d31f8f447d0c12702872129d43e358b2de2.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/50adb4651c3c2e668b5051f674e7173bc9a4f1870dd4a649d3c9bfc975d23b18.jpg)


6. Configure the rule: 

a. For File types, click the $^ +$ and select pdf and rar. 

b. For Action, select Block. 

c. Click OK to save the rule. 

7. Click OK to save the file filter profile. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/1df40d629e0d20f3cf23d0f8dd26aa6809b538bd91126277af77bd721edb9b1c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/fa10c755866a2d4f635d322a6fd41a8f3fa3d69edbb15cd1dc352f381d7ac602.jpg)


8. Click OK to save the interface settings. 

9. Go to Log & Report $>$ Security Events to view the File Filter logs. 

<table><tr><td>Date/Time</td><td>Service</td><td>Action</td><td>URL</td><td>File Name</td><td>Matched file name</td><td>File Type</td><td>Matched file type</td><td>Filter Name</td></tr><tr><td>9 minutes ago</td><td>FTP</td><td>passthrough</td><td></td><td>hello2.pdf</td><td></td><td>pdf</td><td></td><td>file</td></tr><tr><td>10 minutes ago</td><td>FTP</td><td>passthrough</td><td></td><td>test.rar</td><td></td><td>rar</td><td></td><td>file</td></tr></table>

# To configure a one-arm sniffer policy in the CLI:

1. Configure the interface: 

```txt
config system interface  
edit "s1"  
set vdom "root"  
set ips-sniffer-mode enable  
set type physical  
set role undefined  
set snmp-index 31  
next  
end 
```

2. Configure the file filter profile: 

```txt
config file-filter profile
edit "sniffer-profile"
set comment "File type inspection."
config rules 
```

```html
edit "1" set protocol http ftp smtp imap pop3 cifs set action block set file-type "pdf" "rar" next end next end 
```

3. Configure the firewall sniffer policy: 

```txt
config firewallsniffer edit1 setinterface"s1" setfile-filter-profile-status enable set file-filter-profile "sniffer-profile" next end 
```

4. View the log: 

```txt
execute log filter category 19  
# execute log display  
1 logs found.  
1 logs returned. 
```

```html
1: date=2020-12-29 time=09:14:46 eventtime=1609262086871379250 tz=-0800" logid="1900064000" type="utm" subtype="file-filter" eventtype="file-filter" level="warning" vd="root" policyid=1 sessionid=792 srcip=172.16.200.55 srcport=20 srcintf="s1" srcintfrole="undefined" dstip=10.1.100.11 dstport=56745 dstintf="s1" dstintfrole="undefined" proto=6 service="FTP" profile="sniffer-profile" direction="outgoing" action="blocked" username="hello.pdf" filesize=9539 filetype="pdf" msg="File was blocked by file filter." 
```

# Interface migration wizard

The Integrate Interface option on the Network $>$ Interfaces page helps migrate a physical port into another interface or interface type such as aggregate, software switch, redundant, zone, or SD-WAN zone. The FortiGate will migrate object references either by replacing the existing instance with the new interface, or deleting the existing instance based on the user's choice. Users can also change the VLAN ID of existing VLAN sub-interface or FortiSwitch VLANs. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/36dd4be2b8fdf7b6913252b02334e2ce2653dc9f70caf5dbb202ba901dc0f594.jpg)


The interface migration wizard does not support turning an aggregate, software switch, redundant, zone, or SD-WAN zone interface back into a physical interface. 

# Integrating an interface

In this example, a DHCP server interface is integrated into a newly created redundant interface, which transfers the DHCP server to a redundant interface. 

# To integrate an interface:

1. Go to Network $>$ Interfaces and select an interface in the list. 

2. Click Integrate Interface. The wizard opens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/9d5a815b6e2627f1508c9f93ce545f8325770059858147003373b1a327cd8566.jpg)


Alternatively, select an interface in the list. Then right-click and select Integrate Interface. 

# 3. Select Migrate to Interface and click Next.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/8548956b3969c2df8c261a8db6fa1a573f9ce75b6847c70902b0e821da111749.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/212d28abaebf9604633230c328c7d47e9d93239aa388bc11e15de0e200a360d5.jpg)


# 4. Select Create an Interface. Enter a name (rd1) and set the Type to Redundant.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/8064ff909c70b6600303e78a3cd198613bfcb6f97d166c0c046f86b020512fed.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/6c29a82005e50ffb7279bb3af7080f47223594993422e2eb56e3d8c298dc1cef.jpg)


5. Click Next. The References sections lists the associated services with options to Replace Instance or Delete Entry. 

6. For the DHCP server Action, select Replace Instance and click Create. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/d7dea02fa60617f4725384ce943c448afa3c0b58d631f8912b44840cc65219ee.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/9144ae539bdaa65bfcddbe6d7836899ba4803e4dd9b253fd3cf567ab328b82bb.jpg)


7. The migration occurs automatically and the statuses for the object and reference change to Updated entry. Click Close. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/e02514ea707a54d87d72131e16113aed9e543861e62edad2727e75cfe8efe9b1.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/e5f1332fa07c2db189cbb593003af85531a31f2329097365760d09416c84627c.jpg)


# Changing the VLAN ID

In this example, the VLAN ID of InternalVLAN is changed from 11 to 22. 

# To change the VLAN ID:

1. Go to Network $>$ Interfaces and edit an existing interface. 

2. Beside the VLAN ID field, click Edit. The Update VLAN ID window opens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/1d8bcb596b0c0a515d723040353ca055dbb897992e631f09f11a704f1ecb25a5.jpg)


3. Enter the new ID (22) and click Next. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/cfc90e831129c3aa9e1874461e68459f4b69df0f603f16544d2cfe264328c18e.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/e86d14e839b920738fec7928aa36f4668657ad2c67bc38f852d41e2b63e16ac3.jpg)


4. Verify the changes, then click Update and OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/89fdb9fd1f474bf136f567762831b9319007daafb92023d02b5e00363882e6f3.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/07602238bbbc91dc708735758f77d83810c6a3bc768c0795727691ea8ad232f2.jpg)


5. The target object status changes to Updated entry. Click Close. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/e7f75178547060bf063075fde4df6dfd18dd3527e604b672b9f66abaa61794cd.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/ed3f810d6d7b00552c8365d8b08b2ab4061d74f6dd309980574e3eae77db2d1b.jpg)


In the interface settings, the ID displays as 22. 


Edit Interface


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/af97d9a241f3a1dd2b916244a63e2bfb4255f96bf0024af6d4f600d04ea29b37.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/6e7ebde2499c1cdf220d459e47d7bdc2c39f4de02a4177d495ad515ad2eabefe.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/2e154367c907a5a7e52019a4cad6be7177d9ae1d8ab64bcd164f0bb46923679c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/56a2e50e462570d68f9b3483dea8146e4e1134bcd0aa0ae6633cfade68196b83.jpg)


# Captive portals

A captive portal is used to enforce authentication before web resources can be accessed. Until a user authenticates successfully, any HTTP request returns the authentication page. After successfully authenticating, a user can access the requested URL and other web resources, as permitted by policies. The captive portal can also be configured to only allow access to members of specific user groups. 

Captive portals can be hosted on the FortiGate or an external authentication server. They can be configured on any network interface, including VLAN and WiFi interfaces. On a WiFi interface, the access point appears open, and the client can connect to access point with no security credentials, but then sees the captive portal authentication page. See Captive Portal Security, in the FortiWiFi and FortiAP Configuration Guide for more information. 

All users on the interface are required to authenticate. Exemption lists can be created for devices that are unable to authenticate, such as a printer that requires access to the internet for firmware upgrades. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/41f5603f7e1be41ba179a84bca247f02c4e9a39f4552c6a7a56897765e319364.jpg)


When configuring a bridge mode SSID, you do not need to enable captive portal. 

# To configure a captive portal in the GUI:

1. Go to Network $>$ Interfaces and edit the interface that the users connect to. The interface Role must be LAN or Undefined. 

2. Enable Security mode. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/bba62ed4086a7bfaa0c5567818807c27cdab3c417ca3f20b6be1c0c5c2b8a11d.jpg)


3. Configure the following settings, then click OK. 

<table><tr><td>Authentication Portal</td><td>Configure the location of the portal:
· Local: the portal is hosted on the FortiGate unit.
· External: enter the FQDN or IP address of external portal.</td></tr><tr><td>User access</td><td>Select if the portal applies to all users, or selected user groups:
· Restricted to Groups: restrict access to the selected user groups.
The Login page is shown when a user tries to log in to the captive portal.
· Allow all: all users can log in, but access will be defined by relevant policies. The Disclaimer page is shown when a user tried to log in to the captive portal.</td></tr><tr><td>Customize portal messages</td><td>Enable to use custom portal pages, then select a replacement message group. See Custom captive portal pages on page 222.</td></tr><tr><td>Exempt sources</td><td>Select sources that are exempt from the captive portal.
Each exemption is added as a rule in an automatically generated exemption list.</td></tr><tr><td>Exempt destinations/services</td><td>Select destinations and services that are exempt from the captive portal.
Each exemption is added as a rule in an automatically generated exemption list.</td></tr><tr><td>Redirect after Captive Portal</td><td>Configure website redirection after successful captive portal authentication:
· Original Request: redirect to the initially browsed to URL.
· Specific URL: redirect to the specified URL.</td></tr></table>

# To configure a captive portal in the CLI:

1. If required, create a security exemption list: 

```txt
config user security-exempt-list
edit <list>
    config rule
    edit 1
    set srcaddr <source(s)>
    set dstaddr <source(s)> 
```

```txt
set service <service(s)>   
next   
edit 2   
set srcaddr <source(s)>   
set dstaddr <source(s)>   
set service <service(s)>   
next   
end   
next   
end 
```

2. Configure captive portal authentication on the interface: 

```txt
config system interface  
edit <interface>  
set security-mode {none | captive-portal}  
set security-external-web <string>  
set replacemsg-override-group <group>  
set security-nilst <string>  
set security-exempt-list <list>  
set security-groups <group(s)>  
next  
end 
```

# Custom captive portal pages

Portal pages are HTML files that can be customized to meet user requirements. 

Most of the text and some of the HTML in the message can be changed. Tags are enclosed by double percent signs (%%); most of them should not be changed because they might carry information that the FortiGate unit needs. For information about customizing replacement messages, see Modifying replacement messages on page 3809. 

The images on the pages can be replaced. For example, your organization's logo can replace the Fortinet logo. For information about uploading and using new images in replacement messages, see Replacement message images on page 3811. 

The following pages are used by captive portals: 

<table><tr><td>Login Page</td><td>Requests user credentials.
The %QUESTION%% tag provides the Please enter the required information to continue. text.
This page is shown to users that are trying to log in when User access is set to Restricted to Groups.</td></tr><tr><td>Login Failed Page</td><td>Reports that incorrect credentials were entered, and requests correct credentials.
The %FAILED_MESSAGE%% tag provides the Firewall authentication failed. Please try again. text.</td></tr><tr><td>Disclaimer Page</td><td>A statement of the legal responsibilities of the user and the host organization that the user must agree to before proceeding. This page is shown users that are trying to log in when User access is set to Allow all.</td></tr><tr><td>Declined Disclaimer Page</td><td>Shown if the user does not agree to the statement on the Disclaimer page. Access is denied until the user agrees to the disclaimer.</td></tr></table>

# Configuring a FortiGate interface to act as an 802.1X supplicant

A FortiGate interface can be configured to act as a 802.1X supplicant. The settings can be enabled on the network interface in the CLI. The EAP authentication method can be either PEAP or TLS using a user certificate. 

```txt
config system interface  
edit <interface>  
set eap-suppliant {enable | disable}  
set eap-method {peap | TLS}  
set eap-identity <identity>  
set eap-password <password>  
set eap-ca-cert <CA_cert>  
set eap-user-cert <user_cert>  
next  
end 
```

# Example

In this example, the FortiGate connects to an L3 switch that is not physically secured. All devices that connect to the internet through the L3 switch must be authenticated with 802.1X on the switch port by either a username and password (PEAP), or a user certificate (TLS). Configuration examples for both EAP authentication methods on port33 are shown. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/7017be6259ebc6e7456ad4d8e0cf5852b557c15a8b30d6db5d25e76901be1ed3.jpg)


# To configure EAP authentication with PEAP:

1. Configure the interface: 

```txt
config system interface  
edit "port33"  
set vdom "vdom1"  
set ip 7.7.7.2 255.255.255.0  
set allowaccess ping https ssh snmp http telnet fgfm radius-acct probe-response fabric  
set stpforward enable  
set type physical 
```

```txt
set snmp-index 42 set eap-suppliant enable set eap-method peap set eap-identity "test1" set eap-password \*\*\*\*\*\*\*\* next end 
```

2. Verify the interface's PEAP authentication details: 

diagnose test app eap_supp 2   
Interface: port33   
status:Authorized   
method: PEAP   
identity: test1   
ca_cert:   
client_cert:   
private_key:   
last_eapol_src $= 70:4c:a5:3b:0b:c6$ 

Traffic is able to pass because the status is authorized. 

# To configure EAP authentication with TLS:

1. Configure the interface: 

```txt
config system interface edit "port33" set vdom "vdom1" set ip 7.7.7.2 255.255.255.0 set allowaccess ping https ssh snmp http telnet fgfm radius-acct probe-response fabric set stpforward enable set type physical set snmp-index 42 set eap-suppliant enable set eap-method TLS set eap-identity "test2@fortiqa.net" set eap-ca-cert "root_G_CA_Cert_1.cer" set eap-user-cert "root_eap_client_global.cer" next end 
```

2. Verify the interface's TLS authentication details: 

```textproto
# diagnose test application eap_supp 2
Interface: port33
status:Authorized
method: TLS
identity: test2@fortiqa.net
ca_cert: /etc/cert/ca/root_G_CA_Cert_1.cer
client_cert: /etc/cert/local/root_eap_client_global.cer 
```

```txt
private_key: /etc/cert/local/root_eap_client_global.key  
last_eapol_src =70:4c:a5:3b:0b:c6 
```

Traffic is able to pass because the status is authorized. 

# Auto speed negotiation for 10G Base-T on FortiGate 100xF devices

Auto speed negotiation on the 10G Base-T interface allows the 1G/10G copper ports on the FortiGate 100xF devices to automatically handle both 1G and 10G speeds and duplex settings, eliminating the need for manual adjustments. 

```txt
config system interface edit "port1" set speed auto next end 
```

# Example

l When the peer uses 1G and the speed is the default value: 

```txt
config system interface edit "port1" set vdom "root" set type physical set speed 10000auto next end 
```

The port is down because of the different speeds: 

get sys int physical port1 $= =$ [onboard] $= =$ [port1] mode: static ip: 0.0.0.0 0.0.0.0 ipv6::/0 status: down speed: n/a FEC: none FEC_cap:{none} 

l After the speed is set to auto: 

```txt
config system interface edit "port1" set speed auto next end 
```

The port is up and auto negotiates to the correct speed and duplex setting: 

get sys int physical port1 $= =$ [onboard] $\equiv = [\mathrm{port1}]$ mode: static ip:0.0.0.0 0.0.0.0 ipv6::/0 status: up speed: 1000Mbps (Duplex: full) FEC: none FEC_cap:{none} 

# Physical interface

A FortiGate has several physical interfaces that can connect to Ethernet or optical cables. Depending on the FortiGate model, it can have a varying combination of Ethernet, small form-factor pluggable (SFP), and enhanced small form-factor pluggable $( \mathsf { S F P + } )$ interfaces. 

The port names, as labeled on the FortiGate, appear in the interfaces list on the Network $>$ Interfaces page. Hover the cursor over a port to view information, such as the name and the IP address. 

Refer to Configuring an interface for basic GUI and CLI configuration steps. 

# Displaying transceiver status information for SFP and SFP+ interfaces

Transceiver status information for SFP and $\mathsf { S F P + }$ interfaces installed on the FortiGate can be displayed in the GUI and CLI. For example, the type, vendor name, part number, serial number, and port name. The CLI output includes additional information that can be useful for diagnosing transmission problems, such as the temperature, voltage, and optical transmission power. 

# To view transceiver status information in the GUI:

1. Go to Network $>$ Interfaces. The Transceiver column is visible in the table, which displays the transceiver vendor name and part number. 

2. Hover the cursor over a transceiver to view more information. 

# To view transceiver status information in the CLI:

```txt
get system interface transceiver   
Interface port9 - SFP/SFP+ Vendor Name : FINISAR CORP. Part No. : FCLF-8521-3 Serial No. : PMS*** Interface port10 - Transceiver is not detected. Interface port11 - SFP/SFP+ Vendor Name : QNC Part No. : LCP-1250RJ3SRQN 
```

```txt
Serial No. : QNDT****  
Interface port12 - SFP/SFP+  
Vendor Name : QNC  
Part No. : LCP-1250RJ3SRQN  
Serial No. : QNDT****  
Interface s1 - SFP/SFP+  
Vendor Name : JDSU  
Part No. : PLRXPLSCS4322N  
Serial No. : CB26U****  
Interface s2 - SFP/SFP+  
Vendor Name : JDSU  
Part No. : PLRXPLSCS4321N  
Serial No. : C825U****  
Interface vw1 - Transceiver is not detected.  
Interface vw2 - Transceiver is not detected.  
Interface x1 - SFP/SFP+  
Vendor Name : Fortinet  
Part No. : LCP-10GRJ3SRFN  
Serial No. : 19090910****  
Interface x2 - Transceiver is not detected.  
SFP/SFP+ Temperature (Celsius) Voltage (Volts) Optical Tx Bias (mA) Optical Tx Power (dBm) Optical Rx Power (dBm)  
port9 N/A N/A N/A N/A N/A N/A  
port11 N/A N/A N/A N/A N/A N/A  
port12 N/A N/A N/A N/A N/A N/A  
s1 38.3 3.35 6.80 -2.3 -3.2  
s2 42.1 3.34 7.21 -2.3 -3.0  
x1 N/A N/A N/A N/A N/A 
```

# VLAN

Virtual local area networks (VLANs) multiply the capabilities of your FortiGate and can also provide added network security. VLANs use ID tags to logically separate devices on a network into smaller broadcast domains. These smaller domains forward packets only to devices that are part of that VLAN domain. This reduces traffic and increases network security. 

# VLANs in NAT mode

In NAT mode, the FortiGate unit functions as a layer-3 device. In this mode, the FortiGate unit controls the flow of packets between VLANs and can also remove VLAN tags from incoming VLAN packets. The FortiGate unit can also forward untagged packets to other networks such as the Internet. 

In NAT mode, the FortiGate unit supports VLAN trunk links with IEEE 802.1Q-compliant switches or routers. The trunk link transports VLAN-tagged packets between physical subnets or networks. When you add VLAN subinterfaces to the FortiGate's physical interfaces, the VLANs have IDs that match the VLAN IDs of 

packets on the trunk link. The FortiGate unit directs packets with VLAN IDs to subinterfaces with matching IDs. 

You can define VLAN subinterfaces on all FortiGate physical interfaces. However, if multiple virtual domains are configured on the FortiGate unit, you only have access to the physical interfaces on your virtual domain. The FortiGate unit can tag packets leaving on a VLAN subinterface. It can also remove VLAN tags from incoming packets and add a different VLAN tag to outgoing packets. 

Normally in VLAN configurations, the FortiGate unit's internal interface is connected to a VLAN trunk, and the external interface connects to an Internet router that is not configured for VLANs. In this configuration, the FortiGate unit can apply different policies for traffic on each VLAN interface connected to the internal interface, which results in less network traffic and better security. 

# Sample topology

In this example, two different internal VLAN networks share one interface on the FortiGate unit and share the connection to the Internet. This example shows that two networks can have separate traffic streams while sharing a single interface. This configuration can apply to two departments in a single company or to different companies. 

There are two different internal network VLANs in this example. VLAN_100 is on the 10.1.1.0/255.255.255.0 subnet, and VLAN_200 is on the 10.1.2.0/255.255.255.0 subnet. These VLANs are connected to the VLAN switch. 

The FortiGate internal interface connects to the VLAN switch through an 802.1Q trunk. The internal interface has an IP address of 192.168.110.126 and is configured with two VLAN subinterfaces (VLAN_100 and VLAN_200). The external interface has an IP address of 172.16.21.2 and connects to the Internet. The external interface has no VLAN subinterfaces. 

When the VLAN switch receives packets from VLAN_100 and VLAN_200, it applies VLAN ID tags and forwards the packets of each VLAN both to local ports and to the FortiGate unit across the trunk link. The FortiGate unit has policies that allow traffic to flow between the VLANs, and from the VLANs to the external network. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/a69782dc841d51a7aaffd20181658d0321507e1305de1b142b51bd057051ba21.jpg)


# Sample configuration

In this example, both the FortiGate unit and the Cisco 2950 switch are installed and connected and basic configuration has been completed. On the switch, you need access to the CLI to enter commands. No VDOMs are enabled in this example. 

General configuration steps include: 

1. Configure the external interface. 

2. Add two VLAN subinterfaces to the internal network interface. 

3. Add firewall addresses and address ranges for the internal and external networks. 

4. Add security policies to allow: 

l the VLAN networks to access each other. 

l the VLAN networks to access the external network. 

# To configure the external interface:

```txt
config system interface  
edit external  
set mode static  
set ip 172.16.21.2 255.255.255.0  
next  
end 
```

# To add VLAN subinterfaces:

```txt
config system interface  
edit VLAN_100  
set vdom root  
set interface internal  
set type vlan  
set vlanid 100  
set mode static  
set ip 10.1.1.1 255.255.255.0  
set allowaccess https ping  
next  
edit VLAN_200  
set vdom root  
set interface internal  
set type vlan  
set vlanid 200  
set mode static  
set ip 10.1.2.1 255.255.255.0  
set allowaccess https ping  
next  
end 
```

# To add the firewall addresses:

```txt
config firewalladdress edit VLAN_100_Net set type ipmask set subnet 10.1.1.0255.255.255.0 next edit VLAN_200_Net set type ipmask set subnet 10.1.2.0255.255.255.0 
```

```txt
next end 
```

# To add security policies:

Policies 1 and 2 do not need NAT enabled, but policies 3 and 4 do need NAT enabled. 

```tcl
config firewall policy  
edit 1  
set srcintf VLAN_100  
set srcaddr VLAN_100_Net  
set dstintf VLAN_200  
set dstaddr VLAN_200_Net  
set schedule always  
set service ALL  
set action accept  
set nat disable  
set status enable  
next  
edit 2  
set srcintf VLAN_200  
set srcaddr VLAN_200_Net  
set dstintf VLAN_100  
set dstaddr VLAN_100_Net  
set schedule always  
set service ALL  
set action accept  
set nat disable  
set status enable  
next  
edit 3  
set srcintf VLAN_100  
set srcaddr VLAN_100_Net  
set dstintf external  
set dstaddr all  
set schedule always  
set service ALL  
set action accept  
set nat enable  
set status enable  
next  
edit 4  
set srcintf VLAN_200  
set srcaddr VLAN_200_Net  
set dstintf external  
set dstaddr all  
set schedule always  
set service ALL  
set action accept  
set nat enable  
set status enable 
```

next end 

# VLANs in transparent mode

In transparent mode, the FortiGate unit behaves like a layer-2 bridge but can still provide services such as antivirus scanning, web filtering, spam filtering, and intrusion protection to traffic. Some limitations of transparent mode is that you cannot use Agentless VPN, PPTP/L2TP VPN, DHCP server, or easily perform NAT on traffic. The limits in transparent mode apply to IEEE 802.1Q VLAN trunks passing through the unit. 

You can insert the FortiGate unit operating in transparent mode into the VLAN trunk without making changes to your network. In a typical configuration, the FortiGate unit internal interface accepts VLAN packets on a VLAN trunk from a VLAN switch or router connected to internal network VLANs. The FortiGate external interface forwards VLAN-tagged packets through another VLAN trunk to an external VLAN switch or router and on to external networks such as the Internet. You can configure the unit to apply different policies for traffic on each VLAN in the trunk. 

To pass VLAN traffic through the FortiGate unit, you add two VLAN subinterfaces with the same VLAN ID, one to the internal interface and the other to the external interface. You then create a security policy to permit packets to flow from the internal VLAN interface to the external VLAN interface. If required, create another security policy to permit packets to flow from the external VLAN interface to the internal VLAN interface. Typically in transparent mode, you do not permit packets to move between different VLANs. Network protection features such as spam filtering, web filtering, and anti-virus scanning, are applied through the UTM profiles specified in each security policy, enabling very detailed control over traffic. 

When the FortiGate unit receives a VLAN-tagged packet on a physical interface, it directs the packet to the VLAN subinterface with the matching VLAN ID. The VLAN tag is removed from the packet and the FortiGate unit then applies security policies using the same method it uses for non-VLAN packets. If the packet exits the FortiGate unit through a VLAN subinterface, the VLAN ID for that subinterface is added to the packet and the packet is sent to the corresponding physical interface. 

# Sample topology

In this example, the FortiGate unit is operating in transparent mode and is configured with two VLANs: one with an ID of 100 and the other with ID 200. The internal and external physical interfaces each have two VLAN subinterfaces, one for VLAN_100 and one for VLAN_200. 

The IP range for the internal VLAN_100 network is 10.100.0.0/255.255.0.0, and for the internal VLAN_200 network is 10.200.0.0/255.255.0.0. 

The internal networks are connected to a Cisco 2950 VLAN switch which combines traffic from the two VLANs onto one in the FortiGate unit's internal interface. The VLAN traffic leaves the FortiGate unit on the external network interface, goes on to the VLAN switch, and on to the Internet. When the FortiGate units receives a tagged packet, it directs it from the incoming VLAN subinterface to the outgoing VLAN subinterface for that VLAN. 

In this example, we create a VLAN subinterface on the internal interface and another one on the external interface, both with the same VLAN ID. Then we create security policies that allow packets to travel between the VLAN_100_int interface and the VLAN_100_ext interface. Two policies are required: one for each direction of traffic. The same is required between the VLAN_200_int interface and the VLAN_200_ext interface, for a total of four security policies. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/955f35082d5539dcaf2cd9ec90ec7235250f15752064e62b2c177dea64497770.jpg)


# Sample configuration

There are two main steps to configure your FortiGate unit to work with VLANs in transparent mode: 

1. Add VLAN subinterfaces. 

2. Add security policies. 

You can also configure the protection profiles that manage antivirus scanning, web filtering, and spam filtering. 


To add VLAN subinterfaces:


```txt
config system interface  
edit VLAN_100_int  
set type vlan  
set interface internal  
set vlanid 100  
next  
edit VLAN_100_ext  
set type vlan  
set interface external  
set vlanid 100  
next  
edit VLAN_200_int  
set type vlan  
set interface internal  
set vlanid 200  
next  
edit VLAN_200_ext  
set type vlan  
set interface external  
set vlanid 200  
next  
end 
```


To add security policies:


```tcl
config firewall policy  
edit 1  
set srcintf VLAN_100_int 
```

```tcl
set srcaddr all  
set dstintf VLAN_100_ext  
set dstaddr all  
set action accept  
set schedule always  
set service ALL  
next  
edit 2  
set srcintf VLAN_100_ext  
set srcaddr all  
set dstintf VLAN_100_int  
set dstaddr all  
set action accept  
set schedule always  
set service ALL  
next  
edit 3  
set srcintf VLAN_200_int  
set srcaddr all  
set dstintf VLAN_200_ext  
set dstaddr all  
set action accept  
set schedule always  
set service ALL  
next  
edit 4  
set srcintf VLAN_200_ext  
set srcaddr all  
set dstintf VLAN_200_int  
set dstaddr all  
set action accept  
set schedule always  
set service ALL  
next  
end 
```

# Virtual VLAN switch

The hardware switch ports on FortiGate models that support virtual VLAN switches can be used as a layer 2 switch. Virtual VLAN switch mode allows 802.1Q VLANs to be assigned to ports, and the configuration of one interface as a trunk port. 

The following FortiGate series are supported in FortiOS 7.6: 40F, 50G, 60F, 70F, 70G, 80F, 90G, 100F, 120G, 200F, 200G, 300E, 400E, 400F, 600F, 700G, 900G, 1100E, 1800F, 2600F, 3000F, 3200F, 3500F, 3700F, 4200F, 4400F, and 4800F. FortiWiFi 60F models are not supported. 

The virtual-switch-vlan option must be enabled in the CLI to configure VLAN switch mode from the GUI or CLI. 

# To enable VLAN switches:

```txt
config system global set virtual-switch-vlan enable end 
```

After this setting is enabled, any previously configured hardware switches will appear in the Network > Interfaces page under VLAN Switch. 

# To enable VLAN switch mode in the GUI:

1. Go to System $>$ Settings. 

2. In the View Settings section, enable VLAN switch mode. 

3. Click Apply. 

# Basic configurations

Hardware switch ports can be configured as either a VLAN switch port or a trunk port. The available interfaces and allowable VLAN IDs that can be used depend on the FortiGate model. It is recommended to remove ports from the default VLAN switch before you begin configurations. 

# To create a new VLAN and assign ports in the GUI:

1. Go to Network $>$ Interfaces and click Create New $>$ Interface. 

2. Enter a name and configure the following: 

a. Set the Type to VLAN Switch. 

b. Enter a VLAN ID. 

c. Click the $^ +$ and add the Interface Members. 

d. Configure the Address and Administrative Access settings as needed. 

3. Click OK. 

# To create a new VLAN and assign ports in the CLI:

1. Configure the VLAN: 

```txt
config system virtual-switch edit "VLAN10" set physical-switch "sw0" set vlan 10 config port edit "internal1" next edit "internal2" next end next end 
```

2. Configure the VLAN switch interface addressing: 

```txt
config system interface  
edit "VLAN10"  
set vdom "root"  
set ip 192.168.10.99 255.255.255.0  
set allowaccess ping https ssh snmp http fgfm  
set type hard-switch  
next  
end 
```

# To designate an interface as a trunk port:

```txt
config system interface edit internal5 set trunk enable next end 
```

# Example 1: HA using a VLAN switch

In this example, two FortiGates in an HA cluster are connected to two ISP routers. Instead of connecting to external L2 switches, each FortiGate connects to each ISP router on the same hardware switch port on the same VLAN. A trunk port connects the two FortiGates to deliver the 802.1Q tagged traffic to the other. A full mesh between the FortiGate cluster and the ISP routers is achieved where no single point of failure will cause traffic disruptions. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/6d32f2c1fbe07af98b80fe126526a15c6ad392dc4e994ab94377c66d3f1a3fa7.jpg)


This example assumes that the HA settings are already configured. The interface and VLAN switch settings are identical between cluster members and synchronized. See HA using a hardware switch to replace a physical switch on page 3646 for a similar example that does not use a VLAN switch. 

# To configure the VLAN switches:

1. Configure the ISP interfaces with the corresponding VLAN IDs: 

```tcl
config system virtual-switch  
edit "ISP1"  
set physical-switch "sw0"  
set vlan 2951  
config port  
edit "port1"  
next 
```

```txt
end   
next   
edit "ISP2" set physical-switch "sw0" set vlan 2952 config port edit "port2" next end   
next   
end 
```

2. Configure the VLAN switch interface addressing: 

```tcl
config system interface  
edit "ISP1"  
set vdom "root"  
set ip 192.168.10.99 255.255.255.0  
set allowaccess ping  
set type hard-switch  
next  
edit "ISP2"  
set vdom "root"  
set ip 192.168.20.99 255.255.255.0  
set allowaccess ping  
set type hard-switch  
next  
end 
```

3. Designate port15 as the trunk port: 

```txt
config system interface edit port15 set trunk enable next end 
```

4. Configure firewall policies to allow outgoing traffic on the ISP1 and ISP2 interfaces: 

```tcl
config firewall policy  
edit 1  
set srcintf "port11"  
set dstintf "ISP1"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set nat enable  
next  
edit 2  
set srcintf "port11" 
```

```txt
set dstintf "ISP2"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set nat enable  
next  
end 
```

# Example 2: LAN extension

In this example, two hardware switch ports are assigned VLAN10, and two ports are assigned VLAN20 on FortiGate B. The wan2 interface is designated as the trunk port, and is connected to the upstream FortiGate A. The corresponding VLAN subinterfaces VLAN10 and VLAN20 on the upstream FortiGate allow further access to other networks. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/2e2e2c03bcb57b7501b2341c90284dc37e86a50292e445d0741c221c97f2cf1f.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/b9cb6bb50d45d919fc4e070b7f22ac4a36803fd18318e3092ec230f8fd33f09f.jpg)


The available interfaces and VLAN IDs varies between FortiGate models. The FortiGate B in this example is a 60F model. 

# To configure FortiGate B:

1. Configure the VLAN interfaces: 

```tcl
config system virtual-switch  
edit "VLAN10"  
set physical-switch "sw0"  
set vlan 10  
config port  
edit "internal1"  
next  
edit "internal2"  
next  
end  
next  
edit "VLAN20"  
set physical-switch "sw0"  
set vlan 20  
config port 
```

```ruby
edit "internal3" next edit "internal4" next end next end 
```

2. Configure the VLAN switch interface addressing: 

```txt
config system interface  
edit "VLAN10"  
set vdom "root"  
set ip 192.168.10.99 255.255.255.0  
set allowaccess ping https ssh snmp http fgfm  
set type hard-switch  
next  
edit "VLAN20"  
set vdom "root"  
set ip 192.168.20.99 255.255.255.0  
set allowaccess ping https ssh snmp http fgfm  
set type hard-switch  
next  
end 
```

3. Designate wan2 as the trunk port: 

```txt
config system interface edit wan2 set trunk enable next end 
```

# To configure FortiGate A:

1. Configure the VLAN subinterfaces: 

```tcl
config system interface  
edit "VLAN10"  
set ip 192.168.10.98 255.255.255.0  
set allowaccess ping https ssh  
set role lan  
set interface "dmz"  
set vlanid 10  
next  
edit "VLAN20"  
set ip 192.168.20.98 255.255.255.0  
set allowaccess ping https ssh  
set role lan  
set interface "dmz"  
set vlanid 20 
```

```txt
next end 
```

2. Configure the DHCP server on VLAN10: 

```txt
config system dhcp server  
edit 0  
set dns-service default  
set default-gateway 192.168.10.98  
set netmask 255.255.255.0  
set interface "VLAN10"  
config ip-range  
edit 1  
set start-ip 192.168.10.100  
set end-ip 192.168.10.254  
next  
end  
settimezone-option default  
next  
end 
```

3. Configure firewall policies that allow traffic from the VLAN10 and VLAN20 interfaces to the internet: 

```txt
config firewall policy edit0 set name"VLAN10-out" set srcintf"VLAN10" set dstintf"wan1" set srcaddr"all" set dstaddr"all" set action accept set schedule"always" set service"ALL" set nat enable next edit0 set name"VLAN20-out" set srcintf"VLAN20" set dstintf"wan1" set srcaddr"all" set dstaddr"all" set action accept set schedule"always" set service"ALL" set nat enable next end 
```

# To test the connection:

1. Connect a PC to internal1 on FortiGate B. 

2. Verify that it receives an IP address from FortiGate A’s DHCP server. 

3. From the PC, ping FortiGate B on 192.168.10.99. 

4. Ping FortiGate A on 192.168.10.98. 

5. Connect to the internet. Traffic is allowed by the VLAN10-out policy. 

# QinQ 802.1Q in 802.1ad

QinQ (802.1ad) allows multiple VLAN tags to be inserted into a single frame, and can be configured on supported FortiGate devices. 

In this example, the customer connects to a provider that uses 802.1ad double-tagging to separate their customer VLANs. The FortiGate connecting to the provider double-tags its frames with an outer providertag (S-Tag) and an inner customer-tag (C-Tag). 

<table><tr><td>Preamble &amp; SoF 8-byte</td><td>Destination MAC 6-byte</td><td>Source MAC 6-byte</td><td>VLAN S-Tag (EtherType 0x88a8) 4-byte</td><td>VLAN C-Tag (EtherType 0x8810) 4-byte</td><td>Ether-Type 2-byte</td><td>Payload</td><td>CRC 4-byte</td></tr></table>

The customer identifies itself with the provider-tag (S-Tag) 232 and uses the customer-tag (C-Tag) 444 for traffic to its VLAN. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/a2919e9ce7e8dbaa0c4d9ab924412ad0a2991a79765fc8af19b0e16254f22d93.jpg)


QinQ is not supported on top of hardware switch interfaces. 

# To configure the interfaces:

1. Configure the interface to the provider that uses the outer tag (S-Tag): 

```txt
config system interface edit "vlan-8021ad" set vdom "root" set vlan-protocol 8021ad set device-identification enable set role lan set snmp-index 47 set interface "PORT" set vlanid 232 next end 
```

2. Configure a dynamic VLAN interface that uses the inner tag (C-Tag): 

```txt
config system interface edit "DVLAN" set vdom "vdom1" set device-identification enable set role lan set snmp-index 48 set interface "vlan-8021ad" set vlanid 444 
```

```txt
next end 
```

# QinQ 802.1Q in 802.1Q

QinQ (802.1Q in 802.1Q) is supported for FortiGate VM models, where multiple VLAN tags can be inserted into a single frame. 

<table><tr><td>Preamble &amp; SoF 8-byte</td><td>Destination MAC 6-byte</td><td>Source MAC 6-byte</td><td>VLAN Outer Tag (Ether-Type 0x8100) 4-byte</td><td>VLAN Inner Tag (Ether-Type 0x8100) 4-byte</td><td>Ether-Type 2-byte</td><td>Payload</td><td>CRC 4-byte</td></tr></table>

In this example, the FortiGate VM is connected to a provider vSwitch and then a customer switch. The FortiGate encapsulates the frame with an outer 802.1Q tag of VLAN 100 and an inner 802.1Q tag of VLAN 200; port5 is used as the physical port. The provider vSwitch strips the outer tag and forwards traffic to the appropriate customer. Then the customer switch strips the inner tag and forwards the packet to the appropriate customer VLAN. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/ccc3d8dc0bb0bbecf252724c2af22120813343ec2f29408074d5147db2e58bd2.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/dd34c03768edaf3a10fb41dceee32a2f76971beaaf6f6ba906ba5cc69a2d17ed.jpg)


QinQ is not supported on top of hardware switch interfaces. 

# To configure the interfaces:

1. Configure the interface to the provider that uses the outer tag: 

```txt
config system interface  
edit "vlan-8021q"  
set vdom "root"  
set device-identification enable  
set role lan  
set interface "port5"  
set vlan-protocol 8021q  
set vlanid 100  
next  
end 
```

2. Configure the interface to the provider that uses the inner tag: 

```txt
config system interface
edit "vlan-qinq8021q"
set vdom "root"
set ip 1.1.1.71 255.255.255.0
set allowaccess ping https ssh snmp http
set device-identification enable 
```

```txt
set role lan set interface "vlan-8021q" set vlanid 200 next end 
```

# To verify the traffic:

1. From the FortiGate, ping 1.1.1.72: 

execute ping 1.1.1.72 PING 1.1.1.72 (1.1.1.72): 56 data bytes 64 bytes from 1.1.1.72: icmp_seq=0 ttl=255 time=0.2 ms 64 bytes from 1.1.1.72: icmp_seq=1 ttl=255 time=0.1 ms 64 bytes from 1.1.1.72: icmp_seq=2 ttl=255 time=0.1 ms 64 bytes from 1.1.1.72: icmp_seq=3 ttl=255 time=0.1 ms ^C --- 1.1.1.72 ping statistics --- 4 packets transmitted, 4 packets received, $0\%$ packet loss round-trip min/avg/max = 0.1/0.1/0.2 ms 

2. Verify the packet capture frame header output captured from the FortiGate's port5: 

```txt
Frame 2: 106 bytes on wire (848 bits), 106 bytes captured (848 bits)  
Ethernet II, Src: VMware_93:ae:8f (00:50:56:93:ae:8f), Dst: VMware_93:e3:72 (00:50:56:93:e3:72)  
Destination: VMware_93:e3:72 (00:50:56:93:e3:72)  
Source: VMware_93:ae:8f (00:50:56:93:ae:8f)  
Type: 802.1Q Virtual LAN (0x8100)  
802.1Q Virtual LAN, PRI: 0, DEI: 0, ID: 100  
000. ........ = Priority: Best Effort (default) (0)  
...0 ........ = DEI: Ineligible  
...0000 0110 0100 = ID: 100  
Type: 802.1Q Virtual LAN (0x8100)  
802.1Q Virtual LAN, PRI: 0, DEI: 0, ID: 200  
000. ........ = Priority: Best Effort (default) (0)  
...0 ........ = DEI: Ineligible  
...0000 1100 1000 = ID: 200  
Type: IPv4 (0x0800)  
Internet Protocol Version 4, Src: 1.1.1.71, Dst: 1.1.1.72  
Internet Control Message Protocol 
```

The outer tag (first tag) is an 802.1Q tag with VLAN ID 100. The inner tag (second tag) is also an 802.1Q tag with VLAN ID 200. 

# Aggregation and redundancy

Link aggregation (IEEE 802.3ad/802.1ax) enables you to bind two or more physical interfaces together to form an aggregated (combined) link. This new link has the bandwidth of all the links combined. If a link in 

the group fails, traffic is transferred automatically to the remaining interfaces. The only noticeable effect is reduced bandwidth. 

This feature is similar to redundant interfaces. The major difference is a redundant interface group only uses one link at a time, where an aggregate link group uses the total bandwidth of the functioning links in the group, up to eight (or more). 

An interface is available to be an aggregate interface if: 

l It is a physical interface and not a VLAN interface or subinterface. 

l It is not already part of an aggregate or redundant interface. 

l It is in the same VDOM as the aggregated interface. Aggregate ports cannot span multiple VDOMs. 

l It does not have an IP address and is not configured for DHCP or PPPoE. 

l It is not referenced in any security policy, VIP, IP Pool, or multicast policy. 

l It is not an HA heartbeat interface. 

l It is not one of the FortiGate-5000 series backplane interfaces. 

When an interface is included in an aggregate interface, it is not listed on the Network $>$ Interfaces page. Interfaces still appear in the CLI although configuration for those interfaces do not take affect. You cannot configure the interface individually and it is not available for inclusion in security policies, VIPs, IP pools, or routing. 

# Example configuration

This example creates an aggregate interface on a FortiGate-140D POE using ports 3-5 with an internal IP address of 10.1.1.123, as well as the administrative access to HTTPS and SSH. 

# To create an aggregate interface in the GUI:

1. Go to Network $>$ Interfaces and select Create New $>$ Interface. 

2. Set Name to aggregate. 

3. Set Type to 802.3ad Aggregate. 

4. Set Interface members to port4, port5, and port6. 

5. Set Addressing mode to Manual. 

6. Set IP/Netmask to 10.1.1.123/24. 

7. For Administrative Access, select HTTPS and SSH. 

8. Click OK. 

# To create an aggregate interface in the CLI:

```txt
config system interface  
edit "aggregate"  
set vdom "root"  
set ip 10.1.1.123 255.255.255.0  
set allowaccess https ssh  
set type aggregate  
set member "port4" "port5" "port6"  
set snmp-index 45 
```

```txt
next end 
```

# Redundancy

In a redundant interface, traffic only goes over one interface at any time. This differs from an aggregated interface where traffic goes over all interfaces for increased bandwidth. This difference means redundant interfaces can have more robust configurations with fewer possible points of failure. This is important in a fully-meshed HA configuration. 

An interface is available to be in a redundant interface if: 

l It is a physical interface and not a VLAN interface. 

l It is not already part of an aggregated or redundant interface. 

l It is in the same VDOM as the redundant interface. 

l It does not have an IP address and is not configured for DHCP or PPPoE. 

l It has no DHCP server or relay configured on it. 

l It does not have any VLAN subinterfaces. 

l It is not referenced in any security policy, VIP, or multicast policy. 

l It is not monitored by HA. 

l It is not one of the FortiGate-5000 series backplane interfaces. 

When an interface is included in a redundant interface, it is not listed on the Network $>$ Interfaces page. You cannot configure the interface individually and it is not available for inclusion in security policies, VIPs, or routing. 

# Example configuration

# To create a redundant interface in the GUI:

1. Go to Network > Interfaces and select Create New $>$ Interface. 

2. Set Name to redundant. 

3. Set Type to Redundant Interface. 

4. Set Interface members to port4, port5, and port6. 

5. Set Addressing mode to Manual. 

6. Set IP/Netmask to 10.13.101.100/24. 

7. For Administrative Access, select HTTPS and SSH. 

8. Click OK. 

# To create a redundant interface in the CLI:

```txt
config system interface  
edit "redundant"  
set vdom "root"  
set ip 10.13.101.100 255.255.255.0  
set allowaccess https http  
set type redundant 
```

```txt
set member "port4" "port5" "port6" set snmp-index 9 next end 
```

# Enhanced hashing for LAG member selection

FortiGate models that have an internal switch that supports modifying the distribution algorithm can use enhanced hashing to help distribute traffic evenly, or load balance, across links on the Link Aggregation (LAG) interface. 

The enhanced hashing algorithm is based on a 5-tuple of the IP protocol, source IP address, destination IP address, source port, and destination port. 

Different computation methods allow for more variation in the load balancing distribution, in case one algorithm does not distribute traffic evenly between links across different XAUIs. The available methods are: 

```txt
- XOR16 Use the XOR operator to make a 16 bit hash.
- XOR8 Use the XOR operator to make an 8 bit hash.
- XOR4 Use the XOR operator to make a 4 bit hash.
- CRC16 Use the CRC-16-CCITT polynomial to make a 16 bit hash. 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/8690b03e35d1047f62d166d5b4fd6447a4bb9055e957299adb7083f94d6b656c.jpg)


The following NP6 non-service FortiGate models support this feature: 1500D, 1500DT, 3000D, 3100D, 3200D, 3700D, and 5001D. 

# To configure the enhanced hashing:

```javascript
config system npu set lag-out-port-select {enable | disable} config sw-eh-cache set computation{xor4 | xor8 | xor16 |CRC16} set ip-protocol{include | exclude} set source-ip-upper-16{include | exclude} set source-ip-lower-16{include | exclude} set destination-ip-upper-16{include | exclude} set destination-ip-lower-16{include | exclude} set source-port{include | exclude} set destination-port{include | exclude} set netmask-length{0 - 32} end end 
```

For example, to use XOR16 and include all of the fields in the 5-tuple to compute the link in the LAG interface that the packet is distributed to: 

```tcl
config system npu  
set lag-out-port-select enable  
config sw-eh-cache  
set computation xor16  
set ip-protocol include  
set source-ip-upper-16 include  
set source-ip-lower-16 include  
set destination-ip-upper-16 include  
set destination-ip-lower-16 include  
set source-port include  
set destination-port include  
set netmask-length 32  
end 
```

# LAG interface status signals to peer device

FortiGate can signal LAG (link aggregate group) interface status to the peer device. If the number of available links in the LAG on the FortiGate falls below the configured minimum number of links (min-links), the LAG interface goes down on both the FortiGate and the peer device. 

When the minimum number of links is satisfied again, the LAG interface automatically resumes operation on both the FortiGate and the peer device. While the LAG interface is down, interface members are in the Link Aggregation Control Protocol (LACP) MUX state of Waiting. 

# Example

In this example, the LAG interface is configured on FGT_A and peered with FGT_B. 

# To verify the configuration:

1. On FGT_A, check the minimum number of links for the LAG interface named test_agg1. 

In the following example, set min-links 1 indicates that a minimum of one alive interface member is required to keep the LAG interface up. 

```txt
show   
config system interface edit "test_agg1" set vdom "vdom1" set ip 11.1.1.1 255.255.255.0 set allowaccess ping https set type aggregate set member "port7" "port8" "port9" set device-identification enable set lldp-transmission enable set role lan set snmp-index 41 set min-links 1 next   
end 
```

2. Change the status of port9 to down. 

```txt
config system interface edit port9 set status down next end 
```

3. On FGT_A, test the LAG interface named test_agg1. 

The status is up for test_agg1 interface because two interface members (port7 and port8) are up, and only one interface member (port9) is down. 

```txt
diagnose netlink aggregate name test_agg1   
LACP flags: (A|P)(S|F)(A|I)(I|O)(E|D)(E|D)   
(A|P)- LACP mode is Active or Passive   
(S|F)- LACP speed is Slow or Fast   
(A|I)- Aggregatable or Individual   
(I|O)- Port In sync or Out of sync   
(E|D)- Frame collection is Enabled or Disabled   
(E|D)- Frame distribution is Enabled or Disabled   
status: up   
npu: y   
flush: n   
asic helper: y   
oid: 72   
ports: 3   
link-up-delay: 50ms   
min-links: 1   
ha: master   
distribution algorithm: L4   
LACP mode: active   
LACP speed: slow   
LACP HA: enable   
aggregator ID: 1   
actor key: 17   
actor MAC address: d4:76:a0:01:e0:44   
partner key: 17   
partner MAC address: d4:76:a0:01:e8:1e   
member: port7 index: 0 link status: up link failure count: 1 permanent MAC addr: d4:76:a0:01:e0:44 LACP state: established LACPDUs RX/TX: 4/17 actor state: ASAIEE actor port number/key/priority: 1 17 255 partner state: ASAIEE partner port number/key/priority: 1 17 255 partner system: 1 d4:76:a0:01:e8:1e 
```

```txt
aggregator ID: 1  
speed/duplex: 1000 1  
RX state: CURRENT 6  
MUX state: COLLECTING DISTRIBUTING 4  
member: port8  
index: 1  
link status: up  
link failure count: 2  
permanent MAC addr: d4:76:a0:01:e0:45  
LACP state: established  
LACPDUs RX/TX: 216/222  
actor state: ASAIEE  
actor port number/black/priority: 2 17 255  
partner state: ASAIEE  
partner port number/black/priority: 2 17 255  
partner system: 1 d4:76:a0:01:e8:1e  
aggregator ID: 1  
speed/duplex: 1000 1  
RX state: CURRENT 6  
MUX state: COLLECTING DISTRIBUTING 4  
member: port9  
index: 2  
link status: down  
link failure count: 0  
permanent MAC addr: d4:76:a0:01:e0:46 
```

4. On FGT_A, change the minimum number of links to 3. 

```tcl
config system interface  
edit "test_agg1"  
set vdom "vdom1"  
set ip 11.1.1.1 255.255.255.0  
set allowaccess ping https  
set type aggregate  
set member "port7" "port8" "port9"  
set device-identification enable  
set lldp-transmission enable  
set role lan  
set snmp-index 41  
set min-links 3  
next  
end 
```

5. On FGT_A, check the LAG interface named test_agg1: 

The status is down for test_agg1 interface because only two of the three required interface members are up. Interface members port7 and port8 are up, but interface member port9 is down. 

```sql
diagnose netlink aggregate name test_agg1 LACP flags: (A|P)(S|F)(A|I)(I|O)(E|D)(E|D) (A|P) - LACP mode is Active or Passive 
```

```txt
(S|F) - LACP speed is Slow or Fast  
(A|I) - Aggregatable or Individual  
(I|O) - Port In sync or Out of sync  
(E|D) - Frame collection is Enabled or Disabled  
(E|D) - Frame distribution is Enabled or Disabled 
```

```yaml
status: down  
npu: y  
flush: n  
asic helper: y  
oid: 230  
ports: 3  
link-up-delay: 50ms  
min-links: 3  
ha: master  
distribution algorithm: L4  
LACP mode: active  
LACP speed: slow  
LACP HA: enable  
aggregator ID: 1  
actor key: 17  
actor MAC address: e8:1c:ba:b3:d0:df  
partner key: 17  
partner MAC address: e8:1c:ba:df:a0:ba 
```

```txt
member: port7  
index: 0  
link status: up  
link failure count: 1  
permanent MAC addr: e8:1c:ba:b3:d0:df  
LACP state: negotiating  
LACPDUs RX/TX: 10/23  
actor state: ASAODD  
actor port number/key/priority: 1 17 255  
partner state: ASAIDD  
partner port number/key/priority: 1 17 255  
partner system: 61440 e8:1c:ba:df:a0:ba  
aggregator ID: 1  
speed/duplex: 1000 1  
RX state: CURRENT 6  
MUX state: WAITING 2 
```

```txt
member: port8  
index: 1  
link status: up  
link failure count: 1  
permanent MAC addr: e8:1c:ba:b3:d0:e0  
LACP state: negotiating  
LACPDUs RX/TX: 222/228  
actor state: ASAODD  
actor port number/key/priority: 2 17 255  
partner state: ASAIDD 
```

```txt
partner port number/key/priority: 65 17 255  
partner system: 61440 e8:1c:ba:df:a0:ba  
aggregator ID: 1  
speed/duplex: 1000 1  
RX state: CURRENT 6  
MUX state: WAITING 2  
member: port9  
index: 2  
link status: down  
link failure count: 0  
permanent MAC addr: e8:1c:ba:b3:d0:ed 
```

6. On the peer FortiGate (FGT_B), check the LAG interface status. 

The status is down for test_agg2 interface due to FortiGate's ability to signal LAG interface status to the peer device. While interface members port7 and port8 are up, interface member port9 is down. 

```txt
diagnose netlink aggregate name test_agg2   
LACP flags: (A|P)(S|F)(A|I)(I|O)(E|D)(E|D) (A|P) - LACP mode is Active or Passive (S|F) - LACP speed is Slow or Fast (A|I) - Aggregatable or Individual (I|O) - Port In sync or Out of sync (E|D) - Frame collection is Enabled or Disabled (E|D) - Frame distribution is Enabled or Disabled   
status: down   
npu: y   
flush: n   
asic helper: y   
oid: 72   
ports: 3   
link-up-delay: 50ms   
min-links: 1   
ha: master   
distribution algorithm: L4   
LACP mode: active   
LACP speed: slow   
LACP HA: enable   
aggregator ID: 1   
actor key: 17   
actor MAC address: d4:76:a0:01:e8:1e   
partner key: 17   
partner MAC address: d4:76:a0:01:e0:44   
member: port7 index: 0 link status: up link failure count: 1 permanent MAC addr: d4:76:a0:01:e8:1e LACP state: negotiating LACPDUs RX/TX: 13/14 
```

```txt
actor state: ASAIDD actor port number/ key/priority: 1 17 255 partner state: ASAODD partner port number/ key/priority: 1 17 255 partner system: 44237 d4:76:a0:01:e0:44 aggregator ID: 1 speed/duplex: 1000 1 RX state: CURRENT 6 MUX state: ATTACHED 3   
member: port8 index: 1 link status: up link failure count: 1 permanent MAC addr: d4:76:a0:01:e8:1f LACP state: negotiating LACPDUs RX/TX: 15/14 actor state: ASAIDD actor port number/ key/priority: 2 17 255 partner state: ASAODD partner port number/ key/priority: 2 17 255 partner system: 44237 d4:76:a0:01:e0:44 aggregator ID: 1 speed/duplex: 1000 1 RX state: CURRENT 6 MUX state: ATTACHED 3   
member: port9 index: 2 link status: down link failure count: 0 permanent MAC addr: d4:76:a0:01:e8:20 
```

# Failure detection for aggregate and redundant interfaces

When an aggregate or redundant interface goes down, the corresponding fail-alert interface changes to down. When an aggregate or redundant interface comes up, the corresponding fail-alert interface changes to up. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/a3b0a18855a7957db6cfddeae1026651602a9e62fcbc158a9a9f2f477b608a5c.jpg)


Fail-detect for aggregate and redundant interfaces can be configured using the CLI. 

To configure an aggregate interface so that port3 goes down with it: 

```txt
config system interface edit "agg1" set vdom "root" 
```

```batch
set fail-detect enable set fail-alert-method link-down set fail-alert-interfaces "port3" set type aggregate set member "port1" "port2" next end 
```


To configure a redundant interface so that port4 goes down with it:


```txt
config system interface edit "red1" set vdom "root" set fail-detect enable set fail-alert-method link-down set fail-alert-interfaces "port4" set type redundant set member "port1" "port2" next   
end 
```

# Loopback interface

A loopback interface is a logical interface that is always up. Its IP address does not depend on one specific physical port, and the attached subnet is always present in the routing table. Therefore, it can be accessed through several physical or VLAN interfaces. 

Typically, a loopback interface can be used with management access, BGP peering, PIM rendezvous points, and SD-WAN. 

A loopback interface requires appropriate firewall policies to allow traffic to the interface. For example, see IPsec tunnel terminated on a loopback interface on page 253. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/43f29df4856ffdfcfa018d3270147638467bc1d9b13d1eba6a650c161a62aba8.jpg)


GRE tunnels and other IP/IPv6 tunnels, where tunnel traffic is handled before the route lookup, do not require firewall policies to allow traffic to the interface. The ingress interface is changed to the tunnel interface by the time the policy is checked. 

Multiple loopback interfaces can be configured in either non-VDOM mode or in each VDOM. 

Dynamic routing protocols can be enabled on loopback interfaces. For example, loopback interfaces are a good practice for OSPF. To make it easier to troubleshoot OSPF, set the OSPF router ID to the same value as the loopback IP address to access a specific FortiGate using that IP address and SSH. 

A loopback interface is configured using similar steps as a physical interface (see Configuring an interface). 

# IPsec tunnel terminated on a loopback interface

As mentioned above, a loopback interface requires appropriate firewall policies to allow traffic to the interface. In other words, traffic ingressing on an interface that is destined for the IP address associated with a loopback interface requires an appropriate firewall policy from that interface to the loopback interface otherwise the traffic will be dropped. 

For example, consider the following topology where an IPsec tunnel is terminated on a loopback interface, VPN_LO, on the FortiGate FGT-1 and on a WAN interface on the FortiGate FGT-2. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/5fa13c4ef1430ec7dc0b93ce749b8d7dd074aa75a69c18dd66850a2601a2e6fd.jpg)


We will focus on the configuration required for FortiGate FGT-1. 

IPsec tunnel terminates on a loopback interface, VPN_LO, which has an associated IP address that the remote peer will use as its IPsec remote gateway address. 

The IPsec tunnel uses wan1 as its underlay interface. 

In this scenario, the administrator of the FortiGate FGT-1 device must configure a firewall policy from the wan1 interface to the VPN_LO interface that allows incoming traffic from the remote peer to reach the VPN_ LO interface for proper IPsec tunnel connectivity. 

For example: 

```txt
config firewall policy  
edit 4  
set name "Loopback-In"  
set srcinf "wan1"  
set dstinf "VPN_L0"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set logtraffic disable  
next  
end 
```

# Software switch

A software switch is a virtual switch that is implemented at the software or firmware level and not at the hardware level. A software switch can be used to simplify communication between devices connected to different FortiGate interfaces. For example, a software switch lets you place the FortiGate interface connected to an internal network on the same subnet as your wireless interfaces. Then devices on the internal network can communicate with devices on the wireless network without any additional configuration on the FortiGate unit, such as additional security policies. 

A software switch can also be useful if you require more hardware ports for the switch on a FortiGate unit. For example, if your FortiGate unit has a 4-port switch, WAN1, WAN2, and DMZ interfaces, and you need one more port, you can create a soft switch that can include the four-port switch and the DMZ interface, all on the same subnet. These types of applications also apply to wireless interfaces, virtual wireless interfaces, and physical interfaces such as those in FortiWiFi and FortiAP units. 

Similar to a hardware switch, a software switch functions like a single interface. It has one IP address, and all the interfaces in the software switch are on the same subnet. Traffic between devices connected to each interface is not regulated by security policies, and traffic passing in and out of the switch is controlled by the same policy. 

When setting up a software switch, consider the following: 

l Ensure that you have a back up of the configuration. 

l Ensure that you have at least one port or connection, such as the console port, to connect to the FortiGate unit. If you accidentally combine too many ports, you need a way to undo errors. 

l The ports that you include must not have any link or relation to any other aspect of the FortiGate unit, such as DHCP servers, security policies, and so on. 

l Ensure the Create address object matching subnet option is disabled, if any port Role is set to either LAN or DMZ. 

l For increased security, you can create a captive portal for the switch to allow only specific user groups access to the resources connected to the switch. 

Some of the difference between software and hardware switches are: 

<table><tr><td>Feature</td><td>Software switch</td><td>Hardware switch</td></tr><tr><td>Processing</td><td>Packets are processed in software by the CPU.</td><td>Packets are processed in hardware by the hardware switch controller, or SPU where applicable.</td></tr><tr><td>STP</td><td>Not Supported</td><td>Supported</td></tr><tr><td>Wireless SSIDs</td><td>Supported</td><td>Not Supported</td></tr><tr><td>Intra-switch traffic</td><td>Allowed by default. Can be explicitly set to require a policy.</td><td>Allowed by default.</td></tr><tr><td>Active-active HA load balancing</td><td>Not supported</td><td>Supported</td></tr></table>

# To create a software switch in the GUI:

1. Go to Network $>$ Interfaces. 

2. Click Create New $>$ Interface. 

3. Set Type to Software Switch. 

4. Configure the Name, Interface members, and other fields as required. To add an interface to a software switch, it cannot be referenced by an existing, configuration and its IP address must be set to 0.0.0.0/0.0.0.0. 

5. Click OK. 

# To create a software switch in the CLI:

```txt
config system switch-interface  
edit <interface>  
set vdom <vdom>  
set member <interface_list>  
set type switch  
next  
end  
config system interface  
edit <interface>  
set vdom <vdom>  
set type switch  
set ip <ip_address>  
set allowaccess https ssh ping  
next  
end 
```

To add an interface to a software switch, it cannot be referenced by an existing configuration and its IP address must be set to 0.0.0.0/0.0.0.0. 

# Example

For this example, the wireless interface (WiFi) needs to be on the same subnet as the DMZ1 interface to facilitate wireless synchronization between an iPhone and a local computer. Because synchronization between two subnets is problematic, putting both interfaces on the same subnet allows synchronization to work. The software switch will accomplish this. 

1. Clear the interfaces and back up the configuration: 

a. Ensure the interfaces are not used for other security policy or for other use on the FortiGate unit. 

b. Check the WiFi and DMZ1 ports to ensure that DHCP is disabled and that there are no other dependencies on these interfaces. 

c. Save the current configuration so that it can be recovered if something goes wrong. 

2. Merge the WiFi port and DMZ1 port to create a software switch named synchro with an IP address of 10.10.21.12 and administrative access for HTTPS, SSH and PING: 

```txt
config system switch-interface edit synchro set vdom "root" set type switch set member dmz1 wifi next   
end   
config system interface edit synchro set ip 10.10.21.12 255.255.255.0 set allowaccess https ssh ping next   
end 
```

After the switch is set up, add security policies, DHCP servers, and any other settings that are required. 

# Hardware switch

A hardware switch is a virtual switch interface that groups different ports together so that the FortiGate can use the group as a single interface. Supported FortiGate models have a default hardware switch called either internal or lan. The hardware switch is supported by the chipset at the hardware level. 

Ports that are connected to the same hardware switch behave like they are on the same physical switch in the same broadcast domain. Ports can be removed from a hardware switch and assigned to another switch or used as standalone interfaces. 

Some of the difference between hardware and software switches are: 

<table><tr><td>Feature</td><td>Hardware switch</td><td>Software switch</td></tr><tr><td>Processing</td><td>Packets are processed in hardware by the hardware switch controller, or SPU where applicable.</td><td>Packets are processed in software by the CPU.</td></tr><tr><td>STP</td><td>Supported</td><td>Not Supported</td></tr><tr><td>802.1x</td><td>Supported on the following NP6 platforms: FG-30xE, FG-40xE, and FG-110xE</td><td>Supported on a virtual switch when added to a software switch</td></tr><tr><td>Wireless SSDs</td><td>Not Supported</td><td>Supported</td></tr><tr><td>Intra-switch traffic</td><td>Allowed by default.</td><td>Allowed by default. Can be explicitly set to require a policy.</td></tr></table>

After ports are added to a virtual switch with STP or 802.1x enabled, you can enable or disable STP or 802.1x for each member port. 

# To change the ports in a hardware switch in the GUI:

1. Go to Network $>$ Interface and edit the hardware switch. 

2. Click inside the Interface members field. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/11181a6f58b1e30c160b076a74160af07c845054712a6d7218616440905e9865.jpg)


3. Select interfaces to add or remove them from the hardware switch, then click Close. 

To add an interface to a hardware switch, it cannot be referenced by an existing configuration and its IP address must be set to 0.0.0.0/0.0.0.0. 

4. Click OK. 

Removed interfaces will now be listed as standalone interfaces in the Physical Interface section. 

# To remove ports from a hardware switch in the CLI:

```txt
config system virtual-switch edit "internal" config port delete internal2 delete internal7 end next end 
```

# To add ports to a hardware switch in the CLI:

```txt
config system virtual-switch edit "internal" set physical-switch "sw0" config port edit "internal3" next edit "internal5" next edit "internal4" next edit "internal6" next end next end 
```

To add an interface to a hardware switch, it cannot be referenced by an existing configuration and its IP address must be set to 0.0.0.0/0.0.0.0. 

# Example of using 802.1X on virtual switches

In this example, port3 and port4 are part of a hardware switch interface. The hardware switch acts as a virtual switch so that devices can connect directly to these ports and perform 802.1X authentication on the port. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/591b3616745a17b1f08c7d277fd2a27977a416ac9a396557a6f445c93d1da906.jpg)


# Prerequisites:

1. Configure a RADIUS server (see RADIUS servers on page 3243). 

2. Define a user group named test to use the remote RADIUS server and for 802.1X authentication (see User definition, groups, and settings on page 3201). 

3. Configure a hardware switch (named 18188) with port3 and port4 as the members. 

4. Configure a firewall policy that allows traffic from the 18188 hardware switch to go to the internet. 

5. Enable 802.1X authentication on the client devices. 

# To configure 802.1X authentication on a hardware switch in the GUI:

1. Go to Network $>$ Interfaces and edit the hardware switch. 

2. In the Network section, enable Security mode and select 802.1X. 

3. Click the $^ +$ to add the User group. 

# Edit Interface

Name 

Alias 

Type 

VRFID 

Virtual domain 

Interface members 

Role 

18188 

Hardware Switch 

vdom1 

LAN 

ddress 

ation 

matching subnet 

Manual 

DHCP 

Auto-managed by IPAM 

1.1.1.1/255.255.255.0 

Manual 

Delegated 

# Address

Create address object matching subnet 

Secondary IP address 

# Administrative Access

IPv4 

HTTPS 

SSH 

□HTTPS 

Use VDOM Setting Use VDOM Setting 

Use VDOM Setting Use VDOM Setting 

PING 

SNMP 

Security Fabric 

□Connection 

□PING 

□SNMP 

Disable 

FMG-Access 

FTM 

□ Speed Test 

□FMG-Access 

Security Fabric 

□ Conunetctioanri 

Receive LLDP 

Transmit LLDP 

EnableDisable 

EnableDisable Disable 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/f1d7040a861f75535c183a85b4d83f0efad672c827f9e259e26cab1112cd72f3.jpg)


DHCP Server 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/88401a665886922eb07f0261b0e0dda87dea52d1e2506fc62e4b3e249fe597f6.jpg)


Stateless Address Auto-configuration (SLAAC) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/072418e9f624a3b0d0782620fe148404263282b3ac987c756c82e64c73dd3ec9.jpg)


DHCPv6 Server 

Network 

Device detection 

0 

O 

0 

test 

User groups 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/209ab7824945fdc4f3715fef971adea88650f6c49a07e54385bfc55cf9a5b132.jpg)


SPAN (Port Mirroring) 

Cancel 

# 4. Click OK.

# To configure 802.1X authentication on a hardware switch in the CLI:

# 1. Configure the virtual hardware switch interfaces:

```txt
config system virtual-switch edit "18188" set physical-switch "sw0" config port edit "port3" next edit "port4" next 
```

```txt
end next end 
```

2. Configure 802.1X authentication: 

```txt
config system interface  
edit "18188"  
set vdom "vdom1"  
set ip 1.1.1.1 255.255.255.0  
set allowaccess ping https ssh snmp fgfm ftm  
set type hard-switch  
set security-mode 802.1X  
set security-groups "test"  
set device-identification enable  
set lldp-transmission enable  
set role lan  
set snmp-index 52  
next  
end 
```

# To verify the that the 802.1X authentication was successful:

1. Get a client connected to port3 to authenticate to access the internet. 

2. In FortiOS, verify the 802.1X authentication port status: 

```txt
# diagnose sys 802-1x status
Virtual switch '18188' (default mode) 802.1x member status:
port3: Link up, 802.1X state: authorized
port4: Link up, 802.1X state: unauthorized 
```

# Example of using 802.1X on a virtual switch when added to a software switch

802.1X authentication can be enabled under a virtual switch when it's added to a software switch. Customers can use firewall policies to regulate traffic within an 802.1X dynamic VLAN when setting software switch's intra-switch-policy to explicit. 

# To enable 802.1X authentication on a virtual switch:

1. From the FortiGate, create a hardware switch. 

```txt
config system virtual-switch edit "trust" set physical-switch "sw0" config port edit "port5" next 
```

```txt
end  
next  
edit "vlan0200"  
set physical-switch "sw0"  
next  
end 
```

2. Create a software switch with intra-switch-policy set to explicit. 

```txt
config system switch-interface edit "SW-switch" set vdom "vdom1" set member "port3" "trust" "vlan0200" set intra-switch-policy explicit next end 
```

3. Add the hardware switch you created as a member of the FortiGate. 

```txt
config system interface  
edit "SW-switch"  
set vdom "vdom1"  
set ip 6.6.6.1 255.255.255.0  
set allowaccess ping https ssh snmp fgfm ftm  
set type switch  
set snmp-index 22  
next  
end 
```

4. Enable 802.1x authentication for the hardware switch. 

```txt
config system interface edit "trust" set vdom "vdom1" set type hard-switch set security-mode 802.1X set security-8021x-mode dynamic-vlan set security-groups "group_radius" set snmp-index 20 next end config system interface edit "vlan0200" set vdom "vdom1" set type hard-switch set security-mode 802.1X set security-8021x-mode slave set security-8021x-master "trust" set security-8021x-dynamic-vlan-id 200 set snmp-index 21 
```

```txt
next end 
```

5. Verify that 802.1x is enabled and the port state is unauthorized. 

```txt
diagnose sys 802-1x status   
Virtual switch 'vlan0200'(slave mode) 802.1x member status:   
Virtual switch trust' (dynamic vlan mode) 802.1x member status: port5: Link up, 802.1X state: unauthorized 
```

6. Configure a firewall policy to allow traffic between the software switch members. 

```tcl
config firewall policy  
edit 1  
set srcintf "vlan0200"  
set dstintf "port3"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
next  
end 
```

7. Verify that a client device connected to the hardware switch cannot reach other software switch members without authentication. 

fos@switch_pc01:\~\$ ping 6.6.6.3 -c 3  
PING 6.6.6.3 (6.6.6.3): 56 data bytes  
92 bytes from switch_pc01 (6.6.6.16): Destination Host Unreachable  
92 bytes from switch_pc01 (6.6.6.16): Destination Host Unreachable  
92 bytes from switch_pc01 (6.6.6.16): Destination Host Unreachable  
--- 6.6.6.3 ping statistics ---  
3 packets transmitted, 0 packets received, $100\%$ packet loss 

8. Perform 802.1x authentication on a client device. 

```makefile
EAPOL: Suppliant port status: Authorized  
EAPOL: SUPP_BE entering state RECEIVE  
EAPOL: SUPP_BE entering state SUCCESS  
EAPOL: SUPP_BE entering state IDLE  
EAPOL authentication completed - result=SUCCEED 
```

9. After successful authentication, verify the port is authorized and moved to secondary switch (slave mode) on the FortiGate. 

```txt
A (vdom1) (Interim)# diagnose sys 802-1x status  
Virtual switch 'vlan0200' (slave mode) 802.1x member status: port5: Link up, 802.1X state: authorized 
```

Virtual switch 'trust' (dynamic vlan mode) 802.1x member status: 

10. The client device can now reach other software switch members. 

fos@switch_pc01:\~\$ ping 6.6.6.3 -c 3  
PING 6.6.6.3 (6.6.6.3): 56 data bytes  
64 bytes from 6.6.6.3: icmp_seq=0 ttl=255 time=0.310 ms  
64 bytes from 6.6.6.3: icmp_seq=1 ttl=255 time=0.297 ms  
64 bytes from 6.6.6.3: icmp_seq=2 ttl=255 time=0.192 ms  
--- 6.6.6.3 ping statistics ---  
3 packets transmitted, 3 packets received, $0\%$ packet loss  
round-trip min/avg/max/stddev = 0.192/0.266/0.310/0.053 ms 

# Example of disabling 802.1x on one port

In this example, FortiGate is connected to two switches, and a virtual switch named hw1 is configured with two port members: port3 and port5. 802.1x authentication is enabled for port3 and disabled for port5. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/77f933f752c515e2304acd45df6053388142f6ff6883b84096e18cc4a3adcbaf.jpg)


# To configure 802.1x authentication for individual ports:

1. Configure a virtual switch to use port3 and port5: 

```tcl
config system virtual-switch  
edit "hw1"  
set physical-switch "sw0"  
config port  
edit "port3"  
next  
edit "port5"  
next  
end  
next 
```

2. Enable 802.1x authentication for the virtual switch: 

```txt
config system interface  
edit "hw1"  
set vdom "vdom1"  
set ip 6.6.6.1 255.255.255.0  
set allowaccess ping https ssh  
set type hard-switch  
set security-mode 802.1X  
set security-groups "group_radius"  
set device-identification enable  
set lldp-transmission enable 
```

```txt
set role lan set snmp-index 55 set ip-managed-by-fortiipam disable next end 
```

3. Disable 802.1x authentication on port5: 

```txt
config system interface edit "port5" set vdom "vdom1" set type physical set security-8021x-member-mode disable set snmp-index 9 next end 
```

802.1x authentication is disabled on port5 and remains enabled on port3. 

# Example of disabling STP on one port

In this example, FortiGate is connected to two switches, and a virtual switch named hw1 is configured with two port members: port3 and port5. STP is enabled for port3 and disabled for port5. Any STP sent to port5 is silently ignored. Port3 remains enabled for STP. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/a02c59ad2f559906c8f6bc8db72bd7048cd040ce4cd45fc662d82f2e9d28f3c1.jpg)


# To configure STP for individual ports:

1. Configure a virtual switch to use port3 and port5: 

```txt
config system virtual-switch edit "hw1" set physical-switch "sw0" config port edit "port3" next edit "port5" next end next end 
```

2. Enable STP for the virtual switch: 

```txt
config system interface edit "hw1" set vdom "vdom1" set ip 6.6.6.1 255.255.255.0 set allowaccess ping https ssh 
```

```txt
set type hard-switch  
set stp enable  
set device-identification enable  
set lldp-transmission enable  
set role lan  
set snmp-index 55  
set ip-managed-by-fortiipam disable  
next  
end 
```

3. Disable STP on port5 by enabling it as an STP edge port: 

```txt
config system interface edit "port5" set vdom "vdom1" set type physical set stp-edge enable set snmp-index 9 next end 
```

Port5 is enabled as an edge port with STP disabled. Port3 remains enabled for STP. 

# Zone

Zones are a group of one or more physical or virtual FortiGate interfaces that you can apply firewall policies to for controlling inbound and outbound traffic. Grouping interfaces and VLAN subinterfaces into zones simplifies creating firewall policies where a number of network segments can use the same policy settings and protection profiles. 

When you add a zone, you select the names of the interfaces and VLAN subinterfaces to add to the zone. Each interface still has its own address. Routing is still done between interfaces, that is, routing is not affected by zones. You can use firewall policies to control the flow of intra-zone traffic. 

For example, in the sample configuration below, the network includes three separate groups of users representing different entities on the company network. While each group has its own set of ports and VLANs in each area, they can all use the same firewall policy and protection profiles to access the Internet. Rather than the administrator making nine separate firewall policies, he can make administration simpler by adding the required interfaces to a zone and creating three policies. 

# Example configuration

You can configure policies for connections to and from a zone but not between interfaces in a zone. For this example, you can create a firewall policy to go between zone 1 and zone 3, but not between WAN2 and WAN1, or WAN1 and DMZ1. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/7a54abdb81250d15e6623fda4df0822aa20c130acc4c19bcb1aec78a5b40ba73.jpg)


# To create a zone in the GUI:

1. Go to Network > Interfaces. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/881220586910b97700856caf39568ed97d74d193a67e4aed701385b756d6b2f9.jpg)


If VDOMs are enabled, go to the VDOM to create a zone. 

2. Click Create New $>$ Zone. 

3. Configure the Name and add the Interface Members. 

4. Enable or disable Block intra-zone traffic as required. 

5. Click OK. 

To configure a zone to include the interfaces WAN1, DMZ1, VLAN1, VLAN2 and VLAN4 using the CLI: 

```txt
config system zone edit zone_1 set interface WAN1 DMZ1 VLAN1 VLAN2 VLAN4 set intrazone {deny | allow} next end 
```

# Using zone in a firewall policy

To configure a firewall policy to allow any interface to access the Internet using the CLI: 

```txt
config firewall policy  
edit2  
set name"2"  
set srcintf"zone_1"  
set dstintf"port15"  
set srcaddr"all"  
set dstaddr"all"  
set action accept  
set schedule"always"  
set service"ALL"  
set nat enable  
next  
end 
```

# Intra-zone traffic

In the zone configuration you can set intrazone deny to prohibit the different interfaces in the same zone to talk to each other. 

For example, if you have ten interfaces in your zone and the intrazone setting is deny. You now want to allow traffic between a very small number of networks on different interfaces that are part of the zone but you do not want to disable the intra-zone blocking. 

In this example, the zone VLANs are defined as: 192.168.1.0/24, 192.168.2.0/24, ... 192.168.10.0/24. 

This policy allows traffic from 192.168.1.x to 192.168.2.x even though they are in the same zone and intrazone blocking is enabled. The intra-zone blocking acts as a default deny rule and you have to specifically override it by creating a policy within the zone. 

# To enable intra-zone traffic, create the following policy:

<table><tr><td>Source Interface</td><td>Zone-name, e.g., V1ans</td></tr><tr><td>Source Address</td><td>192.168.1.0/24</td></tr><tr><td>Destination</td><td>Zone-name (same as Source Interface, i.e., V1ans)</td></tr><tr><td>Destination Address</td><td>192.168.2.0/24</td></tr></table>

# Virtual wire pair

A virtual wire pair consists of two interfaces that do not have IP addressing and are treated like a transparent mode VDOM. All traffic received by one interface in the virtual wire pair can only be forwarded to the other interface, provided a virtual wire pair firewall policy allows this traffic. Traffic from other interfaces cannot be routed to the interfaces in a virtual wire pair. Redundant and 802.3ad aggregate (LACP) interfaces can be included in a virtual wire pair. 

Virtual wire pairs are useful for a typical topology where MAC addresses do not behave normally. For example, port pairing can be used in a Direct Server Return (DSR) topology where the response MAC address pair may not match the request’s MAC address pair. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/4045193a9b70eb1cc836a3a0d6ee506118f72b42324412f0ca80e6509a006f81.jpg)


When creating a new virtual wire pair, the Interface members field displays interfaces without assigned addresses. Interfaces with assigned addresses are not displayed. 

Therefore, you cannot add to a virtual wire pair an interface with Addressing mode set to DHCP. If you change the interface settings to Manual with IP/Netmask set to 0.0.0.0/0.0.0.0, you can add the interface to a virtual wire pair. 

# Example

In this example, a virtual wire pair (port3 and port4) makes it easier to protect a web server that is behind a FortiGate operating as an Internal Segmentation Firewall (ISFW). Users on the internal network access the web server through the ISFW over the virtual wire pair. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/d954d5b8d542e7a8bd56c9723395dac20f6bee31606ddf9f566f4b1655c2c29f.jpg)


Interfaces used in a virtual wire pair cannot be used to access the ISFW FortiGate. Before creating a virtual wire pair, make sure you have a different port configured to allow admin access using your preferred protocol. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/fcc50d1e1dbb0baccae4e75b6c3c06c244b2d3b42925b629bb18c853aeff6c88.jpg)


# To add a virtual wire pair using the GUI:

1. Go to Network $>$ Interfaces. 

2. Click Create New $>$ Virtual Wire Pair. 

3. Enter a name for the virtual wire pair. 

4. Select the Interface Members to add to the virtual wire pair (port3 and port 4). These interfaces cannot be part of a switch, such as the default LAN/internal interface. 

5. If required, enable Wildcard VLAN and set the VLAN Filter. 

6. Click OK. 

# To add a virtual wire pair using the CLI:

```txt
config system virtual-wire-pair edit "VWP-name" set member "port3" "port4" set wildcard-vlan disable next end 
```

# To create a virtual wire pair policy using the GUI:

1. Go to Policy & Objects $>$ Firewall Virtual Wire Pair Policy. 

2. Click Create New. 

3. In the Virtual Wire Pair field, click the $^ +$ to add the virtual wire pair. 

4. Select the direction (arrows) that traffic is allowed to flow. 

5. Configure the other settings as needed. 

6. Click OK. 

# To create a virtual wire pair policy using the CLI:

```tcl
config firewall policy  
edit 1  
set name "VWP-Policy"  
set srcintf "port3" "port4"  
set dstintf "port3" "port4"  
set srcaddr "all"  
set dstaddr "all" 
```

```txt
set action accept  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set fsso disable  
next  
end 
```

# Configuring multiple virtual wire pairs in a virtual wire pair policy

You can create a virtual wire pair policy that includes different virtual wire pairs in NGFW profile and policy mode. This reduces overhead to create multiple similar policies for each VWP. In NGFW policy mode, multiple virtual wire pairs can be configured in a Security Virtual Wire Pair Policy and Virtual Wire Pair SSL Inspection & Authentication policy. 

The virtual wire pair settings must have wildcard VLAN enabled. When configuring a policy in the CLI, the virtual wire pair members must be entered in srcintf and dstintf as pairs. 

# To configure multiple virtual wire pairs in a policy in the GUI:

1. Configure the virtual wire pairs: 

a. Go to Network $>$ Interfaces and click Create New $>$ Virtual Wire Pair. 

b. Create a pair with the following settings: 

<table><tr><td>Name</td><td>test-vwp-1</td></tr><tr><td>Interface members</td><td>wan1, wan2</td></tr><tr><td>Wildcard VLAN</td><td>Enable</td></tr></table>

c. Click OK. 

d. Click Create New $>$ Virtual Wire Pair and create another pair with the following settings: 

<table><tr><td>Name</td><td>test-vwp-2</td></tr><tr><td>Interface members</td><td>port19, port20</td></tr><tr><td>Wildcard VLAN</td><td>Enable</td></tr></table>

e. Click OK. 

2. Configure the policy: 

a. Go to Policy & Objects $>$ Firewall Virtual Wire Pair Policy and click Create New. 

b. In the Virtual Wire Pair field, click the $^ +$ to add test-vwp-1 and test-vwp-2. Select the direction for each of the selected virtual wire pairs. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/18feee79505de074ed5b1c3a84da274f2f6be10ad2309ffc0ee8cb549e162cac.jpg)


c. Configure the other settings as needed. 

d. Click OK. 

# To configure multiple virtual wire pairs in a policy in the CLI:

1. Configure the virtual wire pairs: 

```txt
config system virtual-wire-pair  
edit "test-vwp-1"  
set member "wan1" "wan2"  
set wildcard-vlan enable  
next  
edit "test-vwp-2"  
set member "port19" "port20"  
set wildcard-vlan enable  
next  
end 
```

2. Configure the policy: 

```txt
config firewall policy  
edit 1  
set name "vwp1&2-policy"  
set srcintf "port19" "wan1"  
set dstintf "port20" "wan2"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set logtraffic all  
next  
end 
```

# PRP handling in NAT mode with virtual wire pair

PRP (Parallel Redundancy Protocol) is supported in NAT mode for a virtual wire pair. This preserves the PRP RCT (redundancy control trailer) while the packet is processed by the FortiGate. 

# To configure PRP handling on a device in NAT mode:

1. Enable PRP in the VDOM settings: 

```txt
(root) # config system settings set prp-trailer-action enable end 
```

2. Enable PRP in the NPU attributes: 

```txt
(global) # config system npu set prp-port-in "port15" set prp-port-out "port16" end 
```

3. Configure the virtual wire pair: 

```txt
(root) # config system virtual-wire-pair edit "test-vwp-1" set member "port15" "port16" next end 
```

# Using VLAN sub-interfaces in virtual wire pairs

VLAN sub-interfaces, such as regular 802.1Q and 802.1ad (QinQ), are allowed to be members of a virtual wire pair. 

# Example

In this example, the FortiGate has two VLAN interfaces. The first interface is a QinQ (802.1ad) interface over the physical interface port3. The second interface is a basic 802.1Q VLAN interface over physical interface port5. These two interfaces are grouped in a virtual wire pair so that bi-directional traffic is allowed. This example demonstrates ICMP from the client (3.3.3.4) sent to the server (3.3.3.1). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/2e618bc99511093c6dfcd588616a9caf89eee5e9a8b7e0954dfe6ce95676d7dc.jpg)


# To configure VLAN sub-interfaces in a virtual wire pair:

1. Configure the QinQ interfaces: 

```tcl
config system interface  
edit "8021ad-port3"  
set vdom "vdom1"  
set vlan-protocol 8021ad  
set device-identification enable  
set role lan  
set snmp-index 31  
set interface "port3"  
set vlanid 3  
next  
edit "8021Q"  
set vdom "vdom1"  
set device-identification enable  
set role lan  
set snmp-index 32  
set interface "8021ad-port3"  
set vlanid 33  
next  
end 
```

2. Configure the 802.1Q interface: 

```tcl
config system interface  
edit "8021q-port5"  
set vdom "vdom1"  
set device-identification enable  
set role lan  
set snmp-index 33  
set interface "port5"  
set vlanid 5  
next  
end 
```

3. Configure the virtual wire pair: 

```batch
config system virtual-wire-pair edit "VWP1" set member "8021Q" "8021q-port5" next end 
```

4. Configure the firewall policy: 

```tcl
config firewall policy  
edit 1  
set name "1"  
set srcintf "8021Q" "8021q-port5"  
set dstintf "8021Q" "8021q-port5"  
set action accept 
```

```txt
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
next  
end 
```


To verify that bi-directional traffic passes through the FortiGate:


```ini
# diagnose sys session filter policy 1
# diagnose sys session list
session info: proto=1 proto_state=00 duration=18 expire=42 timeout=0 flags=00000000 socktype=0
socketport=0 avidx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/0
state=may_dirty br npu
statistic(bytes/packets/allow_err): org=168/2/1 reply=168/2/1 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
origin->sink: org pre->post, reply pre->post dev=56->55/55->56 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=noop 3.3.3.4:3072->3.3.3.1:8(0.0.0.0:0)
hook=post dir-reply act=noop 3.3.3.1:3072->3.3.3.4:0(0.0.0.0:0)
src_mac=08:5b:0e:71:bf:c6 dst_mac=d4:76:a0:5d:b2:de
misc=0 policy_id=1 pol_uuid_idx=534 auth_info=0 chk_client_info=0 vd=3
serial=00005f6c tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=0000000 ngfwid=n/a
npu_state=0x4000c00 ofld-0 ofld-R
npu info: flag=0x81/0x81, offload=8/8, ips_offload=0/0, epid=187/156, ipid=156/187,
vlan=0x0005/0x0021
vlifid=156/187, vtag_in=0x0005/0x0021 in_npu=1/1, out_npu=1/1, fwd_en=0/0, qid=0/5
total session 1 
```

# DVLAN QinQ on NP7 platforms over virtual wire pairs

DVLAN 802.1ad and 802.1Q modes are supported on NP7 platforms over virtual wire pairs, which provides better performance and packet processing. 

The default DVLAN mode is 802.1ad, but the DVLAN mode can be changed using diagnose npu np7 dvlanmode <dvlan_mode> {<npid> | all}. The DVLAN mode can be applied to a specific NPID or all NPIDs. For example: 

l diagnose npu np7 dvlan-mode 802.1AD 0 will set NP0 to work in 802.1ad mode. 

l diagnose npu np7 dvlan-mode 802.1Q all will set all NPUs to work in 802.1Q mode. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/ee44641b9c2de4657c1e909d6441ca86f310df53948feb240c9e7ba22a20f476.jpg)


A reboot is required for custom DVLAN settings to take effect. To avoid any inconveniences or disruptions, changing the DVLAN settings should be done during a scheduled downtime or maintenance window. 

The DVLAN mode should only be changed if you are solely using the virtual wire pair (VWP) and are seeking to enhance performance. Enabling this feature may impact VLAN interfaces within your network. 

In the virtual wire pair settings, the outer-vlan-id can be set. This is the same value as the outer providertag (S-Tag). 

# To configure the outer VLAN ID:

```txt
config system virtual-wire-pair  
edit "dvlan-test"  
set member "port33" "port34"  
set wildcard-vlan enable  
set outer-vlan-id 1234  
next  
end 
```

# Enhanced MAC VLAN

The Media Access Control (MAC) Virtual Local Area Network (VLAN) feature in Linux allows you to configure multiple virtual interfaces with different MAC addresses (and therefore different IP addresses) on a physical interface. 

FortiGate implements an enhanced MAC VLAN consisting of a MAC VLAN with bridge functionality. Because each MAC VLAN has a unique MAC address, virtual IP addresses (VIPs) and IP pools are supported, and you can disable Source Network Address Translation (SNAT) in policies. 

MAC VLAN cannot be used in a transparent mode virtual domain (VDOM). In a transparent mode VDOM, a packet leaves an interface with the MAC address of the original source instead of the interface’s MAC address. FortiGate implements an enhanced version of MAC VLAN where it adds a MAC table in the MAC VLAN which learns the MAC addresses when traffic passes through. 

If you configure a VLAN ID for an enhanced MAC VLAN, it won’t join the switch of the underlying interface. When a packet is sent to this interface, a VLAN tag is inserted in the packet and the packet is sent to the driver of the underlying interface. When the underlying interface receives a packet, if the VLAN ID doesn’t match, it won’t deliver the packet to this enhanced MAC VLAN interface. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/1978eda859b463823a9fac09ecf8e87da857e82f077f34479e261d23e4283b83.jpg)


When using a VLAN ID, the ID and the underlying interface must be a unique pair, even if the belong to different VDOMs. This is because the underlying, physical interface uses the VLAN ID as the identifier to dispatch traffic among the VLAN and enhanced MAC VLAN interfaces. 

If you use an interface in an enhanced MAC VLAN, do not use it for other purposes such as a management interface, HA heartbeat interface, or in Transparent VDOMs. 

If a physical interface is used by an EMAC VLAN interface, you cannot use it in a Virtual Wire Pair. 

In high availability (HA) configurations, enhanced MAC VLAN is treated as a physical interface. It’s assigned a unique physical interface ID and the MAC table is synchronized with the secondary devices in the same HA cluster. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/ebc22ad437cc66ffeb20523604951c774381b2f05d0deaf0932aa031ed99620d.jpg)


In HA configurations, FortiGate assigns a virtual MAC to each interface. Virtual interfaces, such as EMAC VLAN interfaces with underlying NPU VLINK interface, are an exception and do not get assigned virtual MAC addresses. 

# Example 1: Enhanced MAC VLAN configuration for multiple VDOMs that use the same interface or VLAN

In this example, a FortiGate is connected, through port 1 to a router that’s connected to the Internet. Three VDOMs share the same interface (port 1) which connects to the same router that’s connected to the Internet. Three enhanced MAC VLAN interfaces are configured on port 1 for the three VDOMs. The enhanced MAC VLAN interfaces are in the same IP subnet segment and each have unique MAC addresses. 

The underlying interface (port 1) can be a physical interface, an aggregate interface, or a VLAN interface on a physical or aggregate interface. 

# VDOM 1

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/e42b0d3317f9ffd5df90ee67e20b238ee6d4d7f924f93e22006318c0a977ab09.jpg)



To configure enhanced MAC VLAN for this example in the CLI:


```txt
config system interface  
edit port1.emacvlan1  
set vdom VDOM1  
set type emac-vlan  
set interface port1  
next  
edit port 1.emacvlan2  
set vdom VDOM2  
set type emac-vlan  
set interface port1  
next  
edit port1.emacvlan3  
set vdom VDOM3  
set type emac-vlan  
set interface port1  
next  
end 
```

# Example 2: Enhanced MAC VLAN configuration for shared VDOM links among multiple VDOMs

In this example, multiple VDOMs can connect to each other using enhanced MAC VLAN on network processing unit (NPU) virtual link (Vlink) interfaces. 

FortiGate VDOM links (NPU-Vlink) are designed to be peer-to-peer connections and VLAN interfaces on NPU Vlink ports use the same MAC address. Connecting more than two VDOMs using NPU Vlinks and VLAN interfaces is not recommended as the VLAN interfaces share the same MAC address. To avoid overlapping MAC addresses on the same NPU Vlink, use EMAC VLANs instead. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/eb75dab9df2b49da9840d50993e9023bcbd6b8c9f0bc3d63423ba6de96cb50fb.jpg)


# To configure enhanced MAC VLAN for this example in the CLI:

```txt
config system interface edit npu0_vlink0.emacslan1 set vdom VDOM1 set type emac-vlan set interface npu0_vlink0 next edit npu0_vlink0.emacslan2 set vdom VDOM3 set type emac-vlan set interface npu0_vlink0 next edit npu0_vlink1emacslan1 set vdom VDOM2 set type emac-vlan set interface npu0_vlink1 next end 
```

# Example 3: Enhanced MAC VLAN configuration for unique MAC addresses for each VLAN interface on the same physical port

Some networks require a unique MAC address for each VLAN interface when the VLAN interfaces share the same physical port. In this case, the enhanced MAC VLAN interface is used the same way as normal VLAN interfaces. 

To configure this, use the set vlanid command for the VLAN tag. The VLAN ID and interface must be a unique pair, even if they belong to different VDOMs. 

# To configure enhanced MAC VLAN:

```txt
config system interface  
edit <interface-name>  
set type emac-vlan  
set vlanid <VLAN-ID>  
set interface <physical-interface>  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/f46b960097a694198f1a1562cccff0543f7232ea961e58d29734842757280f02.jpg)


FortiGate supports a maximum of 512 EMAC VLAN interfaces per underlying interface, and a maximum of 600 MAC addresses including EMAC VLAN interfaces. 

# VXLAN

Virtual Extensible LAN (VXLAN) is a network virtualization technology used in large cloud computing deployments. It encapsulates layer 2 Ethernet frames within layer 3 IP packets using the UDP transport protocol on port 4789. VXLAN endpoints that terminate VXLAN tunnels can be virtual or physical switch ports, and are known as VXLAN tunnel endpoints (VTEPs). 

# Sample VXLAN packet

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/67852c5c5aad478bade8e4ab3896df1195af186e8a188b0a0c9d0ec786e47d9a.jpg)


A VXLAN packet encapsulation occurs by first inserting a VXLAN header in front of the original layer 2 frame. This VXLAN header uses 3 B for the VNID that is used to identify the VXLAN segment, meaning that there are 16,777,215 different possible VNIDs. This allows for more unique LAN segments than possible VLANs. The original frame and the VXLAN header are then encapsulated into the UDP payload. The outer IP header allows it to be routed and transported over a layer 3 network, thus providing a layer 2 overlay scheme over a layer 3 network. 

This equates to 50 B of overhead over the original frame: 14 B (Ethernet) $+ 2 0 \textsf { B } ( \mathsf { I P v } 4 ) + 8 \textsf { B } ( \mathsf { U D P } ) + 8 \textsf { B }$ (VXLAN headers). Since fragmenting a VXLAN packet is not recommended, it is advisable to increase the MTU size to 1550 B or above if possible, or to decrease the TCP MSS size inside a firewall policy. 

For more information about VXLAN, see RFC 7348. 

The following topics provide information about VXLAN: 

l General VXLAN configuration and topologies on page 278 

l VLAN inside VXLAN on page 282 

l Virtual wire pair with VXLAN on page 284 

l VXLAN over IPsec tunnel with virtual wire pair on page 287 

l VXLAN over IPsec using a VXLAN tunnel endpoint on page 291 

l VXLAN with MP-BGP EVPN on page 296 

l VXLAN troubleshooting on page 309 

# General VXLAN configuration and topologies

This topic describes general VXLAN configurations and commonly used topologies. In the most basic configuration, a FortiGate is configured as a VXLAN tunnel endpoint (VTEP). 

# To configure a FortiGate as a VTEP:

# 1. Configure the local interface:

```txt
config system vxlan edit <name> set interface <string> set vni <integer> set ip-version {ipv4-unicast | ipv6-unicast | ipv4-multicast | ipv6-multicast} set dstport <integer> set remote-ip <IP_address> set remote-ip6 <IP_address> next end 
```

interface <string> Set the local outgoing interface for the VXLAN encapsulated traffic. 

vni <integer> Set the VXLAN network ID. 

ip-version {ipv4-unicast | Set the IP version to use for the VXLAN device and communication ipv6-unicast | ipv4- over VXLAN (default $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ ipv4-unicast). multicast | ipv6- multicast} 

dstport <integer> Set the VXLAN destination port (default $= 4 7 8 9$ ). 

remote-ip <IP_address> Set the IPv4 address of the remote VXLAN endpoint. 

remote-ip6 <IP_address> Set the IPv6 address of the remote VXLAN endpoint. 

The VXLAN system interface is automatically created with a vxlan type. 

# 2. Configure the VXLAN interface settings:

```txt
config system interface edit <name> set vdom <string> set type vxlan set ip <IP_address> set allowaccess {ping https ssh http telnet fgfm radius-acct probe-response fabric ftm speed-test} next end 
```

# 3. Connect the internal interface and VXLAN interface to the same L2 network.

l Connect using a software switch: 

```txt
config system switch-interface edit <name> set vdom <string> set member <member_1> <member_2> ... <member_n> set intra-switch-policy {implicit | explicit} next end   
member <member_1> <member_2> ... <member_n> Enter the VXLAN interface and other physical or virtual interfaces that will share the L2 network. When adding an interface member to a software switch, it cannot have an IP address or be referenced in any other settings. For newly created VLAN interfaces, it is advised to change the role from LAN to undefined so that an address is not automatically assigned.   
intra-switch-policy {implicit | explicit} Allow any traffic between switch interfaces or require firewall policies to allow traffic between switch interfaces: implicit: traffic between switch members is implicitly allowed. explicit: traffic between switch members must match firewall policies (explicit firewall policies are required to allow traffic between members). When in explicit mode, traffic can be offloaded to SOC4/SOC5/NP6/NP7 processors. 
```

l Connect using a virtual wire pair: 

```tcl
config system virtual-wire-pair  
edit <name>  
set member <member_1> <member_2>  
set wildcard-vlan {enable | disable}  
set vlan-filter <filter>  
next  
end 
```

4. If using a virtual wire pair, configure a firewall policy that allows bi-directional traffic between the members of the virtual wire pair and inspection between them: 

```ruby
config firewall policy  
edit <id>  
    set name <name>  
    set srcintf <member_1> <member_2>  
    set dstintf <member_1> <member_2>  
    set srcaddr "all"  
    set dstaddr "all"  
    set action accept  
    set schedule "always"  
    set service "ALL"  
    next  
end 
```

# Topologies

Many topologies can be deployed with VXLAN. A FortiGate can connect to VXLAN endpoints that are Fortinet devices or devices from other vendors. In the following topologies, it is assumed that at least one of the VTEPs is a FortiGate. The second VTEP can be any vendor. 

# Basic VXLAN between two VTEPs

In this topology, a FortiGate (VTEP 1) is configured with a VXLAN interface over port1 where the remote-ip points to port1 of VTEP 2. The VXLAN interface and port2 can be associated with the same L2 network by making them members of either a software switch or a virtual wire pair. Devices under the L2 switches are part of the same L2 network. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/3c4acc939fd54cc7a19c585370e156084c3a33e204146e353e6b9b7ad964282b.jpg)


See Virtual wire pair with VXLAN on page 284 for an example configuration. 

# VXLAN between two VTEPs with wildcard VLANs

In this topology, a FortiGate (VTEP 1) is configured with a VXLAN interface over port1 where the remote-ip points to port1 of VTEP 2. The VXLAN interface is combined with port2 into the same L2 network using a virtual wire pair. The virtual wire pair allows wildcard VLANs to pass, which allows VLAN tags to be encapsulated over VXLAN. As a result, VLANs can span different switches over VXLAN. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/2d99ba9d505000cfc23fa9ff121b38131b2b3f9234b210f537dffa51c60ef56f.jpg)


Variations of these two scenarios can also be found in FortiGate to FortiSwitch FortiLink connections over VXLAN. See Deployment procedures in the FortiSwitch VXLAN Deployment Guide for example configurations. 

# VXLAN between two VTEPs over IPsec

In scenarios where VTEPs are located in different sites and traffic must be secured between the sites, VXLAN will need to be encrypted over IPsec. The VXLAN interface must use the IPsec interface as its outgoing interface. The remote-ip must be configured as the IP of the remote IPsec gateway. The VXLAN interface can be combined with port2 into the same L2 network using a software switch or virtual wire pair. Devices under the L2 switches can communicate with each other. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/20934a63910e5c7bd6618d9d8aaed4ce3f8062ecf8c43c1376c5a71725ebf54a.jpg)


See VXLAN over IPsec tunnel with virtual wire pair on page 287 for an example configuration. A variation of this scenario is explained in FortiGate LAN extension on page 912 and in FortiExtender as FortiGate LAN extension (FortiExtender FortiGate-Managed Administration Guide). 

# VXLAN between multiple VTEPs in an IPsec hub and spoke topology

In this topology, an IPsec VPN hub and spoke overlay network is already configured between sites. To allow networks behind the hub and spokes to be connected together, each spoke has a VXLAN connection to the hub, and the hub allows interconnection between its private network and each of the VXLAN interfaces to the spokes. In this scenario, the private networks behind each spoke are actually on the same L2 network as the private network behind the hub. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/aace65c6fd1e3d758625fa1064111e333d3db889b79724d1a9fb8d9c4b853895.jpg)


See VXLAN over IPsec using a VXLAN tunnel endpoint on page 291 for an example configuration. 

# VLAN inside VXLAN

VLANs can be assigned to VXLAN interfaces. In a data center network where VXLAN is used to create an L2 overlay network and for multitenant environments, a customer VLAN tag can be assigned to VXLAN interface. This allows the VLAN tag from VLAN traffic to be encapsulated within the VXLAN packet. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/dcce5b1aee8f9d0622119e305cd9dd0aae6d6d5d13d7d64fe6559857673b7235.jpg)


# To configure VLAN inside VXLAN on HQ1:

1. Configure VXLAN: 

```txt
config system vxlan  
edit "vxlan1"  
set interface port1  
set vni 1000  
set remote-ip 173.1.1.1  
next  
end 
```

2. Configure system interface: 

```txt
config system interface edit vlan100 set vdom root set vlanid 100 set interface dmz next edit vxlan100 set type vlan set vlanid 100 set vdom root set interface vxlan1 next end 
```

3. Configure software-switch: 

```txt
config system switch-interface edit sw1 set vdom root set member vlan100 vxlan100 set intra-switch-policy implicit next   
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/7a3debcf1082bdd9f8113dc9b2295e0f93fb8071bbd1bbf97b8447cad1c025c2.jpg)


The default intra-switch-policy implicit behavior allows traffic between member interfaces within the switch. Therefore, it is not necessary to create firewall policies to allow this traffic. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/56e33fa6a3d5e452f41e8d568657d571974949a5b973e4a9db393e51876b76bb.jpg)


Instead of creating a software-switch, it is possible to use a virtual-wire-pair as well. See Virtual wire pair with VXLAN on page 284. 

# To configure VLAN inside VXLAN on HQ2:

1. Configure VXLAN: 

```asm
config system vxlan  
edit "vxlan2"  
set interface port25  
set vni 1000  
set remote-ip 173.1.1.2  
next  
end 
```

2. Configure system interface: 

```txt
config system interface edit vlan100 set vdom root set vlanid 100 
```

```tcl
set interface port20   
next   
edit vxlan100   
set type vlan   
set vlanid 100   
set vdom root   
set interface vxlan2   
next   
end 
```

3. Configure software-switch: 

```txt
config system switch-interface edit sw1 set vdom root set member vlan100 vxlan100 next end 
```

# To verify the configuration:

Ping PC1 from PC2. 

The following is captured on HQ2: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/b6f999d4d1f7690518cd244ab49c9e0ed0440d6354b1ea51ee810c92468cc0f3.jpg)


This captures the VXLAN traffic between 172.1.1.1 and 172.1.1.2 with the VLAN 100 tag inside. 

# Virtual wire pair with VXLAN

Virtual wire pairs can be used with VXLAN interfaces. 

In this examples, VXLAN interfaces are added between FortiGate HQ1 and FortiGate HQ2, a virtual wire pair is added in HQ1, and firewall policies are created on both HQ1 and HQ2. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/97d3e70cbc9c49df27d9ccdd25d9af2d053e6b6da9c8d160605e9985c828fe07.jpg)



To create VXLAN interface on HQ1:


```txt
config system interface edit "port11" set vdom "root" set ip 10.2.2.1 255.255.255.0 set allowaccess ping https ssh snmp telnet next   
end   
config system vxlan edit "vxlan1" set interface "port11" set vni 1000 set remote-ip "10.2.2.2"   
next   
end 
```


To create VXLAN interface on HQ2:


```txt
config system interface edit "port11" set vdom "root" set ip 10.2.2.2 255.255.255.0 set allowaccess ping https ssh snmp http next   
end   
config system vxlan edit "vxlan1" set interface "port11" set vni 1000 set remote-ip "10.2.2.1" next   
end   
config system interface edit "vxlan1" set vdom "root" set ip 10.1.100.2 255.255.255.0 set allowaccess ping https ssh snmp next   
end 
```

# To create a virtual wire pair on HQ1:

```txt
config system virtual-wire-pair edit "vwp1" set member "port10" "vxlan1" next end 
```

# To create a firewall policy on HQ1:

```txt
config firewall policy edit 5 set name "vxlan-policy" set srcintf "port10" "vxlan1" set dstintf "port10" "vxlan1" set srcaddr "all" set dstaddr "all" set action accept set schedule "always" set service "ALL" set utm-status enable set ssl-ssh-profile "certificate-inspection" set av-profile "default" set webfilter-profile "default" set dnsfilter-profile "default" set ip-sensor "default" set application-list "default" set fsso disable next end 
```

# To create a firewall policy on HQ2:

```txt
config firewall policy  
edit 5  
set name "1"  
set srcintf "port13"  
set dstintf "vxlan1"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set fsso disable  
set nat enable  
next  
end 
```

# VXLAN over IPsec tunnel with virtual wire pair

VXLAN can be used to encapsulate VLAN traffic over a Layer 3 network. Using IPsec VPN tunnels to secure a connection between two sites, VXLAN can encapsulate VLAN traffic over the VPN tunnel to extend the VLANs between the two sites. 

In this example, a site-to-site VPN tunnel is formed between two FortiGates. A VXLAN is configured over the IPsec interface. Multiple VLANs are connected to a switch behind each FortiGate. Host1 and Host2 are connected to VLAN10 on the switches on each site, and Host21 and Host22 are connected to VLAN20. Using virtual wire pairs, the internal interface (port1) will be paired with the VXLAN interface (vxlan) to allow VLAN traffic to pass through in either direction. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/8c15642e90744de99484efd3defd8feb1d1314891c513e7bf7f90a7cb57e7013.jpg)


# To configure FGT-A:

1. Configure the WAN interface: 

```txt
config system interface  
edit "wan1"  
set vdom "root"  
set ip 11.11.11.11 255.255.255.0  
set allowaccess ping https ssh http fgfm  
set type physical  
set role wan  
set snmp-index 1  
next  
end 
```

2. Configure a static route to send all traffic out the WAN interface: 

```txt
config router static  
edit 1  
set gateway 11.11.11.1  
set device "wan1"  
next  
end 
```

3. Configure the IPsec tunnel: 

```txt
config vpn ipsec phase1-interface edit "ipsec" set interface "wan1" set peertype any set proposal aes256-sha1 set remote-gw 22.22.22.22 set psksecret \*\*\*\*\*\*\*\* next end config vpn ipsec phase2-interface edit "ipsec" set phase1name "ipsec" set proposal aes256-sha1 set auto-negotiate enable next end 
```

4. Configure local and remote IP addresses for the IPsec interface: 

```txt
config system interface edit "ipsec" set ip 10.200.0.1 255.255.255.255 set remote-ip 10.200.0.2 255.255.255.252 next end 
```

5. Configure the VXLAN interface and bind it to the IPsec interface: 

```txt
config system vxlan edit "vxlan" set interface "ipsec" set vni 10 set remote-ip "10.200.0.2" next end 
```

The remote IP address is the address of the remote IPsec peer. 

6. Configure a virtual wire pair with the port1 and vxlan interfaces as members: 

```txt
config system virtual-wire-pair edit "vwp" set member "port1" "vxlan" set wildcard-vlan enable next end 
```

The interfaces added to the virtual wire pair cannot be part of a switch, such as the default internal interface. 

By enabling wildcard VLANs on the virtual wire pair, all VLAN tagged traffic that is allowed by the virtual wire pair firewall policies passes through the pair. 

7. Configure a virtual wire pair firewall policy to allow traffic between the port1 and vxlan interfaces: 

```tcl
config firewall policy  
edit 4  
set name "vwp-pol"  
set srcintf "port1" "vxlan"  
set dstintf "port1" "vxlan"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
end 
```

# To configure FGT-B

1. Configure the WAN interface: 

```txt
config system interface  
edit "wan1"  
set vdom "root"  
set ip 22.22.22.22 255.255.255.0 255.255.255.0  
set allowaccess ping https ssh http fgfm  
set type physical  
set role wan  
set snmp-index 1  
next  
end 
```

2. Configure a static route to send all traffic out the WAN interface: 

```txt
config router static  
edit 1  
set gateway 22.22.22.2  
set device "wan1"  
next  
end 
```

3. Configure the IPsec tunnel: 

```txt
config vpn ipsec phase1-interface edit "ipsec" set interface "wan1" set peertype any set proposal aes256-sha1 set remote-gw 11.11.11.11 set psksecret \*\*\*\*\*\*\*\* next end config vpn ipsec phase2-interface edit "ipsec" set phase1name "ipsec" set proposal aes256-sha1 
```

```batch
set auto-negotiate enable next end 
```

4. Configure local and remote IP addresses for the IPsec interface: 

```txt
config system interface edit "ipsec" set ip 10.200.0.2 255.255.255.255 set remote-ip 10.200.0.1 255.255.255.252 next end 
```

5. Configure the VXLAN interface and bind it to the IPsec interface: 

```txt
config system vxlan  
edit "vxlan"  
set interface "ipsec"  
set vni 10  
set remote-ip "10.200.0.1"  
next  
end 
```

The remote IP address is the address of the remote IPsec peer. 

6. Configure a virtual wire pair with the port1 and vxlan interfaces as members: 

```txt
config system virtual-wire-pair edit "vwp" set member "port1" "vxlan" set wildcard-vlan enable next end 
```

7. Configure a firewall policy to allow traffic between the port1 and vxlan interfaces: 

```tcl
config firewall policy  
edit 4  
set name "vwp-pol"  
set srcintf "port1" "vxlan"  
set dstintf "port1" "vxlan"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
end 
```

# Test the configuration

To test the configuration, ping Host2 (VLAN10: 192.168.10.2/24) from Host1 (VLAN10: 192.168.10.1/24): 

```batch
C:\>ping 192.168.10.2 
```

Pinging 192.168.10.2 with 32 bytes of data: Reply from 192.168.10.2: bytes $= 32$ time $= 8\mathrm{ms}$ TTL $= 56$ Reply from 192.168.10.2: bytes $= 32$ time $= 8\mathrm{ms}$ TTL $= 56$ Reply from 192.168.10.2: bytes $= 32$ time $= 8\mathrm{ms}$ TTL $= 56$ Reply from 192.168.10.2: bytes $\equiv 32$ time $= 11\mathrm{ms}$ TTL $= 56$ Ping statistics for 192.168.10.2: Packets: Sent $= 4$ ,Received $= 4$ ,Lost $= 0$ (0% loss), Approximate round trip times in milli-seconds: Minimum $= 8\mathrm{ms}$ ,Maximum $= 11\mathrm{ms}$ ,Average $= 8\mathrm{ms}$ 

Host21 should also be able to ping Host22. 

# VXLAN over IPsec using a VXLAN tunnel endpoint

This example describes how to implement VXLAN over IPsec VPN using a VXLAN tunnel endpoint (VTEP). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/37315d16f1268d3e047b3a9b98cfa5e7a3a02bef8c25cb63c11c5c51c40c404f.jpg)


This example uses a hub and spoke topology. Dialup VPN is used because it allows a single phase 1 dialup definition on the hub FortiGate. Additional spoke tunnels are added with minimal changes to the hub by adding a user account and VXLAN interface for each spoke. Spoke-to-spoke communication is established through the hub. This example assumes that the authentication users and user groups have already been created. While this topology demonstrates hub and spoke with dialup tunnels with XAuth authentication, the same logic can be applied to a static VPN with or without XAuth. 

IPsec tunnel interfaces are used to support VXLAN tunnel termination. An IP address is set for each tunnel interface. Ping access is allowed for troubleshooting purposes. 

VTEPs are created on the hub and each spoke to forward VXLAN traffic through the IPsec tunnels. VXLAN encapsulates OSI layer 2 Ethernet frames within layer 3 IP packets. You will need to either combine the internal port1 and VXLAN interface into a soft switch, or create a virtual wire pair so that devices behind port1 have direct layer 2 access to remote peers over the VXLAN tunnel. This example uses a switch interface on the hub and a virtual wire pair on the spokes to demonstrate the two different methods. 

In order to apply an IPsec VPN interface on the VXLAN interface setting, net-device must be disabled in the IPsec VPN phase 1 settings. 

# To configure the hub FortiGate:

1. Configure the IPsec phase 1 interface: 

```txt
config vpn ipsec phase1-interface edit "SPOKES" set type dynamic set interface "port2" set mode aggressive set peertype one set net-device disable set proposal aes256-sha256 set xauthtype auto set authusrgrp "SPOKES" set peerid "SPOKES" set psksecret <secret> next end 
```

2. Configure the IPsec phase 2 interface: 

```txt
config vpn ipsec phase2-interface edit "SPOKES" set phase1name "SPOKES" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 next end 
```

3. Configure the IPsec VPN policy that allows VXLAN traffic between the spokes: 

```tcl
config firewall policy  
edit 1  
set name "VXLAN_SPOKE_to_SPOKE"  
set srcintf "SPOKES"  
set dstintf "SPOKES"  
set srcaddr "NET_192.168.255.0"  
set dstaddr "NET_192.168.255.0"  
set action accept  
set schedule "always"  
set service "UDP_4789"  
set logtraffic all  
set fsso disable 
```

```txt
next end 
```

4. Configure the IPsec tunnel interfaces (the remote IP address is not used, but it is necessary for this configuration): 

```txt
config system interface edit "SPOKES" set vdom "root" set ip 192.168.255.1 255.255.255.255 set allowaccess ping set type tunnel set remote-ip 192.168.255.254 255.255.255.0 set snmp-index 12 set interface "port2" next end 
```

5. Configure the VXLAN interfaces. Each spoke requires a VXLAN interface with a different VNI. The remote IP is the tunnel interfaces IP of the spokes. 

a. Spoke 1: 

```batch
config system VXLAN edit "SPOKES_VXLAN1" set interface "SPOKES" set vni 1 set remote-ip "192.168.255.2" next end 
```

b. Spoke 2: 

```batch
config system VXLAN edit "SPOKES_VXLAN2" set interface "SPOKES" set vni 2 set remote-ip "192.168.255.3" next end 
```

# To configure the spoke FortiGates:

1. Configure the IPsec phase 1 interface: 

```txt
config vpn ipsec phase1-interface edit "HUB" set interface "port2" set mode aggressive set peertype any set net-device disable set proposal aes256-sha256 set localid "SPOKES" 
```

```txt
set xauthtype client set authusr "SPOKE1" set authpasswd <secret> set remote-gw <hub public IP> set psksecret <secret> next end 
```

2. Configure the IPsec phase 2 interface: 

```txt
config vpn ipsec phase2-interface edit "HUB" set phase1name "HUB" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable set src-subnet 192.168.255.2 255.255.255.255 next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/8b299f7e4cb5c484c1eb3b26a9473247041aff6ab97cfb544a5f5eddf50a3688.jpg)


The hub FortiGate inserts a reverse route pointing to newly established tunnel interfaces for any of the subnets that the spoke FortiGate's source quick mode selectors provides. This is why you should set the tunnel IP address here. 

3. Configure the IPsec VPN policy: 

```txt
config firewall policy  
edit 1  
set name "VTEP_IPSECPOLICY"  
set srcintf"HUB"  
set dstintf"HUB"  
set srcaddr "none"  
set dstaddr "none"  
set action accept  
set schedule "always"  
set service "PING"  
set logtraffic disable  
set fsso disable  
next  
end 
```

4. Configure the IPsec tunnel interface: 

```tcl
config system interface  
edit "HUB"  
set vdom "root"  
set ip 192.168.255.2 255.255.255.255  
set allowaccess ping  
set type tunnel  
set remote-ip 192.168.255.1 255.255.255.0  
set snmp-index 12 
```

```txt
setinterface"port2" next end 
```

5. Configure the VXLAN interfaces (the remote IP is the tunnel interface IP of the hub): 

a. Spoke 1: 

```txt
config system VXLAN edit"HUB_VXLAN" set interface"HUB" set vni 1 set remote-ip "192.168.255.1" next   
end 
```

b. Spoke 2: 

```txt
config system VXLAN edit"HUB_VXLAN" set interface"HUB" set vni 2 set remote-ip "192.168.255.1" next   
end 
```

# To bind the VXLAN interface to the internal interface:

1. Configure a switch interface on the hub: 

```txt
config system switch-interface edit "SW" set vdom "root" set member "port1" "SPOKES_VXLAN1" "SPOKES_VXLAN2" set intra-switch-policy {implicit | explicit} next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/c7c8d5dc9ea7bf941b88dea86d8a586b00ff60e560c084ccbfe328e2493ce171.jpg)


Allowing intra-switch traffic is implicitly allowed by default. Use set intraswitch-policy explicit to require firewall policies to allow traffic between switch interfaces. 

2. Configure a virtual wire pair on the spokes: 

```txt
config system virtual-wire-pair edit "VWP" set member"HUB_VXLAN" "port1" next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/b00fe191a7336ea1b90d5f3ef76b56ded2b63156cc823f380bc24001f2eac66a.jpg)


The virtual wire pair requires an explicit policy to allow traffic between interfaces. 

# To test the configuration:

1. Ping the hub FortiGate from the spoke FortiGate: 

user@pc-spoke1:\~$ ping 192.168.1.1 -c 3  
PING 192.168.1.1 (192.168.1.1) 56(84) bytes of data.  
64 bytes from 192.168.1.1: icmp_seq=1 ttl=64 time=1.24 ms  
64 bytes from 192.168.1.1: icmp_seq=2 ttl=64 time=0.672 ms  
64 bytes from 192.168.1.1: icmp_seq=3 ttl=64 time=0.855 ms  
--- 192.168.1.1 ping statistics ---  
3 packets transmitted, 3 received, $0\%$ packet loss, time 2002 ms  
rtt min/avg/max/mdev = 0.672/0.923/1.243/0.239 ms 

2. Sniff traffic on the hub FortiGate: 

```txt
# diagnose sniffer packet any 'icmp or (udp and port 4789)' 40 interfaces=[any] filters=[icmp or (udp and port 4789)]  
15:00:01.438230 SPOKES in 192.168.255.2.4790 -&gt; 192.168.255.1.4789: udp 106  
15:00:01.438256 SPOKES_VXLAN1 in 192.168.1.2 -&gt; 192.168.1.1: icmp: echo request  
15:00:01.438260 port1 out 192.168.1.2 -&gt; 192.168.1.1: icmp: echo request  
15:00:01.438532 port1 in 192.168.1.1 -&gt; 192.168.1.2: icmp: echo reply  
15:00:01.438536 SPOKES_VXLAN1 out 192.168.1.1 -&gt; 192.168.1.2: icmp: echo reply  
15:00:01.438546 SPOKES out 192.168.255.1.4851 -&gt; 192.168.255.2.4789: udp 106 
```

# VXLAN with MP-BGP EVPN

FortiOS supports VXLAN as implemented according to RFC 7348. Currently, VXLAN relies on determining the MAC address of the destination host by using address resolution protocol (ARP) broadcast frames encapsulated in multicast packets. 

l A multicast group is maintained with all the VXLAN tunnel endpoints (VTEPs) associated with the same VXLAN, namely, with the same VXLAN network identifier (VNI). 

l The multicast packets that encapsulate ARP broadcast frames are sent to this multicast group, and then the destination host replies to the source host using unicast IP packet encapsulated using VXLAN. 

l The source and destination FortiGates as VTEPs each maintain a mapping of MAC addresses to remote VTEPs. 

As with non-VXLAN traffic, VXLAN relies on the preceding ARP process, commonly known as flood-andlearn that floods the network with broadcast frames encapsulated as multicast packets to learn MAC addresses. In the RFC 7348 implementation of VXLAN, the data plane is simultaneously used as a control plane. 

The following topology demonstrates how flood-and-learn uses ARP broadcast traffic flooded throughout the VXLAN for PC A to learn PC D's MAC address when PC A tries to connect to PC D. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/85a2528da327a3ea0541222b3b3c2a12ea16a03dc4dd96dda84c5b49b24803fc.jpg)


Multiprotocol Border Gateway Protocol Ethernet Virtual Private Network (MP-BGP EVPN) support for VXLAN allows for learning MAC addresses in a way that is more suitable for large deployments than flood-andlearn. 

MP-BGP EVPN is a standards-based control plane that supports the distribution of attached host MAC and IP addresses using MP-BGP, namely, using the EVPN address family and MAC addresses treated as routing entries in BGP. As a control plane that is separate from the data plane, MP-BGP EVPN avoids flood-andlearn in the network, and the wide use of BGP as an external gateway protocol on the internet proves its ability to scale well with large deployments. The following topology demonstrates how MP-BGP EVPN distributes route type 2 MAC/IP advertisement routes among VTEPs in the VXLAN, and minimizes ARP broadcast traffic required for PC A to learn PC D's MAC address when PC A tries to connect to PC D. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/d0caa271065351cba624608c7c289f9a27e50ef11cbc4842c90f5542573d0b37.jpg)


MP-BGP EVPN supports the following features: 

l Route type 2 (MAC/IP advertisement route) and route type 3 (inclusive multicast Ethernet tag route) 

l Intra-subnet communication 

l Single-homing use cases 

l VLAN-based service, namely, there is only one broadcast domain per EVPN instance (EVI). This is due to the current VXLAN design that supports a single VNI for a VXLAN interface. 

l EVPN running on IPv4 unicast VXLAN 

l Egress replication for broadcast, unknown unicast, and multicast (BUM) traffic 

l VXLAN MAC learning from traffic 

l IP address local learning 

l ARP suppression 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/3c5e19fec8bc072c3003bf2d8155f5e2430ae2b47f7ea9e96e2ef82109402d4d.jpg)


For more information about MP-BGP EVPN, see RFC 7432. For more information about EVPN and VXLAN, see RFC 8365. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/6101790ad95645cfbf55012dc07f50b7af203214762e711c79be09f17231f6b2.jpg)


Currently, MP-BGP EVPN supports only VRF 0. 

# Basic MP-BGP EVPN configuration

The MP-BGP EVPN feature builds on the CLI commands used for configuring VXLAN using a VXLAN tunnel endpoint (VTEP). See General VXLAN configuration and topologies on page 278 for more details. 

After configuring VXLAN using a VTEP, the following CLI commands are configured to enable MP-BGP EVPN on each VTEP. 

# To configure MP-BGP EVPN on each VTEP:

1. Configure the EVPN settings: 

```tcl
config system evpn  
edit <id>  
    set rd {AA | AA:NN | A.B.C.D:NN}  
    set import-rt <AA:NN>  
    set export-rt <AA:NN>  
    set ip-local-learning {enable | disable}  
    set arp-suppression {enable | disable}  
    next  
end 
```

The ip-local-learning setting is used to enable/disable monitoring the local ARP table of the switch interface to learn the IP/MAC bindings, and advertise them to neighbors. This setting is disabled by default, but must be enabled when configuring MP-BGP EVPN. 

The arp-suppression setting is used to enable/disable using proxy ARP to perform suppression of ARP discovery using the flood-and-learn approach. This setting is disabled by default. When enabled, proxy ARP entries are added on the switch interface to suppress the ARP flooding of known IP/MAC bindings, which were learned by the MP-BGP EVPN control plane. 

2. Configure the EVPN settings within the VXLAN settings: 

```txt
config system vxlan edit <name> set interface <string> set vni <integer> set evpn-id <integer> set learn-from-traffic {enable | disable} next end 
```

The learn-from-traffic setting is used to enable/disable learning of remote VNIs from VXLAN traffic. This setting is disabled by default, and should only be enabled when local and all remote peers are using same VNI value, and some of the peers do not have MP-BGP EVPN capability. 

3. Configure the BGP settings: 

```tcl
config router bgp  
set ibgp-multipath {enable | disable}  
set recursive next-hop {enable | disable}  
set graceful_restart {enable | disable}  
config neighbor  
edit <WAN_IP_of_other_VTEP>  
set ebgp-enforce-multihop {enable | disable}  
set next-hop-self {enable | disable}  
set next-hop-self-vpv4 {enable | disable}  
set soft-reconfiguration {enable | disable}  
set soft-reconfiguration-evpn {enable | disable}  
set remote-as <AS_number>  
next  
end 
```

4. Configure the EVPN setting within the HA settings: 

```txt
config system ha
set evpn-ttl <integer> end 
```

# Example

In this example, two FortiGates are configured as VXLAN tunnel endpoints (VTEPs). A VXLAN is configured to allow L2 connectivity between the networks behind each FortiGate. The VXLAN interface vxlan1 and port2 are placed on the same L2 network using a software switch (sw1). An L2 network is formed between PC1 and PC2. MP-BGP EVPN is used as the control plane to learn and distribute MAC address information within a single L2 domain identified using a specific VNI. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/4cdfd21b-e6c1-4072-885c-c64c30c8e3f5/fd09af5af43b9552825d64c5cfe59418ae0cf669772d68efd2fa82a99fd074cc.jpg)


The VTEPs have the following MAC address tables: 

<table><tr><td>Interface/endpoint</td><td>VTEP1</td><td>VTEP2</td></tr><tr><td>vxlan1</td><td>82:51:d1:44:bf:93</td><td>d2:21:00:c9:e6:98</td></tr><tr><td>port2</td><td>50:00:00:03:00:01</td><td>50:00:00:04:00:01</td></tr><tr><td>sw1</td><td>50:00:00:03:00:01</td><td>50:00:00:04:00:01</td></tr></table>

The MAC address of PC1 is 00:50:00:00:06:00. The MAC address of PC2 is 00:50:00:00:07:00. 

This example assumes that the WAN interface and default route settings have already been configured on the VTEP 1 and VTEP 2 FortiGates. These configurations are omitted from the example. All peers are configured for MP-BGP EVPN. 

# To configure the VTEP1 FortiGate:

1. Configure the loopback interface: 

```tcl
config system interface  
edit "loopback1"  
set vdom "root"  
set ip 1.1.1.1 255.255.255.255  
set allowaccess ping https ssh http  
set type loopback  
next  
end 
```

2. Configure the EVPN settings: 

```txt
config system evpn  
edit 100  
set rd "100:100"  
set import-rt "1:1"  
set export-rt "1:1"  
set ip-local-learning enable 
```