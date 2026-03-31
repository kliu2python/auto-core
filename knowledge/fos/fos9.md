```txt
next end 
```

# SIP over TLS

Some SIP phones and servers can communicate using TLS to encrypt the SIP signaling traffic. To allow SIP over TLS calls to pass through the FortiGate, the encrypted signaling traffic must be unencrypted and inspected. The FortiGate SIP ALG intercepts, unencrypts, and inspects the SIP packets, which are then reencrypted and forwarded to their destination. 

The SIP ALG only supports full mode TLS. This means that the SIP traffic between SIP phones and the FortiGate, and between the FortiGate and the SIP server, is always encrypted. The highest TLS version supported by SIP ALG is TLS 1.3. 

To enable SIP over TLS support, the SSL mode in the VoIP profile must be set to full. The SSL server and client certificates can be provisioned so that the FortiGate can use them to establish connections to SIP phones and servers, respectively. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/7fc52f3c9e1627d2d404706fb42f39e6f28ede1cee900621bd64f8a3550a0cc7.jpg)


This configuration is only supported in proxy mode. 

# To configure SIP over TLS:

1. Configure a VoIP profile with SSL enabled: 

```txt
config voip profile  
edit "tls"  
config sip  
set ssl-mode full  
set ssl-client-certificate "ssl_client_cert"  
set ssl-server-certificate "ssl_server_cert"  
end  
next  
end 
```

The ssl_server_cert, ssl_client_cert, and key files can be generated using a certification tool, such as OpenSSL, and imported to the local certificate store of the FortiGate from System $>$ Certificates in the GUI. Existing local certificates in the certificate store can also be used. As always for TLS connections, the certificates used must be verified and trusted at the other end of the connection when required. 

For example, the CA certificate of the SIP server's certificate should be imported to the FortiGate as an external CA certification, so that the FortiGate can use it to verify the SIP server's certificate when setting up the TLS connection. The CA certificate configured as the ssl_server_cert should be installed as the trusted certificate on the SIP phones. The deployment of the certificates across the network depends on the SIP client and server devices that are used in the system. 

2. Apply the profile to the firewall policy: 

```txt
config firewall policy  
edit 1  
set srcintf "port1"  
set dstintf "port2"  
set srcaddr "all"  
set dstaddr "vip_sip_server"  
set action accept  
set schedule "always"  
set service "SIP"  
set utm-status enable  
set voip-profile "tls"  
next  
end 
```

# Voice VLAN auto-assignment

You can leverage LLDP-MED to assign voice traffic to the desired voice VLAN. After detection and setup, the IP phone on the network is segmented to its own VLAN for policy, prioritization, and reporting. The LLDP reception capabilities in FortiOS include LLDP-MED assignment for voice, voice signaling, guest, guest voice signaling, softphone, video conferencing, streaming video, and video signaling. 

You can configureVLAN auto-assignment using the following steps: 

1. Set up the VLAN for the voice device 

2. Set up the DHCP server for the voice VLAN 

3. Sett up the LLDP network policy 

4. Enable LLDP on the physical interface that the VLAN belongs to 

5. Apply the LLDP network policy on the physical interface 

6. Confirm that the VLAN was assigned 

# To set up the VLAN for the voice device:

```txt
config system interface
edit "vlan_100"
set vdom "root"
set ip 192.168.1.99 255.255.255.0
set alias "voice VLAN"
set device-identification enable
set role lan
set snmp-index 25
set interface "port10"
set vlanid 100
next
end 
```


To set up the DHCP server for the voice VLAN:


```txt
config system dhcp server  
edit 1  
set dns-service default  
set default-gateway 192.168.1.99  
set netmask 255.255.255.0  
set interface "vlan_100"  
config ip-range  
edit 1  
set start-ip 192.168.1.110  
set end-ip 192.168.1.210  
next  
end  
next  
end 
```


To set up the LLDP network policy:


```txt
config system lldp network-policy edit "1" config voice set status enable set tag dot1q set vlan 100 end next end 
```


To enable LLDP on the physical interface that the VLAN belongs to:


```txt
config system interface edit "port10" set vdom "root" set type physical set lldp-reception enable set lldp-transmission enable set snmp-index 14 next end 
```


To apply the LLDP network policy on the physical interface:


```txt
config system interface edit "port10" set lldp-network-policy "1" next end 
```

# To confirm that the VLAN was assigned as expected:

1. Connect an IP phone to the network. 

2. Check the IP address on the phone. 

The IP address should belong to the voice VLAN. 

3. Sniff on the FortiGate incoming interface to see if traffic from the IP phone has the desired VLAN tag. 

In this example, the voice traffic from the IP phone should be in VLAN 100. 

# Scanning MSRP traffic

An MSRP (Message Session Relay Protocol) decoder in the IPS engine scans for IPS signatures against the application data. Malicious payload in the text message can be blocked. A VoIP profile using flow inspection mode must be configured in the firewall policy. An IPS profile must be configured in the firewall policy to inspect the payload. 

```txt
config voip profile edit <name> set feature-set flow config msrp set status {enable | disable} set log-violations {enable | disable} set max msg-size <integer> set max msg-size-action {pass | block | reset | monitor} end next end   
status {enable | disable} Enable/disable MSRP.   
log-violations {enable | disable} Enable/disable logging of MSRP violations.   
max msg-size <integer> Maximum allowable MSRP message size, in bytes (0 - 65535, default = 0).   
max msg-size-action {pass | block | reset | monitor} Action for violating maximum MSRP message size: pass: pass or allow matching traffic (default) block: block or drop matching traffic reset: reset sessions for matching traffic monitor: pass and log matching traffic 
```

# Examples

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/dab399974d4754ee4704b1f10fcc4f4121d6593147a89e2b30df585b08aab302.jpg)


In this first example, MSRP messages larger than 10 bytes will be blocked. The client sends an oversized MSRP message to the server. Message Automation & Protocol Simulation (MAPSTM) is used, and a clientserver model was configured to use the software to send MSRP traffic from vlan843 (client) to vlan844 (server) with plain text placed in the message field. The software uses the content of the MsrpInputMessage.txt file located in the default folder, where anything in that file will be sent by MSRP. The following text is used: 

GL's Message Automation & Protocol Simulation (MAPSTM) is a protocol simulation and conformance test tool that supports a variety of protocols such as SIP, MEGACO, MGCP, SS7, ISDN, GSM, MAP, CAS, LTE, UMTS, SS7 SIGTRAN, ISDN SIGTRAN, SIP I, GSM AoIP, Diameter and others. This message automation tool covers solutions for both protocol simulation and protocol analysis. The application includes various test plans and test cases to support the testing of real-time entities. Along with automation capability, the application gives users the unlimited ability to edit messages and control scenarios (message sequences). 

# To configure MSRP traffic scanning:

1. Configure the VoIP profile: 

```txt
config voip profile  
edit msrp_test  
set feature-set flow  
config msrp  
set status enable  
set log-violations enable  
set max msg-size 10  
set max msg-size-action block  
end  
next  
end 
```

2. Configure the firewall policy: 

```txt
config firewall policy  
edit 1  
set name "vdom3"  
set srcintf "vlan843"  
set dstintf "vlan844"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set ssl-ssh-profile "certificate-inspection"  
set voip-profile "msrp_test"  
set logtraffic all  
next  
end 
```

3. Verify the log: 

```txt
execute log filter category 4  
# execute log display  
1 logs found.  
1 logs returned. 
```

```html
1: date=2021-06-10 time=17:21:19 eventtime=1623370879840284165 tz=-0700" logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="vdom3" severity="info" srcip=192.168.12.212 srccountry="Reserved" dstip=192.168.12.213 srcintf="vlan843" srcintfrole="lan" dstintf="vlan844" dstintfrole="lan" sessionid=27700 action="dropped" proto=6 service="MSRP" policyid=1 attack="MSRP.Max.Message.Size.Exceeded" srcport=20036 dstport=20036 direction="outgoing" attackid=1000000 profile="g-default" ref="http://www.fortinet.com/ids/VID1000000" incidentserialno=189792275 psrcport=0 pdstport=0 msg="msrp Decoder: MSR.P.Max.Message.Size.Exceeded, msg_size=270 exceeds config maximum=10" 
```

# 4. In MAPS, verify that the call was terminated:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/13b58f43b65dfd2b10b1cba5634f99fdea9e219f354ded06b1d5e88ba74fd67e.jpg)


In this second example, malicious files will be blocked. The client sends an EICAR test sample to the server in an MSRP message. Message Automation & Protocol Simulation (MAPSTM) is used, and a clientserver model was configured to use the software to send MSRP traffic from vlan843 (client) to vlan844 (server) with a plain text EICAR file containing a virus in the message field. The following text is used: 

X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE! $\$ 1+1$ 

# To configure MSRP traffic scanning:

# 1. Configure the VoIP profile:

```txt
config voip profile  
edit msrp_test  
set feature-set flow  
config msrp  
set status enable  
set log-violations enable  
set max msg-size 0  
set max msg-size-action pass  
end 
```

```txt
next end 
```

2. Configure the IPS profile: 

```txt
configips sensor edit"msrp" setextended-log enable configentries edit1 set rule 747029844 setstatus enable set action block next end next end 
```

3. Configure the firewall policy: 

```txt
config firewall policy edit 1 set name "vdom3" set srcintf "vlan843" set dstintf "vlan844" set action accept set srcaddr "all" set dstaddr "all" set schedule "always" set service "ALL" set utm-status enable set ssl-ssh-profile "certificate-inspection" set ips-sensor "msrp" set voip-profile "msrp_test" set logtraffic all next end 
```

4. Verify the log: 

```txt
execute log filter category 4 # execute log display 1 logs found. 1 logs returned. 1: date=2021-09-16 time=11:29:48 eventtime=1631816988947762597 tz=-0700" logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="vdom3" severity="info" srcip=192.168.12.212 srccountry="Reserved" dstip=192.168.12.213 srcintf="vlan843" srcintfrole="lan" dstintf="vlan844" dstintfrole="lan" sessionid=41344 action="dropped" proto=6 service="MSRP" policyid=1 attack="Eicar.Virus.Test.File" srcport=20069 dstport=20069 direction="outgoing" attackid=29844 profile="msrp" ref="http://www.fortinet.com/ids/VID29844" incidentserialno=123731970 psrcport=0 pdstport=0 msg="file_transfer: Eicar.Virus.Test.File," 
```

# ICAP

Internet Content Adaptation Protocol (ICAP) is an application layer protocol that is used to offload tasks from the firewall to separate, specialized servers. For more information see RFC 3507. 

ICAP profiles can only be applied to policies that use proxy-based inspection. If you enable ICAP in a policy, HTTP and HTTPS (if HTTPS inspection is supported) traffic that is intercepted by the policy is transferred to the ICAP server specified by the selected ICAP profile. Responses from the ICAP server are returned to the FortiGate, and then forwarded to their destination. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/2b39e794ef7821c06b9a0778118f58537669ac0cc8e342932d07563193649d64.jpg)


By default, ICAP is not visible in the GUI. See Feature visibility on page 3855 for instructions on making it visible. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/f492867112501cfa8568cb214ee59d647311490210d20506cdb5c65c6d7e5d5e.jpg)


ICAP filter profiles cannot be used in NGFW policy-based mode. See NGFW policy on page 1712 for more information. 

This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxyrelated features not supported on FortiGate 2 GB RAM models on page 111 for more information. 

# To configure ICAP:

1. Set up your ICAP server. 

2. On the FortiGate, add an ICAP server. 

3. Create an ICAP profile. 

4. Use the ICAP profile in a firewall policy that covers the traffic that needs to be offloaded to the ICAP server. 

The following topics provide information about ICAP: 

l ICAP configuration example on page 2409 

l ICAP response filtering on page 2411 

l Secure ICAP clients on page 2413 

l ICAP scanning with SCP and FTP on page 2415 

l Domain name in XFF with ICAP on page 2417 

l Selective forwarding to ICAP server on page 2422 

# TCP connection pool for connections to ICAP server

A TCP connection pool can maintain local-out TCP connections to the external ICAP server due to a backend update in FortiOS. TCP connections will not be terminated once data has been exchanged with the ICAP server, but instead are reused in the next ICAP session to maximize efficiency. 

For example, consider a scenario where an ICAP profile is used as a UTM profile in an explicit web proxy policy, and a client visits web servers through this proxy policy. 

Once the WAD is initialized, when a HTTP request is sent from the client to the server through the FortiGate with an ICAP profile applied to the matched proxy policy, a TCP connection is established between the FortiGate and the ICAP server to exchange data. 

When an ICAP session is finished, the TCP connection is kept in the WAD connection pool. When another ICAP session needs to be established, the WAD will check if there are any idle connections available in the connection pool. If an idle connection is available, then it will be reused; otherwise, a new TCP connection is established for the ICAP session. This process can be checked in the WAD debug log. 

# ICAP configuration example

In this example, the ICAP server performs proprietary content filtering on HTTP and HTTPS requests. If the content filter is unable to process a request, then the request is blocked. Streaming media is not considered by the filter, so it is allowed through and is not processed. 

# To configure the ICAP setup in the GUI:

# 1. Add the ICAP server:

a. Go to Security Profiles $>$ ICAP Servers and click Create New. 

b. In the Name field, enter a name for the ICAP server, such as content-filtration-server4. 

c. Select the IP Version. 

d. In the IP Address field, enter the IP address of the ICAP server. 

e. In the Port field, enter a new port number if required. The default value is 1344. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/7b94e420a4060c116a549b7788655c88177d4be57157b2e5ee0b40304fbd0a5d.jpg)


# f. Click OK.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/10678781199b5d3944935342c3972ff6225927ab80f632213f902ee62ca1406b.jpg)


The maximum number of concurrent connections to ICAP server can be configured in the CLI (set max-connections). The default setting is 100 connections. 

# 2. Create the ICAP profile:

a. Go to Security Profiles > ICAP and click Create New. 

b. In the Name field, enter a name for the ICAP profile, such as Prop-Content-Filtration. 

c. Enable Request Processing and set the following: 

l Server: select the ICAP server (content-filtration-server4). 

l Path: enter the path to the processing component on the server, such as /proprietary_ code/content-filter/. 

l On Failure: select Error to block the request. If the message cannot be processed, it will be blocked. 

d. Enable Response Processing and set the following: 

l Server: select the ICAP server (content-filtration-server4). 

l Path: enter the path to the processing component on the server, such as /proprietary_ code/content-filter/. 

l On Failure: select Error to block the request. If the message cannot be processed, it will be blocked. 

e. Enable Streaming Media Bypass to not offload streaming media to the ICAP server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/db75b215de50c024c266683a53f5c34c7ff7dea0f16174982e3ddf7fefca62d0.jpg)


f. Click OK. 

3. Add the ICAP profile to a policy: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

b. Set Inspection Mode to Proxy-based. 

c. Under Security Profiles, enable ICAP and select the ICAP server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/470cd0c170c6bcd71537e77a7b26e5d3e42e1af665da5723a3b0e65432c3f8f0.jpg)


d. Configure the other settings as needed. 

e. Click OK. 

# To configure the ICAP setup in the CLI:

1. Add the ICAP server: 

```txt
config icap server  
edit "content-filtration-server4"  
set ip-version 4  
set ip-address 172.16.100.55  
set port 1344  
set max-connections 200  
next  
end 
```

2. Create the ICAP profile: 

```tcl
config icap profile
edit "Prop-Content-Filtration"
set request enable
set response enable
set streaming-content-bypass enable
set request-server "content-filtration-server4"
set response-server "content-filtration-server4"
set request-failure error
set response-failure error
set request-path "/proprietary_code/content-filter/" 
```

3. Add the ICAP profile to a policy: 

```txt
config firewall policy edit 5 set name"icap_filter3" set srcintf "virtual-wan-link" set dstintf "virtual-wan-link" set srcaddr "FABRIC_DEVICE" set dstaddr "FABRIC_DEVICE" set dstaddr-negate enable set action accept set schedule"always" set service "ALL" set utm-status enable set inspection-mode proxy set ssl-ssh-profile "certificate-inspection" set icap-profile "Prop-Content-Filtration" set logtraffic disable set fsso disable set nat enable next end 
```

# ICAP response filtering

ICAP HTTP responses can be forwarded or bypassed based on the HTTP header value and status code. 

When configuring the ICAP profile, if response is enabled, the respmod-default-action option can be configured: 

l If respmod-default-action is set to forward, FortiGate will treat every HTTP response and send ICAP requests to the ICAP server. 

l If respmod-default-action is set to bypass, FortiGate will only send ICAP requests if the HTTP response matches the defined rules, and the rule's action is set to forward. 

When configuring a response rule: 

l The http-resp-status-code option is configured to specific HTTP response codes. If the HTTP response has any one of the configured values, then the rule takes effect. 

l Multiple header value matching groups can be configured. If the header value matches one of the groups, then the rule takes effect. 

l If both status codes and header values are specified in a rule, the response must match at least one of each. 

The UTM ICAP log category is used for logging actions when FortiGate encounters errors with the ICAP server, such as no service, unreachable, error response code, or timeout. If an error occurs, a traffic log and an associated UTM ICAP log will be created. 

# Example

The FortiGate acts as a gateway for the client PC and connects to a reachable ICAP server. The ICAP server can be in NAT, transparent, or proxy mode. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/a1205640a5120139e89db3dd48d7149e8b01f37cb19f112ae9d9f605cfec295d.jpg)


In this example, client request HTTP responses will be forwarded to the ICAP server from all hosts if they have an HTTP status code of 200, 301, or 302, and have content-type: image/jpeg in the their header. 


To configure an ICAP profile with HTTP response rules:


```tcl
config icap profile
edit "icap_profile2"
set request disable
set response enable
set streaming-content-bypass disable
set preview disable
set response-server "icap_server1"
set response-failure error
set response-path "
set methods delete get head options post put trace other
set response req-hdr disable
set resmod-default-action bypass
config resmod-forward-rules
edit "rule2"
set host "all"
set action forward
set http-resp-status-code 200 301 302
config header-group
edit 2
    set header-name "content-type"
    set header "image.jpeg"
next 
```

```txt
end next end next end 
```

# To view the logs if an error occurs:

1. View the traffic log: 

```txt
execute log filter category 0  
# execute log display  
1 logs found.  
1 logs returned. 
```

```html
1: date=2019-10-25 time=17:43:47 logid="000000013" type="traffic" subtype="forward" level="notice" vd="vdom1" eventtime=1572050627037314464 tz=-0700" srcip=10.1.100.145 srcport=47968 srcintf="port1" srcintfrole="undefined" dstip=172.16.200.46 dstport=80 dstintf="port2" dstintfrole="undefined" poluuid="a4d5324e-f6c3-51e9-ce2d-f360994fb547" sessionid=43549 proto=6 action="close" policyid=1 policytype="policy" service="HTTP" dstcountry="Reserved" srccountry="Reserved" trandisp="snat" transip=172.16.200.1 transport=47968 duration=1 sentbyte=485 rcvbyte=398 sentpkt=6 rcvpkt=5 appcat="unscanned" wanin=478 wanout=165 lanin=165 lanout=165 utmaction="block" counticap=1 crscore=5 craction=262144 crlevel="low" utmref=65532-0 
```

2. View the UTM ICAP log: 

```txt
execute log filter category 20  
# execute log display  
1 logs found.  
1 logs returned. 
```

```txt
1: date=2019-10-25 time=17:43:46 logid="2000060000" type="utm" subtype="icap"
eventtype="icap" level="warning" vd="vdom1" eventtime=1572050626010097145 tz=-0700"
msg="Request blocked due to ICAP server error" service="HTTP" srcip=10.1.100.145
dstip=172.16.200.46 srcport=47968 dstport=80 srcintf="port1" srcintfrole="undefined"
dstintf="port2" dstintfrole="undefined" policyid=1 sessionid=43549 proto=6 action="blocked"
profile="icap_profile1" url="/icap_test/" 
```

The logs show that the ICAP services stopped before the access. When the client tried to access HTTP and ICAP took effect, the FortiGate sent the ICAP request to the ICAP server and received an error. The client sees a 502 Bad Gateway message, and FortiGate writes the two logs. In the GUI, the logged traffic is displayed as Result: Deny: UTM Blocked. 

# Secure ICAP clients

A secure SSL connection from the FortiGate to the ICAP server can be configured as follows: 

```txt
config icap server edit <name> 
```

```txt
set secure {enable | disable} set ssl-cert <certificate> next end 
```

# To configure a secure ICAP client:

1. Configure the ICAP server: 

```txt
config icap server  
edit "icap_server1"  
set ip-version 4  
set ip-address 192.168.10.2  
set port 11344  
set max-connections 100  
set secure enable  
set ssl-cert "ACCVRAIZ1"  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/71ee1b181717658a5c5fc41cb679b2557e1c5ccb41f8d4843eb00f0c3d289be0.jpg)


Port 11344 is the standard port for secure ICAP. This must be configured manually if the secure connection is enabled. 

2. Configure the ICAP profile: 

```ruby
config icap profile
edit "icap_profile1"
set request enable
set response enable
set streaming-content-bypass enable
set request-server "icap_server1"
set response-server "icap_server1"
next
end 
```

3. Configure the firewall policy: 

```txt
config firewall policy  
edit 1  
set utm-status enable  
set inspection-mode proxy  
set ssl-ssh-profile "protocols"  
set icap-profile "icap_profile1"  
next  
end 
```

# ICAP scanning with SCP and FTP

A FortiGate can forward files transferred by SCP and FTP to an ICAP server for further scanning. Previously, only HTTP and HTTPS were supported for ICAP forwarding. 

# Example

The FortiGate used in this example is operating in transparent mode. The SSH client, 172.16.200.11, sends a file named today to the SSH server at 172.16.200.33 using SCP. Since SCP transfers are encrypted inside an SSH tunnel, for the FortiGate to scan the traffic, deep inspection must be enabled in the SSL SSH profile. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/566c81d93f3c414455a17ef6b2d38d32cadbdc21c9da221dbeaa27cb69fe4916.jpg)


# To configure ICAP scanning with SCP:

1. Configure the ICAP server settings: 

```txt
config icap server  
edit "icap_server1"  
set ip-address 172.16.200.44  
next  
end 
```

2. Configure the ICAP profile for SSH: 

```ruby
config icap profile
edit "icap_profile1"
set file-transfer ssh
set file-transfer-server "icap_server1"
set file-transfer-path "ssh_test"
next
end 
```

If the file transfer is over FTP, configure the profile as follows: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/2223224e383d1e1d9506c08e120a8251b9dca95ac02b765d950d557013b24ada.jpg)


```ruby
config icap profile
edit "icap_profile1"
set file-transfer ftp
set streaming-content-bypass enable
set file-transfer-server "icap_server1"
set file-transfer-path "ftp_test"
next
end 
```

3. Configure the SSL SSH profile: 

```txt
config firewall SSL-ssh-profile  
edit"protocols"  
config ssh  
set ports 22  
set status deep-inspection  
end  
next  
end 
```

4. Configure the firewall policy: 

```txt
config firewall policy edit 1 set name "ICAP" set srcintf "lan" set dstintf "mgmt" set action accept set srcaddr "all" set dstaddr "all" set schedule "always" set service "ALL" set utm-status enable set inspection-mode proxy set profile-protocol-options "protocol" set ssl-ssh-profile "protocols" set icap-profile "icap_profile1" next end 
```

# To test the configuration:

1. On a Linux client, copy a filed named today to the SSH server using SCP: 

```txt
scp today fosqa@172.16.200.33:/home/fosqa/ssh_depot/ 
```

2. Capture a sniffer trace between the FortiGate and ICAP server, then verify the output from the ICAP protocol session. 

a. The client request and the file to be inspected: 

Icap_client REQMOD:   
172.016.200.200.13185-172.016.200.044.01344: REQMOD icap://172.16.200.44:1344/ssh_test   
ICAP/1.0   
Host: 172.16.200.44:1344   
X-Client-IP: 172.16.200.11   
X-Server-IP: 172.16.200.33   
X-Authenticated-User: TG9jYww6Ly9hbm9ueW1vdXM=   
X-Authenticated-Groups: TG9jYww6Ly9sb2NhbGhvc3Qvbm8gYXV0aGVudGljYXRpb24=   
User-Agent: FortiOS v7.2.0   
Encapsulated: req-hdr $\coloneqq$ 0, req-body $= 116$ PUT /scp/today HTTP/1.1   
Host: 172.16.200.11 

```txt
Content-Type: application/occtet-stream  
Transfer-Encoding: chunked  
1d  
Tue Sep 20 04:01:50 UTC 2022 
```

Where: 

l X-Client-IP $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ the client sending the file 

l X-Server-IP $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ the server receiving the file 

l Tue Sep 20 04:01:50 UTC $2 0 2 2 =$ the content of the file, which is in clear text after the FortiGate performs deep inspection 

b. The ICAP server response that the file is cleared and allowed to pass without modifications: 

Icap-server reply:   
172.016.200.044.01344-172.016.200.200.13185:ICAP/1.0 200 OK   
ISTag:"GreasySpoon-1.0.7-b03"   
Host:0.0.0.0:1344   
Encapsulated: req-hdr $\coloneqq$ 0, req-body $= 136$ Connection:keep-alive   
PUT /scp/today HTTP/1.1   
Host:172.16.200.11   
Content-Type:application/occtet-stream   
Transfer-Encoding: chunked   
Content-Length:29   
1d   
Tue Sep 20 04:01:50 UTC 2022 

3. On a Linux client, copy the file from the server locally using SCP: 

```txt
scp fosqa@172.16.200.33:/home/fosqa/ssh_depot today2/ 
```

4. Similar outputs are observed. The ICAP client request indicates that the file is copied from the SSH server: 

```txt
PUT /scp today2 HTTP/1.1  
Host: 172.16.200.33 
```

# Domain name in XFF with ICAP

The FortiGate can forward additional domain-related information to the ICAP server. Once domain information is gathered from an external authentication server (such as LDAP or an FSSO collector agent), FortiOS incorporates this domain information in WinNT://DOMAIN/Username format and forwards it to the ICAP server. 

# Basic ICAP configuration

The ICAP server and profile are configured on the FortiGate. The ICAP profile's header settings uses the WinNT://$domain/$user variable for the user information provided by the remote authentication server. 

# To configure the ICAP settings:

1. Configure the ICAP server: 

```txt
config icap server  
edit "content-filtration-server4"  
set ip-address 10.1.100.41  
set max-connections 200  
next  
end 
```

2. Configure the ICAP profile: 

config icap profile
edit "Prop-Content-Filtration"
set request enable
set response enable
set streaming-content-bypass enable
set request-server "content-filtration-server4"
set response-server "content-filtration-server4"
set request-path "/proprietary_code/content-filter/" 
set response-path "/proprietary_code/content-filter/" 
set methods delete get head options post put trace other
config icap-headers
edit 1
set name "X-Authenticated-User"
set content "WinNT://\ $domain/\$ user"
next
end
next 

3. Configure the firewall policy: 

```tcl
config firewall policy  
edit 4  
set name "icap_filter3"  
set srcintf "port10"  
set dstintf "port9"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set inspection-mode proxy  
set ssl-ssh-profile "deep-inspection" 
```

```txt
seticap-profile"Prop-Content-Filtration" set logtraffic all set nat enable set groups "ldap group" "AD-group" next end 
```

# LDAP example

In this example, an AD LDAP server and remote user group are configured. When successful user authentication occurs, FortiOS retrieves all the user information (such as the domain name) from the UserPrincipalName attribute. A packet capture is used to compare the user and domain information before and after authentication in the ICAP REQMOD message. 

# To configure the LDAP authentication:

1. Configure the LDAP server: 

```csv
config user ldap
edit "AD-ldap"
set server "10.1.100.131"
set cnid "cn"
set dn "dc=fortinet-fsso,dc=com"
set type regular
set username "cn=Administrator,cn=users,dc=fortinet-fsso,dc=com"
set password*****
next
end 
```

2. Configure the LDAP user group: 

```txt
config user group
edit "ldap group"
set member "AD-ldap"
config match
edit 1
set server-name "AD-ldap"
set group-name "CN=group1,OU=Testing,DC=Fortinet-FSSO,DC=COM"
next
edit 2
set server-name "AD-ldap"
set group-name "CN=group2,OU=Testing,DC=Fortinet-FSSO,DC=COM"
next
end
next 
```

3. Start local traffic dump between the FortiGate and ICAP server before a user authenticates and save it in a PCAP file. 

4. Verify the PCAP file. The Fortinet-fsso.com domain appears in the ICAP REQMOD message. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/b02d8a264a6b967fbf1c40d641ef72ebb60e1fddeac4fe397e65013ea8995cbe.jpg)


5. Optionally, run the following command to verify WAD debugs: 

# diagnose wad debug enable category icap 

# FSSO example

In this example, a local FSSO agent and remote user group are configured. When successful user authentication occurs, FortiOS retrieves all the user information (such as the domain name). A packet capture is used to compare the user and domain information before and after authentication in the ICAP REQMOD message. 

# To configure the FSSO authentication:

1. Configure the FSSO agent: 

```txt
config user fsso edit "AD-fsso" set server "10.1.100.199" set password \*\*\*\*\*\*\*\* next end 
```

2. Configure the FSSO user group: 

```txt
config user group edit "AD-group" set group-type fsso-service set member "FORTINET-FSSO/GROUP1" "FORTINET-FSSO/GROUP2" next   
end 
```

3. Start local traffic dump between the FortiGate and ICAP server before a user authenticates and save it in a PCAP file. 

4. Verify the PCAP file. The fsso2022.com domain appears in the ICAP REQMOD message. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/df3a9b7671da8875406f987662d6bc4f9ba5b1dc06b7ed98b204cced1dae84cd.jpg)


5. Optionally, verify the FSSO log file and search for the get_dns_domain lines: 

```txt
06/20/2023 14:58:58 [1484] FortiGate connection accepted, auth OK.  
06/20/2023 14:58:58 [1484] FortiGate:FG4H1E5819900343-root connected on socket (2004).  
06/20/2023 14:58:58 [1484] send AUTH, len:26  
06/20/2023 14:58:58 [1484] ready to read from socket  
06/20/2023 14:58:58 [1484] Bytes received from FortiGate: 26  
06/20/2023 14:58:58 [1484] process AD_INFO  
06/20/2023 14:58:58 [1484] group filter received from FortiGate: len:26  
06/20/2023 14:58:58 [1484] packet seq:2  
06/20/2023 14:58:58 [1484] ad info flag:1  
06/20/2023 14:58:58 [1484] FGT sends empty group list  
06/20/2023 14:58:58 [1484] ready to read from socket  
06/20/2023 14:58:58 [1484] Bytes received from FortiGate: 36  
06/20/2023 14:58:58 [1484] packet seq:3  
06/20/2023 14:58:58 [1484] option:0000001 ref point:0000000  
06/20/2023 14:58:58 [1484] toFGT set to:1  
06/20/2023 14:58:58 [1484] get_dns_domain_name:177 enable_dns_domain_name:1, netbios_domain_name:FSSO2022  
06/20/2023 14:58:58 [1484] get_dns_domain_name:185 dns_domain_name:FSSO2022.com  
06/20/2023 14:58:58 [1484] send LOGON_INFO, len:187  
06/20/2023 14:58:58 [1484] send_to_FGT() called:sock:2004 sendbuf:198f4498 sendlen:187 
```

# Selective forwarding to ICAP server

The ICAP profile can allow the selective forwarding of only image files, such as JPEG, JPG, and PNG, to an ICAP  (Internet Content Adaptation Protocol) server for OCR  (optical character recognition) scanning. When enabled, FortiGate forwards only image files that are relevant for OCR scanning to the ICAP server. This selective forwarding applies only to image files in HTTP responses; it does not apply to image files in HTTP requests. By reducing processing time and optimizing resource usage, this feature enhances overall system efficiency. 

```txt
config icap profile edit <name> setocr-only{enable| disable} next end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>ocr-only {enable | disable}</td><td>Enable/disable only passing OCR scan requests of images files to ICAP server (default = disabled).When enabled, also enable response to allow FortiGate to forward images to the ICAP server.</td></tr><tr><td colspan="2">You cannot enable theocr-only and streaming-content-bypass options in an ICAP profile at the same time. Whenocr-only is enabled, the streaming-content-bypass option is removed from the CLI.Theocr-only feature applies only to HTTP. FTP and SCP are not supported. In addition, this feature applies only to HTTP downloads. HTTP uploads are not supported.</td></tr></table>

# Example

In this example, FortiGate acts as the ICAP client, and FortiProxy acts as the ICAP server. An ICAP profile is configured on FortiGate with ocr-only enabled. An ICAP server is configured on FortiProxy with the icapservice configured to use an image-analyzer ICAP profile. 

When a client HTTP response includes an image that is of interest to OCR, FortiGate forwards only the image file to the ICAP server for OCR  scanning, and the scan results determine whether the image is passed or blocked. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/726fc6641584e5b7d0591eef2cd2c889372ed88aa8a3e3edd7257b93e7589235.jpg)


When OCR scanning passes the image in the HTTP response, the image is displayed to the client, for example: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/c17b62b7639182c73e55ace869a213b02abd3f6d92162eea1c3fe374f837da0f.jpg)


When OCR scanning blocks the image in the HTTP response, an alert message is displayed instead of the image: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/dec59fba02e720a3d4b9df6c90954949f876cc8445d687c8329a19b614a509be.jpg)


The Site you access: 

http://172.16.200.33/icap_test/image.png, 

Contain OCR info in images 

Only configurations relevant to selective forwarding are described. 

# To enable selective forwarding on the ICAP client:

1. On FortiGate, enable ocr-only in the ICAP profile: 

In this example, ocr-only and response are enabled. Responses are enabled to allow FortiGate to forward images files to the ICAP server. 

```txt
config icap profile
edit "ocr"
set request enable
set response enable
set oc r-only enable
set request-server "icap_server1" 
```

```txt
set response-server "icap_server1" next end 
```

# To enable image scanning on the ICAP server:

1. On FortiProxy acting as an ICAP server, create an image-analyzer ICAP profile: In this example, an image-analyzer profile named default is created. 

```txt
config image-analyzer profile
edit "default"
set comment "Analyze image content"
set alcohol-status allow
set drugs-status allow
set extremism-status allow
set gambling-status allow
set gore-status allow
set porn-status allow
set swim_underwear-status allow
set weapons-status allow
set log-option all
set blocked.img-cache enable
set rating-err-action block
set optical-character-recognition enable
setOCR-activation-threshold 100
next
end 
```

2. On FortiProxy, configure the ICAP service to use the image-analyzer profile: The icap-service is configured to use the image-analyzer profile named default. 

```tcl
config icap local-server  
edit 1  
set interface "port1"  
set incoming-ip 10.211.255.147  
set srcaddr "all"  
config icap-service  
edit 1  
set name "profile"  
set dlp-profile "default"  
set image-analyzer-profile "default"  
next  
end  
next 
```

# Web application firewall

Web application firewall (WAF) profiles can detect and block known web application attacks. You can configure WAF profiles to use signatures and constraints to examine web traffic. You can also enforce an HTTP method policy, which controls the HTTP method that matches the specified pattern. 

You can customize the default profile, or you can create your own profile to apply access rules and HTTP protocol constraints to traffic. You can apply WAF profiles to firewall policies when the inspection mode is set to proxy-based. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/76fa097cbc2fab65b5dc0ed10529b4ea656fdeea9b8552ab0794d79c144c3c26.jpg)


WAF signatures are pre-loaded on the FortiGate and do not require a license to use. However, signatures are static and do not receive updates. For most updated WAF signatures, please use FortiWeb. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/84a76e3391664fe54324935209cb52ca739af01d23dd498c5feeda690c370df0.jpg)


Web application firewall profiles cannot be used in NGFW policy-based mode. See NGFW policy on page 1712 for more information. 

This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxyrelated features not supported on FortiGate 2 GB RAM models on page 111 for more information. 

The following topic provides information about WAF profiles: 

l Protecting a server running web applications on page 2425 

# Protecting a server running web applications

You can use a web application firewall profile to protect a server that is running a web application, such as webmail. 

Web application firewall profiles are created with a variety of options called signatures and constraints. Once these options are enabled, the action can be set to allow, monitor, or block. The severity can be set to high, medium, or low. 

In the following example, the default profile will be targeted to block SQL injection attempts and generic attacks. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/4d5913b12bf0d9a4b8d3d3bb4d6bae205bd7f67a85d1342d32e0779be0c0e38d.jpg)


The web application firewall feature is only available when the policy inspection mode is proxy-based. 

# To protect a server running web applications:

1. Enable the web application firewall: 

a. Go to System $>$ Feature Visibility. 

b. Under Security Features, enable Web Application Firewall. 

c. Click Apply. 

2. Edit the default web application firewall profile (Trojans and Known Exploits are blocked by default): 

a. Go to Security Profiles $>$ Web Application Firewall and edit the default profile signature. 

b. Select SQL Injection (Extended) and edit it so that it is enabled, the Action is set to Block, and the Severity is set to High. 

c. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/a342d150acfb92ba93a660b710151fb4833d0c140b5f0f7283011b49122af1e4.jpg)


d. Enable Generic Attacks (Extended) and edit it so that it is enabled, the Action is set to Block, and the Severity is set to High. 

e. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/5417e61237ca1c9eeacd14676bc23d67b842d0f4f28c5141d85808e538cc5d9f.jpg)


f. Click OK. 

3. Apply the profile to a security policy: 

a. Go to Policy & Objects $>$ Firewall Policy and edit the policy that allows access to the web server. 

b. For  Firewall / Network Options, select the appropriate Protocol Option. 

c. For  Security Profiles, enable Web Application Firewall and set it to use the default profile. 

d. Set the SSL Inspection to use the deep-inspection profile. 

e. Configure the other settings as needed. 

f. Click OK. 

4. Verify that the web application firewall blocks traffic: 

a. Use the following URL to simulate an attack on your web server and substitute the IP address of your server: http://<server 

$\tt T P >$ /index.php?username $^ { = 1 }$ '%20or%20'1'%20=%20'1&password=1'%20or%20'1'%20=%20'1 

An error message appears, stating that the web application firewall has blocked the traffic: 

# Web Application Firewall

The transfer has triggered a Web Application Firewall 

This transfer is blocked. 

# Using FortiWeb for protection

Another way of protecting web applications is to forward HTTP traffic to a FortiWeb for scanning and inspection. A typical use case is to use a one-arm topology with FortiWeb running in reverse proxy mode to scan traffic before accessing the webpage on the web servers. See Planning the network topology in the FortiWeb Administration Guide for more information. 

# Data loss prevention

The FortiGate data loss prevention (DLP) system prevents sensitive data from leaving or entering your network by scanning for various patterns while inspecting traffic passing through the FortiGate. Data that matches defined sensitive data patterns is blocked, logged, allowed, or quarantined when it passes through the FortiGate. 

The DLP system is configured based on the following components: 

<table><tr><td>Component</td><td>Description</td></tr><tr><td>Data type</td><td>Define the type of pattern that DLP is trying to match. For example, this can be a predefined type such as keyword, regex, hex, credit card, US social security number (SSN), or other patterns. You can also create custom data types.</td></tr><tr><td>Dictionary</td><td>A collection of data type entries. When selecting a data type such as keyword, regex or hex, define the pattern that you are looking for.</td></tr><tr><td>Label</td><td>The following types of labels are supported to help classify and protect sensitive information:
· Microsoft Information Protection (MIP)</td></tr><tr><td></td><td>· FortiData
MPIP labels can be defined locally by configuring the Globally Unique Identifier (GUID) or synchronized automatically from a Microsoft Purview account through the Azure SDN connector.
FortiData labels are defined by FortiData and used by FortiGate when the two products are integrated.</td></tr><tr><td>EDM template</td><td>An exact data match (EDM) template pairs the data from an external file, such as a data external feed file, with built-in FortiGate data types. The EDM template can link to a file on an external server to support dynamic updates, or the file can be uploaded to the EDM template.</td></tr><tr><td>Sensor</td><td>Define which dictionaries and/or EDM templates to check. Sensors can consist of dictionaries and EDM templates. You can match any dictionary or EDM template, all dictionaries and/or EDM templates, or a special logical combination of the dictionaries and/or EDM templates. Sensors can also count the number of matches to trigger the sensor.</td></tr><tr><td>File pattern</td><td>Define groups of file patterns based on predefined file types, or define your own pattern to match the file name.</td></tr><tr><td>DLP profile</td><td>Define rules for matching a sensor based on a file type or a message, and the type of protocol being used. It also allows you to choose the action to allow, log, block, or quarantine the address.</td></tr></table>

A DLP profile selects one or more sensors, and applies the sensor’s pattern matching against the file type or message that is passing through selected protocols. The profile can be applied to a firewall policy where the traffic will be inspected. 

In the backend, DLP uses Hyperscan to perform a one-parse algorithm for scanning multiple patterns. This allows DLP to scale up without any performance downgrade. 

The FortiGuard Data Loss Prevention service enables the identification, monitoring, and protection of an organization's data through data breaches, insider threats, and data exfiltration. It uses a customizable database of more than 500 predefined data patterns and policies to simplify and expedite DLP deployment and integration into existing environments (see FortiGuard DLP service on page 2445 for more information). 

# Protocol comparison between DLP inspection modes

The following table indicates which protocols can be inspected by DLP based on the specified inspection modes. 

<table><tr><td></td><td>HTTP</td><td>FTP</td><td>IMAP</td><td>POP3</td><td>SMTP</td><td>NNTP</td><td>MAPI</td><td>CIFS</td><td>SFTP/SCP</td></tr><tr><td>Proxy</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td></tr><tr><td>Flow</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>No</td><td>Yes</td><td>No</td></tr></table>

DLP can be configured in both the CLI and the GUI irrespective or firewall policy inspection mode. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/54f5043df31b2c9eb8ef5639a9baa7a44e739ca428075ad4d4ee1bbb628eb3f1.jpg)


When using DLP in flow-based inspection mode, only file scanning is supported. As a result, any DLP profile applied under a flow-based firewall policy must have its Match type set to File in the rule configuration under the DLP profile. 

To use DLP profiles in a flow-based firewall policy, set feature-set flow must be set from the CLI. See Configuring DLP from the CLI on page 2434 for more information. DLP profiles can only be added to a flow-based firewall policy from the CLI. 

# Archiving

DLP can archive some or all of the content that passes through the DLP system. There are two forms of DLP archiving. 

l Summary only: a summary of all the activity detected by the profile is recorded. For example, when an email message is detected, the sender, recipient, message subject, and total size are recorded. When a user accesses a web browser, every URL that they visit is recorded. 

l Full: detailed records of all the activity detected by the profile is recorded. For example, when an email message is detected, the message itself, including any attachments, is recorded. When a user accesses a web browser, every page that they visit is archived. 

You can configure the type of archiving per protocol. 

# Logging and blocking files by file name

Sometimes, file names are not accurately recorded in DLP logs, even though the files are blocked correctly based on the DLP profile. This is particularly apparent on cloud-based services, such as Google Drive or SharePoint. 

For HTTP file uploads, some cloud services use proprietary encodings and APIs to transfer files and exchange metadata, instead of standard HTTP mechanisms, requiring custom handling of the proprietary API. If a cloud service changes the API without notice, the custom handling becomes outdated and file names might not be logged properly. Due to this, special consideration must be taken when using DLP to block files by file pattern. To block a specific file type, it is better to block by file type, and not by file name pattern. 

The following topics provide information about DLP: 

l DLP techniques on page 2430 

l Basic DLP settings on page 2431 

l Advanced DLP configurations on page 2437 

l DLP fingerprinting on page 2440 

l FortiGuard DLP service on page 2445 

l Sensitivity labels on page 2449 

l Exact data matching on page 2457 

l DLP examples on page 2465 

# DLP techniques

The security of sensitive data is a top priority for organizations. A range of techniques and tools are used to maintain the confidentiality and accessibility of data. 

The following table describes some of the industry standard techniques that are used for data loss protection, and if they can be configured in the GUI or CLI. 

<table><tr><td>Technique</td><td>Description</td><td>GUI</td><td>CLI</td></tr><tr><td>Indexed Document Matching (IDM)</td><td>IDM creates unique fingerprints for your organization's crucial documents that hold sensitive information. This process involves analyzing the content of these documents and generating a checksum for each one.See DLP fingerprinting on page 2440 for more information.</td><td></td><td>✓</td></tr><tr><td>Exact Data Matching (EDM)</td><td>EDM identifies particular data values within an indexed data source that require safeguarding.See Exact data matching on page 2457 for more information.</td><td>✓</td><td>✓</td></tr><tr><td>Described Content Matching (DCM)</td><td>DCM scans through data to identify the presence of specific patterns using regular expressions (Regex).See Built-in DLP data type on page 2437 for more information.</td><td>✓</td><td>✓</td></tr><tr><td>Optical Character Recognition (OCR)</td><td>OCR scans and analyzes the content embedded within images for sensitive information, extending data protection to image-based content.</td><td></td><td></td></tr><tr><td>Predefined data patterns</td><td>Default DLP patterns that classify private and confidential data that should be regulated in accordance with regulatory compliance requirements.See Built-in DLP data type on page 2437 for more information.</td><td>✓</td><td>✓</td></tr><tr><td>Custom data classification tags (data pattern)</td><td>FortiGate allows you to create patterns for your custom data type.See Custom DLP data type on page 2438 for more information.</td><td>✓</td><td>✓</td></tr><tr><td>True file type filtering</td><td>Identify a file by the data type in its meta data.See DLP file pattern on page 2439 for more information.</td><td>✓</td><td>✓</td></tr><tr><td>File size filtering</td><td>Identify a file based on its size.See Block HTTPS downloads of EXE files and log HTTPS downloads of files larger than 500 KB on page 2473 for an example.</td><td></td><td>✓</td></tr><tr><td>Microsoft Purview sensitivity labels</td><td>Sensitivity labels provide a mechanism to categorize and safeguard your data. They function as identifiers and highlight the significance of the data that they are attached to.See Sensitivity labels on page 2449 for more information.</td><td>✓</td><td>✓</td></tr><tr><td>FortiData labels</td><td>A Fortinet product that discovers, classifies, and labels files with sensitive data in your file storage system. Integration of FortiData with FortiGate lets you use FortiData labels for DLP processing in FortiGate policies. 
See FortiData labels on page 2488 for more information.</td><td></td><td>✓</td></tr><tr><td>FortiGuard DLP service</td><td>A database of predefined DLP patterns, such as data types, dictionaries, and sensors, that are dynamically managed by FortiGuard. A valid DLP license is required. 
See FortiGuard DLP service on page 2445 for more information.</td><td>✓</td><td>✓</td></tr></table>

# Basic DLP settings

DLP settings can be configured for data types, dictionaries, EDM templates, sensors, file patterns, and profiles. DLP can be configured in both the CLI and the GUI irrespective of firewall policy inspection mode. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/efef49b53d11ffe76aaa51a06cc04e3bd3a73d7e3c35dec9f334703967fafb48.jpg)


When using DLP in flow-based inspection mode, only file scanning is supported. As a result, any DLP profile applied under a flow-based firewall policy must have its Match type set to File in the rule configuration under the DLP profile. 

To use DLP profiles in a flow-based firewall policy, set feature-set flow must be set from the CLI. See Configuring DLP from the CLI on page 2434 for more information. DLP profiles can only be added to a flow-based firewall policy from the CLI. 

On the Security Profiles $>$ Data Loss Prevention page, there are Profile, Sensor, Dictionary, and EDM Template tabs to configure those DLP settings. DLP profiles can be added to proxy-based firewall policies and proxy policies from the GUI. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/529a6883c95a1610b5da9c11dd4fc8e6d7d84659c1f8378aa6be6828423d2ba3.jpg)


If Data Loss Prevention is not visible in the tree menu, go to System $>$ Feature Visibility and enable it. 

This section breaks down the DLP configuration into a sequence of steps: 

1. Configure the DLP dictionary, DLP labels, and/or EDM template: 

l A DLP dictionary is a collection of data type entries. See Built-in DLP data type on page 2437 for more information. 

l A DLP label is used to configure MPIP labels, which help classify and protect sensitive information. 

l An EDM template pairs the data from an external file, such as a data external feed file, with built-in data types. 

2. Configure the DLP sensor: 

l A DLP sensor defines which dictionary and/or EDM template to check. It counts the number of matches to trigger the sensor. 

3. Configure the DLP profile: 

l A DLP profile allows for filtering by size and file type. See DLP file pattern on page 2439 for custom file type. 

4. Add the DLP profile to a firewall policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/dafd1c91b365cd8a595df65f9ab426fa5ef680c2039ee791cd87f062a23bfc53.jpg)


All the steps mentioned above should be configured in the exact order given for ease of configuration. 

# Configuring DLP from the GUI

Use the following steps to configure DLP from the GUI. 

# To configure a DLP dictionary:

1. Go to Security Profiles $>$ Data Loss Prevention. 

2. Select the Dictionary tab and click Create New. 

3. Enter a name. 

4. In the Dictionary Entries section, click Create New. 

5. Set the Type and click OK. 

6. Click OK to save the dictionary. 

# To configure an EDM template:

1. Go to Security Profiles $>$ Data Loss Prevention. 

2. Select the EDM Template tab and click Create New. 

3. Enter a name. 

4. In the Resource settings section, select one of the following: 

<table><tr><td>File upload</td><td>Select to upload an external file of data to use with built-in data types. The external file can be in text (TXT) or comma-separated value (CSV) format.</td></tr><tr><td>External feed</td><td>Select to provide the URL to a file of data on an external server to use with built-in data types. The external file must be in comma-separated value (CSV) format. FortiGate will periodically fetch entries from the external file using HTTPS.</td></tr><tr><td>External feed URL</td><td>Specify the URL to the data file in CSV format on the external server.</td></tr><tr><td>HTTP basic authentication</td><td>Enable to use basic HTTP authentication when accessing the file on the external server. Specify the username and password for the external server.</td></tr><tr><td>Refresh rate</td><td>Specify the time interval to refresh the external resource (minutes).</td></tr></table>

5. Set the Match criteria section: 

Each column in the external file represents data for a built-in data type. The patterns in the data file must be valid for the data type. If the patterns are invalid, FortiGate cannot use them, and no warning is 


displayed.


<table><tr><td>+All of these fields</td><td>Click to pair each column in the external data file with a built-in data type.
All of the specified data in this section must match for FortiGate to take an action.</td></tr><tr><td>Column index</td><td>Specify the column number in the external file that contains the data.</td></tr><tr><td>Data type</td><td>Indicate which built-in data type pairs with the column index. Choose from:
• credit-card
• edm-keyword
• mip-label
• ssn-us</td></tr><tr><td>+Any of these fields</td><td>Click to pair the column in the external data file with a built-in data type, and to specify how many of these pairs must match for FortiGate to take an action.</td></tr><tr><td>Minimum number of fields matched</td><td>Specify how many of the fields in the Any of these fields section must match for FortiGate to take an action.</td></tr><tr><td>Column index</td><td>Specify the column number in the external file that contains the data.</td></tr><tr><td>Data type</td><td>Indicate which built-in data type pairs with the column index. Choose from:
• credit-card
• edm-keyword
• mip-label
• ssn-us
• fg-edm-can-natl_id-sin</td></tr><tr><td></td><td>The data type fg-edm-can-natl_id-sin, which represents the Canadian Social Insurance Number (SIN), is dynamically managed by FortiGuard. It is available for use as one of the data types in EDM templates, provided the user has a valid FortiGuard DLP service license.</td></tr></table>

6. Click OK to save the EDM template. 

# To configure a DLP sensor:

1. Go to Security Profiles $>$ Data Loss Prevention. 

2. Select the Sensor tab and click Create New. 

3. Enter a name. 

4. In the Sensors Entries section, click Add. The Select Entries pane is displayed. 

5. Select the management method from the dropdown menu. 

6. From the list, select the dictionary or EDM template. 

7. Click Apply. 

8. Click OK to save the sensor. 

# To configure a DLP profile:

1. Go to Security Profiles $>$ Data Loss Prevention. 

2. Select the Profile tab and click Create New. 

3. Enter a name. 

4. In the Rules table, click Create New. 

5. Configure the following settings: 

<table><tr><td>Name</td><td>Filter name.</td></tr><tr><td>Type</td><td>Specify what type of data source to use: 
• Sensor: Use DLP sensors, such as dictionaries or EDM templates to match content. 
• Label: Use DLP label to match content.</td></tr><tr><td>Sensors</td><td>Select one or more DLP sensors when Type is set to Sensor.</td></tr><tr><td>DLP label</td><td>Select one of the DLP label from the drop-down list when Type is set to Label.</td></tr><tr><td>Severity</td><td>Select the severity or threat level that matches this filter.</td></tr><tr><td>Action</td><td>Action to take with content that this DLP profile matches.</td></tr><tr><td>Match type</td><td>Select whether to check the content of messages (an email message) or files (downloaded files or email attachments).</td></tr><tr><td>File type</td><td>Select the number of a DLP file pattern table to match.</td></tr><tr><td>Protocol</td><td>Check messages or files over one or more of these protocols.</td></tr></table>

6. Click OK. 

7. Click OK to save the profile. 

# To add the DLP profile to a firewall policy:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Click Create New. 

3. Set the Inspection Mode to Proxy-based. 

4. In the Security Profiles section, enable DLP Profile and select the desired profile. 

5. Configure the other settings as needed. 

6. Click OK. 

# Configuring DLP from the CLI

Use the following steps to configure DLP from the CLI. 

# To configure a DLP dictionary:

```tcl
config dlp dictionary  
edit <name>  
config entries  
edit 1  
set type {credit-card | hex | keyword | regex | ssn-us}  
set pattern <string>  
set repeat {enable | disable}  
set status {enable | disable}  
next  
end  
next 
```

# To configure a DLP label:

```txt
config dlp label  
edit <name>  
    set type mpgip  
    set mpgip-type {remote | local}  
    set connector <string>  
    config entries  
        edit <id>  
            set guid <string>  
            set mpgip-label-name <string>  
        next  
    end  
    next  
end 
```

guid is only configurable when mpip-type is set to local. mpip-label-name is only configurable when mpiptype is set to remote. 

For the remote MPIP label, the Azure SDN connector needs to be configured with Microsoft 365 enabled. See Azure SDN connector using service principal on page 4277 for more information. 

# To configure an EDM template:

When configuring an EDM template from the CLI, you must link to a data file in CSV format on an external server; you cannot upload the data file to FortiGate. 

1. Add the URL for the data external feed file to FortiGate. 

```txt
config system external-resource  
edit <name>  
    set type data  
    set resource <URL to resource file on external server>  
    end  
    next  
end 
```

2. Configure the EDM template. 

```txt
config dlp exact-data-match  
edit <name>  
    set optional <number of optional columns that must match>  
    set data <name of external resource file>  
    config columns  
        edit <column index number>  
        set type {credit-card | edm-keyword | mip-label | ssn-us | fg-edm-can-natl_id-sin}  
    next  
    end  
    next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/8caeedf3b57751af02b3b7abafa4f8b007f25831d592b0a042fcb9e3616638dd.jpg)


The data type fg-edm-can-natl_id-sin, which represents the Canadian Social Insurance Number (SIN), is dynamically managed by FortiGuard. It is available for use as one of the data types in EDM templates, provided the user has a valid FortiGuard DLP service license. 

# To configure a DLP sensor:

```tcl
config dlp sensor  
edit <name>  
set match-type {match-all | match-any | match-eval}  
set eval <string>  
config entries  
edit <id>  
set dictionary <dlp dictionary or EDM template>  
set count <integer>  
set status {enable | disable}  
next  
end  
next 
```

See Evaluation by logical relationship on page 2440 for more information about match-eval. 

# To configure a DLP profile:

```tcl
config dlp profile  
edit <name>  
set feature-set {flow | proxy}  
config rule  
edit <id>  
set proto <protocol> <protocol> ...  
set sensor <dlp_sensor>  
set action {allow | log-only | block | quarantine-ip}  
next  
end  
next 
```

# To add the DLP profile to a firewall policy:

```txt
config firewall policy edit <id> set srcintf <interface> set dstintf <interface> set action accept set srcaddr <address> set dstaddr <address> set schedule "always" set service "ALL" set utm-status enable set inspection-mode proxy set dlp-profile <string> next end 
```

See DLP examples on page 2465 for sample configurations. 

# Advanced DLP configurations

The following topic provides information on advanced DLP configurations. 

# Built-in DLP data type

Built-in DLP data type includes predefined data types to match for keyword, regex, hex, mip label, credit card, and social security number (SSN). See Predefined data patterns on page 2430 for more information. The built-in DLP data type regex employs DCM to detect patterns. See Described Content Matching (DCM) on page 2430 for more information. 

```txt
config dlp data-type
edit "keyword"
set pattern "built-in"
next
edit "regex"
set pattern "built-in"
next
edit "hex"
set pattern "built-in"
next
edit "mip-label"
set pattern^[[:xdigit:]]{8}-[[:xdigit:]]{4}-[[:xdigit:]]{4}-[[:xdigit:]]{4}-[[:xdigit:]]
\{12\}\\"
set transform "built-in"
next
edit "credit-card"
set pattern "\\b([2-6]{1}\\\d{3})[-]?(\\\d{4})[-]?(\\\d{2})[-]?(\\\d{2})[-]?(\\\d{2,4})\\\b"
set verify "built-in"
set look-back 20 
```

```batch
set transform "\\\b\1[-]?\\2[-]?\\3[-]?\\4[-]?\\5\\\b"  
next  
edit "ssn-us"  
set pattern "\\b(\d{3})-(\d{2})-(\d{4})\\\b"  
set verify "(?<!-\b(?!666|000|9\\\d{2})\\\d{3}-(?!00)\\\d{2}-(?!0{4})\\\d{4}\\\b(?!-)"  
set look-back 12  
set transform "\\b\1-\\\2-\\\3\\\b"  
next  
end 
```

# Custom DLP data type

Custom data types can be added. See Custom data classification tags (data pattern) on page 2430 for more information. 

Custom DLP data type allows for both the proximity keyword check and data validation check within the same data type. The data type simultaneously supports two verification checks and one proximity match check to significantly lower the occurrence of false positives, enhancing the precision and dependability of the search. 


To configure a custom DLP data type used by DLP scans:


```txt
config dlp data-type  
edit <name>  
    set verify <string>  
    set verify2 <string>  
    set look-ahead <integer>  
    set look-back <integer>  
    set match-around <string>  
    set match-ahead <integer>  
    set match-back <integer>  
    set pattern <string>  
next  
end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>&lt;name&gt;</td><td>The name of the table containing the data type.</td></tr><tr><td>pattern &lt;string&gt;</td><td>Specify the regular expression pattern string without look around</td></tr><tr><td>verify &lt;string&gt;</td><td>Specify the regular expression pattern string used to verify the data type.</td></tr><tr><td>verify2 &lt;string&gt;</td><td>Specify the extra regular expression pattern string used to verify the data type.</td></tr><tr><td>look-ahead &lt;integer&gt;</td><td>Specify the number of character to obtain in advance for verification (1 - 255, default = 1).</td></tr><tr><td>look-back &lt;integer&gt;</td><td>Specify the number of characters required to save for verification (1 - 255, default = 1).</td></tr><tr><td>match-around &lt;string&gt;</td><td>Dictionary to check whether it has a match around (only support match-any and basic types, no repeat supported).</td></tr><tr><td>match-back &lt;integer&gt;</td><td>Specify the number of characters in front for match-around (1 - 4096, default = 1).</td></tr><tr><td>match-ahead &lt;integer&gt;</td><td>Specify the number of characters behind for match-around (1 - 4096, default = 1).</td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">The set pattern command can be used to define a regular expression for use with Hyperscan. However, Hyperscan does not fully support Perl Compatible Regular Expressions (PCRE), such as look-ahead and look-behind. To use advanced features supported by PCRE, you can use the set verify or set verify2 commands.</td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">To use "?" in a regex pattern, see CLI basics on page 73. This method only supports direct console connection and SSH. It does not support the CLI console in the GUI.</td></tr></table>

See Proximity search on page 2480 for a sample configuration. 

# DLP file pattern

A DLP file pattern can block, allow, log, or quarantine a file based on the specified file type in the file filter list (see Supported file types on page 2353). It employs True file type filtering to identify a file. See True file type filtering on page 2430 for more information. 

# To configure a DLP file pattern:

```txt
config dlp filepattern edit id> set name <name> config entries edit <file name pattern> set filter-type {type | pattern} set file-type <file_type> next end next end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>filter-type {type | pattern}</td><td>Filter by file name pattern or by file type.</td></tr><tr><td>file-type &lt;file_type&gt;</td><td>Select a file type. This option is only available when filter-type is set to type.</td></tr></table>

See config dlp filepattern in the CLI Reference guide for a comprehensive list of commands. 

# Evaluation by logical relationship

Evaluation by logical relationship is a powerful tool used to combine multiple dictionary entries to define an accurate DLP sensor using logical expression. 

Syntax examples: 

1. set eval $" { \sf d i c t } ( 1 ) = = 2 "$ 

Match DLP sensor only when dictionary one match count is two. 

2. set eval $" ( \mathrm { d i c t } ( 1 ) ~ + ~ \mathrm { d i c t } ( 2 ) { } ) ~ = = ~ 3 "$ 

Match DLP sensor only when dictionary one and dictionary two combined match count is three. 

3. set eval ${ }" \left( { \sf d i c t } ( 1 ) \ = \ 2 \right) ^ { }$ ) && (dict(2) == 1)" 

Match DLP sensor only when dictionary one match count is equal to two and dictionary two match count is equal to one. 

4. set eval "(dict(1) == 2) || (dict(2) == 1)" 

Match DLP sensor only when dictionary one match count is equal to two or dictionary two match count is equal to one. 

5. set eval "dict(1) > dict(2)" 

Match DLP sensor only when dictionary one match count is greater than dictionary two match count. 

See Block HTTPS upload traffic that includes Visa or Mastercard information using evaluation through logical expression on page 2475. 

# DLP fingerprinting

DLP fingerprinting employs Indexed Document Matching (IDM) to detect sensitive data. See Indexed Document Matching (IDM) on page 2430 for more information. The file that the DLP profile filters is uploaded and the FortiGate generates and stores a checksum fingerprint. The FortiGate generates a fingerprint for all the files that are detected in network traffic, and compares all the checksums stored in its database. If a match is found, the configured action is taken. Any type of file can be detected by DLP fingerprinting, and fingerprints can be saved for each revision of a file as it is updated. 

Using fingerprinting requires: 

1. Creating a DLP fingerprint database by allowing the FortiGate to access a file server containing files from which to create fingerprints. 

2. Adding fingerprinting filters to DLP profiles. 

3. Adding the profiles to firewall policies that accept traffic that the fingerprinting will be applied on. 

See Fingerprinting example on page 2442 for a sample configuration. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/aca7d66b95946302ba3d14c83eff7274b15841c7fcc16aa0b8ca6acfd62f9f57.jpg)


The document fingerprint feature requires a FortiGate that has internal storage. 

# To configure a DLP fingerprint document:

```txt
config dlp fp-doc-source edit <name> set server <string> set username <string> set password <password> set file-path <string> set sensitivity <Critical | Private | Warning> next end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>server &lt;string&gt;</td><td>Enter the IPv4 or IPv6 address of the file server.</td></tr><tr><td>username &lt;string&gt;</td><td>Enter the user name required to log into the file server.</td></tr><tr><td>password &lt;password&gt;</td><td>Enter the password required to log into the file server.</td></tr><tr><td>file-path &lt;string&gt;</td><td>Enter the path on the server to the fingerprint files.</td></tr><tr><td>sensitivity &lt;Critical | Private | Warning&gt;</td><td>Set the sensitivity or threat level for matches with this fingerprint database.</td></tr></table>

See config dlp fp-doc-source in the FortiOS CLI Reference for a comprehensive list of commands and supported FortiGate models. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/6345920922837e625002b2e9bc9da59789d3e646aa4ae7e92e5f3bbaaf99c08d.jpg)


A file server is required for the user to upload files. Each uploaded file will have a fingerprint generated by FortiGate, and will be stored locally as a checksum. Currently, only servers that are using the Samba (SMB) protocol are compatible. 

# To configure a DLP fingerprint profile:

```txt
config dlp profile edit <name> set feature-set proxy config rule edit <id> set proto {smtp | pop3 | imap | http-get | http-post | ftp | nntp | mapi | ssh | cifs} set filter-by fingerprint set sensitivity {Critical | Private | Warning} set match-percentage <integer> set action {allow | log-only | block | quarantine-ip} next end next end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>proto {smtp | pop3 | imap | http-get | http-post | ftp | nntp | mapi | ssh | cifs}</td><td>Set the protocol to inspect.</td></tr><tr><td>filter-by fingerprint</td><td>Set to match against a fingerprint sensitivity.</td></tr><tr><td>sensitivity {Critical | Private | Warning}</td><td>Set the DLP file pattern sensitivity to match.</td></tr><tr><td>match-percentage &lt;integer&gt;</td><td>Set the percentage of the checksum required to match before the profile is triggered.</td></tr><tr><td>action {allow | log-only | block | quarantine-ip}</td><td>Set the action to take with content that matches the DLP profile.</td></tr></table>

# Fingerprinting example

This configuration will block HTTPS download traffic that matches the checksums that are stored in the FortiGate fingerprint database. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/1d44fd2ce38a319c5408a7c2db103dedadfa6edddeda6cf34c3c5be45b94c8b8.jpg)


When utilizing commonly-used SSL-encrypted protocols, such as HTTPS, SMTPS, POP3S, IMAPS, and FTPS, SSL inspection must be set to Deep Inspection. See Deep inspection on page 2523 for more information. 

The client machine must also have the corresponding deep inspection Certificate Authority (CA) certificate installed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/1fdee3025887e583e1a6a02a2ee6b9fdbfb76e35074d72e91c0e1366771a0799.jpg)


In this example, a text document with sensitive data is being downloaded by the client using the HTTP GET method. The term Protected Server refers to the Samba file server that stores the fingerprint files. It is assumed that you already have a configured Samba file server. 

The FortiGate intercepts the traffic using deep inspection and blocks the traffic as it matches the DLP profile configured on this FortiGate. See Sample log on page 2444 for a log sample. 

# To block network traffic that matches the checksums stored in the FortiGate fingerprint database:

1. Configure the DLP fingerprint database: 

```txt
config dlp fp-doc-source  
edit "test"  
set server "172.16.200.55"  
set username "kiki"  
set password *** 
```

```batch
set file-path "/sambashare/upload/" set sensitivity "Critical" next end 
```

This step can only be configured in the CLI. 

2. Configure the DLP profile: 

```tcl
config dlp profile  
edit "fingerprint"  
set feature-set proxy  
config rule  
edit 1  
set proto http-get  
set filter-by fingerprint  
set sensitivity "Critical"  
set action block  
next  
end  
next 
```

DLP profiles that filter by fingerprint can only be configured in the CLI. 

3. Add the DLP profile to a firewall policy: 

```txt
config firewall policy  
edit 1  
set srcintf "port2"  
set dstintf "port1"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set inspection-mode proxy  
set ssl-ssh-profile "deep-inspection"  
set dlp-profile "fingerprint"  
set nat enable  
next  
end 
```

This can also be configured in the GUI. See To add the DLP profile to a firewall policy. 

# To verify the results:

1. Verify that the DLP fingerprint database is present on the FortiGate: 

```txt
# diagnose test application dlpfingerprint 3 File DB: id, filename, vdom, archive, deleted, scanTime, docSourceSrvr, 
```

```txt
sensitivity, chunkCnt, reviseCnt, 1, /sambashrc/upload/testdlp, root, 0, 0, 1706727347, test, 2, 1, 0, 2, /sambashrc/upload/testdlp.txt, root, 0, 0, 1706728230, test, 2, 1, 0, 
```

2. Verify HTTP GET traffic that matches the checksums stored in the FortiGate fingerprint database is being blocked: 

A download attempt of a text file from a Windows device was made using Chrome browser. This text file is located on the protected server and its fingerprint is saved in the FortiGate fingerprint database. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/d2e8531650d323a2c71f2988fc89b36fc12951c476b02fc8cea4632c5dfbd385.jpg)


# Attention

The transfer attempt has been blocked because it appears to match a data loss prevention profile 

The download was unsuccessful, leading to the creation of a sample log. See Sample log on page 2444. 

# Sample log

# To view the sample log:

1. Go to Log & Report $>$ Security Events and select AntiVirus. 

2. View the log details in the GUI, or download the log file: 

```txt
1: date=2024-02-01 time=08:47:25 eventtime=1706734045777192462 tz="+1200" logid="0954024576"
type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="root" ruleid=1
dlpextra="Critical" FILTERtype="fingerprint" filtercat="file" severity="medium" policyid=1
poluuid="f4fe48a4-938c-51ee-8856-3e84e3b24af4" policytype="policy" sessionid=308873
epoch=813849496 eventid=0 srcip=13.13.13.13 srcport=51058 srccountry="United States"
srcintf="port2" srcintfrole="undefined" srcuuid="d2f06fda-15e7-51ee-0d22-faaf5170dad2"
dstip=172.16.200.55 dstport=443 dstcountry="Reserved" dstintf="port1" dstintfrole="undefined"
dstuuid="d2f06fda-15e7-51ee-0d22-faaf5170dad2" proto=6 service="HTTPS" filetype="unknown"
direction="incoming" action="block" hostname="172.16.200.55"
url="https://172.16.200.55/testdlp.txt" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64)
AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36 Edg/121.0.0.0"
httpmethod="GET" filename="testdlp.txt" filesize=20 profile="fingerprint" 
```

# FortiGuard DLP service

The FortiGuard DLP service offers a database of predefined DLP patterns such as data types, dictionaries, and sensors. Example include: 

l Drivers licenses for various countries, various states in the USA, and various provinces in Canada 

l Tax numbers for various countries 

l Credit card numbers 

l Bank statements 

When enabled, the DLP database (DLDB) is downloaded to the FortiGate and its predefined patterns can be configured in DLP profiles. 

# To configure DLP database updates:

```txt
config system fortiguard set update-d1db {enable | disable} end 
```

# To verify the database signature status:

```txt
diagnose autoupdate versions   
DLP Signature   
Version: 1.00010 signed   
Contract Expiry Date: n/a   
Last Updated using manual update on Fri Jan 27 15:25:00 2023   
Last Update Attempt: Mon Jan 30 15:18:39 2023   
Result: No Updates 
```

# Example

In this example, the administrator wants to look for data leakage of Canadian social insurance number (SIN) information and block this traffic. A DLP profile is created that uses the predefined dictionary, fg-can-natl_ id-sin-dict, to check for Canadian Social Insurance Numbers (SINs). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/a188fe4fd8f94c9cff69e97ab8894693eb91cd69cdcf5c231482ef488e28a065.jpg)


To verify that the Canadian SIN data type is added to the list of predefined data types: 

```txt
show dlp data-type   
config dlp data-type edit "fg-can-natl_id-proximity" set pattern "fortiguard dlp signature" next   
end 
```

# To configure the DLP profile in the GUI:

1. Configure the DLP sensor using the predefined dictionary from FortiGuard: 

a. Go to Security Profiles $>$ Data Loss Prevention, select the Sensor tab, and click Create New. 

b. Enter a name (sin). 

c. In the Sensor Entries section, click Add. The Select Entries pane is displayed. 

d. Select Managed by FortiGuard from the dropdown menu. 

e. Select fg-can-natl_id-sin-dict and click Apply. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/48126bffdf92025ca6df4fe8845483e6e2fa33d429dd045ed2cfcd2aacd92ea1.jpg)


f. Click OK to save the sensor. 

2. Configure the DLP profile: 

a. Go to Security Profiles $>$ Data Loss Prevention, select the Profile tab, and click Create New. 

b. Enter a name (test). 

c. In the Rules section, click Create New. 

d. Configure the following settings: 

<table><tr><td>Name</td><td>test</td></tr><tr><td>Sensors</td><td>sin</td></tr><tr><td>Severity</td><td>Medium</td></tr><tr><td>Action</td><td>Block</td></tr><tr><td>Type</td><td>File</td></tr><tr><td>File type</td><td>all executables</td></tr><tr><td>Protocol</td><td>SMTP, POP3, IMAP, HTTP-GET, HTTP-POST, FTP</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/d46d7166accdc02f8cb7a86bf7083d191431ec53374c88c6b1b82de8110a2046.jpg)


e. Click OK. 

f. Click OK to save the profile. 

# To configure the DLP profile in the CLI:

1. Configure the DLP sensor using the predefined dictionary from FortiGuard: 

```tcl
config dlp sensor  
edit "sin"  
config entries  
edit 1  
set dictionary "fg-can-natl_id-sin-dict"  
next  
end  
next 
```

2. Configure the DLP profile: 

```txt
config dlp profile
edit "test"
set feature-set proxy
config rule
edit 1
    set name "test"
    set proto smtp pop3 imag http-get http-post ftp
    set filter-by sensor
    set file-type 2
    set sensor "sin"
    set action block
    next
    end
    next 
```

# Sensitivity labels

In order to safeguard your organization's data, labels can be employed as markers for sensitive information. Microsoft provides sensitivity labels, which act as identifiers emphasizing the importance of the data they're associated with, thereby enhancing the security measures in place. See Protect your sensitive data with Microsoft Purview (formerly MIP) for more information. 

Any data traffic that includes a sensitivity label can be effectively managed using FortiGate. This is made possible through the utilization of a predefined label type, mpip, specifically designed for Microsoft Purview Information Protection. See Microsoft Purview sensitivity labels on page 2430 for more information. 

MPIP labels have their own settings and can be used directly with DLP profiles without needing a dictionary. Additionally, remote MPIP labels can be synchronized automatically from a Microsoft Purview account through the Azure SDN connector, complementing locally defined labels. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/210f1ff2d01828675dfc8118ae1899149089be1f9cf0f5ed46099a91019a770b.jpg)


# Prerequisites

The following procedures should be completed before configuring the FortiGate: 

1. Create and configure sensitivity labels and their policies. See Create sensitivity labels for more information. 

2. Apply a sensitivity label to content. See Apply sensitivity labels to your files and email for more information. 

# Example 1: Verifying that a user's attempt to post a file matching the remote MPIP label through HTTPS will be blocked

The following example demonstrates configuring a remote MPIP label to block HTTPS-POST actions. 

# To configure remote MPIP labels in the GUI:

1. Configure the external connector: 

a. Go to Security Fabric $>$ External Connectors. 

b. Click Create New. 

c. Configure a Microsoft Azure connector with Microsoft 365 enabled. See Azure SDN connector using service principle for more information. 

New External Connector 

Public SDN 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/f4d4783afdd4d2632a41690feb3ab27cc886e8b3e467909a29a756826d52d13f.jpg)


Microsoft Azure 

Connector Settings 

Name 

Status 

Update interval 

remote mpip 

O Enabled 

Use Default 

Specify 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/bba391beaf9a6792fb041d91935ca5967249ab506878e6aa2395c0d29c45d0fe.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/d802ab3c249fc46b0883b1d66a038ac37313369c829cd5b64e4d27415c545747.jpg)


120 

Azure Connector 

Server region 

Directory ID ① 

Application ID ① 

Client secret ③ 

Microsoft 365 ① 

Resource path 

OK 

Cancel 

2. Configure the DLP label: 

a. Go to Security Profiles $>$ Data Loss Prevention. 

b. Select the Label tab. 

c. Click Create New. 

d. Set Purview connector to the new connector. 

e. Select the MPIP labels synced from the connector to match sensitive files. 

f. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/75f17d7fb9f11ebc2554f2e84a967ddcd8e6e51ff9f3b708037a1c2737ce8e18.jpg)


3. Configure the DLP profile: 

a. Go to Security Profiles $>$ Data Loss Prevention. 

b. Select the Profile tab. 

c. Click Create New. 

d. Configure the DLP profile with the new DLP label applied in a rule set to block HTTP-POST and HTTP-GET. See Basic DLP settings for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/4e77eb41923407a8fadab7f6664b2d945b851aba5f3da0bd14660a89f2af0319.jpg)


4. Add the DLP profile to a firewall policy: 

a. Go to Policy & Objects $>$ Firewall Policy. 

b. Click Create New. 

c. Set the Inspection Mode to Proxy-based. 

d. In the Security Profiles section, enable DLP Profile and select the new DLP profile. 

e. Set SSL Inspection to deep-inspection. 

f. Configure the other settings as needed. 

g. Click OK. 

5. Attempt an HTTPS-POST action. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/5dfbac27c6d050edb15977cfb26f75a75ccb93bb48074a4b2fbeb37836a80459.jpg)


Please DO NOT use production data with this DLP Policy Testing Tool. This site does not store any data uploaded. 

# HTTPS Post

exposedduringthseperationsifnotproperlycontroled.UsethistesttoverifywhetheryourDLPpoliciescandetectand/rblocksuch data transfers. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/122165e06de78183213a86dfab8d47d618d60ddb3cd64d6e349f107c2c686e04.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/fc399744a6a888611f28111e2a66173549b1d0e31e41c6ef6dea4b2f38d965d1.jpg)


The action matches the remote MPIP label and is blocked by the FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/c8d43271dd45314af485b09495788637afd75046e4de1f249c0518367f9caa15.jpg)


# To configure remote MPIP labels in the CLI:

1. Configure the external connector with Microsoft 365 enabled: 

```txt
config system sdn-connector  
edit remote-mpip  
set type azure  
set azure-region global  
set tenant-id eca3011d-89ec-481d-9ed0-a0f7d2bb9b45  
set client-id 44ac574f-227a-4e90-a33b-820f2d7230b2  
set client-secretXXXXXX  
set update-interval 30  
set microsoft-365 enable  
next  
end 
```

2. Configure the DLP label: 

```tcl
config dlp label  
edit "remote-mpip-label"  
set type mpgip  
set mpgip-type remote  
set connector "remote-mpip"  
config entries  
edit 1  
set mpgip-label-name "Confidential/Anyone (unrestricted)"  
next  
end  
next 
```

3. Configure the DLP profile to block HTTP-POST and HTTP-GET: 

```tcl
config dlp profile  
edit "remote-mpip-profile"  
config rule  
edit 1  
set proto http-get http-post  
set filter-by label  
set label "remote-mpip-label"  
set action block  
next  
end  
next 
```

4. Add the DLP profile to a firewall policy: 

```txt
config firewall policy  
edit 1  
set srcintf "port2"  
set dstintf "port1"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set inspection-mode proxy  
set ssl-ssh-profile "deep-inpsection"  
set dlp-profile "remote-mpip-profile"  
set nat enable  
next  
end 
```

5. Attempt an HTTPS-POST action. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/a0e23f7ce64278ac380f74f37e57766726911ee1fdd46b880a61eb8c1e3e2b7f.jpg)


Please DO NOT use production data with this DLP Policy Testing Tool. 

This site does not store any data uploaded. 

# HTTPS Post

HTTPS POSTiscommonlyused tosubmitdatatoservers,including uploadingflesorsendingfominformation.Sensivedata maybe exposedduringtheseoperationsifotproperlycontroled.UsethisestoverifywhetheryourDLPpoliciescandetectandorblokuch data transfers. 

# File Download

Download the following sample files to test your DLP policies,These and/or blocked by your DLP solution. 

# Sample data

# File Upload [10MB max]

was blocked. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/8de643b43efc9d9eb8ffaab6b8d22626615da6de672c7c47a4f79cb3b865012a.jpg)


confidential-unrestricted.pptx (3o.4 kB) 

# Text upload to website

was blocked. 

Smith/5555555555554444/11111 

The action matches the remote MPIP label and is blocked by the FortiGate: 

```txt
1: date=2025-06-23 time=15:36:53 eventtime=1750718213619030708 tz=-0700" logid="0954024576"
type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="vdom1" ruleid=1 dlpextra="remotempip-label" filtertype="label" filtercat="file" severity="medium" policyid=1
poluuid="824d4c98-4947-51f0-5ea1-60d1343c2ef9" policytype="policy" sessionid=720
epoch=1656654802 eventid=1 srcip=10.1.100.241 srcport=41346 srccountry="Reserved"
srcintf="port2" srcintfrole="undefined" srcuuid="4a1017e8-4947-51f0-55cb-8c18f3765a3f"
dstip=206.47.132.132 dstport=443 dstcountry="Canada" dstintf="port1" dstintfrole="undefined"
dstuuid="4a1017e8-4947-51f0-55cb-8c18f3765a3f" proto=6 service="HTTPS" filetype="msofficex"
direction="outgoing" action="block" hostname="dlptest.ai" url="https://dlptest.ai/api/upload-file" agent="Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:139.0) Gecko/20100101 Firefox/139.0"
httpmethod="POST" referrurl="https://dlptest.ai/" filename="confidential-unrestricted.pptx"
filesize=30427 profile="remote-mpip-profile" infectedfilename="docProps/custom.xml"
infectedfilesize=2025 infectedfilelevel=1 
```

# Example 2: Verifying that a user's attempt to post a file matching the local MPIP label's GUID will be monitored through FTPS

The following example demonstrates configuring a local MPIP label with a Globally Unique Identifier (GUID) that will monitor files posted through FTPS. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/23c3550cb0c29b78370ba9d39c18e8311da88adec6b74847543e60f4a96021d7.jpg)


Local MPIP label configuration is not supported in the GUI. However, once the local MPIP label has been configured in the CLI, it can be applied to a DLP profile in the GUI. See Basic DLP settings on page 2431. 

# To configure and apply a local MPIP label:

1. Obtain a GUID for your sensitivity labels. See Search for documents by sensitivity label for more information. 

2. Configure the local MPIP label: 

```txt
config dlp label  
edit "local-mpip-label"  
set type mpip  
set mpip-type local  
config entries  
edit 1  
set guid "c0ef495a-6714-4056-a44b-a9cb63fa9161"  
next  
end  
next  
end 
```

3. Configure the DLP profile: 

```tcl
config dlp profile  
edit "local-mpip-profile"  
config rule  
edit 1  
set proto ftp  
set filter-by label  
set label "local-mpip-label"  
set action log-only  
next  
end  
next 
```

4. Add the DLP profile to a firewall policy: 

```txt
config firewall policy edit 2 set srcintf"port2" set dstintf"port1" set action accept set srcaddr"all" set dstaddr"all" set schedule"always" set service "ALL" set utm-status enable set inspection-mode proxy set ssl-ssh-profile "deep-inpsection" set dlp-profile "local-mpip-profile" set nat enable next end 
```

5. Attempt to transfer a file matching the remote MPIP label through FTPS. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/f3eee346c9c3cff898a0e057125e36865f9249d2e79098d462a4da41138f854a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/10510c2e3fcd5f99e2e88cf0478aa073a7c71bf06fccd7ee9018cd10d852b27b.jpg)


The file passes and DLP monitor logs are generated: 

l A GUI log can be reviewed: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/be54c9fbdd6889215e217fc2b759bda3dd8871f54b41849d245d726f411764ec.jpg)


l A CLI log can be reviewed: 

```txt
1: date=2025-05-28 time=20:32:35 eventtime=1748489555516121022 tz=-0700"  
logid="0954024577" type="utm" subtype="dlp" eventtype="dlp" level="notice" vd="vdom1"  
ruleid=1 dlpxtra="local-mpip-label" FILTERtype="label" filtercat="file" severity="medium"  
policyid=1 poluuid="319d6e9e-3c23-51f0-3a27-434de0e559ee" policytype="policy"  
sessionid=8379 epoch=1330974272 eventid=0 srcip=10.1.100.241 srcport=57865  
srccountry="Reserved" srcintf="port2" srcintfrole="undefined" srcuuid="f9cd0f6a-3c22-51f0-b75c-6fad5f412db5" dstip=172.16.200.175 dstport=38353 dstcountry="Reserved"  
dstintf="port1" dstintfrole="undefined" dstuuid="f9cd0f6a-3c22-51f0-b75c-6fad5f412db5"  
proto=6 service="FTPS" filetype="zip" direction="outgoing" action="log-only"  
filename="mip_doc.zip" filesize=5470 profile="local-mpip-profile"  
infectedfilename="doc.doc" infectedfilesize=19456 infectedfiletype="msoffice"  
infectedfilelevel=1 
```

# Exact data matching

Exact Data Matching (EDM) identifies particular data values within an indexed data source that require safeguarding. It offer precise detection and handling of sensitive data based on user-defined criteria. This enhances security and improves efficiency by reducing false-positive detections. 

Administrators can define a dataset in a CSV or TXT file on a server, upload file directly on FortiGate or point FortiGate to the external resource. See EDM template on page 2457 for more information. 

CSV file example: 

<table><tr><td>Jason</td><td>Valentino</td><td>120 Jefferson St.</td><td>Riverside</td><td>CA</td><td>92504</td></tr><tr><td>Marry</td><td>Baxter</td><td>415 W Willow Grove Ave</td><td>Philadelphia</td><td>PA</td><td>19118</td></tr><tr><td>David</td><td>Solace</td><td>555 Pierce Street APT #123</td><td>Albany</td><td>CA</td><td>94706</td></tr><tr><td>Thomas</td><td>Jefferson</td><td>1600 Pennsylvania Avenue NW</td><td>Washington</td><td>DC</td><td>20500</td></tr></table>

TXT file example: 

```txt
213321, john, doe  
201111, karen, smith  
322122, rick, wong 
```

A CSV or TXT file can have a maximum of 32 columns. Each indexed column in the external file represents data (or patterns) for a built-in data type that you want to match using EDM template. 

# EDM template

The EDM template is used to specify the URL location of the data external feed file or upload the file directly on to the FortiGate. Once the data is imported, it can be utilized with an EDM template to map individual columns of data (or patterns) from a file to built-in data types to match credit card, keyword, mip label, social insurance number (SIN), and social security number (SSN) data. When the data passing through FortiGate matches with the EDM template, FortiGate responds according to the preset rules. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/98a54191ee692879078fe1e03f2369426c99e03580e3d326070c41158889c2ad.jpg)


A CSV or TXT file can be uploaded directly to FortiGate using the File Upload option. However, this option is exclusively available through the GUI. It's important to note that file upload is only possible if your FortiGate unit is equipped with a hard disk. In the absence of a hard disk, the File Upload option will be grayed out. See Feature Platform Matrix. 

Please note that if the CSV or TXT file is uploaded using the File Upload option, it will not be dynamically synchronized nor periodically updated. This means that any changes made to the file will not be imported by FortiOS. Therefore, users are required to manually update the file again on the FortiGate using the Update file option. This option is located under Resource Type and is only visible if the file was previously uploaded via the File Upload option. 

The sequence of steps for configuring EDM is consistent with other DLP configurations. See Basic DLP settings on page 2431 for more information. 

# Data external feed

A data external feed is a dynamic list that contains data. The data is patterns for DLP data types. The dynamic list is stored in a text (TXT) or comma-separated value (CSV) file format on an external server and periodically updated. After FortiGate can access the file, the patterns can be used with an EDM template. 

```txt
config system external-resource edit <name> set type data set resource <string> set refresh-rate <integer> next end 
```

# Command

# Description

type {category | domain | malware | address mac-address | data} 

Specify the type of user resource. 

l data: Specify a data file as the user source. 

resource <string> 

Specify the URL of the external resource. 

refresh-rate <integer> 

Time interval to refresh the external resource (minutes). 

The size of the Data External Feed file varies depending on the device model. The maximum file size limit for each model is as follows: 

l 128 MB for High-End (Data Center) models 

l 64 MB for Mid-Range (Campus) models 

l 32 MB for Entry-Level (Branch) models. 

# Example

This configuration will block HTTPS upload traffic that matches the DLP profile. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/6e3648d207624bf19d128acdeba4e0ce48b5dcb8640c92afe808726eb981691c.jpg)


When utilizing commonly-used SSL-encrypted protocols such as HTTPS, SMTPS, POP3S, IMAPS, and FTPS, SSL inspection must be set to Deep Inspection. See Deep inspection for more information. 

Additionally, the client machine must have the corresponding deep inspection Certificate Authority (CA) certificate installed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/8e1711dbbd01c9c86460a09faff67cb677d01964d4dc69f4cae82a708564713f.jpg)


In this example, an EDM template named Customer SSN EDM is created on the FortiGate. During this process, a CSV file (customer_data.csv) located on an external server is imported using the data thread feed. 

Sample CSV file: 

<table><tr><td>SSN</td><td>Last Name</td><td>First Name</td><td>Address</td><td>City</td><td>State</td><td>ZIP</td><td>Phone</td><td>Email</td><td>CCN</td></tr><tr><td>172-32-1176</td><td>Doe</td><td>John</td><td>10932 Big Rd</td><td>Malibu</td><td>CA</td><td>94025</td><td>408-497-7223</td><td>jdoe@domain.com</td><td>5270-4267-6450-5516</td></tr><tr><td>514-14-8905</td><td>Bard</td><td>Ashley</td><td>4469 Sher St</td><td>Golf</td><td>KS</td><td>66428</td><td>785-939-6046</td><td>abard@domain.com</td><td>5370-4638-8881-302</td></tr></table>

In this example, the EDM template specifies: 

l Column index 1 in the external data feed file contains patterns for the ssn-us data type. 

l Column index 3 and 9 contain patterns for the edm-keyword data type. 

l The patterns from column index 1 must match for FortiGate to take an action. 

l The pattern from either column index 3 or 9 must match for FortiGate to take an action. 

Based on the aforementioned template, the DLP profile will match any traffic containing data that corresponds to the SSN in column 1, and either the First Name in column 3 or the Email in column 9. For instance, if the HTTPS upload traffic sent from personal computer contains '172-32-1176' AND 'John', or '172-32-1176' AND 'jdoe@domain.com', the traffic will be blocked and a DLP log is generated. See Sample log for a log sample. 

# To configure EDM for DLP in the GUI:

1. Ensure that Data Loss Prevention is enabled. 

a. Go to System $>$ Feature Visibility. 

b. Under Security Features, enable Data Loss Prevention, and click Apply. 

2. Create an EDM template with matching criteria: 

a. Go to Security Profiles $>$ Data Loss Prevention $>$ EDM Template, and click Create New. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/79b78504929160eb2a98f77f349e697b488f6564ed06a3b6796f417e20496865.jpg)


b. Specify a name for the template, such as Customer SSN EDM. 

c. Set Resource type to External feed, and set External feed URL to the location of the file on the external server, such as https://172.16.200.175/customer_data.csv. 

d. Click $+ A I I$ of these fields to pair the column index of patterns with a DLP data type. All of the specified data in this section must match for FortiGate to take an action. In this example, column 1 in the external resource file contains the patterns for the ssn-us data type. 

e. Click +Any of these fields to pair the column index of patterns with a DLP data type, and to specify how many of these pairs must match for FortiGate to take an action. In this example, columns 3 and 9 in the external resource file contains the patterns for the edmkeyword data type. Only one pattern from the two columns must match. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/f9f62b48a05ace1b5350f790091cda554089dea94dee121d59f554fe7e527b95.jpg)


f. Click OK. 

g. Edit the DLP EDM template and click View Entries to view the data entries in the field. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/47fd62335990febbc514c4d9cd566565a155c2827e73407db110526916dcf0a3.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/6444495ccd8de9ea26377462bcc96875380db6913ee6fb7051993ceefd98999a.jpg)


When viewing EDM entries, the GUI currently does not validate the entries and displays all entries as Valid. However, a Valid entry must have all values matching the data-type of the specific column. If one value does not match, the entry is invalid and will not be used for pattern matching. 

3. Configure a DLP sensor for the EDM template. 

a. In Security Profiles $>$ Data Loss Prevention, click Sensor $>$ Create New. 

b. Specify a name for the DLP sensor, such as Sensor SSN EDM. 

c. Click Add. The Select Entries pane is displayed. 

d. Select Managed Locally from the dropdown menu. 

e. From the list, select Customer SSN EDM, and click Apply. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/28ba44224fc56c24b717adfed99a6b102a7ada1082c22fbf30e08e9f16f01b17.jpg)


f. Click OK. 

4. Create a DLP profile and select the DLP sensor for the EDM template. 

a. In Security Profiles $>$ Data Loss Prevention, click Profile $>$ Create New. 

b. Specify a name for the DLP profile, such as Profile SSN EDM. 

c. Click Create New. The New Rule pane is displayed. 

d. Specify a name for the rule, such as Rule SSN EDM. 

e. Set Data source type to Sensor, and select Sensor SSN EDM. 

f. Set Action to Block. 

g. Set Match type to Message. 

h. Select HTTP-POST protocol. 

i. Click OK. The New DLP Profile pane is displayed. 

j. Click OK to save the profile. 

5. Add the DLP profile to a firewall policy: 

a. Go to Policy & Objects $>$ Firewall Policy. 

b. Click Create New. 

c. Set the Inspection Mode to Proxy-based. 

d. In the Security Profiles section, enable DLP Profile and select Profile SSN EDM. 

e. Set SSL Inspection to deep-inspection. 

f. Configure the other settings as needed. 

g. Click OK. 

# To configure EDM for DLP in the CLI:

1. Add the URL for the data external feed file to FortiGate. 

In this example, an external resource named customer data EDM is created, and it defines the location of the data external feed file in CSV format on an external server. 

```txt
config system external-resource  
edit "customer data EDM"  
set type data  
set resource "https://172.16.200.175/customer_data.csv"  
next  
end 
```

2. Configure the EDM template. 

In this example, an exact data-match template named Customer SSN EDM is created for the external resource named customer data EDM. The matching record must contain the pattern for the data type from column index 1 (ssn-us) and at least one pattern for the data type from column index 3 (edmkeyword) or 9 (edm-keyword). 

```txt
config dlp exact-data-match  
edit "Customer SSN EDM"  
set optional 1  
set data "customer data EDM"  
config columns  
edit 1  
set type "ssn-us"  
next  
edit 3  
set type "edm-keyword"  
set optional enable  
next  
edit 9  
set type "edm-keyword"  
set optional enable  
next  
end  
next 
```

3. Add the EDM template to a DLP sensor. 

```txt
config dlp sensor  
edit "Sensor SSN EDM"  
config entries  
edit 1  
set dictionary "Customer SSN EDM"  
next  
end  
next 
```

4. Configure a DLP profile to use the DLP sensor. 

```batch
config dlp profile edit "Profile SSN EDM" set feature-set proxy config rule edit 1 
```

```batch
set name "Rule SSN EDM"  
set type message  
set proto http-post  
set filter-by sensor  
set sensor "Sensor SSN EDM"  
set action block  
next  
end  
next  
end 
```

5. Add the DLP profile to a firewall policy. 

```txt
config firewall policy edit 1 set name "Internet" set srcintf "port3" set dstintf "port1" set action accept set srcaddr "all" set dstaddr "all" set schedule "always" set service "ALL" set utm-status enable set inspection-mode proxy set ssl-ssh-profile "deep-inspection" set dlp-profile "Profile SSN EDM" next end 
```

# To verify:

1. A user attempts to post a sensitive message through HTTPS to dlptest.ai, and the message content matches the EDM template. 

2. FortiGate blocks the user's attempt and displays a replacement message: 

DLP Policy Block Page 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/bde8000b439fdcd4ceb083e05d60422d75de2096f1947ea0371d8e2dc152686b.jpg)


# Attention

The transfer attempt has been blocked because it appears to match a data loss prevention profile. 

CLOSE 

# 3. FortiGate generates a DLP log:

<table><tr><td>Source</td><td>Service</td><td>URL</td><td>Action</td><td>File Name</td><td>DLP Extra</td><td>Filter Type</td><td>Filter Category</td><td>Details</td><td>Destination</td></tr><tr><td>13.13.13.13</td><td>HTTPS</td><td>https://dlttest.com/https-post/</td><td>block</td><td></td><td>Sensor &#x27;Sensor SSN EDM&#x27; matching any: (&#x27;Customer SSN EDM=1&#x27;) &gt;= 1; match.</td><td>sensor</td><td>message</td><td>URL: https://dlttest.com/https-post/</td><td>35.209.95.242</td></tr><tr><td>13.13.13.13</td><td>HTTPS</td><td>https://dlttest.com/https-post/</td><td>block</td><td></td><td>Sensor &#x27;Sensor SSN EDM&#x27; matching any: (&#x27;Customer SSN EDM=1&#x27;) &gt;= 1; match.</td><td>sensor</td><td>message</td><td>URL: https://dlttest.com/https-post/</td><td>35.209.95.242</td></tr><tr><td>13.13.13.14</td><td>HTTPS</td><td>https://dlttest.com/https-post/</td><td>block</td><td></td><td>Sensor &#x27;Sensor SSN EDM&#x27; matching any: (&#x27;Customer SSN EDM=1&#x27;) &gt;= 1; match.</td><td>sensor</td><td>message</td><td>URL: https://dlttest.com/https-post/</td><td>35.209.95.242</td></tr></table>

1: date=2024-07-31 time=09:24:44 eventtime=1722443083953870602 tz="-0700" logid="0954024576" type="utm" subtype $=$ "dlp" eventtype="dlp" level="warning" vd $=$ "root" ruleid $^ { = 1 }$ rulename="Rule SSN EDM" dlpextra $=$ "Sensor 'Sensor SSN EDM' matching any: ('Customer SSN EDM' $\mathbf { \lambda } = \mathbf { 1 }$ ) $\scriptstyle \mathtt { \ a } \ \mathtt { \ a }$ ; match." filtertype="sensor" filtercat="message" severity="medium" policyid $^ { = 1 }$ poluuid $=$ "1696f98a-3413- 51ef-ed16-01791b5b8127" policytype $=$ "policy" sessionid=18087 transid=1 epoch=959760595 eventid $^ { = 1 }$ srcip=13.13.13.13 srcport=62595 srccountry $\mathbf { \sigma } =$ "United States" srcintf="port3" srcintfrole="undefined" srcuuid="93edbd62-33d5-51ef-2497-b193994b4d2e" dstip=35.209.95.242 dstport=443 dstcountry $=$ "United States" dstintf="port1" dstintfrole $=$ "undefined" dstuuid="93edbd62-33d5-51ef-2497-b193994b4d2e" proto ${ \boldsymbol { \mathbf { \mathit { \sigma } } } } _ { = 6 }$ service $! =$ "HTTPS" filetype $^ { \ast = }$ "N/A" direction="outgoing" action="block" hostname="dlptest.ai" url $=$ "https://dlptest.ai/https-post/" agent $=$ "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36" httpmethod="POST" referralurl="https://dlptest.ai/https-post/" profile="Profile SSN EDM" 

# DLP examples

The following topics provide examples of DLP: 

l Block HTTPS upload traffic that includes credit card information on page 2465 

l Log FTP upload traffic with a specific pattern on page 2469 

Block HTTPS downloads of EXE files and log HTTPS downloads of files larger than 500 KB on page 2473 

l Block HTTPS upload traffic that includes Visa or Mastercard information using evaluation through logical expression on page 2475 

l Proximity search on page 2480 

l Assign confidence levels in FortiGuard managed DLP dictionaries on page 2484 

l FortiData labels on page 2488 

l Prevent sensitive token leakage in HTTPS uploads using EDM on page 2496 

# Block HTTPS upload traffic that includes credit card information

This configuration will block HTTPS upload traffic that includes credit card information. The predefined data type for credit card is used in the dictionary. 

# To block HTTPS upload traffic that includes credit card information in the GUI:

1. Configure the DLP dictionary: 

a. Go to Security Profiles $>$ Data Loss Prevention, select the Dictionary tab, and click Create New. 

b. Enter a name (dic-case1). 

c. In the Dictionary Entries section, click Create New. 

d. Set the Type to credit-card and click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/02d1ab9f6dfdb7c9108622d75002624c4b62a88a1e38cd4e02777378944ab1e4.jpg)


e. Click OK. 

f. Click OK to save the dictionary. 

2. Configure the DLP sensor: 

a. Go to Security Profiles $>$ Data Loss Prevention, select the Sensor tab, and click Create New. 

b. Enter a name (sensor-case1). 

c. In the Sensor Entries section, click Add. The Select Entries pane is displayed. 

d. Select Managed Locally from the dropdown menu. 

e. Select dic-case1 and click Apply. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/4a5e1b2281391d2998ba87b27975dc921513f9238aeb0dba9ce825e033b6453b.jpg)


f. Click Apply. 

g. Click OK to save the sensor. 

3. Configure the DLP profile: 

a. Go to Security Profiles $>$ Data Loss Prevention, select the Profile tab, and click Create New. 

b. Enter a name (profile-case1). 

c. In the Rules section, click Create New. 

d. Configure the following settings: 

<table><tr><td>Name</td><td>1</td></tr><tr><td>Sensors</td><td>sensor-case1</td></tr><tr><td>Severity</td><td>Medium</td></tr><tr><td>Action</td><td>Block</td></tr><tr><td>Type</td><td>File</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/0d40181569cca3cce8b8888bd1fde0831fd986396491e1c5de0085fc3574bd29.jpg)


e. Click OK. 

f. Click OK to save the profile. 

4. Add the DLP profile to a firewall policy: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

b. Set the Inspection Mode to Proxy-based. 

c. In the Security Profiles section, enable DLP Profile and select profile-case1. 

d. Configure the other settings as needed. 

e. Click OK. 

When a credit card is included in HTTP POST traffic, the file is blocked and a DLP log is generated. 

# To block HTTPS upload traffic that includes credit card information in the CLI:

1. Configure the DLP dictionary: 

```txt
config dlp dictionary  
edit "dic-case1"  
config entries  
edit 1  
set type "credit-card"  
next  
end  
next 
```

2. Configure the DLP sensor: 

```shell
config dlp sensor  
edit "sensor-case1"  
config entries  
edit 1  
set dictionary "dic-case1" 
```

```txt
next end next end 
```

3. Configure the DLP profile: 

```tcl
config dlp profile  
edit "profile-case1"  
set feature-set proxy  
config rule  
edit 1  
set name "1"  
set proto http-get http-post  
set filter-by sensor  
set file-type 1  
set sensor "sensor-case1"  
set action block  
next  
end  
next 
```

4. Add the DLP profile to a firewall policy: 

```txt
config firewall policy  
edit 1  
set srcintf "port2"  
set dstintf "port1"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set srcaddr6 "all"  
set dstaddr6 "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set inspection-mode proxy  
set profile-protocol-options "protocol"  
set ssl-ssh-profile "protocols"  
set dlp-profile "profile-case1"  
set nat enable  
next  
end 
```

When a credit card is included in HTTP POST traffic, a replacement message appears because it is blocked. A DLP log is generated. 

# Sample log

From Windows, the following command below can be used to generate a sample log, using the cURL tool to post data, which contains a sample credit card number. See sample-data for sample credit card numbers. 

```shell
curl -k -d 4024007149133315 https://172.16.200.55/card.doc -o? 
```

```html
1: date=2022-10-26 time=11:25:01 eventtime=1666808700281057923 tz=-0700" logid="0954024576"
type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="root" ruleid=1 rulername="1"
dlpextra="builtin-patterns;sensor-case1" FILTERType="sensor" filtercat="file" severity="medium"
policyid=1 poluuid="891a526a-51cd-51ed-577a-6505bec88af9" policytype="policy" sessionid=3905
epoch=2143297701 eventid=0 srcip=10.1.100.11 srcport=40370 srccountry="Reserved" srcintf="port2"
srcintfrole="undefined" srcuuid="502d2c8e-51cd-51ed-a24e-a091f4ff6fed" dstip=172.16.200.55
dstport=443 dstcountry="Reserved" dstintf="port1" dstintfrole="undefined" dstuuid="502d2c8e-51cd-
51ed-a24e-a091f4ff6fed" proto=6 service="HTTPS" filetype="msoffice" direction="outgoing"
action="block" hostname="172.16.200.55" url="https://172.16.200.55/card.doc" agent="curl/7.83.1"
httpmethod="POST" filename="card.doc" filesize=108 profile="profile-case1" 
```

# Log FTP upload traffic with a specific pattern

This configuration will log FTP upload traffic with the following patterns: 

l keyword $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ demo 

l regex $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ demo(regex){1,5} 

l hex $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ e6b58be8af95 

The dictionary entries have repeat match enabled. The DLP sensor is set so this is repeated five times. 

# To log FTP upload traffic that has specific keyword, regex, and hex patterns repeated for five times in the GUI:

1. Configure the DLP dictionary with three entries: 

a. Go to Security Profiles $>$ Data Loss Prevention, select the Dictionary tab, and click Create New. 

b. Enter a name (dic-case2). 

c. In the Dictionary Entries section, click Create New. 

d. Set the Type to keyword and the Pattern to demo. 

e. Set Detect duplicate matches to As multiple matches. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/8ca991d681d0a1421e158b935df849e92621bce59122ef8e2340ddba3e167764.jpg)


f. Click OK. 

g. Repeat these steps to add dictionary entries for the following (with Repeats enabled): 

i. Set the Type to regex and the Pattern to demo(regex){1,5}. 

ii. Set the Type to hex and the Pattern to e6b58be8af95. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/81f165e0b25f4cbb2bc6e0acbe24340643ec35fbe0c80ca33425be21472577ac.jpg)


h. Click OK to save the dictionary. 

2. Configure the DLP sensor: 

a. Go to Security Profiles $>$ Data Loss Prevention, select the Sensor tab, and click Create New. 

b. Enter a name (sensor-case2). 

c. In the Sensor Entries section, click Add. The Select Entries pane is displayed. 

d. Select Managed Locally from the dropdown menu. 

e. Select dic-case2 and click Apply. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/9ea771bd21f4d7af232cd57c64f590ad5f6dcb1bf373c66dd74564a5c4aff10e.jpg)


f. Edit the new entry and set the Number of matches required to 5. 

g. Click OK. 

h. Click OK to save the sensor. 

3. Configure the DLP profile: 

a. Go to Security Profiles $>$ Data Loss Prevention, select the Profile tab, and click Create New. 

b. Enter a name (profile-case2). 

c. In the Rules section, click Create New. 

d. Configure the following settings: 

<table><tr><td>Name</td><td>1</td></tr><tr><td>Sensors</td><td>sensor-case2</td></tr><tr><td>Severity</td><td>Medium</td></tr><tr><td>Action</td><td>Block</td></tr><tr><td>Type</td><td>File</td></tr><tr><td>File type</td><td>builtin-patterns</td></tr><tr><td>Protocol</td><td>FTP</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/885f2cced15f62d26fbebd5aeeaa9904e2016969abb3168c5d8a60abe34619ff.jpg)


e. Click OK. 

f. Click OK to save the profile. 

4. Add the DLP profile to a firewall policy: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

b. Set the Inspection Mode to Proxy-based. 

c. In the Security Profiles section, enable DLP Profile and select profile-case2. 

d. Configure the other settings as needed. 

e. Click OK. 

5. Upload a Word document that contains "demo, demo, demo, demoregexregex," using FTP. 

A DLP log is generated after the FTP traffic passes. 

To log FTP upload traffic that has specific keyword, regex, and hex patterns repeated for five times in the CLI: 

1. Configure the DLP dictionary: 

```txt
config dlp dictionary edit "dic-case2" config entries edit 1 set type "keyword" 
```

```txt
set pattern "demo" set repeat enable next edit 2 set type "regex" set pattern "demo(regex){1,5}" set repeat enable next edit 3 set type "hex" set pattern "e6b58be8af95" set repeat enable next end next end 
```

2. Configure the DLP sensor: 

```tcl
config dlp sensor  
edit "sensor-case2"  
config entries  
edit 1  
set dictionary "dic-case2"  
set count 5  
next  
end  
next 
```

3. Configure the DLP profile: 

```tcl
config dlp profile  
edit "profile-case2"  
set feature-set proxy  
config rule  
edit 1  
set proto ftp  
set filter-by sensor  
set file-type 1  
set sensor "sensor-case2"  
set action block  
next  
end  
next 
```

4. Add the DLP profile to a firewall policy: 

```txt
config firewall policy edit1 set srcintf"port2" 
```

```txt
set dstintf "port1"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set srcaddr6 "all"  
set dstaddr6 "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set inspection-mode proxy  
set profile-protocol-options "protocol"  
set ssl-ssh-profile "protocols"  
set dlp-profile "profile-case2"  
set nat enable  
next  
end 
```

5. Upload a Word document that contains "demo, demo, demo, demoregexregex," using FTP. A DLP log is generated after the FTP traffic passes. 

# Sample log

```txt
1: date=2022-10-26 time=12:37:57 eventtime=1666813077679725858 tz=-0700" logid="0954024576"
type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="root" ruleid=1 rulername="1"
dlpextra="builtin-patterns;sensor-case2" FILTERType="sensor" filtercat="file" severity="medium"
policyid=1 poluuid="891a526a-51cd-51ed-577a-6505bec88af9" policytype="policy" sessionid=6267
epoch=909159520 eventid=0 srcip=10.1.100.11 srcport=52858 srccountry="Reserved" srcintf="port2"
srcintfrole="undefined" srcuuid="502d2c8e-51cd-51ed-a24e-a091f4ff6fed" dstip=172.16.200.55
dstport=43411 dstcountry="Reserved" dstintf="port1" dstintfrole="undefined" dstuuid="502d2c8e-51cd-51ed-a24e-a091f4ff6fed" proto=6 service="FTP" filetype="msoffice" direction="outgoing"
action="block" filename="realizedDoc.doc" filesize=26624 profile="profile-case2" 
```

# Block HTTPS downloads of EXE files and log HTTPS downloads of files larger than 500 KB

FortiGate can detect any file larger than the configured limit. See File size filtering on page 2430 for more information. 

This configuration will block HTTPS downloads of EXE files and log HTTPS downloads of files larger than 500 KB. 

To block HTTPS download of EXE files and log downloads larger than 500 KB: 

1. Configure the DLP file pattern: 

```txt
config dlp filepattern edit 3 set name "case3-exe" config entries 
```

```ocaml
edit "exe" set filter-type type set file-type exe next end next end 
```

2. Configure the DLP profile: 

```tcl
config dlp profile  
edit "profile-case3-type-size"  
config rule  
edit 1  
set proto http-get  
set filter-by none  
set file-type 3  
set action block  
next  
edit 2  
set proto http-get  
set filter-by none  
set file-size 500  
set action log-only  
next  
end  
next 
```

3. Add the DLP profile to a firewall policy: 

```txt
config firewall policy  
edit 1  
set srcintf "port2"  
set dstintf "port1"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set srcaddr6 "all"  
set dstaddr6 "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set inspection-mode proxy  
set ssl-ssh-profile "custom-deep-inspection"  
set dlp-profile "profile-case3-type-size"  
set logtraffic all  
set nat enable  
next  
end 
```

4. Download an EXE file using HTTPS. The download is blocked, a replacement message appears, and a DLP log is generated. 

# Sample log

1: date=2022-02-15 time=11:54:29 eventtime=1644954869682887856 tz="-0800" logid="0954024577" type $=$ "utm" subtype $=$ "dlp" eventtype $=$ "dlp" level $=$ "notice" vd $=$ "root" ruleid $^ { \circ 2 }$ dlpextra $=$ "500 kB" filtertype="none" filtercat $\mathbf { \sigma } =$ "file" severity $=$ "medium" policyid $^ { = 1 }$ poluuid="905fb604-7ed4-51ec-0853- 79e498591bf8" policytype $^ { \ast = }$ "policy" sessionid=12082 epoch $\mid =$ 901683674 eventid=0 srcip=10.1.100.18 srcport=59520 srccountry $\mathbf { \bar { \mathbf { \Lambda } } } =$ "Reserved" srcintf="port2" srcintfrole="undefined" srcuuid="358d0f56- 7ed4-51ec-50f7-a5e4525a641d" dstip=51.81.186.201 dstport=443 dstcountry="United States" dstintf $\stackrel { \cdot } { = }$ "port1" dstintfrole $=$ "undefined" dstuuid $=$ "358d0f56-7ed4-51ec-50f7-a5e4525a641d" proto=6 service $=$ "HTTPS" direction="incoming" action $\mid =$ "log-only" hostname="2.na.dl.wireshark.org" url ${ } . = { }$ "https://2.na.dl.wireshark.org/win64/Wireshark-win64-3.6.2.exe" agent $=$ "curl/7.61.1" filename $=$ "Wireshark-win64-3.6.2.exe" filesize $=$ 10502090 profile $=$ "profile-case3-type-size" 

# Block HTTPS upload traffic that includes Visa or Mastercard information using evaluation through logical expression

This example will allow users to create a subset of the existing DLP data type, credit-card. It can be very beneficial for an organization that wants to prevent only certain types of credit cards and not all. 

This configuration will block HTTPS traffic that includes Visa or Mastercard information. Two dictionary entries with DLP data-type regex are created with custom patterns to match Visa and Mastercard numbers respectively, and a third dictionary entry is created with predefined data type credit-card. All three entries are used in the sensor using evaluation via logical expression to further supplement the detection. 

In the CLI, evaluation via logical expression can be defined using the command match-eval. It is a tool used to combine multiple entries to define an accurate DLP sensor. 

# Sample topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/097ccef8c56f8a088fb7c1a658f2fdf4093c3f5d849325952b8b47392b57a7f9.jpg)


In this example, a Microsoft Office document with Visa credit card information is sent securely to the receiver using the HTTP POST method. The FortiGate intercepts the traffic using deep inspection and blocks the traffic as it matches the DLP profile configured on this FortiGate. 

# To block HTTPS upload traffic that includes Visa or Mastercard credit card information in the GUI:

1. Configure the DLP dictionary: 

a. Go to Security Profiles $>$ Data Loss Prevention, select the Dictionary tab, and click Create New. 

b. Create an entry for Visa: 

i. Enter a name (Finance_Credit_Card_Visa). 

ii. In the Dictionary Entries section, click Create New. 

iii. Set the Type to regex. 

iv. Set Pattern to 4[0-9]{12}(?:[0-9]{3}) and click OK. 

v. Click OK to save the dictionary. 

c. Create an entry for Mastercard: 

i. Enter a name (Finance_Credit_Card_Mastercard). 

ii. In the Dictionary Entries section, click Create New. 

iii. Set the Type to regex. 

iv. Set Pattern to (?:5[1-5][0-9]{2}|222[1-9]|22[3-9][0-9]|2[3-6][0-9]{2}|27[01][0-9]|2720)[0-9]{12} and click OK. 

v. Click OK to save the dictionary. 

d. Create an entry for Credit Card: 

i. Enter a name (CC_Number). 

ii. In the Dictionary Entries section, click Create New. 

iii. Set the Type to credit-card and click OK. 

iv. Click OK to save the dictionary. 

2. Configure the DLP sensor: 

a. Go to Security Profiles $>$ Data Loss Prevention, select the Sensor tab, and click Create New. 

b. Enter a name (Finance_Credit_Card_High). 

c. In the Sensor Entries section, click Add. The Select Entries pane is displayed. 

d. Select Managed Locally from the dropdown menu. 

e. Select Finance_Credit_Card_Visa and click Apply. 

f. Repeat the previous step twice to add Finance_Credit_Card_Mastercard and CC_Number in this order. 

g. Click OK to save the sensor. 

h. Edit the newly created sensor. 

i. Set the Match criteria to Custom expression. 

j. In the Evaluated by field, enter (dict(1) > 0 && dict(3) > 0) || (dict(2) > 0 && dict(3) > 0). 

k. Click OK to save the sensor. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/7b4c926a4476694f746ae7da5bbcf808c42039cdfc2ce2deb3bc6bce03f6eef1.jpg)


For the DLP sensor with the Logical relationship set to Evaluate, Count and Status of any sensor entry will be ignored. 

3. Configure the DLP profile: 

a. Go to Security Profiles $>$ Data Loss Prevention, select the Profile tab, and click Create New. 

b. Enter a name (cc-block). 

c. In the Rules section, click Create New. 

d. Configure the following settings: 

<table><tr><td>Name</td><td>1</td></tr><tr><td>Sensors</td><td>Finance Credit Card High</td></tr><tr><td>Severity</td><td>Critical</td></tr><tr><td>Action</td><td>Block</td></tr><tr><td>Type</td><td>File</td></tr><tr><td>File type</td><td>builtin-patterns</td></tr><tr><td>Protocol</td><td>HTTP-POST, HTTP-GET</td></tr></table>

e. Click OK. 

f. Click OK to save the profile. 

4. Add the DLP profile to a firewall policy: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

b. Set the Inspection Mode to Proxy-based. 

c. In the Security Profiles section, enable DLP Profile and select cc-block. 

d. Set SSL Inspection to deep-inspection to inspect HTTPS traffic. 

e. Configure the other settings as needed. 

f. Click OK. 

When a Visa or Mastercard credit card is included in HTTP GET or POST traffic, the file is blocked and a DLP log is generated. See the Sample log on page 2479 for details on how to test this configuration. 

# To block HTTPS upload traffic that includes Visa or Mastercard credit card information in the CLI:

# 1. Configure the DLP dictionary:

```ruby
config dlp dictionary
edit "Finance_Credit_Card_Visa"
config entries
edit 1
    set type "regex"
    set pattern "4[0-9]{12}(?::[0-9]{3})"
    set repeat enable
    set comment "Visa"
next
end
next
edit "Finance_Credit_Card_Mastercard"
config entries
edit 1
    set type "regex"
    set pattern "(?:5[1-5][0-9]{2}|222[1-9]|22[3-9][0-9]|2[3-6][0-9]{2}|27[01][0-9]|2720)[0-9]{12} "
    set repeat enable
    set comment "Mastercard"
next
end
next
edit "CC_Number"
config entries
edit 1
    set type "credit-card"
next
end
next
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/fbd4502705780be5e441f4f3b1780a78616f0c03a603925c681d541bdeaef8a0.jpg)


To use "?" in a regex pattern, see CLI basics on page 73. This method only supports direct console connection and SSH. It does not support the CLI console in the GUI. 

# 2. Configure the DLP sensor:

```txt
config dlp sensor
edit "Finance_Credit_Card_High"
config entries
edit 1
set dictionary "Finance_Credit_Card_Visa"
next
edit 2
set dictionary "Finance_Credit_Card_Mastercard"
next
edit 3
set dictionary "CC_Number" 
```

next end set match-type match-eval set eval"（dict(1) $>$ 0&&dict(3)>0）||（dict(2) $>$ 0&&dict(3)>0)" next end 

3. Configure the DLP profile: 

```tcl
config dlp profile
edit "cc_block"
set feature-set proxy
config rule
edit 1
    set name "1"
    set severity critical
    set proto http-get http-post
    set filter-by sensor
    set file-type 1
    set sensor "Finance_Credit_Card_High"
    set action block
    next
    end
    next 
```

4. Add the DLP profile to a firewall policy: 

```txt
config firewall policy  
edit 1  
set srcintf "port2"  
set dstintf "port3"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set inspection-mode proxy  
set ssl-ssh-profile "deep-inspection"  
set dlp-profile "cc_block"  
set nat enable  
next  
end 
```

When a Visa or Mastercard credit card is included in HTTP GET or POST traffic, a replacement message appears because it is blocked. A DLP log is generated. See the Sample log on page 2479 for details on how to test this configuration. 

# Sample log

From Windows, the following command below can be used to generate a sample log via HTTP POST traffic, using the cURL tool to post data, which contains a sample Visa credit card number. See sample-data for 

sample credit card numbers. 

```batch
curl -k -d 4024007149133315 https://192.168.10.13/cc.doc -o? 
```

```txt
1: date=2023-03-17 time=15:37:41 eventtime=1679092660998869199 tz=-0700" logid="0954024576"
type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="root" ruleid=1 rulername="1"
dlpextra="builtin-patterns;Finance_Credit_Card_High" filtertype="sensor" filtercat="file"
severity="critical" policyid=1 poluuid="26540ed0-ae54-51ed-80eb-89af8af4d53f" policytype="policy"
sessionid=14854 epoch=570215534 eventid=0 srcip=172.20.120.13 srcport=58012 srccountry="Reserved"
srcintf="port2" srcintfrole="undefined" srcuuid="3342cb44-9140-51ed-5dbe-8e0787bedec"
dstip=192.168.10.13 dstport=443 dstcountry="Reserved" dstintf="port3" dstintfrole="wan"
dstuuid="3342cb44-9140-51ed-5dbe-8e0787bedec" proto=6 service="HTTPS" filetype="msoffice"
direction="incoming" action="block" hostname="192.168.10.13" url="https://192.168.10.13/cc.doc"
agent="curl/7.83.1" httpmethod="POST" filename="cc.doc" filesize=12288 profile="cc-block" 
```

# Proximity search

In this example, any HTTPS upload traffic containing both a keyword and a username within a specified proximity can be identified. The FortiGate intercepts this traffic through deep inspection. When HTTPS upload traffic includes both a keyword and a username, which match the criteria defined on the data loss prevention (DLP) profile configured on the FortiGate, the traffic is blocked. This action subsequently generates a DLP log. See Verification on page 2484 for a log sample. 

# To block HTTPS upload traffic that match the DLP profile in the GUI:

1. Configure the DLP dictionary: 

a. Go to Security Profiles $>$ Data Loss Prevention and select the Dictionary tab. 

b. Select Create New. 

c. Set Name to: matcharound. 

d. In the Dictionary Entries table, click Create New: 

i. Set Type to keyword 

ii. Set Pattern to user 

iii. Enable Case sensitive 

iv. Click OK. 

e. Click OK. 

f. Select the newly created dictionary and click Edit. 

g. Select Edit in CLI and enter the following command: #set match-around enable end 

h. Close the CLI Console and click Cancel. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/ea231e65ea772e3a49573e4377f18235741f18f2165e0f97f40e64c919cf6068.jpg)


DLP data types can only be configured in the CLI. See step 2 of To block HTTPS upload traffic that match the DLP profile in the CLI: on page 2482. 

2. Configure the DLP dictionary: 

a. Go to Security Profiles $>$ Data Loss Prevention and select the Dictionary tab. 

b. Click Create New. 

c. Set Name to username. 

d. In the Dictionary Entries table, click Create New: 

i. Set Type to user 

ii. Click OK. 

e. Click OK. 

3. Configure the DLP sensor: 

a. Go to Security Profiles $>$ Data Loss Prevention and select the Sensor tab. 

b. Click Create New. 

c. Enter a name (user). 

d. In the Sensor Entries section, click Add. The Select Entries pane is displayed. 

e. Select Managed Locally from the dropdown menu. 

f. Select username and click Apply. 

g. Click OK to save the sensor. 

4. Configure the DLP profile: 

a. Go to Security Profiles $>$ Data Loss Prevention and select the Profile tab. 

b. Click Create New. 

c. Enter a name (keyword). 

d. In the Rules section, click Create New. 

e. Configure the following settings: 

<table><tr><td>Name</td><td>keyword</td></tr><tr><td>Data source type</td><td>Sensor</td></tr><tr><td>Sensors</td><td>user</td></tr><tr><td>Severity</td><td>Critical</td></tr><tr><td>Action</td><td>Block</td></tr><tr><td>Match Type</td><td>Message</td></tr><tr><td>Protocol</td><td>HTTP-POST</td></tr></table>

f. Click OK. 

g. Click OK to save the profile. 

5. Add the DLP profile to a firewall policy: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

b. Set the Inspection Mode to Proxy-based. 

c. In the Security Profiles section, enable DLP Profile and select keyword. 

d. Set SSL Inspection to deep-inspection to inspect HTTPS traffic. 

e. Configure the other settings, as needed. 

f. Click OK. 

# To block HTTPS upload traffic that match the DLP profile in the CLI:

# 1. Configure the DLP dictionary:

```tcl
config dlp dictionary  
edit "matcharound"  
set match-around enable  
config entries  
edit 1  
set type "keyword"  
set pattern "user"  
set ignore-case enable  
next  
end  
next 
```

# 2. Configure the DLP data type:

```txt
config dlp data-type
edit "user"
set pattern "\\b[a-zA-Z]{6,12}\b"
set verify "("<=@)\w+" set match-around "matcharound"
set look-back 13 set match-back 15
next
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/b9d2fde822bfd6e62357f60216e4c7cf3b394f45643ae156aef86249eeb7473d.jpg)


The pattern specified using the set pattern command, is designed to match any word, irrespective of case sensitivity, that contains between 6 and 12 characters. On the other hand, the pattern specified using the set verify command employs a positive lookbehind assertion. This assertion checks for the presence of the $@$ symbol preceding the word, without including it in the match. This is a feature supported in PCRE but not in Hyperscan. For a match to occur, the content must satisfy all parameters defined in the DLP Data type. 

# 3. Configure the DLP dictionary:

```tcl
config dlp dictionary  
edit "username"  
config entries  
edit 1  
set type "user"  
next  
end  
next 
```

4. Configure the DLP sensor: 

```txt
config dlp sensor  
edit "user"  
config entries  
edit 1  
set dictionary "username"  
next  
end  
next 
```

5. Configure the DLP profile: 

```tcl
config dlp profile  
edit "keyword"  
set feature-set proxy  
config rule  
edit 1  
set name "keyword"  
set severity critical  
set type message  
set proto http-post  
set filter-by sensor  
set sensor "user"  
set action block  
next  
end  
next 
```

6. Add the DLP profile to a firewall policy: 

```txt
config firewall policy  
edit 1  
set name "keyword"  
set srcintf "port2"  
set dstintf "port1"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set inspection-mode proxy  
set ssl-ssh-profile "deep-inspection"  
set dlp-profile "keyword"  
set logtraffic all  
set nat enable 
```

next end 

# Verification

1. Visit https://dlptest.ai/http-post/com. 

2. Enter any phrase that will match the DLP profile configured on the FortiGate and click Submit. Example: user: @kikinaynay 

3. Verify that the replacement message indicates the transfer attempt has been blocked. 

4. Review the log that was generated when the attempt was made to send an HTTP POST request containing sensitive keywords: 1: date=2024-05-17 time=13:12:33 eventtime=1715908352455559762 $\scriptstyle \mathbf { t } z = { \mathbf { " } } + 1 2 { \boldsymbol { \theta } } { \boldsymbol { \theta } } { \mathrm { ' } }$ " logid $=$ "0954024576" type $\Bumpeq$ "utm" subtype $^ { 1 } =$ "dlp" eventtype $^ { \ast = }$ "dlp" level ${ } = { }$ "warning" vd $=$ "root" rulei ${ \sf d } = 1$ rulename="keyword" dlpextra="Sensor 'user' matching any: ('username' $\mathbf { \lambda } = \mathbf { 1 }$ ) $\scriptstyle \mathtt { \Sigma } \mathtt { \Sigma } \mathtt { \Sigma } \mathtt { \Sigma } \mathtt { \Sigma } \mathtt { \Sigma } \mathtt { \Sigma }$ ; match." filtertype="sensor" filtercat $=$ "message" severity="critical" policyid $^ { = 1 }$ poluuid $=$ "8abe7a4e-08ae-51ef-edb0-45c05b514641" policytype $=$ "policy" sessioni $\mathtt { d } = \mathtt { 1 } 8 4 6 2$ epoch=1293108816 eventid $^ { = 1 }$ srcip=13.13.13.13 srcport=64341 srccountry="United States" srcintf="port2" srcintfrole $\Bumpeq$ "undefined" srcuuid $=$ "6e01eac6-a97d-51ed-5220-dac5db63d2ca" dstip=35.209.95.242 dstport=443 dstcountry="United States" dstintf="port1" dstintfrole $=$ "wan" dstuuid="6e01eac6-a97d-51ed-5220-dac5db63d2ca" proto ${ \boldsymbol { \mathbf { \mathit { \sigma } } } } = 6$ service $^ { 1 } =$ "HTTPS" filetype $^ { 1 } =$ "N/A" direction $\mid =$ "outgoing" action $=$ "block" hostname $=$ "dlptest.ai" url $=$ "https://dlptest.ai/http-post/" agent $=$ "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36" httpmethod="POST" referralurl="https://dlptest.ai/http-post/" profile $=$ "keyword" 

# Assign confidence levels in FortiGuard managed DLP dictionaries

Users can select a FortiGuard dictionary with varying confidence levels based on their specific requirements. 

l The high level provides maximum precision to minimize false positives. 

l The medium level balances match quantity and precision. 

l The low level captures the most matches, but may result in more false positives. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/0c54452ae65aad8a1fc6636e2a06674e45e7fbcdd9c7d799d92d8d79a48a1cae.jpg)


A valid DLP license is required to obtain the latest package. 

When applying a FortiGuard built-in dictionary to a custom sensor, the dictionary with the highest confidence level is selected by default. 

# Use case examples

In these use case examples, various Canadian Social Insurance Number (SIN) formats are tested at different confidence levels using different protocols. 

<table><tr><td rowspan="2">SIN format</td><td>Low Confidence</td><td>Medium Confidence</td><td>High Confidence</td></tr><tr><td>Matching criteria: regular expression, data validation</td><td>Matching criteria: regular expression, data validation SIN format validation</td><td>Matching criteria: regular expression, data validation, SIN format validation, Match-around data</td></tr><tr><td>815489034</td><td>match</td><td>does not match</td><td>does not match</td></tr><tr><td>193849270</td><td>match</td><td>match</td><td>does not match</td></tr><tr><td>sin# 193849270</td><td>match</td><td>match</td><td>match</td></tr></table>

# To verify that a FortiGuard dictionary with the low confidence level will block matching message through an HTTPS post:

1. Configure a DLP profile with a DLP sensor that uses the Canadian SIN card dictionary (fg-can-natl_idsin-dict) DLP dictionary with the Confidence level set to Low and then use the profile in a policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/231713ea7960d02e1c1803991e49a98add55f9a21f288e570d3dd3b6bc3b730a.jpg)


2. Test that an HTTPS message containing a SIN is blocked. DLP Test $>$ HTTPS Post can be used to send a test message. 

The message is blocked: 

DLP Policy Block Page 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/4def39e2e344dec60424280e517b6b54df947164a906542ad26f6746ef83084e.jpg)


√Success! Your DLP solution is working correctly by blocking this content. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/a37f68c5d442d96c58532f3b4617d04e306f6d0d4ce6c3630956b48ba849245c.jpg)


CLOSE 

3. Go to Log & Report $>$ Security Events and view the Data Loss Prevention logs matching the can-natl_idsin-dict-low dictionary. 

4. Check the raw logs: 

```txt
1: date=2024-05-29 time=16:55:27 eventtime=1717026926501493215 tz=-0700" logid="0954024576" type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="vdom1" ruleid=1 rulename="sensor_can_sin_low" dlpextra="Sensor 'sensor_can_sin_low' matching any: ('g-fg-can-natl_id-sin-dict-low'=1) >= 1; match." filtertype="sensor" filtercat="message" severity="medium" policyid=1 poluuid="a084e3dc-1d48-51ef-5286-940d89557186" policytype="policy" sessionid=64304 epoch=2100732550 eventid=1 srcip=10.1.100.241 srcport=34184 srccountry="Reserved" srcintf="port2" srcintfrole="undefined" srcuuid="5a9d01f6-1d48-51ef-1c5f-c5a49f106988" dstip=35.209.95.242 dstport=443 dstcountry="United States" dstintf="port1" dstintfrole="undefined" dstuuid="5a9d01f6-1d48-51ef-1c5f-c5a49f106988" proto=6 service="HTTPS" filename="N/A" direction="outgoing" action="block" hostname="dlptest.ai" url="https://dlptest.ai/https-post/" agent="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36" httpmethod="POST" referrerurl="https://dlptest.ai/https-post/" profile="customer_can_sin" 
```

# To verify that a FortiGuard dictionary with medium confidence level will block matching message through a FTPS post:

1. Configure a DLP profile with a DLP sensor that uses the Canadian SIN card dictionary (fg-can-natl_idsin-dict) DLP dictionary with the Confidence level set to Medium and then use the profile in a policy. 

2. Test that posting a file that contains 193849270 is blocked. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/fccafc583d9015bf621cf915d3ffff5d44e038a96872ad616c636a9f41ff790b.jpg)


3. Go to Log & Report $>$ Security Events and view the Data Loss Prevention logs matching the can-natl_idsin-dict-med dictionary. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/575a22eb7b2a8f0e537eab408e10061e8897ecea802f4c70abfaaeac1fdbb341.jpg)


4. Check the raw logs: 

```html
1: date=2024-05-29 time=17:43:38 eventtime=1717029818309788622 tz=-0700" logid="0954024576" type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="vdom1" ruleid=2 rulename="sensor can_sin_med" dlpextra="Sensor 'sensor can_sin_mid' matching any: ('g-fg-can-natl_id-sin-dict-med'=1) >= 1; match." FILTERtype="sensor" filtercat="file" severity="medium" policyid=1 poluuid="a084e3dc-1d48-51ef-5286-940d89557186" policytype="policy" sessionid=65893 epoch=2100732638 eventid=0 srcip=10.1.100.241 srcport=37561 srccountry="Reserved" srcintf="port2" srcintfrole="undefined" srcuuid="5a9d01f6-1d48-51ef-1c5f-c5a49f106988" dstip=172.16.200.175 dstport=33065 dstcountry="Reserved" dstintf="port1" dstintfrole="undefined" dstuuid="5a9d01f6-1d48-51ef-1c5f-c5a49f106988" proto=6 service="FTPS" filetype="unknown" direction="outgoing" action="block" filename="can_sin_med.txt" filesize=10 profile="customer_can_sin" 
```

# To verify that the FortiGuard dictionary with a high confidence level will block matching message through an SMTP post:

1. Configure a DLP profile with a DLP sensor that uses the Canadian SIN card dictionary (fg-can-natl_idsin-dict) DLP dictionary with the Confidence level set to High and then use the profile in a policy. 

2. Test that sending email with an attached file that contains sin# 193849270 is blocked. 

3. Go to Log & Report $>$ Security Events and view the Data Loss Prevention logs matching the can-natl_idsin-dict-high dictionary. 

4. Check the raw logs: 

```txt
1: date=2024-05-30 time=11:37:18 eventtime=1717094238851929893 tz=-0700" logid="0954024576" type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="vdom1" ruleid=3 rulename="sensor can_sin_high" dlpextra="Sensor 'sensor_can_sin_high' matching any: ('g-fg-can-natl_id-sin-dict-high'=1) >= 1; match." FILTERType="sensor" filtercat="file" severity="medium" policyid=1 poluuid="a084e3dc-1d48-51ef-5286-940d89557186" policytype="policy" sessionid=96838 epoch=1455065196 eventid=2 srcip=10.1.100.171 srcport=51141 srccountry="Reserved" srcintf="port2" srcintfrole="undefined" srcuuid="5a9d01f6-1d48-51ef-1c5f-c5a49f106988" dstip=172.16.200.175 dstport=25 dstcountry="Reserved" dstintf="port1" dstintfrole="undefined" dstuuid="5a9d01f6-1d48-51ef-1c5f-c5a49f106988" proto=6 service="SMTP" filetype="unknown" direction="outgoing" action="block" from="john Doe@example.com" to="smithwhite@example.com" sender="emailuser1@qa.fortinet.com" recipient="emailuser2@qa.fortinet.com" subject="Canadian SIN" attachment="yes" filename="sin.txt" filesize=70 profile="customer_CAN_sin" 
```

# FortiData labels

When FortiData and FortiGate are integrated, you can use FortiData labels for DLP processing in FortiGate proxy-based firewall policies. For information about integrating FortiData with FortiGate, see FortiData on page 118. 

FortiData is used to create labels by discovering, classifying, and labeling files with sensitive in your file storage system. See the FortiData Administration Guide for information. 

Once FortiData labels are created, you can configure DLP labels in FortiOS, reference the FortiData labels in a DLP profile, and then apply the DLP profile to a proxy-based firewall policy. 

# To use FortiData labels in FortiOS:

1. Configure a DLP label of the FortiData type: 

```tcl
config dlp label  
edit "fortidata"  
set type fortidata  
config entries  
edit 1  
set fortidata-label-name "Critical"  
next  
end  
next 
```

2. Reference the FortiData DLP label in your DLP profile: 

```tcl
config dlp profile  
edit "fortidata"  
set feature-set proxy  
config rule  
edit 1  
set proto  
set filter-by label  
set name fortidata  
set action block  
next  
end  
next 
```

3. Apply your DLP profile into a proxy-based firewall policy on your FortiGate to scan your traffic and detect any data loss based on the label of your document. 

```txt
config firewall policy edit1 setinspection-mode proxy set dlp-profilefortidata next end 
```

# Example

This example describes how to use following FortiData labels in FortiOS DLP processing: health-care, credit-card, and python-source-code. 

A file server is configured, and labels are selected in FortiData. FortiData scans the file server and applies labels to matching files. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/5f4f9b5977e5136268ce8ff501ed3ab008ce3a43ba9779370cfd8c1d719f8c43.jpg)


Following is an example FortiData file source with the labels health-care, credit-card, and python-sourcecode. Only the health-care label is visible in the screen shot: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/3e3db2699809ff9fb1e4ca5ba66404e238ef6bf0c890cafa613135b00400c037.jpg)


FortiData 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/23e7a35b758aef27509013f86f300d3a0d8cac42003d79c01dcd01f7a8ecc1eb.jpg)


adr 

min< 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/6a4dd9f6115009bfda9faa4bb81e8358998ac34d686fa13c8a7ae712a1ab731d.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/dced2228b541534e3ba7094a413176be34596ad07157c296e02b3794ec8e88a7.jpg)


nalytics Files ① 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/d9ed4513ea8b0974ea3e4c92ea118735fcd8ba7cafc499384cd3da6e2b2e648a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/b14ce5540857da69a72121e53345034a415a85dff13909cc06d67438912a4038.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/918786ca1511dc9975aaab27e1c18038b6be05ae88d2292cb3d146ba2492407d.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/5c92debd52c670e6daa6ab6e992ea3e7206010af91aaa31f836dbb56c263d135.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/75c284058b84e57fab21148d8ff826b43d6c867db12dba13d23a8b37f96e00db.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/646e743883d2e015a279e545a2e0fa5fc348c726695c8d85f2dc3d985a831ac6.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/223dd2013e4b3b8f0a3027fc67e13b554448449ab6088628829bd73c8e165a9e.jpg)


Loaded 15:53:38 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/688b6bda49b7f64919a61acad330b24fa4f533aa3c25f2fbbe7f8f544a2fe297.jpg)


The next step is to configure FortiGate to use the FortiData labels. See Configuring FortiGate to use FortiData labels on page 2490. 

With FortiData and FortiGate configured, the labels can be used for DLP processing in FortiGate policies. The results of DLP processing are described in the following example scenarios: 

l Scenario 1: FortiData error action on page 2492 

l Scenario 2: DLP action quarantine on page 2493 

l Scenario 3: DLP action monitor on page 2495 

# Configuring FortiGate to use FortiData labels

Configure the following FortiData labels in FortiOS: health-care, credit-card, and python-source-code. 

# To configure FortiGate to use FortiData labels:

1. In FortiOS, configure DLP FortiData labels: 

```txt
config dlp label  
edit "fortidata-label"  
set type fortidata  
config entries  
edit 1  
set fortidata-label-name "python-source-code"  
next  
edit 2  
set fortidata-label-name "credit-card"  
next 
```

```txt
edit 3 set fortidata-label-name "health-care" next end next end 
```

2. Configure a DLP profile: 

In this example, action is set to block, and fortidata-error-action is set to block: 

```tcl
config dlp profile
edit "fortidata-sensitive"
set feature-set proxy
config rule
edit 1
set type file
set proto http-get http-post ftp
set filter-by label
set label "fortidata-label"
set action block
next
end
set fortidata-error-action block
next 
```

3. Create a firewall policy: 

```txt
config firewall policy edit 1 set uuid 19e776e0-5c63-51f0-9d68-3053988cbc21 set srcintf "port2" set dstintf "port1" set action accept set srcaddr "all" set dstaddr "all" set srcaddr6 "all" set dstaddr6 "all" set schedule "always" set service "ALL" set utm-status enable set inspection-mode proxy set profile-protocol-options "protocol" set ssl-ssh-profile "protocols" set dlp-profile "fortidata-sensitive" set nat enable next end 
```

# Scenario 1: FortiData error action

This scenario demonstrates what happens when the FortiGate DLP profile has fortidata-error-action set to block, and the FortiData query fails. 

When the user attempts to post a PythonScript.py file through FTPS and the FortiData query fails, FortiGate blocks the attempt with an error message. 

The following screen shot shows the PythonScript.py file has been blocked: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/63497f6c48a1248ec3c8c01486941bc52bee9b913d05b3b41f5f6419699fbe9b.jpg)


A DLP log with block action is generated on FortiGate, and you can view the log in the GUI on the Log & Report $>$ Security Events $>$ Data Loss Prevention pane: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/0f5c15e16a9e1aa13bc165c13849c003d1c8995168164dc5da7fbd4b1d055053.jpg)


You can also view the log in the CLI: 

```txt
30: date=2025-07-06 time=17:55:24 eventtime=1751849724254438363 tz=-0700" logid="0956024581" type="utm" subtype="dlp" eventtype="dlp-error" level="warning" vd="vdom1" error="fortidata" dlpextra="internal_error" policyid=1 poluuid="8a20ddd4-5abf-51f0-3fcd-80a21a2eac18" policytype="policy" sessionid=3142 epoch=0 eventid=0 srcip=10.1.100.241 srcport=58837 srccountry="Reserved" srcintf="port2" srcintfrole="undefined" srcuuid="5146e274-5abf-51f0-48e4-5a4728500b83" dstip=172.16.200.175 dstport=40325 dstcountry="Reserved" dstintf="port1" dstintfrole="undefined" dstuuid="5146e274-5abf-51f0-48e4-5a4728500b83" proto=6 service="FTPS" filetype="python" direction="outgoing" action="block" filename="PythonScript.py" filesize=4493 profile="fortidata-sensitive" 
```

# Scenario 2: DLP action quarantine

This scenario demonstrates what happens when the FortiGate DLP profile has action set to quarantine-ip: 

```tcl
config dlp profile
edit "fortidata-sensitive"
set feature-set proxy
config rule
edit 1
set proto http-get http-post ftp ssh
set filter-by label
set label "fortidata-label"
set action quarantine-ip
next
end
next 
```

When the user attempts to post a PythonScript.py file through dlptest.ai that matches python-source-code FortiData label, FortiGate blocks the file and quarantines the IP: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/d4d830a6d38a1e42de04beb11b37d62efcf633b0c2527273da2f7bf16dfa5d3a.jpg)


In FortiGate, the client is banned: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/3e20d4c5ca9cccbc4d0ef59b8fac66c7540d3f72e9836648903779bd75eb00dd.jpg)


The client cannot ping the server through FortiGate: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/fa7fa936bfce0188d383eaa61577f7bba0b3b95b6fd26461dd7ff1d9e1ff8de5.jpg)


A DLP log with quarantine-ip action is generated on FortiGate, and you can view the log in the GUI on the Log & Report $>$ Security Events $>$ Data Loss Prevention pane: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/35732e3513495f5d2097b699f672be8afb694ccae77927f0ac77c1638c0114e7.jpg)


You can view the log in the CLI: 

```txt
1: date=2025-07-08 time=19:15:09 eventtime=1752027309617342049 tz=-0700" logid="0954024576" type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="vdom1" ruleid=1 dlpextra="fortidata-label" filtertype="label" filtercat="file" severity="medium" policyid=1 poluuid="19e776e0-5c63-51f0-9d68-3053988cbc21" policytype="policy" sessionid=3465 epoch=2033454601 eventid=1 srcip=10.1.100.241 srcport=37258 srccountry="Reserved" srcintf="port2" srcintfrole="undefined" srcuuid="dea915de-5c62-51f0-b993-090ad249da82" dstip=206.47.132.132 dstport=443 dstcountry="Canada" dstintf="port1" dstintfrole="undefined" dstuuid="dea915de-5c62-51f0-b993-090ad249da82" proto=6 service="HTTPS" filetype="python" direction="outgoing" action="quarantine-ip" hostname="dlptest.ai" url="https://dlptest.ai/api/upload-file" agent="Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:139.0) Gecko/20100101 Firefox/139.0" httpmethod="POST" referrurl="https://dlptest.ai/" filename="PythonScript.py" filesize=4597 profile="fortidatasensitive" 
```

# Scenario 3: DLP action monitor

This scenario demonstrates what happens when the FortiGate DLP profile has action set to monitor: 

```tcl
config dlp profile  
edit "fortidata-sensitive"  
set feature-set proxy  
config rule  
edit 1  
set proto http-get http-post ftp ssh  
set filter-by label  
set label "fortidata-label"  
set action monitor  
next  
end  
next 
```

When the user attempts to post a file (mastercard.docx) that matches a FortiData label, FortiGate passes the file through. 

User secure copy to upload the mastercard.docx file to the server: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/4accf3199eec03723221c9bce0d382dd56f1cbf7bdf74f08348d370cabf12d8c.jpg)


A DLP log with log-only action is generated on FortiGate, and you can view the log in the GUI on the Log & Report $>$ Security Events $>$ Data Loss Prevention pane 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/80cc6584d47f2299bb591926d262f8677a33f194767d73968abea555ce0b68f7.jpg)


You can view the log in the CLI: 

```html
1: date=2025-07-08 time=18:59:45 eventtime=1752026384529707336 tz=-0700" logid="0954024577" type="utm" subtype="dlp" eventtype="dlp" level="notice" vd="vdom1" ruleid=1 dlpextra="fortidata-label" FILTERtype="label" filtercat="file" severity="medium" policyid=1 poluuid="19e776e0-5c63-51f0-9d68-3053988cbc21" policytype="policy" sessionid=3045 epoch=2033454538 eventid=0 srcip=10.1.100.241 srcport=45930 srccountry="Reserved" srcinf="port2" srcintfrole="undefined" srcuuid="dea915de-5c62-51f0-b993-090ad249da82" dstip=172.16.200.175 dstport=22 dstcountry="Reserved" dstinf="port1" dstintfrole="undefined" dstuuid="dea915de-5c62-51f0-b993-090ad249da82" proto=6 service="SSH" subservice="SCP" filetype="msofficex" direction="outgoing" action="log-only" filename="mastercard.docx" filesize=12604 profile="fortidata-sensitive" 
```

# Prevent sensitive token leakage in HTTPS uploads using EDM

Exact Data Matching (EDM) enables precise matching of patterns or keywords from a predefined dataset, ensuring high accuracy. FortiGate can be configured to reference external resources containing lists of sensitive tokens, such as AWS Access Keys, JWTs (JSON Web Tokens), OAuth tokens, or other application 

secrets, that are used in your organization. These resources are dynamically synchronized and periodically updated, so any changes are automatically imported by FortiOS. 

This configuration helps prevent accidental or intentional leakage of API keys, authentication tokens, or other secrets by blocking any code snippet containing these values when users attempt to upload files to external platforms such as GitHub, GitLab, or cloud storage services. 

In this example, a file containing an AWS access token is being uploaded to an external GitHub repository using the HTTP POST method. FortiGate intercepts the traffic through deep inspection and blocks the upload because it matches the DLP profile configured on the device. This ensures that sensitive credentials, such as AWS Access Tokens, are not accidentally or intentionally leaked outside the organization. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/5fc3f7b0057e8f6683de5e02081cd7e8b996486153122edf199ca16ec2a41eeb.jpg)


# To block HTTPS upload traffic that includes AWS access tokens in the GUI:

1. 1. Ensure that Data Loss Prevention is enabled: 

a. Go to System $>$ Feature Visibility. 

b. Under Security Features, enable Data Loss Prevention. 

c. Click Apply. 

2. Create an EDM template with matching criteria: 

a. Go to Security Profiles $>$ Data Loss Prevention, select the EDM Template tab, and click Create New. 

b. Enter a name for the template, such as AWS API Tokens. 

c. Set Resource type to External feed, and set External feed URL to the location of the file on the external server, such as https://13.13.13.13/aws_api_tokens.csv. 

d. Click $+ A I I$ of these fields to pair the column index of patterns with a DLP data type. In this example, column 1 in the external resource file contains the patterns for the edm-keyword data type. 

e. Click OK. 

f. Edit the DLP EDM template and click View Entries to view the data entries in the field. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/933948592bdc85ea38fb56359260e40d61ccbd03af90df13e452ce522064f715.jpg)


3. Configure a DLP sensor for the EDM template: 

a. Go to Security Profiles $>$ Data Loss Prevention, select the Sensor tab, and click Create New. 

b. Enter a name for the DLP sensor, such as AWS API Sensor. 

c. In the Sensor Entries table, click Add. 

d. In the drop-down list, select Managed Locally. 

e. Select AWS API Tokens then click Apply. 

f. Click OK. 

4. Create a DLP profile and select the DLP sensor for the EDM template: 

a. Go to Security Profiles $>$ Data Loss Prevention, select the Profile tab, and click Create New. 

b. Enter a name for the DLP profile, such as AWS API Profile. 

c. In the Rules tables, click Create New. 

d. Enter a name for the rule, such as AWS API Rule. 

e. Configure the following, then click OK. 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Type</td><td>Sensor</td></tr><tr><td>Sensors</td><td>AWS API Sensor</td></tr><tr><td>Severity</td><td>Critical</td></tr><tr><td>Action</td><td>Block</td></tr><tr><td>Match type</td><td>File</td></tr><tr><td>File type</td><td>(leave blank)</td></tr><tr><td>Protocol</td><td>HTTP-POST</td></tr></table>

f. Click OK. 

5. Add the DLP profile to a firewall policy: 

a. Go to Policy & Objects $>$ Firewall Policy. and click Create New. 

b. Set Inspection mode to Proxy-based. 

c. Under Security Profiles, enable DLP Profile and select AWS API Profile. 

d. Set SSL inspection to deep-inspection. 

e. Configure the other settings as needed. 

f. Click OK. 

# To block HTTPS upload traffic that includes AWS access tokens in the CLI:

1. Create an EDM template with matching criteria: 

```tcl
config dlp exact-data-match  
edit "AWS API Tokens"  
set data "AWS API Tokens"  
config columns  
edit 1  
set type "edm-keyword"  
next  
end  
next 
```

2. Configure a DLP sensor for the EDM template: 

```txt
config dlp sensor  
edit "AWS API Sensor"  
config entries  
edit 1  
set dictionary "AWS API Tokens"  
next  
end  
next 
```

3. Create a DLP profile and select the DLP sensor for the EDM template: 

```tcl
config dlp profile  
edit "AWS API Profile"  
set feature-set proxy  
config rule  
edit 1  
set name "AWS API Profile"  
set severity critical  
set proto http-post  
set filter-by sensor  
set sensor "AWS API Sensor"  
set action block  
next  
end  
next 
```

4. Add the DLP profile to a firewall policy: 

```txt
config firewall policy edit1 set name"AWSTokenizerBLOCK" set srcintf"port2" set dstintf"port1" set action accept 
```

```txt
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set inspection-mode proxy  
set ssl-ssh-profile "deep-inspection"  
set dlp-profile "AWS API Profile"  
set logtraffic all  
set nat enable  
next  
end 
```

# To verify the configuration:

1. A developer attempts to upload a file containing AWS access tokens through HTTPS to github.com, and the file content matches the EDM template. 

open $\sqrt{}$ pochiya.py /Downloads   
import requests   
import json   
CLIENT_ID $=$ "your_client_id" CLIENT_secret $=$ "AKIAOBSOCR1EXAMPLEID"TOKEN_URL $=$ "https://example.com/gauth2-token" API_URL $=$ "https://api.example.com/data"   
def get_access_token(client_id, client_secret, token_url): "" Simulates obtaining an access token using the client credentials flow. In a real application, you would make an HTTP POST request to the token_url. "" payload $=$ { "grant_type": "client_creditsals", "client_id": client_id, "client_secret": client_secret, #Add any required access as other_computers 

2. FortiGate blocks the user's attempt and displays an error message: ngfw-dlp / 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/5d7e68dd6fdeb617489d62dbd54061c9bedd00e2101f612e2dcf0825711648c4.jpg)


3. FortiGate generates a DLP log: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/09d958ee2b88bc8143dc00a2d56a0ab666ddd878ad94674e4ab7ff2008371a2e.jpg)


1: date=2025-11-14 time $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ 11:51:00 eventtime $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ 1763077860331286861 tz="+1200" logid="0954024576" type="utm" subtype $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ "dlp" eventtype="dlp" leve $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ "warning" vd="root" ruleid $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ 1 rulename="AWS API Profile" dlpextra="Sensor 'AWS API Sensor' matching any: ('AWS API Tokens $^ { \prime } { = } 1$ ) $> = 1$ 1; match." filtertype $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ "sensor" filtercat $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ "file" severity $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ "critical" policyid=1 poluuid $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ "3c57da8c-c0de-51f0-6f4a-95b898d269b3" policytype $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ "policy" sessionid=28834 epoch=834063557 eventid=1 srcip=10.10.10.10 srcport=53912 srccountry $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ "United States" srcintf $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ "port2" srcintfrole $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ "undefined" srcuuid="d2f06fda-15e7-51ee-0d22-faaf5170dad2" dstip=140.82.113.21 dstport $\mathtt { = 4 4 3 }$ dstcountry $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ "United States" dstintf $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ "port1" dstintfrole $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ "undefined" dstuuid="d2f06fda-15e7-51ee-0d22-faaf5170dad2" proto $= 6$ service="HTTPS" filetype="python" direction $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ "outgoing" action="block" hostname $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ "objectsorigin.githubusercontent.com" ur $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ "https://objects-origin.githubusercontent.com/github-productionupload-manifest-file-7fdce7" agent $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:135.0) Gecko/20100101 Firefox/135.0" httpmethod="POST" referralurl="https://github.com/" filename="pochiya.py" filesize=2338 profile="AWS API Profile" 

# Virtual patching

Virtual patching is a method for mitigating vulnerability exploits against OT and IoT devices by applying patches virtually on the FortiGate. This is done in several steps: 

1. A FortiGate uses the OT Detection Signatures and Service to collect device information from OT and IoT devices that are connected to an interface. 

2. The device information is used to perform a vulnerability lookup by querying FortiGuard for devicespecific vulnerabilities and mitigation rules. 

FortiGuard returns OT virtual patching signatures and IPS signatures. 

3. The FortiGate caches the applicable signatures and mitigation rules that apply to each device. The signatures and rules are mapped to the MAC address of the device. 

4. When a virtual patching profile is applied to a firewall policy, traffic that enters the firewall policy is subject to signature matching on a per-device basis. 

a. The IPS engine uses the MAC address of the device to match any mitigation rules that should apply. 

b. If the MAC address is in the exempted list, then patching is exempted or skipped. 

c. If the signature rule is in the exempted list, then patching is also exempted or skipped for that signature. 

d. Otherwise, all applicable rules for the device will be applied. 

# OT and IoT device detection

When device detection is enabled on a LAN interface, FortiGate detects OT and IoT devices that are connected to the interface by using the OT Detection Signatures and Service. 

Device detection can be enabled in the GUI and CLI. In the GUI, go to Network $>$ Interfaces, edit a LAN interface, enable Device detection, and click OK. In the CLI: 

```txt
config system interface edit <name> set device-identification enable next end 
```

You can further refine OT and IoT device detection by excluding OT and/or IoT application control signatures in the CLI. 

```txt
config system interface edit <name> set device-identification enable set exclude-signatures {iot ot} next end 
```

# Command

# Description

device-identification {enable disable} 

Enable/disable passively gathering of device identity information about the devices on the network connected to this interface (default $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ disable). 

exclude-signatures {iot ot} 

Exclude OT and/or IoT application control signatures. This option is hidden when device-identification is disabled. 

For example, when an IoT application control signature is excluded from device detection (excludesignatures iot), IoT devices are not detected. 

When OT and IoT signatures are included in the policy interfaces, FortiGate automatically creates and applies a built-in application list to ensure relative IoT and OT device categories are active. 

A firewall policy with utm-status enabled must be configured for the LAN interface for OT and IoT device detection to occur. 

# Virtual patching profiles

A virtual patching profile can be applied to firewall policies in any direction, protecting traffic from or to the vulnerable OT and IoT devices. Virtual patching profiles can also be combined with virtual patching on NAC policies, so that vulnerable OT and IoT devices are first assigned to a protected VLAN, and then firewall policies associated with the VLAN will apply the virtual patching profile. See OT and IoT virtual patching on NAC policies on page 2513 for more information. 

The following are requirements for the virtual patching feature: 

l Purchase the appropriate OT-related license (virtual patching only applies to OT devices). See License and entitlement information for more details. 

l Enable device detection on the LAN interface. 

l Configure a firewall policy with utm-status enabled in order for device detection to occur. 

The following options can be configured in a virtual patching profile (see also OT virtual patching basic examples on page 2507): 

<table><tr><td>GUI option</td><td>CLI option</td><td>Description</td></tr><tr><td colspan="3">Basic profile settings</td></tr><tr><td>Name</td><td>name &lt;string&gt;</td><td>Enter a unique name for the profile.</td></tr><tr><td>Severity</td><td>severity {info low medium high critical}</td><td>Relative severity of the signature.</td></tr><tr><td>Action</td><td>action {pass | block}</td><td>Set the action to take for a matched device: 
• Pass/pass: allow sessions that match the profile. 
• Block/block: block sessions that match the profile (default).</td></tr><tr><td>Logging</td><td>log {enable | disable}</td><td>Enable/disable detection logging. This setting is enabled by default.</td></tr><tr><td>Comments</td><td>comment &lt;var-string&gt;</td><td>Enter a comment (optional).</td></tr><tr><td colspan="3">Virtual patching exemptions settings</td></tr><tr><td>Status</td><td>status {enable | disable}</td><td>Enable/disable the exemption.</td></tr><tr><td>MAC addresses</td><td>device &lt;mac_address1&gt;, &lt;mac_address2&gt;, ...</td><td>Select the device MAC addresses to exempt.</td></tr><tr><td>Virtual Patch Signature</td><td>rule &lt;id1&gt;, &lt;id2&gt;, ...</td><td>Select the signatures to exempt. See Virtual patching exemptions for more details.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/724a84f5a44331c7ad1f6b73ddb6012bf6f9bef68b72138c2041f576e0e5f2c2.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/c4222565be4c1296e0242f8f596c5accba1e248dbb8cf87014f714a3287840c4.jpg)


To configure virtual patching in the GUI, ensure that Virtual Patching is enabled on the System $>$ Feature Visibility page. 

# Virtual patching exemptions

Set the device MAC addresses and virtual patch signatures to exempt. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/2dd601716dd2ab6a73ba9f06fe4b348a456ce74ceb619e47046e77ba0a039e55.jpg)


# Virtual patching signatures

The Security Profiles $>$ Virtual Patching Signatures page displays all OT virtual patching signatures. When using multi-VDOM mode, the OT virtual patching signatures are displayed per VDOM. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/0ab6d4ac64c9552c0e7525ca75656b27d5f6f3effb0d9f2cbb67eb1f9cba18da.jpg)


The Dashboard $>$ Assets & Identities $>$ Assets widget displays a tooltip for detected IoT and OT vulnerabilities when hovering over the Vulnerabilities column. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/b5162ceb330b0096105cc1f401e2eca202e845d7679f4eabbd73c1366bd43930.jpg)


Clicking View IoT/OT Vulnerabilities in the tooltip displays a list of vulnerabilities retrieved from the FortiGuard API server for the device. The OT Virtual Patching Signature column includes the virtual patch signature ID that is mapped to the Vulnerability ID. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/1fc3c9ea33aa4aa11f3810aa58e7f7da1021d0e5e05b92215f0b9843a7af636c.jpg)


# License and entitlement information

If a FortiGate does not have a valid OT license, a warning message is included in top of the IoT and OT vulnerabilities tooltip (Assets widget), indicating that OT vulnerabilities will not be detected. 

In a Security Fabric, each device must have a license. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/56c2afabf1a6a69e8987f9a81857b3e0fcecb29e123b86ad5c46e353e5c03a68.jpg)


The right-side gutter of virtual patching profile pages includes information about the following: 

l Operational Technology (OT) Security Service entitlement status 

l OT Detection Definitions Package version 

l OT Virtual Patching Signatures Package version 

The System $>$ FortiGuard $>$ Subscriptions tab also includes the list of signatures under the Operational Technology (OT) Security Service entitlement. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/6b0c1e97d0ecdb558bba16713ee20e38aee3e7f33422b9b0d1a7b830d18d593e.jpg)


# OT virtual patching basic examples

This topic contains two OT virtual patching examples: a basic configuration, and configuration that uses a NAC policy. 

# Example 1: basic configuration

This example demonstrates the flow for OT virtual patching from start to finish. First, a device (10.1.100.22) goes through device detection, which matches an OT detection signature downloaded on the FortiGate. Next, known vulnerabilities and OT patch signatures for this device are mapped to its MAC address. When traffic is generated by this device, IPS scans the traffic to identify any traffic patterns that match known OT patch signatures for this device. If a match is found, traffic is blocked by the FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/b2333e65585a1cce6f881f69a054af64b6219b96c75efc7fec05f35417639547.jpg)


For demonstrative purposes, the simulated vulnerable OT device is a PC simulating web traffic from an iPad. An OT detection signature is specially crafted to match this Apple iPad traffic to the OT device category. To simulate vulnerable traffic, a test OT patch signature is used to match a generic cross-site scripting (XSS) attack over HTTP. 

# To verify the status of the OT related definitions:

1. Verify the current contracts licensed to the FortiGate: 

```csv
diagnose test update info OTDT,Mon Sep 24 17:00:00 2029 OTVP,Mon Sep 24 17:00:00 2029 
```

2. Verify the versions and status of the OT definitions: 

```txt
diagnose autoupdate versions ... 
```

```txt
OT Detect Definitions   
Version: 23.00545 signed   
Contract Expiry Date: Sun Sep 23 2029   
Last Updated using manual update on Thu Jul 20 09:40:03 2023   
Last Update Attempt: n/a   
Result: Updates Installed   
OT Patch Definitions   
Version: 23.00505 signed   
Contract Expiry Date: Sun Sep 23 2029   
Last Updated using manual update on Thu Jul 20 09:39:50 2023   
Last Update Attempt: n/a   
Result: Updates Installed   
... 
```

3. View the OT detection rules downloaded on the FortiGate. In this example, the OT detection rule ID 10000870 is a specially crafted signature to match Apple iPad traffic to the OT category: 

```yaml
get rule otdt status  
app-name: "Apple.iPad"  
id: 10000870  
category: "OT"  
cat-id: 34  
popularity: 5.low  
risk: 1.medium  
weight: 10  
shaping: 0  
protocol: 1.TCP, 9(HTTP  
vendor: 7.Apple  
technology: 0.Network-Protocol  
behavior:  
dev_cat: Other 
```

4. View the OT patch rules downloaded on the FortiGate. In this example, the OT patch rule is a specially crafted signature to match a generic XSS attack to a vulnerability: 

```txt
get rule otvp status  
rule-name: "WAP.Generic.XSS"  
rule-id: 10000684  
rev: 20.321  
date: 1653379200  
action: pass  
status: enable  
log: disable  
log-packet: disable  
severity: 2.medium  
service: TCP, HTTP  
location: server  
os: Other  
application: Other 
```

```txt
rate-count:0   
rate-duration:0   
rate-track:none   
rate-mode:continuous   
vuln_type:XSS   
CVE:20198625 
```

# To configure virtual patching in the GUI:

1. Enable device detection on port2 : 

a. Go to Network $>$ Interfaces and edit port2. 

b. In the Network section, enable Device detection. 

c. Click OK. 

2. Configure the virtual patching profile: 

a. Go to Security Profiles $>$ Virtual Patching and click Create New. 

b. Configure the following settings: 

<table><tr><td>Name</td><td>test</td></tr><tr><td>Severity</td><td>Select Info, Low, Medium, High, and Critical</td></tr><tr><td>Action</td><td>Block</td></tr><tr><td>Logging</td><td>Enable</td></tr></table>

c. Click OK. 

3. Apply the virtual patching profile to a firewall policy for traffic from port2 to port1: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

b. In the Security Profiles section, enable Virtual Patching and select the virtual patch profile (test). 

c. Set SSL Inspection to a profile that uses deep inspection profile in order to scan SSL encrypted traffic. 

d. Configure the other settings as needed. 

e. Click OK. 

# To configure virtual patching in the CLI:

1. Enable device detection on port2: 

```txt
config system interface edit "port2" set device-identification enable next end 
```

2. Configure the virtual patching profile: 

```txt
config virtual-patch profile  
edit "test"  
set comment ''  
set severity info low medium high critical 
```

```txt
set action block set log enable next end 
```

3. Apply the virtual patching profile to a firewall policy: 

```txt
config firewall policy edit 1 set srcintf"port2" set dstintf"port1" set action accept set srcaddr "all" set dstaddr "all" set schedule"always" set service "ALL" set utm-status enable set ssl-ssh-profile "custom-deep-inspection" set virtual-patch-profile "default" set nat enable next end 
```

# To test the virtual patching:

1. On the PC, generate traffic that simulates web traffic from an iPad. This traffic is generated in order for the FortiGate to perform device detection on port2. The OT detection signature 10000870 will be triggered, which considers this traffic from an OT device in this simulated scenario: 

```batch
curl 172.16.200.55 -H "User-Agent: Mozilla/5.0 (iPad; CPU OS 12_5_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/10.1.2 Mobile/15E148 Safari/604.1" 
```

A log is generated, indicating the traffic that triggered the match: 

```ini
3: date=2023-07-24 time=15:31:26 eventtime=1690237885960202460 tz=-0700" logid="1059028704"
type="utm" subtype="app-ctrl" eventtype="signature" level="information" vd="root"
appid=10000870 srcip=10.1.100.22 srccountry="Reserved" dstip=172.16.200.55
dstcountry="Reserved" srcport=51548 dstport=80 srcintf="port2" srcintfrole="undefined"
dstintf="port1" dstintfrole="undefined" proto=6 service="HTTP" direction="outgoing" policyid=1
poluuid="a3424268-1ffc-51ed-3ba9-f3a60e2271cf" policytype="policy" sessionid=7284
applist="default" action="pass" appcat="OT" app="Apple.iPad" hostname="172.16.200.55"
incidentserialno=18882457 url="//" agent="Mozilla/5.0 (iPad; CPU OS 12_5_5 like Mac OS X)
AppleWebKit/605.1.15 (KHTML, like Gecko) Version/10.1.2 Mobile/15E148 Safari/604.1"
httpmethod="GET" msg="OT: Apple.iPad" clouddevice="Vendor=Apple, Product=ipados,
Version=12.5.5, Firmware=IOS" apprisk="low" 
```

The FortiGate queries the FortiGuard OT query service with information about the OT device vendor and product. The service responds with the vulnerabilities and patch_sign_id applicable to this device. IPS caches this information in its device vulnerability database. 

2. Verify the vulnerability by device MAC and IP address: 

```txt
# diagnose user-device-store device memory vulnerability-query f2:d7:39:5d:40:21 10.1.100.22  
Got 28 vulnerabilities, response size:1792  
[Vulnerability-0]  
'vulnerability_id' = '110977'  
'severity' = '2'  
'signature' = '10000684' 
```

3. Verify the virtual patch signatures stored and enabled on the FortiGate: 

```txt
diagnoseips share listotvp_cfgcache f2:d7:39:5d:40:21 1 10000684 
```

4. Using the vulnerable device 10.1.100.22, generate vulnerable traffic to the destination server 172.16.200.55. The traffic from this IP and MAC address triggers OT patch signature 1000684 to match and is subsequently blocked by the firewall policy: 

```batch
curl -X POST http://172.16.200.55/'index.html?<javascript>' 
```

5. Verify the UTM virtual patch log that was recorded with information about the vulnerability that was virtually patched: 

```txt
execute log filter category 24  
# execute log display  
2 logs found.  
2 logs returned. 
```

```html
1: date=2023-07-20 time=16:03:00 eventtime=1689894179977743851 tz=-0700" logid="2400064600"
type="utm" subtype="virtual-patch" eventtype="virtual-patch" level="warning" vd="root"
count=medium srcip=10.1.100.22 profiletype="Reserved" dstip=172.16.200.55 direction="Reserved"
srcintfrole="port2" dstintf="undefined" dstintfrole="port1" sessionid=undefined
eventtype="12514" action="dropped" proto=6 service="HTTP" policyid=1 poluuid="a3424268-1ffc-
51ed-3ba9-f3a60e2271cf" policytype="policy" attack="WAP.Generic.XSS" srcport=47830 dstport=80
hostname="172.16.200.55" url="/index.html?<javascript>" agent="curl/7.61.1" httpmethod="POST"
direction="outgoing" attackid=10000684 
```

# Example 2: NAC policy

In this example, a NAC policy is pre-configured to detect devices with information or higher vulnerabilities, as demonstrated in OT and IoT virtual patching on NAC policies on page 2513. The NAC policy assigns the devices to vlan300. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/a8bebc6b34a110e33bd73c7abc5346533cfdbe19b4597a34b79446535c417fe5.jpg)


A virtual patching profile is created to block any vulnerabilities with low, medium, high, or critical severity. The profile is applied to a firewall policy for outbound traffic. 

# To configure virtual patching in the GUI:

1. Enable device detection on vlan300: 

a. Go to Network $>$ Interfaces and edit vlan300. 

b. In the Network section, enable Device detection. 

c. Click OK. 

2. Configure the virtual patching profile: 

a. Go to Security Profiles $>$ Virtual Patching and click Create New, or edit an existing profile. 

b. Configure the following settings: 

<table><tr><td>Name</td><td>OT_check</td></tr><tr><td>Severity</td><td>Select Info, Low, Medium, High, and Critical</td></tr><tr><td>Action</td><td>Block</td></tr><tr><td>Logging</td><td>Enable</td></tr></table>

c. Click OK. 

3. Apply the virtual patching profile to a firewall policy: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New, or edit an existing policy. 

b. In the Security Profiles section, enable Virtual Patching and select the virtual patch profile (OT_ check). 

c. Configure the other settings as needed. 

d. Click OK. 

# To configure virtual patching in the CLI:

1. Enable device detection on vlan300: 

```txt
config system interface edit "vlan300" set device-identification enable next end 
```

2. Configure the virtual patching profile: 

```txt
config virtual-patch profile edit "OT_check" set severity info low medium high critical next end 
```

3. Apply the virtual patching profile to a firewall policy: 

```tcl
config firewall policy  
edit 1  
set name "virtualpatch-policy"  
set srcintf "vlan300"  
set dstintf "port1" 
```

```txt
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set virtual-patch-profile "OT_check"  
set logtraffic all  
next  
end 
```


4. Verify the logs:


```html
execute log filter category utm-virtual-patch # execute log display 1: date=2023-06-20 time=16:21:00 eventtime=1686180059982988434 tz=-0700" logid="2400064600" type="utm" subtype="virtual-patch" eventtype="virtual-patch" level="warning" vd="root" severity="medium" srcip=10.1.100.11 srccountry="Reserved" dstip=172.16.200.55 dstcountry="Reserved" srcintf="vlan300" srcintfrole="undefined" dstintf="port1" dstintfrole="undefined" sessionid=1445 action="dropped" proto=6 service="HTTP" policyid=1 poluuid="ce6b724c-0558-51ee-e9d3-f0b8ef1c115f" policytype="policy" attack="WAP.Generic.XSS" srcport=37062 dstport=80 hostname="172.16.200.55" url="/index.html?<javascript>" agent="curl/7.61.1" httpmethod="POST" direction="outgoing" attackid=10000684 ref="http://www.fortinet.com/ids/VID10000684" incidentserialno=214959182 msg="vPatch: WAP.Generic.XSS" crscore=10 caction=16384 crlevel="medium" 
```

# OT and IoT virtual patching on NAC policies

OT and IoT virtual patching can be applied to a NAC policy by setting the category to Vulnerability and configuring the Match criteria based on severity. Devices that match the criteria can be assigned and isolated to a NAC VLAN. 

# Example

In this example, a device with a certain vulnerability severity is detected by the NAC policy on the FortiGate. Subsequently, the FortiSwitch port in which it is connected to is moved to vlan300 where traffic can be controlled for vulnerable devices. For more information about NAC policies, see Defining a FortiSwitch NAC policy in the FortiLink Administration Guide. This example assumes the vlan300 has already been configured. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/3bd5171783a187ab14a7058f80b19b692d752209d78c090fa97d010b2bf44e25.jpg)


The following settings are required for IoT device detection: 

l A valid Attack Surface Security Rating service license to download the IoT signature package. 

l Enable device detection on the LAN interface used by IoT devices. 

l In the GUI, go to Network $>$ Interfaces, edit a LAN interface, enable Device detection, and click OK. 

l In the CLI, enter: 

```txt
config system interface edit <name> set device-identification enable next end 
```

l Configure a firewall policy with utm-status enabled in order for device detection to occur. 

# To configure virtual patching on NAC policies

# 1. Configure the NAC policy:

a. Go to WiFi & Switch Controller $>$ NAC Policies and click Create New, or edit an existing policy. 

b. In the Device Patterns section, set Category to Vulnerability. 

c. Set Match to Severity is at least and select a severity level (Information is used in this example). 

d. In the Switch Controller Action section, enable Assign VLAN and select vlan300. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/b245ef8726bab687703dd2c408786135b25b818731e99c82fe086ef4967584f7.jpg)


e. Configure the other settings as needed. 

f. Click OK. 

2. Enable NAC mode on the desired FortiSwitch ports (port6 in this example): 

a. Go to WiFi & Switch Controller $>$ FortiSwitch Ports. 

b. Select port6, then right-click and set the Mode to NAC. 

3. Enable utm-status on the firewall policy that is used to control outbound internet access for vulnerable devices (vlan300 to port1). 

```txt
config firewall policy edit <name> 
```

```txt
setutm-status enable next end 
```

4. Generate traffic on the vulnerable client device. 

5. Once the NAC policy is matched, go to WiFi & Switch Controller $>$ NAC Policies to view the device matched to the policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/9ed06a105f7ad8b7356a7cc8debc025fed9e61e8abb5541293b078fd01ea502c.jpg)


The vulnerable device is also shown on Dashboards $>$ Assets & Identities in the Matched NAC Devices widget. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/ae4a33bb4191ef3d17414e106cc54c19d730e92c52725462081f2b1ff6f73dfc.jpg)


# To configure virtual patching on NAC policies in the CLI:

1. Configure the VLAN in the MAC policy: 

```txt
config switch-controller mac-policy edit "IoT" set forti-link "fortilink" set vlan "vlan300" next end 
```

2. Configure the NAC policy: 

```tcl
config user nac-policy  
edit "IoT"  
set category vulnerability  
set severity 0 1 2 3 4  
set switch-fortilink "fortilink"  
set switch-mac-policy "IoT" 
```

```txt
next end 
```

3. Enable NAC mode on the desired FortiSwitch ports: 

```txt
config switch-controller managed-switch edit "S248E**********" config ports edit "port6" set access-mode nac next end next end 
```

4. Configure a firewall policy with utm-status enabled to limit access for devices in this VLAN (vlan300). 

# SSL & SSH Inspection

Secure Sockets Layer (SSL) content scanning and inspection allows you to apply antivirus scanning, web filtering, and email filtering to encrypted traffic. You can apply SSL inspection profiles to firewall policies. 

FortiOS includes four preloaded SSL/SSH inspection profiles, three of which are read-only and can be cloned: 

l certificate-inspection 

l deep-inspection 

l no-inspection 

The custom-deep-inspection profile can be edited, or you can create your own SSL/SSH inspection profiles. 

Deep inspection (also known as SSL/SSH inspection) is typically applied to outbound policies where destinations are unknown. Depending on your policy requirements, you can configure the following: 

l Which CA certificate will be used to decrypt the SSL encrypted traffic 

l Which SSL protocols will be inspected 

l Which ports will be associated with which SSL protocols for inspection 

l Whether or not to allow invalid SSL certificates 

l Whether or not SSH traffic will be inspected 

l Which addresses or web category allowlists can bypass SSL inspection 

The following topics provide information about SSL & SSH Inspection: 

l Configuring an SSL/SSH inspection profile on page 2517 

l Certificate inspection on page 2520 

l Deep inspection on page 2523 

l Protecting an SSL server on page 2527 

l Handling SSL offloaded traffic from an external decryption device on page 2527 

l SSH traffic file scanning on page 2530 

l Redirect to WAD after handshake completion on page 2532 

l HTTP/2 support in proxy mode SSL inspection on page 2532 

l Define multiple certificates in an SSL profile in replace mode on page 2534 

l Disabling the FortiGuard IP address rating on page 2536 

l Block or allow ECH TLS connections on page 2537 

l Configuring certificate probe failure option on page 2547 

# Configuring an SSL/SSH inspection profile

The custom-deep-inspection profile can be edited or new SSL/SSH inspection profiles can be configured to be used in firewall policies. 

# To configure an SSL/SSH inspection profile in the GUI:

1. Go to Security Profiles $>$ SSL/SSH Inspection and click Create New. 

2. Configure the following settings: 

<table><tr><td>Name</td><td>Enter a unique name for the profile.</td></tr><tr><td>Comments</td><td>Enter a comment (optional).</td></tr><tr><td colspan="2">SSL Inspection Options</td></tr><tr><td>Enable SSL Inspection of</td><td>Enable SSL inspection of: 
• Multiple Clients Connecting to Multiple Servers: Use this option for generic policies where the destination is unknown. This is normally used when inspecting outbound internet traffic. Other SSL Inspection Options become available to configure if this option is selected. 
• Protecting SSL Server: Use this option when setting up a profile customized for a specific SSL server with a specific certificate. Define the certificate using the Server certificate field. See Protecting an SSL server on page 2527 for more information.</td></tr><tr><td>Inspection method</td><td>Define the inspection method: 
• SSL Certificate Inspection: Only inspects the certificate, by way of the headers up to the SSL/TLS layer, and not the contents of the traffic. Allows Encrypted Client Hello (ECH) to be allowed or blocked. 
• Full SSL Inspection: Inspects the SSL/TLS encrypted traffic payload. See Deep inspection on page 2523.</td></tr><tr><td>CA certificate</td><td>Use the dropdown menu to select one of the installed certificates for the inspection of the packets. Click Download to save the certificate.</td></tr><tr><td>Blocked certificates</td><td>Block or allow potentially malicious certificates. Select View Restricted Certificates for a detailed list of blocked certificates, including the listing reason and date.</td></tr><tr><td>Untrusted SSL certificates</td><td>Configure the action to take when a server certificate is not issued by a trusted CA.
·Allow: Allow the untrusted server certificate. This is the default value.
·Block: Block the session.
·Ignore: This option is for Full SSL inspection only. It re-signs the server certificate as trusted. When configured in the GUI for certificate inspection it has no effect and the setting is not saved. Click View Trusted CAs List to see a list of the factory bundled and user imported CAs that are trusted by the FortiGate.</td></tr><tr><td>Server certificate SNI check</td><td>Check the SNI in the hello message with the CN or SAN field in the returned server certificate:
·Enable: If it is mismatched, use the CN in the server certificate for URL filtering.
·Strict: If it is mismatched, close the connection.
·Disable: Server certificate SNI check is disabled.</td></tr><tr><td>Enforce SSL cipher compliance</td><td>Enable/disable SSL cipher compliance. This option is for Full SSL inspection only.</td></tr><tr><td>Enforce SSL negotiation compliance</td><td>Enable/disable SSL negotiation compliance. This option is for Full SSL inspection only.</td></tr><tr><td>RPC over HTTPS</td><td>Enable/disable inspection of Remote Procedure Calls (RPC) over HTTPS traffic. This option is for Full SSL inspection only.</td></tr><tr><td>MAPI over HTTPS</td><td>Enable/disable inspection of Messaging Application Programming Interface (MAPI) over HTTPS traffic.</td></tr><tr><td>Protocol Port Mapping</td><td></td></tr><tr><td>Inspect all ports</td><td>Inspect all ports with the IPS engine by enabling Inspect all ports. Choose whether to disable DNS over TLS.</td></tr><tr><td>HTTPS, SMTPS, POP3S, IMAPS, FTPS</td><td>If Inspect all ports is disabled, specify the port through which traffic will be inspected in the field next to the listed protocols. See Inspecting all ports on page 2520 for details.</td></tr><tr><td>DNS over TLS</td><td>Enable/disable inspection of DNS over TLS.</td></tr><tr><td>Encrypted Client Hello</td><td>Allow or block TLS connections that use Encrypted Client Hello (ECH).</td></tr><tr><td>HTTP/3</td><td>When Inspection method is set to SSL Certificate Inspection or HTTPS is disabled, HTTP/3 is set to Bypass and cannot be changed. When Inspection method is set to Full SSL Inspection, choose whether to Inspect, Bypass, or Block HTTP/3.</td></tr><tr><td>DNS over QUIC</td><td>Available when Inspection method is set to Full SSL Inspection. Choose whether to Inspect, Bypass, or Block DNS over QUIC.</td></tr><tr><td>Exempt from SSL Inspection</td><td>These options are for Full SSL inspection only. Use the menus in this section to specify any reputable websites, FortiGuard Web Categories, or addresses that will be exempt from SSL inspection: 
• Reputable Websites: Enable this option to exempt any websites identified by FortiGuard as reputable. 
• Web Categories: The categories of Finance and Banking, Health and Wellness, and Personal Privacy have been added by default. These categories are the most likely to have applications that will require a specific certificate. 
• Addresses: These can be any of the address objects that have an interface of any. 
• Log SSL exemptions: Enable this option to log all SSL exemptions. See Exempt web sites from deep inspection on page 2525 for more information.</td></tr><tr><td>SSH Inspection Options</td><td></td></tr><tr><td>SSH deep scan</td><td>Enable/disable SSH protocol packet deep scanning capabilities. SSH port will become available if SSH deep scan is enabled.</td></tr><tr><td>SSH port</td><td>Define what ports will search for SSH protocol packets: 
• Any: Select this option to search all traffic regardless of service or TCP/IP port for packets that conform to the SSH protocol. 
• Specify: Select this option and enter the port number to restrict the search for SSH protocol packets to the TCP/IP port number specified. This is not as comprehensive but it is easier on the performance of the firewall.</td></tr><tr><td>Common Options</td><td></td></tr><tr><td>Invalid SSL certificates</td><td>Allow or block the passing of traffic in invalid certificates. Additional common options that provide more granularity with actions for different types of invalid SSL certificates will become available if Invalid SSL certificates is set to Custom: 
• Expired certificates: Action to take when the server certificate is expired. The default action is block. 
• Revoked certificates: Action to take when the server certificate is revoked. The default action is block. 
• Validation timed-out certificates: Action to take when the server certificate validation times out. For certificate inspection, the default action is allow. For deep inspection, the default action is Keep Untrusted &amp; Allow. 
• Validation failed certificates: Action to take when the server certificate validation fails. The default action is block. 
For deep inspection, the above options have the following actions: 
• Keep Untrusted &amp; Allow: Allow the server certificate and keep it untrusted. 
• Block: Block the certificate. 
• Trust &amp; Allow: Allow the server certificate and re-sign it as trusted.</td></tr></table>

Log SSL anomalies 

Enable this feature to record and log traffic sessions containing invalid certificates. 

By default, SSL anomalies logging is enabled. Logs are generated in the UTM log type under the SSL subtype when invalid certificates are detected. 

# 3. Click OK.

# Inspecting all ports

The behavior of inspecting all ports can be different between flow and proxy mode inspection when the inspection mode is configured in a firewall policy. 

In proxy mode inspection, when deep inspection is enabled: 

l If Inspect all ports is disabled, only the ports specified in the Protocol Port Mapping section will be scanned. 

l If Inspect all ports is enabled, all ports will be scanned. 

In flow mode inspection, when deep-inspection is enabled: 

l All ports will be scanned, regardless of whether or not Inspect all ports is enabled or disabled. 

When performing certificate inspection instead of deep inspection, flow and proxy mode inspection behave the same: 

l If Inspect all ports is disabled, only the ports specified in the Protocol Port Mapping section will be scanned. 

l If Inspect all ports is enabled, all ports will be scanned. 

# Certificate inspection

FortiGate supports certificate inspection. The default configuration has a built-in certificate-inspection profile which you can use directly. When you use certificate inspection, the FortiGate only inspects the headers up to the SSL/TLS layer. 

If you do not want to deep scan for privacy reasons but you want to control web site access, you can use certificate-inspection. 

# Replacement messages for HTTPS connections

When using certificate inspection in a firewall policy, a user will encounter a block page served in HTTPS when accessing an HTTPS web page that triggers a replacement message. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/52bcdad69a90653fe8d426835d42d4a64c5669768307faf68ff7a40c4f763f97.jpg)


The replacement message can display for many reasons, such as a page being blocked by a web filter category, a page displaying a warning for a web filter category, a page requiring authentication, and so on. If you examine the certificate, it shows that the replacement page is signed by the FortiGate CA. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/63bfb2051567c7c131a4e7a2ee5d04cfbfa3ecdb52ba62a5005bfec79fd1f8fb.jpg)


For your clients to no longer see a warning message for an invalid certificate, install the respective CA certificate in the client's certificate store. 

# To download the CA certificate:

1. Go to Security Profiles $>$ SSL/SSH Inspection. 

2. Edit the SSL/SSH inspection profile that is being used in the firewall policy. 

3. Beside the CA Certificate field, click Download. 

4. Share and install this certificate on the client endpoints devices. 

By default, the SSL/SSH inspection profile uses the Fortinet_CA_SSL certificate. You can customize this certificate by changing the selection in the CA Certificate field to another certificate in the FortiGate's certificate store. 

# Inspect non-standard HTTPS ports

The built-in certificate-inspection profile is read-only and only listens on port 443. If you want to make changes, you must create a new certificate inspection profile. 

If you know the non-standard port that the web server uses, such as port 8443, you can add this port to the HTTPS field. 

# To add a port to the inspection profile in the GUI:

1. Go to Security Profiles $>$ SSL/SSH Inspection. 

2. Create a new profile, or clone the default profile. 

3. If you do no know what port is used in the HTTPS web server, under Protocol Port Mappingenable Inspect All Ports. 

If you know the port, such as port 8443, then set HTTPS to 443,8443. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/c76eee1ee258252f5eafdd83349ef8af8336aa498f3fe56c947efd40388e1438.jpg)


4. Configure the remaining setting as needed. 

5. Click OK. 

# Common options

Invalid SSL certificates can be blocked, allowed, or a different actions can be configured for the different invalid certificates types. See Configuring an SSL/SSH inspection profile on page 2517. 

# Deep inspection

You can configure address and web category allowlists to bypass SSL deep inspection. 

# Reasons for using deep inspection

While Hypertext Transfer Protocol Secure (HTTPS) offers protection on the Internet by applying Secure Sockets Layer (SSL) encryption to web traffic, encrypted traffic can be used to get around your network's normal defenses. 

For example, you might download a file containing a virus during an e-commerce session, or you might receive a phishing email containing a seemingly harmless download that, when launched, creates an encrypted session to a command and control (C&C) server and downloads malware onto your computer. Because the sessions in these attacks are encrypted, they might get past your network's security measures. 

When you use deep inspection, the FortiGate impersonates the recipient of the originating SSL session, then decrypts and inspects the content to find threats and block them. It then re-encrypts the content and sends it to the real recipient. 

Deep inspection not only protects you from attacks that use HTTPS, it also protects you from other commonly-used SSL-encrypted protocols such as SMTPS, POP3S, IMAPS, and FTPS. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/79b18c68ddfa77b46787abc9d2c5762deeb8ff67e4e790df5c8454282250db48.jpg)


# Protocol port mapping

To optimize the FortiGate’s resources, the mapping and inspection of the following protocols can be enabled or disabled: 

l HTTPS 

l SMTPS 

l POP3S 

l IMAPS 

l FTPS 

l DNS over TLS 

Each protocol has a default TCP port. The ports can be modified to inspect any port with flowing traffic. The packet headers indicate which protocol generated the packet. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/488b2cc9c3c7ea442071e860c04ed8a8233a96dd203a283ab8f4b77dedabbd12.jpg)


Protocol port mapping only works with proxy-based inspection. Flow-based inspection inspects all ports regardless of the protocol port mapping configuration. 

# Browser messages when using deep inspection

When the FortiGate re-encrypts the content, it uses a stored certificate, such as Fortinet_CA_SSL, Fortinet_ CA_Untrusted, or your own CA certificate that you uploaded. 

Because there is no Fortinet_CA_SSL in the browser trusted CA list, the browser displays an untrusted certificate warning when it receives a FortiGate re-signed server certificate. To stop the warning messages, trust the FortiGate-trusted CA Fortinet_CA_SSL and import it into your browser. 

If you still get messages about untrusted certificates after importing Fortinet_CA_SSL into your browser, it is due to Fortinet_CA_Untrusted. Never import the Fortinet_CA_Untrusted certificate into your browser. 

# To import Fortinet_CA_SSL into your browser:

1. On the FortiGate, go to Security Profiles $>$ SSL/SSH Inspection and edit the deep-inspection profile. The default CA Certificate is Fortinet_CA_SSL. 

2. Click Download and save the certificate to the management computer. 

3. On the client PC, use the Certificate Import Wizard to install the certificate into the Trusted Root Certificate Authorities store. 

If a security warning appears, select Yes to install the certificate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/263e68ea06f442029fc425de02a2711da531727c43e73c742a056a82b5c3e52f.jpg)


You can upload and distribute CA certificates using a group policy on multiple Windows devices that are part of an Active Directory. See Distribute certificates to Windows devices by using Group Policy. 

# Exempt web sites from deep inspection

If you do not want to apply deep inspection for privacy or other reasons, you can exempt the session by address, category, or allowlist. 

If you know the address of the server you want to exempt, you can exempt that address. You can exempt specific address type including IP address, IP address range, IP subnet, FQDN, wildcard-FQDN, and geography. 

If you want to exempt all bank web sites, an easy way is to exempt the Finance and Banking category, which includes all finance and bank web sites identified in FortiGuard. For information about creating and using custom local and remote categories, see Web rating override on page 2559 and External feeds on page 4364. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/8767cd4c660618b2904f1f2d0d6d586fc46598ac2b0a6a34373af8d0f3b7d94d.jpg)


If you want to exempt commonly trusted web sites, you can bypass the SSL allowlist in the SSL/SSH profile by enabling Reputable websites. The allowlist includes common web sites trusted by FortiGuard. 

# SSL version support

There are two ways to limit which SSL versions deep inspection is applied to. 

l In the global attributes: 

```txt
config system global set strong-crypto enable end 
```

l In the protocol configuration of a deep inspection profile: 

```txt
config firewall1 ssl-ssh-profile
edit <name>
    config {ssl | https | ftps}
    set min-allowed-ssl-version {ssl-3.0 | TLS-1.0 | TLS-1.1 | TLS-1.2 | TLS-1.3}
    end
next
end 
```

Enabling strong-crypto in the global attributes sets the min-allowed-ssl-version to tls-1.1 by default. 

When a session is attempted using an SSL version below the minimum allowed version, the session can be blocked (default) or allowed. 

The setting min-allowed-ssl-version is not available when the inspection status in the profile is certificate-inspection. When performing certificate inspection, the proxy is unable to negotiate with the server on the version of SSL/TLS to use. 

# To configure the action based on the SSL version used being unsupported:

```ruby
config firewall1ssl-ssh-profile edit<name> config{ssl|https|ftps|imaps|pop3s|smtps|dot} setunsupported-ssl-version{allow|block} end next   
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/a042f4173236a22d68e0d7a8cc2e73563391e9e08a62706e257159b3191be85d.jpg)


HTTPS and DOT options can enable QUIC inspection using the set quic inspect command. See DNS over QUIC and DNS over HTTP3 for transparent and local-in DNS modes on page 2245 for more information. 

# Protecting an SSL server

The Protecting SSL Server option of the SSL/SSH Inspection profile is typically applied to an inbound firewall policy for clients on the internet that access a server behind the FortiGate. FortiGate uses the server certificate of the protected server to simulate the real server, which enables FortiGate to decrypt and inspect traffic destined to the real server. Therefore, a valid server certificate must be installed on the FortiGate to enable traffic inspection. 

# To upload a server certificate into FortiGate and use that certificate in the SSL/SSH inspection profile:

1. Go to System $>$ Certificates. 

2. Select Import $>$ Local Certificate and upload the certificate. 

3. Go to Security Profiles $>$ SSL/SSH Inspection and edit or create a new profile. 

4. For Enable SSL Inspection of, select Protecting SSL Server. 

5. For Server Certificate, click the $^ +$ and select the local certificate you imported. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/72ee79bb0d90c6b1427254c292bd5751f97cd897d9f777ebfaf080ca7d78cdd3.jpg)


# 6. Click OK.

When you apply the Protecting SSL Server profile in a policy, the FortiGate will send the server certificate to the client as your server does. 

# Handling SSL offloaded traffic from an external decryption device

In scenarios where the FortiGate is sandwiched between load-balancers and SSL processing is offloaded on the external load-balancers, the FortiGate can perform scanning on the unencrypted traffic by specifying the ssl-offloaded option in firewall profile-protocol-options. This option is supported in proxy and flow mode (previous versions only supported proxy mode). 

If the FortiGate receives an AUTH TLS, PBSZ, or PROT command before receiving plain text traffic from a decrypted device, by default, it will expect encrypted traffic, determine that the traffic belongs to an abnormal protocol, and bypass the traffic. 

When the ssl-offloaded command is enabled, the AUTH TLS command is ignored, and the traffic is treated as plain text rather than encrypted data. SSL decryption and encryption are performed by the external device. 

# Sample topology

In this example, the FortiGate is between two FortiADCs and in SSL offload sandwich mode. The FortiGate receives plain text from ADC1 and forwards plain text to ADC2. There is no encrypted traffic passing through the FortiGate. 

The client sends HTTPS traffic to ADC1, which then decrypts the traffic and sends HTTP to the FortiGate. The FortiGate forwards HTTP to ADC2, and the ADC2 re-encrypts the traffic to HTTPS. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/3026d5a204645db49c75d1133b5d0f969ac433f0cc208ee284b483a3035d0e45.jpg)



To configure SSL offloading:


```txt
config firewallprofile-protocol-options edit"defaultClone" config http set ports 80 unset options unset post-lang set ssl-offloaded yes end config ftp set ports 21 set options splice set ssl-offloaded yes end config imap set ports 143 set options fragmail set ssl-offloaded yes end config pop3 set ports 110 set options fragmail set ssl-offloaded yes end config smtp set ports 25 set options fragmail splice set ssl-offloaded yes 
```

```txt
end next end 
```

# Verifying the packet captures

The ADC1 incoming port capture shows that ADC1 receives HTTPS traffic: 

<table><tr><td>No.</td><td>Time</td><td>Source</td><td>Destination</td><td>Protocol</td><td>Length</td><td>Info</td></tr><tr><td>20</td><td>8.538335</td><td>10.1.100.66</td><td>172.16.200.99</td><td>TCP</td><td>74 49818 → 443 [SVH] Seq=0 Win=64248 Len=0 MSS=1460 SACK_PERM=1 TVal=2672317962 TSecr=0 WS=128</td><td></td></tr><tr><td>21</td><td>8.538408</td><td>172.16.200.99</td><td>10.1.100.66</td><td>TCP</td><td>74 443 → 49818 [SVH, ACK] Seq=0 Ack=1 Win=28960 Len=0 MSS=1460 SACK_PERM=1 TVal=880725085 TSecr=2672317962 WS=512</td><td></td></tr><tr><td>22</td><td>8.538530</td><td>10.1.100.66</td><td>172.16.200.99</td><td>TCP</td><td>66 49818 → 443 [ACK] Seq=1 Ack=1 Win=64256 Len=0 TVal=2672317962 TSecr=880725085</td><td></td></tr><tr><td>23</td><td>8.544564</td><td>10.1.100.66</td><td>172.16.200.99</td><td>TLSv1.2</td><td>583 Client Hello</td><td></td></tr><tr><td>24</td><td>8.546120</td><td>172.16.200.99</td><td>10.1.100.66</td><td>TLSv1.2</td><td>1740 Server Hello, Certificate, Server Key Exchange, Server Hello Done</td><td></td></tr><tr><td>25</td><td>8.546279</td><td>10.1.100.66</td><td>172.16.200.99</td><td>TCP</td><td>66 49818 → 443 [ACK] Seq=518 Ack=1675 Win=63488 Len=0 TVal=2672317970 TSecr=880725093</td><td></td></tr><tr><td>26</td><td>8.547757</td><td>10.1.100.66</td><td>172.16.200.99</td><td>TLSv1.2</td><td>159 C1Ient Key Exchange, Change Cipher Spec, Encrypted Handshake Message</td><td></td></tr><tr><td>27</td><td>8.547968</td><td>172.16.200.99</td><td>10.1.100.66</td><td>TLSv1.2</td><td>117 Change Cipher Spec, Encrypted Handshake Message</td><td></td></tr><tr><td>28</td><td>8.549545</td><td>10.1.100.66</td><td>172.16.200.99</td><td>TLSv1.2</td><td>172 Application Data</td><td></td></tr><tr><td>29</td><td>8.557688</td><td>172.16.200.99</td><td>10.1.100.66</td><td>TLSv1.2</td><td>418 Application Data</td><td></td></tr><tr><td>30</td><td>8.559656</td><td>10.1.100.66</td><td>172.16.200.99</td><td>TLSv1.2</td><td>97 Encrypted Alert</td><td></td></tr><tr><td>31</td><td>8.559730</td><td>172.16.200.99</td><td>10.1.100.66</td><td>TLSv1.2</td><td>97 Encrypted Alert</td><td></td></tr></table>

The ADC1 outgoing port capture shows that ADC1 decrypts traffic and forwards HTTP traffic to the FortiGate: 

<table><tr><td>No.</td><td>Time</td><td>Source</td><td>Destination</td><td>Protocol</td><td>Length</td><td>Info</td></tr><tr><td></td><td>9.499689</td><td>10.1.100.66</td><td>172.16.200.99</td><td>TCP</td><td>74 61516 → 80 [SYN] Seq=0 Win=29200 Len=0 MSS=1460 SACK_PERM=1 TVal=361768736 TSecr=0 WS=512</td><td></td></tr><tr><td></td><td>10.5.500005</td><td>172.16.200.99</td><td>10.1.100.66</td><td>TCP</td><td>74 80 → 61516 [SYN, ACK] Seq=0 Ack=1 Win=28960 Len=0 MSS=1460 SACK_PERM=1 TVal=2517238757 TSecr=361768736 WS=512</td><td></td></tr><tr><td></td><td>11.5.500048</td><td>10.1.100.66</td><td>172.16.200.99</td><td>HTTP</td><td>143 GET / HTTP/1.1</td><td></td></tr><tr><td></td><td>12.5.507596</td><td>172.16.200.99</td><td>10.1.100.66</td><td>HTTP</td><td>389 HTTP/1.1 200 OK (text/html)</td><td></td></tr><tr><td colspan="7">&gt;Frame 9: 74 bytes on wire (592 bits), 74 bytes captured (592 bits)</td></tr><tr><td colspan="7">&gt; Ethernet II, Src: VMware_94:15:60 (00:0c:29:94:15:60), Dst: VMware_9f:87:a3 (00:0c:29:9f:87:a3)</td></tr><tr><td colspan="7">&gt; Internet Protocol Version 4, Src: 10.1.100.66, Dst: 172.16.200.99</td></tr><tr><td colspan="7">&gt; Transmission Control Protocol, Src Port: 61516, Dst Port: 80, Seq: 0, Len: 0</td></tr></table>

The FortiGate's incoming and outgoing port captures show that HTTP traffic passes through the FortiGate: 

<table><tr><td>No.</td><td>Time</td><td>Source</td><td>Destination</td><td>Protocol</td><td>Length</td><td>Info</td></tr><tr><td>54.524844</td><td>10.1.100.66</td><td>172.16.200.99</td><td>TCP</td><td colspan="3">74 61516 → 80 [SYN] Seq=0 Win=29200 Len=0 MSS=1460 SACK_PERM=1 TVal=361768736 TSecr=0 WS=512</td></tr><tr><td>64.525894</td><td>172.16.200.99</td><td>10.1.100.66</td><td>TCP</td><td colspan="3">74 80 → 61516 [SYN, ACK] Seq=0 Ack=1 Win=28960 Len=0 MSS=1460 SACK_PERM=1 TVal=2517238757 TSecr=361768736 WS=512</td></tr><tr><td>74.525194</td><td>10.1.100.66</td><td>172.16.200.99</td><td>HTTP</td><td colspan="3">143 GET / HTTP/1.1</td></tr><tr><td>84.532691</td><td>172.16.200.99</td><td>10.1.100.66</td><td>HTTP</td><td colspan="3">389 HTTP/1.1 200 OK (text/html)</td></tr><tr><td colspan="7">Frame 5: 74 bytes on wire (592 bits), 74 bytes captured (592 bits)</td></tr><tr><td colspan="7">Ethernet II, Src: VMware_94:15:60 (00:0c:29:94:15:60), Dst: VMware_9f:87:a3 (00:0c:29:9f:87:a3)</td></tr><tr><td colspan="7">Internet Protocol Version 4, Src: 10.1.100.66, Dst: 172.16.200.99</td></tr><tr><td colspan="7">Transmission Control Protocol, Src Port: 61516, Dst Port: 80, Seq: 0, Len: 0</td></tr></table>

<table><tr><td>No.</td><td>Time</td><td>Source</td><td>Destination</td><td>Protocol</td><td>Length</td><td>Info</td></tr><tr><td>13</td><td>3.688108</td><td>2.2.2.1</td><td>172.16.200.99</td><td>TCP</td><td>74 61516 → 80 [SYN] Seq-0 Win=29200 Len=0 MSS=1460 SACK_PERM=1 Tvars=361768736 TSecr=0 WS=512</td><td></td></tr><tr><td>14</td><td>3.688209</td><td>172.16.200.99</td><td>2.2.2.1</td><td>TCP</td><td>74 80 → 61516 [SYN, ACK] Seq-0 Ack=1 Win=28960 Len=0 MSS=1460 SACK_PERM=1 Tvars=2517238757 TSecr=361768736 WS=512</td><td></td></tr><tr><td>15</td><td>3.688414</td><td>2.2.2.1</td><td>172.16.200.99</td><td>HTTP</td><td>143 GET / HTTP/1.1</td><td></td></tr><tr><td>16</td><td>3.695791</td><td>172.16.200.99</td><td>2.2.2.1</td><td>HTTP</td><td>389 HTTP/1.1 200 OK (text/html)</td><td></td></tr><tr><td colspan="7">Frame 13: 74 bytes on wire (592 bits), 74 bytes captured (592 bits)Ethernet II, Src: VMware_9f:87:ad (00:0c:29:9f:87:ad), Dst: VMware_52:b2:91 (00:0c:29:52:b2:91)</td></tr><tr><td colspan="7">Ethernet II, Src: VMware_52: b2:91 (00:0c:29:52: b2:91)</td></tr><tr><td colspan="7">Internet Protocol Version 4, Src: 2.2.2.1, Dst: 172.16.200.99</td></tr><tr><td colspan="7">Transmission Control Protocol, Src Port: 61516, Dst Port: 88, Seq: 0, Len: 0</td></tr></table>

The ADC2 incoming port capture shows that the ADC2 receives HTTP traffic: 

<table><tr><td>No.</td><td>Time</td><td>Source</td><td>Destination</td><td>Protocol</td><td>Length</td><td>Info</td></tr><tr><td>1</td><td>38 11.585717</td><td>2.2.2.1</td><td>172.16.200.99</td><td>TCP</td><td colspan="2">74 61516 → 80 [SYN] Seq=0 Win=29200 Len=0 MSS=1460 SACK_PERM=1 TStval=361768736 TSecr=0 WS=512</td></tr><tr><td>2</td><td>39 11.585757</td><td>172.16.200.99</td><td>2.2.2.1</td><td>TCP</td><td colspan="2">74 80 → 61516 [SYN, ACK] Seq=0 Ack=1 Win=28960 Len=0 MSS=1460 SACK_PERM=1 TStval=2517238757 TSecr=361768736 WS=512</td></tr><tr><td>3</td><td>40 11.585012</td><td>2.2.2.1</td><td>172.16.200.99</td><td>HTTP</td><td colspan="2">143 GET / HTTP/1.1</td></tr><tr><td>4</td><td>41 11.593343</td><td>172.16.200.99</td><td>2.2.2.1</td><td>HTTP</td><td colspan="2">389 HTTP/1.1 200 OK (text/html)</td></tr><tr><td colspan="7">&gt;Frame 38: 74 bytes on wire (592 bits), 74 bytes captured (592 bits)</td></tr><tr><td colspan="7">&gt;Ethernet II, Src: VMware_9f:87:ad (00:0c:29:9f:87:ad), Dst: VMware_52:b2:91 (00:0c:29:52:b2:91)</td></tr><tr><td colspan="7">&gt;Internet Protocol Version 4, Src: 2.2.2.1, Dst: 172.16.200.99</td></tr><tr><td colspan="7">&gt;Transmission Control Protocol, Src Port: 61516, Dst Port: 80, Seq: 0, Len: 0</td></tr></table>

The ADC2 outgoing port capture shows that ADC2 forwards HTTPS traffic to the server: 

<table><tr><td>No.</td><td>Time</td><td>Source</td><td>Destination</td><td>Protocol</td><td>Length</td><td>Info</td></tr><tr><td></td><td>56 11.896674</td><td>2.2.2.1</td><td>172.16.200.99</td><td>TCP</td><td colspan="2">74 57602 → 443 [SVN] Seq=0 Win=29200 Len=0 MS=1460 SACK_PERM=1 TSVal=1423415082 TSecr=0 WS=512</td></tr><tr><td></td><td>57 11.896813</td><td>172.16.200.99</td><td>2.2.2.1</td><td>TCP</td><td colspan="2">74 443 → 57602 [SVN, ACK] Seq=0 Ack=1 Win=65160 Len=0 MS=1460 SACK_PERM=1 TSVal=1140593656 TSecr=1423415082 WS=128</td></tr><tr><td></td><td>58 11.896841</td><td>2.2.2.1</td><td>172.16.200.99</td><td>TLSv1.2</td><td colspan="2">258 Client Hello</td></tr><tr><td></td><td>59 11.896966</td><td>172.16.200.99</td><td>2.2.2.1</td><td>TCP</td><td colspan="2">66 443 → 57602 [ACK] Seq=1 Ack=193 Win=65024 Len=0 TSVal=1140593656 TSecr=1423415082</td></tr><tr><td></td><td>60 11.902562</td><td>172.16.200.99</td><td>2.2.2.1</td><td>TLSv1.2</td><td colspan="2">1514 Server Hello</td></tr><tr><td></td><td>61 11.902572</td><td>172.16.200.99</td><td>2.2.2.1</td><td>TLSv1.2</td><td colspan="2">669 Certificate, Server Key Exchange, Server Hello Done</td></tr><tr><td></td><td>62 11.902582</td><td>2.2.2.1</td><td>172.16.200.99</td><td>TCP</td><td colspan="2">66 57602 → 443 [ACK] Seq=193 Ack=2052 Win=35328 Len=0 TSVal=1423415088 TSecr=1140593661</td></tr><tr><td></td><td>63 11.903194</td><td>2.2.2.1</td><td>172.16.200.99</td><td>TLSv1.2</td><td colspan="2">159 Client Key Exchange, Change Cipher Spec, Encrypted Handshake Message</td></tr><tr><td></td><td>64 11.903415</td><td>172.16.200.99</td><td>2.2.2.1</td><td>TLSv1.2</td><td colspan="2">117 Change Cipher Spec, Encrypted Handshake Message</td></tr><tr><td></td><td>65 11.903491</td><td>2.2.2.1</td><td>172.16.200.99</td><td>TLSv1.2</td><td colspan="2">172 Application Data</td></tr><tr><td></td><td>66 11.903752</td><td>172.16.200.99</td><td>2.2.2.1</td><td>TLSv1.2</td><td colspan="2">418 Application Data</td></tr><tr><td colspan="7">&gt;Frame 58: 258 bytes on wire (2064 bits), 258 bytes captured (2064 bits)</td></tr><tr><td colspan="7">Ethernet II, Src: VMware_52:b2:9b (00:0c:29:52:b2:9b), Dst: VMware_e2:22:3b (00:0c:29:e2:22:3b)</td></tr><tr><td colspan="7">&gt;Internet Protocol Version 4, Src: 2.2.2.1, Dst: 172.16.200.99</td></tr><tr><td colspan="7">&gt;Transmission Control Protocol, Src Port: 57602, Dst Port: 443, Seq: 1, Ack: 1, Len: 192</td></tr><tr><td colspan="7">&gt;Transport Layer Security</td></tr></table>

# SSH traffic file scanning

FortiGates can buffer, scan, log, or block files sent over SSH traffic (SCP and SFTP) depending on the file size, type, or contents (such as viruses or sensitive content). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/2e1e42f756101b715f6eb9b886500fa9b268ce79416870b384744cb0029ef6c0.jpg)


This feature is supported in proxy-based inspection mode. It is currently not supported in flow-based inspection mode. 

This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxyrelated features not supported on FortiGate 2 GB RAM models on page 111 for more information. 

You can configure the following SSH traffic settings in the CLI: 

l Protocol options 

l DLP profile 

l Antivirus (profile and quarantine options) 

# To configure SSH protocol options:

config firewallprofile-protocol-options edit <name> config ssh set options{oversize clientcomfort servercomfort} set comfort-interval $<  1$ -900> set comfort-amount $<  1$ -65535> set oversize-limit $<  1$ -798> set uncompressed-oversize-limit $<  0$ -798> set uncompressed-nest-limit $<  2$ -100> set scan-bzip2{enable|disable} end next end 

# To configure SCP block and log options:

```txt
config ssh-filter profile edit <name> set block scp set log scp next end 
```

# To configure the DLP profile:

```txt
config dlp profile edit <name> set full-archive-Proto ssh set summary-proto ssh 
```

```txt
config filter edit 1 set proto ssh next end next end 
```


To configure the antivirus profile options:


```tcl
config antivirus profile  
edit <name>  
config ssh  
set av-scan {disable | block | monitor}  
set outbreak-prevention {disable | block | monitor}  
set external-blocklist {disable | block | monitor}  
set fortindr {disable | block | monitor}  
set quarantine {enable | disable}  
set archive-block {encrypted corrupted partiallycorrupted multipart nested mailbomb  
timeout unhandled}  
set archive-log {encrypted corrupted partiallycorrupted multipart nested mailbomb  
timeout unhandled}  
set emulator {enable | disable}  
end  
next  
end 
```


To configure the antivirus quarantine options:


```txt
config antivirus quarantine set drop-infected ssh set store-infected ssh set drop-machine-learning ssh set store-machine-learning ssh end 
```


To configure SCP block and log options:


```txt
config ssh-filter profile edit <name> set block scp set log scp next end 
```


To apply the ssh-filter to a policy:


```txt
config firewall policyedit <id> 
```

```txt
set utm-status enable set inspection-mode proxy set ssh-filter-profile <ssh-filter profile> next end 
```

# Redirect to WAD after handshake completion

In a proxy-based policy, the TCP connection is proxied by the FortiGate. A TCP three-way handshake can be established with the client even though the server did not complete the handshake. 

This option uses IPS to handle the initial TCP three-way handshake. It rebuilds the sockets and redirects the session back to proxy only when the handshake with the server is established. 


To enable proxy after a TCP handshake in an SSL/SSH profile:


```txt
config firewallssl-ssh-profile edit"test" confighttps setports443 setstatus certificate-inspection set proxy-after-tcp-handshake enable end next end 
```


To enable proxy after a TCP handshake in protocol options:


```txt
config firewallprofile-protocol-optionsedit"test"config httpset ports 80set proxy-after-tcp-handshake enableunset optionsunset post-langendnextend 
```

# HTTP/2 support in proxy mode SSL inspection

Security profiles in proxy mode can perform SSL inspection on HTTP/2 traffic that is secured by TLS 1.2 or 1.3 using the Application-Layer Protocol Negotiation (ALPN) extension. 

# To set the ALPN support:

```txt
config firewallssl-ssh-profileedit<profile>setsupported-alpn{all|http1-1|http2|none}nextend   
all The FortiGate forwards all ALPN extensions, except SPDY. This is the default value.   
http1-1 The FortiGate only forwards ALPN extensions that use HTTP/1.1.If the ALPN extension uses HTTP/2 or SPDY, then the FortiGate strips the ALPN header from the Client Hello.   
http2 The FortiGate only forwards ALPN extensions that use HTTP/2.If the ALPN extension uses HTTP/1.1 or SPDY, then the FortiGate strips the ALPN header from the Client Hello.   
none The FortiGate always strips the ALPN header from the Client Hello when forwarding. 
```

For example, if supported-alpn is set to http2, but the extension uses HTTP/1.1 or SPDY, the ALPN header is stripped from the Client Hello: 

l Incoming packet capture: 

tcpstream eq 0   
No. Time Source Destination Protocol Length Info   
10.1.100.66 172.16.200.99 TCP 7436872 $\rightarrow$ 443 [SYN] Seq=0 Win=64240 Len=0 MSS=1460 SACK_PERM=1 Tsval=4183749215 TSecr=0 WS=128   
2-499273346...8..172.16.200.99 10.1.100.66 TCP 74443 $\rightarrow$ 36872 [SYN, ACK] Seq=0 Ack=1 Win=14480 Len=0 MSS=1460 SACK_PERM=1 Tsval=119780 TSecr=4183749215 WS=128   
3-499273346...8..10.1.100.66 172.16.200.99 TCP 663872 $\rightarrow$ 443 [ACK] Seq=1 Ack=1 Win=64256 Len=0 Tsval=4183749215 TSecr=119780   
9-499273346...8..10.1.100.66 172.16.200.99 TLSv1.3 583 Client Hello   
10-499273346...8..172.16.200.99 10.1.100.66 TCP 66443 $\rightarrow$ 36872 [ACK] Seq=1 Ack=518 Win=15616 Len=0 Tsval=119781 TSecr=4183749221   
22-499273346...7..172.16.200.99 10.1.100.66 TLSv1.3 1514 Server Hello, Change Cipher Spec, Application Data   
23-499273346...7..172.16.200.99 10.1.100.66 TLSv1.3 1514 Application Data [TCP segment of a reassembled PDU]   
24-499273346...7..172.16.200.99 10.1.100.66 TLSv1.3 207 Application Data, Application Data   
25-499273346...7..10.1.100.66 172.16.200.99 TCP 663872 $\rightarrow$ 443 [ACK] Seq=518 Ack=3038 Win=63232 Len=0 Tsval=4183749254 TSecr=119784   
26-499273346...7..10.1.100.66 172.16.200.99 TLSv1.3 146 Change Cipher Spec, Application Data   
27-499273346...7..172.16.200.99 10.1.100.66 TLSv1.3 1184 Application Data, Application Data   
Random: bzc45d5faa1l8cfe3305959567d223edla97b73b30c8..   
Session ID Length: 32   
Session ID: a40da749db80e8b2422446c850387c837i66083ac8a8ddda..   
Cipher Suites Length: 62   
> Cipher Suites (31 suites)   
Compression Methods Length: 1   
> Compression Methods (1 method)   
Extensions Length: 373   
> Extension: ec_point��ats (len=4)   
> Extension: supported_groups (len=12)   
> Extension: next_protocol_negotiation (len=O)   
> Extension: application_layer_protocol_negotiation (len=ll)   
Type: application_layer_protocol_negotiation (I6)   
Length: 11 ALPN Extension Length: 9   
> ALPN Protocol   
ALPN string length: 8   
ALPN Next Protocol: http/1..   
> Extension: encrypt_them mac (len=O)   
> Extension: extendedMaster_secret (len=O)   
> Extension: post_handshake_auth (len=O)   
> Extension: signature Algorithms (len=4B)   
> Extension: supported Versions (len=O)   
> Extension: psk_key_exchange Modes (len=2)   
> Extension: key_share (len=3B)   
> Extension: padding (len=2B) 

l Outgoing packet capture: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/0a3a876cb0428f45d9d86f8e243240727ba4001e56490424f57bfb5157a371e4.jpg)


# Define multiple certificates in an SSL profile in replace mode

Multiple certificates can be defined in an SSL inspection profile in replace mode (Protecting SSL Server). This allows multiple sites to be deployed on the same protected server IP address, and inspection based on matching the SNI in the certificate. 

When the FortiGate receives the client and server hello messages, it will compare the server name identification (SNI) and the common name (CN) with the certificate list in the SSL profile, and use the matched certificate as a replacement. If there is no matched server certificate in the list, then the first server certificate in the list is used as a replacement. 

# Example

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/9cc8522c358ebd42e872355763f70edfc0ebebbaf08744ebf227fd376d386ccc.jpg)


To configure an SSL profile in replace mode with multiple certificates: 

```txt
config firewallssl-ssh-profileedit"multi-cert"setserver-cert-mode replace set server-cert "bbb" "aaa" 
```

```txt
next end 
```


To configure a policy that uses the SSL profile:


```txt
config firewall policy  
edit 1  
set name "multi-cert"  
set srcintf "port6"  
set dstintf "port11"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set ssl-ssh-profile "multi-cert"  
set av-profile "default"  
set webfilter-profile "default"  
set logtraffic all  
set nat enable  
next  
end 
```

# Results

If the SNI matches the CN in the certificate list in the SSL profile, then the FortiGate uses the matched server certificate. In this example, when the client accesses www.aaa.com, the FortiGate will use the aaa certificate as a replacement. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/4efe8490ce9e8413e75e56e974925a503df8e46ba298f63f64d9e697ef2fdae2.jpg)


If the SNI does not match the CN in the certificate list in the SSL profile, then the FortiGate uses the first server certificate in the list. In this example, when the client accesses www.ccc.com, because there is no certificate for www.ccc.com, the FortiGate will use the bbb certificate as a replacement. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/8a8ed402bba0afa6f79f7a7011490b4a5242e1e96bb644a4b01c37f5fcf9abcc.jpg)


# Disabling the FortiGuard IP address rating

The FortiGuard IP address rating for SSL exemptions and proxy addresses can be disabled using the sslexemption-ip-rating and address-ip-rating options. 

To disable using the FortiGuard IP address rating for SSL exemptions: 

```txt
config firewallallssl-ssh-profileedit<name>setssl-exemption-ip-rating{enable|disable}nextend 
```

To disable using the FortiGuard IP address rating for proxy addresses: 

```txt
config firewallprofile-protocol-optionsedit<name>confighttpset address-ip-rating{enable|disable}endnextend 
```

The ssl-exemption-ip-rating and address-ip-rating options are enabled by default, so when both a website domain and its IP address return different categories after being rated by FortiGuard, the IP address category takes precedence when evaluating SSL exemptions associated with the SSL inspection profile and proxy addresses associated with the proxy protocol options profile. SSL exemptions and the ssl-exemption-ip-rating option work in both inspection modes (proxy and flow). 

When the categories associated with the website domain and IP address are different, disabling the FortiGuard IP rating ensures that the FortiGuard domain category takes precedence when evaluating the preceding objects. For most websites, the domain category is valid when its IP address is unrated by 

FortiGuard. Since being unrated is considered as not having a category, the FortiGate uses the domain category as the website category. 

A website might have an IP category that differs from its domain category. If they are different, the FortiGate uses the rating weight of the IP address or domain name to determine the rating result and decision. The rating weight is hard-coded in the FortiGate and depending on the relative category weights, the FortiGate may use the IP category instead of the website category. If the ssl-exemption-ip-rating option is disabled in the SSL inspection profile, then the FortiGate uses the domain category as the website category, which ensures SSL exemption operation as intended. 

The address-ip-rating option in a proxy protocol options profile functions the same way as the sslexemption-ip-rating option. If the address-ip-rating option is disabled in a profile that is used in an explicit proxy policy that also uses a web filter profile, for HTTP or HTTPS traffic to a website that has different IP and domain categories and that matches the policy, the FortiGate will use the domain category when it evaluates categories for the web filter. 

# Block or allow ECH TLS connections

Encrypted Client Hello (ECH) is an extension to TLS that allows TLS to effectively hide information that is exposed in the unencrypted TLS ClientHello message. The ClientHello is one of the first messages sent in a TLS handshake, containing information inside the Server Name Indication (SNI) field about the destination host. By encrypting the ClientHello, this information is not exposed in plaintext. 

Using the ECH extension, the client queries DNS for the DNS record of the destination host containing the ECH configuration and public key for encrypting the ClientHello message. To prevent the identity from being exposed within the DNS query, clients usually use DoH or DoT to encrypt the DNS packets. 

With the public key returned from the DNS server, the client can encrypt the ClientHello message, now called the inner ClientHello. An outer, unencrypted ClientHello must still be present to route to the server, often a CDN, that can unpack and reroute the traffic to the final destination. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/9d005e3ea913c7b7487c12a8a17c143307c0232a1acaa7f526a5e12d831669fd.jpg)


support for inspecting TLS connections that utilize ECH is supported in both proxy and flow mode. 

# Impact on the firewall

When a FortiGate does certificate inspection, for example for web category filtering, the FortiGate relies on the SNI field in the ClientHello to accurately determine the hostname of the server it is connecting to, and then performs category filtering based on this hostname. When ECH is used, this is equivalent to looking up the encrypted SNI field in the inner ClientHello. This means that applying ECH can break certificate inspection. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/ecb68367e4b505d5a057271c3b225b10f094cfdbf7183a05bba0414782cbcaf5.jpg)


If the FortiGate is performing deep inspection, it always strips the ECH extension from an ECH, effectively forcing the client browser to use a non-ECH TLS connection. 

# Prevent ECH from affecting certificate inspection

By preventing the use of ECH, the destination hostname is not encrypted and certificate inspection can be performed accurately on the SNI on the unencrypted ClientHello. There are two ways to do this: 

1. Blocking the ClientHello that uses ECH, allowing TLS to fallback to using a plaintext ClientHello. 

2. Stripping the ECH response that is returned from the DNS server, preventing TLS from receiving the ECH encryption key to encrypt the ClientHello. 

This feature is supported in both proxy and flow inspection mode. 

# Configuration

To configure blocking/allowing ECH and filtering on the SNI string in the TLS connection in the CLI: 

```txt
config firewallssl-ssh-profile edit<name> confighttps setstatus certificate-inspection setencrypted-client-hello{block|allow} end config ech-outer-sni edit<name> set sni <string> next end next end 
```

```txt
encrypted-client-hello block/allow session based on existence of encrypted-client-hello. {block | allow} 
```

```txt
ech-outer-sni Filtering on the ClientHelloOuter Server Name Indications (SNIs) to be blocked. 
```

```txt
sni <string> ClientHelloOuter SNI to be blocked. 
```

To configure stripping ECH information from DNS responses in the CLI: 

```txt
config dnsfilter profile edit <name> set strip-ech {enable | disable} next end 
```

```txt
strip-ech {enable | disable} Enable/disable removal of the ECH service parameter from supporting DNS RRs. 
```

# To configure blocking/allowing ECH and filtering on the SNI string in the TLS connection GUI:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/0c4b1468d64db6c3d96c1305465c5cbbb38b679d71600c51a7c80b10a6ecf7bb.jpg)


Blocking/allowing ECH is only configurable in an SSL/SSH inspection profile with Inspection method set to SSL Certificate Inspection. 

1. Go to Security Profiles $>$ SSL/SSH Inspection and edit an existing profile or click Create New. 

2. Set Inspection method to SSL Certificate Inspection. 

3. Set Encrypted Client Hello to Block. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/4319deffff4f990689435cae803863d76b6958ed4616767e708507bd7b8190f4.jpg)


4. Click OK. 

SNIs cannot be configured in the GUI. 

# To configure stripping ECH information from DNS responses in the GUI:

1. Go to Security Profiles $>$ DNS Filter and edit an existing profile or click Create New. 

2. Enable Strip Encrypted Client Hello service parameters. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/793aadce04a60feba44ec00f97d9aeb944a9f2c316526455d1ab7339ed3ed96b.jpg)


# 3. Click OK.

# Examples

l Blocking TLS connections with certificate inspection when ECH is used in the TLS handshake through the FortiGate on page 2540 

l Allowing TLS connections with certificate inspection when ECH is used in the TLS handshake through the FortiGate on page 2543 

l Stripping ECH information from DoH responses on page 2545 

# Blocking TLS connections with certificate inspection when ECH is used in the TLS handshake through the FortiGate

In this example, an SSL/SSH inspection profile is configured to block TLS connections from some SNIs when ECH is used in the TLS handshake. Client messages with the outer SNI public.tls-ech.dev are blocked. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/59fca387c12d9d9c911540bc82c110cf7f0ad948c3b38d2aa45e7d2ea39a6002.jpg)


A webfilter block message will be shown when trying to connect directly to public.tls-ech.dev. Accessing the webpage tls-ech.dev, which uses public.tls-ech.dev in its outer SNI, will show that the client is not using ECH. 

# To configure blocking a TLS connection that uses ECH:

1. Configure an SSL/SSH inspection profile to block ECH and set the SNIs to match the outer SNI in the ECH message during the TLS handshake: 

```txt
config firewallssl-ssh-profile edit"block-ech" confighttps setstatus certificate-inspection setencrypted-client-hello block end config ech-outer-sni edit"cloudflare" set sni "cloudflare-ech.com" next edit"tls-ech" set sni "public.tls-ech.dev" next edit"defo.ie" set sni "cover.defo.ie" next end next end 
```

2. Apply the profile in a firewall policy: 

```txt
config firewall policy edit1 setssl-ssh-profile"block-ech" next end 
```

# To check the results:

1. In a browser, enable DNS over HTTPS. For example, in Firefox go to Settings $>$ Privacy & Security and under DNS over HTTPS enable Max Protection. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/e30c79b6629f48e8d4f4af6c9b19a7ea3323c52dac8968230d35edddaf70aba7.jpg)


2. Visit a website, such as https://public.tls-ech.dev. 

Because ECH is blocked and the outer SNI matches one of the configured SNIs, the ECH initiated by the browser is blocked. In this case, the browser shows a replacement message: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/5a8cc1f3cc1163803a7c50069ba9f988b7fcb16d243f2c2d40fd71b5810838b1.jpg)


# FORTINET Webfilter

3. An SSL log shows the blocked connection: 

```txt
2: date=2024-04-24 time=11:35:12 eventtime=1713983712769767807 tz=-0700" logid="1702062101"
type="utm" subtype="ssl" eventtype="ssl-negotiation" level="warning" vd="vdom1"
action="blocked" policyid=1 poluuid="52bd500a-01cb-51ef-2e99-70cff0e1da3b" policytype="policy"
sessionid=120849 service="HTTPS" profile="block-ech" srcip=10.1.100.143 srcport=63253
srccountry="Reserved" dstip=34.138.246.121 dstport=443 dstcountry="United States"
srcintf="port1" srcintfrole="undefined" dstintf="port3" dstintfrole="undefined"
srcuuid="fbd0def6-01ca-51ef-496f-08c90cb6b123" dstuuid="fbd0def6-01ca-51ef-496f-08c90cb6b123"
proto=6 eventssubtype="encrypted-client-hello" hostname="public.tls-ech.dev" msg="SSL"
connection is blocked." 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/3b22da85d6b5a568951c87650125a4e28f06b4bfd5d97b7a71fea3886853726f.jpg)


4. Try to visit a different website, such as tls-ech.dev, that does not match a default SNI to be blocked. The browser will initially try to establish an ECH-enabled TLS connection to public.tls-ech.dev, but that will be blocked, forcing the browser to connect to the actual website without ECH. In this case, the browser will load the actual website and not the replacement message: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/4f835095376616f3b8568812f244781cd0b89bea1473c121fe33f0db5014afa7.jpg)


# Allowing TLS connections with certificate inspection when ECH is used in the TLS handshake through the FortiGate

In this example, an SSL/SSH inspection profile is configured to allow TLS connections when ECH is used in the TLS handshake. 

# To configure allowing a TLS connection that uses ECH in the GUI:

1. Go to Security Profiles $>$ SSL/SSH Inspection and edit an existing profile or click Create New. 

2. Set Inspection method to SSL Certificate Inspection. 

3. Set Encrypted Client Hello to Allow. 

4. Click OK. 

5. Go to Policy & Objects $>$ Firewall Policy and edit an existing policy or click Create New. 

6. Set SSL inspection to the SSL/SSH Inspection profile. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/edcbfc891002a456abf9effbe24a28879042400937a62e518197e688c4d9b636.jpg)


7. Click OK. 

# To configure allowing a TLS connection that uses ECH in the CLI:

1. Configure an SSL/SSH inspection profile to block ECH and set the SNIs to match the outer SNI in the ECH message during the TLS handshake: 

```txt
config firewallssl-ssh-profile edit"allow-ech" confighttps setstatus certificate-inspection setencrypted-client-hello allow end next   
end 
```

2. Apply the profile in a firewall policy: 

```txt
config firewall policy edit1 setssl-ssh-profile"allow-ech" next end 
```

# To check the results:

1. In a browser, enable DNS over HTTPS. For example, in Firefox go to Settings $>$ Privacy & Security and under DNS over HTTPS enable Max Protection. 

2. Visit a website, such as https://public.tls-ech.dev. The ECH-enabled TLS connection is allowed through the firewall policy and the website opens: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/fbe1a72445fc02ee37fb0bca33580929e30fa85ca29fda557d3ad2e546b0be2d.jpg)


# 3. An SSL log shows the allowed connection:

```txt
2: date=2024-04-24 time=11:13:31 eventtime=1713982410688781760 tz=-0700" logid="1702062103"
type="utm" subtype="ssl" eventtype="ssl-negotiation" level="information" vd="vdom1"
action="info" policyid=1 poluuid="52bd500a-01cb-51ef-2e99-70fcf0e1da3b" policytype="policy"
sessionid=118528 service="HTTPS" profile="allow-ech" srcip=10.1.100.143 srcport=63232
srccountry="Reserved" dstip=34.138.246.121 dstport=443 dstcountry="United States"
srcintf="port1" srcintfrole="undefined" dstintf="port3" dstintfrole="undefined"
srcuuid="fbd0def6-01ca-51ef-496f-08c90cb6b123" dstuuid="fbd0def6-01ca-51ef-496f-08c90cb6b123"
proto=6 eventssubtype="encrypted-client-hello" hostname="public.tls-ech.dev" 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/d55753f2015bff7e920abe70c0b6e734f649f02149697af1c1e7d9f28cde7285.jpg)


# Stripping ECH information from DoH responses

DNS filters are used to strip ECH information from DNS responses, and force the browser to not use ECH for TLS connections. The browser relies on the ECH information from DNS over HTTPS (DoH) for ECH-enabled TLS connections. 

In this example, a client sends a DoH query to a Cloudflare DNS server. The ECH information in the DNS response is stripped. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/7f122a6b7745af193b2b64197d789d5c37e6bcdff824fd24820a023f75741a09.jpg)


1. Policy 3 performs deep inspection on DoH traffic between the browser and the DoH server (mozilla.cloudflare-dns.com). A DNS filter profile is applied that strips the ECH information from the DoH response, forcing the browser to use a non-ECH TLS connection. 

2. The browser then establishes a TLS connection through policy 1. Although policy 1 has an SSL/SSH inspection profile applied that allows ECH, ECH is not used because the ECH information from the DoH response was stripped by policy 3. 

# To configure and test stripping ECH information from DoH responses:

1. Configure the DNS filter profile that removes the ECH information: 

```txt
config dnsfilter profile edit "strip-ech-enable" set strip-ech enable next end 
```

2. Configure a firewall address: 

```txt
config firewalladdress edit"mozilla.cloudflare-dns.com" set type fqdn set fqdn"mozilla.cloudflare-dns.com." next   
end 
```

3. Configure the policies: 

```txt
config firewall policy  
edit 3  
set srcintf "port1"  
set dstintf "port3"  
set action accept  
set srcaddr "all"  
set dstaddr "mozilla.cloudflare-dns.com"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set inspection-mode proxy  
set ssl-ssh-profile "deep-inspection"  
set dnsfilter-profile "strip-ech-enable"  
set logtraffic all  
set nat enable  
next  
edit 1  
set srcintf "port1"  
set dstintf "port3"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set inspection-mode proxy  
set ssl-ssh-profile "allow-ech"  
set logtraffic all  
set nat enable  
next  
end 
```

4. In a browser, go to https://public.tls-ech.dev to see that ECH is not being used: 

# public.tls-ech.dev

# You are not using ECH. :(

Active ECH Config 

Normal Server Stale Server Config Wrong Public Name TLS 1.2 

5. The debug log will show that the ECH service parameter was removed: 

```txt
# diagnose debug application dnsproxy -1
...
[worker 0] dns_secure_filter_ETCH(-2166: Found ECH key=5
...
[worker 0] dns Secure Filter_ETCH(-2203: Removed ECH service parameter 
```

6. If the DNS filter profile is changed to disable stripping the ECH information, then the website will show that ECH is being used: 

```txt
config dnsfilter profile edit "strip-ech-enable" set strip-ech disable next end 
```

# public.tls-ech.dev

You are using ECH. :) 

Active ECH Config 

Normal Server 

Stale Server Config 

Wrong Public Name 

TLS 1.2 

# Configuring certificate probe failure option

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/cacd03d3cd28c97b1e0a50dcd8881c4ba317ec28e879619c3572b1491e046342.jpg)


The cert-probe-failure command is not available for FortiGate models with 2 GB RAM or less, including FortiGate/FortiWiFi 40F and 60F series of devices and their variants, and FortiGate-Rugged 60F (2 GB versions only). See Proxy-related features not supported on FortiGate 2 GB RAM models on page 111. 

With an SSL inspection profile configured for either certificate or deep inspection, the FortiGate performs certificate probing where it checks a server certificate before a client-server HTTPS connection is established. Certificate probe failures can occur due to issues like TCP or TLS handshake failures, misrouted traffic, or untrusted root or intermediate CA certificates. If a certificate is invalid, untrusted, or mismatched, then the FortiGate flags a certificate probe failure in the logs. 

Certificate probe failure can be allowed or blocked for HTTPS and SSL: 

```txt
config firewall1ssl-ssh-profileedit<name>confighttps 
```

```txt
set cert-probe-failure {allow | block} end config ssl set cert-probe-failure {allow | block} end next end 
```

<table><tr><td>Option</td><td>Description</td></tr><tr><td>allow</td><td>Bypass the session when unable to retrieve server&#x27;s certificate for inspection.</td></tr><tr><td>block</td><td>Block the session when unable to retrieve server&#x27;s certificate for inspection.</td></tr></table>

For cases that have increased security requirements or stringent organization security policy, certificate probe failure may need to be configured to block. cert-probe-failure is available for custom SSL deep inspection profiles. This option applies to flow mode policies and is available when inspecting all ports is disabled (set inspect-all disable). 

# Custom signatures

You can create the following custom signatures and apply them to firewall policies: 

l Application group 

l Application signature 

l IPS signature 

The following topic provides information about custom signatures: 

l Configuring custom signatures on page 2548 

l Blocking applications with custom signatures on page 2550 

l Filters for application control groups on page 2553 

l Application groups in traffic shaping policies on page 2556 

# Configuring custom signatures

IPS signatures are the basis of signature-based intrusion prevention. Every attack can be reduced to a particular string of commands or a sequence of commands and variables. See Intrusion prevention on page 2305 for more information. 

An IPS signature identifies characteristics of a packet that are unique to an attack, such as the protocol type, an option/value pair within the payload, other special aspects of the payload, or specific application options. Custom IPS signatures can be created to block, monitor, or quarantine specific traffic that is not covered by the IPS definitions list. To view the IPS definitions list: 

l Go to Security Profiles $>$ IPS Signatures. 

l Go to Security Profiles $>$ Intrusion Prevention, edit an existing IPS sensor, and click View IPS Signatures in the right-hand pane. 

l Go to System $>$ FortiGuard, in the Subscriptions $>$ Licensed tab, expand Intrusion Prevention System (IPS), and in the IPS Signatures row click Actions $>$ View List. 

An application signature identifies characteristics of a packet that is unique to an application. Custom application signatures can be used in application control profiles to block traffic from specific applications that are not covered by the application control signatures list. To view the application control signatures list: 

l Go to Security Profiles $>$ Application Signatures and select the Signature view. 

l Go to Security Profiles $>$ Application Control, edit an existing application sensor, and click View Application Signatures in the right-hand pane. 

l Go to System $>$ FortiGuard, in the Subscriptions $>$ Licensed tab, expand Firmware, VM, and base subscriptions, and in the Application Control Signatures row click Actions $>$ View List. 

Application groups can be created by selecting individual application, or by filtering by application category. The groups can then be used in firewall policies. 

For information about the syntax for building IPS and application control signatures, see the Custom IPS and Application Control Signature Syntax Guide. 

# To make the application signatures settings visible in the GUI:

1. Go to System $>$ Feature Visibility 

2. In the Security Features section, enable Application Control. 

3. Click Apply. 

# To configure custom signatures:

1. Custom application and IPS signatures can be configured: 

l To configure custom application signatures, go to Security Profiles $>$ Application Signatures and click Create New $>$ Custom Application Signature. See Blocking applications with custom signatures on page 2550 for an example. 

l To configure custom IPS signatures, go to Security Profiles $>$ IPS Signatures and click Create New. 

2. Configure the following settings: 

<table><tr><td>Name</td><td>Enter a unique name for the signature.</td></tr><tr><td>Comments</td><td>Enter a comment (optional).</td></tr><tr><td>Signature</td><td>Enter the signature.</td></tr></table>

3. Click OK. 

# To configure application groups:

1. Go to Security Profiles $>$ Application Signatures and click Create New $>$ Application Group. 

2. Configure the following settings: 

<table><tr><td>Group Name</td><td>Enter a unique name for the signature group.</td></tr><tr><td>Type</td><td>Set the application group type, either application ID or application filter. 
See Filters for application control groups on page 2553 for information about the available filters.</td></tr><tr><td>Members</td><td>Select the applications or filter to include in the group.</td></tr><tr><td>Comments</td><td>Enter a comment (optional).</td></tr></table>

# 3. Click OK.

See Application groups in traffic shaping policies on page 2556 for more information. 

# Blocking applications with custom signatures

Custom signatures can be used in application control profiles to block web traffic from specific applications, such as out of support operating systems. 

In this example, a custom signature is created to detect PCs running Windows NT 6.3 operating systems, including Windows 8.1. The signature is added to an application control profile and the action is set to block. The profile is then used in a firewall policy so that web traffic matching the signature is blocked. The logs generated by this example can be used to help identify other computers that need to be blocked. 

# To create the custom application signature:

1. Go to Security Profiles $>$ Application Signatures and click Create New $>$ Custom Application Signature. 

2. Enter a name for the custom signature, such as block_nt_6.3. 

3. Enter the Signature. In this example: 

```txt
F-SBID( --name "Windows.NT.6.3.Web.Surfing.Test"; --service HTTP; --protocol tcp; --app_cat 25; --flow from_client; --pattern !"FCT"; --pattern "Windows NT 6.3"; --no(case; --context header; --weight 40; ) 
```

This signature scans HTTP and HTTPS traffic that matches the pattern Windows NT 6.3 in its header. For blocking older versions of Windows, such as Windows XP, you would use the pattern Windows NT 5.1. An attack ID is automatically generated when the signature is created. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/36958332f0a6e2d98c37731ec5ebf62f431cafe143f9a8af5ccd4f103fde6947.jpg)


# 4. Click OK.

The signature is included in the Custom application signature section of the signature list. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/8bd840fa56273d1f4ca7d78fa500c597217048e3d7c5cf8a1339a0e14ce4f189.jpg)


# To use the signature in an application control profile:

1. Go to Security Profiles $>$ Application Control. 

2. Create a new profile, or edit an existing one. 

3. In the Application and Filter Overrides table, click Create New. 

4. Set Type to Application and Action to Block. 

5. Select the custom signature from the list, using the search feature if required. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/f04331a85a9f9d79aa69eacb622abfc8bf4ac0e10d5ff30cca1792719d8c6fa3.jpg)


6. Click OK. 

The signature is added to the table. 

7. Click OK. 

# To add the application control profile to a firewall policy:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Edit the policy that currently allows a connection from the internal network to the internet. 

3. In the Security Profiles section, enable Application Control and select the profile. 

If deep inspection is not enabled, then only HTTP traffic will be scanned. To scan HTTPS traffic, set SSL Inspection to a profile that includes deep inspection. See SSL & SSH Inspection on page 2516 for more information. 

4. Click OK. 

# Results

When a PC running one of the affected operating systems tries to connect to the internet using a web browser, a replacement message is shown. For information on customizing replacement messages, see Replacement messages on page 3809. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/bb471b39c152c4cf21932ebdde936dac9c1a3e161abb4412d2e80beec05a1ec7.jpg)


Go to Log & Report $>$ Security Events to view the web traffic that is logged for the PC that is blocked by the application signature in the Application Control card. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/18c99796a8140fef64ab2f5fe39cebe29d309d185809a7831597bb7bfc4d4807.jpg)


The raw logs can also be downloaded: 

```txt
date=2023-09-20 time=14:01:18 id=7281016160055722045 itime="2023-09-20 14:01:19" euid=3 epid=1045  
dsteuid=3 dstepid=101 logver=704012463 sfsid=7281016183678284934 type="utm" subtype="app-ctrl"  
level="warning" action="block" sessionid=139787 policyid=13 srcip=10.100.91.100  
dstip=XXX.XXX.XXX XXX srcport=7436 dstport=80 proto=6 logicid=1059028705 service="HTTP" 
```

```html
eventtime=1695243678286416491 incidentserialno=153203213 direction="outgoing" appid=6483  
srcintfrole="lan" dstintfrole="wan" applist="default" appcat="Web(Client"  
app="Windows.NET.6.3.Web.Surfing" hostname="nhl.com" url="/"/ eventtype="signature" srcintf="port3"  
dstintf="port1" msg="Web(Client: Windows.NET.6.3.Web.Surfing" tz=-0700" policytype="policy"  
srccountry="Reserved" dstcountry="United States" poluuid="645f5f78-57db-51ee-9b3a-ea49bd1203ab"  
agent="Mozilla/5.0 (Windows NT 6.3; Win64; x64; rv:109.0) Gecko/20100101 Firefox/115.0"  
httpmethod="GET" devid="FGVM02XXXXXX" vd="root" sf="fabric" dtime="2023-09-20 14:01:18"  
itetime_t=1695243679 devname="Enterprise-Core" 
```

# Filters for application control groups

When defining application groups in NGFW policy or profile mode, the following group filters are available: protocols, risk, vendor, technology, behavior, popularity, and category. 

```txt
config application group  
edit <name>  
    set type filter  
    set protocols <integer>  
    set risk <integer>  
    set vendor <id>  
    set technology <id>  
    set behavior <id>  
    set popularity <integer>  
    set category <id>  
next  
end 
```

```txt
Command Description   
protocols Application protocol filter (0 - 47, or all).   
risk Risk or impact of allowing traffic from this application to occur (1 - 5; low (1), elevated (2), medium (3), high (4), and critical (5)).   
vendor Application vendor filter (0 - 25, or all).   
technology Application technology filter: . all . 0 (network-protocol) . 1 (browser-based) . 2 (client-server) . 4 (peer-to-peer)   
behavior Application behavior filter: . all . 2 (botnet) . 3 (evasive) . 5 (excessive bandwidth) . 6 (tunneling) 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td></td><td>·9 (cloud)</td></tr><tr><td>popularity &lt;integer&gt;</td><td>Application popularity filter (1 - 5, from least to most popular).</td></tr><tr><td>category &lt;id&gt;</td><td>Application category filter: 
·2 (P2P) 
·3 (VoIP) 
·5 (video.audio) 
·6 (proxy) 
·7 (remote access) 
·8 (game) 
·12 (general interest) 
·15 (network service) 
·17 (update) 
·21 (email) 
·22 (storage backup) 
·23 (social media) 
·25 (web client) 
·26 (industrial) 
·28 (collaboration) 
·29 (business) 
·30 (cloud IT) 
·31 (mobile) 
·32 (unknown applications) 
·36 (generative AI)</td></tr></table>

# Sample configurations

In this example, a single filter (risk level 1) is configured in the application group in NGFW policy mode, so only signatures matching this filter will match the security policy. 

# To configure the application group:

```txt
config application group edit "risk_1" set type filter set risk 1 next end 
```

# To configure the security policy:

```txt
config firewall security-policy edit 1 set srcintf "port2" set dstintf "port1" 
```

```txt
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set status enable  
set schedule "always"  
set enforce-default-app-port disable  
set service "ALL"  
set app-group risk_1  
set logtraffic all  
next  
end 
```

In this example, the application group is configured so that only signatures matching both filters, category 5 (video/audio) and technology 1 (browser-based), will match the security policy. The application group can also be configured in a traffic shaping policy. 

# To configure the application group:

```txt
config application group  
edit "two"  
set type filter  
set category 5  
set technology 1  
next  
end 
```

# To configure the security policy:

```txt
config firewall security-policy edit 1 set srcintf"port2" set dstintf"port1" set srcaddr"all" set dstaddr"all" set action accept set status enable set schedule "always" set enforce-default-app-port disable set service "ALL" set app-group two set logtraffic all next end 
```

# To configure the traffic shaping policy:

```txt
config firewall shaping-policy edit 1 setip-version4 set service"ALL" 
```

```txt
set app-group two  
set dstintf port1  
set traffic-shaper "max-100"  
set traffic-shaper-reverse "max-100"  
set srcaddr "all"  
set dstaddr "all"  
next  
end 
```

# Application groups in traffic shaping policies

Application groups can be configured in traffic shaping policies. In this example, there are two traffic shaping policies: 

l Policy 1 is for traffic related to cloud applications and has high priority. 

l Policy 2 is for other traffic and has low priority. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/9ff8302309c89f535bcf87e849659f9fca368872a4bdaf679af70c0b2d1059ad.jpg)


At least one firewall policy must have application control enabled for the applications to match any policy traffic. 

# To configure a traffic shaping policy to use an application group in the GUI:

1. Configure an application group for cloud applications: 

a. Go to Security Profiles $>$ Application Signatures. 

b. Click Create New $>$ Application Group. The New Application Group page opens. 

c. Enter a name for the group, and for Type, select Application. 

d. Click the $^ +$ to add the group the members. 

New Application Group 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/3087bfda62198f378d9b0b04c6b9abcf8dd6f5bf9d0fa3fd29c4cdc5a269b30c.jpg)


e. Click OK. 

2. Create the shaping policy for the high priority cloud application traffic: 

a. Go to Policy & Objects $>$ Traffic Shaping, select the Traffic Shaping Policy tab, and click Create New. 

b. Enter the following: 

<table><tr><td>Name</td><td>For Cloud Traffic</td></tr><tr><td>Source</td><td>All</td></tr><tr><td>Destination</td><td>All</td></tr><tr><td>Service</td><td>All</td></tr><tr><td>Application</td><td>Add the Cloud.IT category and the cloud app group application group.</td></tr><tr><td>Outgoing interface</td><td>port1</td></tr><tr><td>Shared shaper</td><td>high-priority</td></tr><tr><td>Reverse shaper</td><td>high-priority</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/7284bb9d88d84e3760b4a9d90b18f926514b5e667ff08ee41c54c5017c65d03c.jpg)


c. Click OK. 

3. Create the shaping policy for the low priority other traffic: 

a. Click Create New and enter the following: 

<table><tr><td>Name</td><td>For Other Traffic</td></tr><tr><td>Source</td><td>All</td></tr><tr><td>Destination</td><td>All</td></tr><tr><td>Service</td><td>All</td></tr><tr><td>Outgoing interface</td><td>port1</td></tr><tr><td>Shared shaper</td><td>low-priority</td></tr><tr><td>Reverse shaper</td><td>low-priority</td></tr></table>

<table><tr><td colspan="3">New Traffic Shaping Policy</td></tr><tr><td colspan="3">Name For Other Traffic Status Enabled Disabled Comments Write a comment... 0/255</td></tr><tr><td colspan="3">If Traffic Matches:</td></tr><tr><td colspan="3">Source all + Destination all + Schedule ☐</td></tr><tr><td colspan="3">Service ☐ ALL + Application ☐ + URL Category +</td></tr><tr><td colspan="3">Then:</td></tr><tr><td colspan="3">Action Apply Shaper Assign Shaping Class ID Outgoing interface port1 + Shared shaper low-priority Reverse shaper low-priority Per-IP shaper ☐</td></tr><tr><td colspan="2"></td><td>OK Cancel</td></tr></table>

b. Click OK. 

# To configure a traffic shaping policy to use an application group in the CLI:

1. Configure an application group for cloud applications: 

```txt
config application group edit "cloud app group" set application 27210 36740 35944 43296 33048 next   
end 
```

2. Create the shaping policies for the high priority cloud application traffic and low priority other traffic: 

```batch
config firewall shaping-policy edit 1 set name"For Cloud Traffic" 
```

```txt
set service "ALL"  
set app-category 30  
set app-group "cloud app group"  
set.dstf "port1"  
set traffic-shaper "high-priority"  
set traffic-shaper-reverse "high-priority"  
set srcaddr "all"  
set dstaddr "all"  
next  
edit 2  
set name "For Other Traffic"  
set service "ALL"  
set dstnf "port1"  
set traffic-shaper "low-priority"  
set traffic-shaper-reverse "low-priority"  
set srcaddr "all"  
set dstaddr "all"  
next  
end 
```

# Overrides

Web filter configuration can be separated into profile configuration and profile overrides. 

You can also override web filter behavior based on the FortiGuard website categorization: 

l Use alternate categories (web rating overrides): this method manually assigns a specific website to a different Fortinet category or a locally-created category. 

l Use alternate profiles: configured users or IP addresses can use an alternative web filter profile when attempting to access blocked websites. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/554384a2288e3f38c6503e2ce5a9df730bc21d6482a5b089a8f9e19f7e94f694.jpg)


Some features of this functionality require a subscription to FortiGuard Web Filtering. 

The following topics provide information about web overrides: 

l Web rating override on page 2559 

l Using local and remote categories on page 2568 

l Web profile override on page 2570 

# Web rating override

Web rating overrides allow you to apply a category override to a URL. This overrides the original FortiGuard category for the URL with either a different FortiGuard category, a custom local category, or an external feed remote category. 

If a URL is in multiple active categories, the order of precedence is local categories, then remote categories, and then FortiGuard categories. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/1b4d079e8a03122e6a95aefbeef860474c5f2d09fc90812f02f337f4e08c6290.jpg)


Web rating override requires a FortiGuard license. 

This section includes information about override configurations and examples: 

l Configuring the category override rule on page 2560 

l Sub-category actions on page 2562 

l Category override examples on page 2563 

# Configuring the category override rule

This topic includes information about configuring following category types: 

l FortiGuard category override 

l Local category override 

l Remote category override 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/bb51b9c613910a30890d46cc00419a00d83455f0273a4c90f79daae3154a138e.jpg)


Once you have configured the category override rules, ensure that the override category is active in a web filter profile. See Sub-category actions on page 2562 for more information. 

# To create a FortiGuard category override:

1. Go to Security Profiles $>$ Web Rating Overrides and click Create New. 

2. Configure the following settings: 

<table><tr><td>URL</td><td>Enter the URL to override.</td></tr><tr><td>Lookup rating</td><td>Select to view any current Category and Sub-Category ratings.</td></tr><tr><td>Comments</td><td>Enter a comment (optional).</td></tr><tr><td>Override to</td><td></td></tr><tr><td>Category</td><td>Select a FortiGuard category, external feed remote category, or a Custom Category.</td></tr><tr><td>Sub-Category</td><td>Select a sub-category to further define the rating. If Custom Category was selected for the Category, you can select from a list of categories you created.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/432bebd042beb7a2f1804894f069c8083c5499770fc78a13dfff0ddb3943befb.jpg)


# 3. Click OK.

See Example 1: Override a FortiGuard category with another FortiGuard category on page 2563 for a sample configuration. 

# To create a custom local category override:

1. Create a custom category : 

a. Go to Security Profiles $>$ Web Rating Overrides. 

b. Click Custom Categories, then click Create New. 

c. Configure the following settings: 

```txt
Name Enter a unique name for the category. Status Enable/disable the status of the category. 
```

d. Click OK. 

2. Create a web rating override: 

a. Go to Security Profiles $>$ Web Rating Overrides and click Create New. 

b. Configure the following settings: 

```txt
URL Enter the URL to override.   
Lookup rating Select to view any current Category and Sub-Category ratings.   
Comments Enter a comment (optional).   
Override to   
Category Select Custom Category.   
Sub-Category Select the custom category that was just created. 
```

c. Click OK. 

See Example 3: Override a FortiGuard category with a custom local category on page 2567 for a sample configuration. 

# To create an external feed remote category override:

1. Go to Security Fabric $>$ External Connectors and click Create New. 

2. In the External Feeds section, click FortiGuard Category. 

3. Enter a name for the external feed. This will also be the name of the remote category. 

4. Enter the URL of external resource that contains the list of URLs that will be overridden in this remote category. 

5. Configure the remaining settings as needed, then click OK. 

See Example 2: Override a FortiGuard category with a remote category on page 2565for a sample configuration. 

# Sub-category actions

After configuring category override rules, an override category must be active in a web filter profile for it to take effect. Whether a category is active or not depends on the override method and action: 

<table><tr><td>Override method</td><td>Active category actions</td><td>Inactive category actions</td></tr><tr><td>FortiGuard categories</td><td>Monitor, Block, Warning, or率达</td><td>Allow</td></tr><tr><td>Local categories</td><td>Allow, Monitor, Block, Warning, or率达</td><td>Disable*</td></tr><tr><td>Remote categories</td><td>Allow, Monitor, Block, Warning, or率达</td><td>Disable*</td></tr></table>

*The Disable action is only available for local and remote categories by right clicking on the sub-category. The Allow action in the GUI is different for FortiGuard categories compared to local and remote categories. 

For local and remote categories, the Allow action in the GUI corresponds to the monitor action with logging disabled in the CLI: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/9ac95b0a14861576cecdf4939e3dbe952416f9fc2758e890ddd7a958c38e677b.jpg)


```txt
config webfilter profile  
edit <profile>  
    config ftgd-wf  
    config filters  
    edit 142  
    set category 142  
    set action monitor  
    set log disable  
    next 
```

```txt
end end next end 
```

For FortiGuard categories, the Allow action in the GUI corresponds to no entry in the CLI: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/15cdb23564ec63d4f6913d83a104a3b74ecf39d46ab372a1e2ed1ebefbea9bb6.jpg)


The Internet Radio and TV sub-category has ID number 75. 

```txt
config webfilter profile edit <profile> config ftgd-wf config filters end end next end 
```

This means that a FortiGuard category with the Allow action applied is effectively inactive, as there is no actual action specified in the CLI. 

See Category override examples on page 2563 for sample configurations. 

# Category override examples

This topic includes examples that overrides the original FortiGuard category: 

l Example 1: Override a FortiGuard category with another FortiGuard category on page 2563 

l Example 2: Override a FortiGuard category with a remote category on page 2565 

l Example 3: Override a FortiGuard category with a custom local category on page 2567 

# Example 1: Override a FortiGuard category with another FortiGuard category

In this example, play.google.com is overridden from its original category, Freeware and Software Download (19), to the Advertising category (17). In the web filter profile, the Advertising category is set to Block and the Freeware and Software Download category is set to Allow. 

# To configure a FortiGuard web rating override:

1. Go to Security Profiles $>$ Web Rating Overrides and click Create New. 

2. Enter the URL: play.google.com. 

3. Optionally, click Lookup rating to see what its current rating is. 

4. Set the Category and Sub-Category to an existing category that is different from the original category. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/4c327faa7ef00760bc1319f0eec71262827458dd1eab1821f2ffa769aa31f16a.jpg)


5. Click OK. 

# To apply the category in a web filter profile:

1. Go to Security Profiles $>$ Web Filter and create or edit a web filter profile. See FortiGuard filter on page 2142 for more information. 

2. Enable FortiGuard category based filter. 

3. Set the action for the Advertising category in the General Interest - Personal group to Block. 

4. Set the action for the Freeware and Software Download category in the Bandwidth Consuming group to Allow. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/1b7ff5b2c29a10eb74b7bdc35e9111b77894959892640db2d4df9cf803e98c86.jpg)


5. Configure the remaining settings required, then click OK. 

# To apply the category in firewall policy:

1. Go to Policy & Objects $>$ Firewall Policy and create or edit a policy. 

2. Configure the policy fields as required. 

3. Under Security Profiles, enable Web Filter and select the profile that you just created. 

4. Set SSL Inspection to certificate-inspection or deep-inspection. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/6dfd938e17987f4a5811b62b7358c86c68d7da8798d60ce7663985b676437ab2.jpg)


5. Enable Log Allowed Traffic. 

6. Click OK. 

# To test the filter:

1. From a Workstation behind the firewall, open a browser and browse to play.google.com. The page will be blocked by the category override. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/b2b60233e5d022dfe846145dc9f514d00da016e921b1d5e1560a5add68c3c4f4.jpg)


# FortiGuard Intrusion Prevention - Access Blocked

Web Page Blocked 

To have the rating of this web page re-evaluated please click here 

2. Go to Log & Report $>$ Security Events and select Web Filter. 

3. View the log details in the GUI, or download the log file: 

```html
date=2022-09-21 time=16:43:31 eventtime=1663803811966781540 tz=-0700" logid="0316013056" type="utm" subtype="webfilter" eventtype="ftgd_blk" level="warning" vd="root" policyid=2 sessionid=891040 srcip=192.168.2.8 srcport=50318 srcintf="port2" srcintfrole="undefined" dstip=142.251.211.238 dstport=443 dstintf="port1" dstintfrole="undefined" proto=6 service="HTTPS" hostname="play.google.com" profile="FGD-Override-FGD-Flow" action="blocked" reqty="direct" url="https://play.google.com/" sentbyte=517 rcvbyte=0 direction="outgoing" msg="URL belongs to a denied category in policy" method="domain" cat=17 catdesc="Advertising" 
```

# Example 2: Override a FortiGuard category with a remote category

In this example, play.google.com is added to an external URL category list and applied to an external feed. In the web filter profile, the remote category is set to Allow, and the original FortiGuard category (Freeware and Software Download) is set to Block. Remote categories take precedence over FortiGuard categories, so the override action for the remote category will apply. 

Delete the web rating override entry from example 1 for play.google.com before configuring this example. 

# To configure a FortiGuard external feed for remote category override:

1. Go to Security Fabric $>$ External Connectors and click Create New. 

2. In the External Feeds section, click FortiGuard Category. 

3. Enter a name for the external feed, such as Custom-Remote-FGD. This will be the name of the remote category. 

4. Enter the URL of external resource that contains the list of URLs that will be overridden to this remote category. This list will contain one entry for play.google.com. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/486d5efca59ca54214fdb008052b2f3a34e295d4f4f75ef6848ce9e3062c1367.jpg)


5. Configure the remaining settings as needed, then click OK. 

# To apply the category in a web filter profile:

1. Go to Security Profiles $>$ Web Filter and create or edit a web filter profile. See FortiGuard filter on page 2142 for more information. 

2. Enable FortiGuard category based filter. 

3. Set the action for the Custom-Remote-FGD category in the Remote Categories group to Allow. 

4. Set the action for the Freeware and Software Download category in the Bandwidth Consuming group to Block. 

5. Configure the remaining settings are required, then click OK. 

# To apply the category in firewall policy:

1. Go to Policy & Objects $>$ Firewall Policy and create or edit a policy. 

2. Configure the policy fields as required. 

3. Under Security Profiles, enable Web Filter and select the profile that you just created. 

4. Set SSL Inspection to certificate-inspection or deep-inspection. 

5. Enable Log Allowed Traffic. 

6. Click OK. 

# To test the filter:

1. From a Workstation behind the firewall, open a browser and browse to play.google.com. The page will be allowed by the remote category override. 

2. No logs are recorded because the Allow action is selected. 

# Example 3: Override a FortiGuard category with a custom local category

In this example, play.google.com is added to a custom local category. that is set to Monitor in the web filter profile. Local custom categories take precedence over both remote and FortiGuard categories, so the override action for the local category will apply. 

# To create a custom local category override:

1. Go to Security Profiles $>$ Web Rating Overrides. 

2. Click Custom Categories, then click Create New. 

3. Enter a name for the category, such as myCustomCategory, and ensure the Status is set to Enable. 

4. Click OK. 

# To create a web rating override for the custom local category:

1. Go to Security Profiles $>$ Web Rating Overrides and click Create New. 

2. Enter the URL to override. 

3. For Category, select Custom Categories and for Sub-Category select myCustomCategory. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/7b061795440ee2f38658f46797a31595c97f21b99257d8090b0ea81fc5710b1e.jpg)


4. Click OK. 

# To apply the category in a web filter profile:

1. Go to Security Profiles $>$ Web Filter and create or edit a web filter profile. See FortiGuard filter on page 2142 for more information. 

2. Enable FortiGuard category based filter. 

3. Set the action for the myCustomCategory category in the LocalCategories group to Monitor. 

4. The other actions can be left as they were at the end of example 2, Custom-Remote-FGD set to Allow and Freeware and Software Download set to Block. 

5. Configure the remaining settings are required, then click OK. 

# To apply the category in firewall policy:

1. Go to Policy & Objects $>$ Firewall Policy and create or edit a policy. 

2. Configure the policy fields as required. 

3. Under Security Profiles, enable Web Filter and select the profile that you just created. 

4. Set SSL Inspection to certificate-inspection or deep-inspection. 

5. Enable Log Allowed Traffic. 

6. Click OK. 

# To test the filter:

1. From a Workstation behind the firewall, open a browser and browse to play.google.com. The page will be allowed by the local category override. 

2. Go to Log & Report $>$ Security Events and select Web Filter. 

3. View the log details in the GUI, or download the log file: 

```txt
date=2022-09-21 time=17:17:00 eventtime=1663805820486294353 tz=-0700" logid="0317013312" type="utm" subtype="webfilter" eventtype="ftgd Allow" level="notice" vd="root" policyid=2 sessionid=893147 srcip=192.168.2.8 srcport=50417 srcintf="port2" srcintfrole="undefined" dstip=142.251.211.238 dstport=443 dstintf="port1" dstintfrole="undefined" proto=6 service="HTTPS" hostname="play.google.com" profile="FGD-Override-FGD-Flow" action="passthrough" requtype="direct" url="https://play.google.com/" sentbyte=517 rcvbyte=0 direction="outgoing" msg="URL belongs to an allowed category in policy" method="domain" cat=142 catdesc="myCustomCategory" 
```

# Using local and remote categories

For some functions, local and remote FortiGuard categories must be explicitly selected to apply. In SSL/SSH inspection profiles, custom categories must be explicitly selected to be exempt from SSL inspection. In Proxy addresses, custom categories must be explicitly selected as URL categories for them to apply. In both settings, if a URL is in multiple selected categories, the order of precedence is local categories, then remote categories, and then FortiGuard categories. 

# SSL/SSH inspection profiles

# To use local and remote categories in an SSL/SSH inspection profile to exempt them from SSL inspection in the GUI:

1. Go to Security Profiles $>$ SSL/SSH Inspection. 

2. Create a new profile or edit an existing one. 

3. Ensure that Inspection method is Full SSL Inspection. 

4. In the Exempt from SSL Inspection section, add the local and remote categories to the Web categories list . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/b5400a82440804c877965c45d661ee6d39f80e618e024b7f71cfccc539549a48.jpg)


5. Configure the remaining settings as required, then click OK. 

To use local and remote categories in an SSL/SSH inspection profile to exempt them from SSL inspection in the CLI: 

```txt
config vdom  
edit root  
config firewall ssl-ssh-profile  
edit"SSL_Inspection"  
config https  
set ports 443  
set status deep-inspection  
end  
...  
configssl-exempt  
edit1  
setfortiguard-category140  
next  
edit2  
setfortiguard-category192  
next  
end  
next  
end 
```

# Proxy addresses

To use local and remote categories in a proxy address in the GUI: 

1. Go to Policy & Objects $>$ Addresses and select Proxy $>$ Address. 

2. Click Create new or edit an existing proxy address. 

3. Set Type to URL Category. 

4. In the URL Category, add the local and remote categories. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/a696990107c7c617801df5a100f48ccf1b1a76fc106f3ff5e8fdea68c5b4e6a2.jpg)


5. Configure the remaining settings as required, then click OK. 

# To use local and remote categories in a proxy address in the CLI:

```tcl
config vdom  
edit root  
config firewall proxy-address  
edit"proxy_override"  
set type category  
set host "all"  
set category 140 192  
set color 23  
next  
end  
next 
```

# Web profile override

The following profile override methods are available: 

l Administrative override 

l Allow users to override blocked categories 

# Administrative override

Administrators can grant temporary access to sites that are otherwise blocked by a web filter profile. You can grant temporary access to a user, user group, or source IP address. You can set the time limit by selecting a date and time. The default is 15 minutes. 

When the administrative web profile override is enabled, a blocked access page or replacement message does not appear, and authentication is not required. 

# Scope range

You can choose one of the following scope ranges: 

l User: authentication for permission to override is based on whether or not the user is using a specific user account. 

l User group: authentication for permission to override is based on whether or not the user account supplied as a credential is a member of the specified user group. 

l Source IP: authentication for permission to override is based on the IP address of the computer that was used to authenticate. This would be used for computers that have multiple users. For example, if a user logs on to the computer, engages the override by using their credentials, and then logs off, anyone who logs on with an account on that computer would be using the alternate override web filter profile. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/11f064f11cd8e029a067e587a656277efdedcf5a60669ed2fbd0ba07f99d8d2f.jpg)


When you enter an IP address in the administrative override method, only individual IP addresses are allowed. 

# Differences between IP and identity-based scope

Using the IP scope does not require using an identity-based policy. 

When using the administrative override method and IP scope, you might not see a warning message when you change from using the original web filter profile to using the alternate profile. There is no requirement for credentials from the user so, if allowed, the page will just appear in the browser. 

# Configuring a web profile administrative override

This example describes how to override the webfilter profile with the webfilter_new profile. 

# To configure web profile administrative override using the GUI:

1. Go to Security Profiles $>$ Web Profile Overrides and click Create New. 

2. Configure the administrative override: 

a. For Scope Range, click Source IP. 

b. In the Source IP field, enter the IP address for the client computer (10.1.100.11 in this example). 

c. In the Original profile dropdown, select webfilter. 

d. In the New profile dropdown, select webfilter_new. 

In the Expires field, the default 15 minutes appears, which is the desired duration for this example. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/ff2c914d85c3dfb4b2ef2202733670f36686f68949536c016f73d6f22140ae01.jpg)


3. Click OK. 

# To configure web profile administrative override using the CLI:

config webfilter override edit 1 

```txt
set status enable  
set scope ip  
set old-profile "webfilter"  
set new-profile "webfilter_new"  
set expires 2021/07/30 10:14:00  
set initiator "admin"  
set ip 10.1.100.11  
next  
end 
```

# Allow users to override blocked categories

For both override methods, the scope ranges (for specified users, user groups, or IP addresses) allow sites blocked by web filtering profiles to be overridden for a specified length of time. 

But there is a difference between the override methods when the users or user group scope ranges are selected. In both cases, you would need to apply the user or user group as source in the firewall policy. With administrative override, if you do not apply the source in the firewall policy, the traffic will not match the override and will be blocked by the original profile. With the Allow users to override blocked categories setting, the traffic will also be blocked, but instead of displaying a blocking page, the following message appears: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/e4f71b0cc518506aabbc79fa50ddbe1704ca95fa9bd171f7b4b4f358e6fc85b1.jpg)


# FortiGuard Intrusion Prevention - Access Blocked

Web Filter Block Override 

username and password here to gain immediate access to the blocked webpage. If you do not have these privileges,please contact your administrator to gain access to the webpage. 

with the system. Please contact your administrator. 

When you choose the user group scope, once one user overrides, it will affect the other users in the group when they attempt to override. For example, user1 and user2 both belong to the local_user group. Once user1 successfully overrides, this will generate an override entry for the local_user group instead of one specific user. This means that if user2 logs in from another PC, they can override transparently. 

# Other features

Besides the scope, there are some other features in Allow users to override blocked categories. 

# Apply to user groups

Individual users can not be selected. You can select one or more of the user groups recognized by the FortiGate. They can be local to the system or from a third party authentication device, such as an AD server through FSSO. 

# Switch duration

Administrative override sets a specified time frame that is always used for that override. The available options are: 

l Predefined: the value entered is the set duration (length of time in days, hours, or minutes) that the override will be in effect. If the duration variable is set to 15 minutes, the length of the override will always be 15 minutes. The option will be visible in the override message page, but the setting will be grayed out. 

l Ask: the user has the option to set the override duration once it is engaged. The user can set the duration in terms of days, hours, or minutes. 

# Creating a web profile users override

This example describes how to allow users in the local_group to override the webfilter_new profile. 

# To allow users to override blocked categories using the GUI:

1. Go to Security Profiles $>$ Web Filter and click Create New. 

2. Enter a name for the profile. 

3. Enable Allow users to override blocked categories. 

4. Configure the web filter profile: 

a. Click the Groups that can override field, and select a group (local_group in this example). 

b. Click the Profile Name field, and select the webfilter_new profile. 

c. For the Switch applies to field, click IP. 

d. For the Switch Duration field, click Predefined. The default 15 minutes appears, which is the desired duration for this example. 

e. Configure the rest of the profile as needed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/80a5aff11449b0816806bb95f5dc938c2d6fcc516981a59e9f941a9b549b00de.jpg)


5. Click OK. 

# Using the ask feature

This option is only available in Allow users to override blocked categories is enabled. It configures the message page to have the user choose which scope they want to use. Normally on the message page, the scope options are grayed out and not editable. In the following example, the Scope is predefined with IP. 

Web Filter Block Override 

If youhavebeengrantedoverdecreationprivilegesbyyouradministratoyucanenteryouruseraeandpasswodheretognmediate accesstothebockedweb-page.Ifyoudoothavetheseprivilegespleasecontactyouradministraortogainaccsstotheweb-page. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/05d2f981cf4756de2d862d14447d091962a75852ef7731ea1b7298b2b727da02.jpg)


When the ask option is enabled (through the Switch applies to field in the GUI), the Scope dropdown is editable. Users can choose one of the following: 

l User 

l User group 

l IP 

Web Filter Block Override 

Ifyouhavebeengrantedoverdecreationprivilegesbyyouradministratoyucanenteryouruserameandpasswoderetoganmedate aess totheblocked web-page.Ifyoudonothavetheseprivileges,pleasecontactyouradministratortogainaccesstotheweb-page. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/da35c3de68f5043d22181f975eb3b38e556a714edc544b08a7579fe63922781c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/117aa7cea237262d59de91eca6b617792cf54eb468f296fbc6f2e9c00b8d0b07.jpg)


User and User Group are only available when there is a user group in the firewall policy. You must specify a user group as a source in the firewall policy so the scope includes User and User Group; otherwise, only the IP option will be available. 

# IP ban

The FortiGate IP ban feature is a powerful tool for network security. It allows the system to block traffic originating from specific IP addresses that are deemed potentially harmful by the system administrator. 

When an IP address is banned, any active connections originating from the banned IP address are immediately terminated. Any subsequent connection attempts are rejected by the Kernel’s packet filter, further fortifying the network’s security. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/2fc0cad6368a9d38222e0ddb358fc3ef2490595bdf29a958a3f3326d5c3b59c8.jpg)


Checks for IP bans are carried out only if there is a corresponding firewall policy with an ACCEPT action. If a match is found, the action is then altered to DENY. In scenarios where there is no matching policy, the connection is refused due to the implicit deny rule that is in effect. 

Several methods can be used to ban IP addresses: 

l FortiView Source: This method allows you to ban an IP address directly from the FortiView Sources monitor. See To ban an IP address for more information. 

l IP ban: Administrators can configure an automation stitch with the IP Ban action, using a trigger such as a Compromised Host or an Incoming Webhook. When the automation is triggered, the client PC is quarantined. See Actions on page 4196 and Incoming Webhook Quarantine stitch on page 4169 for more information. The Automation Stitch feature can also be used to configure IP bans from other fabric devices. 

l Command line interface (CLI): For those who prefer using command line, IP ban can be added with the CLI. See IP ban using the CLI on page 2575 for more information. 

l Security profiles: Most security profiles include a mechanism to ban a source IP address. See IP ban using security profiles on page 2576 for more information. 

l DoS policy: A Denial of Service (DoS) policy can be used to block any further traffic from a source IP address that is considered a malicious actor. See DoS policy on page 1745 for more information. 

Additionally, administrators can control whether the banned IP list remains intact through a power cycle. See Configuring the persistency for a banned IP list on page 2579 for more information. 

# IP ban using the CLI

Administrators can use the following command to manage the banned IP address list: 

```txt
diagnose user banned-ip {list | add | delete | clear | stat} 
```

<table><tr><td>Option</td><td>Description</td></tr><tr><td>list</td><td>List banned IPs.</td></tr><tr><td>add</td><td>Add banned IP address.</td></tr><tr><td>delete</td><td>Delete banned IP address.</td></tr><tr><td>clear</td><td>Clear all banned IP addresses.</td></tr><tr><td>stat</td><td>Statistics</td></tr></table>

# To add an IP address to the ban list:

```markdown
# diagnose user banned-ip add <src4 | src6> <src-ipv4 | src-ipv6> <-expiry> <admin | dlp | ips | av | dos | app> 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/8bb2eba89254da37ed0702b143ee7d49b8850abae52b650bf1f020140f6ce443.jpg)


Setting the expiry time to 0 results in an indefinite expiry time. If this is combined with the banned-ip-persistency (either permanent-only or all), the ban becomes permanent. 

# Example

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/fbe100f770b4f7f4369036ffe5032c20263e1296f21a391bafaa0059990d2ba0.jpg)


In this example, a client PC is configured with the IP address 172.16.200.55, and an administrator adds the IP address to the IP ban list. 

# To add an IP address to the ban list:

# diagnose user banned-ip add src4 172.16.200.55 2 admin 

# To view the banned IP list:

```markdown
# diagnose user banned-ip list
src-ip-addr created expires cause
172.16.200.55 Tue Jan 16 14:46:00 2024 Tue Jan 16 14:56:00 2024 Administrative 
```

# To verify that the banned IP list is working:

1. From the client with the banned IP address of 172.16.200.55, send a DNS query for a domain that is configured on the Central DNS server. 

2. Go to Log & Report $>$ Forward Traffic, and search for IP address 172.16.200.55. 

3. View the log details in the GUI, or download the log file. In the following log file example, action is deny for source IP 172.16.200.55. 

```ini
date=2024-01-16 time=14:48:43 eventtime=1705445143824107713 tz="+1200" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="root" srcip=172.16.200.55
srcname="DESKTOP-644U0A1" srcport=55619 srcintf="port2" srcintfrole="undefined" dstip=8.8.8.8
dstport=53 dstintf="port1" dstintfrole="undefined" srccountry="United States"
dstcountry="United States" sessionid=259700 proto=17 action="deny" policyid=1
policytype="policy" poluuid="f4fe48a4-938c-51ee-8856-3e84e3b24af4" policymname="client_ yt_v4"
service="DNS" trandisp="noop" duration=0 sentbyte=0 rcvbyte=0 sentpkt=0 rcvdpkt=0
appcat="unscanned" crscore=30 c fraction=131072 crlevel="high" srchwvendor="VMware"
devtype="Server" srcfamily="Virtual Machine" osname="Windows" srcswversion="10"
mastersrcmac="00:0c:29:a6:5a:94" srcmac="00:0c:29:a6:5a:94" srcserver=0 
```

# IP ban using security profiles

Configure one or all of the security profiles to quarantine all traffic originating from the infected host’s IP address for a configurable duration. The IP address of the attacker is also incorporated into the list of banned users. The address of the target remains unaffected. 

The following types of security profiles can be used to ban IP addresses: 

l Antivirus on page 2577 

l Application control on page 2577 

l DLP on page 2578 

l IPS on page 2578 

# Antivirus

# To ban IP addresses using an antivirus profile:

1. Configure an antivirus profile: 

```txt
config antivirus profile edit <name> config nac-quar set infected quar-src-ip set expiry <duration> end 
```

2. View the banned IP address: 

```txt
diagnose user banned-ip list src-ip-addr created expires cause 172.16.200.55 Wed Jan 17 13:06:05 2024 Wed Jan 17 13:08:05 2024 AV 
```

# Application control

Quarantine is available as one of the action types when the application matches this application control profile. See Basic category filters and overrides on page 2261 for more information. 

# To ban IP addresses using an application control profile:

1. Configure the application control profile: 

```tcl
config application list  
edit <name>  
    config entries  
    edit <id>  
        set quarantine attacker  
        set quarantine-expiry <duration>  
    next  
end  
next 
```

2. View the banned IP address: 

```txt
diagnose user banned-ip list src-ip-addr created expires cause 172.16.200.55 Thu Jan 18 07:17:13 2024 Thu Jan 18 07:22:13 2024 APP 
```

# DLP

Quarantine is available as one of the action types when the content matches this DLP profile. See Basic DLP settings on page 2431 for more information 

# To ban IP addresses using a DLP profile:

1. Configure the DLP profile: 

```txt
config dlp profile  
edit <name>  
    config rule  
    edit <id>  
    set proto <protocols>  
    set action quarantine-ip  
    set expiry <duration>  
    next  
    end  
    next  
end 
```

2. View the banned IP address: 

```markdown
# diagnose user banned-ip list  
src-ip-addr created expires cause 172.16.200.55  
Thu Jan 18 07:03:03 2024 Thu Jan 18 07:05:03 2024 DLP 
```

# IPS

Quarantine is available as one of the action types when the signature matches this IPS profile. A protocol must also be set. See Configuring an IPS sensor on page 2310 for more information. 

# To ban IP addresses using an IPS profile:

1. Configure the IPS profile: 

```txt
config ips sensor  
edit <name>  
    config entries  
    edit <id>  
    set quarantine attacker  
    set quarantine-expiry <duration>  
    next  
    end  
end 
```

# 2. View the banned IP address:

```txt
diagnose user banned-ip list  
src-ip-addr created expires cause  
172.16.200.55 Thu Jan 18 06:42:06 2024 Thu Jan 18 06:44:06 2024 IPS 
```

# Configuring the persistency for a banned IP list

The banned-ip-persistency option configures whether the banned IP list persists through a power cycle. 

```txt
config firewall global
    set banned-ip-persistency {disabled | permanent-only | all} 
```

```txt
banned-ip-persistency Set the persistency of banned IPs across power cycling: {disabled | permanent-only | all} disabled: no entries are kept across power cycling (default). permanent-only: only permanent IP bans are kept across power cycling. all: all IP bans are kept across power cycling. 
```

The banned IP list is created from quarantining. For example, when quarantining is enabled for IPS, application control, and DDoS. Permanent quarantining can be added manually using diagnose user banned-ip add src4. 

The diagnose user quarantine <parameter> command has changed to diagnose user banned-ip <parameter>. 

# Example 1: keep all banned IPs across power cycling

When banned-ip-persistency is set to all, all the banned IPs are saved after a reboot. In this example, an application control security profile with quarantining is already configured. After traffic is generated that triggers the quarantine rule, a quarantine list is generated. 

# To view the list of banned IPs:

```markdown
# diagnose user banned-ip list
src-ip-addr created expires cause
10.1.100.12 Tue Jul 5 18:01:05 2022 Tue Jul 5 18:21:05 2022 APP 
```

After a reboot, the banned IP list is the same: 

```markdown
# diagnose user banned-ip list
src-ip-addr created expires cause
10.1.100.12 Tue Jul 5 18:01:05 2022 Tue Jul 5 18:21:05 2022 APP 
```

# Example 2: keep only permanent banned IPs across power cycling

When banned-ip-persistency is set to permanent-only, only banned IPs with an indefinite expiry time are saved after a reboot. The permanent IP ban was already configured for 10.1.100.11 using diagnose user banned-ip add src4 10.1.100.11 0 ips. 

# To view the list of banned IPs:

```txt
# diagnose user banned-ip list
src-ip-addr created expires cause
10.1.100.12 Tue Jul 5 18:01:05 2022 Tue Jul 5 18:21:05 2022 APP
10.1.100.11 Tue Jul 5 18:06:35 2022 indefinite IPS 
```

After a reboot, only 10.1.100.11 remains in the banned IP list: 

```markdown
# diagnose user banned-ip list
src-ip-addr created expires cause
10.1.100.11 Tue Jul 5 18:06:35 2022 indefinite IPS 
```

# Profile groups

Security profiles can be organized into groups. They are useful when there are multiple policies that use the same security profiles, helping save time and preventing missing profiles when configuring policies. When changes need to be made, only the group has to be changed and not the individual policies. 

By default, Security Profiles $>$ Profile Groups is not visible in the GUI. It can only be enabled using the CLI. 

# To show profile groups in the GUI:

```txt
config system settings set gui-security-profile-group enable end 
```

# To configure a profile group in the GUI:

1. Go to Security Profiles $>$ Profile Groups and click Create New. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/1a9c76280a43fc301adb9e15afbe390b885bf5b0671a8c7a3179c27ab353ac84.jpg)


2. Enter a name for the group. 

3. Enable the required profile types and select the profile that will be included in the group. A Protocol Option must be selected. 

4. Click OK. 

# To configure a profile group in the CLI:

```txt
config firewallprofile-group edit<name> setapplication-list <string> setav-profile <string> setcasb-profile <string> setcifs-profile <string> setdiameter-filter-profile <string> setdlp-profile <string> setdnsfilter-profile <string> setemailfilter-profile <string> setfile-filter-profile <string> seticap-profile <string> setips-sensor <string> setprofile-protocol-options <string> setsctp-filter-profile <string> setssh-filter-profile <string> setssl-ssh-profile <string> setvideofilter-profile <string> setvirtual-patch-profile <string> setvoip-profile <string> setwaf-profile <string> setwebfilter-profile <string> next end 
```

```txt
application-list <string> Name of an existing application list.  
av-profile <string> Name of an existing antivirus profile.  
casb-profile <string> Name of an existing CASB profile.  
cifs-profile <string> Name of an existing CIFS profile.  
diameter-filter-profile <string> Name of an existing Diameter filter profile.  
dlp-profile <string> Name of an existing DLP profile.  
dnsfilter-profile <string> Name of an existing DNS filter profile.  
emailfilter-profile <string> Name of an existing email filter profile.  
file-filter-profile <string> Name of an existing file-filter profile.  
icap-profile <string> Name of an existing ICAP profile.  
ips-sensor <string> Name of an existing IPS sensor profile. 
```

<table><tr><td>profile-protocol-options &lt;string&gt;</td><td>Name of an existing protocol options profile (default = default).</td></tr><tr><td>scp-filter-profile &lt;string&gt;</td><td>Name of an existing SCTP filter profile.</td></tr><tr><td>ssh-filter-profile &lt;string&gt;</td><td>Name of an existing SSH filter profile.</td></tr><tr><td>ssl-ssh-profile &lt;string&gt;</td><td>Name of an existing SSL SSH profile (default = certificate-inspection).</td></tr><tr><td>videofilter-profile &lt;string&gt;</td><td>Name of an existing video filter profile.</td></tr><tr><td>virtual-patch-profile &lt;string&gt;</td><td>Name of an existing virtual-patch profile.</td></tr><tr><td>voip-profile &lt;string&gt;</td><td>Name of an existing VOIP profile.</td></tr><tr><td>waf-profile &lt;string&gt;</td><td>Name of an existing WAF profile.</td></tr><tr><td>webfilter-profile &lt;string&gt;</td><td>Name of an existing web filter profile.</td></tr></table>

# To use the profile group in a policy in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy and edit an existing policy or create a new one. 

2. In the Security Profiles section, enable Use Security Profile Group and select a group. 

No individual profiles can be selected if using a profile group. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/ba87805f5dfc4dffe0dc32a0ff1ef38a8d257e5fc8dd77f423fcedccaf5bd536.jpg)


3. Click OK. 

# To use the profile group in a policy in the CLI:

```txt
config firewall policy  
edit<policyid>  
set name <string>  
set srcintf <interface(s)>  
set dstintf <interface(s)>  
set action {accept | deny | ipsec}  
set srcaddr <address(es)>  
set dstaddr <address(es)>  
set schedule <schedule>  
set service <service(s)>  
set utm-status enable  
set profile-type group  
set profile-group <group>  
next  
end 
```

# IPsec VPN

Virtual Private Network (VPN) technology lets remote users connect to private computer networks to gain access to their resources in a secure way. For example, an employee traveling or working at home can use a VPN to securely access the office network through the internet. 

Instead of remotely logging into a private network using an unencrypted and unsecured internet connection, using a VPN ensures that unauthorized parties cannot access the office network and cannot intercept information going between the employee and the office. Another common use of a VPN is to connect the private networks of multiple offices. 

IPsec VPN uses the Internet Protocol Security (IPsec) protocol to create encrypted tunnels on the internet. The IPsec protocol operates at the network layer of the OS model and runs on top of the IP protocol, which routes packets. All transmitted data is protected by the IPsec tunnel. 

The following sections provide instructions on configuring IPsec VPN connections in FortiOS 7.6.6. 

l General IPsec VPN configuration on page 2583 

l Site-to-site VPN on page 2654 

l Remote access on page 2726 

l Aggregate and redundant VPN on page 2876 

l ADVPN on page 2924 

l Fabric Overlay Orchestrator on page 2961 

l Other VPN topics on page 2987 

l VPN IPsec troubleshooting on page 3051 

# General IPsec VPN configuration

The following sections provide instructions on general IPsec VPN configurations: 

l Network topologies on page 2584 

l Phase 1 configuration on page 2584 

l Phase 2 configuration on page 2609 

l Post-Quantum readiness on page 2613 

l VPN security policies on page 2632 

l Blocking unwanted IKE negotiations and ESP packets with a local-in policy on page 2635 

l Configurable UDP port for IKE on page 2636 

l IPsec VPN IP address assignments on page 2639 

l Renaming IPsec tunnels on page 2643 

# Network topologies

The topology of your network will determine how remote peers and clients connect to the VPN and how VPN traffic is routed. 

<table><tr><td>Topology</td><td>Description</td></tr><tr><td>Site-to-Site</td><td>Standard one-to-one VPN between two FortiGates. See Site-to-site VPN on page 2654.</td></tr><tr><td>Hub and spoke/ADVPN</td><td>One central FortiGate (hub) has multiple VPNs to other remote FortiGates (spokes). In ADVPN, shortcuts can be created between spokes for direct communication. See ADVPN on page 2924.</td></tr><tr><td>FortiClient dialup</td><td>Typically remote FortiClient dialup clients use dynamic IP addresses through NAT devices. The FortiGate acts as a dialup server allowing dialup VPN connections from multiple sources. See FortiClient as dialup client on page 2736.</td></tr><tr><td>FortiGate dialup</td><td>Similar to site-to-site except one end is a dialup server and the other end is a dialup client. This facilitates scenarios in which the remote dialup end has a dynamic address, or does not have a public IP, possibly because it is behind NAT. See FortiGate as dialup client on page 2727.</td></tr><tr><td>Aggregate VPN</td><td>Natively support aggregating multiple VPN tunnels to increase performance and provide redundancy over multiple links. See Packet distribution and redundancy for aggregate IPsec tunnels on page 2894.</td></tr><tr><td>Redundant VPN</td><td>Options for supporting redundant and partially redundant IPsec VPNs, using route-based approaches. See Redundant hub and spoke VPN on page 2917.</td></tr><tr><td>L2TP over IPsec</td><td>Configure VPN for Microsoft Windows dialup clients using the built in L2TP software. Users do not have to install any Fortinet software. See L2TP over IPsec on page 2769.</td></tr><tr><td>GRE over IPsec</td><td>Legacy support for routers requiring point-to-point GRE over IPsec for tunneling. See GRE over IPsec on page 2686.</td></tr></table>

# Phase 1 configuration

Phase 1 configuration primarily defines the parameters used in IKE (Internet Key Exchange) negotiation between the ends of the IPsec tunnel. The local end can be an endpoint client or a FortiGate interface that initiates the IKE negotiations. The remote end is the remote gateway that responds and exchanges messages with the initiator. Hence, they are sometimes referred to as the initiator and responder. The purpose of phase 1 is to secure a tunnel with one bi-directional IKE SA (security association) for negotiating IKE phase 2 parameters. 

The auto-negotiate and negotiation-timeout commands control how the IKE negotiation is processed when there is no traffic, and the length of time that the FortiGate waits for negotiations to occur. 

IPsec tunnels can be configured in the GUI using the VPN Wizard. Go to VPN > VPN Wizard. The wizard includes several templates (site-to-site, hub and spoke, remote access), but a custom tunnel can be configured with the following settings. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/39cf5e063318645b2a16deba732d70ec819608c18a34b29aae62c13944939632.jpg)


The IPsec phase 1 interface type cannot be changed after it is configured. This is due to the tunnel ID parameter (tun_id), which is used to match routes to IPsec tunnels to forward traffic. If the IPsec phase 1 interface type needs to be changed, a new interface must be configured. 

# Name

Phase 1 definition name. 

The maximum length is 15 characters for an interface mode VPN and 35 characters for a policy-based VPN. 

For a policy-based VPN, the name normally reflects where the remote connection originates. For a route-based tunnel, the FortiGate also uses the name for the virtual IPsec interface that it creates automatically. 

# Network

# IP Version

Protocol, either IPv4 or IPv6. 

Note: FortiClient 7.4.4 does not support IPv6. 

# Remote Gateway

Category of the remote connection: 

l Static IP Address: the remote peer has a static IP address. 

l Dialup User: one or more FortiClient or FortiGate dialup clients with dynamic IP addresses will connect to the FortiGate. 

l Dynamic DNS: a remote peer that has a domain name and subscribes to a dynamic DNS service will connect to the FortiGate. 

# IP Address

The IP address of the remote peer. This option is only available when the Remote Gateway is Static IP Address. 

# Dynamic DNS

The domain name of the remote peer. This option is only available when the Remote Gateway is Dynamic DNS. 

# Interface

The interface through which remote peers or dialup clients connect to the FortiGate. This option is only available in NAT mode. 

By default, the local VPN gateway IP address is the IP address of the interface that was selected (Primary IP in the Local Gateway field). 

# Local Gateway

IP address for the local end of the VPN tunnel (Primary IP is used by default): 

l Secondary IP: secondary address of the interface selected in the Interface field. 

l Specify: manually enter an address. 

Interface mode cannot be configured in a transparent mode VDOM. 

# Mode Config

This option is only available when the Remote Gateway is Dialup User. Configure the client IP address range, subnet mask/prefix length, DNS server, and split tunnel capability to automate remote client addressing. 

<table><tr><td>NAT Traversal</td><td>This option is only available when the Remote Gateway is Static IP Address or Dynamic DNS. ESP (encapsulating security payload), the protocol for encrypting data in the VPN session, uses IP protocol 50 by default. However, it does not use any port numbers so when traversing a NAT device, the packets cannot be demultiplexed. Enabling NAT traversal encapsulates the ESP packet inside a UDP packet, thereby adding a unique source port to the packet. This allows the NAT device to map the packets to the correct session.
· Enable: a NAT device exists between the local FortiGate and the VPN peer or client. Outbound encrypted packets are wrapped inside a UDP IP header that contains a port number. The local FortiGate and the VPN peer or client must have the same NAT traversal setting (both selected or both cleared) to connect reliably. When in doubt, enable NAT traversal.
· Disable: disable the NAT traversal setting.
· Forced: the FortiGate will use a port value of zero when constructing the NAT discovery hash for the peer. This causes the peer to think it is behind a NAT device, and it will use UDP encapsulation for IPsec, even if no NAT is present. This approach maintains interoperability with any IPsec implementation that supports the NAT-T RFC.</td></tr><tr><td>Keepalive Frequency</td><td>Keepalive frequency setting. This option is only available when NAT Traversal is set to Enable or Forced. The NAT device between the VPN peers may remove the session when the VPN connection remains idle for too long.
The value represents an interval in seconds where the connection will be maintained with periodic keepalive packets. The keepalive interval must be smaller than the session lifetime value used by the NAT device.
The keepalive packet is a 138-byte ISAKMP exchange.</td></tr><tr><td>Dead Peer Detection</td><td>Reestablishes VPN tunnels on idle connections and cleans up dead IKE peers if required. This feature minimizes the traffic required to check if a VPN peer is available or unavailable (dead). The available options are:
· Disable: disable dead peer detection (DPD).
· On Idle: triggers DPD when IPsec is idle.
· On Demand: Passively sends DPD to reduce load on the firewall. Only triggers DPD when IPsec outbound packets are sent, but no reply is received from the peer. When there is no traffic and the last DPD-ACK has been received, IKE will not send DPDs periodically.
Notifications are received whenever a tunnel goes up or down, or to keep the tunnel connection open when no traffic is being generated inside the tunnel. For example, in scenarios where a dialup client or dynamic DNS peer connects from an IP address that changes periodically, traffic may be suspended while the IP address changes.
When Dead Peer Detection is selected, optionally specify a retry count and a retry interval using dpdRetrycount and dpdRetryinterval. See Dead peer detection on page 2593.</td></tr><tr><td>Forward Error Correction</td><td>Enable on both ends of the tunnel to correct errors in data transmission by sending redundant data across the VPN.</td></tr><tr><td>Device creation</td><td>Advanced option. When enabled, a dynamic interface (network device) is created for each dialup tunnel.</td></tr><tr><td>Aggregate member</td><td>Advanced option. When enabled, the tunnel can be used as an aggregate member candidate.</td></tr><tr><td colspan="2">Authentication</td></tr><tr><td>Method</td><td>Either Pre-shared Key or Signature.</td></tr><tr><td>Pre-shared Key</td><td>The pre-shared key that the FortiGate will use to authenticate itself to the remote peer or dialup client during phase 1 negotiations. The same key must be defined at the remote peer or client. See Pre-shared key.</td></tr><tr><td>Certificate Name</td><td>The server certificate that the FortiGate will use to authenticate itself to the remote peer or dialup client during phase 1 negotiations. See Digital certificates.</td></tr><tr><td>IKE Version</td><td>Either 1 or 2. See Choosing IKE version 1 and 2 on page 2594.
Note: When using FortiClient for remote access, IKEv1 is not supported on FortiClient 7.4.4 and later.</td></tr><tr><td>Mode</td><td>This option is only available when IKEv1 is selected. The two available options are:
• Aggressive: the phase 1 parameters are exchanged in a single message with unencrypted authentication information.
• Main (ID protection): the phase 1 parameters are exchanged in multiple rounds with encrypted authentication information.
When the remote VPN peer has a dynamic IP address and is authenticated by a pre-shared key, you must select Aggressive mode if there is more than one dialup phase 1 configuration for the interface IP address.
When the remote VPN peer has a dynamic IP address and is authenticated by a certificate, you must select Aggressive mode if there is more than one phase 1 configuration for the interface IP address and these phase 1 configurations use different proposals.</td></tr><tr><td>Peer Options</td><td>Options to authenticate VPN peers or clients depending on the Remote Gateway and Authentication Method settings.</td></tr><tr><td>Any peer ID</td><td>Accepts the local ID of any remote VPN peer or client. The FortiGate does not check identifiers (local IDs). Mode can be set to Aggressive or Main. This option can be used with digital certificate authentication, but for higher security, use Peer certificate.</td></tr><tr><td>Specific peer ID</td><td>This option is only available when Aggressive Mode is enabled. Enter the identifier that is used to authenticate the remote peer. The identifier must match the local ID configured by the remote peer's administrator. If the remote peer is a FortiGate, the identifier is specified in the Local ID field of the Phase 1 Proposal settings.</td></tr><tr><td></td><td>If the remote peer is a FortiClient user, the identifier is specified in the Local ID field.
In circumstances where multiple remote dialup VPN tunnels exist, each tunnel must have a peer ID set.</td></tr><tr><td>Peer certificate</td><td>Define the CA certificate used to authenticate the remote peer when the authentication mode is Signature.
If the FortiGate will act as a VPN client, and you are using security certificates for authentication, set the Local ID to the distinguished name (DN) of the local server certificate that the FortiGate unit will use for authentication purposes.</td></tr><tr><td>Peer ID from dialup group</td><td>Authentication multiple FortiGate or FortiClient dialup clients that use unique identifiers and unique pre-shared keys (or unique pre-shared keys only) through the same VPN tunnel.
You must create a dialup user group for authentication purposes. Select the group from the list next to the Peer ID from dialup group option.
You must set Mode to Aggressive when the dialup clients use unique identifiers and unique pre-shared keys. If the dialup clients use unique pre-shared keys only, you can set Mode to Main if there is only one dialup Phase 1 configuration for this interface IP address.</td></tr><tr><td>Phase 1 Proposal</td><td>The encryption and authentication algorithms used to generate keys for the IKE SA.
There must be a minimum of one combination. The remote peer or client must be configured to use at least one of the proposals that you define.</td></tr><tr><td>Encryption</td><td>The following symmetric-key encryption algorithms are available:
· DES: Digital Encryption Standard, a 64-bit block algorithm that uses a 56-bit key. Not Recommended.
· 3DES: triple-DES; plain text is encrypted three times by three keys. Not Recommended.
· AES128: Advanced Encryption Standard, a 128-bit block algorithm that uses a 128-bit key.
· AES128GCM: AES in Galois/Counter Mode, a 128-bit block algorithm that uses a 128-bit key. Only available for IKEv2.
· AES192: a 128-bit block algorithm that uses a 192-bit key.
· AES256: a 128-bit block algorithm that uses a 256-bit key.
· AES256GCM: AES in Galois/Counter Mode, a 128-bit block algorithm that uses a 256-bit key. Only available for IKEv2.
· CHACHA20POLY1305: a 128-bit block algorithm that uses a 128-bit key and a symmetric cipher. Only available for IKEv2. See also HMAC settings.
DES and 3DES are considered insecure by Fortinet's Security Rating Insights. If a security rating warning appears, disable the use of the Encryption algorithms.</td></tr><tr><td>Authentication</td><td>The following message digests that check the message authenticity during an encrypted session are available: 
• MD5: message digest 5. Not Recommended.
• SHA1: secure hash algorithm 1; a 160-bit message digest. Not Recommended.
• SHA256: a 256-bit message digest.
• SHA384: a 384-bit message digest.
• SHA512: a 512-bit message digest.
In IKEv2, encryption algorithms include authentication, but a PRF (pseudo random function) is still required (PRFSHA1, PRFSHA256, PRFSHA384, PRFSHA512). See also HMAC settings.
MD5 and SHA1 are considered insecure by Fortinet's Security Rating Insights. If a security rating warning appears, disable the use of the Authentication algorithms.</td></tr><tr><td>Diffie-Hellman Groups</td><td>Asymmetric key algorithms used for public key cryptography.
Select one or more from groups 1, 2, 5, and 14 through 32. At least one of the Diffie-Hellman Groups (DH) settings on the remote peer or client must match one the selections on the FortiGate. Failure to match one or more DH groups will result in failed negotiations.
DH groups 1, 2, 5, 14, 22-27 are considered insecure by Fortinet's Security Rating Insights. If a security rating warning appears, disable the use of these DH groups. By default, FortiGate uses DH group 20 and 21 when configuring a VPN from the GUI or CLI.</td></tr><tr><td>Key Lifetime</td><td>The time (in seconds) that must pass before the IKE encryption key expires. When the key expires, a new key is generated without interrupting service. The keylife can be from 120 to 172 800 seconds.</td></tr><tr><td>Local ID</td><td>Optional setting. This value must match the peer ID value given for the remote VPN peer's Peer Options.
• If the FortiGate will act as a VPN client and you are using peer IDs for authentication purposes, enter the identifier that the FortiGate will supply to the VPN server during the phase 1 exchange.
• If the FortiGate will act as a VPN client and you are using security certificates for authentication, select the distinguished name (DN) of the local server certificate that the FortiGate will use for authentication purposes.</td></tr><tr><td>XAUTH</td><td>This option supports the authentication of dialup clients. It is only available for IKE version 1.
• Disable: do not use XAuth.
• Client: available only if the Remote Gateway is set to Static IP Address or Dynamic DNS. If the FortiGate is a dialup client, enter the user name and password for the FortiGate to authenticate itself to the remote XAuth server.
• PAP Server, CHAP Server, Auto Server: available only if Remote Gateway is set to Dialup User. Dialup clients authenticate as</td></tr><tr><td></td><td>members of a dialup user group. A user group must be created first for the dialup clients that need access to the network behind the FortiGate.
The FortiGate must be configured to forward authentication requests to an external RADIUS or LDAP authentication server.
Select the server type based on the encryption method used between the FortiGate, the OAuth client, and the external authentication server. Then select the user group (Inherit from policy or Choose). See Using OAuth authentication on page 2598.</td></tr><tr><td>Username</td><td>User name used for authentication.</td></tr><tr><td>Password</td><td>Password used for authentication.</td></tr></table>

# Additional CLI configurations

The following phase 1 settings can be configured in the CLI: 

<table><tr><td>VXLAN over IPsec</td><td>Packets with a VXLAN header are encapsulated within IPsec tunnel mode.</td></tr><tr><td></td><td>To configure VXLAN over IPsec:</td></tr><tr><td></td><td>config vpn ipsec phase1-interface/phase1edit ipsecset interface &lt;name&gt;set encapsulation vxlan/greset encapsulation-address ike/ipv4/ipv6set encapsulation-local-gw4 xxx.xxx.xxx.xxxset encapsulation-remote-gw xxx.xxx.xxx.xxxnextend</td></tr><tr><td>IPsec tunnel idle timer</td><td>Define an idle timer for IPsec tunnels. When no traffic has passed through the tunnel for the configured idle-timeout value, the IPsec tunnel will be flushed.To configure IPsec tunnel idle timeout:</td></tr><tr><td></td><td>config vpn ipsec phase1-interfaceedit p1set idle-timeout [enable | disable]set idle-timeoutinterval &lt;integer&gt; IPsec tunnel idle timeoutin minutes (10 - 43200).nextend</td></tr><tr><td>Monitor tunnel for failover</td><td>Monitor a site-to-site tunnel to guarantee operational continuity if the primary tunnel fails. Configure the secondary phase 1 interface to monitor the primary interface.To configure the monitor:config vpn_ipsec_phase1-interfaceedit &lt;secondary_phase1-interface&gt;set monitor &lt;primary_phase1-interface&gt;nextend</td></tr><tr><td>Passive mode</td><td>Passive mode turns one side of the tunnel to be a responder only. It does not initiate VPN tunnels either by auto-negotiation, rekey, or traffic initiated behind the FortiGate.To configure passive mode:config vpn_ipsec_phase1-interfaceedit &lt;example&gt;set rekey {enable | disable}set passive-mode {enable | disable}set passive-tunnel-interface {enable | disable}nextend</td></tr><tr><td>Network ID</td><td>The network ID is a Fortinet-proprietary attribute that is used to select the correct phase 1 between IPsec peers, so that multiple IKEv2 tunnels can be established between the same local/remote gateway pairs.In a dial-up VPN, network-id is in the first initiator message of an IKEv2 phase 1 negotiation. The responder (Hub) uses the network-id to match a phase 1 configuration with a matching network-id. The Hub can then differentiate multiple dial-up phase 1s that are bound to the same underlay interface and IP address. Without a network-id, the Hub cannot have multiple phase 1 dialup tunnels on the same interface.In static phase 1 configurations, network-id is used with the pair of gateway IPs to negotiate the correct tunnel with a matching network-id. This allows IPsec peers to use the same pair of underlay IPs to establish multiple IPsec tunnels. Without it, only a single tunnel can be established over the same pair of underlay IPs.To configure the network ID:config vpn_ipsec_phase1-interfaceedit &lt;example&gt;set Ike-version 2set network-overlay enable</td></tr></table>

```txt
set network-id <integer> next end 
```

# Remote gateway matching

FortiOS supports remote gateway matching in a dial-up IPsec tunnel connection based on the public source IP geolocation of dial-up clients. When a dial-up client first makes an IPsec connection to the FortiGate VPN gateway, the FortiGate will use the source IP to match the IPsec tunnel based on the IP subnet, address range, or country/region defined for that IPsec tunnel. IPv4 and IPv6 are supported. This feature requires the dynamic (dial-up) tunnel to be defined in IKEv2. See Matching IPsec tunnel gateway based on address parameters on page 2600 for more information. 

# To configure remote gateway matching:

```txt
config vpn ipsec phase1-interface edit <name> set type dynamic set ike-version 2 set remote-gw-match {any | ipmask | iprange | geography | ztna} next end 
```

<table><tr><td>Options</td><td>Description</td></tr><tr><td>any</td><td>Match any connecting clients.</td></tr><tr><td>ipmask</td><td>Use src-ip of the connecting client to match IP subnet of remote VPN gateway. You can then define the IP subnet by setting remote-gw-subnet.</td></tr><tr><td>iprange</td><td>Use src-ip of the connecting client to match IP range of remote VPN gateway. You can then define the IP address range by setting remote-gw-start-ip and remote-gw-end-ip.</td></tr><tr><td>geography</td><td>Use src-ip of the connecting client to match the specified country/region of the VPN gateway. You can then define the country by setting remote-gw-country.</td></tr><tr><td>ztna</td><td>Use ztna of the connecting client to match against ZTNA security posture tags. You can then define the tags by setting remote-gw-ztna-tags.</td></tr></table>

# IKEv2 EAP certificate authentication

IPsec IKEv2 VPNs support certificate authentication and EAP authentication at the same time from a dialup FortiClient. With the eapcert-auth setting enabled, FortiGate will validate the X.509 certificate sent from FortiClient when establishing an IKEv2 tunnel. After it is authenticated, FortiGate will continue to perform EAP authentication. 

```ruby
config vpn_ipsec phase1-interface edit <tunnel> set eap enable set eap-cert-auth \{*disable | enable} set peer <user peer> next   
end 
```

See IPsec IKEv2 VPN 2FA with EAP and certificate authentication on page 2871. 

# Dead peer detection

By default, dead peer detection (DPD) sends probe messages every five seconds. If you are experiencing high network traffic, you can experiment with increasing the ping interval. However, longer intervals will require more traffic to detect dead peers, which will result in more traffic. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/3c27cf0ca5469543e7c8fd5c1087eb566ecce8b292106b8108ecd17d9668366d.jpg)


In a dynamic (dialup) connection, the On Idle option encourages dialup server configurations to more proactively delete tunnels if the peer is unavailable. 

In the GUI, the dead peer detection option can be configured when defining phase 1 options. The following CLI commands support additional options for specifying a retry count and a retry interval. 

For example, enter the following to configure DPD on the existing IPsec phase 1 configuration to use 15- second intervals and to wait for three missed attempts before declaring the peer dead and taking action. 

# To configure DPD:

```txt
config vpn ipsec phase1-interface edit <value> set dpd [disable | on-idle | on-demand] set dpd-retryinveral 15 set dpd-retrycount 3 next end 
```

# DPD scalability

On a dialup server, if many VPN connections are idle, the increased DPD exchange could negatively impact the performance/load of the daemon. The on-demand option in the CLI triggers DPD when IPsec traffic is sent, but no reply is received from the peer. 

When there is no traffic and the last DPD-ACK had been received, IKE will not send DPDs periodically. IKE will only send out DPDs if there are outgoing packets to send, but no inbound packets have since been received. 

# HMAC settings

The FortiGate uses the HMAC based on the authentication proposal that is chosen in phase 1 or phase 2 of the IPsec configuration. Each proposal consists of the encryption-hash pair (such as 3des-sha256). The FortiGate matches the most secure proposal to negotiate with the peer. 

# To view the chosen proposal and the HMAC hash used:

```txt
# diagnose vpn IKE gateway list  
vd: root/0  
name: MPLS  
version: 1  
interface: port1 3  
addr: 192.168.2.5:500 -> 10.10.10.1:500  
tun_id: 10.10.10.1  
virtual-interface-addr: 172.31.0.2 -> 172.31.0.1  
created: 1015820s ago  
IKE SA: created 1/13 established 1/13 time 10/1626/21010 ms  
IPsec SA: created 1/24 established 1/24 time 0/11/30 ms  
id/spi: 124 43b087dae99f7733/6a8473e58cd8990a  
direction: responder  
status: established 68693-68693s ago = 10ms  
proposal: 3des-sha256  
key: e0fa6ab8dc509b33-AA2cc549999b1823-c3cb9c337432646e  
lifetime/rekey: 86400/17436  
DPD sent/recv: 000001e1/00000000 
```

# Choosing IKE version 1 and 2

If you create a route-based VPN, you have the option of selecting IKE version 2. Otherwise, IKE version 1 is used. 

IKEv2, defined in RFC 4306, simplifies the negotiation process that creates the security association (SA). 

If you select IKEv2: 

l There is no choice in phase 1 of aggressive or main mode. 

l Extended authentication (XAUTH) is not available. 

l You can utilize EAP. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/e696fc851f54851359ce771b8251d654d60eaa18bc80911edbc8d38eb9406177.jpg)


Starting with FortiClient 7.4.4, IKEv1 is no longer supported on the client. Therefore, plan accordingly when choosing your IKE version. Use IKEv2 if you plan on deploying FortiClient 7.4.4 and later. 

Also, FortiClient 7.4.4 does not support IPv6. 

# Repeated authentication in IKEv2

This feature provides the option to control whether a device requires its peer to re-authenticate or whether re-key is sufficient. It does not influence the re-authentication or re-key behavior of the device itself, which is controlled by the peer (the default being to re-key). This solution is in response to RFC 4478. As described by the IETF, "the purpose of this is to limit the time that security associations (SAs) can be used by a third party who has gained control of the IPsec peer". 

To configure IKE SA re-authentication: 

```txt
config vpn ipsec phase1-interface edit p1 set reauth [enable | disable] next end 
```

# IKEv2 quick crash detection

There is support for IKEv2 quick crash detection (QCD) as described in RFC 6290. 

RFC 6290 describes a method in which an IKE peer can quickly detect that the gateway peer it has and established an IKE session with has rebooted, crashed, or otherwise lost IKE state. When the gateway receives IKE messages or ESP packets with unknown IKE or IPsec SPIs, the IKEv2 protocol allows the gateway to send the peer an unprotected IKE message containing INVALID_IKE_SPI or INVALID_SPI notification payloads. 

RFC 6290 introduces the concept of a QCD token, which is generated from the IKE SPIs and a private QCD secret, and exchanged between peers during the protected IKE AUTH exchange. 

# To configure QCD:

```txt
config system settings
set ike-quick-crash-detect [enable | disable]
end 
```

# IKEv1 quick crash detection

Based on the IKEv2 QCD feature previously described, IKEv1 QCD is implemented using a new IKE vendor ID (Fortinet Quick Crash Detection) so both endpoints must be FortiGates. The QCD token is sent in the phase 1 exchange and must be encrypted, so this is only implemented for IKEv1 in main mode (aggressive mode is not supported as there is no available AUTH message to include the token). Otherwise, the feature works the same as in IKEv2 (RFC 6290). 

# IKEv1 fragmentation

UDP fragmentation can cause issues in IPsec when either the ISP or perimeter firewall(s) cannot pass or fragment the oversized UDP packets that occur when using a very large public security key (PSK). The result is that IPsec tunnels do not come up. The solution is IKE fragmentation. 

For most configurations, enabling IKE fragmentation allows connections to automatically establish when they otherwise might have failed due to intermediate nodes dropping IKE messages containing large certificates, which typically push the packet size over 1500 bytes. 

FortiOS will fragment a packet on sending if only all the following are true: 

l Phase 1 contains set fragmentation enable. 

l The packet is larger than the minimum MTU (576 for IPv4, 1280 for IPv6). 

l The packet is being re-transmitted. 

By default, IKE fragmentation is enabled. 

# To configure IKEv1 fragmentation:

```txt
config vpn ipsec phase1-interface edit 1 set fragmentation [enable | disable] next end 
```

# IKEv2 fragmentation

RFC 7383 requires each fragment to be individually encrypted and authenticated. With IKEv2, a copy of the unencrypted payloads around for each outgoing packet would need to be kept in case the original single packet was never answered and would retry with fragments. With the following implementation, if the IKE payloads are greater than a configured threshold, the IKE packets are preemptively fragmented and encrypted. 

# To configure IKEv2 fragmentation:

```txt
config vpn ipsec phase1-interface edit ike set IKE-version 2 set fragmentation [enable|disable] set fragmentation-mtu <500-16000> next end 
```

# IPsec global IKE embryonic limit

When trying to establish thousands of tunnels simultaneously, a situation can arise where new negotiations starve other SAs from progressing to an established state in IKEv2. The IKE daemon can prioritize established SAs, offload groups 20 and 21 to CP9, and optimize the default embryonic limits for mid- and high-end platforms. The IKE embryonic limit can be configured in the CLI. 

```txt
config system ike
    set embryonic-limit <integer> 
```

```txt
embryonic-limit <integer> Set the maximum number of IPsec tunnels to negotiate simultaneously (50 - 20000, default = 1000). 
```

# To configure an IKE embryonic limit of 50:

```txt
config system ike set embryonic-limit 50 end 
```

# Pre-shared key vs digital certificates

A FortiGate can authenticate itself to remote peers or dialup clients using either a pre-shared key or a digital certificate. 

# Pre-shared key

Using a pre-shared key is less secure than using certificates, especially if it is used alone, without requiring peer IDs or extended authentication (XAuth). There also needs to be a secure way to distribute the preshared key to the peers. 

If you use pre-shared key authentication alone, all remote peers and dialup clients must be configured with the same pre-shared key. Optionally, you can configure remote peers and dialup clients with unique preshared keys. On the FortiGate, these are configured in user accounts, not in the phase 1 settings. 

The pre-shared key must contain at least six printable characters and should be known by network administrators. For optimum protection against currently known attacks, the key must consist of a minimum of 16 randomly chosen alphanumeric characters. The limit is 128 characters. 

If you authenticate the FortiGate using a pre-shared key, you can require remote peers or dialup clients to authenticate using peer IDs, but not client certificates. 

# To authenticate the FortiGate using a pre-shared key:

1. Go to $V P N > I P s e c$ Tunnels and create a new tunnel, or edit an existing one. 

2. Configure or edit the Network section as needed. 

3. Configure or edit the Authentication settings as follows: 

<table><tr><td>Method</td><td>Pre-shared Key</td></tr><tr><td>Pre-shared Key</td><td>&lt;string&gt;</td></tr><tr><td>IKE Version</td><td>1 or 2</td></tr><tr><td>Mode</td><td>Aggressive or Main</td></tr><tr><td>Peer Options</td><td>Select an Accept Type and the corresponding peer. Options vary based on the Remote Gateway and Authentication Method settings in the Network section.
Peer Options are only available in Aggressive mode.</td></tr></table>

4. For the Phase 1 Proposal section, keep the default settings unless changes are needed to meet your requirements. 

5. Optionally, for authentication parameters for a dialup user group, define XAUTH parameters. 

6. Click OK. 

# Digital certificates

To authenticate the FortiGate using digital certificates, you must have the required certificates installed on the remote peer and on the FortiGate. The signed server certificate on one peer is validated by the presence of the root certificate installed on the other peer. If you use certificates to authenticate the FortiGate, you can also require the remote peers or dialup clients to authenticate using certificates. See Basic site-to-site VPN with digital certificate on page 2663 for a detailed example. 

# To authenticate the FortiGate using a digital certificate:

1. Go to $V P N > I P s e c$ Tunnels and create a new tunnel, or edit an existing one. 

2. Configure or edit the Network section as needed. 

3. Configure or edit the Authentication settings as follows: 

<table><tr><td>Method</td><td>Signature</td></tr><tr><td>Certificate Name</td><td>Select the certificate used to identify this FortiGate. If there are no imported certificates, use Fortinet_Factory.</td></tr><tr><td>IKE Version</td><td>1 or 2</td></tr><tr><td>Mode</td><td>Aggressive is recommended.</td></tr><tr><td>Peer Options</td><td>For Accept Type, select Peer certificate and select the peer and the CA certificate used to authenticate the peer. If the other end is using the Fortinet_Factory certificate, then use the Fortinet_CA certificate here.</td></tr></table>

4. For the Phase 1 Proposal section, keep the default settings unless changes are needed to meet your requirements. 

5. Optionally, for authentication parameters for a dialup user group, define XAUTH parameters. 

6. Click OK. 

# Using XAuth authentication

Extended authentication (XAuth) increases security by requiring remote dialup client users to authenticate in a separate exchange at the end of phase 1. XAuth draws on existing FortiGate user group definitions and uses established authentication mechanisms such as PAP, CHAP, RADIUS, and LDAP to authenticate dialup clients. You can configure a FortiGate to function either as an XAuth server or client. If the server or client is attempting a connection using XAuth and the other end is not using XAuth, the failed connection attempts that are logged will not specify XAuth as the reason. 

# XAuth server

A FortiGate can act as an XAuth server for dialup clients. When the phase 1 negotiation completes, the FortiGate challenges the user for a user name and password. It then forwards the user’s credentials to an external RADIUS or LDAP server for verification. 

If the user records on the RADIUS server have suitably configured Framed-IP-Address fields, you can assign client virtual IP addresses by XAuth instead of from a DHCP address range. 

The authentication protocol you use for XAuth depends on the capabilities of the authentication server and the XAuth client: 

l Select PAP Server whenever possible. 

l You must select PAP Server for all implementations of LDAP and some implementations of Microsoft RADIUS. 

l Select Auto Server when the authentication server supports CHAP Server but the XAuth client does not. The FortiGate will use PAP to communicate with the XAuth client and CHAP to communicate with the authentication server. You can also use Auto Server to allow multiple source interfaces to be defined in an IPsec/IKE policy. 

Before you begin, create user accounts and user groups to identify the dialup clients that need to access the network behind the FortiGate dialup server. If password protection will be provided through an external RADIUS or LDAP server, you must configure the FortiGate dialup server to forward authentication requests to the authentication server. 

# To configure XAuth to authenticate a dialup user group:

1. On the FortiGate dialup server, go to VPN > IPsec Tunnels and create a new tunnel, or edit an existing one. 

2. Configure or edit the Network, Authentication, and Phase 1 Proposal sections as needed. 

3. In the XAUTH section, select the encryption method Type to use between the XAuth client, the FortiGate, and the authentication server. 

4. For User Group: 

a. Click Inherit from policy for multiple user groups defined in the IPsec/IKE policy, or 

b. Click Choose and in the dropdown, select the user group that needs to access the private network behind the FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/ec6bbb94ebb3f6bda19d358955273c45db75259b1502109e8d82ba54abf620fe.jpg)


Only one user group may be defined for Auto Server. 

5. Click OK. 

6. Create as many policies as needed, specifying the source user(s) and destination address. 

# XAuth client

If the FortiGate acts as a dialup client, the remote peer, acting as an XAuth server, might require a username and password. You can configure the FortiGate as an XAuth client with its own username and password, which it provides when challenged. 

# To configure the FortiGate dialup client as an XAuth client:

1. On the FortiGate dialup client, go to VPN > IPsec Tunnels and create a new tunnel, or edit an existing one. 

2. Configure or edit the Network, Authentication, and Phase 1 Proposal sections as needed. 

3. In the XAUTH section, for Type, select Client. 

4. For Username, enter the FortiGate PAP, CHAP, RADIUS, or LDAP user name that the FortiGate XAuth server will compare to its records when the FortiGate XAuth client attempts to connect. 

5. Enter the Password for the user name. 

6. Click OK. 

# Dynamic IPsec route control

You can add a route to a peer destination selector by using the add-route option, which is available for all dynamic IPsec phases 1 and 2, for both policy-based and route-based IPsec VPNs. 

The add-route option adds a route to the FortiGate routing information base when the dynamic tunnel is negotiated. You can use the distance and priority options to set the distance and priority of this route. If this results in a route with the lowest distance, it is added to the FortiGate forwarding information base. 

You can also enable add-route in any policy-based or route-based phase 2 configuration that is associated with a dynamic (dialup) phase 1. In phase 2, add-route can be enabled, disabled, or set to use the same route as phase 1. 

The add-route option is enabled by default. 

# To configure add-route in phase 1:

```txt
config vpn ipsec phase1 edit <name> set type dynamic set add-route {enable | disable} next end 
```

# To configure add-route in phase 2:

```txt
config vpn ipsec {phase2 | phase2-interface} edit <name> set add-route {phase1 | enable | disable} next end 
```

# Blocking IPsec SA negotiation

For interface-based IPsec, IPsec SA negotiation blocking can only be removed if the peer offers a wildcard selector. If a wildcard selector is offered, then the wildcard route will be added to the routing table with the distance/priority value configured in phase 1. If that is the route with the lowest distance, it will be installed into the forwarding information base. 

In this scenario, it is important to ensure that the distance value configured for phase 1 is set appropriately. 

# Matching IPsec tunnel gateway based on address parameters

FortiOS supports remote gateway matching in a dial-up IPsec tunnel connection based on the public source IP geolocation of dial-up clients. See Remote gateway matching on page 2592. 

The following example uses the source IP address of the client to match the IPsec tunnel gateway based on the country/region parameters. The client, PC1, is behind a NAT'd device with address 160.106.x.x, which resolves to Canada. Two IPsec tunnels, TestMatchA and TestMatchB, will be configured on the phase1 interface to test remote gateway country matching. The tunnel that is assigned to Canada will match while the other will not. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/9a1662405c46c8849c82eb7067548448702d2345c3ff6668bf2c7bd4ab16fea2.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/482116f9b5c841952e0d37fe9009c06c50218ed3076c77b2375e623755954eb9.jpg)


This example only includes configurations related to the remote-gw-match feature. Other configurations, such as those for the phase2 interface, are omitted for brevity. 

# To match dialup IPsec tunnel gateway based on country:

1. On the phase1 interface, configure two IPsec tunnels on the FGT VPN Gateway, with TestMatchA set to the United States (US) and TestMatchB set to Canada (CA): 

```txt
config vpn ipsec phase1-interface edit "TestMatchA" set type dynamic set Ike-version 2 set remote-gw-match geography set remote-gw-country "US" next edit "TestMatchB" set type dynamic set Ike-version 2 set remote-gw-match geography set remote-gw-country "CA" next end 
```

2. From PC2, initiate a dial-up VPN connection. 

3. On the FortiGate, review the gateway list. 

```ini
# diagnose vpn ike gateway list  
vd: root/0  
name: TestMatchB_0  
version: 2  
interface: port5 13  
addr: 173.1.1.1:500 -> 160.106.x.x:500  
tun_id: 160.106.x.x/::10.0.0.35  
remote_location: 0.0.0.0  
network-id: 0  
created: 162s ago  
peer-id: C = US, ST = California, L = Sunnyvale, O = Fortinet, OU = FortiGate, CN = FG201EXXXXX, emailAddress = support@fortinet.com 
```

```txt
peer-id-auth: yes  
PPK: no  
IKE SA: created 1/1 established 1/1 time 10/10/10 ms  
IPsec SA: created 1/1 established 1/1 time 0/0/0 ms  
id/spi: 10884 54ab158a7d192cbc/ef82ff5e91d72f59  
direction: responder  
status: established 162-162s ago = 10ms  
proposal: aes128-sha256  
child: no  
SK_ei: f1d74e0f026674b1-7687368f42305b31  
SK_er: b693bc06ea670ad3-643a6562cca05617  
SK_ai: 7edea8cfc3f82ce0-9a8ac426e05205b5-b71efc76d940589c-e9725108e7309cf5  
SK_ar: da3ea37cc171369-1261fc51d4404bc7-c38bbaa9efa1bcfe-de3c285f3eb18617  
PPK: no  
message-id sent/recv: 0/8  
lifetime/rekey: 86400/85967  
DPD sent/recv: 00000000/00000000  
peer-id: C = US, ST = California, L = Sunnyvale, O = Fortinet, OU = FortiGate, CN = FG201EXXXXXXXXX, emailAddress = support@fortinet.com 
```

Since the client IP address is geolocated in Canada, TestMatchB matched. 

4. Change the country assignments of the two IPsec tunnels so that TestMatchA is set to Canada (CA) and TestMatchB is set to China (CN): 

```txt
config vpn ipsec phase1-interface edit "TestMatchA" set type dynamic set Ike-version 2 set remote-gw-match geography set remote-gw-country "CA" next edit "TestMatchB" set type dynamic set Ike-version 2 set remote-gw-match geography set remote-gw-country "CN" next end 
```

5. From PC2, initiate a dial-up VPN connection. 

6. On the FortiGate, review the gateway list again. 

```yaml
diagnose vpn ike gateway list  
vd: root/0  
name: TestMatchA_0  
version: 2  
interface: port5 13  
addr: 173.1.1.1:500 -> 160.106.x.x:500  
tun_id: 160.106.x.x/::10.0.0.37  
remote_location: 0.0.0.0 
```

```txt
network-id: 0  
created: 1856s ago  
peer-id: C = US, ST = California, L = Sunnyvale, O = Fortinet, OU = FortiGate, CN = FG201EXXXXXX, emailAddress = support@fortinet.com  
peer-id-auth: yes  
PPK: no  
IKE SA: created 1/1 established 1/1 time 0/0/0 ms  
IPsec SA: created 1/1 established 1/1 time 0/0/0 ms  
id/spi: 10886 fec7cd972847a2ac/0c1ee0b54ddc155e  
direction: responder  
status: established 1856-1856s ago = 0ms  
proposal: aes128-sha256  
child: no  
SK_ei: 7e8c8d05a6a9adab-bbcf9ff2705e8965  
SK_er: bdd6ee61fc38cd81-202b5f142ceffa5ce  
SK_ai: 30f905722136bbce-0c96d365dd52957c-3d05b83efd026140-831fbc76fc677456  
SK_ar: 4363f29c44d49f30-7d798777766efb09-aca39e8a8ca0e6d7-5b83c113e46b339d  
PPK: no  
message-id sent/recv: 0/89  
lifetime/rekey: 86400/84273  
DPD sent/recv: 00000000/00000000  
peer-id: C = US, ST = California, L = Sunnyvale, O = Fortinet, OU = FortiGate, CN = FG201EXXXXXXX, emailAddress = support@fortinet.com 
```

Since the client IP address is geolocated in Canada, TestMatchA matched. 

# FQDN support for remote gateways

FortiGate supports FQDN when defining an IPsec remote gateway with a dynamically assigned IPv6 address. When FortiGate attempts to connect to the IPv6 device, FQDN will resolve the IPv6 address even when the address changes. 

Using FQDN to configure the remote gateway is useful when the remote end has a dynamic IPv6 address assigned by their ISP or DHCPv6 server. 

# To set the VPN to DDNS and configure FQDN:

```txt
config vpn ipsec phase1-interface edit "ddns6" set type ddns set interface "agg1" set ip-version 6 set Ike-version 2 set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set dpd on-idle set remotegw-ddns "rgwa61.vpnlab.org" set psksecret \*\*\*\*\*\*\* 
```

```txt
next end 
```

```txt
config vpn ipsec phase2-interface edit "ddns6" set phase1name "ddns6" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set src-addr-type subnet6 set dst-addr-type subnet6 set src-subnet6 2003:1:1:1::/64 next end 
```

# FQDN resolves the IPv6 address

```txt
diagnose test application dnsproxy 7  
vfid=0, name=rgwa61.vpnlab.org, ttl=3600:3547:1747  
2003:33:1:1::22 (ttl=3600) 
```

# FortiGate uses FQDN to connect to the IPv6 device

diagnose vpn tunnel list name ddns6   
list ipsec tunnel by names in vd 0   
name=ddns6 ver=2 serial=2 2003:33:1:1::1:0->2003:33:1:1::22:0 dst_mtu=1500   
bound_if=32 lgwy=static/1 tun=intf/0 mode $\equiv$ auto/1 encaps=none/520 options[0208]=npu frag-rfc run_ state $=$ 0 acceptTraffic $\coloneqq$ 1 overlay_id $=$ 0   
proxyid_num $=$ 1 child_num $=$ 0 refcnt $= 10$ ilast $= 9$ olast $= 9$ ad $= /0$ stat: rxp $=$ 0 txp $=$ 0 rxb $=$ 0 txb $=$ 0   
dpd: mode $\equiv$ on-idle on $=$ 1 idle $=$ 20000ms retry $= 3$ count $=$ 0 seqno $= 72340$ natt: mode $\equiv$ none draft $=$ 0 interval $=$ 0 remote_port $=$ 0   
proxyid=ddns6 proto $=$ 0 sa $=$ 1 ref $=$ 2 serial $=$ 1 src: 0:2003:1:1:1::/64:0 dst: 0:::/0:0   
SA: ref $=$ 3 options $= 10226$ type $= 00$ soft $= 0$ mtu $= 1422$ expire $= 42680 / 0B$ replaywin $= 2048$ seqno $=$ 1 esn $=$ 0 replaywin_lastseq $\equiv$ 0000000 itn $=$ 0 qat $=$ 0 hash_search_len $= 1$ life: type $=$ 01 bytes $= 0 / 0$ timeout $= 42901 / 43200$ dec: spi $\equiv$ ac7a5718 esp $\equiv$ aes key $= 16$ 9976b66280cc49f500d8edca093e03fb ah $\equiv$ sha1 key $= 20$ 4d94d76fc18df5a180c52e0a6cd5f430fde48fe8 enc: spi $\equiv$ 7ab888ec esp $\equiv$ aes key $= 16$ 841a95d3ee5ea5108a2ba269b74998d1 ah $\equiv$ sha1 key $= 20$ edo5b2d27776e30149ee36af4fd4626681c2a3a1 dec: pkts/bytes $= 0 / 0$ ,enc: pkts/bytes $= 0 / 0$ npu_flag $\equiv$ 00 npu_rgwy $\equiv$ 2003:33:1:1::22 npu_lgwy $\equiv$ 2003:33:1:1::1 npu_solid $\equiv$ 0 dec_npuid $\equiv$ 0 enc_npuid $\equiv$ O run_tally $\equiv$ 1 


The tunnel can still connect to the FQDN address when the IPv6 address changes


```txt
# diagnose debug application Ike -1
# diagnose debug enable
ike 0:ddns6: set oper down
ike 0:ddns6: carrier down
ike shrank heap by 159744 bytes
ike 0: cache rebuild start
ike 0:ddns6: sending DNS request for remote peer rgwa61.vpnlab.org
ike 0: send IPv6 DNS query : rgwa61.vpnlab.org
ike 0: cache rebuild done
ike 0:ddns6: remote IPv6 DDNS gateway is empty, retry to resolve it
ike 0: DNS response received for remote gateway rgwa61.vpnlab.org
ike 0: DNS rgwa61.vpnlab.org -> 2003:33:1:1::33
ike 2: test:46932: could not send IKE Packet(P1_RETRANMIT):50.1.1.1:500->50.1.1.2:500, len=716:
error 101:Network is unreachable
ike 0:ddns6: remote IPv6 DDNS gateway is empty, retry to resolve it
ike 0:ddns6: 'rgwa61.vpnlab.org' resolved to 2003:33:1:1::33
ike 0: cache rebuild start
ike 0:ddns6: local:2003:33:1:1::1, remote:2003:33:1:1::33
ike 0:ddns6: cached as static-ddns.
ike 0: cache rebuild done
ike 0:ddns6: auto-negotiate connection
ike 0:ddns6: created connection: 0x155aa510 32 2003:33:1:1::1->2003:33:1:1::33:500.
...
...
...
ike 0:ddns6:46933:ddn6:47779: add IPsec SA: SPIs=ac7a5719/7ab888ed
ike 0:ddns6:46933:ddn6:47779: IPsec SA dec spi ac7a5719 key 16:0F27F1D1D02496F90D15A30E2C032678
auth 20:46564E0E86A054374B31E58F95E4458340121BCE
ike 0:ddns6:46933:ddn6:47779: IPsec SA enc spi 7ab888ed key 16:926B12908EE670E1A5DDA6AD8E96607B
auth 20:42BF438DC9867B837B0490EAB08E329AB62CBE3
ike 0:ddns6:46933:ddn6:47779: added IPsec SA: SPIs=ac7a5719/7ab888ed
ike 0:ddns6:46933:ddn6:47779: sending SNMP tunnel UP trap
ike 0:ddns6: carrier up 
```

# Resuming sessions for IPsec tunnel IKE version 2

FortiOS supports session resumptions for IPsec tunnel IKE version 2. This feature enhances the user experience by maintaining the tunnel in an idle state, which allows for uninterrupted usage even after a client resumes from sleep or when connectivity is restored after a disruption. Furthermore, it removes the necessity for re-authentication when reconnecting, making the process more efficient. 

```txt
config vpn ipsec phase1-interface edit <phase 1 name> set client-resume enable set client-resume-interval {integer length of idle time} next end 
```

# Example

In the following example, the client FortiGate will be configured to enable session resumption after returning from an idle state. The resume interval will be set as 120 seconds and the interface status will be tested when the client resumes within and past this interval. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/24c92369e62e10e973cf70f4b78a1fdbcaedd54f9214669c8d79cccc8bb2f3e9.jpg)


This example uses a pre-shared key for authentication, although signature authentication can also be used. 

# To enable session resumption for IPsec tunnel IKE version 2:

1. Configure IPsec VPN for the dialup client FortiGate: 

a. Configure the IPsec phase 1 interface: 

```txt
config vpn ipsec phase1-interface edit "toServer" set interface "port9" set Ike-version 2 set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set dpd on- idle set remote-gw 173.1.1.1 set psksecret \*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* next end 
```

b. Configure the IPsec phase 2 interface: 

```txt
config vpn ipsec phase2-interface edit "toServer" set phase1name "toServer" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 next end 
```

c. Configure the firewall policy: 

```tcl
config firewall policy  
edit 1  
set srcintf "port2"  
set dstintf "toServer"  
set action accept  
set srcaddr "10.1.100.0"  
set dstaddr "192.168.5.0"  
set schedule "always"  
set service "ALL" 
```

```txt
next  
edit 2  
set srcintf "toServer"  
set dstintf "port2"  
set action accept  
set srcaddr "192.168.5.0"  
set dstaddr "10.1.100.0"  
set schedule "always"  
set service "ALL"  
next  
end 
```

2. Configure IPsec VPN for the dialup server FortiGate: 

a. Configure the IPsec phase 1 interface: 

```txt
config vpn ipsec phase1-interface edit "toClient" set type dynamic set interface "port8" set Ike-version 2 set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set dpd on-idle set client-resume enable set client-resume-interval 120 set psksecret \*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* next end 
```

b. Configure the IPsec phase 2 interface: 

```txt
config vpn ipsec phase2-interface edit "toClient" set phase1name "toClient" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 next end 
```

c. Configure the firewall policy: 

```tcl
config firewall policy  
edit 1  
set srcintf "port2"  
set dstintf "toClient"  
set action accept  
set srcaddr "192.168.5.0"  
set dstaddr "all"  
set schedule "always" 
```

```txt
set service "ALL"  
next  
edit 2  
set srcintf "toClient"  
set dstintf "port2"  
set action accept  
set srcaddr "all"  
set dstaddr "192.168.5.0"  
set schedule "always"  
set service "ALL"  
next  
end 
```

3. Check the IPsec phase 1 and phase 2 interface status and the client resume messages: 

a. In the following scenario, the client becomes idle or has connectivity issues but resumes within the set 120 second interval: 

```txt
# diagnose debug application ike -1  
ike V=root:0:toClient_0: starting client-resume sleep period 120 sec (1)  
ike V=root:0: comes 11.101.1.1:500->173.1.1.1:500, ifindex=16, vrf=0, len=632...  
ike V=root:0: IKEv2 exchange=SA_INIT id=dfa40e0473d89550/0000000000000000 len=632  
ike V=root:0: toClient_0: client has resumed (1)  
ike 0: toClient_0:10: out  
6749C602DDF25B141E24AC649641D2242E2025000000002000005000000343F9A56C6D16E93E2F5D7BC7F66  
DC7CBDB3E44EA75F0A87A3238DCC08EE0BF478817EC93DF72EB2B3E027D695FACECF4E  
ike V=root:0: toClient_0:11: toClient:30: sending SNMP tunnel UP trap  
ike V=root:0: toClient_0: tunnel up event 
```

b. In the following scenario, the client becomes idle or has connectivity issues but the set 120 second interval expires before it resumes. Therefore, the tunnel is not maintained: 

```txt
# diagnose debug application ike -1  
ike V=root:0:toClient_0:9: sent IKE msg (RETRANSMIT_INFORMATIONAL): 173.1.1.1:500->11.101.1.1:500, len=80, vrf=0, id=e50861aebc1e5b1a/6457ea1e8512148c, oif=16  
ike V=root:0:toClient_0: link is idle 16 173.1.1.1->11.101.1.1:0 dpd=1 seqno=2 rr=0  
ike V=root:0:toClient_0:9: send IKEv2 DPD probe, seqno 2  
ike V=root:0:toClient_0:9: e50861aebc1e5b1a/6457ea1e8512148c retransmission timeout  
ike V=root:0:toClient_0: starting client-resume sleep period 120 sec (1)  
ike V=root:0:toClient_0: client-resume sleep period has expired (1)  
ike V=root:0:toClient_0: going to be deleted  
ike V=root:0:toClient_0: flushing  
ike V=root:0:toClient_0: deleting IPsec SA with SPI 30c477cd  
ike V=root:0:toClient_0:toClient: deleted IPsec SA with SPI 30c477cd, SA count: 0  
ike V-toClient_0:0:toClient_0:23: del route 0.0.0.0/0.0.0.0 tunnel 11.101.1.1 oif toClient_0(45) metric 15 priority 1  
ike V=root:0:toClient_0: sending SNMP tunnel DOWN trap for toClient  
ike V=root:0:toClient_0: last dialup SA expired while client sleeping  
ike V=root:0:toClient_0: flushed 
```

# Phase 2 configuration

After phase 1 negotiations end successfully, phase 2 begins. In Phase 2, the VPN peer or client and the FortiGate exchange keys again to establish a secure communication channel. The phase 2 proposal parameters select the encryption and authentication algorithms needed to generate keys for protecting the implementation details of security associations (SAs). The keys are generated automatically using a Diffie-Hellman algorithm. 

The basic phase 2 settings associate IPsec phase 2 parameters with the phase 1 configuration that specifies the remote end point of the VPN tunnel. In most cases, you need to configure only basic Phase 2 settings. 

Some settings can be configured in the CLI. The following options are available in the VPN Creation Wizard after the tunnel is created: 

<table><tr><td colspan="2">New Phase 2</td></tr><tr><td>Name</td><td>Phase 2 definition name.</td></tr><tr><td>Local Address</td><td>A value of 0.0.0.0/0 means all IP addresses behind the local VPN peer. Add a specific address or range to allow traffic from and to only this local address.See Quick mode selectors on page 2611.</td></tr><tr><td>Remote Address</td><td>Enter the destination IP address that corresponds to the recipients or network behind the remote VPN peer. A value of 0.0.0.0/0 means all IP addresses behind the remote VPN peer.See Quick mode selectors on page 2611.</td></tr><tr><td>Advanced</td><td>Select the encryption and authentication algorithms that will be proposed to the remote VPN peer. To establish a VPN connection, at least one of the proposals specified must match the configuration on the remote peer.</td></tr><tr><td>Encryption</td><td>The following symmetric-key encryption algorithms are available:NULL: do not use an encryption algorithm.DES: Digital Encryption Standard, a 64-bit block algorithm that uses a 56-bit key.3DES: triple-DES; plain text is encrypted three times by three keys.AES128: Advanced Encryption Standard, a 128-bit block algorithm that uses a 128-bit key.AES128GCM: AES in Galois/Counter Mode, a 128-bit block algorithm that uses a 128-bit key. Only available for IKEv2.AES192: a 128-bit block algorithm that uses a 192-bit key.AES256: a 128-bit block algorithm that uses a 256-bit key.AES256GCM: AES in Galois/Counter Mode, a 128-bit block algorithm that uses a 256-bit key. Only available for IKEv2.CHACHA20POLY1305: a 128-bit block algorithm that uses a 128-bit key and a symmetric cipher. Only available for IKEv2.</td></tr><tr><td></td><td>See ChaCha20 and Poly1305 AEAD cipher on page 2613, AES-GCM for IKEv2 phase 1 on page 2613, and HMAC settings.</td></tr><tr><td>Authentication</td><td>The following message digests that check the message authenticity during an encrypted session are available:NULL: do not use a message digest.MD5: message digest 5.SHA1: secure hash algorithm 1; a 160-bit message digest.SHA256: a 256-bit message digest.SHA384: a 384-bit message digest.SHA512: a 512-bit message digest.See also HMAC settings.</td></tr><tr><td>Enable Replay Detection</td><td>Replay attacks occur when an unauthorized party intercepts a series of IPsec packets and replays them back into the tunnel.Replay detection allows the FortiGate to check all IPsec packets to see if they have been received before. If any encrypted packets arrive out of order, the FortiGate discards them.Note that 64-bit extended sequence numbers (as described in RFC 4303, RFC 4304 as an addition to IKEv1, and RFC 5996 for IKEv2) are supported for IPsec when replay detection is enabled.</td></tr><tr><td>Enable Perfect Forward Secrecy (PFS)</td><td>Perfect forward secrecy (PFS) improves security by forcing a new Diffie-Hellman exchange whenever keylife expires.</td></tr><tr><td>Diffie-Hellman Group</td><td>Asymmetric key algorithms used for public key cryptography.Select one or more from groups 1, 2, 5, and 14 through 32. At least one of the Diffie-Hellman Groups (DH) settings on the remote peer or client must match one the selections on the FortiGate. Failure to match one or more DH groups will result in failed negotiations.</td></tr><tr><td>Local Port</td><td>Enter the port number that the local VPN peer uses to transport traffic related to the specified service (protocol number). The range is from 0 to 65535. To specify all ports, select All, or enter 0.</td></tr><tr><td>Remote Port</td><td>Enter the port number that the remote VPN peer uses to transport traffic related to the specified service (protocol number). To specify all ports, select All, or enter 0.</td></tr><tr><td>Protocol</td><td>Enter the IP protocol number of the service. To specify all services, select All, or enter 0.</td></tr><tr><td>Auto-negotiate</td><td>Select this option for the tunnel to be automatically renegotiated when the it expires. See Auto-negotiate on page 2612.</td></tr><tr><td>Autokey Keep Alive</td><td>Select this option for the tunnel to remain active when no data is being processed.</td></tr><tr><td>Key Lifetime</td><td>Select the method for determining when the phase 2 key expires:Seconds</td></tr></table>

l Kilobytes 

l Both 

Enter a corresponding value for Seconds and/or Kilobytes in the text boxes. 

If Both is selected, the key expires when either the time has passed or the number of kilobytes have been processed. 

# Quick mode selectors

Quick mode selectors determine which IP addresses can perform IKE negotiations to establish a tunnel. By only allowing authorized IP addresses access to the VPN tunnel, the network is more secure. 

The default settings are as broad as possible: any IP address or configured address object using any protocol on any port. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/1162fd3b2a062425e034d9839098f0c7f3044b2496b2e72a889a4801669b4593.jpg)


While the dropdown menus for specifying an address also show address groups, the use of address groups may not be supported on a remote endpoint device that is not a FortiGate. 

When configuring a quick mode selector for Local Address and Remote Address, valid options include IPv4 and IPv6 single addresses, subnets, or ranges. 

There are some configurations that require specific selectors: 

l The VPN peer is a third-party device that uses specific phase2 selectors. 

l The FortiGate connects as a dialup client to another FortiGate, in which case (usually) you must specify a local IP address, IP address range, or subnet. However, this is not required if you are using dynamic routing and mode-cfg. 

With FortiOS VPNs, your network has multiple layers of security, with quick mode selectors being an important line of defense: 

l Routes guide traffic from one IP address to another. 

l Phase 1 and phase 2 connection settings ensure there is a valid remote end point for the VPN tunnel that agrees on the encryption and parameters. 

l Quick mode selectors allow IKE negotiations only for allowed peers. 

l Security policies control which IP addresses can connect to the VPN. 

l Security policies also control what protocols are allowed over the VPN along with any bandwidth limiting. 

If you are editing an existing phase 2 configuration, the local address and remote address fields are unavailable if the tunnel has been configured to use firewall addresses as selectors. This option exists only in the CLI. 

# Using the add-route option

Consider using the add-route option to add a route to a peer destination selector in phase 2 to automatically match the settings in phase 1. 

# To configure add-route:

```txt
config vpn ipsec {phase2 | phase2-interface}  
edit <name>  
set add-route {phase1 | enable | disable}  
next  
end 
```

# Auto-negotiate

By default, the phase 2 security association (SA) is not negotiated until a peer attempts to send data. The triggering packet and some subsequent packets are dropped until the SA is established. Applications normally resend this data, so there is no loss, but there might be a noticeable delay in response to the user. 

If the tunnel goes down, the auto-negotiate feature (when enabled) attempts to re-establish the tunnel. Auto-negotiate initiates the phase 2 SA negotiation automatically, repeating every five seconds until the SA is established. 

Automatically establishing the SA can be important for a dialup peer. It ensures that the VPN tunnel is available for peers at the server end to initiate traffic to the dialup peer. Otherwise, the VPN tunnel does not exist until the dialup peer initiates traffic. 

# To configure auto-negotiate:

```txt
config vpn ipsec phase2 edit <phase2_name> set auto-negotiate enable next end 
```

# Installing dynamic selectors via auto-negotiate

The IPsec SA connect message generated is used to install dynamic selectors. These selectors can be installed via the auto-negotiate mechanism. When phase 2 has auto-negotiate enabled, and phase 1 has mesh-selector-type set to subnet, a new dynamic selector will be installed for each combination of source and destination subnets. Each dynamic selector will inherit the auto-negotiate option from the template selector and begin SA negotiation. Phase 2 selector sources from dialup clients will all establish SAs without traffic being initiated from the client subnets to the hub. 

# DHCP

The dhcp-ipsec option lets the FortiGate assign VIP addresses to FortiClient dialup clients through a DHCP server or relay. This option is only available if the remote gateway in the phase 1 configuration is set to dialup user, and it only works in policy-based VPNs. 

With dhcp-ipsec, the FortiGate dialup server acts as a proxy for FortiClient dialup clients that have VIP addresses on the subnet of the private network behind the FortiGate. In this case, the FortiGate dialup server acts as a proxy on the local private network for the FortiClient dialup client. A host on the network behind the dialup server issues an ARP request, corresponding to the device MAC address of the FortiClient 

host (when a remote server sends an ARP to the local FortiClient dialup client). The FortiGate then answers the ARP request on behalf of the FortiClient host, and then forwards the associated traffic to the FortiClient host through the tunnel. 

Acting as a proxy prevents the VIP address assigned to the FortiClient dialup client from causing possible ARP broadcast problems—the normal and VIP addresses can confuse some network switches when two addresses have the same MAC address. 

# ChaCha20 and Poly1305 AEAD cipher

In IKEv2 to support RFC 7634, the ChaCha20 and Poly1305 crypto algorithms can be used together as a combined mode AEAD cipher (like AES-GCM) in the crypto_ftnt cipher in cipher_chacha20poly1305.c: 

```txt
config vpn ipsec phase2-interface edit <name> set phase1name <name> set proposal chacha20poly1305 next end 
```

# AES-GCM for IKEv2 phase 1

In IKEv2 to support RFC 5282, the AEAD algorithm AES-GCM supports 128- and 256-bit variants: 

```txt
config vpn ipsec phase2-interface edit <name> set phase1name <name> set proposal [aes128gcm | aes256gcm] next end 
```

# Post-Quantum readiness

l IPsec key retrieval with a QKD system on page 2613 

l Post-Quantum Cryptography for IPsec key exchange on page 2619 

l Applying hybrid QKD and PQC in IPsec key establishment on page 2626 

# IPsec key retrieval with a QKD system

FortiGates support IPsec key retrieval with a quantum key distribution (QKD) system using the ETSI standardized API. A QKD server, which is also referred to as Key Management Entity (KME) or Key Management Server (KMS) is responsible for delivering quantum-generated cryptographic keys for FortiGate to use in IKE SAs. 

This eliminates the Key Exchange and negotiation process by delivering keys directly for use for the IPSec SA (Security Association). This has the advantage of being quantum-safe, no longer depending on the DH 

key exchange, higher entropy and more resilience in case IKE negotiations is compromised. This also enhances efficiency in IPsec key management. 

```txt
config vpn qkd edit <name> set server <string> set port <integer> set id <string> set peer <string> set certificate <certificate_name> next end 
```

```txt
server <string> Enter the IPv4, IPv6, or DNS address of the key management entity (KME). 
```

```txt
port <integer> Enter the port to connect to on the KME, 1 - 65535. 
```

```txt
id <string> Enter the quantum key distribution ID assigned by the KME. 
```

```txt
peer <string> Enter the peer or peer group to authenticate with the quantum key device's certificate. 
```

```txt
certificate <certificate_ Enter the name of up to four certificates to offer to the KME. name> 
```

```txt
config ipsec phase1-interface edit <name> set qkd {disable | allow | require} set qkd-profile <profile> next end 
```

```typescript
qkd {disable | allow | disable: Do not use QKD server. require} allow: Allowed but does not require the use of QKD server 
```

```txt
qkd-profile <profile> Name of the profile created from config vpn qkd. 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/1e33c5bd4317f396cb22279b6f6f24b829583e524b21c74fc9923755858532dd.jpg)


When QKD is enabled, PFS (Perfect Forward Secrecy) is disabled, and DH Group cannot be configured in Phase 2. 

# Example

In this example, a quantum key distribution (QKD) system is deployed to perform central IPsec key management. The FortiGates installed as security gateways will terminate large amount of IPsec tunnels. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/21b91d3a17f881d5f23e94deec7ce40560a26ced6c3b6626583e9904ce040375.jpg)


# To configure IPsec key retrieval with a QKD system:

# 1. Configure FGT-A:

a. Configure the QKD profile: 

```txt
config vpn qkd edit "qkd_1" set server "172.16.200.83" set port 8989 set id "FGT-A" set peer "qkd" set certificate "FGT_qkd1" next end 
```

b. Configure the IPsec phase 1 interface settings: 

```txt
config vpn ipsec phase1-interface edit "site1" set interface "wan1" set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set qkd allow set qkd-profile "qkd_1" set remote-gw 173.1.1.1 set psksecret \*\*\*\*\*\*\*\* next end 
```

c. Configure the IPsec phase 2 interface settings: 

```txt
config vpn ipsec phase2-interface edit "site1" set phase1name "site1" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 next end 
```

2. Configure FGT-D: 

a. Configure the QKD profile: 

```txt
config vpn qkd edit "qkd_1" set server "172.16.200.83" set port 8989 set id "FGT-D" set peer "qkd" set certificate "FGT_qkd3" next end 
```

b. Configure the IPsec phase 1 interface settings: 

```txt
config vpn ipsec phase1-interface edit "site2" set interface "port25" set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set qkd require set qkd-profile "qkd_1" set remote-gw 11.101.1.1 set psksecret \*\*\*\*\*\*\*\* next end 
```

c. Configure the IPsec phase 2 interface settings: 

```txt
config vpn ipsec phase2-interface edit "site2" set phase1name "site2" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 next end 
```

# To verify the configuration:

1. Generate traffic between PC1 and PC4. 

2. Run diagnostics on FGT-A: 

a. Verify the IPsec phase 1 interface status: 

```textproto
diagnose vpn ike gateway list  
vd: root/0  
name: site1  
version: 1  
interface: wan1 17  
addr: 11.101.1.1:500 -> 173.1.1.1:500  
tun_id: 172.16.200.4/::172.16.200.4  
remote_location: 0.0.0.0 
```

```txt
network-id: 0  
transport: UDP  
created: 3s ago  
peer-id: 173.1.1.1  
peer-id-auth: no  
IKE SA: created 1/1 established 1/1 time 0/0/0 ms  
IPsec SA: created 1/1 established 1/1 time 30/30/30 ms  
id/spi: 21 ad7d995677250c7e/053f958ea7be66c8  
direction: initiator  
status: established 3-3s ago = 0ms  
proposal: aes128-sha256  
key: 5b198e1a431c20fb-c08135cf0c007704  
QKD: yes  
lifetime/rekey: 86400/86096  
DPD sent/recv: 00000000/00000000  
peer-id: 173.1.1.1 
```

b. Verify the IPsec phase 2 tunnel status: 

# diagnose vpn tunnel list   
list all ipsec tunnel in vd 0   
name $\equiv$ site1 ver $= 1$ serial $= 2$ 11.101.1.1:0->173.1.1.1:0 tun_id $= 172.16.200.4$ tun_ id6 $\coloneqq$ :172.16.200.4 dst_mtu $= 1500$ dpd-link $\equiv$ on weight $= 1$ bound_if $= 17$ lgwy $\equiv$ static/1 tun $\equiv$ intf mode $\equiv$ auto/1 encaps $\equiv$ none/552 options[0228] $\equiv$ npu frag-rfc run_state $= 0$ role $\equiv$ primary acceptTraffic $= 1$ overlay_id $= 0$ proxyid_num $= 1$ child_num $= 0$ refcnt $= 4$ ilast $= 12$ olast $= 11$ ad $= /0$ stat: rxp $= 1$ txp $= 2$ rxb $= 84$ txb $= 168$ dpd: mode $\equiv$ on-demand on $= 1$ idle $= 20000ms$ retry $= 3$ count $= 0$ seqno $= 0$ natt: mode $\equiv$ none draft $= 0$ interval $= 0$ remote_port $= 0$ fec: egress $= 0$ ingress $= 0$ proxyid $\equiv$ site1 proto $= 0$ sa $= 1$ ref $= 3$ serial $= 2$ src: 0:0.0.0.0-255.255.255.255:0   
dst: 0:0.0.0.0-255.255.255.255:0   
SA: ref $= 6$ options $= 10226$ type $= 00$ soft $= 0$ mtu $= 1438$ expire $= 42883 / 0B$ replaywin $= 2048$ seqno $= 3$ esn $= 0$ replaywin_lastseq $\equiv 00000002$ qat $= 0$ rekey $= 0$ hash_search_len $= 1$ life: type $= 01$ bytes $= 0 / 0$ timeout $= 42897 / 43200$ dec: spi $\equiv$ b2af532f esp $\equiv$ aes key $= 16$ c1d5d17e6bdecd5b145f672a5054cde1 ah $\equiv$ sha1 key $= 20$ O84f1cOfee48994f59a125606f9c757838dc2421 enc: spi $\equiv$ 3d14392a esp $\equiv$ aes key $= 16$ 66277c8cf2bddb2d12a9d829dde356ad ah $\equiv$ sha1 key $= 20$ fdbaa42cca5c3a9bffb1cfOfc74ff29a643a2b9f   
dec: pkts/bytes $= 1 / 84,$ enc: pkts/bytes $= 2 / 304$ npu_flag $\equiv 03$ npu_rgwy $= 173.1.1.1$ npu_lgwy $= 11.101.1.1$ npu_solid $= 4$ dec_npuid $= 2$ enc_npuid $= 2$ 

The IPsec tunnel is up and traffic passes through. 

c. Verify the IKE debug messages: 

```txt
# diagnose debug application Ike -1
...
ike V=root:0:site1:site1: IPsec SA connect 17 11.101.1.1->173.1.1.1:0 
```

```txt
ike V=root:0:site1:site1: using existing connection  
ike V=root:0:site1:site1: config found  
ike V=root:0:site1:site1: IPsec SA connect 17 11.101.1.1->173.1.1.1:500 negotiating  
ike 0:site1:20:site1:22: QKD initiator request  
ike 0:site1:20:site1:22: QKD initiator key-id '4e0592fe-9568-11ee-97b8-5fb93000b0c2'  
...  
ike V=root:0:site1:20:site1:22: add IPsec SA: SPIs=b2af532d/3d143928  
ike 0:site1:20:site1:22: IPsec SA dec spi b2af532d key 16:958EE561ABD2B6F0F4C6E042202F451E  
auth 20:4D694E6951ADB425A2A1C3261140957C9469A4DC  
ike 0:site1:20:site1:22: IPsec SA enc spi 3d143928 key 16:6016E26398B70E55A17EF73611B30028  
auth 20:357880E885F3ED23092233737B9FD0573DCB0D08  
ike V=root:0:site1:20:site1:22: added IPsec SA: SPIs=b2af532d/3d143928  
ike V=root:0:site1:20:site1:22: sending SNMP tunnel UP trap 
```


d. Verify the statistics for qkd_1:


```yaml
# diagnose vpn ike qkd qkd_1  
client.count.fd: now 0 max 1 total 3  
client.count.fp: now 0 max 1 total 3  
client.count.mmap: now 2 max 2 total 9  
client.event: 4  
client retry: 0  
client.cmd.request.initiator: 4  
client.cmd.request.responder: 0  
client.cmd-reply.initiator: 4  
client.cmd-reply.responder: 0  
server.boot.count: 3  
server.boot.last.time: 4295388395  
server.boot.last.age: 247  
server.stop.budget: 0  
server.stop.error: 0  
server.stop.auth.count: 0  
server.cmd.reading: 7  
server.cmd.read: 4  
server.cmd.request.initiator: 4  
server.cmd.request.responder: 0  
server.cmd-reply.initiator: 4  
server.cmd-reply.responder: 0  
server.auth.request.sending.count: 4  
server.auth.request.sending.last.time: 4295389413  
server.auth.request.sending.last.age: 237  
server.auth.request.sent.count: 4  
server.auth.request.sent.last.time: 4295389413  
server.auth.request.sent.last.age: 237  
server.auth.request.reading.count: 4  
server.auth.request.reading.last.time: 4295389413  
server.auth.request.reading.last.age: 237  
server.auth.request.read.count: 4  
server.auth.request.read.last.time: 4295389413  
server.auth.request.read.read.last.age: 237  
server.dns.addrs:  
server.curl.get.count: 4 
```

```txt
server curls.get.last.time:4295389413   
server curls.get.last.ago:237   
server curls.json.parse:4   
server curls.json parsed:4 
```

# Post-Quantum Cryptography for IPsec key exchange

IPsec key exchange supports Post-Quantum Cryptography (PQC) to enhance security with algorithms that protect against quantum computer attacks. This update ensures future-proof encryption and addresses vulnerabilities in traditional methods, aligning with upcoming security standards. 

PQC in IPsec applies Hybrid Key Exchange per RFC 9370, which extends IKEv2 to perform multiple key exchanges in a single IKE SA establishment. It uses the IKE_INTERMEDIATE exchange from RFC 9242 to carry extra Key Exchanges (KEs) during initial SA setup. And it uses IKE_FOLLOWUP_KE for additional key exchanges when rekeying the IKE SA or creating additional child SAs in IKEv2 Phase 2. 

In addition to the classic DH key exchange, one or more post quantum Key Exchange Mechanisms (KEMs), such as ML KEM (Kyber), BIKE, HQC and FRODO are supported. When configuring Phase1 VPN settings, choose up to three KE groups in each round of additional key exchanges. Choose up to seven rounds of additional key exchanges (for example, ADDKE1, ADDKE2, and so on). 

While FortiOS allows users to specify various KE groups and mechanisms, only the following KE groups are standardized by NIST and are FIPS 203 compliant: 

l ML-KEM-512 

l ML-KEM-768 

l ML-KEM-1024 

FIPS 203, also known as the Module-Lattice-Based Key-Encapsulation Mechanism (ML-KEM) Standard, is a set of guidelines established by the National Institute of Standards and Technology (NIST). These guidelines specify the use of lattice-based cryptographic algorithms for key encapsulation mechanisms, which are crucial for secure communication in various applications. 

The three parameter sets offer different levels of security and performance: 

<table><tr><td>ML-KEM-512</td><td>Provides a balance between security and efficiency, suitable for environments where moderate security is sufficient.</td></tr><tr><td>ML-KEM-768</td><td>Offers a higher level of security compared to ML-KEM-512, making it suitable for more sensitive applications.</td></tr><tr><td>ML-KEM-1024</td><td>Delivers the highest level of security among the three, ideal for highly sensitive data and critical applications.</td></tr></table>

See FIPS203 and Module-Lattice-Based Key-Encapsulation Mechanism Standard for more information. 

# CLI configuration

The following commands can be used to enable and configure PQC: 

```txt
config vpn ipsec phase1-interface edit <name> 
```

```tcl
set addke1 <option1>, <option2>, <option3>  
set addke2 <option1>, <option2>, <option3>  
set addke3 <option1>, <option2>, <option3>  
set addke4 <option1>, <option2>, <option3>  
set addke5 <option1>, <option2>, <option3>  
set addke6 <option1>, <option2>, <option3>  
set addke7 <option1>, <option2>, <option3>  
set childless-ike enable  
next  
end  
config vpn ipsec phase2-interface  
edit <name>  
set addke1 <option1>, <option2>, <option3>  
set addke2 <option1>, <option2>, <option3>  
set addke3 <option1>, <option2>, <option3>  
set addke4 <option1>, <option2>, <option3>  
set addke5 <option1>, <option2>, <option3>  
set addke6 <option1>, <option2>, <option 
```

# Example

A financial institution uses IPsec VPN to move sensitive customer data, such as account numbers, social insurance numbers, and credit card information. The current encryption used is based on traditional algorithms, which could be vulnerable to attacks from quantum computers in the future. By implementing Post-Quantum Cryptography, the financial institution can ensure that their data remains secure even as technology advances, protecting themselves and their customers from potential breaches due to advancements in computing power. This ensures compliance with regulatory requirements and maintains customer trust. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/db2dfa39806bc44686098b3d5811fde32931f4e1c25ade792ed7f78d94cd0f50.jpg)


# To enable PQC in the GUI:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/f46001423c8dd2525d392d6839ef1ee8132599bc8c9022b8cee9f7a4b291ccbf.jpg)


This is a site-to-site VPN setup. Only the new configuration is being demonstrated in the GUI for this example. For more information, see Basic site-to-site VPN with preshared key on page 2655. 

1. Go to VPN > VPN Tunnels. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/fabff4e57e87f2dc953d070bb34a4290a350eb6cfb23d08ab3f1922bd771242f.jpg)


2. Double-click the VPN Tunnel to open it for editing. 

3. Scroll down to Post Quantum Cryptography Additional Key Exchanges, and click Create new. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/457c9c2fcfdde50de6bf800b0af14a160dc064c3973eb4cf004104b99f0c5064.jpg)


4. Set Transform  type. Each transform type represents an additional round of KE exchange in addition to the DH group Key Exchange. A total of seven transform types can be created. 

5. For each Transform  type, select up to three KE groups, and click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/3476993eea59aea1aa2de51c1d5aa62112fd3a0f1e8b56f8db05fb24a8e6d2aa.jpg)


6. In Phase 2 selectors, click Create new and repeat the steps above. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/0ae7198defc0c8c1f69701c4a90ff4ef7dab280adb27f1c818b3ff1201d2f5f2.jpg)


7. Click OK to save the tunnel. 

# To enable PQC key exchange for an IPsec tunnel in the CLI:

# 1. Configure FGT-C:

```txt
config vpn ipsec phase1-interface edit "site_002" set interface "port1" set Ike-version 2 set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set addke1 35 36 37 set addke2 1083 set childless-ike enable set transport auto set remote-gw 172.16.200.9 set psksecret XXXXX next end config vpn ipsec phase2-interface edit "site_002" set phase1name "site_002" set addke1 1090 set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 
```

```txt
next end 
```


2. Configure FGT-D:


```txt
config vpn ipsec phase1-interface edit "site_001" set interface "port1" set Ike-version 2 set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set addke1 35 36 37 set addke2 1083 set childless-ike enable set transport auto set remote-gw 172.16.200.8 set psksecretXXXXX next end config vpn ipsec phase2-interface edit "site_001" set phase1name "site_001" set addke1 1090 set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 next end 
```


3. Verify the IPsec VPN tunnel state on FGT-D:


```txt
diagnose vpn ike gateway list  
vd: root/0  
name: site_001FFFFFFP1  
version: 2  
interface: port1 9  
addr: 172.16.200.9:500 -> 172.16.200.8:500  
tun_id: 172.16.200.8/::172.16.200.8  
remote_location: 0.0.0.0  
network-id: 0  
transport: UDP  
created: 88s ago  
peer-id: 172.16.200.8  
peer-id-auth: no  
pending-queue: 0  
PPK: no  
IKE SA: created 1/1 established 1/1 time 0/0/0 ms  
IPsec SA: created 1/1 established 1/1 time 0/0/0 ms  
id/spi: 111 7316ebc639a46c4b/4be2fd15d7304333 
```

```txt
direction: responder  
status: established 88-88s ago = 0ms  
proposal: aes128-sha256  
child: no  
SK_ei: 5a81d7880641e298-3c6cd9753e62c482  
SK_er: b52ad6f1590ca132-86245f3df596eb32  
SK.ai: 00d051d432556218-5708374c8496c37e-aef06d7d0457bebd-506bd9034bdd1c30  
SK_ar: 15dac6f288163198-2c34b87dda107af7-6db98a53b29cf757-0d6d5b8020cc8d47  
PPK: no  
message-id sent/recv: 0/6  
QKD: no  
PQC-KEM (IKE): yes  
PQC-KEM (all IPsec): yes  
lifetime/rekey: 86400/86041  
DPD sent/recv: 00000000/00000000  
peer-id: 172.16.200.8 
```


4. Verify the IKE debug output:


```ini
#diagnose debug enable
#diagnose debug application Ike -1
ike V=root:0:site_002PPPPPP1:14: initiator received SA_INIT response
ike V=root:0:site_002PPPPPP1:14: processing notify type NAT_DETECTION_SOURCE_IP
ike V=root:0:site_002PPPPPP1:14: processing NAT-D payload
ike V=root:0:site_002PPPPPP1:14: NAT not detected
ike V=root:0:site_002PPPPPP1:14: process NAT-D
ike V=root:0:site_002PPPPPP1:14: processing notify type NAT_DETECTION_DESTINATION_IP
ike V=root:0:site_002PPPPPP1:14: processing NAT-D payload
ike V=root:0:site_002PPPPPP1:14: NAT not detected
ike V=root:0:site_002PPPPPP1:14: process NAT-D
ike V=root:0:site_002PPPPPP1:14: processing notify type FRAGMENTATIONSupportedED
ike V=root:0:site_002PPPPPP1:14: processing notify type CHILDLESS_IKEV2-supportedED
ike V=root:0:site_002PPPPPP1:14: processing notify type INTERMEDIATE_EXCHANGESupportedED
ike V=root:0:site_002PPPPPP1:14: incoming proposal:
ike V=root:0:site_002PPPPPP1:14: proposal id = 1:
ike V=root:0:site_002PPPPPP1:14: protocol = IKEv2:
ike V=root:0:site_002PPPPPP1:14: encapsulation = IKEv2/none
ike V=root:0:site_002PPPPPP1:14: type=ENCR, val=AES_CBC (key_len = 128)
ike V=root:0:site_002PPPPPP1:14: type=INTEGR, val=AUTH_HMAC_SHA2_256_128
ike V=root:0:site_002PPPPPP1:14: type=PRF, val=PRF_HMAC_SHA2_256
ike V=root:0:site_002PPPPPP1:14: type=DH_GROUP, val=MODP2048.
ike V=root:0:site_002PPPPPP1:14: type=ADDKE1, val=ML-KEM-512.
ike V=root:0:site_002PPPPPP1:14: type=ADDKE2, val=FRODO L1.
ike V=root:0:site_002PPPPPP1:14: matched proposal id 1
ike V=root:0:site_002PPPPPP1:14: proposal id = 1:
ike V=root:0:site_002PPPPPP1:14: protocol = IKEv2:
ike V=root:0:site_002PPPPPP1:14: encapsulation = IKEv2/none
ike V=root:0:site_002PPPPPP1:14: type=ENCRC, val=AES_CBC (key_len = 128)
ike V=root:0:site_002PPPPPP1:14: type=INTEGR, val=AUTH_HMAC_SHA2_256_128
ike V=root:0:site_002PPPPPP1:14: type=PRF, val=PRF_HMAC_SHA2_256
ike V=root:0:-site_002PPPPPP1:14: type=DH_GROUP, val=MODP2048.
ike V=root:0:site_002PPPPPP1:14: type=ADDKE1, val=ML-KEM-512. 
```

```vhdl
ike V=root:0:site_002PPPPP1:14: type=ADDKE2, val=FRODO L1.  
ike V=root:0:site_002PPPPP1:14: lifetime=86400  
ike V=root:0:site_002PPPPP1:14: compute DH shared secret request pending  
ike 0:site_002PPPPP1:14: IKE SA 1d7b30eb8916377b/bcc3ac86051fd55c SK_ei  
16:636BFFEC63FB7B02AC3C55CBC2A615ED  
ike 0:site_002PPPPP1:14: IKE SA 1d7b30eb8916377b/bcc3ac86051fd55c SK(er  
16:EBA51E65F2E101A6922C728D8507B1D6  
ike 0:site_002PPPPP1:14: IKE SA 1d7b30eb8916377b/bcc3ac86051fd55c SK_aik  
32:146F21B8D780175B7CF3C13475754B5296D11E0658695F77E7688C33681AA8A6  
ike 0:site_002PPPPP1:14: IKE SA 1d7b30eb8916377b/bcc3ac86051fd55c SK_ar  
32:ADA3A9275B35CD2309B73FCE7A17AD0A75DC5F98A4D4FF008D7503CD6A69EA94  
ike V=root:0:site_002PPPPP1:14: initiator preparing INTERMEDIATE msg  
ike V=root:0:site_002PPPPP1:14: generating KE for group 35  
ike 0:site_002PPPPP1:14: enc  
ike V=root:0:site_002PPPPP1:14: initiator received INTEREMDIATE response  
ike V=root:0:site_002PPPPP1:14: processing KE group 35  
ike V=root:0:site_002PPPPP1:14: KEM decapsulate okay  
ike 0:site_002PPPPP1:14: IKE SA 1d7b30eb8916377b/bcc3ac86051fd55c SK_ei  
16:7D54A38F71768F91B32EA828521E56D7  
ike 0:site_002PPPPP1:14: IKE SA 1d7b30eb8916377b/bcc3ac86051fd55c SK(er  
16:AC66EF35E670D558A5704519E348BFD2  
ike 0:site_002PPPPP1:14: IKE SA 1d7b30eb8916377b/bcc3ac86051fd55c SK_aik  
32:39DED1A07EF0D0A37D2FA51AF478EC981E17D4092FA1DE3CF3A46EC8E28DD9E9  
ike 0:site_002PPPPP1:14: IKE SA 1d7b30eb8916377b/bcc3ac86051fd55c SK_ar  
32:3E8BBB57F90943DD289DDCDE742AC18DFBF0DA7590F9CEA5E413B02463BE4303  
ike V=root:0:site_002PPPPP1:14: initiator preparing INTERMEDIATE msg  
ike V=root:0:site_002PPPPP1:14: generating KE for group 1083  
ike V=root:0:site_002PPPPP1:14: splitting payload len=9624 into 10 fragments  
ike V=root:0:site_002PPPPP1:14:site_002:17: phase2 matched by subset  
ike V=root:0:site_002PPPPP1:14:site_002:17: accepted proposal;  
ike V=root:0:site_002PPPPP1:14:site_002:17: TSR_ 0 0.1.1.1.1.1.1.1.1.2.55.0  
ike V=root:0:site_002PPPPP1:14:site_002:17: TSi_ 0 0.1.1.2.2.2.2.2.2.2.55.0  
ike V=root:0:site_002PPPPP1:14:site_002:17: autokey  
ike V=root:0:site_002PPPPP1:14:site_002:17: incoming child SA proposal;  
ike V=root:0:site_002PPPPP1:14:site_002:17: proposal id = 1;  
ike V=root:0:site_002PPPPP1:14:site_002:17: protocol = ESP;  
ike V=root:0:site_002PPPPP1:14:site_002:17: encapsulation = TUNNEL  
ike V=root:O-site_oo2PPPPPpI : 14 : site_oo2 : 17 : type=ENCR, val=AES_CBC (key_len = 128)  
ike V=root : O-site_oo2PPPPPpI : 14 : site_oo2 : 17 : type=INTEGR, val=SHA  
ike V=root : O-site_oo2PPPPPpI : 14 : site_oo2 : 17 : type=DH_GROUP, val=MODP2O48  
ike V=root : O-site_oo2PPPPPpI : 14 : site_oo2 : 17 : type=ESN, val=NO  
ike V=root : O-site_oo2PPPPPpI : 14 : site_oo2 : 17 : type=ADDKEI, val=BIKE L3.  
ike V=root : O-site_oo2PPPPPpI : 14 : site_oo2 : 17 : type=ADDKEI, val=BIKE L5.  
ike V=root : O-site_oo2PPPPPpI : 14 : site_oo2 : 17 : type=ADDKEI, val=HQC128.  
ike V=root : O-site_oo2PPPPPpI : 14 : site_oo2 : 17 : type=ADDKEI, val=HQC192.  
ike V=root : O-site_oo2PPPPPpI : 14 : site_oo2 : 17 : type=ADDKEI, val=HQC256.  
ike V=root : O-site_oo2PPPPPpI : 14 : site_oo2 : 17 : type=ADDKEI, val=IO9O.  
ike V.root : O-site_oo2PPPPPpI : 14 : site_oo2 : 17 : matched proposal id 1  
ike V[root : O-site_oo2PPPPPpI : 14 : site_oo2 : 17 : proposal id = 1;  
ike V[root : O-site_oo2PPPPPpI : 14 : site_oo2 : 17 : protocol = ESP; 
```

```txt
ike V=root:0:site_002PPPPPP1:14:site_002:17: encapsulation = TUNNEL  
ike V=root:0:site_002PPPPPP1:14:site_002:17: type=ENCR, val=AES_CBC (key_len = 128)  
ike V=root:0:site_002PPPPPP1:14:site_002:17: type=INTEGR, val=SHA  
ike V=root:0:site_002PPPPPP1:14:site_002:17: type=DH_GROUP, val=MODP2048  
ike V=root:0:site_002PPPPPP1:14:site_002:17: type=ESN, val=NO  
ike V=root:0:site_002PPPPPP1:14:site_002:17: type=ADDKE1, val=BIKE L3.  
ike V=root:0:site_002PPPPPP1:14:site_002:17: type=ADDKE1, val=BIKE L5.  
ike V=root:0:site_002PPPPPP1:14:site_002:17: type=ADDKE1, val=HQC128.  
ike V=root:0:site_002PPPPPP1:14:site_002:17: type=ADDKE1, val=HQC192.  
ike V=root:0:site_002PPPPPP1:14:site_002:17: type=ADDKE1, val=HQC256.  
ike V=root:0:site_002PPPPPP1:14:site_002:17: type=ADDKE1, val=1090.  
ike V=root:0:site_002PPPPPP1:14:site_002:17: lifetime=43200  
ike V=root:0:site_002PPPPPP1:14:site_002:17: ADDKE negotiated  
ike V=root:0:site_002PPPPPP1:17: initiator preparing FOLLOW_UP_KE message (CHILD_SA)  
ike V=root:0:site_002PPPPPP1:17: construct KE grp (1090) payload  
ike V=root:0:site_002PPPPPP1:14: splitting payload len=3103 into 3 fragments 
```

# Applying hybrid QKD and PQC in IPsec key establishment

Independently, Quantum Key Distribution (IPsec key retrieval with a QKD system) and Post-Quantum Cryptography (Post-Quantum Cryptography for IPsec key exchange) can be used to secure the IPsec tunnel against future quantum threats. Together, FortiGate also supports the hybrid approach of applying QKD and PQC and Diffie-Heiman Exchange (DHE) together. 

This allows you to mix keys from QKD, PQC, and traditional Diffie-Hellman (DH) key exchange in establishing the IKE SA and IPsec SA, ensuring robust security and defense-in-depth. By combining different types of keys, users can achieve maximum resilience against potential threats. 

This feature can be used in environments handling highly sensitive data, necessitating the highest level of security. For example, a financial institution might use this feature in its network infrastructure to secure communications between different system components. This ensures that even if one key exchange method is compromised, the other methods will still provide secure communication. 

```tcl
config ipsec phase1-interface edit <name> set qkd {disable | allow | require} set qkd-profile <profile> set qkd-hybrid {disable | allow | require} next end 
```

```css
qkd-hybrid {disable | allow | require} 
```

l disable: Do not use QKD hybrid keys. 

l allow: Allowed but do not require the use of QKD hybrid keys. 

l require: Require the use of QKD hybrid keys. 

# Example

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/3a132cdba384c08cca606932e1b8f8c053b9fb1bb99d4aff4558522b0eb14766.jpg)


To configure IPsec key establishment with a QKD and PQC keys together by CLI: 

1. Configure FGT-A 

a. Configure the QKD profile: 

```txt
config vpn qkd edit "qkd_1" set server "10.1.100.9" set port 8989 set id "123456" set peer "qkdtest" next end 
```

b. Configure the IPsec phase1 interface: 

```txt
config vpn ipsec phase1-interface edit "test_qkd" set interface "port9" set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set dhgrp 21 set addke1 1080 set qkd require set qkd-hybrid require set qkd-profile "qkdtest" set remote-gw 173.1.1.1 set psksecret \*\*\*\*\*\*\*\* next end 
```

c. Configure the IPsec phase2 interface : 

```txt
config vpn ipsec phase2-interface edit "test_qkd" set phase1name "test_qkd" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 
```

```txt
set dhgrp 20 21 set addke1 35 next end 
```

2. Configure FGT-D 

a. Configure the QKD profile: 

```txt
config vpn qkd edit "qkdtest" set server "10.1.100.9" set port 8989 set id "123456" set peer "qkdtest" next end 
```

b. Configure the IPsec phase1 interface: 

```txt
config vpn ipsec phase1-interface edit "test_qkd" set interface "test_qkd" set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set dhgrp 21 set addke1 1080 set qkd require set qkd-hybrid require set qkd-profile "qkdtest" set remote-gw 11.101.1.1 set psksecret \*\*\*\*\*\*\*\* next   
end 
```

c. Configure the IPsec phase2 interface : 

```txt
config vpn ipsec phase2-interface edit "test_qkd" set phase1name "test_qkd" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set dhgrp 20 21 set addke1 35 next end 
```

# To verify the configuration on FGT-A:

1. Generate traffic between PC1 and PC4. 

2. Verify the IPsec phase1 interface status: 

```txt
# diagnose vpn ike gateway list  
vd: root/0  
name: test_qkd  
version: 2  
interface: port9 15  
addr: 11.101.1.1:500 -> 173.1.1.1:500  
tun_id: 173.1.1.1///173.1.1.1  
remote_location: 0.0.0.0  
network-id: 0  
transport: UDP  
created: 1557s ago  
peer-id: 173.1.1.1  
peer-id-auth: no  
pending-queue: 0  
PPK: no  
IKE SA: created 1/18 established 1/18 time 0/2/10 ms  
IPsec SA: created 1/33 established 1/18 time 0/16/20 ms  
id/spi: 67 bc882e536cbc7f1d/ede854f1e0dc71bb  
direction: responder  
status: established 17-17s ago = 0ms  
proposal: aes128-sha256  
child: yes  
SK_ei: 4e415c84e086e980-059f1be89239ec30  
SK_er: fb14db5b3718dad4-e7f5158308ba00c0  
SK.ai: 8894937bd4e66304-a5c64941dc08d544-c7d725408247cfc4-489a292a3fb44b51  
SK_ar: 0bbf85dcd9daaa1b-1f1e04318b69aaae-befc871e40f9ab4c-0d005f0f980a3d60  
message-id sent/recv: 0/1  
QKD: yes  
PQC-KEM (IKE): yes  
PQC-KEM (all IPsec): yes  
lifetime/rekey: 86400/86112  
DPD sent/recv: 00000000/00000000  
peer-id: 173.1.1.1 
```

3. Verify the IPsec phase2 interface status: 

# diagnose vpn tunnel list   
list all ipsec tunnel in vd 0   
name $\equiv$ test_qkd ver $= 2$ serial $= 1$ 11.101.1.1:0->173.1.1.1:0 nexthop $= 11$ .101.1.2 tun_id $= 173$ .1.1.1   
tun_id6 $\equiv$ :173.1.1.1 status $\equiv$ up dst_mtu $= 1500$ weight $= 1$ bound_if $= 15$ real_if $= 15$ lgwy $\equiv$ static/1 tun $\equiv$ intf mode $\equiv$ auto/1 encaps $\equiv$ none/552 options[0228] $\equiv$ npu frag-rfc run_state $= 0$ role $\equiv$ primary acceptTraffic $= 1$ overlay_id $= 0$ proxyid_num $= 1$ child_num $= 0$ refcnt $= 3$ ilast $= 1270$ olast $= 1270$ ad $= /0$ stat: rxp $= 69$ txp $= 70$ rxb $= 10420$ txb $= 5880$ dpd: mode $\equiv$ off   
natt: mode $\equiv$ none draft $= 0$ interval $= 0$ remote_port $= 0$ fec: egress $\equiv 0$ ingress $\equiv 0$ proxyid $\equiv$ test_qkd proto $= 0$ sa $= 1$ ref $= 2$ serial $= 2$ auto-negotiate   
src: 0:0.0.0.0-255.255.255.255:0 

```txt
dst: 0:0.0.0.0-255.255.255.255:0  
SA: ref=6 options=18227 type=00 soft=0 mtu=1438 expire=3297/0B replaywin=2048 seqno=1 esn=0 replaywin_lastseq=0000000 qat=0 rekey=0 hash_search_len=1  
life: type=01 bytes=0/0 timeout=3329/3600  
dec: spi=450287b6 esp=aes key=16 42551cf97c77fb110f44574e0b33b36a ah=sha1 key=20 640b627fb80f4342a488349bdd35437db381640c  
enc: spi=a8a6afc3 esp=aes key=16 238c43ac7ee569c20ba5861fb8336c9a ah=sha1 key=20 d1226a16bfecb186148aafbce42a5da34e246afb  
dec: pkts/bytes=0/0, enc: pkts/bytes=0/0  
npu_flag=03 npu_rgwy=173.1.1.1 npu_lgwy=11.101.1.1 npu_solid=1 dec_npuid=1 enc_npuid=1 
```


4. Verify IKE debug messages on:


# diagnose debug application ike -1  
...  
ike V=root:0:64555dc0381b820e/000000000000000:70: received notify type USE_QKD  
ike V=root:0:64555dc0381b820e/000000000000000:70: received notify type INTERMEDIATE_EXCHANGE-supported  
ike V=root:0:64555dc0381b820e/000000000000000:70: incoming proposal:  
ike V=root:0:64555dc0381b820e/000000000000000:70: proposal id = 1:  
ike V=root:0:64555dc0381b820e/000000000000000:70: protocol = IKEv2:  
ike V=root:0:64555dc0381b820e/000000000000000:70: encapsulation = IKEv2/none  
ike V=root:0:64555dc0381b820e/000000000000000:70: type=ENCR, val=AES_CBC (key_len = 128)  
ike V=root:0:64555dc0381b820e/000000000000000:70: type=INTEGR, val=AUTH_HMAC_SHA2_256_128  
ike V=root:0:64555dc0381b820e/00000000000000:70: type=PRF, val=PRF_HMAC_SHA2_256  
ike V=root:0:64555dc0381b82o/oooooooooooooooo:7o: type=DH_GROUP, val=ECP521.  
ike V=root: $^{\mathrm{O}}$ 64555dcO381b82o/oooooooooooooooo:7o: type $\equiv$ ADDKE1, val $\equiv$ KYBER512.  
...  
ike V=root:O test_qkd:7o: process NAT-D  
ike V=root:O test_qkd:7o: processing notify type FRAGMENTATIONSupported  
ike V=root:O test_qkd:7o: processing notify type USE_QKD  
ike V=root:O test_qkd:7o: responder preparing SA_INIT msg  
...  
ike V=root:O test_qkd:7o: responder received INTEREMDIATE msg  
ike V=root:O test_qkd:7o: processing KE group 1O8O  
ike V=root:O test_qkd:7o: KEM encapsulate okay  
ike V=root:O test_qkd:7o: responder INTERMEDIATE send  
ike V=root:O test_qkd:7o: construct KE (1O8O) payload  
...  
ike V=root:O test_qkd:73: received followup-ke request  
ike V=root:O test_qkd:73: responder received FOLLOWUP KE msg  
ike V=root:O test_qkd:73: processing notify type ADDITIONAL_KEY_EXCHANGE  
ike V=root:O test_qkd:73: received ADDKE notify link data size (len=4)  
ike V=root:O test_qkd:73: FOLLOWUP KE continuation for IKE SA  
1d577c3f3O44565/b2cb648b2f8eO64d  
ike V=root:O test_qkd:74: KEM encapsulate okay  
ike V=root:O test_qkd:74: responder preparing IKE SA FOLLOWUP KE message  
ike V=root:O test_qkd:74: construct KE grp (1O8O) payload  
...  
ike V=root:O test_qkd:74::8O: QKD responder request '49d2bff4-oe61-11fO-8e8b-6bddf91987ab' 

```txt
ike V=root:0:test_qkd:74::80: QKD responder key-id '49d2bff4-0e61-11f0-8e8b-6bdf091987ab'  
ike V=root:0:test_qkd:74:80: peer proposal:  
ike V=root:0:test_qkd:74:80: TSi_0 0:0.0.0.0-255.255.255.255:0  
ike V=root:0:test_qkd:74:80: TSr_0 0:0.0.0.0-255.255.255.255:0  
ike V=root:0:test_qkd:74:test_qkd:80: comparing selectors  
ike V=root:0:test_qkd:74:test_qkd:80: matched by rfc-rule-2  
ike V=root:0:test_qkd:74:test_qkd:80: phase2 matched by subset  
ike V=root:0:test_qkd:74:test_qkd:80: accepted proposal:  
ike V=root:0:test_qkd:74:test_qkd:80: TSi_0 0:0.0.0.0-255.255.255.255:0  
ike V=root:0:test_qkd:74:test_qkd:80: TSr_0 0:0.0.0.0-255.255.255.255:0  
ike V=root:0:test_qkd:74:test_qkd:80: autokey  
ike V=root:0:test_qkd:74:test_qkd:80: incoming child SA proposal:  
ike V=root:0:test_qkd:74:test_qkd:80: proposal id = 1:  
ike V=root:0:test_qkd:74:test_qkd:80: protocol = ESP:  
ike V=root:0:test_qkd:74:test_qkd:80: encapsulation = TUNNEL  
ike V=root:0:test_qkd:74:test_qkd:80: type=ENCR, val=AES_CBC (key_len = 128)  
ike V=root:0:test_qkd:74:test_qkd:80: type=INTEGR, val=SHA  
ike V=root:0:test_qkd:74:test_qkd:80: type=DH_GROUP, val=ECP384  
ike V=root:0:test_qkd:74:test_qkd:80: type=DH_GROUP, val=ECP521  
ike V=root:0:test_qkd:74:test_qkd:80: type=ESN, val=NO  
ike V=root:0:test_qkd:74:test_qkd:80: type=ADDKE1, val=ML-KEM-512.  
...  
ike V=root:0:test_qkd:74:test_qkd:80: ADDKE negotiated  
...  
ike V=root:0:test_qkd:74: responder received FOLLOWUP KE msg  
ike V=root:0:test_qkd:74: processing notify type ADDITIONAL_KEY_EXCHANGE  
ike V=root:0:test_qkd:74: received ADDKE notify link data size (len=4)  
ike V=root:0:test_qkd:74: FOLLOWUP KE continuation for IPsec SA bc870245/c9afa6a8  
ike V=root:0:test_qkd:80: KEM encapsulate okay  
ike V=root:0:test_qkd:80: responder preparing CHILD SA FOLLOWUP KE message  
ike V=root:0:test_qkd:80: construct KE grp (35) payload 
```

5. Verify the statistics of QKD profile: 

```txt
diagnose vpn ike qkd qkdtest  
ike.qkd.server.dns.addrs:  
ike.qkd.server.curl.initiator.error.request.send.count: 10  
ike.qkd.server.curl.initiator.error.request.send.last.ticks: 4295033761  
ike.qkd.server.curl.initiator.error.request.send.last.ago: 1986  
ike.qkd.server.curl.initiator.error.request.send.last.local: 2025-04-01 06:12:40 +1200  
ike.qkd.server.curl.initiator.error.request.send.last.utc: 2025-03-31 18:12:40  
ike.qkd.server.curl.initiator.error.request.send.value: 7  
ike.qkd.server.curl.inflight: now 0 max 2 total 48  
ike.qkd.server.curl_SSLverify.count: 3952  
ike.qkd.server.curl SSLverify.last.ticks: 4295231030  
ike.qkd.server.curl SSLverify.last.ago: 13  
ike.qkd.server.curl SSLverify.last.local: 2025-04-01 06:45:33 +1200  
ike.qkd.server.curl SSLverify.last.utc: 2025-03-31 18:45:33 
```

# VPN security policies

This section explains how to specify the source and destination IP addresses of traffic transmitted through an IPsec VPN, and how to define appropriate security policies. 

# Topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/a7092c036102fd4eaf550d943e207368e08c07609949dcb740e3ac0a84528c1d.jpg)


# Defining policy addresses

In a gateway-to-gateway, hub-and-spoke, dynamic DNS, redundant tunnel, or transparent configuration, you need to define a policy address for the private IP address of the network behind the remote VPN peer (for example, 192.168.10.0/255.255.255.0 or 192.168.10.0/24). 

In a peer-to-peer configuration, you need to define a policy address for the private IP address of a server or host behind the remote VPN peer (for example, 172.16.5.1/255.255.255.255, 172.16.5.1/32, or 172.16.5.1). 

For a FortiGate dialup server in a dialup-client or internet-browsing configuration, the source IP should reflect the IP addresses of the dialup clients: 

# Defining security policies

Policy-based and route-based VPNs require different security policies. 

l A policy-based VPN requires an IPsec policy. You specify the interface to the private network, the interface to the remote peer and the VPN tunnel. A single policy can enable traffic inbound, outbound, or in both directions. 

l A route-based VPN requires an accept policy for each direction. For the source and destination interfaces, you specify the interface to the private network and the virtual IPsec interface (phase 1 configuration) of the VPN. The IPsec interface is the destination interface for the outbound policy and the source interface for the inbound policy. One security policy must be configured for each direction of 

each VPN interface. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/a3df64122d4bcf9b02a63fca1e735305c25eaa833e4a78e386ca6c9a255483ad.jpg)


If the policy that grants the VPN connection is limited to certain services, DHCP must be included, otherwise the client will not be able to retrieve a lease from the FortiGate’s (IPsec) DHCP server because the DHCP request (coming out of the tunnel) will be blocked. 

# Policy-based VPN

An IPsec policy enables the transmission and reception of encrypted packets, specifies the permitted direction of VPN traffic, and selects the VPN tunnel. In most cases, a single policy is needed to control both inbound and outbound IP traffic through a VPN tunnel. For a detailed example, see Policy-based IPsec tunnel on page 2692. Be aware of the following before creating an IPsec policy. 

# Allow traffic to be initiated from the remote site

Policies specify which IP addresses can initiate a tunnel. By default, traffic from the local private network initiates the tunnel. When the Allow traffic to be initiated from the remote site option is selected, traffic from a dialup client, or a computer on a remote network, initiates the tunnel. Both can be enabled at the same time for bi-directional initiation of the tunnel. 

# Outbound and inbound NAT

When a FortiGate operates in NAT mode, you can enable inbound or outbound NAT. Outbound NAT may be performed on outbound encrypted packets or IP packets in order to change their source address before they are sent through the tunnel. Inbound NAT is performed to intercept and decrypt emerging IP packets from the tunnel. 

By default, these options are not selected in security policies and can only be set through the CLI. 

# Defining multiple IPsec policies for the same tunnel

You must define at least one IPsec policy for each VPN tunnel. If the same remote server or client requires access to more than one network behind a local FortiGate, the FortiGate must be configured with an IPsec policy for each network. Multiple policies may be required to configure redundant connections to a remote destination or control access to different services at different times. 

To ensure a secure connection, the FortiGate must evaluate policies with Action set to IPsec before ACCEPT and DENY. Because the FortiGate unit reads policies starting at the top of the list, you must move all IPsec policies to the top of the list, and be sure to reorder your multiple IPsec policies that apply to the tunnel so that specific constraints can be evaluated before general constraints. If you create two equivalent IPsec policies for two different tunnels, the system will select the correct policy based on the specified source and destination addresses. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/e40844b28f2922a9ad62e2eb3a134efb51f767373d4474bad6c7ac70b80fd307.jpg)


Adding multiple IPsec policies for the same VPN tunnel can cause conflicts if the policies specify similar source and destination addresses, but have different settings for the same service. When policies overlap in this manner, the system may apply the wrong IPsec policy or the tunnel may fail. 

# Route-based VPN

When you define a route-based VPN, you create a virtual IPsec interface on the physical interface that connects to the remote peer. You create ordinary accept policies to enable traffic between the IPsec interface and the interface that connects to the private network. This makes configuration simpler than for policy-based VPNs. 

# To configure policies for a route-based VPN:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Click Create New and define an ACCEPT policy to permit communication between the local private network and the private network behind the remote peer and enter these settings in particular: 

<table><tr><td>Name</td><td>Enter a name for the security policy.</td></tr><tr><td>Incoming Interface</td><td>Select the interface that connects to the private network behind this FortiGate.</td></tr><tr><td>Outgoing Interface</td><td>Select the IPsec interface you configured.</td></tr><tr><td>Source</td><td>Select the address name you defined for the private network behind this FortiGate.</td></tr><tr><td>Destination</td><td>Select the address name you defined for the private network behind the remote peer.</td></tr><tr><td>Action</td><td>Select ACCEPT.</td></tr><tr><td>NAT</td><td>Disable NAT.</td></tr></table>

# 3. Click OK.

To permit the remote client to initiate communication, you need to define a security policy for communication in that direction. 

4. Click Create New and enter these settings in particular: 

<table><tr><td>Name</td><td>Enter a name for the security policy.</td></tr><tr><td>Incoming Interface</td><td>Select the IPsec interface you configured.</td></tr><tr><td>Outgoing Interface</td><td>Select the interface that connects to the private network behind this FortiGate.</td></tr><tr><td>Source</td><td>Select the address name you defined for the private network behind the remote peer.</td></tr><tr><td>Destination</td><td>Select the address name you defined for the private network behind this FortiGate.</td></tr><tr><td>Action</td><td>Select ACCEPT.</td></tr><tr><td>NAT</td><td>Disable NAT.</td></tr></table>

5. Click OK. 

# Blocking unwanted IKE negotiations and ESP packets with a local-in policy

It is not unusual to receive IPsec connection attempts or malicious IKE packets from all over the internet. Malicious parties use these probes to try to establish an IPsec tunnel in order to gain access to your private network. A good way to prevent this is to use local-in policies to deny such traffic. 

Sometimes there are malicious attempts using crafted invalid ESP packets. These invalid attempts are automatically blocked by the FOS IPsec local-in handler when it checks the SPI value against the SAs of existing tunnels. The IPsec local-in handler processes the packet instead of the firewall's local-in handler. So when these attempts are blocked, you will notice an unknown SPI message in your VPN logs instead of being silently blocked by your local-in policy. These log messages are rate limited. 

# Sample log and alert email


Message meets Alert condition


```txt
date=2020-08-11 time=09:28:40 devname=toSite1 devid=FGT60Fxxxxxxx logid="0101037131" type="event" subtype="vpn" level="error" vd="root" eventtime=1597163320747963100 tz=-0700" logdesc="IPsec ESP" msg="IPsec ESP" action="error" remip=131.62.25.102 locip=192.157.116.88 remport=40601 locport=500 outinf="wan1" cookies="N/A" user="N/A" group="N/A" xauthuser="N/A" xauthgroup="N/A" assignip=N/A pvntunnel="N/A" status="esp_error" error_num="Received ESP packet with unknown SPI." spi="f6c9e2x1" seq="02000400" 
```

The ESP packet handling process has the detection of unknown ESP packets enabled by default. You can disable the detection of unknown ESP packets using the detect-unknown-esp command. 

# To configure unknown ESP packet detection:

```txt
config system settings
    set detect-unknown esp {enable | disable}
end 
```

Note that invalid SPIs may not always indicate malicious activity. For example, the SPI may not match during rekey, or when one unit flushes its tunnel SAs. Administrators should collect as much information as possible before making a conclusion. 

# To block undesirable IPsec connection attempts and IKE packets using a local-in policy:

1. Configure an address group that excludes legitimate IPs: 

```txt
config firewall addrgrp edit"AllExceptions" set member "all" set exclude enable set exclude-member "remote-vpn" next end 
```

2. Create a local-in policy that blocks IKE traffic from the address group: 

```txt
config firewall local-in-policy  
edit 1  
set intf "wan1"  
set srcaddr "AllExceptions"  
set dstaddr "all"  
set service "IKE"  
set schedule "always"  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/e7a494ec62ae2695e37fb2ec6a7174adf93d14d2eaa67314c1b1339fa136e09a.jpg)


The default action is deny. 

3. Verify the traffic blocked by the local-in policy: 

```python
# diagnose debug flow filter dport 500
# diagnose debug flow trace start 10
# diagnose debug enable
id=20085 trace_id=290 func=print_pkt_detail line=5588 msg="vd-root:0 received a packet (proto=17, 10.10.10.13:500->10.10.10.1:500) from wan1."
id=20085 trace_id=290 func=init_ip_session_common line=5760 msg="allocate a new session-003442e7"
id=20085 trace_id=290 func=vf_ip-route_input_common line=2598 msg="find a route: flag=84000000 gw-10.10.10.1 via root"
id=20085 trace_id=290 func=fw_local_inhandler line=430 msg="iprobe_in_check() check failed on policy 1, drop" 
```

# Configurable UDP port for IKE

Some ISPs block UDP port 500 or UDP port 4500, preventing an IPsec VPN from being negotiated and established. To accommodate this, the IKE port can be changed. 

# To set the IKE port:

```txt
config system settings set ike-port <integer> end 
```

ike-port 

UDP port for IKE/IPsec traffic (1024 - 65535, default = 500, special = 500 and 443). 

# Example 1: site-to-site VPN without NAT

In this example, the IKE port is set to 6000 on the two site-to-site VPN gateways. There is no NAT between the VPN gateways, but the ISP has blocked UDP port 500. A site-to-site VPN is established using the 

defined IKE port. 

# To set the IKE port:

```txt
config system settings set ike-port 6000 end 
```

# To configure and check the site-to-site VPN:

1. Configure the phase1 and phase2 interfaces: 

```txt
config vpn ipsec phase1-interface edit "s2s" set interface "port27" set IKE-version 2 set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set wizard-type static-fortigate set remote-gw 11.101.1.1 set psksecret \*\*\*\*\*\*\*\* next end config vpn ipsec phase2-interface edit "s2s" set phase1name "s2s" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set src-addr-type name set dst-addr-type name set src-name "s2s_local" set dst-name "s2s_remote" next end 
```

2. Check the IKE gateway list and confirm that the specified port is used: 

```txt
diagnose vpn ike gateway list  
vd: root/0  
name: s2s  
version: 2  
interface: port27 17  
addr: 173.1.1.1:6000 -> 11.101.1.1:6000  
tun_id: 11.101.1.1  
remote_location: 0.0.0.0  
created: 194s ago  
PPK: no  
IKE SA: created 1/2 established 1/2 time 0/4500/9000 ms 
```

```txt
IPsec SA: created 1/2 established 1/2 time 0/4500/9000 ms ... 
```


3. Check the VPN tunnel list:


# diagnose vpn tunnel list   
list all ipsec tunnel in vd 0   
name=s2s ver=2 serial=1 173.1.1.1:6000->11.101.1.1:6000 tun_id=11.101.1.1 dst_mtu=1500 dpd-   
link=on remote_location=0.0.0.0 weight=1   
bound_if=17 lgwy=static/1 tun=tunnel/15 mode $\equiv$ auto/1 encaps $\equiv$ none/520 options[0208]=npu frag-rfc   
run_state $= 0$ acceptTraffic $\equiv$ 1 overlay_id $= 0$ ... 

# Example 2: dialup VPN with NAT

In this example, the IKE port is set to 5000 on the VPN gateway and the dialup peer. The dialup peer is behind NAT, so NAT traversal (NAT-T) is used. The ISP blocks both UDP port 500 and UDP port 4500. The VPN connection is initiated on UDP port 5000 from the dialup VPN client and remains on port 5000 since NAT-T floating to 4500 is only required when the IKE port is 500. 


To set the IKE port:


```txt
config system settings set ike-port 5000 end 
```


To configure and check the dialup VPN with NAT:



1. Configure the phase1 and phase2 interfaces:


```txt
config vpn ipsec phase1-interface edit "server" set type dynamic set interface "port27" set Ike-version 2 set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set dpd on- idle set wizard-type static-fortigate set psksecret \*\*\*\*\*\*\*\* set dpdRetryinterval 60 next end config vpn ipsec phase2-interface edit "server" set phase1name "server" 
```

```txt
set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set src-addr-type name set dst-addr-type name set src-name "server_local" set dst-name "server_remote" next end 
```

2. Check the IKE gateway list and confirm that the specified port is used: 

```txt
# diagnose vpn IKE gateway list  
vd: root/0  
name: server_0  
version: 2  
interface: port27 17  
addr: 173.1.1.1:5000 -> 173.1.1.2:65416  
tun_id: 173.1.1.2  
remote_location: 0.0.0.0  
created: 90s ago  
nat: peer  
PPK: no  
IKE SA: created 1/1 established 1/1 time 0/0/0 ms  
IPsec SA: created 1/1 established 1/1 time 0/0/0 ms 
```

3. Check the VPN tunnel list: 

```txt
# diagnose vpn tunnel list   
list all ipsec tunnel in vd 0   
name=server_0 ver=2 serial=a 173.1.1.1:5000->173.1.1.2:65416 tun_id=173.1.1.2 dst_mtu=1500 dpd-link=on remote_location=0.0.0.0 weight=1 bound_if=17 lgwy=static/1 tun=tunnel/15 mode=dial_inst/3 encaps=none/904 options[0388]=npu rgwy-chg rport-chg frag-rfc run_state=0 acceptTraffic=1 overlay_id=0   
... 
```

# IPsec VPN IP address assignments

When a user disconnects from a VPN tunnel, it is not always desirable for the released IP address to be used immediately. In IPsec VPN, IP addresses can held for the specified delay interval before being released back into the pool for assignment. The first-available address assignment method is still used. 

# Example

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/dee65aa3df865891d7388b0b95e793b9d7b171205547a57b5f2fd7d1640421c3.jpg)


In this example, two PCs connect to the VPN. The IP address reuse delay interval is used to prevent a released address from being reused for at least four minutes. After the interval elapses, the IP address becomes available to clients again. Dual stack address assignment (both IPv4 and IPv6) is used. 

# To configure IPsec VPN with an IP address reuse delay interval:

1. Configure the IPsec phase1 interface, setting the IP address reuse delay interval to 240 seconds: 

```txt
config vpn ipsec phase1-interface edit "FCT" set type dynamic set interface "port27" set mode aggressive set peertype any set net-device disable set modecfg enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set wizard-type dialup-forticlient set xauthtype auto set authusrgrp "local-group" set ipv4-start-ip 10.20.1.1 set ipv4-end-ip 10.20.1.100 set dns-mode auto set ipv4-split-include"FCT_split" set ipv6-start-ip 2001:::1 set ipv6-end-ip 2001:::2 set ip-delay-interval 240 set save-password enable set psksecret \*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* next end 
```

2. Configure the IPsec phase2 interface: 

```txt
config vpn ipsec phase2-interface edit "FCT" set phase1name "FCT" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 next edit "FCT6" set phase1name "FCT" 
```

```txt
set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set src-addr-type subnet6 set dst-addr-type subnet6 next end 
```

# To test the results:

1. Connect to the VPN with FortiClient 1 on PC1 then check the assigned IP address: 

```txt
# diagnose vpn Ike gateway list  
vd: root/0  
name: FCT_0  
version: 1  
interface: port27 17  
addr: 173.1.1.1:4500 -> 173.1.1.2:60417  
tun_id: 173.1.1.2  
remote_location: 0.0.0.0  
virtual-interface-addr: 169.254.1.1 -> 169.254.1.1  
created: 14s ago  
xauth-user: userc  
2FA: no  
FortiClient UID: 7C0897D80C8E4B6DAC775DD6B0F93BAA  
assigned IPv4 address: 10.20.1.1/255.255.255.255  
assigned IPv6 address: 2001::1/128  
nat: peer  
IKE SA: created 1/1 established 1/1 time 100/100/100 ms  
IPsec SA: created 2/2 established 2/2 time 0/5/10 ms  
id/spi: 266140ba3e38b9b07/b64668f110ca4a48  
direction: responder  
status: established 14-14s ago = 100ms  
proposal: aes256-sha256  
key: 356637ee6e9a9cb5-fade432c09efb8aa-54be307fc1eeeab5-6e4b9ef19f98d5fa lifetime/rekey: 86400/86115  
DPD sent/recv: 00000000/00000394 
```

2. Disconnect FortiClient 1 and connect with FortiClient 2. The IP address assigned to FortiClient 1 is not released to the pool, and a different IP address is assigned to FortiClient 2: 

```yaml
# diagnose vpn ike gateway list  
vd: root/0  
name: FCT_0  
version: 1  
interface: port27 17  
addr: 173.1.1.1:4500 -> 173.1.1.2:64916  
tun_id: 173.1.1.2  
remote_location: 0.0.0.0  
virtual-interface-addr: 169.254.1.1 -> 169.254.1.1 
```

```txt
created: 6s ago  
xauth-user: usersa  
2FA: no  
FortiClient UID: EAF90E297393456AB546A041066C0720  
assigned IPv4 address: 10.20.1.2/255.255.255.255  
assigned IPv6 address: 2001::2/128  
nat: peer  
IKE SA: created 1/1 established 1/1 time 110/110/110 ms  
IPsec SA: created 2/2 established 2/2 time 0/5/10 ms  
id/spi: 3 b25141d5a915e67e/b32decdb8cf98318  
direction: responder  
status: established 6-6s ago = 110ms  
proposal: aes256-sha256  
key: 374ab753f3207ea0-83496b5cb24b5a8d-c51da1fd505cf3a4-727884839897808a lifetime/rekey: 86400/86123  
DPD sent/recv: 00000000/00000453 
```

3. Wait for 240 seconds, then disconnect and reconnect FortiClient 2. The IP address previously assigned to FortiClient 1 has been released back to the pool, and is assigned to FortiClient 2: 

```txt
# diagnose vpn ike gateway list  
vd: root/0  
name: FCT_0  
version: 1  
interface: port27 17  
addr: 173.1.1.1:4500 -> 173.1.1.2:64916  
tun_id: 173.1.1.2  
remote_location: 0.0.0.0  
virtual-interface-addr: 169.254.1.1 -> 169.254.1.1  
created: 20s ago  
xauth-user: usera  
2FA: no  
FortiClient UID: EAF90E297393456AB546A041066C0720  
assigned IPv4 address: 10.20.1.1/255.255.255.255  
assigned IPv6 address: 2001::1/128  
nat: peer  
IKE SA: created 1/1 established 1/1 time 100/100/100 ms  
IPsec SA: created 2/2 established 2/2 time 0/0/0 ms  
id/spi: 4 fb1fbad0c12f5476/aa06a2de76964f63  
direction: responder  
status: established 20-20s ago = 100ms  
proposal: aes256-sha256  
key: af43f1bb876dc79c-16448592fe608dc3-f251746d71b2c35d-c848e8c03bf738e9 lifetime/rekey: 86400/86109  
DPD sent/recv: 00000000/000000a9 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/bb3338ad9342f184eb965f5e471938bfde9dce097253b4edd45ea64598decf5e.jpg)


Instead of waiting for 240 seconds, you can instead use the diagnose vpn ike gateway flush command to release the previously used IP addresses back into the pool. 

# Renaming IPsec tunnels

IPsec tunnels can be renamed. When you rename an IPsec tunnel, all references to the tunnel, such as routing and policies, are automatically updated to reflect the new name. 

```txt
config vpn ipsec phase1-interface
    rename <string> to <string>
end 
```

In this example, the IPsec tunnel named tofgtd is renamed to tofgtd-New, and all associated references are updated. 

# To rename an IPsec tunnel in the GUI:

1. Go to VPN > IPsec Tunnels and double-click an IPsec tunnel to open it for editing. 

In this example, the IPsec tunnel name is tofgtd. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/6d4888fc60ebf527c096f45596017d33d242febe3b613b25333b4ce5b45e5457.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/37cc43b27f4a7d97930dd773b7e2633a6ffed78ca666a255e4dbd370a703ccab.jpg)


2. In the Name box, type a new name, and click OK. The IPsec tunnel is renamed, and all associated references are updated. 

In this example, the IPsec tunnel is renamed to tofgtd-New. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/2211683e53028878c0cd3f4ad619177a34dc224b2e39cf2ba37d74dce90c19da.jpg)


3. Check the associated references: 

In this example, all associated references show the new IPsec tunnel name of tofgtd-New. 

l Go to Network $>$ Interfaces to see that the interface references the new IPsec tunnel name. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/1241f9888072b8eb87b03a857da7e67da8db71a06989b65fad9ae5e5be9f5cad.jpg)


l Go to Network > Static Routes to see that the static route references the new IPsec tunnel name. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/3559d7b553761361e68f10ba44fb3ada9a0295d00ca3edc8b3d30d36f3d9bf3d.jpg)


l Go to Policy & Objects $>$ Firewall Policy to see that the policy references the new IPsec tunnel name 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/6516fb8c03ff1c943de3ba0d8611babd535f2728131aa42f45d5d2a142935d52.jpg)


# To rename an IPsec tunnel in the CLI:

# 1. Rename the IPsec tunnel.

In this example, the IPsec tunnel named tofgtd is renamed to tofgtd-New: 

```txt
config vpn ipsec phase1-interface  
 Rename tofgtd to tofgtd-New  
end 
```

2. Show the configuration to confirm that the IPsec tunnel was renamed. In this example, the IPsec tunnel was renamed to tofgtd-New: 

```txt
show   
config vpn ipsec phase1-interface edit "tofgtd-New" set interface "port3" set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set dpd disable set remote-gw 173.1.1.1 ... next   
end 
```

# 3. Check the associated references.

In this example, all associated references show the new IPsec tunnel name of tofgtd-New. 

l Confirm that the interfaces reference the new IPsec tunnel name: 

```txt
config router static   
show   
config router static edit 3 set dst 192.168.5.0 255.255.255.0 set device "tofgtd-New" next   
end 
```

l Confirm that the static route references the new IPsec tunnel name: 

```txt
config system interface show edit "tofgtd-New" end 
```

l Confirm that the policies references the new IPsec tunnel name: 

```txt
config firewall policy   
show   
config firewall policy edit1 set uuid 802c6c2e-8368-51ee-bf40-6c3c32da1024 set srcintf"port2" set dstintf"tofgtd-New" set action accept ... next edit2 set uuid 80d136aa-8368-51ee-cc52-b0b06306fb80 set srcintf"tofgtd-New" set dstintf"port2" set action accept ... next end 
```

# Encapsulate ESP packets within TCP headers

FortiOS supports encapsulation of IKE and ESP packets within Transmission Control Protocol (TCP) headers, in accordance with RFC 8229. This allows IKE & ESP packets to be assigned a TCP port number that enables them to traverse over carrier networks where direct IPsec traffic is blocked or impeded by carrier-grade NAT. This standards-based TCP encapsulation method is also supported across multiple vendors, ensuring that you can maintain a secure and efficient network, while also having the flexibility to choose the hardware that aligns best with your requirements. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/66421743b90c30b9a48e5d19384becf2628ca6eb2e812614ab554b212884d8b3.jpg)


This feature only works with IKE version 2, and it does not support ADVPN or NPU offloading. 

You can choose between a standards-based (RFC 8229) or Fortinet-proprietary method to encapsulate IKE and ESP traffic within TCP headers, depending on your deployment requirements. This table can help you determine the appropriate encapsulation method based on your VPN scenario: 

<table><tr><td>Encapsulation method</td><td>Dialup IPsec VPN using FortiClient</td><td>IPsec VPN between FortiGate to FortiGate</td><td>IPsec VPN between FortiGate and 3rd party device</td></tr><tr><td>Fortinet propriety (fortinet-esp enabled)</td><td>Not supported</td><td>Supported. See Example on page 2648.</td><td>Not supported</td></tr><tr><td>RFC 8229 compliant (fortinet-esp disabled)</td><td>Supported. For example, see Dialup IPsec VPN using custom TCP port on page 2812.</td><td>Supported.</td><td>Supported.</td></tr></table>

# To configure TCP encapsulation for IPsec VPN:

```typescript
config vpn ipsec phase1-interface edit <name> set ike-version 2 set transport {auto | udp | tcp} set fortinet-esp {enable | disable} set fallback-tcp-threshold <integer> next end 
```

<table><tr><td>Option</td><td>Description</td></tr><tr><td>transport {udp | udp-fallback-tcp | tcp}</td><td>Set the IKE transport protocol: 
• auto: use UDP transport for IKE and ESP, with automatic fallback to TCP transport if UDP attempt fails for timeout threshold. 
• udp: use UDP transport for IKE and ESP. 
• tcp: use TCP transport for IKE and ESP.</td></tr><tr><td>fortinet-esp {enable | disable}</td><td>The Fortinet propriety feature is designed to offload IPsec VPN traffic to Fortinet's NP (Network Processor) ASICs to improve performance. This command enables or disables encapsulation of ESP (Encapsulating Security Payload) packets within non-standard TCP headers. 
• disable: Encapsulates ESP packets using standard TCP headers. 
This is the default option. 
• enable: Encapsulates ESP packets using non-standard TCP headers.</td></tr><tr><td></td><td>This feature is not supported in the following scenarios:
· When FortiGate is configured as Dialup IPsec VPN server for remote access when using FortiClient as dialup client.
· In multi-vendor environments that use TCP encapsulation for ESP packets.
Make sure that this setting is disabled for these two scenarios to ensure uninterrupted ESP packet flow encapsulated within standard TCP headers.</td></tr><tr><td>fallback-tcp-threshold &lt;integer&gt;</td><td>Set the timeout before IKE/IPsec traffic falls back to TCP, in seconds (1 - 300, default = 15).</td></tr></table>

# To configure a custom TCP port for IKE/IPsec traffic:

By default, FortiGate encapsulates IKE and ESP traffic within TCP header using TCP port 4500. If required, the TCP port number can be customized to use a different port, based on network requirements or to avoid conflicts. 

```txt
config system settings set Ike-tcp-port <port> end 
```

<table><tr><td>Option</td><td>Description</td></tr><tr><td>ike-tcp-port &lt;port&gt;</td><td>Set the TCP port for IKE/IPsec traffic (1 - 65535, default = 4500). 
By default, IKE listens on port 4500 when Ike-tcp-port is configured as 4500. If Ike-tcp-port is configured on any other port, the IKE daemon listens on port 4500 and port 11443 while traffic enters on the Ike-tcp-port and redirects to port 11443.</td></tr></table>

When using TCP port 443 for IKE/IPsec traffic, GUI access can be affected for interfaces that are bound to an IPsec tunnel when the GUI admin port is also using port 443. To ensure continued functionality, change either the IKE/IPsec port or the administrative access port. See GUI warnings for IKE-TCP port conflicts on page 2652. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/2b76b0eeec95fc76f8d8d4e59eb2d88933c6adf47527ad3f1e79b6a172d1a59c.jpg)


# To change the administrative access port:

config system global 

set admin-sport <port> 

end 

admin-sport <port> 

Set the administrative access port for HTTPS (1 - 65535, default = 443). 

For port conflicts with ZTNA and Agentless VPN, ZTNA and Agentless VPN will take precedence. To avoid any port conflicts with other services, review the FortiOS 

Ports guide for other incoming ports used on the FortiGate. 

# Example

In this example, IPsec VPN crosses over a carrier network and UDP packets are not allowed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/37317cfc106bc94b92b4f9eb35a8efc9ec2071b3f9a8d2de2fa842a94596b333.jpg)


# To encapsulate ESP packets within TCP headers:

1. On each FortiGate, configure the IKE TCP port setting: 

```txt
config system settings set Ike-tcp-port 1443 end 
```

2. Disable anti-replay in the global settings on the FGT_B (NAT) FortiGate (see step 7 for more information): 

```txt
config system global set anti-replay disable set hostname "FGT-B" end 
```

3. Configure the FGT_A (spoke) FortiGate. 

a. Configure the IPsec phase 1 settings: 

```txt
config vpn ipsec phase1-interface edit "spoke" set interface "wan1" set Ike-version 2 set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set transport tcp set fortinet-esp enable set remote-gw 173.1.1.1 set psksecret \*\*\*\*\*\*\* next end 
```

b. Configure the IPsec phase 2 settings: 

```txt
config vpn ipsec phase2-interface edit "spoke" set phase1name "spoke" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set src-subnet 10.1.100.0 255.255.255.0 next end 
```

IKE and ESP will be encapsulated into TCP, and ESP packets encapsulated into a non-standard TCP header. 

4. Configure the FGT_C (spoke) FortiGate. 

a. Configure the IPsec phase 1 settings: 

```txt
config vpn ipsec phase1-interface edit "Spoke" 
```

```txt
set interface "wan1"  
set Ike-version 2  
set peertype any  
set net-device disable  
set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384  
chacha20poly1305-prfsha256  
set transport auto  
set fortinet-esp enable  
set auto-transport-threshold 10  
set remote-gw 173.1.1.1  
set psksecret ***  
next  
end 
```

b. Configure the IPsec phase 2 settings: 

```txt
config vpn ipsec phase2-interface edit "Spoke" set phase1name "Spoke" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set src-subnet 192.168.4.0 255.255.255.0 next end 
```

IKE will use UDP encapsulation first. If it fails to establish in 10 seconds, it will fall back to TCP. ESP packets are encapsulated into a non-standard TCP header. 

5. Configure the FGT_D (hub) FortiGate. 

a. Configure the IPsec phase 1 settings: 

```txt
config vpn ipsec phase1-interface edit "Hub" set type dynamic set interface "port25" set IKE-version 2 set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set dpd on- idle set transport tcp set fortinet-esp enable set psksecret \*\*\*\*\*\*\*\* set dpd-retryinterval 60 next end 
```

b. Configure the IPsec phase 2 settings: 

```batch
config vpn ipsec phase2-interface edit "Hub" set phase1name "Hub" 
```

```txt
set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 next end 
```

6. Verify the IPsec VPN tunnel state on FGT_D (hub): 

```txt
# diagnose vpn IKE gateway list  
vd: root/0  
name: Hub_0  
version: 2  
interface: port25 33  
addr: 173.1.1.1:1443 -> 173.1.1.2:23496  
tun_id: 173.1.1.2/:10.0.0.4  
remote_location: 0.0.0.0  
network-id: 0  
transport: TCP  
created: 733s ago  
peer-id: 11.101.1.1  
peer-id-auth: no  
nat: peer  
PPK: no  
IKE SA: created 1/1 established 1/1 time 0/0/0 ms  
IPsec SA: created 1/1 established 1/1 time 0/0/0 ms  
id/spi: 3 f050ac7a151a3b31/3b46b71108eea2e2  
direction: responder  
status: established 733-733s ago = 0ms  
proposal: aes128-sha256  
child: no  
SK_ei: 619dfbeb679345f7-531692a72da85727  
SK_er: 5b6a1625b2ce71cf-13b339289ca99b9d  
SK_ai: a61818128c0d5390-b6d15cf9eb58e0f6-4e8c552e6265387b-4f79dc3acddd5d092  
SK_ar: 64fb56b13ee65bd2-6ea1fb268b3ffad9-818c8e4d302a1176-c8978a8ce91d9856  
PPK: no  
message-id sent/recv: 11/2  
QKD: no  
lifetime/rekey: 86400/85396  
DPD sent/recv: 000000c/000000c  
peer-id: 11.101.1.1  
vd: root/0  
name: Hub_2  
version: 2  
interface: port25 33  
addr: 173.1.1.1:1443 -> 173.1.1.2:12186  
tun_id: 10.0.0.4/:10.0.0.6  
remote_location: 0.0.0.0  
network-id: 0  
transport: TCP  
created: 645s ago 
```

```txt
peer-id: 172.16.200.3  
peer-id-auth: no  
nat: peer  
PPK: no  
IKE SA: created 1/1 established 1/1 time 0/0/0 ms  
IPsec SA: created 1/1 established 1/1 time 0/0/0 ms  
id/spi: 17 7eb5a40cd324d2fc/f04fec6d8d77d996  
direction: responder  
status: established 645-645s ago = 0ms  
proposal: aes128-sha256  
child: no  
SK_ei: c1fe2027086b046b-0f15c6e2d25a255d  
SK_er: 3eac9a73b4dd2961-900c0af7f0e18abf  
SK_ai: e21ca3934cca7a85-af425d12baf40693-0c30e3f6d98a6a7d-273b33cc49155092  
SK_ar: 1bef95d13784e8e1-9894c1b3628e158a-3cbfe4f7a730d9de-c9150844e3ff2002  
PPK: no  
message-id sent/recv: 10/2  
QKD: no  
lifetime/rekey: 86400/85484  
DPD sent/recv: 000000b/000000b  
peer-id: 172.16.200.3 
```

7. Verify the ESP packets sniffed on the NAT device. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/6e9260fe537d50e2d93d38da6e92e897eb7537991ee88c72401f0dcafe92371d.jpg)


In the packet capture, ESP packets are encapsulated into TCP ACK packets with the same sequence number. This is why anti-replay must be disabled on the NAT FortiGate. 

# GUI warnings for IKE-TCP port conflicts

For FortiOS 7.6.1 and above, TCP port 443 is used by default to encapsulate ESP packets within TCP headers using its proprietary solution. See Encapsulate ESP packets within TCP headers on page 2645 for more information. 

Starting in FortiOS 7.6.3, if administrators assign port 443 for HTTPS administrative access on an interface that is also bound to an IPsec tunnel, FortiOS will display a warning indicating that HTTPS access on that port will no longer be available. This is because port 443 is also used for IKE over TCP, and in such cases, IKE takes precedence over HTTPS, resulting in the loss of GUI access on that interface. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/f53ce399500449c5fb65454290aefb13c164a5c4a205c6ad932bb8d67b10b543.jpg)


The default IKE-TCP value of port 443 is only applicable to new FortiGate configurations with FortiOS 7.6.1 and above. If FortiOS is upgraded to 7.6.1 and above, the ike-tcp-port value from before the upgrade is retained. 

Furthermore, by default IKE listens on port 4500 when ike-tcp-port is configured as 4500. If ike-tcp-port is configured on any other port, the IKE daemon listens on port 4500 and port 11443 while traffic enters on the ike-tcp-port and redirects to port 11443. Therefore, when the ike-tcp-port is set to 443 by default, do not use port 443, 11443, or 4500 for HTTPS GUI access. 

Warnings that may appear include the following: 

l In System $>$ Settings, a warning is displayed for the Administrator Settings $>$ HTTPS port field when the entered HTTPS port conflicts with the IKE-TCP port. 

System Settings 

Administration Settings 

HTTP port 

Redirect to HTTPS 

HTTPS port 

80 

443 

HTTPS server certificate 

SSH port 

Telnet port 

Idle timeout 

ACME interface ① 

FortiDemo 

22 

480 

Minutes (1 - 480) 

Allow concurrent sessions 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/e586ad1a312791cec81ed5bad0a89f340521a632d50a7a4e483578b4983a3d5b.jpg)


Apply 

l In $V P N > V P N$ Tunnels, a warning is displayed for the Network $>$ Interface field when the HTTPS port conflicts with IKE-TCP port and the selected port has HTTPS allow access. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/8bebbaef27b7e61d314b2eaef3fcd6585606c8a9c1b951d140f72d823f538e1a.jpg)


l In VPN > VPN Tunnels, a warning is displayed in the Local Site $>$ Outgoing interface that binds to tunnel field when the HTTPS port conflicts with IKE-TCP port and the selected port has HTTPS allow access. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/bf4a9eb0d53a7916a243ec5172d59e76c65cf8f4906408026289490f91172819.jpg)


l In Security Fabric $>$ Security Rating, a Security Posture failure is flagged for the HTTPS Port Conflict with IKE Port check, indicating a configuration issue. Likewise, a Security Ratings Insights recommendation is listed. This occurs when the HTTPS port conflicts with the IKE port. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/4b3268f449fbe884622ca7da4cdb30602dd7a2488148865859ded3174dbb4cb6.jpg)


# Site-to-site VPN

A site-to-site VPN connection lets branch offices use the Internet to access the main office's intranet. A site-to-site VPN allows offices in multiple, fixed locations to establish secure connections with each other over a public network such as the Internet. 

The following sections provide instructions for configuring site-to-site VPNs: 

l FortiGate-to-FortiGate on page 2655 

l FortiGate-to-third-party on page 2699 

# FortiGate-to-FortiGate

This section contains the following topics about FortiGate-to-FortiGate VPN configurations: 

l Basic site-to-site VPN with pre-shared key on page 2655 

l Basic site-to-site VPN with digital certificate on page 2663 

l Site-to-site VPN with overlapping subnets on page 2674 

l GRE over IPsec on page 2686 

l Policy-based IPsec tunnel on page 2692 

# Basic site-to-site VPN with pre-shared key

This example shows how to configure a basic site-to-site IPsec tunnel between two FortiGates. This IKEv2 tunnel will use a pre-shared key to authenticate. Only traffic from the local subnets are permitted through the tunnel. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/2269c0a660fccd9cd75a9df9ca2c65cd77a699c7894e1bd105f507c3efbcb9e9.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/5a4198487cecdf3299c8a988e2a3b60f2facaebe17d641672eedfca734e42d99.jpg)


Individual options may vary. However, in order for the tunnel to come up, options configured on one FortiGate should be identical to the other. 

For more information on IPsec settings, see Phase 1 configuration on page 2584 and Phase 2 configuration on page 2609. 

# To configure an IPsec VPN using the VPN Wizard in the GUI:

1. Configure the HQ1 FortiGate. 

a. Go to VPN > VPN Wizard and configure the following settings for VPN Setup: 

i. Enter a VPN name in the Tunnel name field. In this example, HQ2B2. 

ii. From the Select a template options, select Site to Site. 

iii. Click Begin. 

b. Configure the Remote Site: 

i. For Remote site device type, select FortiGate. 

ii. For Remote site device, select Accessible and static. 

iii. For the IP address, enter 198.51.100.5. 

iv. For Remote site subnets that can access VPN, enter 10.2.0.0/24. 

v. Click Next. 

c. Configure the VPN tunnel: 

i. For Authentication Method, select Pre-shared Key. 

ii. In the Pre-shared Key field, enter your key. 

iii. For IKE, select Version 2. 

iv. For Transport, select Auto. Leave the Use Fortinet encapsulation option toggled off. 

v. For NAT traversal, select Enable. 

vi. For Keepalive frequency, enter 10. 

d. Configure the Local Site: 

i. For Outgoing interface that binds to tunnel, select the WAN interface. In this example, port1. Disable the Create and add interface to zone toggle, if you do not want a zone created. 

ii. For Local Interface, select an interface from the Select Entries slide-out panel. In this example, port2. 

iii. The Local subnets that can access VPN field should automatically fill with the IP address related to the selected local interface (10.100.77.0/24). 

iv. Leave the Allow remote site’s internet traffic through this device toggle disabled. 

v. Click Next. 

e. Review the configuration and click Submit. 

2. Configure the HQ2 FortiGate 

a. Go to VPN > VPN Wizard and configure the following settings for VPN Setup: 

i. Enter a VPN name in the Tunnel name field. In this example, B2toHQ. 

ii. From the Select a template options, select Site to Site. 

iii. Click Begin. 

b. Configure the Remote Site: 

i. For Remote site device type, select FortiGate. 

ii. For Remote site device, select Accessible and static. 

iii. For the IP address, enter 203.0.113.101. 

iv. For Remote site subnets that can access VPN, enter 10.100.77.0/24. 

v. Click Next. 

c. Configure the VPN tunnel: 

i. For Authentication Method, select Pre-shared Key. 

ii. In the Pre-shared Key field, enter your key. 

iii. For IKE, select Version 2. 

iv. For Transport, select Auto. Leave the Use Fortinet encapsulation option toggled off. 

v. For NAT traversal, select Enable. 

vi. For Keepalive frequency, enter 10. 

d. Configure the Local Site: 

i. For Outgoing interface that binds to tunnel, select the WAN interface. In this example, port1. Leave the Create and add interface to zone toggle enabled. 

ii. For Local Interface, select an interface from the Select Entries slide-out panel. In this example, port3. 

iii. The Local subnets that can access VPN field should automatically fill with the IP address related to the selected local interface (10.2.0.0/24). 

iv. Leave the Allow remote site’s internet traffic through this device toggle disabled. 

v. Click Next. 

# Verify the VPN tunnel configurations created in the VPN Wizard

Verify the VPN tunnel configurations for HQ1 and HQ2 created in the VPN Wizard using the CLI. 

# Verify the HQ1 configuration

```txt
config firewalladdress edit"HQ2B2_local_subnet_0" set allow-routing enable set subnet 10.100.77.0 255.255.255.0 next edit"HQ2B2_remote_subnet_0" set allow-routing enable set subnet 10.2.0.0 255.255.255.0 next end 
```

```batch
config firewall1 addrgrp edit"HQ2B2_local" set allow-routing enable set member"HQ2B2_local_subnet_0" set comment "VPN: HQ2B2 -- Created by VPN wizard" next edit"HQ2B2_remote" set allow-routing enable set member"HQ2B2_remote_subnet_0" set comment "VPN: HQ2B2 -- Created by VPN wizard" next end 
```

```txt
config vpn ipsec phase1-interface edit "HQ2B2" set interface "port1" set Ike-version 2 set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set comments "VPN: HQ2B2 -- Created by VPN wizard" set wizard-type static-fortigate set remote-gw 198.51.100.5 set psksecret ENC <encrypted key> next end 
```

```txt
config vpn ipsec phase2-interface edit "HQ2B2" set phase1name "HQ2B2" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set comments "VPN: HQ2B2 -- Created by VPN wizard" set src-addr-type name 
```

```batch
set dst-addr-type name  
set src-name "HQ2B2_local"  
set dst-name "HQ2B2_remote"  
next  
end 
```

```txt
config router static  
edit 14  
set device "HQ2B2"  
set comment "VPN: HQ2B2 -- Created by VPN wizard"  
set dstaddr "HQ2B2_remote"  
next  
edit 16  
set distance 254  
set comment "VPN: HQ2B2 -- Created by VPN wizard"  
set blackhole enable  
set dstaddr "HQ2B2_remote"  
set vrf 0  
next  
end 
```

```txt
config firewall policy edit 29 set name"vpn_HQ2B2_local" set srcintf "port2" set dstintf"HQ2B2" set action accept set srcaddr"HQ2B2_local" set dstaddr"HQ2B2_remote" set schedule"always" set service"ALL" set comments"VPN:HQ2B2--Created by VPN wizard" next edit 32 set name"vpn_HQ2B2_remote" set srcintf"HQ2B2" set dstintf"port2" set action accept set srcaddr"HQ2B2_remote" set dstaddr"HQ2B2_local" set schedule"always" set service"ALL" set comments"VPN:HQ2B2--Created by VPN wizard" next end 
```

# Verify the HQ2 configuration

```txt
config firewall address edit"B2toHQ_local_subnet_0" set allow-routing enable 
```

```shell
set subnet 10.2.0.0 255.255.255.0  
next  
edit "B2toHQ_remote_subnet_0"  
set allow-routing enable  
set subnet 10.100.77.0 255.255.255.0  
next  
end 
```

```txt
config firewall addrgrp edit"B2toHQ_local" set allow-routing enable set member"B2toHQ_local_subnet_0" set comment "VPN:B2toHQ--Created by VPN wizard" next edit"B2toHQ_remote" set allow-routing enable set member"B2toHQ_remote_subnet_0" set comment "VPN:B2toHQ--Created by VPN wizard" next end 
```

```txt
config vpn ipsec phase1-interface edit "B2toHQ" set interface "port1" set ike-version 2 set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set comments "VPN: B2toHQ -- Created by VPN wizard" set wizard-type static-fortigate set remote-gw 203.0.113.101 set psksecret ENC <encrypted key> next end 
```

```txt
config vpn ipsec phase2-interface edit "B2toHQ" set phase1name "B2toHQ" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set comments "VPN: B2toHQ -- Created by VPN wizard" set src-addr-type name set dst-addr-type name set src-name "B2toHQ_local" set dst-name "B2toHQ_remote" next end 
```

```txt
config firewall policy edit 5 set name"vpn_B2toHQ_local" 
```

```tcl
set uuidDBC31212-9326-51ef-fea3-ea8cb4e2a064   
set srcintf"port3"   
set dstintf"B2toHQ"   
set action accept   
set srcaddr"B2toHQ_local"   
set dstaddr"B2toHQ_remote"   
set schedule"always"   
set service"ALL"   
set comments"VPN:B2toHQ--Created by VPN wizard"   
next edit 6 set name"vpn_B2toHQ_remote" set uuidDBC58e3e-9326-51ef-1896-d5d2f3c1932d set srcintf"B2toHQ" set dstintf"port3" set action accept   
set srcaddr"B2toHQ_remote" set dstaddr"B2toHQ_local" set schedule"always"   
set service"ALL"   
set comments"VPN:B2toHQ--Created by VPN wizard"   
next end 
```

```batch
config router static  
edit 7  
set device "B2toHQ"  
set comment "VPN: B2toHQ -- Created by VPN wizard"  
set dstaddr "B2toHQ_remote"  
next  
edit 9  
set distance 254  
set comment "VPN: B2toHQ -- Created by VPN wizard"  
set blackhole enable  
set dstaddr "B2toHQ_remote"  
set vrf 0  
next  
end 
```

# Testing the tunnel

To verify a tunnel is established, go to Dashboard $>$ Network and open the IPsec widget. You can also use the following CLI command to verify the tunnel is established: 

# diagnose vpn ike gateway list name <tunnel> 

# Verify the HQ1 tunnel

1. Go to Dashboard $>$ Network and open the IPsec widget. 

2. Look for the newly created tunnel, in this example, HQ2B2, and hover the cursor over the tunnel name and observe additional details. 

3. From the CLI, run the diagnose vpn ike gateway list name HQ2B2 command and observe the output: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/08829f64d44a3185d12debf0317dbf38add470ed4b5d8526bf903c1428f30e57.jpg)


```txt
vd: root/0  
name: HQ2B2  
version: 2  
interface: port1 3  
addr: 203.0.113.101:500 -> 198.51.100.5:500  
tun_id: 198.51.100.5/::198.51.100.5  
remote_location: 0.0.0.0  
network-id: 0  
transport: UDP  
created: 852804s ago  
peer-id: 198.51.100.5  
peer-id-auth: no  
pending-queue: 0  
PPK: no  
IKE SA: created 1/11 established 1/11 time 0/820/9010 ms  
IPsec SA: created 1/21 established 1/21 time 0/433/9010 ms 
```

```txt
id/spi: 8895 45e69522bd784183/69be2940ae314677  
direction: responder  
status: established 77898-77898s ago = 0ms  
proposal: aes128-sha256  
child: yes  
SK_ei: 07446ef38bd406fa-18e45bec886a2bd3  
SK_er: b940f4338b27f369-7beaa308b7241a1b  
SK.ai: 61eeb720d062c70b-e606340beab6f9d5-3a4da2966373ab15-e5766540cf6c7dd1  
SK_ar: bbdd888b98dbda7b-669da7a726ce2148-3f08940f802f580c-52b6ef93f48672aa  
message-id sent/recv: 0/1783  
QKD: no  
lifetime/rekey: 86400/8231  
DPD sent/recv: 00000000/00000000  
peer-id: 198.51.100.5 
```

HQ1 acted as the responder, and established the tunnel with remote peer 198.51.100.5 over UDP/500. 

# Verify the HQ2 tunnel

1. Go to Dashboard $>$ Network and open the IPsec widget. 

2. Look for the newly created tunnel, in this example, B2toHQ, and hover the cursor over the tunnel name and observe additional details. 

3. From the CLI, run the diagnose vpn ike gateway list name B2toHQ command and observe the output: 

```txt
vd: root/0  
name: B2toHQ  
version: 2  
interface: port1 3  
addr: 198.51.100.5:500 -> 203.0.113.101:500  
tun_id: 203.0.113.101/::203.0.113.101  
remote_location: 0.0.0.0  
network-id: 0  
transport: UDP  
created: 853181s ago  
peer-id: 203.0.113.101  
peer-id-auth: no  
pending-queue: 0  
PPK: no  
IKE SA: created 1/11 established 1/11 time 0/5/10 ms  
IPsec SA: created 1/21 established 1/21 time 0/0/10 ms 
```

```txt
id/spi: 5788 45e69522bd784183/69be2940ae314677  
direction: initiator  
status: established 78281-78281s ago = 10ms  
proposal: aes128-sha256  
child: yes  
SK_ei: 07446ef38bd406fa-18e45bec886a2bd3  
SK_er: b940f4338b27f369-7beaa308b7241a1b  
SK.ai: 61eeb720d062c70b-e606340beab6f9d5-3a4da2966373ab15-e5766540cf6c7dd1  
SK_ar: bbdd888b98dbda7b-669da7a726ce2148-3f08940f802f580c-52b6ef93f48672aa  
message-id sent/recv: 1792/0  
QKD: no  
lifetime/rekey: 86400/7818  
DPD sent/recv: 00001ed7/00001ed7  
peer-id: 203.0.113.101 
```

HQ2 acted as the initiator, and established the tunnel with remote peer 203.0.113.101 over UDP/500. 

# Verifying traffic flow

Send traffic from PC1 10.100.77.101 to the 10.2.0.0/24 network and verify traffic goes through. 

# Verify traffic on PC1 (10.100.77.101)

```txt
root@dmz-public-server:~# ping 10.2.0.7  
PING 10.2.0.7 (10.2.0.7) 56(84) bytes of data.  
64 bytes from 10.2.0.7: icmp_seq=1 ttl=62 time=9.84 ms  
64 bytes from 10.2.0.7: icmp_seq=2 ttl=62 time=0.808 ms 
```

# Verify traffic on HQ1

In the CLI, run diagnose sniffer packet any 'host 10.2.0.7' 4 0 l and observe the output: 

```txt
HQ1 # diag sniffer packet any 'host 10.2.0.7' 4 0 1  
Using Original Sniffing Mode  
interfaces=[any]  
filters=[host 10.2.0.7]  
2024-11-05 12:06:05.509027 port2 in 10.100.77.101 -> 10.2.0.7: icmp: echo request  
2024-11-05 12:06:05.509074 HQ2B2 out 10.100.77.101 -> 10.2.0.7: icmp: echo request  
2024-11-05 12:06:05.518607 HQ2B2 in 10.2.0.7 -> 10.100.77.101: icmp: echo reply  
2024-11-05 12:06:05.518632 port2 out 10.2.0.7 -> 10.100.77.101: icmp: echo reply 
```

The ICMP request is received on port2 and routed to the HQ2B2 tunnel. The ICMP reply is received on the HQ2B2 tunnel and routed back out port2. 

# Verify traffic on HQ2

In the CLI, run diagnose sniffer packet any 'host 10.100.77.101' 4 0 l and observe the output: 

```txt
HQ2 # diag sniffer packet any 'host 10.100.77.101' 4 0 1  
Using Original Sniffing Mode  
interfaces=[any]  
filters=[host 10.100.77.101]  
2024-11-05 12:06:05.509711 B2toHQ in 10.100.77.101 -> 10.2.0.7: icmp: echo request  
2024-11-05 12:06:05.509791 port3 out 10.100.77.101 -> 10.2.0.7: icmp: echo request  
2024-11-05 12:06:05.518809 port3 in 10.2.0.7 -> 10.100.77.101: icmp: echo reply  
2024-11-05 12:06:05.518899 B2toHQ out 10.2.0.7 -> 10.100.77.101: icmp: echo reply 
```

The ICMP request is received on the B2toHQ tunnel and routed to port3. The ICMP reply is received on port3 and routed back out the B2toHQ tunnel. 

# Basic site-to-site VPN with digital certificate

This is a sample configuration of IPsec VPN authenticating a remote FortiGate peer with a certificate. The certificate on one peer is validated by the presence of the CA certificate that is installed on the other peer. 

The VPN Wizard is used to configure a site-to-site VPN tunnel. 

It is assumed that the certificates have been configured and imported to the FortiGates. For information about configuring certificates using third party tools, such as XCA, see Creating certificates with XCA on page 3886. For information about importing a certificate, see Import a certificate on page 3865. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/61305e9236c3bdd022de9ce685c41228b098962c3706b4dc441d0dc431f86271.jpg)


Individual settings can vary, but in order for the tunnel to come up, the configuration must be the same on both FortiGates. 

For more information on IPsec settings, see Phase 1 configuration on page 2584 and Phase 2 configuration on page 2609. 

# To configure an IPsec VPN using the VPN Wizard on the HQ1 FortiGate:

1. Go to VPN > VPN Wizard. 

2. Enter a name for the VPN in the Tunnel name field. In this example, HQ2B2 

3. Set Select a template to Site to Site. 

4. Click Begin. 

5. Configure the VPN tunnel settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Authentication method</td><td>Signature</td></tr><tr><td>Certificate name</td><td>Select a certificate.</td></tr><tr><td>Peer certificate CA</td><td>Select a peer CA certificate.</td></tr><tr><td>IKE</td><td>Version 2</td></tr><tr><td>Transport</td><td>AutoLeave Use Fortinet encapsulation toggled off.</td></tr><tr><td>NAT traversal</td><td>EnableSet Keepalive frequency to 10.</td></tr></table>

6. Click Next. 

7. Configure the Remote site settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Remote site device type</td><td>FortiGate</td></tr><tr><td>Remote site device</td><td>Accessible and static
Set IP/FQDN to 198.51.100.5.</td></tr><tr><td>Route this device&#x27;s internet traffic through the remote site.</td><td>Disabled</td></tr><tr><td>Remote site subnets that can access VPN</td><td>10.2.0.0/24</td></tr></table>

8. Click Next. 

9. Configure the Local site settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td rowspan="2">Outgoing interface that binds to tunnel</td><td>port1 (the WAN interface in this example)</td></tr><tr><td>Disable Create and add interface to zone if you do not need a zone to be created.</td></tr><tr><td>Local interface</td><td>port2 (in this example)</td></tr><tr><td>Local subnets that can access VPN</td><td>This field automatically uses the IP address related to the selected local interface. In this example, 10.100.77.0/24</td></tr><tr><td>Allow remote site's internet traffic through this device</td><td>Disabled</td></tr></table>

10. Click Next. 

11. Review the configuration and, if everything is correct, click Submit. 

# To configure an IPsec VPN using the VPN Wizard on the HQ2 FortiGate:

1. Go to VPN > VPN Wizard. 

2. Enter a name for the VPN in the Tunnel name field. In this example, B2toHQ 

3. Set Select a template to Site to Site. 

4. Click Begin. 

5. Configure the VPN tunnel settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Authentication method</td><td>Signature</td></tr><tr><td>Certificate name</td><td>Select a certificate.</td></tr><tr><td>Peer certificate CA</td><td>Select a peer CA certificate.</td></tr><tr><td>IKE</td><td>Version 2</td></tr><tr><td>Transport</td><td>AutoLeave Use Fortinet encapsulation toggled off.</td></tr><tr><td>NAT traversal</td><td>EnableSet Keepalive frequency to 10.</td></tr></table>

6. Click Next. 

7. Configure the Remote site settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Remote site device type</td><td>FortiGate</td></tr><tr><td>Remote site device</td><td>Accessible and static
Set IP/FQDN to 203.0.113.101.</td></tr><tr><td>Route this device&#x27;s internet traffic through the remote site.</td><td>Disabled</td></tr><tr><td>Remote site subnets that can access VPN</td><td>10.100.77.0/24</td></tr></table>

8. Click Next. 

9. Configure the Local site settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Outgoing interface that binds to tunnel</td><td>port1 (the WAN interface in this example)Enable Create and add interface to zone.</td></tr><tr><td>Local interface</td><td>port3 (in this example)</td></tr><tr><td>Local subnets that can access VPN</td><td>This field automatically uses the IP address related to the selected local interface. In this example, 10.2.0.0/24</td></tr><tr><td>Allow remote site&#x27;s internet traffic through this device</td><td>Disabled</td></tr></table>

10. Click Next. 

11. Review the configuration and, if everything is correct, click Submit. 

# To configure HQ1 for IPsec VPN authenticating a remote FortiGate peer with a digital certificate using the CLI:

1. Configure the WAN interface and default route. 

The WAN interface is the interface connected to the ISP. The IPsec tunnel is established over the WAN interface. 

```txt
config system interface  
edit "port1"  
set vdom "root"  
set ip 203.0.113.101 255.255.255.0  
next  
end  
config router static  
edit 1  
set gateway 203.0.113.102  
set device "port1"  
next  
end 
```

2. Configure address objects for internal protected networks. 

```txt
config firewallalladdress edit"10.2.0.0" set subnet 10.2.0.0255.255.255.0 next edit"10.100.77.0" set subnet 10.100.77.0255.255.255.0 next end 
```

3. Configure the internal (protected subnet) interface. 

The internal interface connects to the corporate internal network. Traffic from this interface routes out the IPsec VPN tunnel. 

```txt
config system interface edit "port2" set vdom "root" set ip 10.100.77.0 255.255.255.0 next end 
```

4. Configure the import certificate and its CA certificate information. 

The certificate and its CA certificate must be imported on the remote peer FortiGate and on the primary FortiGate before configuring IPsec VPN tunnels. If the built-in Fortinet_Factory certificate and the Fortinet_CA CA certificate are used for authentication, you can skip this step. 

```txt
config vpn certificate local  
edit "test1"  
...  
set range global  
next  
end  
config vpn certificate ca  
edit "CA_Cert_1"  
...  
set range global  
next  
end 
```

5. Configure the peer user. 

The peer user is used in the IPsec VPN tunnel peer setting to authenticate the remote peer FortiGate. 

l If not using the built-in Fortinet_Factory certificate and Fortinet_CA CA certificate: 

```txt
config user peer edit "peer1" set ca "CA_Cert_1" next end 
```

l If the built-in Fortinet_Factory certificate and Fortinet_CA CA certificate are used for authentication, the peer user must be configured based on Fortinet_CA: 

```txt
config user peer edit "peer1" set ca "Fortinet_CA" next end 
```

6. Configure the IPsec phase1-interface. 

```txt
config vpn ipsec phase1-interface edit "HQ2B2" set interface "port1" set ike-version 2 set authmethod signature set net-device enable 
```

```tcl
set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1   
set remote-gw 198.51.100.5   
set certificate "test1"   
set peer "peer1"   
next   
end 
```

7. Configure the IPsec phase2-interface. 

```txt
config vpn ipsec phase2-interface edit "HQ2B2" set phase1name "HQ2B2" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable set src-addr-type name set dst-addr-type name set src-name "10.100.77.0" set dst-name "10.2.0.0" next end 
```

8. Configure the static routes. 

Two static routes are added to reach the remote protected subnet. The blackhole route is important to ensure that IPsec traffic does not match the default route when the IPsec tunnel is down. 

```txt
config router static  
edit 2  
set dst 10.20.0.0 255.255.255.0  
set device "HQ2B2"  
next  
edit 3  
set dst 10.20.0.0 255.255.255.0  
set blackhole enable  
set distance 254  
next  
end 
```

9. Configure two firewall policies to allow bidirectional IPsec traffic flow over the IPsec VPN tunnel. 

```tcl
config firewall policy  
edit 1  
set name "inbound"  
set srcintf "HQ2B2"  
set dstintf "port2"  
set srcaddr "10.2.0.0"  
set dstaddr "10.100.77.0"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
edit 2 
```

```tcl
set name "outbound"  
set srcintf "port2"  
set dstintf "HQ2B2"  
set srcaddr "10.100.77.0"  
set dstaddr "10.2.0.0"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
end 
```

To configure HQ2 for IPsec VPN authenticating a remote FortiGate peer with a digital certificate using the CLI: 

1. Configure the WAN interface and default route. 

```txt
config system interface edit "port1" set vdom "root" set ip 198.51.100.5 255.255.255.0 next   
end   
config router static edit 1 set gateway 198.51.100.2 set device "port1" next   
end 
```

2. Configure address objects for internal protected networks. 

```txt
config firewallalladdress edit"10.2.0.0" set subnet 10.2.0.0 255.255.255.0 next   
end   
config firewallalladdress edit"10.100.77.0" set subnet 10.100.77.0 255.255.255.0 next   
end 
```

3. Configure the internal (protected subnet) interface. 

```txt
config system interface edit "port3" set vdom "root" set ip 10.2.0.0 255.255.255.0 next end 
```

4. Configure the import certificate and its CA certificate information. 

```txt
config vpn certificate local  
edit "test2"  
...  
set range global  
next  
end  
config vpn certificate ca  
edit "CA_Cert_1"  
...  
set range global  
next  
end 
```

5. Configure the peer user. 

l If not using the built-in Fortinet_Factory certificate and Fortinet_CA CA certificate: 

```txt
config user peer edit "peer2" set ca "CA_Cert_1" next end 
```

l If the built-in Fortinet_Factory certificate and Fortinet_CA CA certificate are used for authentication, the peer user must be configured based on Fortinet_CA: 

```txt
config user peer edit "peer2" set ca "Fortinet_CA" next end 
```

6. Configure the IPsec phase1-interface. 

```txt
config vpn ipsec phase1-interface edit "HQ2B2" set interface "port1" set Ike-version 2 set authmethod signature set net-device enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set remote-gw 198.51.100.5 set certificate "test1" set peer "peer1" next end 
```

7. Configure the IPsec phase2-interface. 

```txt
config vpn ipsec phase2-interface edit "B2toHQ" set phase1name "B2toHQ" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm 
```

```txt
chacha20poly1305 set auto-negotiate enable set src-addr-type name set dst-addr-type name set src-name "10.2.0.0" set dst-name "10.100.77.0" next end 
```

8. Configure the static routes. 

```txt
config router static  
edit 2  
set dst 10.100.77.0 255.255.255.0  
set device "B2toHQ"  
next  
edit 3  
set dst 10.100.77.0 255.255.255.0  
set blackhole enable  
set distance 254  
next  
end 
```

9. Configure two firewall policies to allow bidirectional IPsec traffic flow over the IPsec VPN tunnel. 

```txt
config firewall policy  
edit 1  
set name "inbound"  
set srcintf "B2toHQ"  
set dstintf "port3"  
set srcaddr "10.100.77.0"  
set dstaddr "10.2.0.0"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
edit 2  
set name "outbound"  
set srcintf "port3"  
set dstintf "B2toHQ"  
set srcaddr "10.2.0.0"  
set dstaddr "10.100.77.0"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
end 
```

# To verify the tunnel status in the GUI:

1. On FortiGate HQ1, go to Dashboard $>$ Network and expand the IPsec widget. 

2. Find the new tunnel, HQ2B2 in this example, and check that both Phase 1 and Phase 2 Tunnel are up. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/cbab0e9aa701fee2832b4aa9462b4faa3aa9566aff27e57849a98ddb90c775d4.jpg)


3. Verify the tunnel status on HQ2 in the same way. 

# To verify the tunnel status in the CLI:

1. On FortiGate HQ1, run the following command: 

```txt
# diagnose vpn Ike gateway list name HQ2B2  
vd: root/0  
name: HQ2B2  
version: 2  
interface: port1 3  
addr: 203.0.113.101:500 -> 198.51.100.5:500  
tun_id: 198.51.100.5/::198.51.100.5  
remote_location: 0.0.0.0  
network-id: 0  
transport: UDP  
created: 852804s ago  
peer-id: 198.51.100.5  
peer-id-auth: no  
pending-queue: 0  
PPK: no  
IKE SA: created 1/11 established 1/11 time 0/820/9010 ms  
IPsec SA: created 1/21 established 1/21 time 0/433/9010 ms  
id/spi: 8895 45e69522bd784183/69be2940ae314677  
direction: responder  
status: established 77898-77898s ago = 0ms  
proposal: aes128-sha256  
child: yes  
SK_ei: 07446ef38bd406fa-18e45bec886a2bd3  
SK_er: b940f4338b27f369-7beaa308b7241a1b  
SK_ai: 61eeb720d062c70b-e606340beab6f9d5-3a4da2966373ab15-e5766540cf6c7dd1  
SK_ar: bbdd888b98dbda7b-669da7a726ce2148-3f08940f802f580c-52b6ef93f48672aa  
message-id sent/recv: 0/1783  
QKD: no  
lifetime/rekey: 86400/8231  
DPD sent/recv: 0000000/0000000  
peer-id: 198.51.100.5 
```

Note that HQ1 acted as the responder, and established the tunnel with remote peer 198.51.100.5 over UDP/500. 

2. On FortiGate HQ2, run the following command: 

```txt
# diagnose vpn Ike gateway list name B2toHQ  
vd: root/0  
name: B2toHQ  
version: 2  
interface: port1 3  
addr: 198.51.100.5:500 -> 203.0.113.101:500  
tun_id: 203.0.113.101/:203.0.113.101  
remote_location: 0.0.0.0  
network-id: 0  
transport: UDP  
created: 853181s ago  
peer-id: 203.0.113.101  
peer-id-auth: no  
pending-queue: 0  
PPK: no  
IKE SA: created 1/11 established 1/11 time 0/5/10 ms  
IPsec SA: created 1/21 established 1/21 time 0/0/10 ms  
id/spi: 5788 45e69522bd784183/69be2940ae314677  
direction: initiator  
status: established 78281-78281s ago = 10ms  
proposal: aes128-sha256  
child: yes  
SK_ei: 07446ef38bd406fa-18e45bec886a2bd3  
SK_er: b940f4338b27f369-7beaa308b7241a1b  
SK_ai: 61eeb720d062c70b-e606340beab6f9d5-3a4da2966373ab15-e5766540cf6c7dd1  
SK_ar: bbdd888b98dbda7b-669da7a726ce2148-3f08940f802f580c-52b6ef93f48672aa  
message-id sent/recv: 1792/0  
QKD: no  
lifetime/rekey: 86400/7818  
DPD sent/recv: 00001ed7/00001ed7  
peer-id: 203.0.113.101 
```

Note that HQ2 acted as the initiator, and established the tunnel with remote peer 203.0.113.101 over UDP/500. 

# To verify traffic through the IPsec tunnel:

1. On a PC connected behind the port2 interface of HQ1, initiate ICMP traffic to the 10.2.0.0/24 network and verify that traffic goes through: 

```txt
root@dmz-public-server:~# ping 10.2.0.7  
PING 10.2.0.7 (10.2.0.7) 56(84) bytes of data.  
64 bytes from 10.2.0.7: icmp_seq=1 ttl=62 time=9.84 ms  
64 bytes from 10.2.0.7: icmp_seq=2 ttl=62 time=0.808 ms 
```

2. Verify the traffic on HQ1: 

```txt
# diagnose sniffer packet any 'host 10.2.0.7' 4 0 1
Using Original Sniffing Mode
interfaces=[any]
filters=[host 10.2.0.7]
2024-11-05 12:06:05.509027 port2 in 10.100.77.101 -> 10.2.0.7: icmp: echo request
2024-11-05 12:06:05.509074 HQ2B2 out 10.100.77.101 -> 10.2.0.7: icmp: echo request
2024-11-05 12:06:05.518607 HQ2B2 in 10.2.0.7 -> 10.100.77.101: icmp: echo reply
2024-11-05 12:06:05.518632 port2 out 10.2.0.7 -> 10.100.77.101: icmp: echo reply 
```

The ICMP request packets are received on port2 and routed to the HQ2B2 tunnel. ICMP reply packets are received on the HQ2B2 tunnel and routed back out port2. 

3. Verify the traffic on HQ12: 

```markdown
# diagnose sniffer packet any 'host 10.100.77.101' 4 0 1
Using Original Sniffing Mode
interfaces=[any]
filters=[host 10.100.77.101]
2024-11-05 12:06:05.509711 B2toHQ in 10.100.77.101 -> 10.2.0.7: icmp: echo request
2024-11-05 12:06:05.509791 port3 out 10.100.77.101 -> 10.2.0.7: icmp: echo request
2024-11-05 12:06:05.518809 port3 in 10.2.0.7 -> 10.100.77.101: icmp: echo reply
2024-11-05 12:06:05.518899 B2toHQ out 10.2.0.7 -> 10.100.77.101: icmp: echo reply 
```

The ICMP request is received on the B2toHQ tunnel and routed to port3. The ICMP reply is received on port3 and routed back out the B2toHQ. 

4. Optionally, run real time IKE debug using appropriate filters for troubleshooting if the IPsec tunnel does not come up: 

```txt
diagnose debug application Ike -1 
```

If the remote FortiGate certificate cannot be validated, the following error is shown in the debug output: 

```txt
ike 0: to_HQ2:15314: certificate validation failed 
```

# Site-to-site VPN with overlapping subnets

Overlapping subnets in IPsec occur when two or more networks involved in a VPN tunnel use the same or overlapping IP address ranges. This creates a conflict, as IPsec relies on unique network subnets to route traffic securely between them. Overlapping subnets often occur when two networks with the same IP ranges need to communicate, such as in mergers or acquisitions. 

This example shows the configuration steps required to set up an IPsec VPN that enables communication between two overlapping networks located behind separate FortiGates using a route-based tunnel. Both source NAT (SNAT) and destination NAT (DNAT) are used to resolve IP conflicts. 

Both the HQ and Branch FortiGates use the same overlapping internal subnet, 192.168.111.0/24. To establish communication between these networks over the IPsec tunnel, address translation is required to distinguish between the identical subnets. Without SNAT and DNAT, routing traffic between these overlapping networks would lead to conflicts, as networking devices cannot differentiate between identical IP addresses. 

To resolve this issue, a unique and non-overlapping subnet is used on both FortiGates for address translation during transit. 

l On the HQ FortiGate, the IP addresses of the HQ original subnet are logically one-to-one mapped to IP address in the HQ virtual subnet of 10.1.1.0/24. 

l On the Branch FortiGate, the IP addresses of the Branch original subnet are logically one-to-one mapped to IP address in the Branch virtual subnet of 10.2.2.0/24. 

The virtual subnets must be the same size as the overlapping subnet to cover the entire IP address range in the subnet and avoid network issues. The virtual subnets are used for SNAT using IP Pools and DNAT using virtual IP (VIP) configurations, ensuring that traffic originating from the overlapped subnets is translated according to the respective virtual subnets for communication. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/b4530478efc5ca9e2fb2315dc2cb5c23fbc251db89ea17a8a92b867e509ef5fc.jpg)


After the configuration is complete, users that are in the HQ original subnet (192.168.111.0/24) are required to the Branch virtual subnet (10.2.2.0/24) to communicate with users that are behind the Branch. Users that are in the Branch original subnet (192.168.111.0/24) are required to use the HQ virtual subnet (10.1.1.0/24) to communicate with users that are behind the HQ. 

<table><tr><td>Source</td><td>Destination</td><td>Used subnet</td></tr><tr><td>HQ</td><td>Branch</td><td>Branch virtual subnet (10.2.2.0/24)</td></tr><tr><td>Branch</td><td>HQ</td><td>HQ virtual subnet (10.1.1.0/24)</td></tr></table>

This ensures seamless communication across the IPsec tunnel while resolving the challenges posed by overlapping subnets. 

# HQ FortiGate configuration

# To configure IPsec VPN:

1. Go to VPN > VPN Tunnels and click on Create New $>$ Custom IPsec tunnel. 

2. Set the Name, such as HQtoBranchVPN. 

3. Configure the Network settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>IP version</td><td>IPv4</td></tr><tr><td>Remote gateway</td><td>Static IP address</td></tr><tr><td>IP address</td><td>203.0.113.193</td></tr><tr><td>Interface</td><td>Internet (port1)</td></tr><tr><td>Transport</td><td>UDP</td></tr></table>

4. Leave the remaining Network settings as their default values. 

5. Configure the Authentication settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Method</td><td>Pre-shared Key</td></tr><tr><td>Pre-shared key</td><td>Enter a suitable key.
The same pre-shared key must be configured on the Branch FortiGate.</td></tr></table>

6. Leave the remaining Authentication settings as their default values. 

7. Leave the Phase 1 proposal settings as their default values. 

8. Configure the Phase 2 selectors settings: 

a. In the table, click Create New. 

b. Configure the new phase 2 selector: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>HQtoBranchVPN</td></tr><tr><td>Local address</td><td>Subnet Address
10.1.1.0/24</td></tr><tr><td>Remote address</td><td>Subnet Address
10.2.2.0/24</td></tr><tr><td>Auto-negotiate</td><td>(Optional) Enable</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/386b646a8c02fd16b79709b069ae8400f75b8550f76e7e53cf4e149bb25c0602.jpg)


Only traffic matching the subnets specified in the Local address and Remote address fields in the Phase 2 configuration can pass through the IPsec tunnel. 

l Outgoing traffic exiting through the IPsec tunnel is first matched against a firewall policy, then Source NAT (if configured) is applied, and finally, is checked against the traffic selectors in the IPsec tunnel settings. 

l Incoming traffic on IPsec tunnel is first evaluated against the traffic selectors, then matched to a firewall policy, and finally, DNAT (if configured) is applied. 

c. Leave the remaining settings as their default values and click OK. 

9. Click OK. 

# To configure static routes:

1. Go to Network $>$ Static Routes and click Create New. 

2. Configure the static route for the Branch virtual subnet: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Destination</td><td>Subnet
10.2.2.0/24</td></tr><tr><td>Interface</td><td>HQtoBranchVPN (the IPsec tunnel interface)</td></tr><tr><td>Administrative Distance</td><td>10</td></tr><tr><td>Status</td><td>Enabled</td></tr></table>

3. Click OK. 

4. Create a second static route with the same Destination that uses the blackhole interface. 

This is a best practice for route-based IPsec VPN tunnels because it ensures that traffic for the remote FortiGate's subnet is not sent using the default route in the event that the IPsec tunnel goes down and is instead sent to the blackhole. 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Destination</td><td>Subnet
10.2.2.0/24</td></tr><tr><td>Interface</td><td>Blackhole</td></tr><tr><td>Administrative Distance</td><td>254</td></tr><tr><td>Status</td><td>Enable</td></tr></table>

# To configure the address objects:

1. Go to Policy & Objects $>$ Addresses and select Address. 

2. Click Create new and configure an address object for HQ original subnet: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>HQ original subnet</td></tr><tr><td>Interface</td><td>Any</td></tr><tr><td>Type</td><td>Subnet</td></tr><tr><td>IP/Netmask</td><td>192.168.111.0/24</td></tr><tr><td>Routing configuration</td><td>Disable</td></tr></table>

3. Click OK. 

4. Click Create new again and configure an address object for Branch virtual subnet: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>Branch virtual subnet</td></tr><tr><td>Interface</td><td>Any</td></tr><tr><td>Type</td><td>Subnet</td></tr><tr><td>IP/Netmask</td><td>10.2.2.0/24</td></tr><tr><td>Routing configuration</td><td>Disable</td></tr></table>

# 5. Click OK

# To configure the IP pool for SNAT:

1. Go to Policy & Objects $>$ IP Pools and click Create new. 

2. Configure the dynamic IP pool: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>HQ SNAT subnet</td></tr><tr><td>Type</td><td>Fixed Port Range</td></tr><tr><td>External IP Range</td><td>10.1.1.1-10.1.1.254</td></tr><tr><td>Internal IP Range</td><td>192.168.111.1-192.168.111.254</td></tr></table>

3. Leave the remaining settings as their default values and click OK. 

# To configure the VIP for DNAT:

1. Go to Policy & Objects $>$ Virtual IPs and select the Virtual IP tab. 

2. Click Create new. 

3. Configure the virtual IP: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>HQ VIP subnet</td></tr><tr><td>Type</td><td>Static NAT</td></tr><tr><td>External IP address/range</td><td>10.1.1.1-10.1.1.254</td></tr><tr><td>Map to IPv4 address/range</td><td>192.168.111.1</td></tr></table>

# 4. Click OK.

# To configure the firewall policies:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Configure the policy to allow traffic to flow from the HQ original subnet to the Branch virtual subnet and to perform SNAT: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>HQ to Branch</td></tr><tr><td>Incoming interface</td><td>LAN (port4)</td></tr><tr><td>Outgoing interface</td><td>HQtoBranchVPN</td></tr><tr><td>Source</td><td>HQ original subnet</td></tr><tr><td>Destination</td><td>Branch virtual subnet</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>NAT</td><td>Enable</td></tr><tr><td rowspan="2">IP pool configuration</td><td>Use Dynamic IP Pool</td></tr><tr><td>HQ SNAT subnet IP</td></tr></table>

3. Configure the remaining settings as needed, then click OK. 

4. Click Create New again and configure the policy to allow traffic to flow from the Branch virtual subnet to the HQ original subnet and to perform DNAT: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>Branch to HQ</td></tr><tr><td>Incoming interface</td><td>HQtoBranchVPN</td></tr><tr><td>Outgoing interface</td><td>LAN (port4)</td></tr><tr><td>Source</td><td>Branch virtual subnet</td></tr><tr><td>Destination</td><td>HQ VIP subnet (the virtual IP/server to perform DNAT)</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>NAT</td><td>Disable</td></tr></table>

5. Configure the remaining settings as needed, then click OK. 

# Branch FortiGate configuration

# To configure IPsec VPN:

1. Go to $V P N > V P N$ Tunnels and click on Create New $>$ Custom IPsec tunnel. 

2. Set the Name, such as BranchtoHQVPN. 

3. Configure the Network settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>IP version</td><td>IPv4</td></tr><tr><td>Remote gateway</td><td>Static IP address</td></tr><tr><td>IP address</td><td>203.0.113.249</td></tr><tr><td>Interface</td><td>Internet (port1)</td></tr><tr><td>Transport</td><td>UDP</td></tr></table>

4. Leave the remaining Network settings as their default values. 

5. Configure the Authentication settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Method</td><td>Pre-shared Key</td></tr><tr><td>Pre-shared key</td><td>Enter a suitable key.
The same pre-shared key must be configured on the HQ FortiGate.</td></tr></table>

6. Leave the remaining Authentication settings as their default values. 

7. Leave the Phase 1 proposal settings as their default values. 

8. Configure the Phase 2 selectors settings: 

a. In the table, click Create New. 

b. Configure the new phase 2 selector: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>BranchtoHQVPN</td></tr><tr><td>Local address</td><td>Subnet Address
10.2.2.0/24</td></tr><tr><td>Remote address</td><td>Subnet Address
10.1.1.0/24</td></tr><tr><td>Auto-negotiate</td><td>(Optional) Enable</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/9cd7d7bd1b97cb948ec679940a10fa7355f0e80a714713b1900722f2128f7d0a.jpg)


Only traffic matching the subnets specified in the Local address and Remote address fields in the Phase 2 configuration can pass through the IPsec tunnel. 

l Outgoing traffic exiting through the IPsec tunnel is first matched against a firewall policy, then Source NAT (if configured) is applied, and finally, is checked against the traffic selectors in the IPsec tunnel settings. 

l Incoming traffic on IPsec tunnel is first evaluated against the traffic selectors, then matched to a firewall policy, and finally, DNAT (if configured) is applied. 

c. Leave the remaining settings as their default values and click OK. 

9. Click OK. 

# To configure static routes:

1. Go to Network $>$ Static Routes and click Create New. 

2. Configure the static route for the Branch virtual subnet: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Destination</td><td>Subnet
10.1.1.0/24</td></tr><tr><td>Interface</td><td>BranchtoHQVPN (the IPsec tunnel interface)</td></tr><tr><td>Administrative Distance</td><td>10</td></tr><tr><td>Status</td><td>Enabled</td></tr></table>

# 3. Click OK.

4. Create a second static route with the same Destination that uses the blackhole interface. 

This is a best practice for route-based IPsec VPN tunnels because it ensures that traffic for the remote FortiGate's subnet is not sent using the default route in the event that the IPsec tunnel goes down and is instead sent to the blackhole. 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Destination</td><td>Subnet
10.1.1.0/24</td></tr><tr><td>Interface</td><td>Blackhole</td></tr><tr><td>Administrative Distance</td><td>254</td></tr><tr><td>Status</td><td>Enable</td></tr></table>

# To configure the address objects:

1. Go to Policy & Objects $>$ Addresses and select Address. 

2. Click Create new and configure an address object for HQ original subnet: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>Branch original subnet</td></tr><tr><td>Interface</td><td>Any</td></tr><tr><td>Type</td><td>Subnet</td></tr><tr><td>IP/Netmask</td><td>192.168.111.0/24</td></tr><tr><td>Routing configuration</td><td>Disable</td></tr></table>

# 3. Click OK.

4. Click Create new again and configure an address object for Branch virtual subnet: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>HQ virtual subnet</td></tr><tr><td>Interface</td><td>Any</td></tr><tr><td>Type</td><td>Subnet</td></tr><tr><td>IP/Netmask</td><td>10.1.1.0/24</td></tr><tr><td>Routing configuration</td><td>Disable</td></tr></table>

# 5. Click OK

# To configure the IP pool for SNAT:

1. Go to Policy & Objects $>$ IP Pools and click Create new. 

2. Configure the dynamic IP pool: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>Branch SNAT subnet</td></tr><tr><td>Type</td><td>Fixed Port Range</td></tr><tr><td>External IP Range</td><td>10.2.2.1-10.2.2.254</td></tr><tr><td>Internal IP Range</td><td>192.168.111.1-192.168.111.254</td></tr></table>

3. Leave the remaining settings as their default values and click OK. 

# To configure the VIP for DNAT:

1. Go to Policy & Objects $>$ Virtual IPs and select the Virtual IP tab. 

2. Click Create new. 

3. Configure the virtual IP: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>Branch VIP subnet</td></tr><tr><td>Type</td><td>Static NAT</td></tr><tr><td>External IP address/range</td><td>10.2.2.1-10.2.2.254</td></tr><tr><td>Map to IPv4 address/range</td><td>192.168.111.1</td></tr></table>

4. Click OK. 

# To configure the firewall policies:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Configure the policy to allow traffic to flow from the HQ original subnet to the Branch virtual subnet and to perform SNAT: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>Branch to HQ</td></tr><tr><td>Incoming interface</td><td>LAN (port4)</td></tr><tr><td>Outgoing interface</td><td>BranchtoHQVPN</td></tr><tr><td>Source</td><td>Branch original subnet</td></tr><tr><td>Destination</td><td>HQ virtual subnet</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>NAT</td><td>Enable</td></tr><tr><td>IP pool configuration</td><td>Use Dynamic IP Pool
Branch SNAT subnet IP</td></tr></table>

3. Configure the remaining settings as needed, then click OK. 

4. Click Create New again and configure the policy to allow traffic to flow from the Branch virtual subnet to the HQ original subnet and to perform DNAT: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>HQ to Branch</td></tr><tr><td>Incoming interface</td><td>BranchtoHQVPN</td></tr><tr><td>Outgoing interface</td><td>LAN (port4)</td></tr><tr><td>Source</td><td>HQ virtual subnet</td></tr><tr><td>Destination</td><td>Branch VIP subnet (the virtual IP/server to perform DNAT)</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>NAT</td><td>Disable</td></tr></table>

5. Configure the remaining settings as needed, then click OK. 

# Verification

# To verify the status of IPsec tunnel in the GUI:

1. On either FortiGate, go to Dashboard $>$ Network and expand the IPsec widget. 

2. The tunnels should be up on both FortiGates. If you did not enable Auto-negotiate in the IPsec VPN settings, you may have to select the tunnel and click Bring Up. 

# To verify the status of IPsec tunnel in the CLI:

1. Verify the status of Phase 1: 

```txt
Branch # diagnose vpn ike gateway list name BranchtoHQVPN  
vd: root/0  
name: BranchtoHQVPN  
version: 2  
interface: port1 3  
addr: 10.100.66.99:4500 -> 203.0.113.249:4500  
tun_id: 203.0.113.249/::203.0.113.249  
remote_location: 0.0.0.0  
network-id: 0  
transport: UDP  
created: 58s ago  
peer-id: 10.100.66.99  
peer-id-auth: no  
nat: me peer  
pending-queue: 0  
PPK: no  
IKE SA: created 1/1 established 1/1 time 10/10/10 ms  
IPsec SA: created 1/1 established 1/1 time 10/10/10 ms  
id/spi: 5 8d6f155741b90831/54940957144cdd82  
direction: initiator 
```

```txt
peer-id: 10.100.66.99 
```


2. Verify the status of Phase 2:


Branch # diagnose vpn tunnel list name BranchtoHQVPN   
list ipsec tunnel by names in vd 0   
name $\equiv$ BranchtoHQVPN ver $= 2$ serial $= 1$ 10.100.66.99:4500->203.0.113.249:4500 nexthop $= 10$ .100.66.1   
tun_id $= 203$ .0.113.249 tun_id6 $\equiv$ :203.0.113.249 status $\equiv$ up dst_mtu $= 1200$ weight $= 1$ bound_if $= 3$ real_if $= 3$ lgwy $\equiv$ static/1 tun $\equiv$ intf mode $\equiv$ auto/1 encaps $\equiv$ none/552 options[0228] $\equiv$ npu frag-   
rfc run_state $= 0$ role $\equiv$ primary acceptTraffic $\equiv$ 1 overlay_id $= 0$ proxyid_num $= 1$ child_num $= 0$ refcnt $= 6$ ilast $= 8103$ olast $= 8103$ ad $= /0$ stat: rxp $= 0$ txp $= 0$ rxb $= 0$ txb $= 0$ dpd: mode $\equiv$ on-demand on $= 1$ status $\equiv$ ok idle $= 20000\mathrm{ms}$ retry $= 3$ count $= 0$ seqno $= 0$ natt: mode $\equiv$ keepalive draft $= 0$ interval $= 10$ remote_port $= 4500$ fec: egress $= 0$ ingress $= 0$ proxyid $\equiv$ BranchtoHQVPN proto $= 0$ sa $= 1$ ref $= 2$ serial $= 2$ auto-negotiate   
src: 0:10.2.2.0-10.2.2.255:0   
dst: 0:10.1.1.0-10.1.1.255:0   
SA: ref $= 3$ options $= 38203$ type $= 00$ soft $= 0$ mtu $= 1134$ expire $= 42550 / 0B$ replaywin $= 2048$ seqno $= 1$ esn $= 0$ replaywin_lastseq $\equiv$ 0000000 qat $= 0$ rekey $= 0$ hash_search_len $= 1$ life: type $= 01$ bytes $= 0 / 0$ timeout $= 42899 / 43200$ dec: spi $\equiv$ 617afb8e esp $\equiv$ aes key $= 16$ c930949ddb07586bf59621f7371bcf6d ah $\equiv$ sha1 key $= 20$ 53ef18c8d261ba13ca6faa130f1bcbb3eb9987c8 enc: spi $\equiv$ 03ec3c88 esp $\equiv$ aes key $= 16$ 88f4d37c477b5198c75ecfe19b3053cO ah $\equiv$ sha1 key $= 20$ 5bbaa833a7e099dc49557877f0023267db2f08ac dec: pkts/bytes $= 0 / 0,$ enc: pkts/bytes $= 0 / 0$ npu_flag $\equiv 00$ npu_rgwy $= 203,0,113,249$ npu_lgwy $= 10,1.100,66,99$ npu_solid $= 2$ dec_npuid $= 0$ enc_npuid $= 0$ 

Note that the protected subnet in the IPsec tunnel are the virtual subnets for Branch and HQ, respectively. 

# To verify the traffic flow from PC1 to PC2:

1. From a PC in the HQ network (PC1, 192.168.111.101), ping a PC in the Branch network (PC2, 192.168.111.102) using the virtual IP of PC2, 10.2.2.102. 

The ping should be successful. 

C:\>ping 10.2.2.102   
Pinging 10.2.2.102 with 32 bytes of data: Reply from 10.2.2.102: bytes $= 32$ times $= 10\mathrm{ms}$ TTL $= 126$ Reply from 10.2.2.102: bytes $= 32$ times $= 3\mathrm{ms}$ TTL $= 126$ Reply from 10.2.2.102: bytes $= 32$ times $= 3\mathrm{ms}$ TTL $= 126$ Reply from 10.2.2.102: bytes $= 32$ times $= 3\mathrm{ms}$ TTL $= 126$ Ping statistics for 10.2.2.102: Packets: Sent $= 4$ ,Received $= 4$ ,Lost $= 0$ $(0\%)$ loss), Approximate round trip times in milli-seconds: Minimum $= 3\mathrm{ms}$ ,Maximum $= 10\mathrm{ms}$ ,Average $= 4\mathrm{ms}$ 

# To verify the traffic flow from PC1 to PC2 in the GUI:

1. On either FortiGate, go to Log & Report $>$ Forward Traffic. 

2. Filter the content using the search bar and add the required columns to see the logs. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/6647970b4e5a3f5327b0381e0afce6e72724f4a588793c0c7b940bfcd0aa69fc.jpg)



10


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/df94899aca54775166f327eb6f6987fed28f36facae8aa1faf9628e81437d139.jpg)


To make sure that the logs are collected and shown under Forward Traffic, set Log Allowed Traffic to All Sessions in the corresponding firewall policy configured under Policy & Objects $>$ Firewall Policy. 

# To verify the traffic flow from PC1 to PC2 in the CLI:

1. Verify the SNAT operation for traffic flowing from PC1 to PC2 on HQ: 

a. Using sniffer trace: 

```txt
HQ # diagnose sniffer packet any 'icmp' 4 10  
Using Original Sniffing Mode  
interfaces=[any]  
filters=[icmp]  
6.141932 port4 in 192.168.111.101 -> 10.2.2.102: icmp: echo request  
6.144532 HQtoBranchVPN out 10.1.1.101 -> 10.2.2.102: icmp: echo request  
6.149731 HQtoBranchVPN in 10.2.2.102 -> 10.1.1.101: icmp: echo reply  
6.149770 port4 out 10.2.2.102 -> 192.168.111.101: icmp: echo reply 
```

b. Using session table: 

```txt
HQ # diagnose sys session filter proto 1  
HQ # diagnose sys session list  
session info: proto=1 proto_state=00 duration=1 expire=58 timeout=0 refresh_dir=both  
flags=00000000 socktype=0 socketport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/ tun_id=203.0.113.193/0.0.0.0 vlan_cos=0/255  
state=may_dirty  
statistic(bytes/packets/allow_err): org=60/1/1 reply=60/1/1 tuples=2  
tx speed(Bps/kbps): 31/0 rx speed(Bps/kbps): 31/0  
origin->sink: org pre->post, reply pre->post dev=6->16/16->6 gwy=203.0.113.193/0.0.0.0  
hook=post dir=org act=snat 192.168.111.101:1->10.2.2.102:8(10.1.1.101:5437) 
```

```txt
hook = pre_dir-reply act=dnat 10.2.2.102:5437->10.1.1.101:0(192.168.111.101:1)
misc = 0 policy_id = 2 pol_uuididx = 15849 auth_info = 0 chk_client_info = 0 vd = 0
serial = 00008136 tos = ff/ff app_list = 0 app = 0 url_cat = 0
rpdb_link_id = 0000000 ngfwid = n/a
npu_state = 0x000100
no_ofld_reason: npu-flag-off
total session: 1 
```

2. Verify the DNAT operation for traffic flowing from PC1 to PC2 on Branch: 

a. Using sniffer trace: 

```txt
Branch # diagnose sniffer packet any 'icmp' 4 10  
Using Original Sniffing Mode  
interfaces=[any]  
filters=[icmp]  
5.738981 BranchtoHQVPN in 10.1.1.101 -> 10.2.2.102: icmp: echo request  
5.739058 port4 out 10.1.1.101 -> 192.168.111.102: icmp: echo request  
5.740026 port4 in 192.168.111.102 -> 10.1.1.101: icmp: echo reply  
5.740068 BranchtoHQVPN out 10.2.2.102 -> 10.1.1.101: icmp: echo reply 
```

b. Using session table: 

```txt
Branch # diagnose sys session filter proto 1  
Branch # diagnose sys session list  
session info: proto=1 proto_state=00 duration=3 expire=56 timeout=0 refresh_dir=both  
flags=00000000 socktype=0 socketport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/ tun_id=0.0.0.0/203.0.113.249 vlan_cos=0/255  
state=may_dirty  
statistic(bytes/packets/allow_err): org=60/1/1 reply=60/1/1 tuples=2  
tx speed(Bps/kbps): 15/0 rx speed(Bps/kbps): 15/0  
orgin->sink: org pre->post, reply pre->post dev=16->6/6->16 gwy=0.0.0.0/203.0.113.249  
hook=pre dir=org act=dnat 10.1.1.101:5437->10.2.2.102:8(192.168.111.102:5437)  
hook=post dir-reply act=snat 192.168.111.102:5437->10.1.1.101:0(10.2.2.102:5437)  
misc=0 policy_id=3 pol_uuididx=15862 auth_info=0 chk_client_info=0 vd=0  
serial=00005b94 tos=ff/ff app_list=0 app=0 url_cat=0  
rpdb_link_id=0000000 ngfwid=n/a  
npu_state=0x000100  
no_ofld_reason: npu-flag-off  
total session: 1 
```

For more information on running sniffer trace, see Performing a sniffer trace or packet capture on page 4627. For more information about using session table, see Using a session table on page 4640. 

# GRE over IPsec

This is an example of GRE over an IPsec tunnel using a static route over GRE tunnel and tunnel-mode in the phase2-interface settings. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/47390e2606493b41da06455868fd60d214c86293c7cec9bc1bb5ec1edc36724e.jpg)


# To configure GRE over an IPsec tunnel:

1. Enable subnet overlapping at both HQ1 and HQ2. 

```txt
config system settings set allow-subnet-overlap enable end 
```

2. Configure the WAN interface and static route. 

a. HQ1. 

```txt
config system interface edit "port1" set ip 172.16.200.1 255.255.255.0 next edit "dmz" set ip 10.1.100.1 255.255.255.0 next end config router static edit 1 set gateway 172.16.200.3 set device "port1" next end 
```

b. HQ2. 

```txt
config system interface edit "port25" set ip 172.16.202.1 255.255.255.0 next edit "port9" set ip 172.16.101.1 255.255.255.0 next end config router static edit 1 set gateway 172.16.202.2 set device "port25" next end 
```

3. Configure IPsec phase1-interface and phase2-interface. 

a. HQ1. 

```txt
config vpn ipsec phase1-interface edit "greipsec" set interface "port1" set peertype any set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set remote-gw 172.16.202.1 set psksecret sample next end config vpn ipsec phase2-interface edit "greipsec" set phase1name "greipsec" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set protocol 47 next end 
```

b. HQ2. 

```txt
config vpn ipsec phase1-interface edit "greipsec" set interface "port25" set peertype any set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set remote-gw 172.16.200.1 set psksecret sample next end config vpn ipsec phase2-interface edit "greipsec" set phase1name "greipsec" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set protocol 47 next end 
```

4. Configure IPsec tunnel interface IP address. 

a. HQ1. 

```txt
config system interface edit "greipsec" set ip 10.10.10.1 255.255.255.255 set remote-ip 10.10.10.2 255.255.255.255 next end 
```

b. HQ2. 

```txt
config system interface edit "greipsec" set ip 10.10.10.2 255.255.255.255 set remote-ip 10.10.10.1 255.255.255.255 next end 
```

5. Configure the GRE tunnel. 

a. HQ1. 

```txt
config system gre-tunnel  
edit "gre_to_HQ2"  
set interface "greipsec"  
set remote-gw 10.10.10.2  
set local-gw 10.10.10.1  
next  
end 
```

b. HQ2. 

```txt
config system gre-tunnel  
edit "gre_to_HQ1"  
set interface "greipsec"  
set remote-gw 10.10.10.1  
set local-gw 10.10.10.2  
next  
end 
```

6. Configure the firewall policy. 

a. HQ1. 

```tcl
config firewall policy  
edit1 set srcintf"dmz"  
set dstintf"gre_to_HQ2"  
set srcaddr"all"  
set dstaddr"all"  
set action accept  
set schedule"always"  
set service"ALL"  
next  
edit2 set srcintf"gre_to_HQ2"  
set dstintf"dmz"  
set srcaddr"All"  
set dstaddr"All"  
set action accept  
set schedule"always"  
set service"ALL"  
next  
edit3 set srcintf"greipsec" 
```

```txt
set dstintf "greipsec"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
end 
```

b. HQ2. 

```tcl
config firewall policy  
edit 1  
set srcintf "port9"  
set dstintf "gre_to_HQ1"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
edit 2  
set srcintf "gre_to_HQ1"  
set dstintf "port9"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
edit 3  
set srcintf "greipsec"  
set dstintf "greipsec"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
end 
```

7. Configure the static route. 

a. HQ1. 

```txt
config router static  
edit 2  
set dst 172.16.101.0 255.255.255.0  
set device "gre_to_HQ2"  
next  
end 
```

b. HQ2. 

```txt
config router static  
edit 2  
set dst 10.1.100.0 255.255.255.0  
set device "gre_to_HQ1"  
next  
end 
```


To view the VPN tunnel list on HQ1:


diagnose vpn tunnel list   
list all ipsec tunnel in vd 0   
---   
name $\equiv$ greipsec ver $= 1$ serial $= 1$ 172.16.200.1:0->172.16.202.1:0 tun_id $= 172$ .16.202.1   
bound_if $= 5$ lgwy $\equiv$ static/1 tun $\equiv$ intf/0 mode $\equiv$ auto/1 encaps $\equiv$ none/16 options[0010] $\equiv$ create_dev   
proxyid_num $= 1$ child_num $= 0$ refcnt $= 12$ ilast $= 19$ olast $= 861$ ad $= /0$ stat: rxp $= 347$ txp $= 476$ rxb $= 58296$ txb $= 51408$ dpd:mode $\equiv$ on-demand on $= 1$ idle $= 20000ms$ retry $= 3$ count $= 0$ seqno $= 8$ natt:mode $\equiv$ none draft $= 0$ interval $= 0$ remote_port $= 0$ proxyid $\equiv$ greipsec proto $= 47$ sa $= 1$ ref $= 2$ serial $= 2$ src:47:0.0.0.0/0.0.0.0:0   
dst:47:0.0.0.0/0.0.0.0:0   
SA:ref $= 3$ options $= 10226$ type $= 00$ soft $= 0$ mtu $= 1438$ expire $= 41689 / 0B$ replaywin $= 2048$ seqno $= 15c$ esn $= 0$ replaywin_lastseq $= 0000015c$ itn $= 0$ life:type $= 01$ bytes $= 0 / 0$ timeout $= 42898 / 43200$ dec: spi $\equiv$ 9897bd09 esp $\equiv$ aes key $= 16$ 5a60e67bf68379309715bd83931680bf ah $\equiv$ sha1 key $= 20$ ff35a329056d0d506c0bfc17ef269978a4a57dd3 enc: spi $\equiv$ e362f336 esp $\equiv$ aes key $= 16$ 5574acd8587c5751a88950e1bf8fbf57 ah $\equiv$ sha1 key $= 20$ d57ec76ac3c543ac89b2e4d0545518aa2d06669b dec: pkt/s-bytes $= 347 / 37476,$ enc: pkt/s-bytes $= 347 / 58296$ 


To view the static routing table on HQ1:


```txt
get router info routing-table static  
Routing table for VRF=0  
S* 0.0.0.0/0 [10/0] via 172.16.200.3, port1  
S 172.16.101.0/24 [10/0] is directly connected, gre_to_HQ2 
```

# Policy-based IPsec tunnel

This is an example of policy-based IPsec tunnel using site-to-site VPN between branch and HQ. HQ is the IPsec concentrator. 

# Sample topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/7f38fb7c-0274-4d12-8581-ca517d13a6da/79f5c89c768408d808a616fd0473ee14f1ea01d6ce1c186bca96cf63bc3b99e6.jpg)


# Sample configuration

To configure a policy-based IPsec tunnel using the GUI: 

l Configure the IPsec VPN at HQ. 

l Configure the IPsec concentrator at HQ. 

l Configure the firewall policy at HQ. 

l Configure IPsec VPN at branch 1. 

l Configure the firewall policy at branch 1. 

l Configure IPsec VPN at branch 2. 

l Configure the firewall policy at branch 2. 

# To configure the IPsec VPN at HQ:

1. Go to VPN > IPsec Wizard to set up branch 1. 

a. Enter a VPN Name. In this example, to_branch1. 

b. For Template Type, click Custom. Click Next. 

c. Uncheck Enable IPsec Interface Mode. 

d. For Remote Gateway, select Static IP Address. 

e. Enter IP address, in this example, 15.1.1.2. 

f. For Interface, select port9. 

g. In the Authentication section, for Method, select Pre-shared Key and enter the Pre-shared Key. 

h. Click OK. 

2. Go to VPN > IPsec Wizard to set up branch 2. 

a. Enter a VPN Name. In this example, to_branch2. 

b. For Template Type, click Custom. Click Next. 

c. Uncheck Enable IPsec Interface Mode. 

d. For Remote Gateway, select Static IP Address. 

e. Enter IP address, in this example, 13.1.1.2. 

f. For Interface, select port9. 

g. In the Authentication section, for Method, select Pre-shared Key and enter the Pre-shared Key. 

h. Click OK. 

# To configure the IPsec concentrator at HQ:

1. Go to VPN > IPsec Concentrator and click Create New. 

2. Enter a name. In this example, branch. 

3. Add the Membersto_branch1 and to_branch2. 

4. Click OK. 

# To configure the firewall policy at HQ:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Enter a policy Name. 

3. For Incoming Interface, select port10. 

4. For Outgoing Interface, select port9. 

5. Select the Source, Destination, Schedule, Service, and set Action to IPsec. 

6. Select the VPN Tunnel, in this example, Branch1/Branch2. 

7. In this example, enable Allow traffic to be initiated from the remote site. 

8. Click OK. 

# To configure IPsec VPN at branch 1:

1. Go to VPN > IPsec Wizard to set up branch 1. 

2. Enter a VPN name. In this example, to_HQ. 

3. For Template Type, click Custom. Click Next. 

4. Uncheck Enable IPsec Interface Mode. 

5. For Remote Gateway, select Static IP Address. 

6. Enter IP address, in this example, 22.1.1.1. 

7. For Interface, select wan1. 

8. In the Authentication section, for Method, select Pre-shared Key and enter the Pre-shared Key. 

9. Click OK. 

# To configure the firewall policy at branch 1:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Enter a policy Name. 

3. Choose the Incoming Interface, in this example, internal. 

4. Choose the Outgoing Interface, in this example, wan1. 

5. Select the Source, Destination, Schedule, Service, and set Action to IPsec. 

6. Select the VPN Tunnel, in this example, Branch1/Branch2. 

7. In this example, enable Allow traffic to be initiated from the remote site. 

8. Click OK. 

# To configure IPsec VPN at branch 2:

1. Go to VPN > IPsec Wizard to set up branch 1. 

2. Enter a VPN name. In this example, to_HQ. 

3. For Template Type, click Custom. Click Next. 

4. Uncheck Enable IPsec Interface Mode. 

5. For Remote Gateway, select Static IP Address. 

6. Enter IP address, in this example, 22.1.1.1. 

7. For Interface, select wan1. 

8. In the Authentication section, for Method, select Pre-shared Key and enter the Pre-shared Key. 

9. Click OK. 

# To configure the firewall policy at branch 2:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Enter a policy Name. 

3. Choose the Incoming Interface, in this example, internal. 

4. Choose the Outgoing Interface, in this example, wan1. 

5. Select the Source, Destination, Schedule, Service, and set Action to IPsec. 

6. Select the VPN Tunnel, in this example, to_HQ. 

7. In this example, enable Allow traffic to be initiated from the remote site. 

8. Click OK. 

# To configure a policy-based IPsec tunnel using the CLI:

1. Configure the HQ WAN interface and static route. 

```tcl
config system interface  
edit "port9"  
set alias "WAN"  
set ip 22.1.1.1 255.255.255.0  
next  
edit "port10"  
set alias "Internal"  
set ip 172.16.101.1 255.255.255.0 
```

```txt
next   
end   
config router static edit 1 set gateway 22.1.1.2 set device "port9" next   
end 
```

2. Configure the HQ IPsec phase1 and phase2. 

```txt
config vpn ipsec phase1  
edit "to_branch1"  
    set interface "port9"  
    set peertype any  
    set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1  
    set remote-gw 15.1.1.2  
    set psksecret sample  
    next  
edit "tobranch2"  
    set interface "port9"  
    set peertype any  
    set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1  
    set remote-gw 13.1.1.2  
    set psksecret sample  
    next  
end  
config vpn ipsec phase2  
edit "tobranch1"  
    set phase1name "tobranch1"  
    set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm  
chacha20poly1305  
    next  
edit "tobranch2"  
    set phase1name "tobranch2"  
    set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm  
chacha20poly1305  
    next  
end 
```

3. Configure the firewall policy at HQ. 

```tcl
config firewall policy  
edit 1  
set srcintf "port10"  
set dstintf "port9"  
set srcaddr "all"  
set dstaddr "10.1.100.0"  
set action ipsec  
set schedule "always"  
set service "ALL"  
set inbound enable 
```

```txt
set vpntunnel "to_branch1"  
next  
edit 2  
set srcintf "port10"  
set dstintf "port9"  
set srcaddr "all"  
set dstaddr "192.168.4.0"  
set action ipsec  
set schedule "always"  
set service "ALL"  
set inbound enable  
set vpntunnel "to_branch2"  
next  
end 
```

4. Configure the IPsec concentrator at HQ. 

```txt
config vpn ipsec concentrator  
edit 1  
set name "branch"  
set member "to_branch1" "to_branch2"  
next  
end 
```

5. Configure the branch WAN interface and static route. 

a. For branch 1. 

```txt
config system interface edit "wan1" set alias "primary_WAN" set ip 15.1.1.2 255.255.255.0 next edit "internal" set ip 10.1.100.1 255.255.255.0 next end config router static edit 1 set gateway 15.1.1.1 set device "wan1" next end 
```

b. For branch 2. 

```tcl
config system interface  
edit "wan1"  
set alias "primary_WAN"  
set ip 13.1.1.2 255.255.255.0  
next  
edit "internal"  
set ip 192.168.4.1 255.255.255.0 
```

```txt
next   
end   
config router static edit 1 set gateway 13.1.1.1 set device "wan1" next   
end 
```

6. Configure the branch IPsec phase1 and phase2. 

a. For branch 1. 

```txt
config vpn ipsec phase1  
edit "to_HQ"  
set interface "wan1"  
set peertype any  
set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1  
set remote-gw 22.1.1.1  
set psksecret sample  
next  
end  
config vpn ipsec phase2  
edit "to_HQ"  
set phase1name "to_HQ"  
set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm  
aes256gcm chacha20poly1305  
next  
end 
```

b. For branch 2. 

```txt
config vpn ipsec phase1  
edit "to_HQ"  
set interface "wan1"  
set peertype any  
set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1  
set remote-gw 22.1.1.1  
set psksecret sample  
next  
end  
config vpn ipsec phase2  
edit "to_HQ"  
set phase1name "to_HQ"  
set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm  
aes256gcm chacha20poly1305  
next  
end 
```

7. Configure the branch firewall policy. 

a. For branch 1. 

```txt
config firewall policy edit1 set srcintf"internal" set dstintf"wan1" set srcaddr "10.1.100.0" set dstaddr "all" set action ipsec set schedule"always" set service "ALL" set inbound enable set vpntunnel "to_HQ" next end 
```

b. For branch 2. 

```tcl
config firewall policy  
edit 1  
set srcintf "internal"  
set dstintf "wan1"  
set srcaddr "192.168.4.0"  
set dstaddr "all"  
set action ipsec  
set schedule "always"  
set service "ALL"  
set inbound enable  
set vptunnel "to_HQ"  
next  
end 
```

# To view the IPsec VPN tunnel list at HQ:


# diagnose vpn tunnel list


list all ipsec tunnel in vd 0   
----   
name=to_branch1 ver=1 serial=4 22.1.1.1:0->15.1.1.2:0 tun_id=15.1.1.2   
bound_if=42 lgwy=static/1 tun=tunnel/1 mode $\equiv$ auto/1 encaps $\equiv$ none/8 options[0008]=npu proxyid_num=1 child_num=0 refcnt=8 ilast=0 olast=0 ad=/0   
stat: rxp=305409 txp=41985 rxb=47218630 txb=2130108   
dpd:mode $\equiv$ on-demand on $= 1$ idle $= 20000\mathrm{ms}$ retry $= 3$ count $= 0$ seqno $= 0$ natt:mode $\equiv$ none draft $= 0$ interval $= 0$ remote_port $= 0$ proxyid $\equiv$ to_branch1 proto $= 0$ sa $= 1$ ref $= 3$ serial $= 1$ src:0:0.0.0.0/0.0.0.0:0 dst:0:0.0.0.0/0.0.0.0:0 SA:ref $= 6$ options $= 10226$ type $= 00$ soft $= 0$ mtu $= 1438$ expire $= 42604 / 0B$ replaywin $= 2048$ seqno $= 1$ esn $= 0$ replaywin_lastseq $= 00000680$ itn $= 0$ life: type $= 01$ bytes $= 0 / 0$ timeout $= 42932 / 43200$ dec: spi $\equiv$ ca646442 esp $\equiv$ aes key $= 16$ 58c91d4463968dddcccc4fd97de90a4b8 ah $\equiv$ sha1 key $= 20$ c9176fe2fbc82ef7e726be9ad4af83eb1b55580a 

enc: spi=747c10c4 esp=aes key=16 7cf0f75b784f697bc7f6d8b4bb8a83c1 ah=sha1 key=20 ccccc376a86f5ca0149346604a59af07a33b11c5 dec:pkts/bytes=1664/16310, enc:pkts/bytes=0/16354 npu_flag=03 npu_rgwy=15.1.1.2 npu_lgwy=22.1.1.1 npu_solid=3 dec_npuid=2 enc_npuid=2 ---- name=to_branch2 ver=1 serial=5 22.1.1.1:0->13.1.1.2:0 tun_id=13.1.1.2 bound_if=42 lgwy=static/1 tun=tunnel/1 mode=auto/1 encaps=none/8 options[0008]=npu proxyid_num=1 child_num=0 refcnt=7 ilast=2 olast=43228 ad=/0 stat: rxp=0 txp=0 rxb=0 txb=0 dpd:mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=0 natt:mode=none draft=0 interval=0 remote_port=0 proxyid=to_branch2 proto=0 sa=1 ref=2 serial=1 src: 0:0.0.0.0/0.0.0.0:0 dst: 0:0.0.0.0/0.0.0.0:0 SA: ref=3 options=10226 type=00 soft=0 mtu=1280 expire=40489/OB replaywin=2048 seqno=1 esn=0 replaywin_lastseq=0000000 itn=0 life: type=01 bytes=0/0 timeout=42931/43200 dec: spi=ca646441 esp=aes key=16 57ab680d29d4aad4e373579fb5o9909 ah=sha1 key=20 12a2bc703d2615d917ff544eaff75a6d2c17f1fe enc: spi=f9cffb61 esp=aes key=16 3d64da9fe893874e007babce0229259 ah=sha1 key=20 f92a3ad5e56cb8e89c47af4dac10bf4b4bebfff16 dec:pkts/bytes $| = |$ 0/0, enc:pkts/bytes $| = |$ 0 npu_flag $\equiv$ 00 npu_rgwy $| =$ 13.1.1.2 npu_lgwy $| =$ 22.1.1.1 npu_solid $| =$ 4 dec_npuid $| =$ 0 enc_npuid $| =$ 0 


To view the IPsec VPN concentrator at HQ:


```txt
diagnose vpn concentrator list 
```

```html
list all ipsec concentrator in vd 0  
name=branch ref=3 
```

```txt
tuns=2 flags=0 
```

# FortiGate-to-third-party

This section contains the following topics about FortiGate-to-third-party VPN configurations: 

l IKEv2 IPsec site-to-site VPN to an AWS VPN gateway on page 2699 

l IPsec VPN to Azure with virtual network gateway on page 2706 

l IPsec VPN to an Azure with virtual WAN on page 2715 

l IPSec VPN between a FortiGate and a Cisco ASA with multiple subnets on page 2719 

l Cisco GRE-over-IPsec VPN on page 2720 

# IKEv2 IPsec site-to-site VPN to an AWS VPN gateway

This is a sample configuration of an IPsec site-to-site VPN connection between an on-premise FortiGate and an AWS virtual private cloud (VPC). 

AWS uses unique identifiers to manipulate a VPN connection's configuration. Each VPN connection is assigned an identifier and is associated with two other identifiers: the customer gateway ID for the FortiGate and virtual private gateway ID. 

This example includes the following IDs: 

l VPN connection ID: vpn-07e988ccc1d46f749 

l Customer gateway ID: cgw-0440c1aebed2f418a 

l Virtual private gateway ID 

This example assumes that you have configured VPC-related settings in the AWS management portal as described in Create a Secure Connection using AWS VPC. 

This example includes creating and configuring two tunnels. You must configure both tunnels on your FortiGate. 

# To configure IKEv2 IPsec site-to-site VPN to an AWS VPN gateway:

1. Configure the first VPN tunnel: 

a. Configure Internet Key Exchange (IKE). 

b. Configure IPsec. 

c. Configure the tunnel interface. 

d. Configure border gateway protocol (BGP). 

e. Configure firewall policies. 

2. Configure the second VPN tunnel: 

a. Configure Internet Key Exchange (IKE). 

b. Configure IPsec. 

c. Configure the tunnel interface. 

d. Configure BGP. 

e. Configure firewall policies. 

# To configure IKE for the first VPN tunnel:

A policy is established for the supported ISAKMP encryption, authentication, Diffie-Hellman (DH), lifetime, and key parameters. These sample configurations fulfill the minimum requirements for AES128, SHA1, and DH Group 2. Category VPN connections in the GovCloud AWS region have a minimum requirement of AES128, SHA2, and DH Group 14. To take advantage of AES256, SHA256, or other DH groups such as 14-18, 22, 23, and 24, you must modify these sample configuration files. Higher parameters are only available for VPNs of category "VPN", not for "VPN-Classic". 

Your FortiGate's external interface's address must be static. Your FortiGate may reside behind a device performing NAT. To ensure NAT traversal can function, you must adjust your firewall rules to unblock UDP port 4500. If not behind NAT, it is recommended to disable NAT traversal. 

Begin configuration in the root VDOM. The interface name must be shorter than 15 characters. It is best if the name is shorter than 12 characters. IPsec dead peer detection (DPD) causes periodic messages to be sent to ensure a security association remains operational. 

```txt
config vpn ipsec phase1-interface edit vpn-07e988ccc1d46f749-0 set interface "wan1" 
```