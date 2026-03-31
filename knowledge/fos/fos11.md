With the chacha20poly1305 encryption algorithm, IPsec traffic cannot offload NPU/CP. FortiOS supports: 

l chacha20poly1305 

With the ARIA encryption algorithm, IPsec traffic cannot offload NPU/CP. FortiOS supports: 

l aria128-null 

l aria128-md5 

l aria128-sha1 

l aria128-sha256 

l aria128-sha384 

l aria128-sha512 

l aria192-null 

l aria192-md5 

l aria192-sha1 

l aria192-sha256 

l aria192-sha384 

l aria192-sha512 

l aria256-null 

l aria256-md5 

l aria256-sha1 

l aria256-sha256 

l aria256-sha384 

l aria256-sha512 

With the SEED encryption algorithm, IPsec traffic cannot offload NPU/CP. FortiOS supports: 

l seed-null 

l seed-md5 

l seed-sha1 

l seed-sha256 

l seed-sha384 

l seed-sha512 

# IKEv2 phase 1 encryption algorithm

The default encryption algorithm is: 

aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 

DES is a symmetric-key algorithm, which means the same key is used for encrypting and decrypting data. FortiOS supports: 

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

l aes128gcm-prfsha1 

l aes128gcm-prfsha256 

l aes128gcm-prfsha384 

l aes128gcm-prfsha512 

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

l aes256gcm-prfsha1 

l aes256gcm-prfsha256 

l aes256gcm-prfsha384 

l aes256gcm-prfsha512 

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

With the chacha20poly1305 encryption algorithm, FortiOS supports: 

l chacha20poly1305-prfsha1 

l chacha20poly1305-prfsha256 

l chacha20poly1305-prfsha384 

l chacha20poly1305-prfsha512 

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

# IKEv2 phase 2 encryption algorithm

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

NP7 and NP6XLite can offload the AESGCM encryption algorithm for IPsec traffic. CP9 supports AESGCM offloading. FortiOS supports: 

l aes128gcm 

l aes256gcm 

With the chacha20poly1305 encryption algorithm, IPsec traffic cannot offload NPU/CP. FortiOS supports: 

l chacha20poly1305 

With the ARIA encryption algorithm, IPsec traffic cannot offload NPU/CP. FortiOS supports: 

l aria128-null 

l aria128-md5 

l aria128-sha1 

l aria128-sha256 

l aria128-sha384 

l aria128-sha512 

l aria192-null 

l aria192-md5 

l aria192-sha1 

l aria192-sha256 

l aria192-sha384 

l aria192-sha512 

l aria256-null 

l aria256-md5 

l aria256-sha1 

l aria256-sha256 

l aria256-sha384 

l aria256-sha512 

With the SEED encryption algorithm, IPsec traffic cannot offload NPU/CP. FortiOS supports: 

l seed-null 

l seed-md5 

l seed-sha1 

l seed-sha256 

l seed-sha384 

l seed-sha512 

# HMAC settings

The FortiGate uses the HMAC based on the authentication proposal that is chosen in phase 1 or phase 2 of the IPsec configuration. Each proposal consists of the encryption-hash pair (such as 3des-sha256). The FortiGate matches the most secure proposal to negotiate with the peer. 

# To view the chosen proposal and the HMAC hash used:

```txt
diagnose vpn ike gateway list  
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
```

```html
lifetime/rekey: 86400/17436  
DPD sent/recv: 000001e1/00000000 
```

# Fragmenting IP packets before IPsec encapsulation

The ip-fragmentation command controls packet fragmentation before IPsec encapsulation, which can benefit packet loss in some environments. 

The following options are available for the ip-fragmentation variable. 

<table><tr><td>Option</td><td>Description</td></tr><tr><td>pre-encapsulation</td><td>Fragment before IPsec encapsulation.</td></tr><tr><td>post-encapsulation</td><td>Fragment after IPsec encapsulation (RFC compliant) (default value).</td></tr></table>


To configure packet fragmentation using the CLI:


```txt
config vpn ipsec phase1-interface edit "demo" set interface "port1" set authmethod signature set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set ip-fragmentation pre-encapsulation set remote-gw 172.16.200.4 set certificate "Fortinet_Factory" next end 
```

# Configure DSCP for IPsec tunnels

Configuring the differentiated services (DiffServ) code in phase2 of an IPsec tunnel allows the tag to be applied to the outer IP header of the Encapsulating Security Payload (ESP) packet. This allows more control over the DSCP value of the ESP packet that can be used by the ISP for QoS controls. 

This may be helpful when there is already a DSCP tag within the inner IP header of encapsulated payload. When the inner IP header has a DSCP tag: 

l If diffserv is disabled in the IPsec phase2 configuration, then the ESP packets' DSCP value is copied from the DSCP value of the inner IP header. 

l If diffserv is enabled in the IPsec phase2 configuration, then ESP packets' DSCP value is set to the configured value. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/f597455fc176a8298817095cd50e6d9abe40d29b140ca6631cf57dcdb6751be0.jpg)


Offloading traffic to the NPU must be disabled for the tunnel in order for the configured DSCP value to be applied to the outer IP header of the ESP packet. If NPU offloading is enabled, and diffserv is enabled on the IPsec phase2 settings, then the DSCP value is copied from the inner IP header to the outer IP header. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/87c26979de05a92afde219e26d92e8cd1428e435811f9bba1540d34b04ff33e5.jpg)


In this example, NPU offloading is disabled, diffserv is enabled, and the diffserv code is set to 000111 on FGT-A. ESP packets egressing from FGT-A will have the DSCP tag which can be used by the ISP for QoS purpose. Only one side of the tunnel needs to have diffserv enabled. 

# To configure IPsec on FGT-A:

1. Configure the phase1-interface: 

```txt
config vpn ipsec phase1-interface edit "s2s" set interface "wan1" set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set npu-offload disable set dhgrp 14 5 set wizard-type static-fortigate set remote-gw 173.1.1.1 set psksecret \*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* next end 
```

2. Configure the phase2-interface: 

```txt
config vpn ipsec phase2-interface edit "s2s" set phase1name "s2s" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set dhgrp 14 5 set diffserv enable set diffservcode 000111 set src-addr-type name set dst-addr-type name set src-name "s2s_local" set dst-name "s2s_remote" 
```

```txt
next end 
```


3. Check the state of the IPsec tunnel:


```ini
FGT-A # diagnose vpn tunnel list  
list all ipsec tunnel in vd 0  
name=s2s ver=1 serial=1 11.101.1.1:0->173.1.1.1:0 tun_id=173.1.1.1 dst_mtu=1500  
bound_if=17 lgwy-static/1 tun=intf/0 mode=auto/1 encaps=none/512 options[0200]=frag-rfc run_state=0 acceptTraffic=1 overlay_id=0  
proxyid_num=1 child_num=0 refcnt=11 ilast=12 olast=2978 ad=/0  
stat: rxp=4 txp=4 rxb=608 txb=336  
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=0  
natt: mode=none draft=0 interval=0 remote_port=0  
proxyid=s2s proto=0 sa=1 ref=2 serial=2 dscp  
src: 0:10.1.100.0/255.255.255.0:0  
dst: 0:174.16.101.0/255.255.255.0:0  
SA: ref=3 options=110226 type=00 soft=0 mtu=1438 expire=39916/0B replaywin=2048 seqno=5 esn=0 replaywin_lastseq=00000005 itn=0 qat=0 hash_search_len=1  
life: type=01 bytes=0/0 timeout=42899/43200  
dec: spi=a41f202e esp=aes key=16 8a02875b80b884d961af227fe8b5cee ah=sha1 key=20 fc9760b79e79dbbeef630ec0c5dca74777976208  
enc: spi=431bcele esp=aes key=16 851117af24212da89e466d8bea9632bb ah=sha1 key=20 0807cc0af2dc4ea049a6b1a4af410ccc71e2156d  
dec: pkts/bytes=4/336, enc: pkts/bytes=4/608  
npu_flag=00 npu_rgwy=173.1.1.1 npu_lgwy=11.101.1.1 npu_solid=1 dec_npuid=0 enc_npuid=0  
run_tally=1 
```


4. Use a packet analyzer, or sniffer, to check the ESP packets:


No. Time Source Destination Protocol Length Info 10.000001 11.101.1.1 173.1.1.1 ESP 166 ESP (SPI=0x431bce1e) 2 0.000941 173.1.1.1 11.101.1.1 ESP 166 ESP (SPI=0xa41f202e) 3 1.000361 11.101.1.1 173.1.1.1 ESP 166 ESP (SPI=0xa431bce1e) 4 1.001073 173.1.1.1 11.101.1.1 ESP 166 ESP (SPI=0xa41f202e) 5 1.999801 11.101.1.1 173.1.1.1 ESP 166 ESP (SPI=0xa431bce1e) 6 2.000513 173.1.1.1 11.101.1.1 ESP 166 ESP (SPI=0xa41f202e) 7 3.000212 11.101.1.1 173.1.1.1 ESP 166 ESP (SPI=0x431bce1e)   
> Frame 1: 166 bytes on wire (1328 bits), 166 bytes captured (1328 bits)   
> Ethernet II, Src: Fortinet_ $^{12:6a:24}$ (70:4c:5:12:6a:24), Dst: Fortinet eb:c8:82 (08:5b:0e:eb:c8:82)   
> Internet Protocol Version 4, Src: 11.101.1.1, Dst: 173.1.1.1   
000 ... = Version: 4 .... .00 = Header Length: 20 bytes (5) Differentiated Services Field: 0xlc (DSCP: Unknown, ECN: Not-ECT) 000 1.. = Differentiated Services Codepoint: Unknown (7) .... ..00 = Explicit Congestion Notification: Not ECN-Capable Transport (O) Total Length: 152 Identification: 0x0500 (1280) > Flags: 0x000 Fragment offset: O Time to live: 62 Protocol: Encap Security Payload (50) Header checksum: 0xbc0 [validation disabled] [Header checksum status: Unverified] Source: 11.181.1.1 Destination: 173.1.1.1   
> Encapsulating Security Payload 

# Defining gateway IP addresses in IPsec with mode-config and DHCP

For an IPsec tunnel, the gateway IP address (giaddr) can be defined on a DHCP relay agent. Both IPv4 and IPv6 addresses are supported. An IPsec tunnel with mode-config and DHCP relay cannot specify a DHCP subnet range to the DHCP server. 

The DHCP server assigns an IP address based on the giaddr set on the IPSec phase1 interface and sends an offer to this subnet. The DHCP server must have a route to the specified subnet giaddr. 

# Example

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/bd56c82f369d6649770db9bb36b2dc3d72b88538062c1434c0b699267b3df05a.jpg)


# To define the gateway IP address on the DHCP relay server:

1. Configure the VPN IPsec phase1 interface: 

```txt
config vpn ipsec phase1-interface edit "ipv4" set type dynamic set interface "port2" set peertype any set net-device disable set modecfg enable set proposal des-md5 des-sha1 set dpd on-idle set dhgrp 5 set assign-ip-from dhcp set dhcp-ra-giaddr 11.11.11.1 set psksecret \*\*\*\*\*\*\* set dpd-retryinterval 60 next end 
```

IPv6 could also be configured: 

```txt
config vpn ipsec phase1-interface edit "ipv6" set type dynamic set interface "port2" set peertype any set net-device disable set modecfg enable set proposal des-md5 des-sha1 set dpd on-idle set dhgrp 5 set assign-ip-from dhcp set dhcp6-ra-linkaddr 2000:11:11:11::1 set psksecret \*\*\*\*\*\*\* set dpd-retryinterval 60 next end 
```

2. Enable DHCP proxy and configure the DHCP server IP address: 

```txt
config system settings set dhcp-proxy enable set dhcp-server-ip "10.1.1.1" end 
```

3. Repeat the above steps for FGT_C and subnet B. 

# Windows IKEv2 native VPN with user certificate

In this example, IKEv2 with Extensible Authentication Protocol – Transport Layer Security (EAP-TLS) using mutual certificate authentication is configured. Mutual certificate authentication means that both the client and server use certificates to identify themselves. EAP uses RADIUS, which is handled by the Network Policy Server (NPS) on the Windows server. Certificates are generated and distributed through Active Directory Certificate Services (AD CS). An additional certificate is used to identify the IPsec gateway. 

This example assumes that the following Windows server roles are installed and available: 

l NPS (RADIUS) 

l AD CS with a generated CA 

l Group Policy Management 

l DNS server 

It is also assumed that a connection is established between the NPS and FortiGate, and a DNS entry exists for the NPS that the FortiGate can resolve. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/53b990343f4c9a4ed9ed9f23dcd99773f134ff8c0220e5f4746bb7eee03ded9f.jpg)


# Certificates

The following certificates are required: 

l CA certificate for EAP-TLS to sign the client and server certificates. 

The CA certificate must be able to sign other certificates. It is created after AD CSs CA role installation. It is named lab-local-CA, as lab.local is the domain that is used in this example. The CA certificate is automatically installed on the server that is hosting the AD CS role. In this example, that server is also hosting the NPS and DNS server. 

The Key Usage specifies Certificate Signing. 

l Client certificate for EAP-TLS used by the windows client. 

The client certificate is stored in the personal user certificate store and is used to authenticate the user. The certificate has Client Authentication and a SAN of the user's FQDN, and is signed by the CA. The CA is stored in Current User $>$ Trusted Root Certification Authorities. 

l Server certificate for EAP-TLS used by the server providing RADIUS authentication. 

The NPS certificate must be in the hosting server's certificate store so that the NPS can access it. It has Server Authentication and a SAN DNS name to match the server's IP address. The user must use the FQDN to connect to the VPN. If the IP address that the name resolves to is used, the certificate will not be considered valid. 

l VPN certificate used to identify the FortiGate dialup gateway. 

The VPN certificate and private key are installed to the FortiGate using a CSR generated by the FortiGate 

# Configure the Windows server

The Windows server includes AD-CS, a RADIUS server, and a DNS server. 

After the AD CS role has been installed and configured, the CA is ready to sign certificates. 

Users and groups are defined first. The groups are configured to automatically receive certificates and relay membership to the FortiGate for granular access control through group matching in policies. 

RADIUS is used to authorize connecting users. The RADIUS server returns users' groups with the accessaccept response, to indicate to the FortiGate what groups the users belong to. 

# To create security groups and users:

1. Open Active Directory Users and Computers. 

2. Create two groups, Group1 and Group2. 

3. Create two users, User1 and User2. 

a. To ensure that the automatic enrollment process succeeds in subsequent steps, ensure that each users has an email address configured in the Email field under Properties $>$ General. 

4. Add User1 to Group1 and User2 to Group2. 

# To create a certificate template to enable automatic enrollment for the user groups:

1. Open Certification Authority. 

2. In the navigation pane, expand the new CA, right-click Certificate Template and click Manage. 

3. Configure a new certificate template: 

a. Right-click the User template and click Duplicate Template. 

b. On the General tab, enter a Template display name, such as User Auto Enroll. 

c. Enable Publish certificate in Active Directory and Do not automatically reenroll.... 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/e801cbc991dd67747064a0d17d1e4ec86d840d3fa50028d39ef23e0e05dc4b53.jpg)


d. Configure the remaining settings as required, then go to the Request Handling tab. 

e. Disable Allow private key to be exported and select Enroll subject without requiring any user input. 

f. On the Security tab, in Group or user name, click Add. 

g. Add Group1 and Group2. 

h. Select each group and, under Permissions, enable Read, Enroll, and Autoenroll. 

i. On the Extensions tab, click Application Policies then click Edit. 

j. Remove all of the policies expect for Client Authentication. 

k. Click OK then close the Certificate Templates console. 

4. In the navigation pane, right-click Certificate Template and click New $>$ Certificate Template to Issue. 

5. Select the new certificate template, User Auto Enroll, then click OK. 

# To create a group policy to enable automatic enrollment:

1. Open the Group Policy Management console. 

2. In the navigation pane, go to Forest:lab.local $>$ Domains $>$ lab.local, and then click Group Policy Objects. 

3. Click Action, and then click New. 

4. Set a Name for the new GPO then click OK. 

5. Right-click the new GPO and click Edit. 

6. In the Group Policy Management Editor navigation pane, go to User configuration $>$ Policies $>$ Windows Settings $>$ Security Settings $>$ Public Key Policies. 

7. In the content pane, double-click Certificate Services Client - Auto-Enrollment. 

8. Set Configuration Model to Enabled. 

9. Enable Renew expired certificates... and Update certificates.... 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/ce1b0a3e48e7ca107584f0b5a0ec5595a7cc6c556c29934afeae76ebc6601214.jpg)


10. Click OK. 

# To verify that users are receiving certificates:

1. Log into an endpoint with a domain user. 

2. On the server, open Certification Authority. 

3. Expand the CA and select Issued Certificates. 

4. Verify that the user logged into the endpoint is listed under Requested Name. You can also check the local user certificate store on the endpoint. 

# To generate and sign a CSR and import the signed certificate to the FortiGate:

1. On the FortiGate and go to System $>$ Certificates and click Create/Import $>$ Generate CSR. 

2. Configure the CSR: 

<table><tr><td>Certificate Name</td><td>vpn.lab.local</td></tr><tr><td>ID Type</td><td>Domain Name</td></tr><tr><td>Domain Name</td><td>vpn.lab.local</td></tr><tr><td>Subject Alternative Name</td><td>DNS:vpn.lab.local</td></tr></table>

3. Configure the remaining settings as required, then click OK. 

4. Download the CSR to a location that is accessible to the CA server, in this example: C:\CSR\ 

5. Sign the CSR with the previously created CA: 

a. Open the command prompt as an administrator and enter the following: 

certreq -submit -attrib "CertificateTemplate:WebServer" C:\CSR\vpn.lab.local.csr 

The Certification Authority List window opens. 

b. Select the CA and click OK. 

c. Save the signed certificate with a .cer file extension to a location that is accessible from the FortiGate. 

6. Import the signed certificate to the FortiGate: 

a. On the FortiGate, go to System $>$ Certificates and click Create/Import $>$ Certificate. 

b. Click Import Certificate. 

c. Set Type to Local Certificate. 

d. Click Upload and locate and select the signed certificate 

e. Click Create then click OK. 

# To configure network policies on the RADIUS server:

1. Open the Network Policy Server and, in the console tree, expand Policies. 

2. Right-click on Network Policies and click New. 

3. Enter a Policy name, such as VPN-Group1, then click Next. 

4. Under Condition description click Add: 

a. Select User Groups, then click Add. 

b. Click Add Groups. 

c. Enter the group name, Group1, click Check Names to confirm the group. 

d. Click OK in both windows. 

5. Click Next. 

6. Make sure that Access granted is selected, then click Next. 

7. On the Configure Authentication Methods page, click Add and add the EAP type Microsoft: Smart Care or other certificate. 

8. Edit the EAP type, select the previously generated certificate, then click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/43cdb6e4d403323ff5939513ce033f55aaca8e2387581a7cb76eb7efd9cb5a83.jpg)


9. Deselect all of the Less secure authentication methods then click Next. 

10. Configure constraints as needed, then click Next. 

11. On the Configure Settings page, under RADIUS Attributes, select Vendor Specific, then click Add: 

a. In the Attributes list, select Vendor-Specific, then click Add. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/10daa9447dcfe2453b3fb10ad92342584d407125b8ee95e76b66906aa47238c9.jpg)


b. In the Attribute Information window, click Add. 

c. In the Vendor-Specific Attribute Information window, enter the Vendor Code, 12356, and select Yes. It conforms. 

d. Click Configure Attribute and configure the following: 

Vendor-assigned attribute  1 number 

Attribute format String 

Attribute value Group 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/be2ab270b017813f9eb987ee887bdc491ab8e60e048d940e0ca5b49753197168.jpg)


e. Click OK on all three windows and on the Add Vendor Specific Attribute window click Close. 

12. Click Next. 

13. On the Completing New Network Policy page, review the configuration, then click Finish. 

14. Duplicate the policy for Group2, and call the new policy VPN-Group2. 

15. Reorder the policies so that VPN-Group1 and VPN-Group2 are one and two in the processing order. 

# To add the FortiGate as a RADIUS client:

1. Open the Network Policy Server and, in the console tree, expand RADIUS Clients and Servers. 

2. Right-click on RADIUS Clients and click New. 

3. Add the FortiGate as a RADIUS client: 

Friendly name 

FGT1 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/203fcd5de5573525c04a441b03619f1e408fd4476f2674308af9a74d8a8b435b.jpg)


4. Click OK. 

# To create a DNS entry for the VPN connection:

1. Open the DNS Manager. 

2. Go to DC > Forward Lookup Zones and select lab.local. 

3. Right click in the content pane and select New Host (A or AAAA). 

4. Enter the VPN name. The FQDN should be auto-filled with vpn.lab.local. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/338ed2f6ffc01309b1155d028e70a02f151c4f17bf00f63c9b5c040202855f7a.jpg)


5. Enter an IP address. 

6. Click Add Host. 

# Configure the FortiGate

An IPsec VPN tunnel is configured to connect to the NPS (RADIUS) server for EAP authentication. For information about IPsec VPN, see IPsec VPN on page 2583. 

A RADIUS server is added to relay VPN authentication requests to the NPS server. For information about RADIUS servers, see RADIUS servers on page 3243. 

Three groups are created that point to the RADIUS server for authentication: one group each for user group Group1, user group Group2, and the remote server. For information about groups, see User groups on page 3203. 

Three firewall policies are created to test the functionality of the three user groups (see Policies on page 1685): 

l Policy 1 allows VPN clients to communicate with each other. 

l Policy 2 allows VPN clients in the Group1 user group to communicate with Server1 and Server3. 

l Policy 3 allows VPN clients in the Group2 user group to communicate with Server1 and Server2. 

# To configure IPsec VPN in the GUI:

1. Go to VPN > IPsec Wizard. 

2. Enter a name for the VPN, such as VPN1. 

3. Set Template type to Custom, then click Next. 

4. In the Network section, configure the following: 

<table><tr><td>Remote Gateway</td><td>Dialup User</td></tr><tr><td>Interface</td><td>port1</td></tr><tr><td>Mode Config</td><td>Enable</td></tr><tr><td>Assign IP From</td><td>Range</td></tr><tr><td>Client Address Range</td><td>10.58.58.1-10.58.58.10</td></tr><tr><td>DNS Server</td><td>192.168.1.100</td></tr><tr><td>Enable IPv4 Split Tunnel</td><td>Enable</td></tr><tr><td>Accessible Networks</td><td>Select the networks that VPN users will have access to.</td></tr></table>

5. In the Authentication section, configure the following: 

<table><tr><td>Method</td><td>Signature</td></tr><tr><td>Certificate Name</td><td>vpn.lab.local</td></tr><tr><td>Version</td><td>2</td></tr><tr><td>Accept Types</td><td>Any peer ID</td></tr></table>

6. In the Phase 1 Proposal section, configure the following: 

Encryption / Authentication AES128 / SHA256 

```txt
Encryption / Authentication AES256 / SHA256  
Encryption / Authentication AES128 / SHA1  
Diffie-Hellman Groups 14, 5, 2  
Local ID vpn.lab.local 
```

7. In the Phase 2 Selectors section, configure the following: 

```txt
Local Address Named Address - all   
Remote Address Named Address - all   
Encryption / Authentication AES128 / SHA256   
Encryption / Authentication AES256 / SHA256   
Encryption / Authentication AES128 / SHA1   
Enable Perfect Forward Disable Secrecy (PFS)   
Autokey Keep Alive Enable 
```

8. Enable EAP settings in the CLI: 

```txt
config vpn ipsec phase1-interface edit VPN1 set eap enable set eap-identity send-request next end 
```

# To configure IPsec VPN in the CLI:

```txt
config vpn ipsec phase1-interface edit "VPN1" set type dynamic set interface "port1" set ike-version 2 set authmethod signature set peertype any set net-device disable set modecfg enable set ipv4-dns-server1 192.168.1.100 set proposal aes128-sha256 aes256-sha256 aes128-sha1 set localid "vpn.lab.local" set dpd on-idle set dhgrp 14 5 2 set eap enable set eap-identity send-request set certificate "vpn.lab.local" set vpn-start-ip 10.58.58.1 set vpn-end-ip 10.58.58.10 
```

```txt
set ipv4-split-include "10/8_net" set dpd-refryinterval 60 next   
end   
config vpn ipsec phase2-interface edit "VPN1" set phase1name "VPN1" set proposal aes128-sha256 aes256-sha256 aes128-sha1 set pfs disable set keepalive enable set src-addr-type name set dst-addr-type name set src-name "all" set dst-name "all" next   
end 
```

# To add the RADIUS server in the GUI:

1. Go to User & Authentication $>$ RADIUS Servers and click Create New. 

2. Enter a name for the server, such as NPS. 

3. Enter the Primary Server IP/Name and Secret. 

The Test User Credentials option will not work, as it does not use certificates for the test. 

4. Click OK. 

# To add the RADIUS server in the CLI:

```txt
config user radius edit "NPS" set server <ip> set secret \*\*\*\*\*\*\* next end 
```

# To configure the user groups in the GUI:

1. Go to User & Authentication $>$ User Groups and click Create New. 

2. Enter a name for the group, such as Group1. 

3. In the Remote Groups table, click Add: 

a. Set Remote Server to the just created RADIUS server, NPS. 

b. Set Groups to Specify and enter Group1. 

c. Click OK. 

4. Click OK. 

5. Create a second group called Group2 with the same Remote Server and Group Name set to Group2. 

6. Create a third group called RADIUS with the same Remote Server but no Group Name. 

# To configure the user groups in the CLI:

```tcl
config user group  
edit "Group1"  
set member "NPS"  
config match  
edit 1  
set server-name "NPS"  
set group-name "Group1"  
next  
end  
next  
edit "Group2"  
set member "NPS"  
config match  
edit 1  
set server-name "NPS"  
set group-name "Group2"  
next  
end  
next  
edit "RADIUS"  
set member "NPS"  
next 
```

# To configure the policies in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Configure policy 1: 

<table><tr><td>Name</td><td>VPN-VPN</td></tr><tr><td>Incoming Interface</td><td>VPN1</td></tr><tr><td>Outgoing Interface</td><td>VPN1</td></tr><tr><td>Source</td><td>all, RADIUS</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>NAT</td><td>Disable</td></tr></table>

3. Click OK. 

4. Click Create New again and configure policy 2: 

<table><tr><td>Name</td><td>VPN Group1</td></tr><tr><td>Incoming Interface</td><td>VPN1</td></tr></table>

<table><tr><td>Outgoing Interface</td><td>Server1, Server3</td></tr><tr><td>Source</td><td>all, Group1</td></tr><tr><td>Destination</td><td>10.10.0.1, 10.10.0.3</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>NAT</td><td>Disable</td></tr></table>

5. Click OK. 

6. Click Create New again and configure policy 3: 

<table><tr><td>Name</td><td>VPN Group2</td></tr><tr><td>Incoming Interface</td><td>VPN1</td></tr><tr><td>Outgoing Interface</td><td>Server1, Server2</td></tr><tr><td>Source</td><td>all, Group2</td></tr><tr><td>Destination</td><td>10.10.0.1, 10.10.0.2</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>NAT</td><td>Disable</td></tr></table>

7. Click OK. 


To configure the policies in the CLI:


```tcl
config firewall policy   
edit1 set name"VPN-VPN" set srcintf"VPN1" set dstintf"VPN1" set action accept set srcaddr"all" "RADIUS" set dstaddr"all" set schedule"always" set service"ALL" set nat disable   
next   
edit2 set name"VPNGroup1" set srcintf"VPN1" set dstintf"Server1" "Server3" set action accept set srcaddr"all" "Group1" set dstaddr"10.10.0.1" "10.10.0.3" set schedule"always" set service"ALL" 
```

```ruby
set nat disable   
next   
edit 3 set name "VPN Group2" set srcintf "VPN1" set dstintf "Server1" "Server2" set action accept set srcaddr "all" "Group2" set dstaddr "10.10.0.1" "10.10.0.2" set schedule "always" set service "ALL" set nat disable   
next   
end 
```

# Configure the Windows client

The configuration is done on a Windows 10 Enterprise endpoint. 

# To add VPN connection and configure a VPN interface:

1. Open the Settings page and go to Network & Internet $>$ VPN. 

2. Click Add a VPN connection. 

3. Configure the following: 

<table><tr><td>VPN provider</td><td>Windows (built-in)</td></tr><tr><td>Connection name</td><td>vpn.lab.local</td></tr><tr><td>Server name or address</td><td>vpn.lab.local</td></tr><tr><td>VPN type</td><td>IKEv2</td></tr><tr><td>Type of sign-in info</td><td>Certificate</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/99d11087eb442b074be7d897be4321753a9275f3236dab27443a8e901b963574.jpg)


4. Click Save. 

5. Go to Network & Internet > Status and, under Advanced network settings, click Change adapter options. 

6. Select the VPN connection then click Change settings of this connection, or right-click on the connection and select Properties: 

a. Go to the Security tab and, in the Authentication section, click Properties. 

b. Select Use a certificate on this computer and enable Use simple certification selection. 

c. Enable Verify the server's identity by validating the certificate. 

d. Optionally, enable Connect to these servers and enter your NPS server's FQDN, in this case DC.lab.local. 

e. In the Trusted Root Certificate Authorities list, select the CA lab-local-CA. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/e1d0548ce2ff9091ee805694371713a98c3cefe1bb23c178a07a48e4dfab66c8.jpg)


f. Click OK, then click OK again. 

# To test the connection:

1. Log in to the Windows endpoint as user1. 

2. Open the network settings and connect to the vpn.lab.local VPN. 

3. Ping each of the three servers to confirm that you can connect to server1 (10.10.0.1) and server3 (10.10.0.3), but not server2 (10.10.0.2). 

4. Log out of the Windows endpoint, then log back in as user2. 

5. Open the network settings and connect to the vpn.lab.local VPN. 

6. Ping each of the three servers to confirm that you can connect to server1 (10.10.0.1) and server2 (10.10.0.2), but not server3 (10.10.0.3). 

# IPsec IKE load balancing based on FortiSASE account information

The FortiGate device ID is carried by the IKEv2 message NOTIFY payload when it is configured. 

```txt
config vpn ipsec phase1-interface edit <name> set dev-id-notification enable set dev-id <string> next end 
```

This device ID configuration is required when the FortiGate is configured as a secure edge LAN extension for FortiSASE. It allows FortiSASE to distribute IKE/IPsec traffic according to the FortiGate device ID to achieve load balancing. 

# Example

In this example, a FortiGate SD-WAN is configured, which acts as a secure edge. FortiSASE ensures secure internet access for users in the local network behind the FortiGate and allows other FortiSASE remote users with secure private access to private resources behind the FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/60dc1ea160e50aa11c7f45bf7401d04c293d0f6254aa8d83499243052ddeb22f.jpg)


# To configure FortiGate A (FGT-A):

1. Configure the IPsec phase 1 settings: 

```batch
config vpn ipsec phase1-interface edit "ul-port1" set interface "port1" set Ike-version 2 set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set localid "peerid-UNshTwclQ22UNWqk0UwYtCQntVhujrxAdyMG0qRsGVkx9mM8ksdaRZOF" set dpd on-idle set comments "[FGCONN] Do NOT edit. Automatically generated by extension controller." set dev-id-notification enable set dev-id "FGT_A" set remote-gw 172.16.200.2 set psksecret \*\*\*\*\*\* next end 
```

2. Verify that the IPsec tunnel is established: 

# diagnose vpn tunnel list   
list all ipsec tunnel in vd 3   
name=ul-port1 ver=2 serial=3 172.16.200.1:0->172.16.200.2:0 tun_id=172.16.200.2 tun_ id6=:172.16.200.2 dst_mtu=1500 dpd-link=on weight=1   
bound_if=19 lgwy-static/1 tun=intf mode $\equiv$ auto/1 encaps $\equiv$ none/552 options[0228]=npu frag-rfc run_ state $=$ 0 role $\equiv$ primary acceptTraffic $\equiv$ 1 overlay_id $=$ 0   
proxyid_num=1 child_num $\equiv$ 0 refcnt=4 ilast=0 olast $\equiv$ 0 ad=/0   
stat: rxp=2689 txp=7115 rxb=278520 txb=617095   
dpd: mode $\equiv$ on-idle on=1 idle $=$ 20000ms retry $=$ 3 count $=$ 0 seqno $=$ 1   
natt: mode $\equiv$ none draft $=$ 0 interval $=$ 0 remote_port $=$ 0   
fec: egress $=$ 0 ingress $=$ 0   
proxyid $\equiv$ ul-port1 proto $=$ 0 sa=1 ref=3 serial=1   
src: 0:10.252.0.2-10.252.0.2:0   
dst: 0:10.252.0.1-10.252.0.1:0   
SA: ref=6 options=10226 type $\equiv$ 00 soft $\equiv$ 0 mtu=1438 expire $\equiv$ 41281/OB replaywin=2048 seqno=1bca esn $\equiv$ 0 replaywin_lastseq $\equiv$ 00000a80 qat $\equiv$ 0 rekey $\equiv$ 0 hash_search_len=1   
life: type $=$ 01 bytes $=$ 0/0 timeout $=$ 42897/43200   
dec: spi $\equiv$ acf1fOfc esp=aes key $=$ 16 97d75ba10fbc904f14ce4a4caf8b4148 ah $\equiv$ sha1 key $=$ 20 4ab706602068f9590314c4b16f53130a8011f410   
enc: spi $\equiv$ ca8de5Ob esp=aes key $=$ 16 8185ec9d2ecbb1d157663a6c199fc998 ah $\equiv$ sha1 key $=$ 20 9430df55054152ab88e7372a322aad8f87688614   
dec: pkts/bytes $=$ 2690/278560, enc: pkts/bytes $=$ 14227/1632503   
npu_flag $=$ 03 npu_rgwy $=$ 172.16.200.2 npu_lgwy $=$ 172.16.200.1 npu_solid $=$ 2 dec_npuid $=$ 2 enc_npuid $=$ 2 run_tally $=$ 0 

3. Perform a packet capture of IPsec traffic (Wireshark is used in this example) and locate the initiator request IKE packet's NOTIFY message (type 61699). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/02b32dde5dad55f88ac8cb6086329b220b574772ebee2c8e789f22b1433087d6.jpg)


# IPsec SA key retrieval from a KMS server using KMIP

In environments that require centralized management of cryptographic keys where no key derivations or algorithmic operations are allowed on edge devices (such as the FortiGate), they will deploy a Key Management Services (KMS) server cluster to generate and manage all cryptographic keys. Then, the Key Management Interoperability Protocol (KMIP) is used on the edge devices to locate the KMS server, create keys if they do not exist, and retrieve keys to be used for securing these edge devices. 

FortiGates have a KMIP client that sends KMIP requests to locate the Key Management Services (KMS) server, creates keys if they do not exist on the KMS server, and retrieves keys from the KMS server to use as IPsec security association (SA) keys for IKEv2 only. 

This feature allows the FortiGate to offload the task of generating IPsec SA keys to a KMS server, regardless of specific IPsec VPN topologies with a FortiGate, when the administrator has the requirement to centralize cryptographic keys management in a KMS server. 

The FortiGate's integrated KMIP client also supports the following: 

l If the KMS server is unavailable, then the FortiGate continues to use the previous keys to avoid a network blackout. 

l ADVPN configurations for the hub and spoke, so that shortcuts between two spokes will use their own encryption keys retrieved from the KMS server. 

l Multiple tunnels between the same tunnel endpoints using multiple VRFs. 


To configure the KMIP server:


```txt
config vpn_kmip-server  
edit <KMS_server_ID>  
    config server-list  
    edit <ID>  
    set server <server_IP>  
    set cert <string>  
    next  
    end  
    set username <username_defined_on_KMS_server>  
    set password <password>  
    next  
end 
```


To apply the KMS server in the phase 1 interface settings:


```txt
config vpn ipsec phase1-interface edit <name> set kms <KMS_server_ID> next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/9b41ac54cd399499f71fba422fc569a33bc9c2fe75006648226d9252cb730601.jpg)


IPsec tunnels will not be established if a FortiGate VPN peer does not support KMS, or has not configured kms <KMS_server_ID> in config vpn ipsec phase1-interface. 

The following diagnostic commands have been added: 

l get vpn ike kms-keys 

l diagnose debug application kmipd -1 

l execute kmip {create | destroy | get | locate | rekey} <parameter> 

# Example

In this example, there is a topology with an ADVPN hub FortiGate and two spoke FortiGates. There is a cluster or three KMS server VMs (172.16.200.221, 172.16.200.222, and 172.16.200.223) that operates in round-robin mode. The testuser1_Cert certificate is issued by the KMS server, and the testuser1 user is defined on the KMS server. Authentication to the KMS server by the KMIP client requires both a certificate and a password. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/91cf1b6616ada054334121231c3871e99c1af3fec085df7d372ff6aa3aea7d88.jpg)


The Hub FortiGate acting as the responder will try to locate keys on the KMS server first. If they do not exist, the FortiGate requests to create new keys on KMS server. The responder sends the keys’ names to the Spoke1 and Spoke2 FortiGates acting as the initiators using IKE messages, and these initiators locate and retrieve keys from KMS server using the keys’ names. The keylifeseconds parameter in phase 2 defines how often the FortiGate will try to synchronize local keys to those on the KMS server. 

The keys are retrieved from the KMS server and used as IPsec SA keys in IPsec tunnels. The key format used is: [IDi/r]-[IDr/i]-[phase2name]-ENC/AUTH-[keyalg]-[keylen]. 

First, this example focuses on the Hub FortiGate and the IPsec VPN connection between the Spoke1 and Hub FortiGate. Second, this example focuses on the spoke-to-spoke tunnel, also known as a shortcut tunnel or shortcut, which is established when traffic flows between the Spoke1 and Spoke2 FortiGates. 

# To configure IPsec SA key retrieval from a KMS server on the Hub FortiGate:

1. Configure the KMIP server: 

```tcl
config vpn_kmip-server
edit "KMS_server"
config server-list
edit 1
set server "172.16.200.221"
set cert "testuser1_Cert"
next
edit 2
set server "172.16.200.222"
set cert "testuser1_Cert"
next
edit 3
set server "172.16.200.223"
set cert "testuser1_Cert"
next
end
set username "testuser1"
set password*****
next
end 
```

2. Configure the IPsec VPN phase 1 settings: 

```txt
config vpn ipsec phase1-interface edit "hub" set type dynamic set interface "port2" set ike-version 2 set authmethod signature set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set add-route disable set dpd on- idle set auto-discovery-sender enable set kms "KMS_server" set certificate "Fortinet_Factory_Backup" set dpdRetryinterval 60 next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/228b01918c1fec39d7b99b1cf4b160e33beb8b0671d97a290343b1cac8eb59f5.jpg)


This feature is only supported in IKEv2. The localid is required in the phase 1 settings when using the PSK authentication method. 

3. Configure the IPsec VPN phase 2 settings: 

```txt
config vpn ipsec phase2-interface edit "hub" set phase1name "hub" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set keylifecseconds 7200 next end 
```

# To verify the IPsec configuration and tunnel between the Hub and Spoke1 FortiGates:

1. Verify the tunnel state on the Hub: 

Hub # diagnose vpn tunnel list   
list all ipsec tunnel in vd 0   
name=hub ver=2 serial=1 172.16.200.4:0->0.0.0.0:0 tun_id=10.0.0.1 tun_id6 $\equiv$ :10.0.0.1 dst_mtu=0 dpd-link=on weight=1   
bound_if=10 lgwy=static/1 tun=intf mode=dialup/2 encaps=none/552 options[0228]=npu frag-rfc   
role=primary acceptTraffic $=$ 1 overlay_id $=$ 0   
proxyid_num $=$ 0 child_num $=$ 2 refcnt $=$ 4 ilast $=$ 42965007 olast $=$ 42965007 ad $=$ /0   
stat: rxp $=$ 980 txp $=$ 1980 rxb $=$ 125003 txb $=$ 123108   
dpd:mode=on-idle on $=$ 0 idle $=$ 60000ms retry $=$ 3 count $=$ 0 seqno $=$ 0   
natt:mode=none draft $=$ 0 interval $=$ 0 remote_port $=$ 0   
fec: egress $=$ 0 ingress $=$ 0 

```txt
run_tally \(= 0\)   
name \(\equiv\) hub_0 ver \(= 2\) serial \(= 10\) 172.16.200.4:0->172.16.200.1:0 tun_id \(= 10\) 10.10.2 tun_ id6:10.0.0.16 dst_mtu \(= 1500\) dpd-link \(=\) on weight \(= 1\)   
bound_if \(= 10\) lgwy \(\equiv\) static/1 tun \(\equiv\) intf mode \(\equiv\) dial_inst/3 encap \(\equiv\) none/74408 options[122a8] \(\equiv\) npu rgwy- chg frag-rfc run_state \(= 0\) role \(\equiv\) primary acceptTraffic \(\equiv 1\) overlay_id \(= 0\)   
parent \(\equiv\) hub index \(= 0\)   
proxyid_num \(= 1\) child_num \(= 0\) refcnt \(= 5\) ilast \(= 6\) olast \(= 6\) ad \(s / 1\)   
stat: rxp \(= 21\) txp \(= 39\) rxb \(= 2644\) txb \(= 2389\)   
dpd: mode \(\equiv\) on-idle on \(= 1\) idle \(= 60000ms\) retry \(= 3\) count \(= 0\) seqno \(= 1\)   
natt: mode \(\equiv\) none draft \(= 0\) interval \(= 0\) remote_port \(= 0\)   
fec: egress \(= 0\) ingress \(= 0\)   
proxyid \(\equiv\) hub proto \(= 0\) sa \(= 1\) ref \(= 3\) serial \(= 1\) ads src: 0:0.0.0.0-255.255.255.255:0 dst: 0:0.0.0.0-255.255.255.255:0 SA: ref \(= 6\) options \(= 826\) type \(= 00\) soft \(= 0\) mtu \(= 1438\) expire \(= 6673 / 0B\) replaywin \(= 2048\) seqno \(= 15\) esn \(= 0\) replaywin_lastseq \(= 00000002\) qat \(= 0\) rekey \(= 0\) hash_search_len \(= 1\) life: type \(= 01\) bytes \(= 0 / 0\) timeout \(= 7191 / 7200\) dec: spi \(\equiv\) 628d1814 esp \(\equiv\) aes key \(= 16\) 5dadd8d3568eab7c3f259349dc64039 ah \(\equiv\) sha1 key \(= 20\) e66of491b8o2cfcdcbd0d737942bea2e853dac8d enc: spi \(\equiv\) 471dfe2e esp \(\equiv\) aes key \(= 16\) 1de4b8eaccaa792e0934fbd9f933a6a ah \(\equiv\) sha1 key \(= 20\) 1fa244d3971b4d4df59b8d7b3655a1b77f8e65af dec: pkts/bytes \(= 22 / 2696,\) enc: pkts/bytes \(= 59 / 4949\) npu_flag \(\equiv 03\) npu_rgwy \(\equiv 172.16.200.1\) npu_lgwy \(\equiv 172.16.200.4\) npu_solid \(\equiv e\) dec_npuid \(\equiv 1\) enc_npuid \(\equiv 0\)   
name \(\equiv\) hub_1 ver \(= 2\) serial \(= f\) 172.16.200.4:0->172.16.200.3:0 tun_id \(= 10.10.10.3\) tun_id6::::10.0.0.15 dst_mtu \(\equiv\) 1500 dpd-link \(\equiv_{\cdot}\) on weight \(\equiv 1\)   
bound_if \(\equiv\) 1O lgwy \(\equiv\) static/1 tun \(\equiv\) intf mode \(\equiv\) dial_inst/3 encaps \(\equiv\) none/744O8 options[122a8] \(\equiv\) npu rgwy- chg frag-rfc run_state \(= 0\) role \(\equiv\) primary acceptTraffic \(\equiv 1\) overlay_id \(= 0\)   
parent \(\equiv\) hub index \(= 1\)   
proxyid_num \(\equiv 1\) child_num \(\equiv 0\) refcnt \(= 5\) ilast \(= 2\) olast \(= 2\) ad \(s / 1\)   
stat: rxp \(= 21\) txp \(= 43\) rxb \(= 2615\) txb \(= 2718\)   
dpd: mode \(\equiv\) on-idle on \(= 1\) idle \(= 60000ms\) retry \(= 3\) count \(= 0\) seqno \(= 1\)   
natt: mode \(\equiv\) none draft \(\equiv 0\) interval \(= 0\) remote_port \(\equiv 0\)   
fec: egress \(\equiv 0\) ingress \(\equiv 0\)   
proxyid \(\equiv\) hub proto \(\equiv 0\) sa \(= 1\) ref \(= 3\) serial \(| = 1\) ads src: O:O.O.O.O-255.255.255:O dst: O:O.O.O.O-255.255.255:O SA: ref \(= 6\) options \(\coloneqq +826\) type \(\coloneqq +\infty\) mtu \(\coloneqq +\infty\) expire \(\coloneqq +6665 / O B\) replaywin \(\coloneqq +2048\) seqno \(= 17~\mathrm{esn} = 0~\mathrm{replaywin\_lastseq} = 0\bullet 0\bullet 0\bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet \bullet : = -\infty ,\infty ,\infty ,\infty ,\infty ,\infty ,\infty ,\infty ,\infty ,\infty ,\infty ,\infty ,\infty ,\infty ,\infty ,\infty ,\infty ,\infty ,\infty ,\infty ,\infty ,\infty ,\infty ,\infty ,\infty ,\infty .\\) dec: spi =628d1813 esp=aes key \(= 16~5fcca9194ced21b0a586a8fd7a27cbf7\( ah \)\equiv$ sha1 key \(= 20~6d6d9dc77d5af89f062927c4d4695d404df1ffe3\( enc: spi =8d568113 esp=aes key \(= 16~2006f323b760238048fcd6f7783b0a04\( ah \)\equiv$ sha1 key \(= 20~bd6db68eeo35088f35174b2b5c58a51fbbe3f5b5 dec: pkts/bytes \(= 22 / 2686,\) enc: pkts/bytes \(= 65 / 5566\( npu_flag = O npu_rgwy = O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O 
```

2. Verify the KMS keys for the VPN tunnel between the Hub and Spoke1: 

```txt
Hub # get vpn ike kms-keys  
vd: root/0  
name: hub_1  
addr: 172.16.200.4:500 -> 172.16.200.3:500  
phase2  
name: hub  
server: "KMS_server"  
spi: 628d1813  
enc  
keyname: "Spoke2-hub-hub-ENC-AES-16"  
key: 5fcca9194ced21b0a586a8fd7a27cbf7  
auth  
keyname: "Spoke2-hub-hub-AUTH-SHA1-20"  
key: 6d6d9dc77d5af89f062927c4d4695d404df1ffe3  
spi: 8d568113  
enc  
keyname: "hub-Spoke2-hub-ENC-AES-16"  
key: 2006f323b760238048fcd6f7783b0a04  
auth  
keyname: "hub-Spoke2-hub-AUTH-SHA1-20"  
key: bd6db68ee035088f35174b2b5c58a51fbbe3f5b5 
```

```txt
vd: root/0   
name: hub_0   
addr: 172.16.200.4:500 -> 172.16.200.1:500   
phase2   
name: hub   
server: "KMS_server"   
spi: 628d1814 enc keyname:"Spoke1-hub-hub-ENC-AES-16" key: 5dad0d8d3568eab7c3f259349dc64039 auth keyname:"Spoke1-hub-hub-AUTH-SHA1-20" key: e660f491b80b2cfdcdb0d737942bea2e853dac8d spi: 471dfe2e enc keyname:"hub-Spoke1-hub-ENC-AES-16" key: 1de4b8e8accaa792e0934fbd9f933a6a auth keyname:"hub-Spoke1-hub-AUTH-SHA1-20" key: 1fa244d3971b4d4df59b8d7b3655a1b77f8e65af 
```

3. Verify the IKE and KMIP debug messages on both FortiGates: 

```txt
diagnose debug application ike -1 # diagnose debug application kmipd -1 
```

a. For the responder FortiGate, Hub: 

ike 0: comes 172.16.200.1:500->172.16.200.4:500,ifindex $= 10$ ,vrf $= 0$ ...   
ike 0: IKEv2 exchange $\equiv$ AUTH id $=$ 6e99ee7fd238b462/82e575f08b93f44c:00000001 len $= 708$ ike 0:hub:537: encrypted fragment 3 of 3 queued   
ike 0:hub:537: reassembled fragmented message   
ike 0:hub:537: responder received AUTH msg   
ike 0:hub:537: processing notify type INITIAL CONTACT   
ike 0:hub:537: processing notify type INTERFACE_ADDR4   
ike 0:hub:537: INTERFACE-ADDR4 10.10.10.2   
ike 0:hub:537: processing notify typeMESSAGE_ID_SYNCSupported   
ike 0:hub:537: processing notify type KMS SUPPORT   
...   
ike 0:hub:hub: sending kmip locate request: id $= 4321$ username $\equiv$ Spoke1-hub-hub-ENC-AES-16   
ike 0:hub:hub: sending kmip locate request: id $= 4322$ username $\equiv$ hub-Spoke1-hub-ENC-AES-16   
ike 0:hub:hub: sending kmip locate request: id $= 4323$ username $\equiv$ Spoke1-hub-hub-AUTH-SHA1-20   
ike 0:hub:hub: sending kmip locate request: id $= 4324$ username $\equiv$ hub-Spoke1-hub-AUTH-SHA1-20   
...   
ike 0:hub:hub: sending kmip create request: id $= 4328$ username $\equiv$ hub-Spoke1-hub-AUTH-SHA1-20   
keyalg $= 7$ keylen $= 160$ kmip_tskResp_finalizer()-365: server-KMS_server, vfid-0, cur_total-4, batch_count-4   
kmip_free_tsk()-144: Freeing tsk pid $= 6487$ , job_id $= 4321$ , seq $= 4321$ kmip_free_tsk()-144: Freeing tsk pid $= 6487$ , job_id $= 4322$ , seq $= 4322$ kmip_free_tsk()-144: Freeing tsk pid $= 6487$ , job_id $= 4323$ , seq $= 4323$ kmip_free_tsk()-144: Freeing tsk pid $= 6487$ , job_id $= 4324$ , seq $= 4324$ ...   
kmipd_op_create_req_check()-35: New tsk for 'KMS_server', op-create, vfid-0, pid-6487, job_id-4325, name-'Spoke1-hub-ENC-AES-16'   
kmip_new_tsk()-131: New tsk pid $= 6487$ , job_id $= 4325$ , seq $= 4325$ ...   
kmipd_op_create_req_check()-35: New tsk for 'KMS_server', op-create, vfid-0, pid-6487, job_id-4326, name-'Hub-Spoke1-hub-ENC-AES-16'   
kmip_new_tsk()-131: New tsk pid $= 6487$ , job_id $= 4326$ , seq $= 4326$ ...   
kmipd_op_create_req_check()-35: New tsk for 'KMS_server', op-create, vfid-0, pid-6487, job_id-4327, name-'Spoke1-hub-AUTH-SHA1-20'   
kmip_new_tsk()-131: New tsk pid $= 6487$ , job_id $= 4327$ , seq $= 4327$ ...   
kmipd_op_create_req_check()-35: New tsk for 'KMS_server', op-create, vfid-0, pid-6487, job_id-4328, name-'Hub-Spoke1-hub-AUTH-SHA1-20'   
kmip_new_tsk()-131: New tsk pid $= 6487$ , job_id $= 4328$ , seq $= 4328$ ...   
kmip_send-reply()-32: Sending 28 data. Job_id-4332 ret-0   
ike KMIP response received: id $= 4332$ ret $= 0$ ike 0:hub:hub processing kmip get-response   
ike 0:hub:hub received KMS keys 4/4   
...   
ike 0:hub: adding new dynamic tunnel for 172.16.200.1:500   
ike 0:hub_0: tunnel created tun_id 10.10.10.2/:::10.0.0.12 remote_location O.0.0.0   
ike O:hub_0 added new dynamic tunnel for 172.16.200.1:500   
ike O:hub_0 :established IKE SA 709d9a9eb5b5a48/01afbbcfa47c1459   
ike O:hub_0 :auto-discovery sender 

```txt
ike 0:hub_0:539: auto-discovery 1  
ike 0:hub_0:539: check peer route: if_addr4_rcvd=1, if_addr6_rcvd=0, mode_cfg=0  
ike 0:hub_0:539: update peer route 0.0.0.0 -> 10.10.10.2  
ike 0:hub_0:539: processing INITIAL-CONTACT  
ike 0:hub_0: flushing  
ike 0:hub_0: flushed  
ike 0:hub_0:539: processed INITIAL-CONTACT  
ike 0:hub_0:539: local cert, subject='hub', issuer='support'  
ike 0:hub_0:539: local CA cert, subject='support', issuer='support'  
ike 0:hub_0:539: add INTERFACE-ADDR4 10.10.10.1  
ike 0:hub_0:hub: added KMS_KEY payloads  
ike 0:hub_0:539:hub:1085: replay protection enabled  
ike 0:hub_0:539:hub:1085: set sa life soft seconds=7190.  
ike 0:hub_0:539:hub:1085: set sa life hard seconds=7200.  
ike 0:hub_0:539:hub:1085: IPsec SA selectors #src=1 #dst=1  
ike 0:hub_0:539:hub:1085: src 0 7 0:0.0.0.0-255.255.255.255:0  
ike 0:hub_0:539:hub:1085: dst 0 7 0:0.0.0.0-255.255.255:0  
ike 0:hub_0:539:hub:1085: add dynamic IPsec SA selectors  
ike 0:hub_0:539:hub:1085: added dynamic IPsec SA proxies, new serial 1  
ike 0:hub_0:539:hub:1085: tunnel 2 of VDOM limit 0/0  
ike 0:hub_0:539:hub:1085: add IPsec SA: SPIs=628d180e/471dfe29  
ike 0:hub_0:539:hub:1085: IPsec SA dec spi 628d180e key  
16:5DADD8D3568EAB7C3F259349DC64O39 auth 20:E660F491B8O2CFDCDBD0D737942BEA2E853DAC8D  
ike 0:hub_0:539:hub:1085: IPsec SA enc spi 471dfe29 key  
16:1DE4B8E8ACCAA792E0934FBD9F933A6A auth 20:1FA244D3971B4D4DF59B8D7B3655A1B77F8E65AF  
ike 0:hub_0:539:hub:1085: added IPsec SA: SPIs=628d18Oe/471dfe29  
ike 0:hub_0:tunnel up event  
ike 0:hub_0:539:hub:1085:sending SNMP tunnel UP trap 
```

b. For the initiator FortiGate, Spoke1: 

```txt
ike 0:spoke1: schedule auto-negotiate  
ike 0:spoke1:spoke1: initiator received KMS_KEY: "Spoke1-hub-hub-ENC-AES-16" "hub-Spoke1-hub-ENC-AES-16" "Spoke1-hub-hub-AUTH-SHA1-20" "hub-Spoke1-hub-AUTH-SHA1-20"  
...  
ike 0:spoke1:spoke1: sending kmp locate request: id=77 username=Spoke1-hub-hub-ENC-AES-16  
ike 0:spoke1:spoke1: sending kmp locate request: id=78 username=hub-Spoke1-hub-ENC-AES-16  
ike 0:spoke1:spoke1: sending kmp locate request: id=79 username=Spoke1-hub-hub-AUTH-SHA1-20  
ike 0:spoke1:spoke1: sending kmp locate request: id=80 username=hub-Spoke1-hub-AUTH-SHA1-20  
...  
kmpd_oplocate_req_check()-48: New tsk for 'KMS_server', op-locate, vfid-0, pid-3341, job_id-78, name-'hub-Spoke1-hub-ENC-AES-16'  
kmp_new_tsk()-131: New tsk pid=3341, job_id=78, seq=78  
...  
kmpd_oplocate_req_check()-48: New tsk for 'KMS_server', op-locate, vfid-0, pid-3341, job_id-79, name-'Spoke1-hub-hub-AUTH-SHA1-20'  
kmp_new_tsk()-131: New tsk pid=3341, job_id=79, seq=79  
...  
kmpd_oplocate_req_check()-48: New tsk for 'KMS_server', op-locate, vfid-0, pid-3341, job_id-80, name-'hub-Spoke1-hub-AUTH-SHA1-20' 
```

```txt
kmp_new_tsk()-131: New tsk pid=3341, job_id=80, seq=80  
...  
kmpd_oplocate_req_check()-48: New tsk for 'KMS_server', op-locate, vfid-0, pid-3341, job_id-77, name-'Spoke1-hub-hub-ENC-AES-16'  
kmp_new_tsk()-131: New tsk pid=3341, job_id=77, seq=77  
...  
kmpd_op_get_req_check()-35: New tsk for 'KMS_server', op-get, vfid-0, pid-3341, job_id-81, keyid-'a98f50b20bfe4037a7c47283eef578e61b474bf3829f45beb4a6c972c31a5d63'  
kmp_new_tsk()-131: New tsk pid=3341, job_id=81, seq=81  
...  
kmpd_op_get_req_check()-35: New tsk for 'KMS_server', op-get, vfid-0, pid-3341, job_id-82, keyid-'b4867ef7052b484faea2e7916b585bfc171e0981b843444097ee39d67fba30ea'  
kmp_new_tsk()-131: New tsk pid=3341, job_id=82, seq=82  
...  
kmpd_op_get_req_check()-35: New tsk for 'KMS_server', op-get, vfid-0, pid-3341, job_id-83, keyid-'41d4e37c4a014811a78cd1e1053d6370edc62a5a975e46c8a8aeda3bf4d76061'  
kmp_new_tsk()-131: New tsk pid=3341, job_id=83, seq=83  
...  
kmpd_op_get_req_check()-35: New tsk for 'KMS_server', op-get, vfid-0, pid-3341, job_id-84, keyid-'2ba130bfff7174ba7a237d7ea53611121383b132cf18a4fd183890ca196296cb4'  
kmp_new_tsk()-131: New tsk pid=3341, job_id=84, seq=84  
...  
ike 0:spoke1:spoke1 processing kmp get-response  
ike 0:spoke1:spoke1 received KMS keys 4/4  
ike 0:spoke1:536:spoke1:549: replay protection enabled  
ike 0:spoke1:536:spoke1:549: set sa life soft seconds=6901.  
ike 0:spoke1:536:spoke1:549: set sa life hard seconds=7200.  
ike 0:spoke1:536:spoke1:549: IPsec SA selectors #src=1 #dst=1  
ike 0:spoke1:536:spoke1:549: src 0 7 0:0.0.0.0-255.255.255:0  
ike 0:spoke1:536:spoke1:549: dst 0 7 0:0.0.0.0-255.255.255:0  
ike 0:spoke1:536:spoke1:549: add IPsec SA: SPIs=471dfe29/628d180e  
ike 0:spoke1:536:spoke1:549: IPsec SA dec spi 471dfe29 key  
16:1DE4B8E8ACCAA792E0934FBD9F933A6A auth 20:1FA244D3971B4D4DF59B8D7B3655A1B77F8E65AF  
ike 0:spoke1:536:spoke1:549: IPsec SA enc spi 628d180e key  
16:5DAD0D8D3568EAB7C3F259349DC64039 auth 20:E660F491B80B2CFDCDBD0D737942BEA2E853DAC8D  
ike 0:spoke1:536:spoke1:549: added IPsec SA: SPIs=471dfe29/628d180e  
ike 0:spoke1:536:spoke1:549: sending SNMP tunnel UP trap 
```

# To verify the IPsec configuration and tunnel between the Spoke1 and Spoke2 FortiGates:

1. Verify the tunnel state on Spoke1: 

```ini
Spoke1 # diagnose vpn tunnel list  
list all ipsec tunnel in vd 0  
name=spoke1 ver=2 serial=1 172.16.200.1:0->172.16.200.4:0 tun_id=172.16.200.4 tun_id=::172.16.200.4 dst_mtu=1500 dpd-link=on weight=1  
bound_if=19 lgwy=static/1 tun=intf mode=auto/1 encaps=none/552 options[0228]=npu frag-rfc run_state=0 role=primary acceptTraffic=1 overlay_id=0 proxyid_num=1 child_num=1 refcnt=5 ilast=35 olast=35 ad=r/2  
stat: rxp=1 txp=11 rxb=71 txb=699  
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=5 
```

```ini
natt: mode=none draft=0 interval=0 remote_port=0  
fec: egress=0 ingress=0  
proxyid=spoke1 proto=0 sa=1 ref=3 serial=2 adr  
src: 0:0.0.0.0-255.255.255.255:0  
dst: 0:0.0.0.0-255.255.255.255:0  
SA: ref=6 options=12026 type=00 soft=0 mtu=1438 expire=6621/0B replaywin=2048  
seqno=c esn=0 replaywin_lastseq=00000002 qat=0 rekey=0 hash_search_len=1  
life: type=01 bytes=0/0 timeout=6903/7200  
dec: spi=471dfe2e esp=aes key=16 1de4b8e8accaa792e0934fdb9f933a6a  
ah=sha1 key=20 1fa244d3971b4d4df59b8d7b3655a1b77f8e65af  
enc: spi=628d1814 esp=aes key=16 5dad0d8d3568eab7c3f259349dc64039  
ah=sha1 key=20 e660f491b80b2cfdcdb0d737942bea2e853dac8d  
dec: pkts/bytes=2/142, enc: pkts/bytes=22/2131  
npu_flag=03 npu_rgwy=172.16.200.4 npu_lgwy=172.16.200.1 npu_solid=1 dec_npuid=2 enc_npuid=2  
run_tally=0  
name=spoke1_0 ver=2 serial=4 172.16.200.1:0->172.16.200.3:0 tun_id=172.16.200.3 tun_id=:172.16.200.3 dst_mtu=1500 dpd-link=on weight=1  
bound_if=19 lgwy-static/1 tun=intf mode=dial_inst/3 encaps=none/66216 options[102a8]=npu rgwy-chg frag-rfc run_state=0 role=primary acceptTraffic=1 overlay_id=0 parent=reseed1 index=0  
proxyid_num=1 child_num=0 refcnt=5 ilast=10 olast=10 ad=r/2  
stat: rxp=1 tsp=5 rxb=84 txb=420  
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=1  
natt: mode=none draft=0 interval=0 remote_port=0  
fec: egress=0 ingress=0  
proxyid=spoke1 proto=0 sa=1 ref=3 serial=1 adr  
src: 0:0.0.0.0-255.255.255.255:0  
dst: 0:0.0.0.0-255.255.255.255:0  
SA: ref=6 options=12026 type=00 soft=0 mtu=1438 expire=6947/OB replaywin=2048  
seqno=6 esn=0 replaywin_lastseq=00000402 qat=0 rekey=0 hash_search_len=1  
life: type=01 bytes=0/0 timeout=7190/7200  
dec: spi=471dfe2f esp=aes key=16 a6d6a25cd98686bcc502d58f32e99de  
ah=sha1 key=20 07d712156eaca28439fbe944e3a8c9af4c45166a  
enc: spi=8d568114 esp=aes key=16 b01c534b11792b856c1b95c78c4cad91  
ah=sha1 key=20 fe6a82177db6911b3203d1306969e5ddec8fd039  
dec: pkts/bytes=2/168, enc: pkts/bytes=10/1180  
npu_flag=03 npu_rgwy=172.16.200.3 npu_lgwy=172.16.200.1 npu_solid=4 dec_npuid=2 enc_npuid=2 
```

2. Verify the KMS keys for the VPN tunnel between Spoke1 and Spoke2: 

```textproto
Spoke1 # get vpn ike kms-keys  
vd: root/0  
name: spoke1  
addr: 172.16.200.1:500 -> 172.16.200.4:500  
phase2  
name: spoke1  
server: "KMS_server"  
spi: 628d1814  
enc  
keyname: "Spoke1-hub-hub-ENC-AES-16" 
```

```txt
key: 5dad0d8d3568eab7c3f259349dc64039  
auth  
keyname: "Spoke1-hub-hub-AUTH-SHA1-20"  
key: e660f491b80b2cfdcdb0d737942bea2e853dac8d  
spi: 471dfe2e  
enc  
keyname: "hub-Spoke1-hub-ENC-AES-16"  
key: 1de4b8e8accaa792e0934fbd9f933a6a  
auth  
keyname: "hub-Spoke1-hub-AUTH-SHA1-20"  
key: 1fa244d3971b4d4df59b8d7b3655a1b77f8e65af  
vd: root/0  
name: spoke1_0  
addr: 172.16.200.1:500 -> 172.16.200.3:500  
phase2  
name: spoke1  
server: "KMS_server"  
spi: 8d568114  
enc  
keyname: "Spoke1-Spoke2-spoke2-ENC-AES-16"  
key: b01c534b11792b856c1b95c78c4cad91  
auth  
keyname: "Spoke1-Spoke2-spoke2-AUTH-SHA1-20"  
key: fe6a82177db6911b3203d1306969e5ddec8fd039  
spi: 471dfe2f  
enc  
keyname: "Spoke2-Spoke1-spoke2-ENC-AES-16"  
key: a6d6a25cd986860bcc502d58f32e99de  
auth  
keyname: "Spoke2-Spoke1-spoke2-AUTH-SHA1-20"  
key: 07d712156eaca28439fbe944e3a8c9af4c45166a 
```

3. Verify the FortiGate (KMIP client) connection to the KMS server: 

```txt
Spoke1 # execute kmip locate KMS_server hub-Spoke1-hub-AUTH-SHA1-20  
Locating key 'hub-Spoke1-hub-AUTH-SHA1-20', jobid=1935521133  
Ret=0, jobid=1935521133  
Key ID: 2ba130bdd7174ba7a237d7ea53611121383b132cf18a4fd183890ca196296cb4 
```

4. Verify the IKE and KMIP debug messages on Spoke1 to confirm that when the KMS server is down during IPsec rekey, IPsec tunnel does not go down: 

```txt
Spoke1 # diagnose debug application Ike -1  
Spoke1 # diagnose debug application kmpd -1  
ike 0:spoke1:543:580 rekey in progress for SPI 471dfe32  
ike 0:spoke1:543: sent IKE msg (CREATE_CHILD): 172.16.200.1:500->172.16.200.4:500, len=416, vrf=0, id=627aee1c2562d5e5/31d6fccbac9dae7b:00000003  
ike 0:spoke1:543: sent IKE msg (RETRANSMIT_CREATE_CHILD): 172.16.200.1:500->172.16.200.4:500, 
```

```sum
len=416, vrf=0, id=627aeelc2562d5e5/31d6fcbac9dae7b:0000003  
ike 0: spoke1:543: sent IKE msg (RETRANMIT CREATE_CHILD): 172.16.200.1:500->172.16.200.4:500, len=416, vrf=0, id=627aeelc2562d5e5/31d6fcbac9dae7b:0000003  
ike 0: comes 172.16.200.4:500->172.16.200.1:500, ifindex=19, vrf=0...  
ike 0: IKEv2 exchange=CREATE_CHILD_RESPONSE id=627aeelc2562d5e5/31d6fcbac9dae7b:0000003  
len=192  
ike 0: spoke1:543: received create-child response  
ike 0: spoke1:543: initiator received CREATE_CHILD msg  
ike 0: spoke1:543: spoke1:580: found child SA SPI 471dfe34 state=3  
ike 0: spoke1:543: processing notify type KMS_KEY_REUSE  
...  
ike 0: spoke1:543: spoke1:580: IPsec SA dec spi 471dfe34 key 16:1DE4B8EACCAA792E0934FBD9F933A6A  
auth 20:E660F491B80B2CFDCDBD737942BEA2E853DAC8D  
ike 0: spoke1:543: spoke1:580: IPsec SA enc spi 628d181b key 16:5DAD0D8D3568EAB7C3F259349DC64039  
auth 20:E660F491B80B2CFDCDBD737942BEA2E853DAC8D  
ike 0: spoke1:543: spoke1:580: added IPsec SA: SPIs=471dfe34/628d181b  
ike 0: spoke1:543: spoke1:580: scheduling rekeyed SPI 471dfe32 for deletion  
ike 0: spoke1:543: spoke1:580: rekey in progress, old SPI 471dfe32  
...  
ike 0: spoke1_0: spoke1: sending kmip locate request: id=166 username=FGT80FTK22056585-FG200E4Q17904575-spoke2-ENC-AES-16  
ike 0: spoke1_0: spoke1: sending kmip locate request: id=167 username=FGT200E4Q17904575-FGT80FTK22056585-spoke2-AUTH-SHA1-20  
ike 0: spoke1_0: spoke1: sending kmip locate request: id=168 username=FGT80FTK22056585-FG200E4Q17904575-spoke2-AUTH-SHA1-20  
...  
_kmip_connect()-489: Failed to connect KMIP server 'KMS_server', vfid-0, addr-172.16.200.221:5696  
...  
_kmip_connect()-489: Failed to connect KMIP server 'KMS_server', vfid-0, addr-172.16.200.222:5696  
...  
_kmip_connect()-489: Failed to connect KMIP server 'KMS_server', vfid-0, addr-172.16.200.223:5696  
_kmip_connect_pick_one_addr()-212: No more host to try.  
_kmip_connect_schedule_next_retry()-169: server-KMS_server, st=0, vfid-0  
ike 0: spoke1_0: spoke1: kmip req expired: id=165  
ike 0: spoke1_0:544: spoke1:581: KMS: rekey using old child_ta keys.  
ike 0: spoke1: schedule auto-negotiate  
ike 0: spoke1_0:544: spoke1:581: replay protection enabled  
ike 0: spoke1_0:544: spoke1:581: set sa life soft seconds=111.  
ike 0: spoke1_0:544: spoke1:581: set sa life hard seconds=120.  
ike 0: spoke1_0:544: spoke1:581: IPsec SA selectors #src=1 #dst=1  
ike 0: spoke1_0:544: spoke1:581: src 4 0 0.0.0.0/0.0.0.0  
ike 0: spoke1_0:544: spoke1:581: dst 4 0 0.0.0.0/0.0.0.0  
ike 0: spoke1_0:544: spoke1:581: add dynamic IPsec SA selectors  
ike 0: spoke1_0:544: spoke1:581: added dynamic IPsec SA proxyids, existing serial 1  
ike 0: spoke1_0:544: spoke1:581: add IPsec SA: SPIs=471dfe35/8d56811c 
```

# Securely exchange serial numbers between FortiGates connected with IPsec VPN

Serial numbers can be securely exchanged between FortiGates connected with IPsec VPN. This feature is supported in IKEv2, IKEv1 main mode, and IKEv1 aggressive mode. The exchange is only performed with participating FortiGates that have enabled the exchange-fgt-device-id setting under config vpn ipsec phase1-interface. 

# Example

In this example, FortiGates A and B are in an HA cluster, so the serial numbers will not exchange after failover. The cluster is connected to FortiGate D through IPsec VPN. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/f5fe68afcf520f62f19ec8f570dbce1ec1134a38f54ac6de722dbccd6e98c2bf.jpg)


# To securely exchange serial numbers between the FortiGates:

1. Configure the IPsec settings on FortiGate A. 

a. Configure the phase 1 interface settings: 

```txt
config vpn ipsec phase1-interface edit "to_FGTD" set interface "port1" set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set exchange-fgt-device-id enable set remote-gw 172.16.200.4 set psksecret \*\*\*\*\*\*\*\* next end 
```

b. Configure the phase 2 interface settings: 

```tcl
config vpn ipsec phase2-interface  
edit "to_FGTD"  
set phase1name "to_FGTD"  
set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm  
aes256gcm chacha20poly1305  
set src-addr-type name  
set dst-addr-type name  
set src-name "to_FGTD_local" 
```

```batch
set dst-name "to_FGTD_remote" next end 
```

2. Configure the IPsec settings on FortiGate D. 

a. Configure the phase 1 interface settings: 

```txt
config vpn ipsec phase1-interface edit "to_FGTA" set interface "port2" set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set exchange-fgt-device-id enable set remote-gw 172.16.200.1 set psksecret \*\*\*\*\*\*\*\* next end 
```

b. Configure the phase 2 interface settings: 

```batch
config vpn ipsec phase2-interface edit "to_FGTA" set phase1name "to_FGTA" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set src-addr-type name set dst-addr-type name set src-name "to_FGTA_local" set dst-name "to_FGTA_remote" next end 
```

3. Verify the peer serial numbers. 

a. On FortiGate A: 

```txt
# diagnose vpn IKE gateway list  
vd: root/0  
name: to_FGTD  
version: 1  
interface: port1 19  
addr: 172.16.200.1:500 -> 172.16.200.4:500  
tun_id: 172.16.200.4/::172.16.200.4  
remote_location: 0.0.0.0  
network-id: 0  
created: 783s ago  
peer-id: 172.16.200.4  
peer-id-auth: no  
peer-SN: FG181FTK19900083  
IKE SA: created 1/1 established 1/1 time 0/0/0 ms  
IPsec SA: created 1/1 established 1/1 time 0/0/0 ms 
```

```txt
id/spi: 2 a8b2df203ef134e8/955fafbd10a04fa0  
direction: initiator  
status: established 783-783s ago = 0ms  
proposal: aes128-sha256  
key: 644db099e1178d1f-119fee3141f1e2a6  
lifetime/rekey: 86400/85316  
DPD sent/recv: 00000000/00000000  
peer-id: 172.16.200.4 
```


b. On FortiGate D:


```txt
# diagnose vpn ike gateway list  
vd: root/0  
name: to_FGTA  
version: 1  
interface: port2 10  
addr: 172.16.200.4:500 -> 172.16.200.1:500  
tun_id: 172.16.200.1/::172.16.200.1  
remote_location: 0.0.0.0  
network-id: 0  
created: 723s ago  
peer-id: 172.16.200.1  
peer-id-auth: no  
peer-SN: FG200E4Q17904575  
IKE SA: created 1/1 established 1/1 time 10/10/10 ms  
IPsec SA: created 0/0  
id/spi: 7 a8b2df203ef134e8/955fafbd10a04fa0  
direction: responder  
status: established 723-723s ago = 10ms  
proposal: aes128-sha256  
key: 644db099e1178d1f-119fee3141f1e2a6  
lifetime/rekey: 86400/85406  
DPD sent/recv: 0000000/00000000  
peer-id: 172.16.200.1 
```

4. After an HA failover, verify that the peer serial numbers have not changed. 


a. On FortiGate B:


```textproto
diagnose vpn ike gateway list  
vd: root/0  
name: to_FGTD  
version: 2  
interface: port1 19  
addr: 172.16.200.1:500 -> 172.16.200.4:500  
tun_id: 172.16.200.4/::172.16.200.4  
remote_location: 0.0.0.0  
network-id: 0  
created: 104s ago 
```

peer-id: 172.16.200.4   
peer-id-auth: no   
peer-SN: FG181FTK19900083   
PPK: no   
IKE SA: created 1/2 established 1/2 time $0 / 0 / 0$ ms   
IPsec SA: created 1/2 established 1/2 time $0 / 0 / 0$ ms id/spi: 8 3aab6778ea613bcd/e28dd0a1251a2eb1 direction: responder status: established 101-101s ago = 0ms proposal: aes128-sha256 child: no SK_ei: c05f59ac726e4c3c-0d273aa8bf5dde35 SK_er: 5be947724fbbd85b-d1e090a757823e6a SK_ai: 11f85a5c896a897f-2d7a551a91d5c1e2-63394ec02414ddb2-33598a09e77c8207 SK_ar: 4291445e00062982-f7c5a848c9ada403-6ce7e4394e3a4fd5-bf2dc03492576cfc PPK: no message-id sent/recv: 12/3 lifetime/rekey: 86400/86028 DPD sent/recv: 0000000/00000000 peer-id: 172.16.200.4 


b. On FortiGate D:


```txt
# diagnose vpn Ike gateway list  
vd: root/0  
name: to_FGTA  
version: 2  
interface: port2 10  
addr: 172.16.200.4:500 -> 172.16.200.1:500  
tun_id: 172.16.200.1/::172.16.200.1  
remote_location: 0.0.0.0  
network-id: 0  
created: 132s ago  
peer-id: 172.16.200.1  
peer-id-auth: no  
peer-SN: FG200E4Q17904575  
PPK: no  
IKE SA: created 1/2 established 1/2 time 0/10500/21000 ms  
IPsec SA: created 1/2 established 1/2 time 0/10500/21000 ms  
id/spi: 9 3aab6778ea613bcd/e28dd0a1251a2eb1  
direction: initiator  
status: established 132-111s ago = 21000ms  
proposal: aes128-sha256  
child: no  
SK_ei: c05f59ac726e4c3c-0d273aa8bf5dde35  
SK_er: 5be947724fbbd85b-d1e090a757823e6a  
SK_ai: 11f85a5c896a897f-2d7a551a91d5c1e2-63394ec02414ddb2-33598a09e77c8207  
SK_ar: 4291445e00062982-f7c5a848c9ada403-6ce7e4394e3a4fd5-bf2dc03492576cfc  
PPK: no  
message-id sent/recv: 3/12 
```

```txt
lifetime/rekey: 86400/85988  
DPD sent/recv: 00000000/00000000  
peer-id: 172.16.200.1 
```

# To retrieve the peer serial number in FortiManager:

1. Add and authorize FortiGate A (see Adding online devices using Discover mode for more details). 

2. Go to Device Manager $>$ Device & Groups and select the FortiGate A. 

3. Add the IPsec VPN widget (see Customizing the dashboard for more details). 

4. Open the developer tools in your browser and select the Network tab. 

5. Refresh the IPsec VPN widget. 

6. In the Network tab, there should be a JSON POST request that FortiManager will proxy request to the FortiGate for the IPsec API. The response should contain the peer serial number. 

# Multiple interface monitoring for IPsec

IPsec can monitor multiple interfaces per tunnel, and activate a backup link only when all of the primary links are down. This can be useful if you have multiple WAN links and want to optimize your WAN link selection and performance while limiting the use of more expensive and bandwidth intensive interfaces, like 5G or LTE. 

In cases where multiple primary overlays are deployed and the backup overlay is on an LTE connection, avoiding IPsec keep alive messages, BGP hellos, and SD-WAN health checks on the backup connection is required when the primary overlays are working. The backup overlay can monitor all of the primary overlays, and is not activated until the number of unhealthy primary overlays equals or surpasses the predefined threshold. 

```txt
config vpn ipsec phase1-interface edit <phase-1 name> set monitor <overlay> <overlay> ... <overlay> set monitor-min <integer> next end   
monitor The IPsec interfaces to monitor.   
monitor-min The minimum number of monitored interfaces that must become degraded before this interface is activated (0 = all interfaces, default = 0). 
```

In this example, four primary overlays are configured, T1 - T4, on fixed broadband connections and one backup overlay, T5, is configured on an LTE connection. 

The backup overlay stays down as long as the primary overlays are working normally. When all four of the primary overlays go down, the backup overlay is activated and used to forward traffic. If any of the primary overlays recover, then the backup overlay goes down. 

SD-WAN can also be configured to steer traffic. 

# To configure the overlays:

1. Configure the VPN remote gateways: 

```txt
config vpn ipsec phase1-interface edit "T1" set interface "dmz" set Ike-version 2 set peertype any set net-device disable set proposal aes128-sha256 set remote-gw 172.16.208.2 set psksecret *\*\*\*\*\*\*\* next edit "T2" set interface "agg1" set Ike-version 2 set peertype any set net-device disable set proposal aes128-sha256 set remote-gw 172.16.203.2 set psksecret *\*\*\*\*\*\*\* next edit "T3" set interface "vlan100" set Ike-version 2 set peertype any set net-device disable set proposal aes128-sha256 set remote-gw 172.16.206.2 set psksecret *\*\*\*\*\*\*\* next edit "T4" set interface "port15" set Ike-version 2 set peertype any set net-device disable set proposal aes128-sha256 set remote-gw 172.16.209.2 set psksecret *\*\*\*\*\*\*\* next edit "T5" set interface "vlan200" set Ike-version 2 set peertype any set monitor "T1" "T2" "T3" "T4" set monitor-min 4 set net-device disable set proposal aes128-sha256 set remote-gw 172.16.210.2 set psksecret *\*\*\*\*\*\*\* 
```

```txt
next end 
```

2. Configure the VPN tunnels: 

```txt
config vpn ipsec phase2-interface edit "T1_P2" set phase1name "T1" set proposal aes256-sha256 set auto-negotiate enable next edit "T2_P2" set phase1name "T2" set proposal aes256-sha256 set auto-negotiate enable next edit "T3_P2" set phase1name "T3" set proposal aes256-sha256 set auto-negotiate enable next edit "T4_P2" set phase1name "T4" set proposal aes256-sha256 set auto-negotiate enable next edit "T5_P2" set phase1name "T5" set proposal aes256-sha256 set auto-negotiate enable next end 
```

3. Configure the interfaces: 

```txt
config system interface  
edit "T1"  
set vdom "root"  
set ip 100.1.1.1 255.255.255.255  
set allowaccess ping  
set type tunnel  
set remote-ip 100.1.1.2 255.255.255.0  
set snmp-index 113  
set interface "dmz"  
next  
edit "T2"  
set vdom "root"  
set ip 100.1.2.1 255.255.255.255  
set allowaccess ping  
set type tunnel  
set remote-ip 100.1.2.2 255.255.255.0  
set snmp-index 114 
```

```shell
set interface "agg1"   
next   
edit "T3" set vdom "root" set ip 100.1.3.1 255.255.255.255 set allowaccess ping set type tunnel set remote-ip 100.1.3.2 255.255.255.0 set snmp-index 115 set interface "vlan100"   
next   
edit "T4" set vdom "root" set ip 100.1.4.1 255.255.255.255 set allowaccess ping set type tunnel set remote-ip 100.1.4.2 255.255.255.0 set snmp-index 65 set interface "port15"   
next   
edit "T5" set vdom "root" set ip 100.1.5.1 255.255.255.255 set allowaccess ping set type tunnel set remote-ip 100.1.5.2 255.255.255.0 set snmp-index 117 set interface "vlan200"   
next   
end 
```

4. Check the IPsec tunnel summary: 

```txt
get vpn ipsec tunnel summary  
'T2' 172.16.203.2:0 selectors(total,up): 1/1 rx(pkt,err): 0/0 tx(pkt,err): 0/4  
'T3' 172.16.206.2:0 selectors(total,up): 1/1 rx(pkt,err): 0/0 tx(pkt,err): 0/4  
'T4' 172.16.209.2:0 selectors(total,up): 1/1 rx(pkt,err): 0/0 tx(pkt,err): 0/4  
'T5' 172.16.210.2:0 selectors(total,up): 1/0 rx(pkt,err): 0/0 tx(pkt,err): 0/4  
'T1' 172.16.208.2:0 selectors(total,up): 1/1 rx(pkt,err): 0/0 tx(pkt,err): 0/4 
```

The backup overlay, T5, is down. 

# To configure steering traffic with SD-WAN:

1. Configure the SD-WAN: 

```txt
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
end 
```

```txt
config members  
edit 1  
set interface "T1"  
next  
edit 2  
set interface "T2"  
next  
edit 3  
set interface "T3"  
next  
edit 4  
set interface "T4"  
next  
edit 5  
set interface "T5"  
next  
end  
config service  
edit 1  
set name "1"  
set load-balance enable  
set dst "all"  
set src "172.16.205.0"  
set priority-members 1 2 3 4 5  
next  
end  
end 
```

2. Configure a static route: 

```txt
config router static  
edit 5  
set dst 8.0.0.0 255.0.0.0  
set distance 1  
set sdwan-zone "virtual-wan-link"  
next  
end 
```

3. Check the routing table: 

```txt
get router info routing-table static   
Routing table for VRF=0   
S 8.0.0.0/8 [1/0] via T2 tunnel 172.16.203.2, [1/0] [1/0] via T3 tunnel 172.16.206.2, [1/0] [1/0] via T1 tunnel 172.16.208.2, [1/0] [1/0] via T4 tunnel 172.16.209.2, [1/0] 
```

# Check the results:

l When both the T1 and T2 connections are down, T5 stays down as well, and traffic is load-balanced on T3 and T4 by the SD-WAN configuration: 

# get vpn ipsec tunnel summary 

'T2' 172.16.203.2:0 selectors(total,up): 1/0 rx(pkt,err): 0/0 tx(pkt,err): 0/0 

'T3' 172.16.206.2:0 selectors(total,up): 1/1 rx(pkt,err): 0/0 tx(pkt,err): 0/0 

'T4' 172.16.209.2:0 selectors(total,up): 1/1 rx(pkt,err): 0/0 tx(pkt,err): 0/4 

'T5' 172.16.210.2:0 selectors(total,up): 1/0 rx(pkt,err): 0/0 tx(pkt,err): 0/4 

'T1' 172.16.208.2:0 selectors(total,up): 1/0 rx(pkt,err): 0/0 tx(pkt,err): 0/0 

# get router info routing-table static 

Routing table for ${ \mathsf { V R F } } { = } \theta$ 

S 8.0.0.0/8 [1/0] via T3 tunnel 172.16.206.2, [1/0] [1/0] via T4 tunnel 172.16.209.2, [1/0] 

Traffic is load-balanced between the remaining tunnels: 

# diagnose sniffer packet any 'host 8.8.8.8' 4 

interfaces=[any] 

filters $=$ [host 8.8.8.8] 

3.027055 port5 in 172.16.205.100 -> 8.8.8.8: icmp: echo request 

3.027154 T4 out 172.16.205.100 -> 8.8.8.8: icmp: echo request 

3.031434 T4 in 8.8.8.8 -> 172.16.205.100: icmp: echo reply 

3.031485 port5 out 8.8.8.8 -> 172.16.205.100: icmp: echo reply 

3.612818 port5 in 172.16.205.100 -> 8.8.8.8: icmp: echo request 

3.612902 T3 out 172.16.205.100 -> 8.8.8.8: icmp: echo request 

3.617107 T3 in 8.8.8.8 -> 172.16.205.100: icmp: echo reply 

3.617159 port5 out 8.8.8.8 -> 172.16.205.100: icmp: echo reply 

4.168845 port5 in 172.16.205.100 -> 8.8.8.8: icmp: echo request 

4.168907 T4 out 172.16.205.100 -> 8.8.8.8: icmp: echo request 

4.173150 T4 in 8.8.8.8 -> 172.16.205.100: icmp: echo reply 

4.173174 port5 out 8.8.8.8 -> 172.16.205.100: icmp: echo reply 

4.710907 port5 in 172.16.205.100 -> 8.8.8.8: icmp: echo request 

4.710991 T3 out 172.16.205.100 -> 8.8.8.8: icmp: echo request 

4.715933 T3 in 8.8.8.8 -> 172.16.205.100: icmp: echo reply 

4.715958 port5 out 8.8.8.8 -> 172.16.205.100: icmp: echo reply 

l When all of the primary overlays are down, T5 is activated and used for traffic 

# get vpn ipsec tunnel summary 

'T2' 172.16.203.2:0 selectors(total,up): 1/0 rx(pkt,err): 0/0 tx(pkt,err): 0/0 

'T3' 172.16.206.2:0 selectors(total,up): 1/0 rx(pkt,err): 0/0 tx(pkt,err): 0/0 

'T4' 172.16.209.2:0 selectors(total,up): 1/0 rx(pkt,err): 0/0 tx(pkt,err): 0/0 

'T5' 172.16.210.2:0 selectors(total,up): 1/1 rx(pkt,err): 0/0 tx(pkt,err): 0/4 

'T1' 172.16.208.2:0 selectors(total,up): 1/0 rx(pkt,err): 0/0 tx(pkt,err): 0/0 

# get router info routing-table static 

Routing table for ${ \mathsf { V R F } } { = } \theta$ 

S 8.0.0.0/8 [1/0] via T5 tunnel 172.16.210.2, [1/0] 

Traffic is using the backup overlay, T5: 

# diagnose sniffer packet any 'host 8.8.8.8' 4 

interfaces=[any] 

filters $=$ [host 8.8.8.8] 

```txt
1.907944 port5 in 172.16.205.100 -> 8.8.8.8: icmp: echo request  
1.908045 T5 out 172.16.205.100 -> 8.8.8.8: icmp: echo request  
1.912283 T5 in 8.8.8.8 -> 172.16.205.100: icmp: echo reply  
1.912351 port5 out 8.8.8.8 -> 172.16.205.100: icmp: echo reply  
2.665921 port5 in 172.16.205.100 -> 8.8.8.8: icmp: echo request  
2.665999 T5 out 172.16.205.100 -> 8.8.8.8: icmp: echo request  
2.670209 T5 in 8.8.8.8 -> 172.16.205.100: icmp: echo reply  
2.670235 port5 out 8.8.8.8 -> 172.16.205.100: icmp: echo reply  
5.269997 port5 in 172.16.205.100 -> 8.8.8.8: icmp: echo request  
5.270090 T5 out 172.16.205.100 -> 8.8.8.8: icmp: echo request  
5.274275 T5 in 8.8.8.8 -> 172.16.205.100: icmp: echo reply  
5.274300 port5 out 8.8.8.8 -> 172.16.205.100: icmp: echo reply  
5.781848 port5 in 172.16.205.100 -> 8.8.8.8: icmp: echo request  
5.781920 T5 out 172.16.205.100 -> 8.8.8.8: icmp: echo request  
5.786334 T5 in 8.8.8.8 -> 172.16.205.100: icmp: echo reply  
5.786363 port5 out 8.8.8.8 -> 172.16.205.100: icmp: echo reply 
```

l If T4 recovers, T5 is deactivated and traffic switches to T4: 

```txt
get vpn ipsec tunnel summary
T2' 172.16.203.2:0 selectors(total,up): 2/0 rx(pkt,err): 0/0 tx(pkt,err): 0/0
T3' 172.16.206.2:0 selectors(total,up): 2/0 rx(pkt,err): 0/0 tx(pkt,err): 0/0
T4' 172.16.209.2:0 selectors(total,up): 2/2 rx(pkt,err): 0/0 tx(pkt,err): 0/0
T5' 172.16.210.2:0 selectors(total,up): 2/0 rx(pkt,err): 0/0 tx(pkt,err): 0/0
T1' 172.16.208.2:0 selectors(total,up): 2/0 rx(pkt,err): 0/0 tx(pkt,err): 0/0 
```

```txt
get router info routing-table static  
Routing table for VRF=0  
S 8.0.0.0/8 [1/0] via T4 tunnel 172.16.209.2, [1/0] 
```

The primary overlay T4 has recovered, and the backup overlay is down again: 

```txt
diagnose sniffer packet any 'host 8.8.8.8' 4 interfaces=[any] filters=[host 8.8.8.8]  
4.555685 port5 in 172.16.205.100 -> 8.8.8.8: icmp: echo request  
4.555790 T4 out 172.16.205.100 -> 8.8.8.8: icmp: echo request  
4.560428 T4 in 8.8.8.8 -> 172.16.205.100: icmp: echo reply  
4.560478 port5 out 8.8.8.8 -> 172.16.205.100: icmp: echo reply  
5.163223 port5 in 172.16.205.100 -> 8.8.8.8: icmp: echo request  
5.163332 T4 out 172.16.205.100 -> 8.8.8.8: icmp: echo request  
5.167590 T4 in 8.8.8.8 -> 172.16.205.100: icmp: echo reply  
5.167620 port5 out 8.8.8.8 -> 172.16.205.100: icmp: echo reply  
5.650089 port5 in 172.16.205.100 -> 8.8.8.8: icmp: echo request  
5.650194 T4 out 172.16.205.100 -> 8.8.8.8: icmp: echo request  
5.654352 T4 in 8.8.8.8 -> 172.16.205.100: icmp: echo reply  
5.654387 port5 out 8.8.8.8 -> 172.16.205.100: icmp: echo reply  
6.102181 port5 in 172.16.205.100 -> 8.8.8.8: icmp: echo request  
6.102263 T4 out 172.16.205.100 -> 8.8.8.8: icmp: echo request  
6.106411 T4 in 8.8.8.8 -> 172.16.205.100: icmp: echo reply  
6.106445 port5 out 8.8.8.8 -> 172.16.205.100: icmp: echo reply 
```

# Cross-validation for IPsec VPN

FortiOS supports a cross-validation mechanism for IPsec VPN, aimed at bolstering security and user authentication by mitigating the risk of unauthorized access and identity spoofing. This mechanism functions by cross-checking whether the username provided by the client matches the identity field specified in the peer certificate. The identity field, which could be an Othername, RFC 822 Name, or CN, serves as a unique identifier for the client. 

```txt
config vpn ipsec phase1-interface edit <name> set cert-peer username-validation {none | othername |/rfc822name | cn} set cert-peer username-strip {enable | disable} next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/f6496f67817eaa99f9b29679271510be20e5536e293fc82e1db7da930457e9c1.jpg)


Validation can be enabled for IPsec VPN when the peer sends certificates for authentication and XAUTH, EAP, SAML, or azure-ad-autoconnect is used. Name matching is not case sensitive. 

# To configure cross-validation for IPsec VPN:

1. Configure IPsec VPN phase1: 

```txt
config vpn ipsec phase1-interface edit "toclient" set type dynamic set interface "port8" set authmethod signature set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 set dpd on-idle set dhgrp 5 set xauthtype auto set authusrgrp "vpnad01-ldap-group" set cert-peer-username-validation othername set cert-peer-username-strip enable set certificate "FTG-D" next end 
```

2. Configure IPsec VPN phase2: 

```txt
config vpn ipsec phase2-interface edit "toclient" set phase1name "toclient" set proposal aes128-sha256 aes256-sha256 set dhcp-ipsec enable 
```

```txt
next end 
```

3. In FortiClient, input a username that corresponds with the identity in the certificate, such as tester2. 

4. Verify that the cross-validation succeeded and the tunnel is established: 

```ini
# diagnose vpn ike gateway list  
vd: root/0  
name: toclient_0  
version: 1  
interface: port8 16  
addr: 173.1.1.1:4500 -> 173.1.1.2:64917  
tun_id: 173.1.1.2/::10.0.0.12  
remote_location: 0.0.0.0  
network-id: 0  
transport: UDP  
created: 17s ago  
xauth-user: tester2  
2FA: no  
peer-id: DC=com, DC=vpnfosqa, CN=Users, CN=Tester2  
peer-id-auth: yes  
FortiClient UID: 43B7079E9D244365A91CB0F139EA470F  
nat: peer  
pending-queue: 0  
IKE SA: created 1/1 established 1/1 time 20/20/20 ms  
IPsec SA: created 1/2 established 1/2 time 0/95/190 ms  
id/spi: 26 df4fd267a4ba2093/a9161305effacd5a  
direction: responder  
status: established 17-17s ago = 20ms  
proposal: aes128-sha256  
key: 3cbdc74916c1b2aa-e00b39fda1b2e324  
QKD: no  
lifetime/rekey: 86400/86112  
DPD sent/recv: 0000000/00000002  
peer-id: DC=com, DC=vpnfosqa, CN=Users, CN=Tester2 
```

5. In FortiClient, input a username that does not correspond with the identity in the certificate, such as tester1. 

6. Verify that the cross-validation failed: 

```yaml
# diagnose debug application fnbamd -1
# diagnose debug enable
ike V=root:0:toclient:23: received p1 notify type INITIAL-CONTACT
ike V=root:0:toclient:23: received peer identifier DER ASN1_DN 'DC=com, DC=vpnfosqa, CN=Users,
CN=Tester2'
ike V=root:0:toclient:23: revalidate gw ID
ike V=root:0:toclient:23: gw validation OK
ike V=root:0:toclient:23: Validating X.509 certificate 
```

```ini
[984] _ldap_next_state-State: Primary Group Query -> Done  
[1982] ldap_copy grp_list-copied CN=Domain Admins,CN=Users,DC=vpnfosqa,DC=com  
[1982] ldap_copy grp_list-copied CN=Administrators,CN=Builtin,DC=vpnfosqa,DC=com  
[1982] ldap_copy grp_list-copied CN=Domain Users,CN=Users,DC=vpnfosqa,DC=com  
[626] fnbam_user_auth_group_MATCH-req id: 2207758716938, server: vpmad01, local auth: 0, dn match: 1  
[580] _group_MATCH-Check if vpmad01 is a group member  
[586] _group_MATCH-Group 'vpnad01-ldap-group' passed group matching  
[589] _group_MATCH-Add matched group 'vpnad01-ldap-group'(17)  
[202] find(matched_usr_grps-Passed group matching  
[2423] fnbamldldap_result-Result for ldap svr vpmad01 is SUCCESS  
[626] fnbam_user.auth_group_MATCH-req id: 2207758716938, server: vpmad01, local auth: 0, dn match: 1  
[580] _group_MATCH-Check if vpmad01 is a group member  
[586] _groupspath-Group 'vpnad01-ldap-group' passed group matching  
[589] _groupspath-Add matched group 'vpnad01-ldap-group'(17)  
[2431] fnbamldldap_result-Passed group matching  
[239] fnbamd_comm_send_result-Sending result 0 (nid 0) for req 0x20208AC900A, len=2750  
ike V=root:0:toclient_0:23: XAUTH 2207758716938 result FNBAM_SUCCESS  
ike V=root:0:toclient_0: XAUTH succeeded for user "Tester1" group "vpnad01-ldap-group" 2FA=no  
[1254] fnbamrd_radsdestroy-  
ike V=root:0:toclient_0: client cert username validation failed. Input username [Tester1] does not match name [Tester2@vpnfosqa.com] in client cert.  
[1830] fnbamldldap destroys-  
ike V=root:0:toclient_0: connection expiring due to client cert username validation failure  
[442] fnbamldldap_authctx_free-Freeing 'vpnad01' ctx  
ike V=root:0:toclient_0: going to be deleted 
```

# VPN IPsec troubleshooting

See the following IPsec troubleshooting examples: 

l Understanding VPN related logs 

l IPsec related diagnose commands on page 3053 

# Understanding VPN related logs

This section provides some IPsec log samples. 

# IPsec phase1 negotiating

```html
logid="0101037127" type="event" subtype="vpn" level="notice" vd="root" eventtime=1544132571
logdesc="Progress IPsec phase 1" msg="progress IPsec phase 1" action="negotiate" remip=11.101.1.1 
```

```html
locip=173.1.1.1 remport=500 locport=500 outintf="port13"  
cookies="e41eecb2c92b337/0000000000000000" user="N/A" group="N/A" xauthuser="N/A" 
```

```hcl
xauthgroup="N/A" assignip=N/A vpptunnel="to_HQ" status="success" init="local" mode="aggressive" dir="outbound" stage=1 role="initiator" result="OK" 
```

# IPsec phase1 negotiated

```html
logid="0101037127" type="event" subtype="vpn" level="notice" vd="root" eventtime=1544132571
logdesc="Progress IPsec phase 1" msg="progress IPsec phase 1" action="negotiate" remip=11.101.1.1 
```

```txt
locip=173.1.1.1 remport=500 locport=500 outinf="port13"  
cookies="e41eeecb2c92b337/1230131a28eb4e73" user="N/A" group="N/A" xauthuser="N/A"  
xauthgroup="N/A" assignip=N/A vptunnel="to_HQ" status="success" init="local" 
```

```hcl
mode="aggressive" dir="outbound" stage=2 role="initiator" result="DONE" 
```

# IPsec phase1 tunnel up

```txt
logid="0101037138" type="event" subtype="vpn" level="notice" vd="root" eventtime=1544132604
logdesc="IPsec connection status changed" msg="IPsec connection status change" action="tunnel-up"
remip=11.101.1.1 locip=173.1.1.1 remport=500 locport=500 outinf="port13"
cookies="5b1c59fab2029e43/bf517e686d3943d2" user="N/A" group="N/A" xauthuser="N/A"
xauthgroup="N/A" assignip=11.11.11.1 vptunnel="to_HQ" tunnelip=N/A tunnelid=1530910918
tunneltype="ipsec" duration=0 sentbyte=0 rcvbyte=0 nextstat=0 
```

# IPsec phase2 negotiate

```html
logid="0101037129" type="event" subtype="vpn" level="notice" vd="root" eventtime=1544132604
logdesc="Progress IPsec phase 2" msg="progress IPsec phase 2" action="negotiate" remip=11.101.1.1 
```

```txt
locip=173.1.1.1 remport=500 locport=500 outinf="port13"  
cookies="5b1c59fab2029e43/bf517e686d3943d2" user="N/A" group="N/A" xauthuser="N/A"  
xauthgroup="N/A" assignip=11.11.11.1 vpntunnel="to_HQ" status="success" init="local" 
```

```txt
mode="quick" dir="outbound" stage=1 role="initiator" result="OK" 
```

# IPsec phase2 tunnel up

```html
logid="0101037139" type="event" subtype="vpn" level="notice" vd="root" eventtime=1544132604
logdesc="IPsec phase 2 status changed" msg="IPsec phase 2 status change" action="phase2-up" 
```

```html
remip=11.101.1.1 locip=173.1.1.1 remport=500 locport=500 outintf="port13"  
cookies="5b1c59fab2029e43/bf517e686d3943d2" user="N/A" group="N/A" xauthuser="N/A"  
xauthgroup="N/A" assignip=11.11.11.1 vpptunnel="to_HQ" 
```

```txt
phase2_name="to_HQ" 
```

# IPsec phase2 sa install

```html
logid="0101037133" type="event" subtype="vpn" level="notice" vd="root" eventtime=1544132604
logdesc="IPsec SA installed" msg="install IPsec SA" action="install_SA" remip=11.101.1.1
locip=173.1.1.1 
```

```html
remport=500 locport=500 outinf="port13" cookies="5b1c59fab2029e43/bf517e686d3943d2"  
user="N/A" group="N/A" xauthuser="N/A" xauthgroup="N/A" assignip=11.11.11.1 vpntunnel="to_HQ"  
role="initiator" in spi="ca646448" out spi="747c10c6" 
```

# IPsec tunnel statistics

```txt
logid="0101037141" type="event" subtype="vpn" level="notice" vd="root" eventtime=1544131118
logdesc="IPsec tunnel statistics" msg="IPsec tunnel statistics" action="tunnel-stats"
remip=10.1.100.15 locip=172.16.200.4 remport=500 locport=500 outinf="mgmt1"
cookies="3539884ddb8f3567/c32e4c1beca91b36" 
```

```hcl
user="N/A" group="N/A" xauthuser="N/A" xauthgroup="N/A" assignip=N/A vpntunnel="L2tpoIPsec_0" tunnelip=10.1.100.15 tunnelid=1530910802 tunneltype="ipsec" duration=6231 sentbyte=57343 rcvdbyte=142640 nextstat=60 
```

# IPsec phase2 tunnel down

```txt
logid="0101037138" type="event" subtype="vpn" level="notice" vd="root" eventtime=1544132571
logdesc="IPsec connection status changed" msg="IPsec connection status change" action="tunnel-down" remip=11.101.1.1 locip=173.1.1.1 remport=500 locport=500 outinf="port13"
cookies="30820aa390687e39/886e72bf5461fb8d" user="N/A" group="N/A" xauthuser="N/A"
xauthgroup="N/A" assignip=11.11.11.1 vptunnel="to_HQ" tunnelip=N/A tunnelid=1530910786
tunneltype="ipsec" duration=6425 sentbyte=504 rcvdbyte=152 nextstat=0 
```

# IPsec phase1 sa deleted

```txt
logid="0101037134" type="event" subtype="vpn" level="notice" vd="root" eventtime=1544132571
logdesc="IPsec phase 1 SA deleted" msg="delete IPsec phase 1 SA" action="delete_phase1_sa"
remip=11.101.1.1 locip=173.1.1.1 remport=500 locport=500 outintf="port13"
cookies="30820aa390687e39/886e72bf5461fb8d" user="N/A" group="N/A" xauthuser="N/A"
xauthgroup="N/A" assignip=11.11.11.1 vpntunnel="to_HQ" 
```

# IPsec related diagnose commands

This section provides IPsec related diagnose commands. 

l Daemon IKE summary information list: diagnose vpn ike status 

connection: 2/50 

IKE SA: created 2/51 established 2/9 times 0/13/40 ms 

IPsec SA: created 1/13 established 1/7 times 0/8/30 ms 

l IPsec phase1 interface status: diagnose vpn ike gateway list 

vd: root/0   
name: tofgtc   
version: 1   
interface: port13 42   
addr: 173.1.1.1:500 -> 172.16.200.3:500   
created: 4313s ago   
IKE SA: created 1/1 established 1/1 time 10/10/10 ms   
IPsec SA: created 0/0 id/spi: 92 5639f7f8a5dc54c0/809a6c9bbd266a4b direction: initiator status: established 4313-4313s ago = 10ms proposal: aes128-sha256 key: 74aa3d63d88e10ea-8a1c73b296b06578 lifetime/rekey: 86400/81786 DPD sent/recv: 00000000/00000000   
vd: root/0   
name: to_HQ   
version: 1   
interface: port13 42   
addr: 173.1.1.1:500 -> 11.101.1.1:500   
created: 1013s ago assigned IPv4 address: 11.11.11.1/255.255.255.252   
IKE SA: created 1/1 established 1/1 time $0 / 0 / 0$ ms IPsec SA: created 1/1 established 1/1 time $0 / 0 / 0$ ms id/spi: 95 255791bd30c749f4/c2505db65210258b direction: initiator status: established 1013-1013s ago = 0ms proposal: aes128-sha256 key: bb101b9127ed5844-1582fd614d5a8a33 lifetime/rekey: 86400/85086 DPD sent/recv: 00000000/00000010 

l IPsec phase2 tunnel status: diagnose vpn tunnel list 

list all ipsec tunnel in vd 0   
----   
nname=L2tpoIPsec ver=1 serial $= 6$ 172.16.200.4:0->0.0.0.0:0 tun_id $= 0.0.0.0$ bound_if $\equiv$ 4 lgwy $\equiv$ static/1 tun $\equiv$ intf/0 mode $\equiv$ dialup/2 encaps $\equiv$ none/24 options[0018] $\equiv$ npu create_dev proxyid_num $\equiv$ 0 child_num $\equiv$ 0 refcnt $= 10$ ilast $= 13544$ olast $= 13544$ ad $= /0$ stat: rxp $\equiv$ 0 txp $\equiv$ 0 rxb $\equiv$ 0 txb $\equiv$ 0   
dpd: mode $\equiv$ on-idle on $\equiv$ 0 idle $= 60000ms$ retry $= 3$ count $= 0$ seqno $= 0$ natt: mode $\equiv$ none draft $= 0$ interval $= 0$ remote_port $= 0$ run_tally $= 0$ ----   
name $\equiv$ to_HQ ver $= 1$ serial $= 7$ 173.1.1.1:0->11.101.1.1:0 tun_id $= 11.101.1.1$ bound_if $\equiv$ 42 lgwy $\equiv$ static/1 tun $\equiv$ intf/0 mode $\equiv$ auto/1 encap $\equiv$ none/8 options[0008] $\equiv$ npu proxyid_num $\equiv$ 1 child_num $\equiv$ 0 refcnt $= 13$ ilast $= 10$ olast $= 1112$ ad $= /0$ stat: rxp $\equiv$ 1 txp $\equiv$ 4 rxb $\equiv$ 152 txb $= 336$ 

```txt
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=5  
natt: mode=none draft=0 interval=0 remote_port=0  
proxyid=to_HQ proto=0 sa=1 ref=2 serial=1  
src: 0:0.0.0.0/0.0.0.0:0  
dst: 0:0.0.0.0/0.0.0.0:0  
SA: ref=6 options=10226 type=00 soft=0 mtu=1438 expire=41773/0B replaywin=2048 seqno=5 esn=0 replaywin_lastseq=00000002 itn=0  
life: type=01 bytes=0/0 timeout=42900/43200  
dec: spi=ca64644a esp=aes key=16 6cc873fdef91337a6cf9b6948972c90f ah=sha1 key=20 e576dbe3ff92605931e5670ad57763c50c7dc73a  
enc: spi=747c10c8 esp=aes key=16 5060ad8d0da6824204e3596c0bd762f4 ah=sha1 key=20 52965cbd5b6ad95212fc825929d26c0401948abe  
dec: pkts/bytes=1/84, enc: pkts/bytes=4/608  
npu_flag=03 npu_rglyw=11.101.1.1 npu_lgwy=173.1.1.1 npu_solid=5 dec_npuid=2 enc_npuid=2 
```

l Packets encrypted/decrypted counter: diagnose vpn ipsec status 

```txt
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
null : 0 1.  
des : 0 1.  
3des : 0 1.  
aes : 337152 46069  
aes-gcm : 0 1.  
aria : 0 1.  
seed : 0 1.  
chacha20poly1305 : 0 1.  
Integrity (generated/validated)  
null : 0 1.  
md5 : 0 1.  
sha1 : 337152 46069  
sha256 : 0 1.  
sha384 : 0 1. 
```

sha512 : 0 1. 

# NPU Host Offloading:

Encryption (encrypted/decrypted) 

null :  0 1. 

des : 0 1. 

3des : 0 1. 

aes : 38 1. 

aes-gcm : 0 1. 

aria : 0 1. 

seed :  0 1. 

chacha20poly1305 : 0 1. 

# Integrity (generated/validated)

null :  0 1. 

md5 :  0 1. 

sha1 : 38 1. 

sha256 : 0 1. 

sha384 : 0 1. 

sha512 :  0 1. 

# CP8:

Encryption (encrypted/decrypted) 

null :  0 1. 

des :  0 1. 

3des : 1337 1582 

aes : 71 11426 

aes-gcm : 0 1. 

aria :  0 1. 

seed :  0 1. 

chacha20poly1305  :  0 1. 

# Integrity (generated/validated)

null :  0 1. 

md5 : 48 28 

sha1 : 1360 12980 

sha256 :  0 1. 

sha384 : 0 1. 

sha512 : 0 1. 

# SOFTWARE:

Encryption (encrypted/decrypted) 

null : 0 1. 

des : 0 1. 

: 0 1. 

aes :  0 1. 

aes-gcm :  0 1. 

aria :  0 1. 

seed : 0 1. 

chacha20poly1305 : 0 1. 

# Integrity (generated/validated)

null :  0 1. 

md5 :  0 1. 

sha1 :  0 1. 

```txt
sha256 :0 1.   
sha384 :0 1.   
sha512 :0 1. 
```

l diagnose debug application ike -1 

l diagnose vpn ike log filter rem-addr4 11.101.1.1 

l diagnose vpn ike log filter loc-addr4 173.1.1.1 

ike 0:to_HQ:101: initiator: aggressive mode is sending 1st message...  
ike 0:to_HQ:101: cookie dff03f1d4820222a/000000000000000  
ike 0:to_HQ:101: sent IKE msg (agg_i1send): 173.1.1.1:500->11.101.1.1:500, len=912, id=dff03f1d4820222a/00000000000000  
ike 0: comes 11.101.1.1:500->173.1.1.1:500, ifindex=42...  
ike 0: IKEv1 exchange=Aggressive id=dff03f1d4820222a/6c2caf4DCF5bab75 len=624  
ike 0: to_HQ:101: initiator: aggressive mode get 1st response...  
ike 0: to_HQ:101: VID RFC 3947 4A131C81070358455C5728F20E95452F  
ike 0: to_HQ:101: VID DPD AFCAD71368A1F1C96B8696FC77570100  
ike 0: to_HQ:101: DPD negotiated  
ike 0: to_HQ:101: VID draft-ietf-ipsra-isakmp-xauth-06.txt 09002689DFD6B712  
ike 0: to_HQ:101: VID CISCO-UNITY 12F5F28C457168A9702D9FE274CCO204  
ike 0: to_HQ:101: peer supports UNITY  
ike 0: to_HQ:101: VID FORTIGATE 8299031757A36082C6A621DE0000000  
ike 0: to_HQ:101: peer is [[QualityAssurance62/FortiGate]]/FortiOS (v0 b0)  
ike 0: to_HQ:101: VID FRAGMENTATION 4048B7D56EBCE88525E7DE7F00D6C2D3  
ike 0: to_HQ:101: VID FRAGMENTATION 4048B7D56EBCE88525E7DE7F00D6C2D3C000000  
ike 0: to_HQ:101: peer identifier IPV4_ADDR 11.101.1.1  
ike 0: to_HQ:101: negotiation result  
ike 0: to_HQ:101: proposal id = 1:  
ike 0: to_HQ:101: protocol id = ISAKMP;  
ike 0: to_HQ:101: trans_id = KEY_IKE.  
ike 0: to_HQ:101: encapsulation = IKE/none  
ike 0: to_HQ:101: type=OAKLEY_ENCRYPT_ALG, val=AES_CBC, key-len=128  
ike 0: to_HQ:101: type=OAKLEY_HASH_ALG, val=SHA2_256.  
ike 0: to_HQ:101: type=AUTH_METHOD, val=PRESHARED_KEY_XAUTH_I.  
ike 0: to_HQ:101: type=OAKLEY_GROUP, val=MODP2048.  
ike 0: to_HQ:101: ISAKMP SA lifetime=86400  
ike 0: to_HQ:101: received NAT-D payload type 20  
ike 0: to_HQ:101: received NAT-D payload type 20  
ike 0: to_HQ:101: selected NAT-T version: RFC 3947  
ike 0: to_HQ:101: NAT not detected  
ike 0: to_HQ:101: ISAKMP SA dff03f1d4820222a/6c2caf4DCF5bab75 key  
16:D81CAE6B2500435BFF195491E8O148F3  
ike 0: to_HQ:101: PSK authentication succeeded  
ike 0: to_HQ:101: authentication OK  
ike 0: to_HQ:101: add INITIAL-CONTACT  
ike 0: to_HQ:101: sent IKE msg (agg_i2send): 173.1.1.1:500->11.101.1.1:500, len=172, id=dffo3f1d482O222a/6c2caf4DCF5bab75  
ike 0: to_HQ:1O1: established IKE SA dffo3f1d482O222a/6c2caf4DCF5bab75  
ike 0: comes 1l. $^{*}I_{\perp}$ . $^{*}I_{\perp}$ .. $^{*}I_{\perp}$ .. $^{*}I_{\perp}$ .. $^{*}I_{\perp}$ .. $^{*}I_{\perp}$ .. $^{*}I_{\perp}$ .. $^{*}I_{\perp}$ .. $^{*}I_{\perp}$ .. $^{*}I_{\perp}$ .. $^{*}$ .. 

```txt
ike 0:to_HQ:101: modecfg type 16522 request 0:  
ike 0:to_HQ:101: sent IKE msg (cfg_send): 173.1.1.1:500->11.101.1.1:500, len=108, id=dff03f1d4820222a/6c2caf4dcf5bab75:97d88fb4  
ike 0: comes 11.101.1.1:500->173.1.1.1:500, ifindex=42...  
ike 0: IKEv1 exchange=Mode config id=dff03f1d4820222a/6c2caf4dcf5bab75:3724f295 len=92  
ike 0: to_HQ:101: sent IKE msg (cfg_send): 173.1.1.1:500->11.101.1.1:500, len=92, id=dff03f1d4820222a/6c2caf4dcf5bab75:3724f295  
ike 0: to_HQ:101: initiating modecfg pull from peer  
ike 0: to_HQ:101: modecfg request APPLICATION_VERSION  
ike 0: to_HQ:101: modecfg request INTERNAL_IP4_ADDRESS  
ike 0: to_HQ:101: modecfg request INTERNAL_IP4_NETMASK  
ike 0: to_HQ:101: modecfg request UNITY_SPLIT_INCLUDE  
ike 0: to_HQ:101: modecfg request UNITY_PFS  
ike 0: to_HQ:101: sent IKE msg (cfg_send): 173.1.1.1:500->11.101.1.1:500, len=140, id=dff03f1d4820222a/6c2caf4dcf5bab75:3bca961f  
ike 0: comes 11.101.1.1:500->173.1.1.1:500, ifindex=42...  
ike 0: IKEv1 exchange=Mode config id=dff03f1d4820222a/6c2caf4dcf5bab75:3bca961f len=172  
ike 0: to_HQ:101: modecfg type 1 response 4:OB0B0B01  
ike 0: to_HQ:101: modecfg received INTERNAL_IP4_ADDRESS 11.11.11.1  
ike 0: to_HQ:101: modecfg type 2 response 4:FFFFFFC  
ike 0: to_HQ:101: modecfg received INTERNAL_IP4_NETMASK 255.255.255.252  
ike 0: to_HQ:101: modecfg received UNITY_PFS 1  
ike 0: to_HQ:101: modecfg type 28676 response  
28:OA016400FFFFFFF000000000000A016500FFFFFFF00000000000  
ike 0: to_HQ:101: modecfg received UNITY_SPLIT_INCLUDE 0 10.1.100.0/255.255.255.0:0 local port  
O  
ike 0: to_HQ:101: modecfg received UNITY_SPLIT_INCLUDE 0 10.1.101.0/255.255.255.0:0 local port  
O  
ike 0: to_HQ:101: modecfg received APPLICATION_VERSION 'FortiGate-100D v6.0.3, buildD20D, 18D DGA'  
ike 0: to_HQ: modecfg add 11.11.11.1/255.255.255.252 to 'to_HQ'/58  
ike 0: to_HQ: set oper up  
ike 0: to_HQ: schedule auto-negotiate  
ike 0: to_HQ: 101: no pending Quick-Mode negotiations  
ike shrank heap by 159744 bytes  
ike 0: to_HQ: to_HQ: IPsec SA connect 42 173.1.1.1->11.101.1.1:O  
ike 0: to_HQ: to_HQ: using existing connection 
```

```txt
# ike 0:to_HQ:to_HQ: config found  
ike 0:to_HQ:to_HQ: IPsec SA connect 42 173.1.1.1->11.101.1.1:500 negotiating  
ike 0:to_HQ:101: cookie dff03f1d4820222a/6c2caf4DCF5bab75:32f4cc01  
ike 0:to_HQ:101: to_HQ:259: initiator selectors 0 0:0.0.0.0/0.0.0.0:0->0:0.0.0.0/0.0.0.0:0  
ike 0:to_HQ:101: sent IKE msg (quick_i1send): 173.1.1.1:500->11.101.1.1:500, len=620,  
id=dff03f1d4820222a/6c2caf4DCF5bab75:32f4cc01  
ike 0: comes 11.101.1.1:500->173.1.1.1:500, ifindex=42....  
ike 0: IKEv1 exchange=Quick id=dff03f1d4820222a/6c2caf4DCF5bab75:32f4cc01 len=444  
ike 0:to_HQ:101: to_HQ:259: responder selectors 0:0.0.0.0/0.0.0.0:0->0:0.0.0.0/0.0.0.0:0  
ike 0:to_HQ:101: to_HQ:259: my proposal:  
ike 0:to_HQ:101: to_HQ:259: proposal id = 1:  
ike 0:to_HQ:101: to_HQ:259: protocol id = IPSEC_ESP:  
ike 0:to_HQ:101: to_HQ:259: PFS DH group = 14  
ike 0:to_HQ:101: to_HQ:259: trans_id = ESP_AESCBC (key_len = 128) 
```

```txt
ike 0:to_HQ:101:to_HQ:259: encapsulation = ENCapsulation_MODE_TUNNEL  
ike 0:to_HQ:101:to_HQ:259: type = AUTH_ALG, val=SHA1  
ike 0:to_HQ:101:to_HQ:259: trans_id = ESP_AESCBC (key_len = 256)  
ike 0:to_HQ:101:to_HQ:259: encapsulation = ENCapsulation_MODE_TUNNEL  
ike 0:to_HQ:101:to_HQ:259: type = AUTH_ALG, val=SHA1  
ike 0:to_HQ:101:to_HQ:259: trans_id = ESP_AESCBC (key_len = 128)  
ike 0:to_HQ:101:to_HQ:259: encapsulation = ENCapsulation_MODE_TUNNEL  
ike 0:to_HQ:101:to_HQ:259: type = AUTH_ALG, val=SHA2_256  
ike 0:to_HQ:101:to_HQ:259: trans_id = ESP_AESCBC (key_len = 256)  
ike 0:to_HQ:101:to_HQ:259: encapsulation = ENCapsulation_MODE_TUNNEL  
ike 0:to_HQ:101:to_HQ:259: type = AUTH_ALG, val=SHA2_256  
ike 0:to_HQ:101:to_HQ:259: trans_id = ESP_AES_GCM_16 (key_len = 128)  
ike 0:to_HQ:101:to_HQ:259: encapsulation = ENCapsulation_MODE_TUNNEL  
ike 0:to_HQ:101:to_HQ:259: type = AUTH_ALG, val=NULL  
ike 0:to_HQ:101:to_HQ:259: trans_id = ESP_AES_GCM_16 (key_len = 256)  
ike 0:to_HQ:101:to_HQ:259: encapsulation = ENCapsulation_MODE_TUNNEL  
ike 0:to_HQ:101:to_HQ:259: type = AUTH_ALG, val=NULL  
ike 0:to_HQ:101:to_HQ:259: trans_id = ESP_CHACHA20_POLY1305 (key_len = 256)  
ike 0:to_HQ:101:to_HQ:259: encapsulation = ENCapsulation_MODE_TUNNEL  
ike 0:to_HQ:101:to_HQ:259: type = AUTH_ALG, val=NULL  
ike 0:to_HQ:101:to_HQ:259: incoming proposal:  
ike 0:to_HQ:101:to_HQ:259: proposal id = 1;  
ike 0:to_HQ:101:to_HQ:259: protocol id = IPSEC_ESP;  
ike 0:to_HQ:101:to_HQ:259: PFS DH group = 14  
ike 0:to_HQ:101:to_HQ:259: trans_id = ESP_AES CBC (key_len = 128)  
ike 0:to_HQ:101:to_HQ:259: encapsulation = ENCapsulation_MODE_TUNNEL  
ike 0:to_HQ:101:to_HQ:259: type = AUTH_ALG, val=SHA1  
ike 0:to_HQ: schedule auto-negotiate  
ike 0:to_HQ:101:to_HQ:259: replay protection enabled  
ike 0:to_HQ:101:to_HQ:259: SA life soft seconds=42902.  
ike 0:to_HQ:101:to_HQ:259: SA life hard seconds=43200.  
ike 0:to_HQ:101:to_HQ:259: IPsec SA selectors #src=1 #dst=1  
ike 0:to_HQ:101:to_HQ:259: src 0 4 0.0.0.0/0.0.0.0;  
ike 0:to_HQ:101::to_HQ::259:: dst 0 4 0.0.0.0/0.0.0.0;  
ike 0::to_HQ::101::to_HQ::259:: add IPsec SA; SPIs=ca64644b/747c10c9  
ike 0::to_HQ::101::to_HQ::259:: IPsec SA dec spi ca64644b key 16:D5C60F1A3951B288CE4DEC7E04D2119D  
auth 20:F872A7A26964208A9AA368A31AEFA3DB3F3780BC  
ike 0::to_HQ::101::to_HQ::259:: IPsec SA enc spi 747c10c9 key 16:97952E1594F718128D9D7B09400856EA  
auth 20:D5E5BC45A9D5A9A4631E911932F5650A4639A37  
ike 0::to_HQ::101::to_HQ::259:: added IPsec SA; SPIs=ca64644b/747c10c9  
ike 0::to_HQ::101::to_HQ::259:: sending SNMP tunnel UP trap  
ike 0::to_HQ::101::sent IKE msg (quick_i2send): 173.1.1.1.500->11.101.1.1.500, len=76,  
id=dfff03f1d482022a/6c2caf4df5bab75;32f4cc0 
```

l Flush a Phase2 tunnel security association (SA) by name: 

l List the tunnels: diagnose vpn tunnel list 

l Pick and flush the specific tunnel or tunnels: diagnose vpn tunnel flush <name> [<name>] ... [<name>] 

# diagnose vpn tunnel list list all ipsec tunnel in vd 0 

```ini
name=ng-vpn-access_0 ver=2 serial=3 203.0.113.2:4500->198.51.100.2:57245  
nexthop=203.0.113.3 tun_id=10.100.66.10 tun_id6::10.0.0.3 status=up dst_mtu=1500 weight=1  
bound_if=5 real_if=5 lgwy-static/1 tun=intf mode=dial_inst/3 encap=none/74664 options  
[123a8]=npu rgwy-chg rport-chg frag-rfc run_state=0 role=primary acceptTraffic=1  
overlay_id=0  
parent=ng-vpn-access index=0  
proxyid_num=1 child_num=0 refcnt=6 ilast=2 olast=44301916 ad=/0  
stat: rxp=212 txp=0 rxb=16883 txb=0  
dpd: mode=on-demand on=1 status=ok idle=20000ms retry=3 count=0 seqno=0  
natt: mode=keepalive draft=0 interval=10 remote_port=57245  
fec: egress=0 ingress=0  
proxyid=ng-vpn-access proto=0 sa=1 ref=2 serial=1 add-route  
src: 0:0.0.0.0-255.255.255.255:0  
dst: 0:10.100.66.10-10.100.66.10:0  
SA: ref=3 options=20682 type=00 soft=0 mtu=1422 expire=42922/0B replaywin=2048  
seqno=1 esn=0 replaywin_lastseq=00000d4 qat=0 rekey=0 hash_search_len=1  
life: type=01 bytes=0/0 timeout=43188/43200  
dec: spi=c595e5cb esp=aes key=16 25f56b4270d642a53b3286c776568ad3  
ah=sha1 key=20 ee4b56346a0ea6d307110281a4fbb245a610230c  
enc: spi=7c9076c5 esp=aes key=16 3b57c313c14532d7bea2a5bd4a0f4788  
ah=sha1 key=20 1f8cf4a88dd78a7bf2b0db25910d42b7a6a9b30a  
dec: pkts/bytes=212/16883, enc: pkts/bytes=0/0  
npu_flag=00 npu_rgly=198.51.100.2 npu_lgly=203.0.113.2 npu_solid=1 dec_npuid=0 enc_  
npubid=0  
name=ng-vpn-access_1 ver=2 serial=4 203.0.113.2:4500->198.51.100.3:49205  
nexthop=203.0.113.3 tun_id=10.100.66.11 tun_id6::10.0.0.4 status=up dst_mtu=0 weight=1  
bound_if=5 real_if=0 lgwy-static/1 tun=intf mode=dial_inst/3 encap=none/74664 options  
[123a8]=npu rgwy-chg rport-chg frag-rfc run_state=0 role=primary acceptTraffic=1  
overlay_id=0  
parent=ng-vpn-access index=1  
proxyid_num=1 child_num=0 refcnt=6 ilast=0 olast=44301916 ad=/0  
stat: rxp=29 txp=0 rxb=2507 txb=0  
dpd: mode=on-demand on=1 status=ok idle=20000ms retry=3 count=0 seqno=0  
natt: mode=keepalive draft=0 interval=10 remote_port=49205  
fec: egress=0 ingress=0  
proxyid=ng-vpn-access proto=0 sa=1 ref=2 serial=1 add-route  
src: 0:0.0.0.0-255.255.255.255:0  
dst: 0:10.100.66.11-10.100.66.11:0  
SA: ref=3 options=20682 type=0o soft=O mtu = 128O expire = 43178/OB replaywin = 2O48  
seqno = 1 ensn = 0 replaywin_lastseq = 0 0 0 0 0 1 d qat =  O rekey =  O hash_search_len = 1  
life: type =  O bytes =  O / O timeout = 43188/432Oo  
dec: spi=c595e5cc esp=aes key = 16 4aIc46Oa5A4Obb3IfAoffBd5B9fc58  
ah = sha I key = 2O de954Off86798efIc9856a2bO59ceO4d8ceb3ce  
enc: spi = 2Ia959I sp = aes key = 16 29O3859Ib7a6d67ea92d4O356O9f3I78  
ah = sha I key = 2O bIb4Oa3I9f7a948c86d3bb3Of9a69f9fOc9ea  
dec: pkts/bytes = 29/25O7, enc: pkts/bytes =  O/ O  
npu_flag =  O npu_rgly = 198.51.1OO.3 npu_lgly = 2O3. O.IIOIO.ODEC_npuid = O enc_ 
```

npuid $= 0$ name $\equiv$ ng-vpn-access ver $= 2$ serial $= 1$ 203.0.113.2:0->0.0.0.0:0 nexthop $= 203.0$ .113.3 tun_ id $= 10.0.0.1$ tun_id6 $\coloneqq$ :10.0.0.1 status $\equiv$ up dst_mtu $= 0$ weight $= 1$ bound_if $= 5$ real_if $= 0$ lgwy $\equiv$ static/1 tun $\equiv$ intf mode $\equiv$ dialup/2 encap $\equiv$ none/552 options[0228] $\equiv$ npu frag-rfc role $\equiv$ primary acceptTraffic $\equiv 1$ overlay_id $= 0$ proxyid_num $= 0$ child_num $= 2$ refcnt $= 4$ ilast $= 44301916$ olast $= 44301916$ ad $= /0$ stat: rxp $= 357$ txp $= 0$ rxb $= 28890$ txb $= 0$ dpd: mode $\equiv$ on-demand on $= 0$ status $\equiv$ ok idle $= 20000ms$ retry $= 3$ count $= 0$ seqno $= 0$ natt: mode $\equiv$ none draft $= 0$ interval $= 0$ remote_port $= 0$ fec: egress $= 0$ ingress $= 0$ 

```ini
# diagnose vpn tunnel flush ng-vpn-access_0
# diagnose vpn tunnel list
list all ipsec tunnel in vd 0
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
.
.
....
#
..
?
#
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
....
#
......
..
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... ...
... 
... ...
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
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......)
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
......
...... = 0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0 . 1234567898ef1c9856a2b059ce04d8ceb3ceenc: spi=c595e5cc esp=aes key=16 4a1c4602a540bb31f4a01f8bd5b9fc58 ah=sha1 key=20 de95405ff86798ef1c9856a2b059ce04d8ceb3ceenc: spi=218a9591 esp=aes key=16 29038591b7a6d67ea92d4035609f3178 ah=sha1 key=20 b11fb40a319f57a948c86d3bb30f9a69f9f0c9ea dec: pkts/bytes=74/5784, enc: pkts/bytes=0/0 npu_flag=00 npu_rgwy=198.51.100.3 npu_lgwy=203.0.113.2 npu_solid=2 dec_npuid=0 enc_npuid=0 ......
name=ng-vpn-access ver=2 serial=1 203.0.113.2:0->0.0.0:0 nexthop= tun_id=10.0.0.1 tun_id=::10.0.0.1 status=up dst_ctu=0 weight=1 bound_if=5 real_if=0 lgwy-static/1 tun=intf mode=dialup/2 encaps=none/552 options[0228]=npu frag-rfc role=primary acceptTraffic=1 overlay_id=0 ......
proxyid_num=0 child_num=1 refcnt=3 ilast=44301940 olast=44301940 ad=/0 stat: rxp=412 txp=0 rxb=32977 txb=0 dpd: mode=on-demand on=0 status=ok idle=2000ms retry=3 count=0 seqno=0 
```

natt:mode=none draft $\coloneqq 0$ interval $= 0$ remote_port $= 0$ fec:egress $= 0$ ingress $= 0$ 

l See debug messages while the tunnel is being flushed: 

l diagnose debug application ike -1 

l diagnose debug enable 

```txt
# diagnose vpn tunnel flush ng-vpn-access_0  
ike V=root:0:ng-vpn-access_0: admin flush IPsec SAs  
ike V=root:0:ng-vpn-access_0: going to be deleted  
ike V=root:0:ng-vpn-access_0: sent tunnel-down message to EMS: (fct-uid=9A016B5A6E914B42AD4168C066EB04CA, intf=ng-vpn-access_0, addr=10.100.66.10, vdom=root)  
ike V=root:0:ng-vpn-access_0: flushing  
ike V=root:0:ng-vpn-access_0: deleting IPsec SA with SPI 4c04e46a  
ike V=root:0:ng-vpn-access_0:ng-vpn-access: deleted IPsec SA with SPI 4c04e46a, SA count: 0  
ike V=root:ng-vpn-access_0: ng-vpn-access:0: del route 10.100.66.10/255.255.255.255 tunnel 10.100.66.10 oif ng-vpn-access(16) metric 15 priority 1  
ike V=root:0:ng-vpn-access_0: sending SNMP tunnel DOWN trap for ng-vpn-access  
ike V=root:0:ng-vpn-access_0: remote selector down event 10.100.66.10 (devidx=16)  
ike V=root:0:ng-vpn-access_0: user 'tsmith' 10.100.66.10 del  
ike V=root:0:ng-vpn-access_0:ng-vpn-access: delete  
ike V=root:0:ng-vpn-access_0: flushed  
ike V=root:0:ng-vpn-access_0:1: send informational  
ike 0:ng-vpn-access_0: enc 000000801000000706050403020107  
ike 0:ng-vpn-access_0: out  
D2AC0DCA7ACF1905BD68AE1C9065DEF72E202500000000000502A00003408EDAD27D533547E17DB2EB3A9  
DC7C5DF2151C08B8E99D56D78075056233ABB86CCC2E1566  
104FFF6C0996E5209103C5  
ike V=root:0:ng-vpn-access_0: sent IKE msg (INFORMATIONAL): 203.0.113.2:4500->198.51.100.2:61368, len=80, vrf=0, id=d2ac0dca7acf1905/bd68ae1c9065def7, oif=5  
ike V=root:0:ng-vpn-access_0: modecfg release 10.100.66.10/255.255.255.255  
ike V=root:0:ng-vpn-access_0: delete dynamic 
```

l Flush all Phase2 tunnel SAs without specifying a name: diagnose vpn tunnel flush 

```ini
# diagnose vpn tunnel list   
list all ipsec tunnel in vd 0   
name=ng-vpn-access ver=2 serial=1 203.0.113.2:0->0.0.0.0:0 nexthop= tun_id=10.0.0.1 tun_ id6=:10.0.0.1 status=up dst_mtu=0 weight=1   
bound_if=5 real_if=0 lgwy=static/1 tun=intf mode=dialup/2 encaps=none/552 options[0228]=npu frag-rfc role=primary acceptTraffic=1 overlay_id=0   
proxyid_num=0 child_num=0 refcnt=2 ilast=44301952 olast=44301952 ad=/0   
stat: rxp=430 txp=0 rxb=34189 txb=0   
dpd: mode=on-demand on=0 status=ok idle=20000ms retry=3 count=0 seqno=0   
natt: mode=none draft=0 interval=0 remote_port=0   
fec: egress=0 ingress=0 
```

l View the Phase1 gateway: diagnose vpn ike gateway list 

vd: root/0   
name: ng-vpn-access_0   
version: 2   
interface: port3 5   
addr: 203.0.113.2:4500 -> 198.51.100.2:52368   
tun_id: 10.100.66.10/::10.0.0.5   
remote_location: 0.0.0.0   
network-id: 0   
transport: UDP   
created: 188s ago   
eap-user: tsmith   
2FA: no   
groups: LDAP-Administrator 4   
peer-id: 198.51.100.2   
peer-id-auth: no   
FortiClient UID: 9A016B5A6E914B42AD4168C066EB04CA   
assigned IPv4 address: 10.100.66.10/255.255.255.255   
nat: me peer   
pending-queue: 0   
PPK: no   
IKE SA: created 1/1 established 1/1 time 5130/5130/5130 ms   
IPsec SA: created 1/1 established 1/1 time $0 / 0 / 0$ ms id/spi:7 e05dcbd4346e9e3f/cf853d169817be83 direction: responder status: established 188-183s ago = 5130ms proposal: aes256-sha256 child: no SK_ei: 41dd4ed657a5588d-8cd005291374945a-251931ff73ebba0f-738b3651faaa843a SK_er: 65bfcdf70d63f4e2-08c7f995aae55c0f-04c98ee186246de3-18c3ddfa159ba747 SK_ai: 96bb92713a04f6c5-6371892639daa541-b07a706cc4b180f9-d3fa04772efc16fd SK_ar: d465e491b24362e0-454f3670cb8dc264-3bad9d1c7f890d90-e9047b00a5ebd7f1 PPK: no message-id sent/recv: 0/29 QKD: no PQC-KEM (IKE): no PQC-KEM (all IPsec): no lifetime/rekey: 86400/85946 DPD sent/recv: 0000000/00000000 peer-id: 198.51.100.2   
vd: root/0   
name: ng-vpn-access_1   
version: 2   
interface: port3 5   
addr: 203.0.113.2:4500 -> 198.51.100.3:59702   
tun_id: 10.100.66.11/::10.0.0.6   
remote_location: 0.0.0.0   
network-id: 0   
transport: UDP   
created: 138s ago 

eap-user: tsmith   
2FA: no   
groups: LDAP-Administrator 4   
peer-id: 198.51.100.3   
peer-id-auth: no   
FortiClient UID: 9A016B5A6E914B42AD4168C066EB04CA   
assigned IPv4 address: 10.100.66.11/255.255.255.255   
nat: me peer   
pending-queue: 0   
PPK: no   
IKE SA: created 1/1 established 1/1 time 5130/5130/5130 ms   
IPsec SA: created 1/1 established 1/1 time $0 / 0 / 0$ ms id/spi: 8 6d9d6fc4a5f65a09/c02126815c1931cd direction: responder status: established 138-133s ago = 5130ms proposal: aes256-sha256 child: no SK_ei: 888bb8b6ca8a387a-61487120a2243997-e6e7b227ae06600a-e77a9b89fe0158e0 SK_er: 1099088559585d0f-f30e1ffe23a7ac03-3ae7d65a8b8f178f-fc17ad65c018dd99 SK_ai: 55a06b7336ca937f-25d5cc8583e8688a-18b9cdbdbdb60336-9f412fd9c5baafa5 SK_ar: e30739bcfc070e6a-e7ef36a3857eb0c6-7d6b4d1acc6d960b-9c72889da9fa93bb PPK: no message-id sent/recv: 0/24 QKD: no PQC-KEM (IKE): no PQC-KEM (all IPsec): no lifetime/rekey: 86400/85996 DPD sent/recv: 00000000/00000000 peer-id: 198.51.100.3 

l Filter a gateway by its local address, and then flush it: 

l diagnose vpn ike gateway filter loc-addr4 203.0.113.2 203.0.113.8 

l diagnose vpn ike gateway clear 

# Agentless VPN

A Virtual Private Network (VPN) allows remote users to securely access private networks over the Internet, protecting data from unauthorized access. Employees working remotely can use a VPN to connect securely to their office network. VPNs also enable secure interconnectivity between multiple office locations. 

Agentless VPN uses the Secure Socket Layer (SSL) protocol to establish a secure tunnel through a web browser, eliminating the need for a dedicated VPN client. Operating at the application layer of the OSI model, it provides clientless access to specific network resources without additional software installation. 

Users authenticate to FortiGate's Agentless VPN web portal, which provides access to network services and resources, including HTTP/HTTPS, Telnet, FTP, SMB/CIFS, VNC, RDP, and SSH. When a user starts a connection to a server from the web portal, FortiOS proxies the communication with the server. All communication between the FortiGate and the user continues over HTTPS, regardless of the service being accessed. 

Agentless VPN security restricts and validates HTTP messages sent from clients to FortiGate. With advanced checks and binary code verification, FortiGate automatically detects and blocks certain HTTP methods that could be exploited for unauthorized access attempts. By implementing this proactive defense, FortiGate enhances the security of its Agentless VPN feature, ensuring a safer environment for users. 

Agentless VPN can be used when you require: 

l A clientless solution in which all remote services are accessed through a web portal 

l Tight control over the contents of the web portal 

l Limited services to be provided to the remote users 

Considerations to use Agentless VPN: 

l Multiple applications and protocols are not supported. 

l VNC and RDP access might have limitations, such as unsupported shortcut keys. 

l In some configurations, RDP can consume a significant amount of memory and CPU resources. 

l Firewall performance might decrease as remote usage increases. 

l Highly customized web pages might render incorrectly. 

Alternative remote-access solutions in FortiOS are IPsec VPN on page 2583 and Zero Trust Network Access on page 1504. 

To overcome the limitations of Agentless VPN, consider using IPsec VPN, which requires the FortiClient VPN agent to be installed on the remote endpoint. The FortiClient VPN client is available in both free and paid tiers, offering enhanced security and performance. For supported operating systems, refer to the FortiClient Technical Specifications. 

For the highest VPN throughput and reliability, configure a dial-up IPsec VPN, which provides superior performance compared to SSL-based VPN solutions. See FortiClient as dialup client on page 2736. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/54004baaeb5d7823da9fdf59f56c7d81a5754670e75cfe9bcd5e83ad157ee199.jpg)


By default, the VPN > Agentless VPN and VPN > Agentless VPN Settings menus are hidden from the GUI and the CLI. 

To enable Agentless VPN, enter: 

```txt
config system global set sslvpn-web-mode enable end 
```

To enable Agentless VPN feature visibility in the CLI, enter: 

```txt
config system settings set gui-sslvpn enable end 
```

To enable Agentless VPN feature visibility in the GUI, go to System $>$ Feature Visibility, enable Agentless VPN, and click Apply. 

When sslvpn-web-mode is disabled, an error message appears when users access the Agentless VPN web portal by navigating to the listening IP address, domain, or port. 

A user must have valid username and password credentials to log in to an Agentless VPN web portal. Other multi-factor authentication components may also be configured and required, such as FortiTokens. 

After logging in, the Agentless VPN web portal page appears: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/015c897a4e231569c9a747591e224bceb66a261cae0fd6661e93bc065a0eef5b.jpg)


An Agentless VPN web portal includes the following features: 

l The session information is displayed in the right corner of the top banner. This includes the elapsed time since logging in and the volume of inbound and outbound HTTP and HTTPS traffic. 

l The Launch FortiClient button appears if FortiClient is installed. Click the button to open the FortiClient Remote Access tab. FortiClient does not automatically create a VPN connection based on the webmode connection information. 

l The Download FortiClient button downloads the FortiClient application for various operating systems. 

l The Bookmarks widget includes links to network resources (administrator-defined bookmarks), and users can create their own bookmarks. 

l The Quick Connection dropdown menu enables a connection to network resources without using or creating a bookmark. 

The following topics provide information about Agentless VPN in FortiOS: 

l Agentless VPN portal configurations on page 3067 

l Quick Connection tool on page 3068 

l Agentless VPN bookmarks on page 3070 

l Agentless VPN for remote users on page 3073 

l Customizing the RDP display size on page 3077 

l Showing the Agentless VPN web portal login page in the browser's language on page 3081 

l Agentless VPN protocols on page 3087 

l Agentless VPN security best practices on page 3088 

l Agentless VPN authentication on page 3096 

l Disable the clipboard for Agentless VPN RDP connections on page 3188 

l Post-Quantum Cryptography for Agentless VPN New on page 3193 

l Agentless VPN troubleshooting on page 3197 

# Agentless VPN portal configurations

An Agentless VPN portal enables users to access network resources through a secure channel using a web browser. System administrators can configure login privileges and available network resources for users. The portal configuration determines what displays for users logged in to the portal. Both system administrators and users can customize the Agentless VPN portal. 

The following predefined, default Agentless VPN portal configurations are available with specific settings for Agentless VPN: 

l full-access: Agentless VPN is enabled. 

l tunnel-access: Agentless VPN is disabled. 

l web-access: Agentless VPN is enabled. 

Custom Agentless VPN portals can also be configured. 

# To configure a custom Agentless VPN portal:

1. Go to VPN > Agentless VPN Portals and click Create New. 

2. Configure the following settings as needed: 

<table><tr><td>GUI option</td><td>Description</td></tr><tr><td>Name</td><td>Enter the portal name.</td></tr><tr><td>Limit Users to One Agentless VPN Connection at a Time</td><td>This option is disabled by default. When enabled, once a user logs in to the portal, they cannot go to another system and log in with the same credentials again.</td></tr><tr><td>Web Mode</td><td>This option enables or disables Agentless VPN. By default, this option is enabled for new Agentless VPN portals and hidden from the GUI. The option is visible in the GUI after being disabled using the CLI.</td></tr></table>

<table><tr><td>GUI option</td><td>Description</td></tr><tr><td>Portal Message</td><td>Enter a message that appears at the top of the web portal screen (default = Agentless VPN Portal).</td></tr><tr><td>Theme</td><td>Select a color theme from the dropdown.</td></tr><tr><td>Default protocol</td><td>Select the default protocol to be visible under Quick Connection.</td></tr><tr><td>Show Session Information</td><td>Enable to display session information in the top banner of the Agentless portal (username, amount of time logged in, and traffic statistics).</td></tr><tr><td>Show Connection Launcher</td><td>Enable to display the Quick Connection button.</td></tr><tr><td>Show Login History</td><td>Enable to display the user&#x27;s login history (History).</td></tr><tr><td>User Bookmarks</td><td>Enable to allow users to add their own bookmarks (NewBookmark).</td></tr><tr><td>Predefined Bookmarks</td><td>Use the table to create and edit predefined bookmarks. See To create a predefined administrator bookmark in FortiOS: on page 3072 for more details.</td></tr><tr><td>Rewrite Content IP/UI/</td><td>Enable contents rewrite for URIs containing IP-address/ui/.</td></tr><tr><td>RDP/VNC clipboard</td><td>Enable to support RDP/VPC clipboard functionality.</td></tr><tr><td>FortiClient Download</td><td>Enable this option to display the Download FortiClient button.</td></tr><tr><td>Download Method</td><td>Select either Direct or Agentless VPN Proxy as the method to download FortiClient.</td></tr><tr><td>Customize Download Location</td><td>Enable to configure a custom download location for Windows or Mac.</td></tr></table>


3. Click OK.


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/d0c9c912ecde2c77d481849e425bba71d75dd446a17b508fe9aa267839eb2fd6.jpg)


By default, the browser's language preference is automatically detected and used by the Agentless VPN web portal login page. The system language can still be used by changing the settings on the Agentless VPN Settings page of the GUI, or disabling browser-language detection in the CLI. See Showing the Agentless VPN web portal login page in the browser's language on page 3081 for more details. 

# Quick Connection tool

The Quick Connection tool allows a user to connect to a resource when it is not a predefined bookmark. The tool allows the user to specify the type of server and the URL or IP address of the host. 

# To connect to a resource:

1. After logging in to Agentless VPN web portal, under Quick Connection, click Configure & launch. 

2. Select the desired Protocol type, and enter the required information, such as the IP address or URL of the host. 

3. Click Launch. 

# Quick Connection Settings

Protocol type 

Host 

Port 

Use Agentless VPN credentials 

Color depth per pixel 

Resolution type 

Resolution 

Keyboard layout 

Security 

Send preconnection ID 

Load balancing information 

Restricted admin mode 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/8a7e490f19d018c3a264a7f4308e40629ab705f9fcff1a18d8e13ea539aa5b54.jpg)


RDP 

3389 

16bits per pixel 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/5b377f539253083d767a6588d85595e07dc09fa59f65f18b7ec6e17e4e4f59bd.jpg)


Custom 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/0c71d87bb0a8a20aac7a5cc2ceed1019a74b6cab075dfc911baefbbedc04da04.jpg)


800 × 600 (SVGA) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/a2e11673bd5c3db605d319652e051ca452fc01bbc78a57f01c9bff5ea45b296a.jpg)


nglish, United States. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/2562dc5a3188998dc6b98d878fe29c9715064b34fcb3a1137b316e17a8bf19d8.jpg)


low the server to choose the type of se 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/fd69c6050256abaa13a0a072f663c8e46f0945a414fd1ab9677b1bc1cbeabc39.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/3721dc499f03612ef584f010a78310032da711a6b724ded0902ba013985e55a1.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/d8c194ef5ae8d201dada400087051da24b8e7e04586e73764c62623f9fea267b.jpg)


Save as bookmark after launching 

Launch 

Cancel 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/723e3a30a115398c262e53f253bf35bacfe259ec128cf827e22883ce7b22fb68.jpg)


In a VNC session, to send Ctrl+Alt+Del, press F8 then select Send Ctrl-Alt-Delete. 

# RDP sessions

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/4a6e7020ff8af3014928f00268757b7f57a7cffce949c8e6e2b9a19978d87053.jpg)


Some Windows servers require that a specific security be set for RDP sessions, as opposed to the standard RDP encryption security. For example, Windows 10 requires that TLS be used. 

You can specify a location option if the remote computer does not use the same keyboard layout as your computer by appending it to the Host field using the following format: <IP address> -m <locale> 

The available options are: 

<table><tr><td>ar</td><td>Arabic</td><td>fr-be</td><td>Belgian French</td><td>no</td><td>Norwegian</td></tr><tr><td>da</td><td>Danish</td><td>fr-ca</td><td>Canadian French</td><td>pl</td><td>Polish</td></tr><tr><td>de</td><td>German</td><td>fr-ch</td><td>Swiss French</td><td>pt</td><td>Portuguese</td></tr><tr><td>de-ch</td><td>Swiss German</td><td>hr</td><td>Croatian</td><td>pt-br</td><td>Brazilian Portuguese</td></tr><tr><td>en-gb</td><td>British English</td><td>hu</td><td>Hungarian</td><td>ru</td><td>Russian</td></tr><tr><td>en-uk</td><td>UK English</td><td>it</td><td>Italian</td><td>sl</td><td>Slovenian</td></tr><tr><td>en-us</td><td>US English</td><td>ja</td><td>Japanese</td><td>sv</td><td>Sudanese</td></tr><tr><td>es</td><td>Spanish</td><td>lt</td><td>Lithuanian</td><td>tk</td><td>Turkmen</td></tr><tr><td>fi</td><td>Finnish</td><td>lv</td><td>Latvian</td><td>tr</td><td>Turkish</td></tr><tr><td>fr</td><td>French</td><td>mk</td><td>Macedonian</td><td></td><td></td></tr></table>

# Agentless VPN bookmarks

The Bookmarks widget displays bookmarks configured by administrators and users. Administrator bookmarks cannot be edited, and they are configured in FortiOS. Users can add, edit, and delete their own bookmarks within the web portal. 

The FortiGate forwards client requests to servers on the internet or internal network. To use the web portal applications, add the URL, IP address, or name of the server application to the Bookmarks list. Once a bookmark is created, click the bookmark icon to initiate a session. 

# Bookmarks

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/08003b9468fcc5eba17519b05b528c70f74b18eaba45a26ed4a52f88ff97a43a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/55def32df92602cac6c1eb63aedb680b0dfdac9c49577ea5a4151b594b0536ee.jpg)


To access a destination without adding a bookmark to the Your Bookmarks list, use the Quick Connection tool. See Quick Connection tool on page 3068 for more details. 

# Configuring bookmarks

The following table summarizes which options can be configured based on the bookmark type in the Agentless VPN web portal: 

<table><tr><td>Setting</td><td>HTTP/HTTPS</td><td>FTP</td><td>SMB</td><td>SFTP</td><td>RDP</td><td>VNC</td><td>SSH</td><td>Telnet</td></tr><tr><td>URL</td><td>✓</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Folder</td><td></td><td>✓</td><td>✓</td><td>✓</td><td></td><td></td><td></td><td></td></tr><tr><td>Host</td><td></td><td></td><td></td><td></td><td>✓</td><td>✓</td><td>✓</td><td>✓</td></tr><tr><td>Domain</td><td></td><td></td><td>✓</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Port</td><td></td><td></td><td></td><td></td><td>✓</td><td>✓</td><td></td><td></td></tr><tr><td>Description</td><td>✓</td><td>✓</td><td>✓</td><td>✓</td><td>✓</td><td>✓</td><td>✓</td><td>✓</td></tr><tr><td>Password</td><td></td><td></td><td></td><td></td><td></td><td>✓</td><td></td><td></td></tr><tr><td>SSO Credentials</td><td>✓</td><td>✓</td><td>✓</td><td>✓</td><td></td><td></td><td></td><td></td></tr><tr><td>Agentless VPN Login</td><td>✓</td><td>✓</td><td>✓</td><td>✓</td><td></td><td></td><td></td><td></td></tr><tr><td>SSO Form Data</td><td>✓</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Form Key</td><td>✓</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Form Value</td><td>✓</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Alternative</td><td>✓</td><td>✓</td><td>✓</td><td>✓</td><td></td><td></td><td></td><td></td></tr><tr><td>Username</td><td>✓</td><td>✓</td><td>✓</td><td>✓</td><td></td><td></td><td></td><td></td></tr><tr><td>Password</td><td>✓</td><td>✓</td><td>✓</td><td>✓</td><td></td><td></td><td></td><td></td></tr><tr><td>Use Agentless VPN Credentials</td><td></td><td></td><td></td><td></td><td>✓</td><td></td><td></td><td></td></tr><tr><td>Username</td><td></td><td></td><td></td><td></td><td>✓</td><td></td><td></td><td></td></tr><tr><td>Password</td><td></td><td></td><td></td><td></td><td>✓</td><td></td><td></td><td></td></tr><tr><td>Color Depth Per Pixel*</td><td></td><td></td><td></td><td></td><td>✓</td><td></td><td></td><td></td></tr><tr><td>Screen Width*</td><td></td><td></td><td></td><td></td><td>✓</td><td></td><td></td><td></td></tr><tr><td>Screen Height*</td><td></td><td></td><td></td><td></td><td>✓</td><td></td><td></td><td></td></tr><tr><td>Keyboard Layout</td><td></td><td></td><td></td><td></td><td>✓</td><td></td><td></td><td></td></tr><tr><td>Security</td><td></td><td></td><td></td><td></td><td>✓</td><td></td><td></td><td></td></tr><tr><td>Preconnection ID</td><td></td><td></td><td></td><td></td><td>✓</td><td></td><td></td><td></td></tr><tr><td>Preconnection Blob</td><td></td><td></td><td></td><td></td><td>✓</td><td></td><td></td><td></td></tr><tr><td>Load Balancing Information</td><td></td><td></td><td></td><td></td><td>✓</td><td></td><td></td><td></td></tr><tr><td>Restricted Admin Mode</td><td></td><td></td><td></td><td></td><td>✓</td><td></td><td></td><td></td></tr></table>


$* =$ This setting can only be configured by an administrator. 


# To create a user bookmark in the web portal:

1. Log in to the Agentless VPN web portal. 

2. Under Bookmarks, click Create new bookmark for <username>. 

3. Enter a Name. 

4. Select a Protocol type, and configure the type-based settings using the table above. 

5. Click OK. 

# To create a predefined administrator bookmark in FortiOS:

1. Go to VPN > Agentless VPN Portals, and double-click a portal to edit it. 

2. In the Predefined Bookmarks table, click Create New. The New Bookmark pane appears. 

3. Enter a Name. 

4. Select a protocol Type, and configure the settings based on its type. 

5. Click OK to save the bookmark settings. 

6. Click OK to save the portal settings. 

# Configuring group-based Agentless VPN bookmarks

Administrators can add bookmarks for users in the same user group. Agentless VPN will only output the matched group name entry to the client. This setting can only be configured in the CLI. 

# To add bookmarks for users in the same user group:

1. Enable group bookmarks in the web portal settings: 

```txt
config vpn ssl web portal edit <name> set user-group-bookmark enable next end 
```

2. Configure the user group bookmark: 

```txt
config vpn ssl web user-group-Bookmark edit <name> config bookmarks edit <name> ... next end next end 
```

# Agentless VPN for remote users

This is a sample configuration of remote users accessing the corporate network through an Agentless VPN web portal. 

# Sample topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/d19b4b9a115e0aadf047ac3bda5edc8fea5e980e595a1d929e8acd594d0611c4.jpg)


# Sample configuration

WAN interface is the interface connected to ISP using a static IP. You can also use DHCP or PPPoE mode on WAN1 interface. The Agentless VPN’s SSL tunnel is established over the WAN interface. By default, Agentless VPN settings are disabled and hidden from the GUI and CLI. 

# To enable Agentless VPN feature and Agentless VPN feature visibility in FortiOS:

1. Enable Agentless VPN using the CLI: 

```txt
config system global set sslvpn-web-mode enable end 
```

2. Enable Agentless VPN feature visibility. 

a. In the GUI: 

i. Go to System $>$ Feature Visibility. 

ii. In the Core Features section, enable Agentless VPN. 

iii. Click Apply. 

b. In the CLI: 

```txt
config system settings set gui-sslvpn enable end 
```

# To configure Agentless VPN using the GUI:

1. Configure the interface and firewall address. The port1 interface connects to the internal network. 

a. Go to Network $>$ Interfaces and edit the wan1 interface. 

b. Set IP/Network Mask to 172.20.120.123/255.255.255.0. 

c. Edit port1 interface and set IP/Network Mask to 192.168.1.99/255.255.255.0. 

d. Click OK. 

e. Go to Policy & Objects $>$ Address and create an address for internet subnet 192.168.1.0. 

2. Configure user and user group. 

a. Go to User & Authentication $>$ User Definition to create a local user agentlessvpnuser1. 

b. Go to User & Authentication $>$ User Groups to create a group agentlessvpngroup with the member agentlessvpnuser1. 

3. Configure Agentless VPN portals. 

a. Go to VPN > Agentless VPN Portals, and click Create New. 

b. Enter a name, such as agentless-portal. 

c. Under Predefined Bookmarks, click Create New, and enter the following details: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>Windows Server</td></tr><tr><td>Type</td><td>RDP</td></tr><tr><td>Host</td><td>192.168.1.114</td></tr><tr><td>Port</td><td>3389</td></tr><tr><td>Single Sign-On</td><td>Disable</td></tr><tr><td>Username</td><td>Set the username to log in to Windows Server.</td></tr><tr><td>Password</td><td>Set the password to log in to Windows Server.</td></tr><tr><td>Port</td><td>3389</td></tr></table>

d. Click OK to save the predefined bookmark. 

e. Click OK to save the portal settings. 

f. Create another Agentless VPN portal and name it portal-access-disabled. 

g. Click OK to save the portal settings. 

h. Disable Agentless VPN for the newly created portal (that is, portal-access-disabled) using CLI: 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

4. Configure Agentless VPN settings. 

a. Go to ${ \cal V } { \cal P } { \cal N } >$ Agentless VPN Settings. 

b. Set Agentless VPN status to Enable. 

c. Set Listen on Interface(s) to wan1. 

d. Set Listen on Port to 10443. 

e. Choose a certificate for Server Certificate. The default is Fortinet_Factory. 

f. In Authentication/Portal Mapping, select All Other Users/Groups, and click Edit. 

g. Use Portal dropdown to select portal-access-disabled. 

h. Click OK. 

i. In Authentication/Portal Mapping, click Create New. 

i. Set Users/Groups to agentlessvpngroup. 

ii. Set Portal to agentless-portal. 

iii. Click OK. 

j. Click Apply to save the Agentless VPN settings. 

5. Configure Agentless VPN firewall policy. 

a. Go to Policy & Objects $>$ Firewall Policy, and click Create New. 

b. Set Name to Agentless VPN firewall policy. 

c. Set Schedule to always and Action to Accept. 

d. Set Incoming interface to Agentless VPN interface (ssl.root). 

e. Choose an Outgoing Interface. This example uses port1. 

f. Set the Source to all and User/group to agentlessvpngroup. 

g. In this example, the Destination is the internal, protected subnet 192.168.1.0. 

h. Set Service to ALL. 

i. Click OK. 

# To configure Agentless VPN using the CLI:

1. Configure the interface and firewall address. 

```txt
config system interface edit "wan1" set vdom "root" set ip 172.20.120.123 255.255.255.0 next end 
```

2. Configure the internal interface and protected subnet, then connect the port1 interface to the internal network. 

```txt
config system interface  
edit "port1"  
set vdom "root"  
set ip 192.168.1.99 255.255.255.0  
next  
end 
```

```txt
config firewalladdress edit"192.168.1.0" set subnet 192.168.1.0 255.255.255.0 next   
end 
```

3. Configure user and user group. 

```txt
config user local edit "agentlessvpnuser1" set type password setpasswd your-password next end 
```

```txt
config user group edit "agentlessvpngroup" set member "vpnuser1" next end 
```

4. Configure Agentless VPN portal and predefine RDP bookmark for windows server. 

```batch
config vpn ssl web portal  
edit "agentless-portal"  
set web-mode enable  
config bookmark-group  
edit "gui-bookmarks"  
config bookmarks  
edit "Windows Server"  
set aptype rdp  
set host "192.168.1.114"  
set port 3389  
set logon-user "your-windows-server-user-name"  
set logon-password your-windows-server-password  
next  
end  
next  
end  
next 
```

5. Configure another Agentless VPN portal and disable Agentless VPN on it. 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

6. Configure one Agentless VPN firewall policy to allow remote users to access the internal network. This policy does not allow traffic initiated from internal network to remote client. 

```txt
config firewall policy edit 1 set name "AgentlessVPNfirewallpolicy" set srcintf"ssl.root" set dstintf"port1" set action accept 
```

```txt
set srcaddr "all"  
set dstaddr "192.168.1.0"  
set service "ALL"  
set nat enable  
set groups "agentlessvpngroup"  
next  
end 
```

# To see the results:

1. In a web browser, log in to the portal https://172.20.120.123:10443 using the credentials you've set up. 

2. In the portal with the predefined bookmark, select the bookmark to begin an RDP session. If there are no predefined bookmarks, the Quick Connection tool can be used; see Quick Connection tool on page 3068 for more information. 

3. On FortiGate, go to Dashboard $>$ Agentless VPN Monitor to verify the list of Agentless VPN users. If the Agentless VPN Monitor is hidden, click $^ +$ under the Dashboard, search for Agentless VPN Monitor, and add it to the display. 

4. Go to Log & Report $>$ System Events, and use the dropdown to select VPN Events to view VPN logs. 

# Customizing the RDP display size

The RDP display size (width and height settings) can be customized for Agentless VPN when creating a new connection or bookmark. Administrators can also specify the display size when preconfiguring bookmarks. 


To configure the default window dimensions in an RDP Agentless VPN portal:


```txt
config vpn ssl web portal edit <name> set default-window-width <integer> set default-window-height <integer> next end   
default-window-width Set the default RDP screen width, in pixels (0 - 65535, default = 1024). <integer>   
default-window-height Set the default RDP screen height, in pixels (0 - 65535, default = 768). <integer> 
```

# Example

In this example, a user has a monitor with a resolution of $1 9 2 0 \times 1 0 8 0$ . The user creates two bookmarks for RDP servers with different resolutions: 

l Windows 7: 1360 × 768 

l Ubuntu 20.04: 800 × 600 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/11c9689be49393c5672a08b5720599b4048711695f14eee5bc0387c853854a79.jpg)


# To customize the RDP bookmark display size:

1. Log in to the Agentless VPN web portal. 

2. Under Bookmarks, click Create new bookmark for <user>. 

3. Set Protocol type to RDP, and enter a suitable Name, Host, and Port. 

4. Set the Resolution width and height fields as required. 

a. Windows 7: 1360 width and 768 height. 

# New Bookmark

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/3fab43b3a385bb0a10837a43e71c9628360454b7821bb8049dee2b01a3d16bfa.jpg)


b. Ubuntu 20.04: 800 width and 600 height. 

# New Bookmark

Protocol type 

Name 

Host 

Port 

Description 

Use Agentless VPN 

credentials O 

Username 

Password 

Color depth per pixel 

Resolution type 

Resolution 

Keyboard layout 

Security 

Send preconnection ID 

Load balancing information 

Restricted admin mode 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/88aa0aecb00253802d35fb3f25a4cd2b31e69711dce81dba52aa34efbfbed07a.jpg)


RDP_ubuntu 

172.18.58.109 

3389 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/3db6a80d038ebf0c8f2404d4b85b6ca593145a9928cb6ecb5ceb141ca6a3ba45.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/fb2107a8c3ab081f4f587a757f1b9cbafeb405d9a180a9eb064ab40f5bc9dc20.jpg)


32bits per pixel 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/e18ffa4982bcdaaf7080f42530dc19367bfe3313beee418caa1716508813b94d.jpg)


800 

English, United States. 

Standard RDP encryption 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/400eff8dd5529106b0d28f29f15223710c6bf0e45fe33bc02d0547e49121cce4.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/38d1d336ea3e2e261340bba6e48cb9343610d0e247e91efb445ccb7b0f5d95fa.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/3a929614cb221e632385ba2d0ef1c85b85fa1e201b9c919016841410274cfd74.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/bdf258216ba2653fd214fe0e894b57c6f6f94ced7a6aa521dbf9f3f477908bad.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/dc1fb083da65552419c53cc6f33adf83cc1422535202672fca8df5dd586b50a6.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/68828b3ffe3592df47e6a803b6ecac2282a6fa4606fbc377caa04085a0857f2a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/deac1cb24dc297d632e8ea289308e32c1e6de8ab29d8a39abd91a0ee85ad4097.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/163bcf86df3d7ab7fc27ab9f50e84d1d087e52224795292d31f79e2b2f975dfc.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/bd3314869f81796fe197389d170aa4bffebadb3e6befed1b525b938157a5d393.jpg)


Cancel 

# 5. Click OK.

# Verification:

When the user connects to the RDP servers using the bookmarks, the customized screen resolutions are applied regardless of the client PC's screen resolution $1 9 2 0 \times 1 0 8 0 )$ ). 

Windows 7: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/5663adac0ea31027e181a4b2c37c7253637a2353ffcef949fc8fd48697e00fe1.jpg)


# Ubuntu 20.04:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/781345948b7eea3d7fe5f9b12102c0c1914601cef4d02b9c2cd86dee5936c283.jpg)


# To view the bookmarks created by the user:

show vpn ssl web user-bookmark config vpn ssl web user-bookmark 

```txt
edit "rdp_user#" config bookmarks edit "RDP_win7" set aptype rdp set host "172.18.58.94" set port 3389 set logon-user "fosqa" set logon-password \*\*\*\*\*\*\* set color-depth 32 set width 1360 set height 768 next edit "RDP_ubuntu" set aptype rdp set host "172.18.58.109" set port 3389 set logon-user "auto" set logon-password \*\*\*\*\*\*\* set color-depth 32 set width 800 set height 600 next end next end 
```

# Showing the Agentless VPN web portal login page in the browser's language

By default, the browser's language preference is automatically detected and used by the Agentless VPN web portal login page. The system language can be used by changing the settings on the Agentless VPN Settings page of the GUI or disabling browser-language-detection in the CLI: 

```txt
config vpn ssl settings set browser-language-detection disable end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/40bf63b5f4defaaccbef490e9ea0c4ba2eb91f0f6fb34cf7c49c084f10b1f34f.jpg)


In this example, the agentlessvpnadmin user account is used for Agentless VPN connections on the testportal1 Agentless VPN portal. The account is shared by users from different countries that use different browsers and different languages in their browsers. The user on PC1 uses Chrome in English, and the user 

on PC2 uses Edge in Simplified Chinese. When a user logs in to the Agentless VPN portal, all pages are shown in the same language as their browser. 

# To configure the Agentless VPN portal to use the client's browser language:

1. Ensure Agentless VPN is enabled on testportal1 portal. 

```txt
config vpn ssl web portal edit "testportal1" set web-mode enable next end 
```

2. Set the language preference: 

a. Go to ${ \cal V } { \cal P } { \cal N } >$ Agentless VPN Settings. 

b. Set Language to Browser Preference. 

c. Click Apply. 

3. Add the agentlessvpnadmin user to the policy used by the Agentless VPN portal. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/2bc760f2704b81e6a726a6ffaee44b2512eca804437c63cc4bcdefabbb428519.jpg)


4. Confirm that the configuration works: 

l When the user on PC1 logs in to the Agentless VPN portal using Chrome in English, all of the pages are shown in English. 

l When the user on PC2 logs in to the Agentless VPN portal using Edge in Simplified Chinese, all of the pages are shown in Simplified Chinese. 

# Agentless VPN custom landing page

An Agentless VPN user can log in to the Agentless VPN portal and be redirected to a custom landing page. The custom landing page can be configured in VPN > Agentless VPN Portals by setting the portal Landing page to Custom or by using the command config landing-page. 

The landing page can accept SSO credentials as well as SSO from form data. This allows administrators to streamline web application access for their users. The custom redirected portal has a logout button so that when users log out from the web application, they are also logged out from the Agentless VPN connection. 

# Example

In the following example, the Agentless VPN portal settings are configured so that the URL of the custom landing page of FGT_A is set to the FGT_B login page. Therefore, when a web user is logging into FGT_A's Agentless VPN portal, they will automatically be redirected to FGT_B, where the SSO username and 

password are passed into the username and password input fields. This allows for single sign on of the connecting user into FGT_B through the Agentless VPN. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/60a4ee139c49509d6b2e7bf05e883b65ef588f986e1bccd75523c581d982cbdf.jpg)


# To configure a custom landing page from the CLI:

1. Configure the user and user group: 

```txt
config user local
edit "customlanding_user"
set type password
setpasswd*****
next
end
config user group
edit "ssl-web-group"
set member "customlanding_user"
next
end 
```

2. Configure the Agentless VPN portal: 

```tcl
config vpn ssl web portal  
edit "customlanding"  
set web-mode enable  
set landing-page-mode enable  
config landing-page  
set url "https://172.16.200.2/login"  
set sso static  
config form-data  
edit "username"  
set value "admin"  
next  
edit "secretkey"  
set value "1"  
next  
end  
set sso-credential alternative  
set sso username "admin"  
set sso-password ***  
end  
next 
```

3. Configure the Agentless VPN settings: 

```tcl
config vpn ssl settings  
set banned-cipher SHA1 SHA256 SHA384  
set servercert "fgt_GUIautomation"  
set port 1443 
```

```tcl
set source-interface "port1"  
set source-address "all"  
set source-address6 "all"  
set default-portal "portal-access-disabled"  
config authentication-rule  
edit 1  
    set groups "ssl-web-group"  
    set portal "customlanding"  
    next  
end  
set encrypt-and-store-password enable  
end 
```

4. Configure the firewall policy: 

```txt
config firewall policy  
edit 1  
set name "testpolicy"  
set srcinf "ssl.root"  
set dstinf "wan1"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set srcaddr6 "all"  
set dstaddr6 "all"  
set schedule "always"  
set service "ALL"  
set logtraffic all  
set nat enable  
set groups "ssl-web-group"  
next  
end 
```

# To configure a custom landing page from the GUI:

1. Configure the user and user group: 

a. Go to User & Authentication $>$ User Definition to create the custom_landing_user user. 

b. Go to User & Authentication $>$ User Groups to create the ssl-web-group user group with the member custom_landing_user. 

2. Configure the Agentless VPN portal: 

a. Go to VPN > Agentless VPN Portals. 

b. Click Create New. 

c. Enter custom_landing as the Name. 

d. Set Landing Page to Custom. 

e. Enter the FGT_B login page URL. 

f. Enable SSO Credentials and select Alternative. 

g. Enable SSO form data and enter the form keys and values. 

New Agentless VPN Portal 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/651e8ca0a96a08cd15cc2e7fdf5e5c138e8de525d32dd4330601ba3a0c8ce168.jpg)


OK 

Cancel 

h. Click OK. 

3. Configure the Agentless VPN settings: 

a. Go to VPN > Agentless VPN Settings. 

b. Set Listen on Interface(s) to port1. 

c. Set Listen on Port to 1443. 

d. Set Server Certificate to fgt_gui_automation. 

e. Create a new Authentication/Portal Mapping for group ssl-web-group mapping the portal customlanding. 

f. Click Apply. 

4. Configure the firewall policy: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

b. Configure the following settings: 

<table><tr><td>Name</td><td>testpolicy</td></tr><tr><td>Incoming Interface</td><td>ssl.root</td></tr><tr><td>Outgoing Interface</td><td>wan1</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>User/group</td><td>ssl-web-group</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

c. Enable NAT. 

d. Enable Log Allowed Traffic and set it to All Sessions. 

e. Click OK. 

Once the Agentless VPN portal is configured, the connected user can access FGT_B through the FGT_A Agentless VPN portal. 

# To access FGT_B through the FGT_A Agentless VPN portal:

1. Enter your SSO credentials in the Agentless VPN login fields. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/0892a38d5eb06d5db30a8961d80e383d0ac377e88ac73613cf3d787e4594bf88.jpg)


The landing page is redirected to the FGT_B GUI automatically. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/4a933423808e7121110e2c238842a8ba12a5a49b1018c4487f38197c0dab1669.jpg)


# Agentless VPN protocols

The following topics provide information about Agentless VPN protocols: 

l TLS 1.3 support on page 3087 

l SMBv2 support on page 3088 

# TLS 1.3 support

FortiOS supports TLS 1.3 for Agentless VPN. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/62ea5592d362a97cc9f4ee755216c3d4cb6cf09a03c938030cc76927c1efb849.jpg)


TLS 1.3 support requires IPS engine 4.205 or later and browsers that support TLS 1.3. 

# To establish a TLS 1.3 connection to Agentless VPN:

1. Enable TLS 1.3 support using the CLI: 

```txt
config vpn ssl setting setssl-max-proto-vertls1-3 setssl-min-proto-vertls1-3 end 
```

2. Configure the Agentless VPN settings. See Agentless VPN for remote users on page 3073. 

3. Configure the firewall policy. See Firewall policy on page 1686. 

4. For Linux clients, ensure OpenSSL 1.1.1a is installed: 

a. Run the following commands in the Linux client terminal: 

```txt
root@PC1:~/tools#openssl  
OpenSSL> version 
```

If OpenSSL 1.1.1a is installed, the system displays a response like the following: 

```txt
OpenSSL 1.1.1a 20 Nov 2018 
```

5. For Linux clients, use OpenSSL with the TLS 1.3 option to connect to Agentless VPN: 

a. Run the following command in the Linux client terminal: 

```batch
openssl s_client -connect 10.1.100.10:10443 -tls1_3 
```

6. Ensure the Agentless VPN connection is established with TLS 1.3 using the CLI: 

```txt
diagnose debug application sslvpn -1 # diagnose debug enable 
```

The system displays a response like the following: 

```txt
[207:root:1d]SSL established: TLSv1.3 TLS_AES_256_GCM_SHA384 
```

# SMBv2 support

On all FortiGate models, SMBv2 is enabled by default for Agentless VPN. 

# To configure SMBv2:

1. Set the minimum and maximum SMB versions. 

```txt
config vpn ssl web portal  
edit portal-name  
set smb-min-version smbv2  
set smb-max-version smbv3  
next  
end 
```

2. Configure the Agentless VPN settings. See Agentless VPN for remote users on page 3073. 

3. Configure the firewall policy. See Firewall policy on page 1686. 

4. Connect to the Agentless VPN web portal, and create an SMB bookmark for the SMBv2 server. 

5. Click the bookmark to connect to the SMBv2 server. 

6. On the FortiGate, use package capture to verify that SMBv2 works: 

```txt
8 -440785802.3... 172.16.200.10 172.16.200.44 SMB2 252 Negotiate Protocol Request  
9 -440785802.3... 172.16.200.44 172.16.200.10 SMB2 338 Negotiate Protocol Response 
```

# Agentless VPN security best practices

Securing remote access to network resources is a critical part of security operations. Agentless VPN allows administrators to configure, administer, and deploy a remote access strategy for their remote workers. Applying the proper levels of security are integral to providing optimal performance and user experience and keeping user data safe. 

The guidelines in this topic outline how to employ security best practices to protect your data. 

Information about Agentless VPN throughput and maximum concurrent users is available on your device's datasheet; see Next-Generation Firewalls Models and Specifications. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/06e451ef82c2fb78b63b9a0be84188834afc44089f5b6a00b540a34f847ad61b.jpg)


Do not set the virtual IP addresses as the destination address in a firewall policy when using Agentless VPN, as it will result in no destination address being accessible. Please note that the FortiOS Agentless VPN does not support mapping the virtual IP to the actual one. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/9f790687b98da53f5b14674d094a88c29882100d26d94b2373d2fa3a2869158a.jpg)


Ensure you always upgrade your FortiGate to the latest FortiOS firmware version. This ensures you are running the latest Agentless VPN security enhancements to protect your VPN deployment. 

# Agentless VPN settings on page 3089

l Define your minimum supported TLS version and cipher suites on page 3089 

l Limit log in attempts and block duration on page 3089 

l Limit users to one Agentless VPN session at a time on page 3090 

l Use a custom listening port for Agentless VPN on page 3090 

l Disable Agentless VPN on page 3091 

l Enable server hostname on page 3091 

# Authentication on page 3091

l Integrate with authentication servers on page 3091 

l Use a non-factory SSL certificate for the Agentless VPN portal on page 3092 

l Use multi-factor authentication on page 3092 

l Use multi-factor authentication with authentication servers on page 3092 

l Disable case sensitivity for remote users using authentication servers and MFA on page 3092 

l Deploy user certificates for remote Agentless VPN users on page 3093 

# Authorization on page 3093

l Properly administer firewall policies and profiles against only the access level required for the remote user on page 3093 

l Set the default portal to a custom VPN portal with Agentless VPN disabled on page 3093 

l Limit incoming access to specific hosts or geography based addresses on page 3094 

l Limit incoming access using local-in policies with specific hosts, geography based addresses, or schedules on page 3095 

l Limit incoming access using a virtual IP, loopback interface, and firewall policy with Internet Services or an external feed or schedule on page 3095 

# Agentless VPN settings

# Define your minimum supported TLS version and cipher suites

Minimum and maximum supported TLS version can be configured in the FortiGate CLI. The cipher algorithm can also be customized. 

See How to control the SSL version and cipher suite for Agentless VPN for more information. 

# Limit log in attempts and block duration

To prevent brute force attacks, limit log in attempts and configure the block duration: 

```txt
config vpn ssl settings set login-attempt-limit 2 set login-block-time 60 set login-timeout 30 end 
```

These are the default values. The FortiGate will block attempts to connect to Agentless VPN for 60 seconds after two unsuccessful log in attempts. 

This configuration enhances Agentless VPN security by limiting failed login attempts (login-attempt-limit 2), temporarily blocking an IP for 60 seconds after two consecutive failed attempts (login-block-time 60), and defining a 30-second window for consecutive login attempts (login-timeout 30). If two failed attempts occur within 30 seconds of each other, they are considered consecutive and trigger a block. However, if the second attempt occurs after 30 seconds, it resets the login attempt count. These settings help mitigate brute-force attacks by restricting repeated login attempts within a short period. 

Modify the values as needed for your requirements. 

# Limit users to one Agentless VPN session at a time

To prevent attacks from a compromised user, you can limit a user to one Agentless VPN session at a time by going to VPN > Agentless VPN Portals, editing a portal, and enabling Limit Users to One Agentless VPN Connection at a Time. This option can also be configured in the CLI: 

```txt
config vpn ssl web portal edit < portal name > set limit-user-logins enable end end 
```

# Use a custom listening port for Agentless VPN

To prevent external attacks targeting the default Agentless VPN port 443, use a custom port for Agentless VPN. 

The Agentless VPN listening port can be configured from the GUI on the ${ \cal V } { \cal P } { \cal N } >$ Agentless VPN Settings page by changing the Listen on Port field from the default 443 to any other port. To change the listening port in the CLI: 

```txt
config vpn ssl settings
set port <port number>
end 
```

After changing the Agentless VPN listening port, ensure that end users are informed of the new port. Users must update the Agentless VPN web portal URL in their browsers, replacing 443 with the newly assigned port. 

Make sure that the selected port is not in use by other services on the firewall. 

# Disable Agentless VPN

After the Agentless VPN settings have been configured, Agentless VPN can be disabled when not in use. 

# To disable Agentless VPN in the GUI:

1. Go to VPN > Agentless VPN Settings. 

2. Set Agentless VPN status to Disable. 

3. Click Apply. 

If the FortiGate has VDOMs configured, select the appropriate VDOM, and repeat the steps to disable Agentless VPN for that specific VDOM. 

See How to disable Agentless VPN functionality on FortiGate for more information. 

# Enable server hostname

Enabling server hostname ensures that if a page redirection occurs, the FortiGate server hostname is used in the host field of the HTTP header instead of a client-provided host field. 

```txt
config vpn ssl settings set server-hostname <redirect host name> end 
```

# Authentication

# Integrate with authentication servers

For networks with many users, integrate your user configuration with existing authentication servers through LDAP, RADIUS, or FortiAuthenticator. When integrating with existing authentication servers, these users are referred to as remote users. 

By integrating with existing authentication servers, such as Windows AD, there is a lower chance of making mistakes when configuring remote users and remote user groups, reducing your administration effort. Also, credentials for remote users are kept on the authentication servers themselves and are not stored on the FortiGate, unlike credentials for local users. 

See Agentless VPN with LDAP user authentication on page 3096 and Agentless VPN with RADIUS on Windows NPS on page 3151 for more information. 

It is best practice to integrate with encrypted protocols on authentication servers such as LDAPS instead of LDAP, and RADSEC over TLS instead of RADIUS. See Configuring client certificate authentication on the LDAP server on page 3240 and Configuring a RADSEC client on page 3283 for more information. 

# Use a non-factory SSL certificate for the Agentless VPN portal

Your certificate should identify your domain so that a remote user can recognize the identity of the server or portal that they are accessing through a trusted CA. 

The default Fortinet factory self-signed certificates are provided to simplify initial installation and testing. If you use these certificates you are vulnerable to man-in-the-middle attacks, where an attacker spoofs your certificate, compromises your connection, and steals your personal information. It is highly recommended that you purchase a server certificate from a trusted CA to allow remote users to connect to Agentless VPN with confidence. See Procuring and importing a signed SSL certificate on page 3878 for more information. 

# Use multi-factor authentication

Multi-factor authentication (MFA) ensures that the end-user is who they claim to be by requiring at least two factors - a piece of information that the user knows (password), and an asset that the user has (OTP). A third factor, something a user is (fingerprint or face), may be enabled as well. FortiToken Mobile is typically used for MFA. 

FortiGate comes with two free FortiTokens, and more can be purchased from the FortiToken Mobile iOS app or through Fortinet partners. 

See Agentless VPN with FortiToken mobile push authentication on page 3130 for more information. 

2FA, a subset of MFA, can also be set up with email tokens. See Email Two-Factor Authentication on FortiGate for information. 

# Use multi-factor authentication with authentication servers

Users configured with MFA, such as FortiToken Mobile tokens and email tokens on the FortiGate, are still essentially local users with user credentials stored on the FortiGate. 

You should therefore consider using a combination of MFA and authentication servers for optimal security. See Agentless VPN with LDAP-integrated certificate authentication on page 3114, Agentless VPN with RADIUS and FortiToken mobile push on FortiAuthenticator on page 3141, and RADIUS integrated certificate authentication for Agentless VPN on page 3287 for more information. 

# Disable case sensitivity for remote users using authentication servers and MFA

When using remote users with authentication servers and MFA, it is possible for MFA to be bypassed if the case of the entered username is not an exact match. To prevent this, ensure case sensitivity is disabled for each remote user that has been configured on the FortiGate with authentication server and MFA settings. See Agentless VPN for remote users with MFA and user sensitivity on page 3121 for more information. 

# Deploy user certificates for remote Agentless VPN users

This method of 2FA uses a user certificate as the second authentication factor. This is more secure, as it identifies the end user using a certificate. The configuration and administration of this solution is significantly more complicated, and requires administrators with advanced knowledge of the FortiGate and certificate deployment. 

See Agentless VPN with certificate authentication on page 3108 for more information. 

# Authorization

# Properly administer firewall policies and profiles against only the access level required for the remote user

Users do not all require the same access. Access should only be granted after careful considerations. Typically, users are placed in groups, and each group is allowed access to limited resources. 

Using Agentless VPN simplifies defining the control structure for mapping users and groups to the appropriate resources. 

See Agentless VPN multi-realm on page 3174 for more information. 

# Set the default portal to a custom VPN portal with Agentless VPN disabled

In the Agentless VPN settings, it is mandatory in the Authentication/Portal Mapping section to configure a portal for All Other Users/Groups or what can be considered a default portal for other users who are not specifically mapped to access Agentless VPN portals. 

When the Authentication/Portal Mapping does not match users or groups that you have specifically mapped to access Agentless VPN portals, you can create a custom Agentless VPN portal and disable web-mode using the CLI, and then set default portal to that custom portal. This configuration is analogous to the implicit deny policy in firewall policies, in that this custom portal can deny all other users and groups. 

For a default portal with web-mode disabled, users deemed part of All Other Users/Groups can still access the Agentless VPN portal. Once these users try to log in to the portal, access will be denied. Users deemed part of All Other Users/Groups should be unable to successfully establish Agentless VPN connection in this case. 

# To disable web-mode in custom Agentless VPN portal and apply it in Agentless VPN settings:

1. Using CLI, edit the Agentless VPN web portal and disable web mode. 

```txt
config vpn ssl web portal edit "custom-web-portal" set web-mode disable next end 
```

2. Apply the custom web portal to Agentless VPN: 

l Using the GUI: 

i. Go to VPN > Agentless VPN Settings. 

ii. Under Authentication/Portal Mapping, click All Other Users/Groups $>$ Edit. 

iii. Under Portal dropdown, select custom-web-portal. 

iv. Click OK. 

v. Click Apply. 

l Using the CLI: 

```txt
config vpn ssl settings set default-portal "custom-web-portal" end 
```

# Limit incoming access to specific hosts or geography based addresses

The simplest method for limiting incoming access is specifying source addresses in the Agentless VPN settings. 

l If you require schedules and geography based addresses, and are comfortable using the CLI, then consider configuring local-in policies as described in To limit incoming access to specific hosts based on their source IP addresses in the CLI. 

l If you require Internet Services using ISDB or external feeds, or schedules and geography based addresses, and are more comfortable using the GUI, then consider configuring a VIP, loopback, and firewall policy as described in To limit incoming access to specific hosts based on their source IP addresses in the GUI. 

# To limit incoming access to specific hosts based on their source IP addresses in the GUI:

1. Create address objects or groups with the source IP addresses you need to allow access to Agentless VPN. 

2. In VPN > Agentless VPN Settings under Restrict Access, select Limit access to specific hosts and in the Hosts field select address objects or groups corresponding to specific source IP addresses for hosts that you need to allow. 

3. To block specific source IPs while allowing all others, enable Negate Source, and select the address objects or groups representing the restricted hosts. 

# To limit incoming access to specific hosts based on their source IP addresses in the CLI:

```txt
config vpn ssl settings set source-address <source address 1> ... <source address n> set source-address-negate {disable | enable} end 
```

With this CLI, you can limit incoming access to hosts from specific countries by specifying geographybased addresses as the source addresses. See Geography based addresses on page 1884 for more information. 

# Limit incoming access using local-in policies with specific hosts, geography based addresses, or schedules

As an alternative to configuring source addresses in the Agentless VPN settings, you can configure local-in policies to allow and deny specific source addresses. 

The configuration workflow is: 

1. Create a new custom service corresponding to the Agentless VPN listening TCP port. 

2. (Optional) Create new geography based addresses that can be specified as the source addresses for the allow and deny local-in policies that are created. 

3. (Optional) Configure new schedules that can be specified as the schedule for the allow and deny localin policies that are created. 

4. Create a local-in policy using the Agentless VPN custom service to allow specific source addresses. 

5. Create a local-in policy using the Agentless VPN custom service to deny specific source addresses. This is required since there is no implicit deny local-in policy defined by default. 

Note that extra care should be taken when configuring a local-in policy, as an incorrect configuration could inadvertently deny traffic for IPsec VPN, dynamic routing protocols, HA, and other FortiGate features. 

The source IP address objects that are used can be address objects or groups, or geography based address objects. New schedules can be created and applied to the local-in policies to impose schedule-based access restrictions. 

You can also deny all access to Agentless VPN by creating a deny local-in policy using source address all and Agentless VPN custom service without creating a corresponding local-in policy to allow the Agentless VPN custom service. 

# Limit incoming access using a virtual IP, loopback interface, and firewall policy with Internet Services or an external feed or schedule

Agentless VPN access can be moved to a secondary IP address or any other WAN IP address defined on a FortiGate interface by using a virtual IP (VIP), loopback interface, and WAN-to-loopback firewall policy. 

The configuration workflow is as follows: 

1. Configure the Agentless VPN firewall policy from the ssl.<VDOM> interface to the internal interface or interfaces, ensuring that you specify the users and groups (required), and addresses or address groups (optional) in the policy's Source field. See Agentless VPN for remote users on page 3073. 

2. Create a new loopback interface and specify an IP address that is not being used by any other interface on the FortiGate. This IP address can be a private IP address within the RFC 1918 range. 

3. Create a new VIP with the following settings: 

l External IP address/range configured as the secondary WAN IP address, or any other WAN IP address that is available for the WAN interface. 

l IPv4 address/range configured as the IP address assigned to the loopback interface. 

l Port forwarding enabled with External service port and Map to IPv4 port with the Agentless VPN listening port. 

4. Create a new WAN interface to loopback interface firewall policy with the VIP as the destination address. 

5. Under VPN > Agentless VPN Settings, set Listen on Interface(s) to the newly created loopback interface. 

6. (Optional) Create a new deny firewall policy, configure Internet Services as source addresses in the new policy, and place it above the WAN-to-loopback firewall policy. 

7. (Optional) Create a new deny firewall policy, configure an IP address external feed, configure the external feed as a source address in the new policy, and place it above the WAN-to-loopback firewall policy. 

8. (Optional) Configure a new schedule and apply it to the WAN-to-loopback firewall policy. 

This configuration gives you the option to deny access to Agentless VPN from specified hosts. You can create a new deny firewall policy, apply Internet Services using the ISDB or external feed objects as source addresses and place the deny policy above the WAN-to-loopback firewall policy. 

You also have the option of creating a new schedule and applying it to the WAN-to-loopback firewall policy to allow Agentless VPN access during a specified time or days of the week. 

Finally, you can disable all Agentless VPN access by disabling the WAN-to-loopback firewall policy. 

# Agentless VPN authentication

The following topics provide instructions on configuring Agentless VPN authentication: 

l Agentless VPN with LDAP user authentication on page 3096 

l Agentless VPN with LDAP user password renew on page 3102 

l Agentless VPN with certificate authentication on page 3108 

l Agentless VPN with LDAP-integrated certificate authentication on page 3114 

l Agentless VPN for remote users with MFA and user sensitivity on page 3121 

l Agentless VPN with FortiToken mobile push authentication on page 3130 

l Agentless VPN with RADIUS on FortiAuthenticator on page 3136 

l Agentless VPN with RADIUS and FortiToken mobile push on FortiAuthenticator on page 3141 

l Agentless VPN with RADIUS password renew on FortiAuthenticator on page 3146 

l Agentless VPN with RADIUS on Windows NPS on page 3151 

l Agentless VPN with multiple RADIUS servers on page 3157 

l Agentless VPN with local user password policy on page 3168 

l Agentless VPN multi-realm on page 3174 

l NAS-IP support per Agentless VPN realm on page 3180 

l Agentless VPN with Okta as SAML IdP on page 3182 

l Agentless VPN with Microsoft Entra SSO integration on page 3188 

# Agentless VPN with LDAP user authentication

This is a sample configuration of Agentless VPN for LDAP users. In this example, the LDAP server is a Windows 2012 AD server. A user ldu1 is configured on Windows 2012 AD server. 

You must have generated and exported a CA certificate from the AD server and then have imported it as an external CA certificate into the FortiGate. 

# Sample topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/7f3576ec0a05427dae49a3558b2c3d45047928499a9a2f1e231217be27a4c2bf.jpg)


# Sample configuration

WAN interface is the interface connected to ISP. This example shows static mode. You can also use DHCP or PPPoE mode. The Agentless VPN connection is established over the WAN interface. 

# To configure Agentless VPN using the GUI:

1. Configure the interface and firewall address. The port1 interface connects to the internal network: 

a. Go to Network $>$ Interfaces and edit the wan1 interface. 

b. Set IP/Network Mask to 172.20.120.123/255.255.255.0. 

c. Edit port1 interface and set IP/Network Mask to 192.168.1.99/255.255.255.0. 

d. Click OK. 

e. Go to Policy & Objects $>$ Address and create an address for internet subnet 192.168.1.0. 

2. Import CA certificate into FortiGate: 

a. Go to System $>$ Features Visibility and ensure Certificates is enabled. 

b. Go to System $>$ Certificates and select Import $>$ CA Certificate. 

c. Select Local PC and then select the certificate file. 

The CA certificate now appears in the list of External CA Certificates. In this example, it is called CA_ Cert_1. 

d. If you want, you can use CLI commands to rename the system-generated CA_Cert_1 to be more descriptive: 

```txt
config vpn certificate ca  
 Rename CA_Cert_1 to LDAPS-CA  
end 
```

3. Configure the LDAP user: 

a. Go to User & Authentication $>$ LDAP Servers and click Create New. 

b. Specify Name and Server IP/Name. 

c. Specify Common Name Identifier and Distinguished Name. 

d. Set Bind Type to Regular. 

e. Specify Username and Password. 

f. Enable Secure Connection and set Protocol to LDAPS. 

g. For Certificate, select LDAP server CA LDAPS-CA from the list. 

4. Configure user group: 

a. Go to User & Authentication $>$ User Groups to create a user group. 

b. Enter a Name. 

c. In Remote Groups, click Add to add ldaps-server. 

5. Configure Agentless VPN portals. 

a. Go to VPN > Agentless VPN Portals, and click Create New. 

b. Enter a name, such as agentless-portal. 

c. Under Predefined Bookmarks, click Create New, and enter the following details: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>Windows Server</td></tr><tr><td>Type</td><td>RDP</td></tr><tr><td>Host</td><td>192.168.1.114</td></tr><tr><td>Port</td><td>3389</td></tr><tr><td>Single Sign-On</td><td>Disable</td></tr><tr><td>Username</td><td>Set the username to log in to Windows Server.</td></tr><tr><td>Password</td><td>Set the password to log in to Windows Server.</td></tr><tr><td>Port</td><td>3389</td></tr></table>

d. Click OK to save the predefined bookmark. 

e. Click OK to save the portal settings. 

f. Create another Agentless VPN portal and name it portal-access-disabled. 

g. Click OK to save the portal settings. 

h. Disable Agentless VPN for the newly created portal (that is, portal-access-disabled) using CLI: 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

6. Configure Agentless VPN settings. 

a. Go to ${ \cal V } { \cal P } { \cal N } >$ Agentless VPN Settings. 

b. Set Agentless VPN status to Enable. 

c. Set Listen on Interface(s) to wan1. 

d. Set Listen on Port to 10443. 

e. Choose a certificate for Server Certificate. The default is Fortinet_Factory. 

f. In Authentication/Portal Mapping, select All Other Users/Groups, and click Edit. 

g. Use Portal dropdown to select portal-access-disabled. 

h. Click OK. 

i. In Authentication/Portal Mapping, click Create New. 

i. Set Users/Groups to ldaps-server. 

ii. Set Portal to agentless-portal. 

iii. Click OK. 

j. Click Apply to save the Agentless VPN settings. 

7. Configure Agentless VPN firewall policy. 

a. Go to Policy & Objects $>$ Firewall Policy, and click Create New. 

b. Set Name to Agentless VPN firewall policy. 

c. Set Schedule to always and Action to Accept. 

d. Set Incoming interface to Agentless VPN interface (ssl.root). 

e. Choose an Outgoing Interface. This example uses port1. 

f. Set the Source to all and User/group to ldaps-group. 

g. In this example, the Destination is the internal, protected subnet 192.168.1.0. 

h. Set Service to ALL. 

i. Enable NAT. 

j. Configure any remaining firewall and security options as desired. 

k. Click OK. 

# To configure Agentless VPN using the CLI:

1. Configure the interface and firewall address: 

```txt
config system interface edit "wan1" set vdom "root" set ip 172.20.120.123 255.255.255.0 next end 
```

2. Configure internal interface and protected subnet, then connect the port1 interface to the internal network: 

```txt
config system interface edit "port1" set vdom "root" set ip 192.168.1.99 255.255.255.0 next end 
```

```txt
config firewalladdress edit"192.168.1.0" set subnet 192.168.1.0 255.255.255.0 next   
end 
```

3. Import CA certificate into FortiGate: 

a. Go to System $>$ Features Visibility and ensure Certificates is enabled. 

b. Go to System $>$ Certificates and select Import $>$ CA Certificate. 

c. Select Local PC and then select the certificate file. 

The CA certificate now appears in the list of External CA Certificates. In the example, it is called CA_ Cert_1. 

d. If you want, you can use CLI commands to rename the system-generated CA_Cert_1 to be more descriptive: 

```txt
config vpn certificate ca  
 Rename CA_Cert_1 to LDAPS-CA  
end 
```

4. Configure the LDAP server: 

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

5. Configure user group: 

```txt
config user group edit "ldap-group" set member "ldap-server" next end 
```

6. Configure Agentless VPN portal and predefine RDP bookmark for windows server. 

```tcl
config vpn ssl web portal  
edit "agentless-portal"  
set web-mode enable  
config bookmark-group  
edit "gui-bookmarks"  
config bookmarks  
edit "Windows Server"  
set apptype rdp  
set host "192.168.1.114"  
set port 3389  
set logon-user "your-windows-server-user-name"  
set logon-password your-windows-server-password  
next  
end  
next 
```

```txt
end next end 
```

7. Configure another Agentless VPN portal and disable Agentless VPN on it. 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

8. Configure Agentless VPN settings: 

```txt
config vpn ssl settings set banned-cipher SHA1 SHA256 SHA384 set servercert "server_certificate" set port 1443 set source-interface "wan1" set source-address "all" set default-portal "portal-access-disabled" config authentication-rule edit 1 set groups "ldaps-group" set portal "agentless-portal" next end end 
```

9. Configure one Agentless VPN firewall policy to allow remote user to access the internal network. The policy does not allow traffic initiated from internal network to remote client: 

```txt
config firewall policy edit 1 set name "AgentlessVPNfirewallpolicy" set srcintf"ssl.root" set dstintf"port1" set srcaddr"all" set dstaddr"192.168.1.0" set action accept set schedule"always" set service"ALL" set nat enable set groups"ldaps-group" next end 
```

# To see the results of Agentless VPN portal access:

1. From a remote device, use a web browser to log into the Agentless VPN portal http://172.20.120.123:10443. 

2. Enter the ldu1 user credentials, then click Login. 

3. On FortiGate, go to Dashboard $>$ Agentless VPN Monitor to verify the list of Agentless VPN users. If the Agentless VPN Monitor is hidden, click $^ +$ under the Dashboard, search for Agentless VPN Monitor, and add it to the display. 

4. Go to Log & Report $>$ System Events, and use the dropdown to select VPN Events to view VPN logs. 

# To check the Agentless VPN portal login using the FortiOS CLI:

<table><tr><td colspan="7"># get vpn ssl monitor</td></tr><tr><td colspan="7">Agentless VPN Login Users:</td></tr><tr><td>Index</td><td>User</td><td>Auth Type</td><td>Timeout</td><td>From</td><td>HTTP</td><td>in/out</td></tr><tr><td>0</td><td>1du1</td><td>1(1)</td><td>229</td><td>10.1.100.254</td><td>0/0</td><td>0/0</td></tr><tr><td colspan="7">Agentless VPN sessions:</td></tr><tr><td>Index</td><td>User</td><td>Source IP</td><td>Duration</td><td>I/0 Bytes</td><td colspan="2">Tunnel/Dest IP</td></tr></table>

# Agentless VPN with LDAP user password renew

This is a sample configuration of Agentless VPN for LDAP users with Force Password Change on next logon. In this example, the LDAP server is a Windows 2012 AD server. A user ldu1 is configured on Windows 2012 AD server with Force password change on next logon. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/c1e07ba9c193676c299894e291688e19865a617edc69d911508c72d6ea9ed0fe.jpg)


The LDAP renewal method is designed to replace (reset) the user password, meaning that the Active Directory password policy will not be enforced. For example, users can reuse the same password or use old ones. 

You must have generated and exported a CA certificate from the AD server and then have imported it as an external CA certificate into the FortiGate. 

# Sample topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/8db00baee9c5c0339677119a9070778e472b9359df2fbcee7a62f42f4a6bd5c0.jpg)


# Sample configuration

WAN interface is the interface connected to ISP. This example shows static mode. You can also use DHCP or PPPoE mode. The Agentless VPN connection is established over the WAN interface. 

# To configure Agentless VPN using the GUI:

1. Configure the interface and firewall address. The port1 interface connects to the internal network. 

a. Go to Network $>$ Interfaces and edit the wan1 interface. 

b. Set IP/Network Mask to 172.20.120.123/255.255.255.0. 

c. Edit port1 interface and set IP/Network Mask to 192.168.1.99/255.255.255.0. 

d. Click OK. 

e. Go to Policy & Objects $>$ Address and create an address for internet subnet 192.168.1.0. 

2. Import CA certificate into FortiGate: 

a. Go to System $>$ Features Visibility and ensure Certificates is enabled. 

b. Go to System $>$ Certificates and select Import $>$ CA Certificate. 

c. Select Local PC and then select the certificate file. 

The CA certificate now appears in the list of External CA Certificates. In this example, it is called CA_ Cert_1. 

d. If you want, you can use CLI commands to rename the system-generated CA_Cert_1 to be more descriptive: 

```txt
config vpn certificate ca  
 Rename CA_Cert_1 to LDAPS-CA  
end 
```

3. Configure the LDAP user: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/f63d6faf1f266cdd13282143371851637ed4ecfd7f8bb2906cc122df4e0f93da.jpg)


The LDAP user must either be an administrator, or have the proper permissions delegated to it, to be able to change passwords of other registered users on the LDAP server. 

a. Go to User & Authentication $>$ LDAP Servers and click Create New. 

b. Specify Name and Server IP/Name. 

c. Specify Common Name Identifier and Distinguished Name. 

d. Set Bind Type to Regular. 

e. Specify Username and Password. 

f. Enable Secure Connection and set Protocol to LDAPS. 

g. For Certificate, select LDAP server CA LDAPS-CA from the list. 

h. To enable the password-renew option, use these CLI commands. 

```txt
config user ldap  
edit "ldap-server"  
set password-expiry-warning enable  
set password-renewal enable  
next  
end 
```

4. Configure user group: 

a. Go to User & Authentication $>$ User Groups to create a user group. 

b. Enter a Name. 

c. In Remote Groups, click Add to add ldaps-server. 

5. Configure Agentless VPN portals. 

a. Go to ${ \cal V } { \cal P } { \cal N } >$ Agentless VPN Portals, and click Create New. 

b. Enter a name, such as agentless-portal. 

c. Under Predefined Bookmarks, click Create New, and enter the following details: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>Windows Server</td></tr><tr><td>Type</td><td>RDP</td></tr><tr><td>Host</td><td>192.168.1.114</td></tr><tr><td>Port</td><td>3389</td></tr><tr><td>Single Sign-On</td><td>Disable</td></tr><tr><td>Username</td><td>Set the username to log in to Windows Server.</td></tr><tr><td>Password</td><td>Set the password to log in to Windows Server.</td></tr><tr><td>Port</td><td>3389</td></tr></table>

d. Click OK to save the predefined bookmark. 

e. Click OK to save the portal settings. 

f. Create another Agentless VPN portal and name it portal-access-disabled. 

g. Click OK to save the portal settings. 

h. Disable Agentless VPN for the newly created portal (that is, portal-access-disabled) using CLI: 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

6. Configure Agentless VPN settings. 

a. Go to VPN > Agentless VPN Settings. 

b. Set Agentless VPN status to Enable. 

c. Set Listen on Interface(s) to wan1. 

d. Set Listen on Port to 10443. 

e. Choose a certificate for Server Certificate. The default is Fortinet_Factory. 

f. In Authentication/Portal Mapping, select All Other Users/Groups, and click Edit. 

g. Use Portal dropdown to select portal-access-disabled. 

h. Click OK. 

i. In Authentication/Portal Mapping, click Create New. 

i. Set Users/Groups to ldaps-group. 

ii. Set Portal to agentless-portal. 

iii. Click OK. 

j. Click Apply to save the Agentless VPN settings. 

7. Configure Agentless VPN firewall policy: 

a. Go to Policy & Objects $>$ Firewall Policy, and click Create New. 

b. Set Name to Agentless VPN firewall policy. 

c. Set Schedule to always and Action to Accept. 

d. Set Incoming interface to Agentless VPN interface (ssl.root). 

e. Choose an Outgoing Interface. This example uses port1. 

f. Set the Source to all and User/group to ldaps-group. 

g. Set Destination Address. In this example, the destination is the internal, protected subnet 192.168.1.0. 

h. Set Service to ALL. 

i. Click OK. 

# To configure Agentless VPN using the CLI:

1. Configure the interface and firewall address: 

```txt
config system interface edit "wan1" set vdom "root" set ip 172.20.120.123 255.255.255.0 next end 
```

2. Configure internal interface and protected subnet, then connect the port1 interface to the internal network: 

```txt
config system interface  
edit "port1"  
set vdom "root"  
set ip 192.168.1.99 255.255.255.0  
next  
end 
```

```txt
config firewalladdress edit"192.168.1.0" set subnet 192.168.1.0 255.255.255.0 next   
end 
```

3. Import CA certificate into FortiGate: 

a. Go to System $>$ Features Visibility and ensure Certificates is enabled. 

b. Go to System $>$ Certificates and select Import $>$ CA Certificate. 

c. Select Local PC and then select the certificate file. The CA certificate now appears in the list of External CA Certificates. In the example, it is called CA_ Cert_1. 

d. If you want, you can use CLI commands to rename the system-generated CA_Cert_1 to be more descriptive: 

```ruby
config vpn certificate ca  
    rename CA_Cert_1 to LDAPS-CA  
end 
```

4. Configure the LDAP server: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/7cca97b76b7897be6d6b22bab4afff2601a0c91930d8cce7e2b39f6b6e19475d.jpg)


The LDAP user must either be an administrator, or have the proper permissions delegated to it, to be able to change passwords of other registered users on the LDAP server. 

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
set password-expiry-warning enable
set password-renewal enable
next
end 
```

5. Configure user group: 

```txt
config user group edit "ldaps-group" set member "ldaps-server" next end 
```

6. Configure Agentless VPN portal and predefine RDP bookmark for windows server. 

```batch
config vpn ssl web portal  
edit "agentless-portal"  
set web-mode enable  
config bookmark-group  
edit "gui-bookmarks"  
config bookmarks  
edit "Windows Server"  
set appyte rdp  
set host "192.168.1.114"  
set port 3389  
set logon-user "your-windows-server-user-name"  
set logon-password your-windows-server-password  
next  
end 
```

```txt
next end next end 
```

7. Configure another Agentless VPN portal and disable Agentless VPN on it. 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

8. Configure Agentless VPN settings: 

```txt
config vpn ssl settings
set servercert "server_certicate"
set source-interface "wan1"
set source-address "all"
set default-portal "portal-access disable"
config authentication-rule
edit 1
    set groups "ldaps-group"
    set portal "agentless-portal"
    next
end
end 
```

9. Configure one Agentless VPN firewall policy to allow remote user to access the internal network. This policy does not allow traffic initiated from internal network to remote client. 

```txt
config firewall policy edit 1 set name "AgentlessVPNfirewallpolicy" set srcintf"ssl.root" set dstintf"port1" set srcaddr"all" set dstaddr"192.168.1.0" set action accept set schedule"always" set service"ALL" set nat enable set groups"ldaps-group" next end 
```

# To see the results of web portal:

1. From a remote device, use a web browser to log into the Agentless VPN web portal http://172.20.120.123:10443. 

2. Log in using the ldu1 credentials. Use a user that is configured on FortiAuthenticator with Force password change on next logon. 

3. Click Login. You are prompted to enter a new password. The prompt will timeout after 90 seconds. 

4. On FortiGate, go to Dashboard $>$ Agentless VPN Monitor to verify the list of Agentless VPN users. If the Agentless VPN Monitor is hidden, click $^ +$ under the Dashboard, search for Agentless VPN Monitor, and add it to the display. 

5. Go to Log & Report $>$ System Events, and use the dropdown to select VPN Events to view VPN logs. 

# To check the web portal login using the FortiOS CLI:

<table><tr><td colspan="7"># get vpn ssl monitor</td></tr><tr><td colspan="7">Agentless VPN Login Users:</td></tr><tr><td>Index</td><td>User</td><td>Auth Type</td><td>Timeout</td><td>From</td><td>HTTP in/out</td><td>HTTPS in/out</td></tr><tr><td>0</td><td>1du1</td><td>1(1)</td><td>229</td><td>10.1.100.254</td><td>0/0</td><td>0/0</td></tr><tr><td colspan="7">Agentless VPN sessions:</td></tr><tr><td>Index</td><td>User</td><td>Source IP</td><td>Duration</td><td>I/0 Bytes</td><td colspan="2">Tunnel/Dest IP</td></tr></table>

# Agentless VPN with certificate authentication

This is an example configuration of Agentless VPN that requires users to authenticate using a client certificate. The client certificate is issued by the company Certificate Authority (CA). Each user is issued a certificate with their username in the subject. 

There are two ways to configure certificate authentication: 

1. Using PKI users 

2. Configuring Agentless VPN settings to require a client certificate 

In this example, the server and client certificates are signed by the same Certificate Authority (CA). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/3f8a065cef95fd869c157714e4d959ba096ee2ab6d7dddac07bd21d010fb4306.jpg)


Self-signed certificates are provided by default to simplify initial installation and testing. It is HIGHLY recommended that you acquire a signed certificate for your installation. 

Continuing to use these certificates can result in your connection being compromised, allowing attackers to steal your information, such as credit card details. 

For more information, please review the Use a non-factory SSL certificate for the Agentless VPN portal on page 3092 and learn how to Procuring and importing a signed SSL certificate on page 3878. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/5c6419751d1364ad4c5b334f3969381717b5798fb6b949a8534c1d199aa62575.jpg)


# Using PKI users

When using PKI users, the FortiGate authenticates the user based on there identity in the subject or the common name on the certificate. The certificate must be signed by a CA that is known by the FortiGate, either through the default CA certificates or through importing a CA certificate. 

The user can either match a static subject or common name defined in the PKI user settings, or match an LDAP user in the LDAP server defined in the PKI user settings. Multi-factor authentication can also be enabled with the password as the second factor. 

# Configuring Agentless VPN settings to require a client certificate

Using this method, the user is authenticated based on their regular username and password, but Agentless VPN will still require an additional certificate check. The client certificate only needs to be signed by a known CA in order to pass authentication. 

This method can be configured by enabling Require Client Certificate (reqclientcert) in the Agentless VPN settings. 

# Configuration

In the following example, Agentless VPN users are authenticated using the first method. A PKI user is configured with multi-factor authentication 

# Pre-requisites:

l The CA has already issued a client certificate to the user. 

l The CA has issued a server certificate for the FortiGate’s Agentless VPN portal. 

l The CA certificate is available to be imported on the FortiGate. 

# To configure Agentless VPN in the GUI:

1. Install the server certificate. The server certificate allows the clients to authenticate the server and to encrypt the Agentless VPN traffic. 

a. Go to System $>$ Feature Visibility and ensure Certificates is enabled. 

b. Go to System $>$ Certificates and select Import $>$ Local Certificate. 

l Set Type to Certificate. 

l Choose the Certificate file and the Key file for your certificate, and enter the Password. 

l If required, you can change the Certificate Name. 

The server certificate now appears in the list of Certificates. 

2. Install the CA certificate. 

The CA certificate is the certificate that signed both the server certificate and the user certificate. In this example, it is used to authenticate Agentless VPN users. 

a. Go to System $>$ Certificates and select Import $>$ CA Certificate. 

b. Select Local PC and then select the certificate file. 

The CA certificate now appears in the list of External CA Certificates. In this example, it is called CA_ Cert_1. 

3. Configure PKI users and a user group. 

To use certificate authentication, use the CLI to create PKI users. 

```batch
config user peer  
edit pki01  
set ca CA_Cert_1  
set subject "CN=User01"  
next  
end 
```

Ensure that the subject matches the name of the user certificate. In this example, User01. 

4. After you have create a PKI user, a new menu is added to the GUI: 

a. Go to User & Authentication > PKI to see the new user. 

b. Edit the user account. 

c. Enable Two-factor authentication and set a password for the account. 

d. Go to User & Authentication $>$ User Groups and create a group called agentlessvpngroup. 

e. Add the PKI user pki01 to the group. 

5. Configure Agentless VPN portals. 

a. Go to VPN > Agentless VPN Portals, and click Create New. 

b. Enter a name, such as agentless-portal. 

c. Under Predefined Bookmarks, click Create New, and enter the following details: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>Windows Server</td></tr><tr><td>Type</td><td>RDP</td></tr><tr><td>Host</td><td>192.168.1.114</td></tr><tr><td>Port</td><td>3389</td></tr><tr><td>Single Sign-On</td><td>Disable</td></tr><tr><td>Username</td><td>Set the username to log in to Windows Server.</td></tr><tr><td>Password</td><td>Set the password to log in to Windows Server.</td></tr><tr><td>Port</td><td>3389</td></tr></table>

d. Click OK to save the predefined bookmark. 

e. Click OK to save the portal settings. 

f. Create another Agentless VPN portal and name it portal-access-disabled. 

g. Click OK to save the portal settings. 

h. Disable Agentless VPN for the newly created portal (that is, portal-access-disabled) using CLI: 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

6. Configure Agentless VPN settings. 

a. Go to VPN > Agentless VPN Settings and enable Agentless VPN. 

b. Set the Listen on Interface(s) to wan1. 

c. Set Listen on Port to 10443. 

d. Set Server Certificate to the local certificate that was imported. 

e. Enable Require Client Certificate. 

f. Under Authentication/Portal Mapping, set select All Other Users/Groups, and click Edit. 

g. Use Portal dropdown to select portal-access-disabled. 

h. Click OK. 

i. In Authentication/Portal Mapping, click Create New. 

i. Set Users/Groups to agentlessvpngroup. 

ii. Set Portal to agentless-portal. 

iii. Click OK. 

j. Click Apply to save the Agentless VPN settings. 

7. Configure Agentless VPN firewall policy. 

a. Go to Policy & Objects $>$ Firewall Policy, and click Create New. 

b. Set Name to Agentless VPN firewall policy. 

c. Set Schedule to always and Action to Accept. 

d. Set Incoming interface to Agentless VPN interface (ssl.root). 

e. Choose an Outgoing Interface. This example uses port1. 

f. Set the Source to all and User/group to agentlessvpngroup. 

g. In this example, the Destination is the internal, protected subnet 192.168.1.0. 

h. Set Service to ALL. 

i. Click OK. 

# To configure Agentless VPN in the CLI:

1. Configure the protected subnet: 

```txt
config firewalladdress edit"192.168.1.0" set subnet 192.168.1.0 255.255.255.0 next   
end 
```

2. Install the server certificate: 

The server certificate allows the clients to authenticate the server and to encrypt the Agentless VPN traffic. While it is easier to install the server certificate in the GUI, the CLI can be used to import a p12 certificate from a TFTP server. 

To import a p12 certificate, put the certificate server_certificate.p12 on your TFTP server, then run following command on the FortiGate: 

```txt
execute vpn certificate local import tftp server_certificates.p12 <your tftp_server> p12 <your password for PKCS12 file> 
```

To check that the server certificate is installed: 

```txt
show vpn certificate local server_certificates 
```

# 3. Install the CA certificate:

The CA certificate is the certificate that signed both the server certificate and the user certificate. In this example, it is used to authenticate Agentless VPN users. While it is easier to install the CA certificate from GUI, the CLI can be used to import a CA certificates from a TFTP server. 

To import a CA certificate, put the CA certificate on your TFTP server, then run following command on the FortiGate: 

```txt
execute vpn certificate ca import tftp <your CA certificate name> <your tftp server> 
```

To check that a new CA certificate is installed: 

```txt
show vpn certificate ca 
```

# 4. Configure PKI users and a user group:

```batch
config user peer  
edit pki01  
set ca CA_Cert_1  
set subject "CN=User01"  
set two-factor enable  
set passwd ******  
next  
end 
```

```txt
config user group edit "agentlessvpngroup" set member "pki01" next end 
```

# 5. Configure Agentless VPN portal and predefine RDP bookmark for windows server.

```batch
config vpn ssl web portal  
edit "agentless-portal"  
set web-mode enable  
config bookmark-group  
edit "gui-bookmarks"  
config bookmarks  
edit "Windows Server"  
set aptype rdp  
set host "192.168.1.114"  
set port 3389  
set logon-user "your-windows-server-user-name"  
set logon-password your-windows-server-password  
next  
end  
next  
end  
next 
```

# 6. Configure another Agentless VPN portal and disable Agentless VPN on it.

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

7. Configure Agentless VPN settings: 

```txt
config vpn ssl settings  
set reqclientcert enable  
set banned-cipher SHA1 SHA256 SHA384  
set servercert "server_certificate"  
set source-interface "wan1"  
set source-address "all"  
set default-portal "portal-access-disabled"  
config authentication-rule  
edit 1  
    set groups "agentlessvppngroup"  
    set portal "agentless-portal"  
    next  
end  
end 
```

8. Configure one Agentless VPN firewall policy to allow remote user to access the internal network. This policy does not allow traffic initiated from internal network to remote client. 

```txt
config firewall policy edit1 set name"AgentlessVPNfirewallpolicy" set srcintf"ssl.root" set dstintf"port1" set srcaddr"all" set dstaddr"192.168.1.0" set action accept set schedule"always" set service"ALL" set nat enable set groups"agentlessypngroup" next end 
```

# Installation

To use the user certificate, you must first install it on the user’s PC. When the user tries to authenticate, the user certificate is checked against the CA certificate to verify that they match. 

Every user should have a unique user certificate. This allows you to distinguish each user and revoke a specific user’s certificate, such as if a user no longer has VPN access. 

# To install the user certificate on Windows 7, 8, and 10:

1. Double-click the certificate file to open the Import Wizard. 

2. Use the Import Wizard to import the certificate into the Personal store of the current user. 

# To install the user certificate on Mac OS X:

1. Open the certificate file, to open Keychain Access. 

2. Double-click the certificate. 

3. Expand Trust and select Always Trust. 

# To see the results of Agentless VPN web portal:

1. In a web browser, log into the portal http://172.20.120.123:10443. 

A message requests a certificate for authentication. 

2. Select the user certificate. 

3. Enter your user credentials. 

If the certificate is correct, you can connect to the Agentless VPN web portal. 

# To check the Agentless VPN connection using the GUI:

1. On FortiGate, go to Dashboard $>$ Agentless VPN Monitor to verify the list of Agentless VPN users. If the Agentless VPN Monitor is hidden, click $^ +$ under the Dashboard, search for Agentless VPN Monitor, and add it to the display. 

2. Go to Log & Report $>$ System Events, and use the dropdown to select VPN Events to view VPN logs. 

# To check the Agentless VPN connection using the CLI:

get vpn ssl monitor 

Agentless VPN Login Users: 

<table><tr><td>Index</td><td>User</td><td>Auth Type</td><td>Timeout</td><td>From</td><td>HTTP in/out</td><td>HTTPS in/out</td></tr><tr><td>0</td><td colspan="2">pki01,cn=User01</td><td>1(1)</td><td>229</td><td>10.1.100.254</td><td>0/0 0/0</td></tr><tr><td>1</td><td colspan="2">pki01,cn=User01</td><td>1(1)</td><td>291</td><td>10.1.100.254</td><td>0/0 0/0</td></tr></table>

Agentless VPN sessions: 

<table><tr><td>Index</td><td>User</td><td>Source IP</td><td>Duration</td><td>I/O Bytes</td><td colspan="2">Tunnel/Dest IP</td></tr><tr><td>0</td><td colspan="2">pki01,cn=User01</td><td>10.1.100.254</td><td>9</td><td>22099/43228</td><td>10.212.134.200</td></tr></table>

# Agentless VPN with LDAP-integrated certificate authentication

This is a sample configuration of Agentless VPN that requires users to authenticate using a certificate with LDAP UserPrincipalName checking. 

This sample uses Windows 2012R2 Active Directory acting as both the user certificate issuer, the certificate authority, and the LDAP server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/d74f0acd3e852a2c93aa38d3f2f26a173a643f29449b2388724735aefc5ad5c9.jpg)


When configuring an LDAP connection to an Active Directory server, an administrator must provide Active Directory user credentials. 

l To secure this connection, use LDAPS on both the Active Directory server and FortiGate. See Configuring an LDAP server on page 3225 and Configuring client certificate authentication on the LDAP server on page 3240. 

l Apply the principle of least privilege. For the LDAP regular bind operation, do not use credentials that provide full administrative access to the Windows server when using credentials. See Configuring least privileges for LDAP admin account authentication in Active Directory on page 3233. 

# Sample topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/d3aa0370c24ee196a3ff028a1826ab92fb9237a72b976d94783eb050352c082e.jpg)


# Sample configuration

WAN interface is the interface connected to ISP. This example shows static mode. You can also use DHCP or PPPoE mode. The Agentless VPN connection is established over the WAN interface. 

In this sample, the User Principal Name is included in the subject name of the issued certificate. This is the user field we use to search LDAP in the connection attempt. 

To use the user certificate, you must first install it on the user’s PC. When the user tries to authenticate, the user certificate is checked against the CA certificate to verify that they match. 

Every user should have a unique user certificate. This allows you to distinguish each user and revoke a specific user’s certificate, such as if a user no longer has VPN access. 

# To install the server certificate:

The server certificate is used for authentication and for encrypting Agentless VPN traffic. 

1. Go to System $>$ Feature Visibility and ensure Certificates is enabled. 

2. Go to System $>$ Certificates and select Import $>$ Local Certificate. 

3. Set Type to Certificate. 

4. Choose the Certificate file and the Key file for your certificate, and enter the Password. 

5. If required, change the Certificate Name. 

The server certificate now appears in the list of Certificates. 

# To install the CA certificate:

The CA certificate is the certificate that signed both the server certificate and the user certificate. In this example, it is used to authenticate Agentless VPN users. 

1. Go to System $>$ Certificates and select Import $>$ CA Certificate. 

2. Select Local PC and then select the certificate file. 

The CA certificate now appears in the list of External CA Certificates. In this example, it is called CA_ Cert_1. 

# To configure Agentless VPN using the GUI:

1. Configure the interface and firewall address. The port1 interface connects to the internal network. 

a. Go to Network $>$ Interfaces and edit the wan1 interface. 

b. Set IP/Network Mask to 172.20.120.123/255.255.255.0. 

c. Edit port1 interface and set IP/Network Mask to 192.168.1.99/255.255.255.0. 

d. Click OK. 

e. Go to Policy & Objects $>$ Address and create an address for internet subnet 192.168.1.0. 

2. Configure the LDAP server: 

a. Go to User & Authentication $>$ LDAP Servers and click Create New. 

b. Specify Name and Server IP/Name. 

c. Set Distinguished Name to dc $=$ fortinet-fsso,dc=com. 

d. Set Bind Type to Regular. 

e. Set Username to cn=admin,ou=testing,dc $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ fortinet-fsso,dc=com. 

f. Set Password. 

g. Click OK. 

3. Configure PKI users and a user group: 

To use certificate authentication, use the CLI to create PKI users. 

```txt
config user peer  
edit user1  
set ca CA_Cert_1  
set mfa-server "ldap-AD"  
set mfa-mode subject-identity  
next  
end 
```

When you have create a PKI user, a new menu is added to the GUI: 

a. Go to User & Authentication $> P K I$ to see the new user. 

b. Go to User & Authentication $>$ User $>$ User Groups and create a group agentlessvpn-group. 

c. Add the PKI peer object you created as a local member of the group. 

d. Add a remote group on the LDAP server and select the group of interest. 

You need these users to be members using the LDAP browser window. 

4. Configure Agentless VPN portals. 

a. Go to VPN > Agentless VPN Portals, and click Create New. 

b. Enter a name, such as agentless-portal. 

c. Under Predefined Bookmarks, click Create New, and enter the following details: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>Windows Server</td></tr><tr><td>Type</td><td>RDP</td></tr><tr><td>Host</td><td>192.168.1.114</td></tr><tr><td>Port</td><td>3389</td></tr><tr><td>Single Sign-On</td><td>Disable</td></tr><tr><td>Username</td><td>Set the username to log in to Windows Server.</td></tr><tr><td>Password</td><td>Set the password to log in to Windows Server.</td></tr><tr><td>Port</td><td>3389</td></tr></table>

d. Click OK to save the predefined bookmark. 

e. Click OK to save the portal settings. 

f. Create another Agentless VPN portal and name it portal-access-disabled. 

g. Click OK to save the portal settings. 

h. Disable Agentless VPN for the newly created portal (that is, portal-access-disabled) using CLI: 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

5. Configure Agentless VPN settings: 

a. Go to ${ \cal V } { \cal P } { \cal N } >$ Agentless VPN Settings. 

b. Select the Listen on Interface(s), in this example, wan1. 

c. Set Listen on Port to 10443. 

d. Set Server Certificate to the authentication certificate. 

i. In Authentication/Portal Mapping, select All Other Users/Groups, and click Edit. 

ii. Use Portal dropdown to select portal-access-disabled. 

iii. Click OK. 

e. In Authentication/Portal Mapping, click Create New. 

i. Set Users/Groups to agentlessvpn-group. 

ii. Set Portal to agentless-portal. 

iii. Click OK. 

f. Click Apply to save the Agentless VPN settings. 

6. Configure Agentless VPN firewall policy. 

a. Go to Policy & Objects $>$ Firewall Policy, and click Create New. 

b. Set Name to Agentless VPN firewall policy. 

c. Set Schedule to always and Action to Accept. 

d. Set Incoming interface to Agentless VPN interface (ssl.root). 

e. Choose an Outgoing Interface. This example uses port1. 

f. Set the Source to all and User/group to agentlessvpngroup. 

g. In this example, the Destination is the internal, protected subnet 192.168.1.0. 

h. Set Service to ALL. 

i. Click OK. 

# To configure Agentless VPN using the CLI:

1. Configure the interface and firewall address: 

```txt
config system interface edit "wan1" set vdom "root" set ip 172.20.120.123 255.255.255.0 next end 
```

2. Configure internal interface and protected subnet, then connect the port1 interface to the internal network: 

```txt
config system interface edit "port1" set vdom "root" set ip 192.168.1.99 255.255.255.0 next end 
```

```txt
config firewalladdress edit"192.168.1.0" set subnet 192.168.1.0 255.255.255.0 next   
end 
```

3. Configure the LDAP server: 

```txt
config user ldap  
edit "ldap-AD"  
set server "172.18.60.206"  
set cnid "cn"  
set dn "dc=fortinet-fsso,dc=com"  
set type regular  
set username "cn=admin,ou=testing,dc=fortinet-fsso,dc=com"  
set password ldap-server-password  
next  
end 
```

4. Configure PKI users and a user group: 

```txt
config user peeredit user1 
```

```batch
set ca CA_Cert_1 set mfa-server "ldap-AD" set mfa-mode subject-identity next end 
```

```txt
config user group edit "agentlessvpn-group" set member "ldap-AD" "user1" config match edit 1 set server-name "ldap-AD" set group-name "CN=group3,OU=Testing,DC=Fortinet-FSSO,DC=COM" next end next end 
```

5. Configure Agentless VPN portal and predefine RDP bookmark for windows server. 

```txt
config vpn ssl web portal  
edit "agentless-portal"  
set web-mode enable  
config bookmark-group  
edit "gui-bookmarks"  
config bookmarks  
edit "Windows Server"  
set aptype rdp  
set host "192.168.1.114"  
set port 3389  
set logon-user "your-windows-server-user-name"  
set logon-password your-windows-server-password  
next  
end  
next  
end 
```

6. Configure another Agentless VPN portal and disable Agentless VPN on it. 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

7. Configure Agentless VPN settings: 

```txt
config vpn ssl settings set servercert "server_certicate" set source-interface "wan1" 
```

```tcl
set source-address "all"  
set default-portal "agentless-portal"  
config authentication-rule  
edit 1  
    set groups "agentlessvpn-group"  
    set portal "agentless-portal"  
    next  
end  
end 
```

8. Configure one Agentless VPN firewall policy to allow remote user to access the internal network. This policy does not allow traffic initiated from internal network to remote client. 

```txt
config firewall policy edit 1 set name "AgentlessVPNfirewallpolicy" set srcintf"ssl.root" set dstintf"port1" set srcaddr"all" set dstaddr"192.168.1.0" set action accept set schedule"always" set service"ALL" set nat enable set groups"agentlessvpngroup" next end 
```

# To see the results of Agentless VPN portal:

1. In a web browser, log into the portal http://172.20.120.123:10443. 

A message requests a certificate for authentication. 

2. Select the user certificate. It does not require username and password. 

You can connect to the Agentless VPN web portal. 

# To check the Agentless VPN connection using the GUI:

1. On FortiGate, go to Dashboard $>$ Agentless VPN Monitor to verify the list of Agentless VPN users. If the Agentless VPN Monitor is hidden, click $^ +$ under the Dashboard, search for Agentless VPN Monitor, and add it to the display. 

2. Go to Log & Report $>$ System Events, and use the dropdown to select VPN Events to view VPN logs. 

# To check the Agentless VPN connection using the CLI:

```txt
get vpn ssl monitor  
Agentless VPN Login Users:  
Index User Auth Type Timeout From HTTP in/out HTTPS in/out  
0 test3 1(1) 229 10.1.100.254 0/0 0/0 
```

Agentless VPN sessions: 

Index 

User 

Source IP 

Duration 

I/O Bytes 

Tunnel/Dest IP 

# To check the real-time authentication debug logs using the CLI:

Below is a sample output of diagnose debug application fnbamd -1 while the user connects. This is a shortened output sample of a few locations to show the important parts. This sample shows lookups to find the group memberships (three groups total) of the user and that the correct group being found results in a match. 

```ini
[1148] fnbamd_ldap_recv-Response len: 16, svr: 172.18.60.206  
[829] fnbamd_ldap_parser_response-Got oneMESSAGE. ID:4, type:search-result  
[864] fnbamd_ldap_parser_response-ret=0  
[1386] __fnbamd_ldap_primary grp_next-Auth accepted  
[910] __ldap_rxtx-Change state to 'Done'  
[843] __ldap_rxtx-state 23(Done)  
[925] fnbamd_ldap_send-sending 7 bytes to 172.18.60.206  
[937] fnbamd_ldap_send-Request is sent. ID 5  
[753] __ldap_stop-svr 'ldap-AD'  
[53] ldap_dn_list_del_all-Del CN=test3,OU=Testing,DC=Fortinet-FSSO,DC=COM  
[399] ldap_copy_GRP_list-copied CN=group3,OU=Testing,DC=Fortinet-FSSO,DC=COM  
[399] ldap_copy_GRP_list-copied CN=Domain Users,CN=Users,DC=Fortinet-FSSO,DC=COM  
[2088] fnbamd_auth_cert_check-Matching group 'agentlessvpn-group'  
[2007] __match_ldap_group-Matching server 'ldap-AD' - 'ldap-AD'  
[2015] __match_ldap_group-Matching group 'CN=group3,OU=Testing,DC=Fortinet-FSSO,DC=COM' - 'CN=group3,OU=Testing,DC=Fortinet-FSSO,DC=COM'  
[2091] fnbamd.auth_cert_check-Group 'agentlessvpn-group' matched  
[2120] fnbamd.auth_cert_result-Result for ldap svr[0] 'ldap-AD' is SUCCESS  
[2126] fnbamd.auth_cert_result-matched user 'test3', matched group 'agentlessvpn-group' 
```

You can also use diagnose firewall auth list to validate that a firewall user entry exists for the Agentless VPN user and is part of the right groups. 

# Agentless VPN for remote users with MFA and user sensitivity

By default, remote LDAP and RADIUS user names are case sensitive. When a remote user object is applied to Agentless VPN authentication, the user must type the exact case that is used in the user definition on the FortiGate. 

Case sensitivity and accents can be ignored by disabling the username-sensitivity CLI command, allowing the remote user object to match any case or accents that the end user types in. 

In this example, a remote user is configured with multi-factor authentication (MFA). The user group includes the LDAP user and server and is applied to Agentless VPN authentication and the policy. 

# Topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/82bf74821145e1c00f26f832d0fc614817b677bcffe383d65fb1cf7815e85931.jpg)


# Example configuration

# To configure the LDAP server:

1. Generate and export a CA certificate from the AD server . 

2. Import the CA certificate into FortiGate: 

a. Go to System $>$ Features Visibility and ensure Certificates is enabled. 

b. Go to System $>$ Certificates and select Import $>$ CA Certificate. 

c. Select Local PC and then select the certificate file. 

The CA certificate now appears in the list of External CA Certificates. In this example, it is called CA_ Cert_1. 

d. If you want, you can use CLI commands to rename the system-generated CA_Cert_1 to be more descriptive: 

```txt
config vpn certificate ca  
 Rename CA_Cert_1 to LDAPS-CA  
end 
```

3. Configure the LDAP user: 

a. Go to User & Authentication $>$ LDAP Servers and click Create New. 

b. Configure the following options for this example: 

<table><tr><td>Name</td><td>WIN2K16-KLHOME</td></tr><tr><td>Server IP/Name</td><td>192.168.20.6</td></tr><tr><td>Server Port</td><td>636</td></tr><tr><td>Common Name Identifier</td><td>sAMAccountName</td></tr><tr><td>Distinguished Name</td><td>dc=KLHOME,dc=local</td></tr><tr><td>Bind Type</td><td>Regular</td></tr><tr><td>Username</td><td>KLHOME\Administrator</td></tr><tr><td>Password</td><td>**********</td></tr><tr><td>Secure Connection</td><td>Enable</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/531ef615a8916004f97ef6c70f30f0386f918d0ca2f0cf010db3c94c4890b064.jpg)


# c. Click OK.

# To configure an LDAP user with MFA:

1. Go to User & Authentication $>$ User Definition and click Create New. 

2. Select Remote LDAP User, then click Next. 

3. Select the just created LDAP server, then click Next. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/48296b02e49b25adcc40fbf91fe1eec031951fbcf8d4638258da1edb8f006d35.jpg)


4. Right click to add the selected user, then click Submit. 

5. Edit the user that you just created. 

The username will be pulled from the LDAP server with the same case as it has on the server. 

6. Set the Email Address to the address that FortiGate will send the FortiToken to. 

7. Enable Two-factor Authentication. 

8. Set Authentication Type to FortiToken. 

9. Set Token to a FortiToken device. See for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/898dc6b7554bb3023efdfb150e599b5a618415f3f30a32e2925c338beb3060ae.jpg)


10. Click OK. 

# To disable case and accent sensitivity on the remote user:

This can only be configured in the CLI. 

```txt
config user local
edit "fgdocs"
set type ldap
set two-factor fortitoken
set fortitoken "FTKMOBxxxxxxxxxx"
set email-to "fgdocs@fortinet.com"
set username-sensitivity disable
set ldap-server "WIN2K16-KLHOME"
next
end 
```

# To configure a user group with the remote user and the LDAP server:

1. Go to User & Authentication $>$ User Groups and click Create New. 

2. Set the Name to LDAP-USERGRP. 

3. Set Members to the just created remote user. 

4. In the Remote Groups table, click Add: 

a. Set Remote Server to the LDAP server. 

b. Set the group or groups that apply, and right click to add them. 

c. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/e8f7c43ddefc30c1a2126db3317bb348440c84ae81bfb455049e8994730de7f2.jpg)


5. Click OK. 

# To configure Agentless VPN Portal:

1. Go to VPN > Agentless VPN Portals, and click Create New. 

2. Enter a Name, such as agentless-portal. 

3. Under Predefined Bookmarks, click Create New, and enter following details: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>Windows Server</td></tr><tr><td>Type</td><td>RDP</td></tr><tr><td>Host</td><td>192.168.1.114</td></tr><tr><td>Port</td><td>3389</td></tr><tr><td>Single Sign-On</td><td>Disable</td></tr><tr><td>Username</td><td>Set the username to login to Windows Server</td></tr><tr><td>Password</td><td>Set the password to login to Windows Server</td></tr><tr><td>Port</td><td>3389</td></tr></table>

4. Click OK to save the predefined bookmark. 

5. Click OK to save the portal settings. 

6. Create another Agentless VPN Portal and name it as portal-access-disabled. 

7. Click OK to save the portal settings. 

8. Disable Agentless VPN for the newly created portal (that is, portal-access-disabled) using CLI: 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

# To configure Agentless VPN settings and apply the user group to the Agentless VPN portal:

1. Go to VPN > Agentless VPN Settings. 

2. Set Agentless VPN status to Enable. 

3. For Listen on Interface(s), select wan1. 

4. Set Listen on Port to 10443. 

5. Choose a certificate for Server Certificate. The default is Fortinet_Factory. 

6. In Authentication/Portal Mapping, select All Other Users/Groups, and click Edit. 

7. Use Portal dropdown to select portal-access-disabled. 

8. Click OK. 

9. In Authentication/Portal Mapping, click Create New. 

a. Set Users/Groups to LDAP-USERGRP. 

b. Set Portal to agentless-portal. 

c. Click OK. 

10. Click Apply to save the Agentless VPN settings. 

# To apply the user group to Agentless VPN firewall policy:

1. Go to Policy & Objects $>$ Firewall Policy, and click Create New. 

2. Set Name as Agentless VPN firewall policy. 

3. Set Schedule to always and Action to Accept. 

4. Set Incoming interface to Agentless VPN interface (ssl.root). 

5. Choose an Outgoing Interface. This example uses port1. 

6. Set the Source to all and User/group to LDAP-USERGRP. 

7. In this example, the Destination is the internal, protected subnet 192.168.1.0. 

8. Set Service to ALL. 

9. Click OK. 

# To configure this example in the CLI:

1. Configure the LDAP server: 

```batch
config user ldap
edit "WIN2K16-KLHOME"
set server "192.168.20.6"
set cnid "sAMAccountName"
set dn "dc=KLHOME,dc=local"
set type regular
set username "KLHOME\Administrator"
set password*****
set securePEARs
set ca-cert "CA_Cert_1"
set port 636
next
end 
```

2. Configure an LDAP user with MFA and disable case and accent sensitivity on the remote user: 

```txt
config user local
edit "fgdocs"
set type ldap
set two-factor fortitoken
set fortitoken "FTKMOBxxxxxxxxxx"
set email-to "fgdocs@fortinet.com"
set username-sensitivity disable
set ldap-server "WIN2K16-KLHOME"
next
end 
```

3. Configure a user group with the remote user and the LDAP server: 

```batch
config user group edit "LDAP-USERGRP" set member "fgdocs" "WIN2K16-KLHOME" next end 
```

4. Configure Agentless VPN portal and predefine RDP bookmark for windows server. 

```batch
config vpn ssl web portal  
edit "agentless-portal"  
set web-mode enable  
config bookmark-group  
edit "gui-bookmarks"  
config bookmarks  
edit "Windows Server"  
set aptype rdp  
set host "192.168.1.114"  
set port 3389  
set logon-user "your-windows-server-user-name"  
set logon-password your-windows-server-password  
next  
end  
next  
end  
next 
```

5. Configure another Agentless VPN portal and disable Agentless VPN on it. 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

6. Apply the user group to the Agentless VPN portal: 

```batch
config vpn ssl settings set servercert "Fortinet_Factory" 
```

```tcl
set source-interface "wan1"  
set source-address "all"  
set default-portal "portal-access-disabled"  
config authentication-rule  
edit 1  
    set groups "LDAP-USERGRP"  
    set portal "agentless-portal"  
    next  
end  
end 
```

7. Configure one Agentless VPN firewall policy to allow the remote user to access the internal network. This policy does not allow traffic initiated from internal network to remote client: 

```txt
config firewall policy edit 1 set name "AgentlessVPNfirewallpolicy" set srcintf"ssl.root" set dstintf"port1" set action accept set srcaddr"all" set dstaddr"192.168.1.0" set schedule"always" set service"ALL" set nat enable set groups"LDAP-USERGRP" next end 
```

# Verification

# To test the connection with case sensitivity disabled:

1. From a remote device, use a web browser to log in to the Agentless VPN web portal https://172.20.120.123:10443. 

2. Connect to the Agentless VPN: 

a. Log in to the tunnel with the username, using the same case that it is on the FortiGate. 

b. When prompted, enter your FortiToken code. 

You should now be connected. 

3. Check the web portal log in using the CLI: 

```txt
get vpn ssl monitor   
Agentless VPN Login Users:   
Index User Group Auth Type Timeout From HTTP in/out HTTPS in/out   
0 fgdocs LDAP-USERGRP 16(1) 289 192.168.2.202 0/0 0/0   
Agentless VPN sessions:   
Index User Group Source IP Duration I/O Bytes Tunnel/Dest IP 
```

4. Log out from the Agentless VPN portal. 

5. Reconnect to the Agentless VPN portal: 

a. Log in to the Agentless VPN portal with the username, using a different case than on the FortiGate. 

b. When prompted, enter your FortiToken code. 

You should now be connected. 

6. Check the web portal log in using the CLI: 

```txt
get vpn ssl monitor   
Agentless VPN Login Users:   
Index User Group Auth Type Timeout From HTTP in/out HTTPS in/out 0 FGDOCS LDAP-USERGRP 16(1) 289 192.168.2.202 0/0 0/0   
Agentless VPN sessions: Index User Group Source IP Duration I/O Bytes Tunnel/Dest IP 
```

In both cases, the remote user is matched against the remote LDAP user object and prompted for multifactor authentication. 

# To test the connection with case and accent sensitivity enabled:

1. Enable case and accent sensitivity for the user: 

```txt
config user local edit "fgdocs" set username-sensitivity enable next end 
```

2. Connect to the Agentless VPN portal: 

a. Log in to the Agentless VPN portal with the username, using the same case that it is on the FortiGate. 

b. When prompted, enter your FortiToken code. You should now be connected. 

3. Check the web portal log in using the CLI: 

```txt
get vpn ssl monitor   
Agentless VPN Login Users:   
Index User Group Auth Type Timeout From HTTP in/out HTTPS in/out 0 fgdocs LDAP-USERGRP 16(1) 289 192.168.2.202 0/0 0/0   
Agentless VPN sessions:   
Index User Group Source IP Duration I/O Bytes Tunnel/Dest IP 0 fgdocs LDAP-USERGRP 192.168.2.202 45 99883/5572 10.212.134.200 
```

4. Log out from Agentless VPN portal. 

5. Reconnect to the Agentless VPN portal: 

a. Log in to the Agentless VPN portal with the username, using a different case than on the FortiGate. You will not be prompted for your FortiToken code. You should now be connected. 

6. Check the web portal log in using the CLI: 

# get vpn ssl monitor 

Agentless VPN Login Users: 

<table><tr><td>Index</td><td>User</td><td>Group</td><td>Auth Type</td><td>Timeout</td><td>From</td><td>HTTP in/out</td><td>HTTPS in/out</td></tr><tr><td>0</td><td>FGdocs</td><td></td><td>LDAP-USERGRP</td><td>16(1)</td><td>289</td><td>192.168.2.202</td><td>0/0</td></tr></table>

Agentless VPN sessions: 

<table><tr><td>Index</td><td>User</td><td>Group</td><td>Source IP</td><td>Duration</td><td>I/O Bytes</td><td>Tunnel/Dest IP</td></tr></table>

In this case, the user is allowed to log in without a FortiToken code because the entered user name did not match the name defined on the remote LDAP user object. Authentication continues to be evaluated against the LDAP server though, which is not case sensitive. 

# Agentless VPN with FortiToken mobile push authentication

This is a sample configuration of Agentless VPN that uses FortiToken mobile push two-factor authentication. If you enable push notifications, users can accept or deny the authentication request. 

# Sample topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/c98ba532e329b33452addf69babd9a475102e97780dd67e25491601a0e1bd6e9.jpg)


# Sample configuration

WAN interface is the interface connected to ISP. This example shows static mode. You can also use DHCP or PPPoE mode. The Agentless VPN connection is established over the WAN interface. 

# To configure Agentless VPN using the GUI:

1. Configure the interface and firewall address. The port1 interface connects to the internal network. 

a. Go to Network $>$ Interfaces and edit the wan1 interface. 

b. Set IP/Network Mask to 172.20.120.123/255.255.255.0. 

c. Edit port1 interface and set IP/Network Mask to 192.168.1.99/255.255.255.0. 

d. Click OK. 

e. Go to Policy & Objects $>$ Address and create an address for internet subnet 192.168.1.0. 

2. Register FortiGate for FortiCare Support: 

To add or download a mobile token on FortiGate, FortiGate must be registered for FortiCare Support. If your FortiGate is registered, skip this step. 

a. Go to Dashboard $>$ Licenses. 

b. Hover the pointer on Support to check if FortiCare registered. If not, click it and select Register. 

3. Add FortiToken mobile to FortiGate: 

If your FortiGate has FortiToken installed, skip this step. 

a. Go to User & Authentication $>$ FortiTokens and click Create New. 

b. Select Mobile Token and type in Activation Code. 

c. Every FortiGate has two free mobile tokens. Go to User & Authentication $>$ FortiTokens and click Import Free Trial Tokens. 

4. Enable FortiToken mobile push: 

To use FTM-push authentication, use CLI to enable FTM-Push on the FortiGate. 

a. Ensure server is reachable from the Internet and enter the following CLI commands: 

```txt
config system ftm-push set server 172.20.120.123 set status enable end 
```

b. Go to Network $>$ Interfaces. 

c. Edit the wan1 interface. 

d. Under Administrative Access > IPv4, select FTM. 

e. Click OK. 

5. Configure user and user group: 

a. Go to User & Authentication $>$ User Definition to create a local user agentlessvpnuser1. 

b. Enter the user's Email Address. 

c. Enable Two-factor Authentication and select one mobile Token from the list, 

d. Enable Send Activation Code and select Email. 

e. Click Next and click Submit. 

f. Go to User & Authentication $>$ User Groups to create a group agentlessvpngroup with the member agentlessvpnuser1. 

6. Activate the mobile token: 

a. When the user agentlessvpnuser1 is created, an email is sent to the user's email address. Follow the instructions to install your FortiToken mobile application on your device and activate your token. 

7. Configure Agentless VPN portals. 

a. Go to VPN > Agentless VPN Portals, and click Create New. 

b. Enter a name, such as agentless-portal. 

c. Under Predefined Bookmarks, click Create New, and enter the following details: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>Windows Server</td></tr><tr><td>Type</td><td>RDP</td></tr><tr><td>Host</td><td>192.168.1.114</td></tr><tr><td>Port</td><td>3389</td></tr><tr><td>Single Sign-On</td><td>Disable</td></tr><tr><td>Username</td><td>Set the username to log in to Windows Server.</td></tr><tr><td>Password</td><td>Set the password to log in to Windows Server.</td></tr><tr><td>Port</td><td>3389</td></tr></table>

d. Click OK to save the predefined bookmark. 

e. Click OK to save the portal settings. 

f. Create another Agentless VPN portal and name it portal-access-disabled. 

g. Click OK to save the portal settings. 

h. Disable Agentless VPN for the newly created portal (that is, portal-access-disabled) using CLI: 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

8. Configure Agentless VPN settings. 

a. Go to VPN > Agentless VPN Settings. 

b. Set Agentless VPN to Enable. 

c. Set the Listen on Interface(s) to wan1. 

d. Set Listen on Port to 10443. 

e. Choose a certificate for Server Certificate. The default is Fortinet_Factory. 

f. Under Authentication/Portal Mapping, set select All Other Users/Groups, and click Edit. 

g. Use Portal dropdown to select portal-access-disabled. 

h. Click OK. 

i. In Authentication/Portal Mapping, click Create New. 

i. Set Users/Groups to agentlessvpngroup. 

ii. Set Portal to agentless-portal. 

iii. Click OK. 

j. Click Apply to save the Agentless VPN settings. 

9. Configure Agentless VPN firewall policy: 

a. Go to Policy & Objects $>$ Firewall Policy, and click Create New. 

b. Set Name to Agentless VPN firewall policy. 

c. Set Schedule to always and Action to Accept. 

d. Set Incoming interface to Agentless VPN tunnel interface(ssl.root). 

e. Choose an Outgoing Interface. This example uses port1. 

f. Set the Source to all and User/group to agentlessvpngroup. 

g. Set Destination Address. In this example, the destination is the internal, protected subnet 192.168.1.0. 

h. Set Service to ALL. 

i. Click OK. 

# To configure Agentless VPN using the CLI:

1. Configure the interface and firewall address. 

```txt
config system interface  
edit "wan1"  
set vdom "root"  
set ip 172.20.120.123 255.255.255.0 
```

```txt
next end 
```

2. Configure internal interface and protected subnet, then connect the port1 interface to the internal network. 

```txt
config system interface  
edit "port1"  
set vdom "root"  
set ip 192.168.1.99 255.255.255.0  
next  
end 
```

```txt
config firewalladdress edit"192.168.1.0" set subnet 192.168.1.0 255.255.255.0 next   
end 
```

3. Register FortiGate for FortiCare Support. 

To add or download a mobile token on FortiGate, FortiGate must be registered for FortiCare Support. If your FortiGate is registered, skip this step. 

```batch
diagnose forticare direct-registration product-registration -a "your account@xxx.com" -p "your password" -T "Your Country/Region" -R "Your Reseller" -e 1 
```

4. Add FortiToken mobile to FortiGate: 

```txt
execute fortitoken-mobile import <your FTM code> 
```

If your FortiGate has FortiToken installed, skip this step. 

Every FortiGate has two free mobile Tokens. You can download the free token. 

```txt
execute fortitoken-mobile import 0000-0000-0000-0000-0000 
```

5. Enable FortiToken mobile push: 

a. To use FTM-push authentication, ensure server is reachable from the Internet and enable FTMpush in the FortiGate: 

```txt
config system ftm-push set server 172.20.120.123 set status enable end 
```

b. Enable FTM service on WAN interface: 

```txt
config system interface edit "wan1" append allowaccess ftm next end 
```

6. Configure user and user group: 

```ruby
config user local
edit "agentlessvpnuser1"
set type password
set two-factor fortitoken
set fortitoken <select mobile token for the option list>
set email-to <user's email address>
setpasswd <user's password>
next
end
config user group
edit "agentlessvpngroup"
set member "agentlessvpnuser1"
next
end 
```

7. Activate the mobile token. 

When the user agentlessvpnuser1 is created, an email is sent to the user's email address. Follow the instructions to install your FortiToken mobile application on your device and activate your token. 

8. Configure Agentless VPN portal and predefine RDP bookmark for windows server. 

```batch
config vpn ssl web portal  
edit "agentless-portal"  
set web-mode enable  
config bookmark-group  
edit "gui-bookmarks"  
config bookmarks  
edit "Windows Server"  
set aptype rdp  
set host "192.168.1.114"  
set port 3389  
set logon-user "your-windows-server-user-name"  
set logon-password your-windows-server-password  
next  
end  
next  
end  
next 
```

9. Configure another Agentless VPN portal and disable Agentless VPN on it. 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

10. Configure Agentless VPN settings: 

```tcl
config vpn ssl settings set servercert "Fortinet_Factory" set source-interface "wan1" 
```

```txt
set source-address "all"  
set default-portal "portal-access-disabled"  
config authentication-rule  
edit 1  
    set groups "agentlessvpngroup"  
    set portal "agentless-portal"  
    next  
end  
end 
```

11. Configure one Agentless VPN firewall policy to allow remote user to access the internal network. This policy does not allow traffic initiated from internal network to remote client. 

```txt
config firewall policy  
edit 1  
set name"sslvpn web mode access"  
set srcintf"ssl.root"  
set dstintf"port1"  
set srcaddr "all"  
set dstaddr "192.168.1.0"  
set groups"sslpnggroup"  
set action accept  
set schedule"always"  
set service"ALL"  
set nat enable  
next  
end 
```

# To see the results of web portal:

1. From a remote device, use a web browser to log into the Agentless VPN web portal http://172.20.120.123:10443. 

2. Log in using the agentlessvpnuser1 credentials. The FortiGate pushes a login request notification through the FortiToken mobile application. 

3. Check your mobile device and select Approve. When the authentication is approved, agentlessvpnuser1 is logged into the Agentless VPN portal. 

# To check the Agentless VPN connection using the GUI:

1. On FortiGate, go to Dashboard $>$ Agentless VPN Monitor to verify the list of Agentless VPN users. If the Agentless VPN Monitor is hidden, click $^ +$ under the Dashboard, search for Agentless VPN Monitor, and add it to the display. 

2. Go to Log & Report $>$ System Events, and use the dropdown to select VPN Events to view VPN logs. 

# To check the web portal login using the CLI:

```txt
get vpn ssl monitor
Agentless VPN Login Users:
Index User Auth Type Timeout From HTTP in/out HTTPS in/out
0 agentlessvpnuser1 1(1) 229 10.1.100.254 0/0 0/0 
```

Agentless VPN sessions: 

Index 

User 

Source IP 

Duration 

I/O Bytes 

Tunnel/Dest IP 

# Agentless VPN with RADIUS on FortiAuthenticator

This is a sample configuration of Agentless VPN that uses FortiAuthenticator as a RADIUS authentication server. 

# Sample topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/88b5850002bbcf6edab9d4df52465ee51c0a67b76a7f5c26188745deadc729f0.jpg)


# Sample configuration

WAN interface is the interface connected to ISP. This example shows static mode. You can also use DHCP or PPPoE mode. The Agentless VPN connection is established over the WAN interface. 

# To configure FortiAuthenticator using the GUI:

1. Create a user on the FortiAuthenticator. 

a. On the FortiAuthenticator, go to Authentication $>$ User Management $>$ Local Users to create a user agentlessvpnuser1. 

b. Enable Allow RADIUS authentication and click OK to access additional settings. 

c. Go to Authentication $>$ User Management $>$ User Groups to create a group agentlessvpngroup. 

d. Add agentlessvpnuser1 to the group by moving the user from Available users to Selected users. 

2. Create the RADIUS client (FortiGate) on the FortiAuthenticator. 

a. On the FortiAuthenticator, go to Authentication $>$ RADIUS Service $>$ Clients to add the FortiGate as a RADIUS client OfficeServer). 

b. Enter the FortiGate IP address and set a Secret. The secret is a pre-shared secure password that the FortiGate uses to authenticate to the FortiAuthenticator. 

c. Set Realms to local | Local users. 

# To configure Agentless VPN using the GUI:

1. Configure the interface and firewall address. The port1 interface connects to the internal network. 

a. Go to Network $>$ Interfaces and edit the wan1 interface. 

b. Set IP/Network Mask to 172.20.120.123/255.255.255.0. 

c. Edit port1 interface and set IP/Network Mask to 192.168.1.99/255.255.255.0. 

d. Click OK. 

e. Go to Policy & Objects $>$ Addresses and create an address for internal subnet 192.168.1.0. 

2. Create a RADIUS user and user group . 

a. On the FortiGate, go to User & Authentication $>$ RADIUS Servers to create a user to connect to the RADIUS server (FortiAuthenticator). 

b. For Name, use FAC-RADIUS. 

c. Enter the IP address of the FortiAuthenticator, and enter the Secret created above. 

d. Click Test Connectivity to ensure you can connect to the RADIUS server. 

e. Select Test User Credentials and enter the credentials for sslvpnuser1. The FortiGate can now connect to the FortiAuthenticator as the RADIUS client. 

f. Go to User & Authentication $>$ User Groups and click Create New to map authenticated remote users to a user group on the FortiGate. 

g. For Name, use AgentlessVPNGroup. 

h. In Remote Groups, click Add. 

i. In the Remote Server dropdown list, select FAC-RADIUS. 

j. Leave the Groups field blank. 

3. Configure Agentless VPN portals. 

a. Go to VPN > Agentless VPN Portals, and click Create New. 

b. Enter a name, such as agentless-portal. 

c. Under Predefined Bookmarks, click Create New, and enter the following details: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>Windows Server</td></tr><tr><td>Type</td><td>RDP</td></tr><tr><td>Host</td><td>192.168.1.114</td></tr><tr><td>Port</td><td>3389</td></tr><tr><td>Single Sign-On</td><td>Disable</td></tr><tr><td>Username</td><td>Set the username to log in to Windows Server.</td></tr><tr><td>Password</td><td>Set the password to log in to Windows Server.</td></tr><tr><td>Port</td><td>3389</td></tr></table>

d. Click OK to save the predefined bookmark. 

e. Click OK to save the portal settings. 

f. Create another Agentless VPN portal and name it portal-access-disabled. 

g. Click OK to save the portal settings. 

h. Disable Agentless VPN for the newly created portal (that is, portal-access-disabled) using CLI: 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

4. Configure Agentless VPN settings. 

a. Go to VPN > Agentless VPN Settings. 

b. Set Agentless VPN status to Enable. 

c. Set Listen on Interface(s) to wan1. 

d. Set Listen on Port to 10443. 

e. Choose a certificate for Server Certificate. The default is Fortinet_Factory. 

f. In Authentication/Portal Mapping, select All Other Users/Groups, and click Edit. 

g. Use Portal dropdown to select portal-access-disabled. 

h. Click OK. 

i. In Authentication/Portal Mapping, click Create New. 

i. Set Users/Groups to AgentlessvpnGroup. 

ii. Set Portal to agentless-portal. 

iii. Click OK. 

j. Click Apply to save the Agentless VPN settings. 

5. Configure Agentless VPN firewall policy. 

a. Go to Policy & Objects $>$ Firewall Policy, and click Create New. 

b. Set Name to Agentless VPN firewall policy. 

c. Set Schedule to always and Action to Accept. 

d. Set Incoming interface to Agentless VPN interface (ssl.root). 

e. Choose an Outgoing Interface. This example uses port1. 

f. Set the Source to all and User/group to AgentlessVPNGroup. 

g. In this example, the Destination is the internal, protected subnet 192.168.1.0. 

h. Set Service to ALL. 

i. Enable NAT. 

j. Configure the remaining options as required. 

k. Click OK. 

# To configure Agentless VPN using the CLI:

1. Configure the interface and firewall address. 

```txt
config system interface edit "wan1" set vdom "root" set ip 172.20.120.123 255.255.255.0 next end 
```

2. Configure internal interface and protected subnet, then connect the port1 interface to the internal network. 

```txt
config system interface  
edit "port1"  
set vdom "root"  
set ip 192.168.1.99 255.255.255.0  
next  
end 
```

```txt
config firewalladdress edit"192.168.1.0" set subnet 192.168.1.0 255.255.255.0 next   
end 
```

3. Create a RADIUS user and user group. 

```txt
config user radius edit "FAC-RADIUS" set server "172.20.120.161" set secret <FAC client secret> next end 
```

```txt
config user group edit"sslpnggroup" set member "FAC-RADIUS" next   
end 
```

4. Configure Agentless VPN portal and predefine RDP bookmark for windows server. 

```batch
config vpn ssl web portal  
edit "agentless-portal"  
set web-mode enable  
config bookmark-group  
edit "gui-bookmarks"  
config bookmarks  
edit "Windows Server"  
set aptype rdp  
set host "192.168.1.114"  
set port 3389  
set logon-user "your-windows-server-user-name"  
set logon-password your-windows-server-password  
next  
end  
next  
end  
next 
```

5. Configure another Agentless VPN portal and disable Agentless VPN on it. 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

6. Configure Agentless VPN settings. 

```txt
config vpn ssl settings set banned-cipher SHA1 SHA256 SHA384 set servercert "server_certificate" set port 1443 set source-interface "wan1" set source-address "all" set default-portal "portal-access-disabled" config authentication-rule edit 1 set groups "agentlessvppngroup" set portal "agentless-portal" next end end 
```

7. Configure one Agentless VPN firewall policy to allow remote users to access the internal network. This policy does not allow traffic initiated from internal network to remote client. 

```txt
config firewall policy edit1 set name"AgentlessVPNfirewallpolicy" set srcintf"ssl.root" set dstintf"port1" set srcaddr"all" set dstaddr"192.168.1.0" set action accept seet schedule"always" set service"ALL" set nat enable set groups"agentlessvpngroup" next end 
```

# To see the results of web portal:

1. From a remote device, use a web browser to log into the Agentless VPN web portal http://172.20.120.123:10443. 

2. Log in using the agentlessvpnuser1 credentials. 

# To check the Agentless VPN connection using the GUI:

1. On FortiGate, go to Dashboard $>$ Agentless VPN Monitor to verify the list of Agentless VPN users. If the Agentless VPN Monitor is hidden, click $^ +$ under the Dashboard, search for Agentless VPN Monitor, and add it to the display. 

2. Go to Log & Report $>$ System Events, and use the dropdown to select VPN Events to view VPN logs. 

# To check the web portal login using the CLI:

<table><tr><td colspan="9">get vpn ssl monitor</td></tr><tr><td colspan="9">Agentless VPN Login Users:</td></tr><tr><td>Index</td><td>User</td><td>Auth</td><td>Type</td><td>Timeout</td><td>From</td><td>HTTP</td><td>in/out</td><td>HTTPS in/out</td></tr><tr><td>0</td><td>agentlessvpnuser1</td><td>1(1)</td><td></td><td>229</td><td>10.1.100.254</td><td>0/0</td><td></td><td>0/0</td></tr><tr><td colspan="9">Agentless VPN sessions:</td></tr><tr><td>Index</td><td>User</td><td>Source IP</td><td colspan="2">Duration</td><td>I/0 Bytes</td><td colspan="3">Tunnel/Dest IP</td></tr></table>

# Agentless VPN with RADIUS and FortiToken mobile push on FortiAuthenticator

This is a sample configuration of Agentless VPN that uses FortiAuthenticator as a RADIUS authentication server and FortiToken mobile push two-factor authentication. If you enable push notifications, users can accept or deny the authentication request. 

# Sample topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/bd8c5702d861b003a191fe49d30a8b5cac450f79f87c205d70e745a87969b034.jpg)


# Sample configuration

WAN interface is the interface connected to ISP. This example shows static mode. You can also use DHCP or PPPoE mode. The Agentless VPN connection is established over the WAN interface. 

# To configure FortiAuthenticator using the GUI:

1. On the FortiAuthenticator, go to System $>$ Administration $>$ System Access and configure a Public IP/FQDN for FortiToken Mobile. If the FortiAuthenticator is behind a firewall, the public IP/FQDN will be an IP/port forwarding rule directed to one of the FortiAuthenticator interfaces. The interface that receives the approve/deny FTM push responses must have the FortiToken Mobile API service enabled. 

2. Add a FortiToken mobile license on the FortiAuthenticator: 

a. Go to Authentication $>$ User Management $>$ FortiTokens. 

b. Click Create New. 

c. Set Token type to FortiToken Mobile and enter the FortiToken Activation codes. 

3. Create the RADIUS client (FortiGate) on the FortiAuthenticator: 

a. Go to Authentication $>$ RADIUS Service $>$ Clients to add the FortiGate as a RADIUS client OfficeServer). 

b. Enter the FortiGate IP address and set a Secret. The secret is a pre-shared secure password that the FortiGate uses to authenticate to the FortiAuthenticator. 

c. Set Authentication method to Enforce two-factor authentication. 

d. Select Enable FortiToken Mobile push notifications authentication. 

e. Set Realms to local | Local users. 

4. Create a user and assign FortiToken mobile to the user on the FortiAuthenticator: 

a. Go to Authentication $>$ User Management $>$ Local Users to create a user agentlessvpnuser1. 

b. Enable Allow RADIUS authentication and click OK to access additional settings. 

c. Enable Token-based authentication and select to deliver the token code by FortiToken. 

d. Select the FortiToken added from the FortiToken Mobile dropdown menu. 

e. Set Delivery method to Email and fill in the User Information section. 

f. Go to Authentication $>$ User Management $>$ User Groups to create a group agentlessvpngroup. 

g. Add agentlessvpnuser1 to the group by moving the user from Available users to Selected users. 

5. Install the FortiToken mobile application on your Android or iOS smartphone. 

The FortiAuthenticator sends the FortiToken mobile activation to the user’s email address. 

6. Activate the FortiToken mobile through the FortiToken mobile application by entering the activation code or scanning the QR code. 

# To configure Agentless VPN using the GUI:

1. Configure the interface and firewall address. The port1 interface connects to the internal network. 

a. Go to Network $>$ Interfaces and edit the wan1 interface. 

b. Set IP/Network Mask to 172.20.120.123/255.255.255.0. 

c. Edit port1 interface and set IP/Network Mask to 192.168.1.99/255.255.255.0. 

d. Click OK. 

e. Go to Policy & Objects $>$ Address and create an address for internet subnet 192.168.1.0. 

2. Create a RADIUS user and user group: 

a. On the FortiGate, go to User & Authentication $>$ RADIUS Servers to create a user to connect to the RADIUS server (FortiAuthenticator). 

b. For Name, use FAC-RADIUS. 

c. Enter the IP address of the FortiAuthenticator, and enter the Secret created above. 

d. Click Test Connectivity to ensure you can connect to the RADIUS server. 

e. Select Test User Credentials and enter the credentials for agentlessvpnuser1. The FortiGate can now connect to the FortiAuthenticator as the RADIUS client. 

f. Go to User & Authentication $>$ User Groups and click Create New to map authenticated remote users to a user group on the FortiGate. 

g. For Name, use AgentlessVPNGroup. 

h. In Remote Groups, click Add. 

i. In the Remote Server dropdown list, select FAC-RADIUS. 

j. Leave the Groups field blank. 

3. Configure Agentless VPN portals. 

a. Go to VPN > Agentless VPN Portals, and click Create New. 

b. Enter a name, such as agentless-portal. 

c. Under Predefined Bookmarks, click Create New, and enter the following details: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>Windows Server</td></tr><tr><td>Type</td><td>RDP</td></tr><tr><td>Host</td><td>192.168.1.114</td></tr><tr><td>Port</td><td>3389</td></tr><tr><td>Single Sign-On</td><td>Disable</td></tr><tr><td>Username</td><td>Set the username to log in to Windows Server.</td></tr><tr><td>Password</td><td>Set the password to log in to Windows Server.</td></tr><tr><td>Port</td><td>3389</td></tr></table>

d. Click OK to save the predefined bookmark. 

e. Click OK to save the portal settings. 

f. Create another Agentless VPN portal and name it portal-access-disabled. 

g. Click OK to save the portal settings. 

h. Disable Agentless VPN for the newly created portal (that is, portal-access-disabled) using CLI: 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

4. Configure Agentless VPN settings: 

a. Go to VPN > Agentless VPN Settings. 

b. Set Agentless VPN status to Enable. 

c. Set Listen on Interface(s) to wan1. 

d. Set Listen on Port to 10443. 

e. Choose a certificate for Server Certificate. The default is Fortinet_Factory. 

f. In Authentication/Portal Mapping, select All Other Users/Groups, and click Edit. 

g. Use Portal dropdown to select portal-access-disabled. 

h. Click OK. 

i. In Authentication/Portal Mapping, click Create New. 

i. Set Users/Groups to AgentlessVPNgroup. 

ii. Set Portal to agentless-portal. 

iii. Click OK. 

j. Click Apply to save the Agentless VPN settings. 

5. Configure Agentless VPN firewall policy. 

a. Go to Policy & Objects $>$ Firewall Policy, and click Create New. 

b. Set Name to Agentless VPN firewall policy. 

c. Set Schedule to always and Action to Accept. 

d. Set Incoming interface to Agentless VPN interface (ssl.root). 

e. Choose an Outgoing Interface. This example uses port1. 

f. Set the Source to all and User/group to AgentlessVPNGroup. 

g. In this example, the Destination is the internal, protected subnet 192.168.1.0. 

h. Set Service to ALL. 

i. Enable NAT. 

j. Configure any remaining firewall and security options as desired. 

k. Click OK. 

# To configure Agentless VPN using the CLI:

1. Configure the interface and firewall address: 

```txt
config system interface edit "wan1" set vdom "root" set ip 172.20.120.123 255.255.255.0 next end 
```

2. Configure internal interface and protected subnet, then connect the port1 interface to the internal network: 

```txt
config system interface edit "port1" set vdom "root" set ip 192.168.1.99 255.255.255.0 next end 
```

```txt
config firewalladdress edit"192.168.1.0" set subnet 192.168.1.0 255.255.255.0 next   
end 
```

3. Create a RADIUS user and user group: 

```txt
config user radius edit "FAC-RADIUS" set server "172.20.120.161" set secret <FAC client secret> next end 
```

```txt
config user group edit "sslpnggroup" 
```

```txt
set member "FAC-RADIUS" next end 
```

4. Configure Agentless VPN portal and predefine RDP bookmark for windows server. 

```txt
config vpn ssl web portal  
edit "agentless-portal"  
set web-mode enable  
config bookmark-group  
edit "gui-bookmarks"  
config bookmarks  
edit "Windows Server"  
set aptype rdp  
set host "192.168.1.114"  
set port 3389  
set logon-user "your-windows-server-user-name"  
set logon-password your-windows-server-password  
next  
end  
next  
end 
```

5. Configure another Agentless VPN portal and disable Agentless VPN on it. 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

6. Configure Agentless VPN settings: 

```batch
config vpn ssl settings set banned-cipher SHA1 SHA256 SHA384 set servercert "server_certificate" set port 1443 set source-interface "wan1" set source-address "all" set default-portal "portal-access-disabled" config authentication-rule edit 1 set groups "agentlessvpngroup" set portal "agentless-portal" next end end 
```

7. Configure one Agentless VPN firewall policy to allow remote user to access the internal network: 

```txt
config firewall policy edit1 set name"AgentlessVPNfirewallpolicy" set srcintf"ssl.root" set dstintf"port1" set srcaddr"all" set dstaddr"192.168.1.0" set action accept set schedule"always" set service"ALL" set nat enable set groups"agentlessvpngroup" next end 
```

# To see the results of web portal:

1. From a remote device, use a web browser to log into the Agentless VPN web portal http://172.20.120.123:10443. 

2. Log in using the agentlessvpnuser1 credentials. The FortiAuthenticator pushes a login request notification through the FortiToken Mobile application. 

3. Check your mobile device and select Approve. When the authentication is approved, agentlessvpnuser1 is logged into the Agentless VPN portal. 

# To check the Agentless VPN connection using the GUI:

1. On FortiGate, go to Dashboard $>$ Agentless VPN Monitor to verify the list of Agentless VPN users. If the Agentless VPN Monitor is hidden, click $^ +$ under the Dashboard, search for Agentless VPN Monitor, and add it to the display. 

2. Go to Log & Report $>$ System Events, and use the dropdown to select VPN Events to view VPN logs. 

# To check the Agentless VPN portal login using the CLI:

```txt
get vpn ssl monitor   
Agentless VPN Login Users:   
Index User Auth Type Timeout From HTTP in/out HTTPS in/out   
0 agentlessvpnuser1 1(1) 229 10.1.100.254 0/0 0/0   
Agentless VPN sessions:   
Index User Source IP Duration I/O Bytes Tunnel/Dest IP 
```

# Agentless VPN with RADIUS password renew on FortiAuthenticator

This is a sample configuration of Agentless VPN for RADIUS users with Force Password Change on next logon. In this example, the RADIUS server is a FortiAuthenticator. A user test1 is configured on 

FortiAuthenticator with Force password change on next logon. 

# Sample topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/86b331627a74f79a22471d327bff99394182c8e023b107baab527e4ffd4a100a.jpg)



FortiAuthenticator RADIUS server 172.20.120.161


# Sample configuration

WAN interface is the interface connected to ISP. This example shows static mode. You can also use DHCP or PPPoE mode. The Agentless VPN connection is established over the WAN interface. 

# To configure Agentless VPN using the GUI:

1. Configure the interface and firewall address. The port1 interface connects to the internal network. 

a. Go to Network $>$ Interfaces and edit the wan1 interface. 

b. Set IP/Network Mask to 172.20.120.123/255.255.255.0. 

c. Edit port1 interface and set IP/Network Mask to 192.168.1.99/255.255.255.0. 

d. Click OK. 

e. Go to Policy & Objects $>$ Address and create an address for internet subnet 192.168.1.0. 

2. Create a RADIUS user. 

a. Go to User & Authentication $>$ RADIUS Servers to create a user. 

b. Set Authentication method to MS-CHAP-v2. 

c. Enter the IP/Name and Secret. 

d. Click Create. 

Password renewal only works with the MS-CHAP-v2 authentication method. 

e. To enable the password-renew option, use these CLI commands. 

```txt
config user radius edit "fac" set server "172.20.120.161" set secret <fac radius password> set auth-type ms_chap_v2 set password-renewal enable next end 
```

3. Configure user group. 

a. Go to User & Authentication $>$ User Groups to create a user group. 

b. For the Name, enter fac-group. 

c. In Remote Groups, click Add to add Remote Server you just created. 

4. Configure Agentless VPN portal and predefine RDP bookmark for windows server. 

```batch
config vpn ssl web portal  
edit "agentless-portal"  
set web-mode enable  
config bookmark-group  
edit "gui-bookmarks"  
config bookmarks  
edit "Windows Server"  
set aptype rdp  
set host "192.168.1.114"  
set port 3389  
set logon-user "your-windows-server-user-name"  
set logon-password your-windows-server-password  
next  
end  
next  
end  
next 
```

5. Configure another Agentless VPN portal and disable Agentless VPN on it. 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

6. Configure Agentless VPN settings. 

a. Go to VPN > Agentless VPN Settings. 

b. Set Agentless VPN status to Enable. 

c. Set Listen on Interface(s) to wan1. 

d. Set Listen on Port to 10443. 

e. Choose a certificate for Server Certificate. The default is Fortinet_Factory. 

f. In Authentication/Portal Mapping, select All Other Users/Groups, and click Edit. 

g. Use Portal dropdown to select portal-access-disabled. 

h. Click OK. 

i. In Authentication/Portal Mapping, click Create New. 

i. Set Users/Groups to fac-group. 

ii. Set Portal to agentless-portal. 

iii. Click OK. 

j. Click Apply to save the Agentless VPN settings. 

7. Configure Agentless VPN firewall policy. 

a. Go to Policy & Objects $>$ Firewall Policy, and click Create New. 

b. Set Name to Agentless VPN firewall policy. 

c. Set Schedule to always and Action to Accept. 

d. Set Incoming interface to Agentless VPN interface (ssl.root). 

e. Choose an Outgoing Interface. This example uses port1. 

f. Set the Source to all and User/group to fac-group. 

g. In this example, the Destination is the internal, protected subnet 192.168.1.0. 

h. Set Service to ALL. 

i. Click OK. 

# To configure Agentless VPN using the CLI:

1. Configure the interface and firewall address. 

```txt
config system interface edit "wan1" set vdom "root" set ip 172.20.120.123 255.255.255.0 next end 
```

2. Configure internal interface and protected subnet, then connect the port1 interface to the internal network. 

```txt
config system interface  
edit "port1"  
set vdom "root"  
set ip 192.168.1.99 255.255.255.0  
next  
end 
```

```txt
config firewalladdress edit"192.168.1.0" set subnet 192.168.1.0 255.255.255.0 next   
end 
```

3. Configure the RADIUS server. 

```txt
config user radius edit "fac" set server "172.18.58.107" set secret <fac radius password> set auth-type ms_chap_v2 set password-renewal enable next end 
```

4. Configure user group. 

```txt
config user group edit "fac-group" set member "fac" 
```

```txt
next end 
```

5. Configure Agentless VPN portal and predefine RDP bookmark for windows server. 

```txt
config vpn ssl web portal  
edit "agentless-portal"  
set web-mode enable  
config bookmark-group  
edit "gui-bookmarks"  
config bookmarks  
edit "Windows Server"  
set aptype rdp  
set host "192.168.1.114"  
set port 3389  
set logon-user "your-windows-server-user-name"  
set logon-password your-windows-server-password  
next  
end  
next  
end 
```

6. Configure another Agentless VPN portal and disable Agentless VPN on it. 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

7. Configure Agentless VPN settings. 

```tcl
config vpn ssl settings
set servercert "server_certicate"
set source-interface "wan1"
set source-address "all"
set default-portal "portal-access-disabled"
config authentication-rule
edit 1
set groups "fac-group"
set portal "agentless-portal"
next
end
end 
```

8. Configure one Agentless VPN firewall policy to allow remote users to access the internal network. This policy does not allow traffic initiated from internal network to remote client. 

```txt
config firewall policyedit1 
```

```txt
set name "Agentless VPN firewall policy"  
set srcintf "ssl.root"  
set dstintf "port1"  
set srcaddr "all"  
set dstaddr "192.168.1.0"  
set action accept  
set schedule "always"  
set service "ALL"  
set nat enable  
set groups "fac-group"  
next  
end 
```

# To see the results of web portal:

1. From a remote device, use a web browser to log into the Agentless VPN web portal http://172.20.120.123:10443. 

2. Log in using the test1 credentials. Use a user which is configured on FortiAuthenticator with Force password change on next logon. 

3. Click Login. You are prompted to enter a new password. 

4. On the FortiGate, go to Dashboard $>$ Network and expand the Agentless VPN widget to verify the user’s connection. 

# To check the Agentless VPN connection using the GUI:

1. On FortiGate, go to Dashboard $>$ Agentless VPN Monitor to verify the list of Agentless VPN users. If the Agentless VPN Monitor is hidden, click $^ +$ under the Dashboard, search for Agentless VPN Monitor, and add it to the display. 

2. Go to Log & Report $>$ System Events, and use the dropdown to select VPN Events to view VPN logs. 

# To check the Agentless VPN portal login using the CLI:

```txt
get vpn ssl monitor   
Agentless VPN Login Users:   
Index User Auth Type Timeout From HTTP in/out HTTPS in/out   
0 test1 1(1) 229 10.1.100.254 0/0 0/0   
Agentless VPN sessions:   
Index User Source IP Duration I/O Bytes Tunnel/Dest IP 
```

# Agentless VPN with RADIUS on Windows NPS

This is an example configuration of Agentless VPN that uses Windows Network Policy Server (NPS) as a RADIUS authentication server. 

The NPS must already be configured to accept the FortiGate as a RADIUS client and the choice of authentication method, such as MS-CHAPv2. A shared key must also have been created. 

# Example

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/0f265982672d3c83422dd6fcf2bd1fe18a6740a0564dd89d8b240ce9a8c4fa4e.jpg)


The user is connecting from their PC to the FortiGate's port1 interface. RADIUS authentication occurs between the FortiGate and the Windows NPS, and the Agentless VPN connection is established once the authentication is successful. 

# Configure Agentless VPN with RADIUS on Windows NPS in the GUI

# To configure the internal and external interfaces:

1. Go to Network $>$ Interfaces 

2. Edit the port1 interface and set IP/Network Mask to 192.168.2.5/24. 

3. Edit the port2 interface and set IP/Network Mask to 192.168.20.5/24. 

4. Click OK. 

# To create a firewall address:

1. Go to Policy & Objects $>$ Addresses and select Address. 

2. Click Create new. 

3. Set Name to 192.168.20.0. 

4. Leave Type as Subnet 

5. Set IP/Netmask to 192.168.20.0/24. 

6. Click OK. 

# To add the RADIUS server:

1. Go to User & Authentication $>$ RADIUS Servers and click Create New. 

2. Set Name to rad-server. 

3. Leave Authentication method set to Default. The PAP, MS-CHAPv2, and CHAP methods will be tried in order. 

4. Under Primary Server, set IP/Name to 192.168.20.6 and Secret to the shared secret configured on the RADIUS server. 

5. Click Test Connectivity to test the connection to the server, and ensure that Connection status is Successful. 

6. Optionally, click Test User Credentials to test user credentials. Testing from the GUI is limited to PAP. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/db66aacf5b8421e774b661bc7d04b12897f00bac7992852cedfdac045d269b40.jpg)


# 7. Click OK.

# To configure a user group:

1. Go to User & Authentication $>$ User Groups and click Create New. 

2. Set Name to rad-group. 

3. Under Remote Groups, click Add and add the rad-server. 

4. Click OK. 

# To configure Agentless VPN portals:

1. Configure Agentless VPN portals. 

a. Go to VPN > Agentless VPN Portals, and click Create New. 

b. Enter a name, such as agentless-portal. 

c. Under Predefined Bookmarks, click Create New, and enter the following details: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>Windows Server</td></tr><tr><td>Type</td><td>RDP</td></tr><tr><td>Host</td><td>192.168.1.114</td></tr><tr><td>Port</td><td>3389</td></tr><tr><td>Single Sign-On</td><td>Disable</td></tr><tr><td>Username</td><td>Set the username to log in to Windows Server.</td></tr><tr><td>Password</td><td>Set the password to log in to Windows Server.</td></tr><tr><td>Port</td><td>3389</td></tr></table>

d. Click OK to save the predefined bookmark. 

e. Click OK to save the portal settings. 

f. Create another Agentless VPN portal and name it portal-access-disabled. 

g. Click OK to save the portal settings. 

h. Disable Agentless VPN for the newly created portal (that is, portal-access-disabled) using CLI: 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

# To configure Agentless VPN settings:

1. Go to VPN > Agentless VPN Settings. 

2. Set Agentless VPN to Enable. 

3. Set the Listen on Interface(s) to wan1. 

4. Set Listen on Port to 10443. 

5. Set Server Certificate to the authentication certificate. 

6. In Authentication/Portal Mapping, select All Other Users/Groups, and click Edit. 

7. Use Portal dropdown to select portal-access-disabled. 

8. In Authentication/Portal Mapping, click Create New. 

a. Set Users/Groups to rad-group. 

b. Set Portal to agentless-portal. 

c. Click OK. 

9. Click Apply to save the Agentless VPN settings. 

# To configure an Agentless VPN firewall policy:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Set Name as Agentless VPN firewall policy. 

3. Set Schedule to always and Action to Accept. 

4. Set Incoming Interface to Agentless VPN tunnel interface (ssl.root). 

5. Choose an Outgoing Interface. This example uses port1. 

6. Set Source to all and User/group to rad-group. 

7. In this example, the Destination is the internal, protected subnet 192.168.20.0. 

8. Set Service to ALL. 

9. Click OK. 

# Configure Agentless VPN with RADIUS on Windows NPS in the CLI

# To configure Agentless VPN using the CLI:

1. Configure the internal and external interfaces: 

```tcl
config system interface  
edit "port1"  
set vdom "root"  
set ip 192.168.2.5 255.255.255.0  
set alias internal  
next  
edit "port2" 
```

```txt
set vdom "root" set ip 192.168.20.5 255.255.255.0 set alias external next end 
```

2. Configure the firewall address: 

```txt
config firewalladdress edit"192.168.20.0" set subnet 192.168.20.0 255.255.255.0 next   
end 
```

3. Add the RADIUS server: 

```batch
config user radius edit "rad-server" set server "192.168.20.6" set secret \*\*\*\*\*\*\* next end 
```

4. Create a user group and add the RADIUS server to it:. 

```txt
config user group edit "rad-group" set member "rad-server" next end 
```

5. Configure Agentless VPN portal and predefine RDP bookmark for windows server. 

```txt
config vpn ssl web portal  
edit "agentless-portal"  
set web-mode enable  
config bookmark-group  
edit "gui-bookmarks"  
config bookmarks  
edit "Windows Server"  
set apptype rdp  
set host "192.168.1.114"  
set port 3389  
set logon-user "your-windows-server-user-name"  
set logon-password your-windows-server-password  
next  
end  
next  
end 
```

6. Configure another Agentless VPN portal and disable Agentless VPN on it. 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

7. Configure Agentless VPN settings: 

```tcl
config vpn ssl settings
set servercert "server_certicate"
set source-interface "wan1"
set source-address "all"
set default-portal "portal-access-disabled"
config authentication-rule
edit 1
set groups "rad-group"
set portal "agentless-portal"
next
end
end 
```

8. Configure Agentless VPN firewall policy to allow remote user to access the internal network. . This policy does not allow traffic initiated from internal network to remote client. 

```txt
config firewall policy  
edit1 set name"AgentlessVPNfirewallpolicy" set srcintf"ssl.root" set dstintf"port1" set srcaddr"all" set dstaddr"192.168.1.0" set action accept set schedule"always" set service"ALL" set nat enable set groups“rad-group” next end 
```

# Results

# To check the Agentless VPN connection using the GUI:

1. On FortiGate, go to Dashboard $>$ Agentless VPN Monitor to verify the list of Agentless VPN users. If the Agentless VPN Monitor is hidden, click $^ +$ under the Dashboard, search for Agentless VPN Monitor, and add it to the display. 

2. Go to Log & Report $>$ System Events, and use the dropdown to select VPN Events to view VPN logs. 

# To check Agentless VPN connection using the CLI:

# get vpn ssl monitor 

Agentless VPN Login Users: 

<table><tr><td>Index</td><td>User Group</td><td>Auth Type</td><td>Timeout</td><td>From</td><td>HTTP in/out</td><td>HTTPS in/out</td></tr><tr><td>0</td><td>radkeith</td><td>rad-group</td><td>2(1)</td><td>295</td><td>192.168.2.202</td><td>0/0</td></tr></table>

Agentless VPN sessions: 

<table><tr><td>Index</td><td>User</td><td>Group</td><td>Source IP</td><td>Duration</td><td>I/O Bytes</td><td>Tunnel/Dest IP</td></tr></table>

# Agentless VPN with multiple RADIUS servers

When configuring two or more RADIUS servers, you can configure a Primary and Secondary server within the same RADIUS server configurations for backup purposes. You can also configure multiple RADIUS servers within the same User Group to service the access request at the same time. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/cae05dcc4369262ad715d6ffe752b7f77afc7ce4253eaccd63ed9d571e819e5b.jpg)


A tertiary server can be configured in the CLI. 

# Sample topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/09750358c04937f562c4af51e78bd57d7ad2cf13ad5f0521e95be6bba6e85b62.jpg)


# Sample configurations

l Configure a Primary and Secondary server for backup on page 3157 

l Authenticating to two RADIUS servers concurrently on page 3163 

# Configure a Primary and Secondary server for backup

When you define a Primary and Secondary RADIUS server, the access request will always be sent to the Primary server first. If the request is denied with an Access-Reject, then the user authentication fails. However, if there is no response from the Primary server after another attempt, the access request will be sent to the Secondary server. 

In this example, you will use a Windows NPS server as the Primary server and a FortiAuthenticator as the Secondary server. It is assumed that users are synchronized between the two servers. 

# To configure the internal and external interfaces:

1. Go to Network $>$ Interfaces. 

2. Edit the port1 interface and set IP/Network Mask to 192.168.2.5/24. 

3. Edit the port2 interface and set IP/Network Mask to 192.168.20.5/24. 

4. Click OK. 

# To create a firewall address:

1. Go to Policy & Objects $>$ Addresses and select Address. 

2. Click Create new. 

3. Set Name to 192.168.20.0. 

4. Leave Type as Subnet 

5. Set IP/Netmask to 192.168.20.0/24. 

6. Click OK. 

# To add the RADIUS servers:

1. Go to User & Authentication $>$ RADIUS Servers and click Create New. 

2. Set Name to PrimarySecondary. 

3. Leave Authentication method set to Default. The PAP, MS-CHAPv2, and CHAP methods will be tried in order. 

4. Under Primary Server, set IP/Name to 192.168.20.6 and Secret to the shared secret configured on the RADIUS server. 

5. Click Test Connectivity to test the connection to the server, and ensure that Connection status is Successful. 

6. Under Secondary Server, set IP/Name to 192.168.2.71 and Secret to the shared secret configured on the RADIUS server. 

7. Click Test Connectivity to test the connection to the server, and ensure that Connection status is Successful. 

8. Click OK. 

# To configure the user group:

1. Go to User & Authentication $>$ User Groups and click Create New. 

2. In the Name field, enter PrimarySecondaryGroup. 

3. In the Remote Groups area, click Add, and from the Remote Server dropdown, select PrimarySecondary. 

4. Click OK, and then click OK again. 

# To configure Agentless VPN portal:

1. Go to VPN > Agentless VPN Portals, and click Create New. 

2. Enter a Name, such as agentless-portal. 

3. Under Predefined Bookmarks, click Create New, and enter following details: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>Windows Server</td></tr><tr><td>Type</td><td>RDP</td></tr><tr><td>Host</td><td>192.168.1.114</td></tr><tr><td>Port</td><td>3389</td></tr><tr><td>Single Sign-On</td><td>Disable</td></tr><tr><td>Username</td><td>Set the username to login to Windows Server</td></tr><tr><td>Password</td><td>Set the password to login to Windows Server</td></tr><tr><td>Port</td><td>3389</td></tr><tr><td>Single Sign-On</td><td>Disable</td></tr></table>

4. Click OK to save the predefined bookmark. 

5. Click OK to save the portal settings. 

6. Create another Agentless VPN Portal and name it as portal-access-disabled. 

7. Click OK. 

8. Disable Agentless VPN for the newly created portal (that is, portal-access-disabled) using CLI: 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

# To configure the Agentless VPN settings:

1. Go to VPN > Agentless VPN Settings. 

2. Set Agentless VPN to Enable. 

3. Set the Listen on Interface(s) to wan1. 

4. Set Listen on Port to 10443. 

5. Set Server Certificate to the authentication certificate. 

6. In Authentication/Portal Mapping, select All Other Users/Groups, and click Edit. 

7. Use Portal dropdown to select portal-access-disabled. 

8. In Authentication/Portal Mapping, click Create New. 

a. Set Users/Groups to PrimarySecondaryGroup. 

b. Set Portal to agentless-portal. 

c. Click OK. 

9. Click Apply to save the Agentless VPN settings. 

# To configure Agentless VPN firewall policy:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Set Name as Agentless VPN firewall policy. 

3. Set Schedule to always and Action to Accept. 

4. Set Incoming interface to Agentless VPN interface (ssl.root). 

5. Choose an Outgoing Interface. This example uses port1. 

6. Set the Source to all and User/group to PrimarySecondaryGroup. 

7. In this example, the Destination is the internal, protected subnet 192.168.1.0. 

8. Set Service to ALL. 

9. Click OK. 

# To configure Agentless VPN using the CLI:

1. Configure the internal interface and firewall address: 

```txt
config system interface
edit "port3"
set vdom "root"
set ip 192.168.20.5 255.255.255.0
set alias "internal"
next
< p class="CLI_0">end
< p class="CLI_0">config firewall address
edit "192.168.20.0"
set uuid cc41ecc2-9645-51ea-d481-5c5317f865d0
set subnet 192.168.20.0 255.255.255.0
next
end 
```

2. Configure the RADIUS server: 

```txt
config user radius edit "PrimarySecondary" set server "192.168.20.6" set secret <secret> set secondary-server "192.168.2.71" set secondary-secret <secret> next end 
```

3. Add the RADIUS user to the user group: 

```txt
config user group edit "PrimarySecondaryGroup" set member "PrimarySecondary" next end 
```

4. Configure Agentless VPN portal and predefine RDP bookmark for windows server. 

```txt
config vpn ssl web portal edit "agentless-portal" set web-mode enable config bookmark-group 
```

```txt
edit "gui-bookmarks" config bookmarks edit "Windows Server" set aptype rdp set host "192.168.1.114" set port 3389 set logon-user "your-windows-server-user-name" set logon-password your-windows-server-password next end next end next 
```

5. Configure another Agentless VPN portal and disable Agentless VPN on it. 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

6. Configure Agentless VPN settings: 

```batch
config vpn ssl settings set servercert "server_certificate" set source-interface "wan1" set source-address "all" set default-portal "portal-access-disabled" config authentication-rule edit 1 set groups "PrimarySecondaryGroup" set portal "agentless-portal" next end end 
```

7. Configure one Agentless VPN firewall policy to allow remote users to access the internal network. This policy does not allow traffic initiated from internal network to remote client. 

```txt
config firewall policy edit 1 set name "AgentlessVPNfirewallpolicy" set srcintf"ssl.root" set dstintf"port1" set srcaddr"all" set dstaddr"192.168.1.0" set action accept set schedule"always" set service"ALL" set nat enable 
```

```txt
set groups "PrimarySecondaryGroup" next end 
```

# To verify the connection:

User radkeith is a member of both the NPS server and the FAC server. 

When the Primary server is up, the user successfully connects to Agentless VPN. 

```markdown
# diagnose sniffer packet any 'port 1812' 4 0 1
interfaces=[any]
filters=[port 1812]
2020-05-15 16:26:50.838453 port3 out 192.168.20.5.2374 -> 192.168.20.6.1812: udp 118
2020-05-15 16:26:50.883166 port3 in 192.168.20.6.1812 -> 192.168.20.5.2374: udp 20
2020-05-15 16:26:50.883374 port3 out 192.168.20.5.2374 -> 192.168.20.6.1812: udp 182
2020-05-15 16:26:50.884683 port3 in 192.168.20.6.1812 -> 192.168.20.5.2374: udp 228 
```

The access request is sent to the Primary NPS server 192.168.20.6, and the connection is successful. 

```txt
get vpn ssl monitor   
Agentless VPN Login Users:   
Index User Group Auth Type Timeout From HTTP in/out HTTPS in/out   
0 radkeith PrimarySecondaryGroup 2(1) 285 192.168.2.202 0/0 0/0 Agentless VPN sessions:   
Index User Group Source IP Duration I/O Bytes Tunnel/Dest IP 
```

When the Primary server is down, and the Secondary server is up, the user successfully connects to Agentless VPN again: 

```markdown
# diagnose sniffer packet any 'port 1812' 4 0 1
interfaces=[any]
filters=[port 1812]
2020-05-15 16:31:23.016875 port3 out 192.168.20.5.7989 -> 192.168.20.6.1812: udp 118
2020-05-15 16:31:28.019470 port3 out 192.168.20.5.7989 -> 192.168.20.6.1812: udp 118
2020-05-15 16:31:30.011874 port1 out 192.168.2.5.23848 -> 192.168.2.71.1812: udp 118
2020-05-15 16:31:30.087564 port1 in 192.168.2.71.1812 -> 192.168.2.5.23848: udp 20 
```

Access request is sent to the Primary NPS server 192.168.20.6, but there was no response. RADIUS authentication falls through to the Secondary FortiAuthenticator 192.168.2.71, and the authentication was accepted. The Agentless VPN connection is established. 

```txt
get vpn ssl monitor Agentless VPN Login Users: Index User Group Auth Type Timeout From HTTP in/out HTTPS in/out 0 radkeith PrimarySecondaryGroup 2(1) 287 192.168.2.202 0/0 0/0 Agentless VPN sessions: 
```

Index 

Tunnel/Dest IP 

Group 

Source IP 

Duration 

I/O Bytes 

# Authenticating to two RADIUS servers concurrently

There are times where users are located on separate RADIUS servers. This may be the case when migrating from an old server to a new one for example. In this scenario, a Windows NPS server and a FortiAuthenticator are configured in the same User Group. The access-request is sent to both servers concurrently. If FortiGate receives an access-accept from either server, authentication is successful. 

# To configure the internal and external interfaces:

1. Go to Network $>$ Interfaces. 

2. Edit the port1 interface and set IP/Network Mask to 192.168.2.5/24. 

3. Edit the port2 interface and set IP/Network Mask to 192.168.20.5/24. 

4. Click OK. 

# To create a firewall address:

1. Go to Policy & Objects $>$ Addresses and select Address. 

2. Click Create new. 

3. Set Name to 192.168.20.0. 

4. Leave Type as Subnet 

5. Set IP/Netmask to 192.168.20.0/24. 

6. Click OK. 

# To configure the first RADIUS server:

1. Go to User & Authentication $>$ RADIUS Servers and click Create New. 

2. Set Name to win2k16. 

3. Leave Authentication method set to Default. The PAP, MS-CHAPv2, and CHAP methods will be tried in order. 

4. Under Primary Server, set IP/Name to 192.168.20.6 and Secret to the shared secret configured on the RADIUS server. 

5. Click Test Connectivity to test the connection to the server, and ensure that Connection status is Successful. 

6. Click OK. 

# To configure the second RADIUS server:

1. Go to User & Authentication $>$ RADIUS Servers and click Create New. 

2. Set Name to fac. 

3. Leave Authentication method set to Default. The PAP, MS-CHAPv2, and CHAP methods will be tried in order. 

4. Under Primary Server, set IP/Name to 192.168.2.71 and Secret to the shared secret configured on the RADIUS server. 

5. Click Test Connectivity to test the connection to the server, and ensure that Connection status is Successful. 

6. Click OK. 

# To configure the user group:

1. Go to User & Authentication $>$ User Groups and click Create New. 

2. In the Name field, enter dualPrimaryGroup.. 

3. In the Remote Groups area, click Add, and from the Remote Server dropdown, select fac. 

4. Click Add again. From the Remote Server dropdown select win2k16 and click OK. 

5. Click OK, and then click OK again. 

# To configure Agentless VPN portals:

1. Go to VPN > Agentless VPN Portals, and click Create New. 

2. Enter a Name, such as agentless-portal. 

3. Under Predefined Bookmarks, click Create New, and enter following details: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>Windows Server</td></tr><tr><td>Type</td><td>RDP</td></tr><tr><td>Host</td><td>192.168.1.114</td></tr><tr><td>Port</td><td>3389</td></tr><tr><td>Single Sign-On</td><td>Disable</td></tr><tr><td>Username</td><td>Set the username to login to Windows Server</td></tr><tr><td>Password</td><td>Set the password to login to Windows Server</td></tr><tr><td>Port</td><td>3389</td></tr><tr><td>Single Sign-On</td><td>Disable</td></tr></table>

4. Click OK to save the predefined bookmark. 

5. Click OK to save the portal settings. 

6. Create another Agentless VPN Portal and name it as portal-access-disabled. 

7. Click OK. 

8. Disable Agentless VPN for the newly created portal (that is, portal-access-disabled) using CLI: 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

# To configure the Agentless VPN settings:

1. Go to VPN > Agentless VPN Settings. 

2. Set Agentless VPN to Enable. 

3. Set the Listen on Interface(s) to wan1. 

4. Set Listen on Port to 10443. 

5. Set Server Certificate to the authentication certificate. 

6. In Authentication/Portal Mapping, select All Other Users/Groups, and click Edit. 

7. Use Portal dropdown to select portal-access-disabled. 

8. In Authentication/Portal Mapping, click Create New. 

a. Set Users/Groups to dualPrimaryGroup. 

b. Set Portal to agentless-portal. 

c. Click OK. 

9. Click Apply to save the Agentless VPN settings. 

# To configure Agentless VPN firewall policy:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Set Name as Agentless VPN firewall policy. 

3. Set Schedule to always and Action to Accept. 

4. Set Incoming Interface to Agentless VPN tunnel interface(ssl.root). 

5. Choose an Outgoing Interface. This example uses port1. 

6. Set Source to all and User/group to dualPrimaryGroup. 

7. In this example, the Destination is the internal, protected subnet 192.168.10.0. 

8. Set Service to ALL. 

9. Click OK. 

# To configure Agentless VPN using the CLI:

1. Configure the internal interface and firewall address: 

```txt
config system interface  
edit "port2"  
set vdom "root"  
set ip 192.168.20.5 255.255.255.0  
set alias "internal"  
next  
end  
config firewall address  
edit "192.168.20.0"  
set uuid cc41ecc2-9645-51ea-d481-5c5317f865d0  
set subnet 192.168.20.0 255.255.255.0  
next  
end 
```

2. Configure the RADIUS server: 

```txt
config user radius  
edit "win2k16"  
set server "192.168.20.6"  
set secret <secret>  
next  
edit "fac"  
set server "192.168.2.71"  
set secret <secret>  
next  
end 
```

3. Add the RADIUS user to the user group: 

```txt
config user group edit "dualPrimaryGroup" set member "win2k16" "fac" next end 
```

4. Configure Agentless VPN portal and predefine RDP bookmark for windows server. 

```batch
config vpn ssl web portal  
edit "agentless-portal"  
set web-mode enable  
config bookmark-group  
edit "gui-bookmarks"  
config bookmarks  
edit "Windows Server"  
set aptype rdp  
set host "192.168.1.114"  
set port 3389  
set logon-user "your-windows-server-user-name"  
set logon-password your-windows-server-password  
next  
end  
next  
end  
next 
```

5. Configure another Agentless VPN portal and disable Agentless VPN on it. 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

6. Configure Agentless VPN settings: 

```txt
config vpn ssl settings set servercert "server_certificate" 
```

```tcl
set source-interface "wan1"  
set source-address "all"  
set default-portal "portal-access-disabled"  
config authentication-rule  
edit 1  
    set groups "dualPrimaryGroup"  
    set portal "agentless-portal"  
    next  
end  
end 
```

7. Configure one Agentless VPN firewall policy to allow remote users to access the internal network. This policy does not allow traffic initiated from internal network to remote client. 

config firewall policy  
edit1 set name"AgentlessVPNfirewallpolicy" set srcinf $\mathbf{\bar{S}}$ ssl.root" set dstinf "port1" set srcaddr "all" set dstaddr "192.168.1.0" set action accept set schedule"always" set service"ALL" set nat enable set groups"dualPrimaryGroup" next end 

# To verify the connection:

User fackeith is a member of the FortiAuthenticator server only. 

User radkeith is a member of both the NPS server and the FortiAuthenticator server, but has different passwords on each server. 

# Case 1: Connect to the Agentless VPN web portal using a web browser and authentication with user FacAdmin:

```txt
# diagnose sniffer packet any 'port 1812' 4 0 1  
interfaces=[any]  
filters=[port 1812]  
2020-05-15 17:21:31.217985 port3 out 192.168.20.5.11490 -> 192.168.20.6.1812: udp 118  
2020-05-15 17:21:31.218091 port1 out 192.168.2.5.11490 -> 192.168.2.71.1812: udp 118  
2020-05-15 17:21:31.219314 port3 in 192.168.20.6.1812 -> 192.168.20.5.11490: udp 20 --  
access-reject  
2020-05-15 17:21:31.219519 port3 out 192.168.20.5.11490 -> 192.168.20.6.1812: udp 182  
2020-05-15 17:21:31.220219 port3 in 192.168.20.6.1812 -> 192.168.20.5.11490: udp 42  
2020-05-15 17:21:31.220325 port3 out 192.168.20.5.11490 -> 192.168.20.6.1812: udp 119  
2020-05-15 17:21:31.220801 port3 in 192.168.20.6.1812 -> 192.168.20.5.11490: udp 20 
```

```txt
2020-05-15 17:21:31.236009 port1 in 192.168.2.71.1812 -> 192.168.2.5.11490: udp 20 --access-accept 
```

Access is denied by the NPS server because the user does not exist. However, access is accepted by FortiAuthenticator. The end result is the authentication is successful. 

```txt
get vpn ssl monitor   
Agentless VPN Login Users:   
Index User Group Auth Type Timeout From HTTP in/out   
HTTPS in/out   
0 fackeith dualPrimaryGroup 2(1) 292 192.168.2.202 0/0   
0/0   
Agentless VPN sessions:   
Index User Group Source IP Duration I/O Bytes Tunnel/Dest IP 
```

# Case 2: Connect to the Agentless VPN web portal using a web browser and authenticate with user radkeith:

```txt
# diagnose sniffer packet any 'port 1812' 4 0 l
interfaces=[any]
filters=[port 1812]
2020-05-15 17:26:07.335791 port1 out 192.168.2.5.17988 -> 192.168.2.71.1812: udp 118
2020-05-15 17:26:07.335911 port3 out 192.168.20.5.17988 -> 192.168.20.6.1812: udp 118
2020-05-15 17:26:07.337659 port3 in 192.168.20.6.1812 -> 192.168.20.5.17988: udp 20 --access-
accept
2020-05-15 17:26:07.337914 port3 out 192.168.20.5.17988 -> 192.168.20.6.1812: udp 182
2020-05-15 17:26:07.339451 port3 in 192.168.20.6.1812 -> 192.168.20.5.17988: udp 228
2020-05-15 17:26:08.352597 port1 in 192.168.2.71.1812 -> 192.168.2.5.17988: udp 20 --access-
reject 
```

There is a password mismatch for this user on the Secondary RADIUS server. However, even though the authentication was rejected by FortiAuthenticator, it was accepted by Windows NPS. Therefore, the end result is authentication successful. 

```txt
get vpn ssl monitor   
Agentless VPN Login Users:   
Index User Group Auth Type Timeout From HTTP in/out   
HTTPS in/out   
0 radkeith dualPrimaryGroup 2(1) 290 192.168.2.202 0/0   
0/0   
Agentless VPN sessions:   
Index User Group Source IP Duration I/O Bytes Tunnel/Dest IP 
```

# Agentless VPN with local user password policy

This is a sample configuration of Agentless VPN for users with passwords that expire after two days. Users are warned after one day about the password expiring. The password policy can be applied to any local 

user password. The password policy cannot be applied to a user group or a local remote user such as LDAP/RADIUS/TACACS+. 

In FortiOS 6.2, users are warned after one day about the password expiring and have one day to renew it. If the password expires, the user cannot renew the password and must contact the administrator for assistance. 

In FortiOS 6.0/5.6, users are warned after one day about the password expiring and have to renew it. If the password expires, the user can still renew the password. 

# Sample topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/4536066bdb9ea253b8962db376ee45b4fa55dbdb27e2dfb5ea6e305d6531b3e1.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/105553db227a812f0290ddd46f71c7399637410647e5afde6e25933ac5a23f3b.jpg)


# Sample configuration

WAN interface is the interface connected to ISP. This example shows static mode. You can also use DHCP or PPPoE mode. The Agentless VPN connection is established over the WAN interface. 

# To configure Agentless VPN using the GUI:

1. Configure the interface and firewall address. The port1 interface connects to the internal network. 

a. Go to Network $>$ Interfaces and edit the wan1 interface. 

b. Set IP/Network Mask to 172.20.120.123/255.255.255.0. 

c. Edit port1 interface and set IP/Network Mask to 192.168.1.99/255.255.255.0. 

d. Click OK. 

e. Go to Policy & Objects $>$ Address and create an address for internet subnet 192.168.1.0. 

2. Configure user and user group. 

a. Go to User & Authentication $>$ User Definition to create a local user named agentlessvpnuser1. 

b. Go to User & Authentication $>$ User Groups to create a user group named agentlessvpngroup, and add that local user to it. 

3. Configure and assign the password policy using the CLI. 

a. Configure a password policy that includes an expiry date and warning time. The default start time for the password is the time the user was created. 

```txt
config user password-policy edit "pwpolicy1" set expire-days 2 set warn-days 1 next end 
```

b. Assign the password policy to the user you just created. 

```txt
config user local  
edit "agentlessvpnuser1"  
set type password  
set passwd-policy "pwpolicy1"  
next  
end 
```

4. Configure Agentless VPN portals. 

a. Go to VPN > Agentless VPN Portals, and click Create New. 

b. Enter a name, such as agentless-portal. 

c. Under Predefined Bookmarks, click Create New, and enter the following details: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>Windows Server</td></tr><tr><td>Type</td><td>RDP</td></tr><tr><td>Host</td><td>192.168.1.114</td></tr><tr><td>Port</td><td>3389</td></tr><tr><td>Single Sign-On</td><td>Disable</td></tr><tr><td>Username</td><td>Set the username to log in to Windows Server.</td></tr><tr><td>Password</td><td>Set the password to log in to Windows Server.</td></tr><tr><td>Port</td><td>3389</td></tr></table>

d. Click OK to save the predefined bookmark. 

e. Click OK to save the portal settings. 

f. Create another Agentless VPN portal and name it portal-access-disabled. 

g. Click OK to save the portal settings. 

h. Disable Agentless VPN for the newly created portal (that is, portal-access-disabled) using CLI: 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

5. Configure Agentless VPN settings. 

a. Set Agentless VPN to Enable. 

b. Set the Listen on Interface(s) to wan1. 

c. Set Listen on Port to 10443. 

d. Choose a certificate for Server Certificate. The default is Fortinet_Factory. 

e. In Authentication/Portal Mapping, select All Other Users/Groups, and click Edit. 

f. Use Portal dropdown to select portal-access-disabled. 

g. Click OK. 

h. In Authentication/Portal Mapping, click Create New. 

nfigure Agentless VPN firewall policy. 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

b. Set Name as Agentless VPN firewall policy. 

c. Set Schedule to always and Action to Accept. 

d. Set Incoming Interface to Agentless VPN tunnel interface(ssl.root). 

e. Choose an Outgoing Interface. This example uses port1. 

f. Set Source to all and User/group to agentlessvpngroup. 

g. In this example, the Destination is the internal, protected subnet 192.168.10.0. 

h. Set Service to ALL. 

i. Click OK. 

# To configure Agentless VPN using the CLI:

1. Configure the interface and firewall address. 

```txt
config system interface edit "wan1" set vdom "root" set ip 172.20.120.123 255.255.255.0 next end 
```

2. Configure internal interface and protected subnet, then connect the port1 interface to the internal network. 

```txt
config system interface  
edit "port1"  
set vdom "root"  
set ip 192.168.1.99 255.255.255.0  
next  
end 
```

```txt
config firewalladdress edit"192.168.1.0" set subnet 192.168.1.0 255.255.255.0 next   
end 
```

3. Configure user and user group. 

```ruby
config user local
edit "agentlessvpnuser1"
set type password
setpasswd your-password
next
end
config user group
edit "agentlessvpngroup"
set member "agentlessvpnuser1"
next
end 
```

4. Configure and assign the password policy. 

a. Configure a password policy that includes an expiry date and warning time. The default start time for the password is the time the user was created. 

```txt
config user password-policy edit "pwpolicy1" set expire-days 2 set warn-days 1 next end 
```

b. Assign the password policy to the user you just created. 

```txt
config user local  
edit "sslvpnuser1"  
set type password  
setpasswd-policy "pwpolicy1"  
next  
end 
```

5. Configure Agentless VPN portal and predefine RDP bookmark for windows server. 

```txt
config vpn ssl web portal  
edit "agentless-portal"  
set web-mode enable  
config bookmark-group  
edit "gui-bookmarks"  
config bookmarks  
edit "Windows Server"  
set apotypical rdp  
set host "192.168.1.114"  
set port 3389  
set logon-user "your-windows-server-user-name"  
set logon-password your-windows-server-password  
next  
end  
next  
end 
```

```txt
next end 
```

6. Configure another Agentless VPN portal and disable Agentless VPN on it. 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

7. Apply the user group to the Agentless VPN portal. 

```tcl
config vpn ssl settings
set servercert "Fortinet_Factory"
set source-interface "wan1"
set source-address "all"
set default-portal "portal-access-disabled"
config authentication-rule
edit 1
    set groups "agentlessvppngroup"
    set portal "agentless-portal"
    next
end
end 
```

8. Configure one Agentless VPN firewall policy to allow remote user to access the internal network. This policy does not allow traffic initiated from internal network to remote client. 

```txt
config firewall policy edit 1 set name "AgentlessVPNfirewallpolicy" set srcintf"ssl.root" set dstintf"port1" set action accept set srcaddr"all" set dstaddr"192.168.1.0" set schedule"always" set service"ALL" set nat enable set groups"LDAP-USERGRP" next end 
```

# To see the results of web portal:

1. From a remote device, use a web browser to log into the Agentless VPN web portal http://172.20.120.123:10443. 

2. Log in using the agentlessvpnuser1 credentials. 

When the warning time is reached, the user is prompted to enter a new password. 

In FortiOS 6.2, when the password expires, the user cannot renew the password and must contact the administrator. 

In FortiOS 6.0/5.6, when the password expires, the user can still renew the password. 

# To check the Agentless VPN connection using the GUI:

1. On FortiGate, go to Dashboard $>$ Agentless VPN Monitor to verify the list of Agentless VPN users. If the Agentless VPN Monitor is hidden, click $^ +$ under the Dashboard, search for Agentless VPN Monitor, and add it to the display. 

2. Go to Log & Report $>$ System Events, and use the dropdown to select VPN Events to view VPN logs. 

# To check that login failed due to password expired on GUI:

1. Go to Log & Report $>$ System Events and select the VPN Events card to see the Agentless VPN alert labeled ssl-login-fail. 

2. Click Details to see the log details about the Reasonsslvpn_login_password_expired. 

# To check the Agentless web portal login using the CLI:

```txt
get vpn ssl monitor   
Agentless VPN Login Users:   
Index User Auth Type Timeout From HTTP in/out HTTPS in/out 0 agentlessvpnuser1 1(1) 229 10.1.100.254 0/0 0/0   
Agentless VPN sessions:   
Index User Source IP Duration I/O Bytes Tunnel/Dest IP 
```

# To check the FortiOS login password expired event log:

```shell
FG201E4Q17901354 # execute log filter category event  
FG201E4Q17901354 # execute log filter field subtype vpn  
FG201E4Q17901354 # execute log filter field action ssl-login-fail  
FG201E4Q17901354 # execute log display  
1: date=2019-02-15 time=10:57:56 logid="0101039426" type="event" subtype="vpn" level="alert"  
vd="root" eventtime=1550257076 logdesc="SSL VPN login fail" action="ssl-login-fail"  
tunneltype="ssl-web" tunnelid=0 remip=10.1.100.254 user="u1" group="g1" dst_host="N/A"  
reason="sslvpn_login_password_expired" msg="SSL user failed to logged in" 
```

# Agentless VPN multi-realm

This sample shows how to create a multi-realm Agentless VPN that provides different portals for different user groups. 

# Sample topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/1c7f1dbcf142ff3fe7148ae3d06fc3ba581625052b6daeb5144e28edb2c2cb30.jpg)


# Sample configuration

WAN interface is the interface connected to ISP. This example shows static mode. You can also use DHCP or PPPoE mode. The Agentless VPN connection is established over the WAN interface. 

# To configure Agentless VPN using the GUI:

1. Configure the interface and firewall address. The port1 interface connects to the internal network. 

a. Go to Network $>$ Interfaces and edit the wan1 interface. 

b. Set IP/Network Mask to 172.20.120.123/255.255.255.0. 

c. Edit port1 interface and set IP/Network Mask to 192.168.1.99/255.255.255.0. 

d. Click OK. 

e. Go to Policy & Objects $>$ Address and create an address for internet QA_subnet with subnet 192.168.1.0/24 and HR_subnet with subnet 10.1.100.0/24. 

2. Configure user and user group. 

a. Go to User & Authentication $>$ User Definition to create local users qa-user1 and hr-user1. 

b. Go to User & Authentication $>$ User Groups to create separate user groups for web-only and fullaccess portals: 

l QA_group with member qa-user1. 

l HR_group with the member hr-user1. 

3. Configure Agentless VPN portal. 

a. Go to VPN > Agentless VPN Portals to create portal qa-tunnel, and complete other configurations, such as Bookmarks, as required. 

b. Create another portal named hr-web with its own bookmark configuration. 

c. Create another portal named portal-access-disabled, and disable Agentless VPN on it using CLI: 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

4. Configure Agentless VPN realms. 

a. Go to System $>$ Feature Visibility to enable Agentless VPN Realms. 

b. Go to VPN > Agentless VPN Realms to create realms for qa and hr. 

c. (Optional) To access each realm with FQDN instead of the default URLs https://172.20.120.123:10443/hr and https://172.20.120.123:10443/qa, you can configure a virtualhost for the realm in the CLI. 

```txt
config vpn ssl web realm  
edit hr  
set virtual-host hr.mydomain.com  
next  
edit qa  
set virtual-host qa.mydomain.com  
next  
end 
```

Where mydomain.com is the name of your domain. Ensure FQDN resolves to the FortiGate wan1 interface and that your certificate is a wildcard certificate. 

5. Configure Agentless VPN settings. 

a. Go to VPN > Agentless VPN Settings. 

b. Enable Agentless VPN status. 

c. For Listen on Interface(s), select wan1. 

d. Set Listen on Port to 10443. 

e. Choose a certificate for Server Certificate. The default is Fortinet_Factory. 

f. In Authentication/Portal Mapping All Other Users/Groups, set the Portal to portal-access-disabled. 

g. Create new Authentication/Portal Mapping for group QA_group mapping portal qa-tunnel. 

h. Specify the realm qa. 

i. Add another entry for group HR_group mapping portal hr-web. 

j. Specify the realm hr. 

6. Configure Agentless VPN firewall policy. 

a. Go to Policy & Objects $>$ Firewall Policy. 

b. Create a firewall policy for QA access. 

c. Fill in the firewall policy name. In this example, QA agentlessvpn access. 

d. Incoming interface must be Agentless VPN tunnel interface (ssl.root). 

e. Choose an Outgoing Interface. In this example, port1. 

f. Set the Source to all and User/group to QA_group. 

g. In this example, the Destination is the internal protected subnet QA_subnet. 

h. Set Schedule to always, Service to ALL, and Action to Accept. 

i. Click OK. 

j. Create a firewall policy for HR access. 

k. Fill in the firewall policy name. In this example, HR agentlessvpn access. 

l. Incoming interface must be Agentless VPN tunnel interface (ssl.root). 

m. Choose an Outgoing Interface. In this example, port1. 

n. Set the Source to all and User/group to HR_group. 

o. In this example, the Destination is the internal protected subnet HR_subnet. 

p. Set Schedule to always, Service to ALL, and Action to Accept. 

q. Click OK. 

# To configure Agentless VPN using the CLI:

1. Configure the interface and firewall address. 

```txt
config system interface edit "wan1" set vdom "root" set ip 172.20.120.123 255.255.255.0 next end 
```

2. Configure internal interface and protected subnet, then connect the port1 interface to the internal network. 

```txt
config system interface  
edit "port1"  
set vdom "root"  
set ip 192.168.1.99 255.255.255.0  
next  
end 
```

```txt
config firewalladdress edit"QA_subnet" set subnet 192.168.1.0 255.255.255.0 next edit"HR_subnet" set subnet 10.1.100.0 255.255.255.0 next end 
```

3. Configure user and user group. 

```txt
config user local  
edit "qa_user1"  
set type password  
setpasswd your-password  
next  
end  
config user group  
edit "QA_group"  
set member "qa_user1"  
next  
end 
```

```txt
config user local  
edit "hr_user1"  
set type password  
setpasswd your-password  
next  
end  
config user group  
edit "HR_group" 
```

```txt
set member "hr_user1" next end 
```

4. Configure Agentless VPN web portal each for HR and QA. Create another portal with Agentless VPN disabled. 

```batch
config vpn ssl web portal  
edit "portal-access-disabled"  
set web-mode disable  
next  
edit "qa-portal"  
set web-mode enable  
config bookmark-group  
edit "gui-bookmarks"  
config bookmarks  
...  
next  
end  
next  
edit "hr-portal"  
set web-mode enable  
config bookmark-group  
edit "gui-bookmarks"  
config bookmarks  
...  
next  
end  
next 
```

5. Configure Agentless VPN realms. 

```txt
config vpn ssl web realm  
edit hr  
set virtual-host hr.mydomain.com  
next  
edit qa  
set virtual-host qa.mydomain.com  
next  
end 
```

The set virtual-host setting is optional. For example: 

```txt
config vpn ssl web realm  
edit hr  
next  
edit qa  
next  
end 
```

6. Configure Agentless VPN settings. 

```tcl
config vpn ssl settings
set banned-cipher SHA1 SHA256 SHA384
set servercert "Fortinet_Factory"
set login-attempt-limit 0
set port 10443
set source-interface "port1"
set source-address "all"
set default-portal "portal-access-disabled"
config authentication-rule
edit 1
    set groups "HR_group"
    set portal "hr-portal"
    set realm "hr"
    next
edit 2
    set groups "QA_group"
    set portal "qa-portal"
    set realm "qa"
    next
end
end 
```

7. Configure two Agentless VPN firewall policies to allow remote QA user to access internal QA bookmark network and HR user to access HR bookmark network. 

```tcl
config firewall policy  
edit 1  
set name"QA sslvnpn access"  
set srcintf"ssl.root"  
set dstintf"port1"  
set srcaddr"all"  
set dstaddr"QA_subnet"  
set action accept  
set schedule"always"  
set service"ALL"  
set groups"QA_group"  
next  
edit 2  
set name"HR sslvpn access"  
set srcintf"ssl.root"  
set dstintf"port1"  
set srcaddr"All"  
set dstaddr"HR_subnet"  
set action accept  
set schedule"always"  
set service"ALL"  
set groups"HR_group"  
next  
end 
```

# To see the results for HR and QA users:

1. In a web browser, log in to the portal https://172.20.120.123:10443/hr and https://172.20.120.123:10443/qa using the credentials you've set up. 

2. Alternatively, if a virtual-host is specified, use the FQDN defined for the realm (hr.mydomain.com or qa.mydomain.com). 

# To check the Agentless VPN connection using the GUI:

1. On FortiGate, go to Dashboard $>$ Agentless VPN Monitor to verify the list of Agentless VPN users. If the Agentless VPN Monitor is hidden, click $^ +$ under the Dashboard, search for Agentless VPN Monitor, and add it to the display. 

2. Go to Log & Report $>$ System Events, and use the dropdown to select VPN Events to view VPN logs. 

# NAS-IP support per Agentless VPN realm

For RADIUS authentication and authorization, the RADIUS client (the FortiGate) passes the username, password, and NAS-IP to the RADIUS server in its access request. The RADIUS server authenticates and authorizes based on this information. Each RADIUS server can be configured with multiple NAS-IPs for authenticating different groups and NAS clients. 

On the FortiGate, configuring the NAS-IP in the realm settings overrides the RADIUS server setting, allowing multiple NAS-IPs to be mapped to the same RADIUS server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/e388dda7cd1f4ef17943fd3c0ba92027af0d580a62613bdc118051556dfb5ecb.jpg)


In this example, the user wants to present one FortiGate VDOM with different NAS-IPs to a single RADIUS server based on specific rules. 

# To configure Agentless VPN to use NAS-IP in the realm settings:

1. Configure a RADIUS user and add it to a group: 

```tcl
config user radius  
edit "fac150"  
set server "172.16.200.150"  
set secret ***  
set nas-ip 172.16.200.2  
config accounting-server  
edit 1  
set status enable  
set server "172.16.200.150"  
set secret ***  
next  
end  
next 
```

```txt
end   
config user group edit "radgrp" set member "fac150" next   
end 
```

2. Configure a realm for the user with a different NAS-IP: 

```txt
config vpn ssl web realm  
edit "realm1"  
set login-page "......"  
set radius-server "fac150"  
set nas-ip 10.1.100.2  
next  
end 
```

3. Configure Agentless VPN with an authentication rule that includes the user group and the realm: 

```tcl
config vpn ssl settings
...
config authentication-rule
edit 1
    set groupd "radgrp"
    set portal "testportal1"
    set realm "realm1"
    next
end
end 
```

4. Create a firewall policy: 

```txt
config firewall policy  
edit 1  
set name"sslvpn1"  
...  
set srcintf"ssl.vdom1"  
set groups"radgrp"  
next  
end 
```

Because the RADIUS server and NAS-IP are specified in realm1, its NAS-IP is used for authentication. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/ca678b2a0f1545a0aef05cf2eae09ac3d5722d7f9c5383d0f5ffabd76e6036b9.jpg)


# Agentless VPN with Okta as SAML IdP

In this configuration, the FortiGate acts as a SAML service provider (SP) requesting authentication from Okta, which acts as a SAML identity provider (IdP). The following shows the topology in this configuration: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/ec8c67f0875e9e097799aaf56afa23993236fd1186fbb3c5822922634cec776f.jpg)


The authentication process is as follows in this deployment: 

1. The user initiates an Agentless VPN request to the FortiGate using its web browser. 

2. The FortiGate sends the browser POST redirect to web browser. 

3. User's web browser redirects the SAML authentication request to Okta. 

4. The user authenticates with Okta using their credentials. 

5. Okta sends a SAML assertion that contains the user and group authentication in a POST redirect to the Agentless VPN login page. 

6. User's browser sends the redirected Okta request that contains the SAML assertion to the FortiGate. 

7. The FortiGate consumes the assertion and provides the user with access to resources based on the defined firewall security policy. 

The example assumes that you already have an Okta account. This example uses users locally defined within the Okta directory and does not include LDAP mapping. The instructions describe the steps that you take if using the free Okta developer edition. 

The following certificates are used: 

<table><tr><td>Certificate</td><td>Description</td></tr><tr><td>SP certificate</td><td>This is the certificate used to sign the SAML messages originating from the SP to the IdP. This is configured on the FortiGate by the following CLI setting: config user samledit &lt;profile&gt;set cert &lt;local certificate&gt;nextend The certificate will be used by the SAML IdP (Okta) to verify the SP connection, so the certificate must be uploaded into Okta.</td></tr><tr><td>IdP certificate</td><td>This is the certificate used to sign the SAML response originating from the IdP. This must be trusted by the SP in order to verify the identity of the messages from the IdP.In this example, the certificate is provided by Okta. To upload this remote certificate into the FortiGate, follow the instructions in Remote certificate on page 3871.To use the certificate in your SAML SSO settings: config user samledit &lt;profile&gt;set idp-cert &lt;Okta certificate&gt;nextend</td></tr><tr><td>Agentless VPN server certificate</td><td>This certificate identifies the Agentless VPN portal when a remote client connects to the FortiGate using its browser.This is configured in the CLI as follows: config vpn ssl settingsset servercert &lt;server certificate&gt;end When this is not specified, then the Fortinet factory self-signed certificate is used.</td></tr></table>

# To configure Okta for Agentless VPN with FortiOS:

1. Log in to the Okta portal as the registered admin user. 

2. Add the FortiGate application: 

a. Go to Applications. 

b. Click Applications, then click Create App Integration. 

c. Click SAML 2.0, then Next. 

d. Configure SAML settings: 

i. Proceed through the application creation wizard. In the Single sign on URL field, enter https://<FortiGate IP address>:<port>/remote/saml/login/. In this example, it is https://10.0.3.254:10443/remote/saml/login/. 

ii. Enable Use this for Recipient URL and Destination URL. 

iii. In the Audience URI (SP Entity ID) field, enter the https://<FortiGate IP address>:<port>/remote/saml/metadata/. In this example, it is https://10.0.3.254:10443/remote/saml/metadata/. 

iv. Click Download Okta Certificate to download the Okta certificate to your machine. You will provide this certificate to the FortiGate. 

v. Click Show Advanced Settings. From the Response dropdown list, select Signed. 

vi. From the Assertion Signature dropdown list, select Signed. 

vii. In the Single Logout URL field, enter https://<FortiGate IP address>:<port>/remote/saml/logout/. In this example, it is https://10.0.3.254:10443/remote/saml/logout/. 

viii. In the SP Issuer field, enter https://<FortiGate IP address>:<port>/remote/saml/metadata/. In this example, it is https://10.0.3.254:10443/remote/saml/metadata/. 

ix. In the Signature Certificate field, first download the Fortinet_Factory certificate by logging into FortiOS, going to System $>$ Local Certificate, then browsing to and uploading the FortiGate certificate. Okta uses this to authenticate the SAML SP. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/62727e891907b80dfcd7e72d11c4a6229f394664065515d8a508c351d15043ca.jpg)


e. Under ATTRIBUTE STATEMENTS and GROUP ATTRIBUTE STATEMENTS, define attribute mappings for Okta to use in SAML assertion. In this example, the following is entered as a attribute statement and a group attribute statement, respectively: 

l username, with value user.login 

l group, with Matches regex filter 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/ac3e62d8c74f1ec9658789a48b7e5df6c550c859bba602c33adbb34b3415d7a1.jpg)


f. On the Feedback step, select I'm an Okta customer adding an internal app. 

g. Select This is an internal app that we have created. 

h. Click Finish. 

3. Go to Directory $>$ People. 

4. Click Add Person. 

5. Enter the person's details as desired. Click Save. 

# AddPerson

Last name 

Username 

Primary email 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/05c4358bb4be6a2cec2eb9d1086ff58f8d1742bd232907154fa72547ba661bf3.jpg)


6. Add a group: 

a. Go to Directory $>$ Groups. 

b. Click Add Group. 

c. Enter the desired name, then click Add Group. In this example, the name is corporate-saml. 

d. Select the newly added group, then click Assign People. 

e. Add the person that you created as a member of the new group. Click Save. 

7. Assign the group to the FortiGate application: 

a. Go to Applications $>$ FortiGate application $>$ Assignments. 

b. From the Assign dropdown list, select Assign to Groups. 

c. Assign the group that you created to the FortiGate application. 

8. To view the SAML setup instructions, do the following: 

a. Click the newly created application's name. 

b. Click Sign On. 

c. Go to View SAML Setup Instructions. Note down the Identity Provider Single Sign-On URL, Identity Provider Single Logout URL, and Identity Provider Issuer values. 

9. Download the Okta certificate and upload it to FortiOS: 

a. From View SAML Setup Instructions, download the certificate. 

b. In FortiOS, go to System $>$ Certificates. 

c. From the Create/Import dropdown list, select Remote Certificate. 

d. Click Upload and upload the downloaded Okta certificate. 

# To configure the FortiGate:

1. Configure the FortiGate SP to be a SAML user: 

```txt
config user saml  
edit "okta-idp"  
set cert "Fortinet_Factory"  
set entity-id "https://10.0.3.254:10443/remote/saml/metadata/"  
set single-sign-on-uri "https://10.0.3.254:10443/remote/saml/login"  
set single-login-uri "https://10.0.3.254:10443/remote/saml/login"  
set idp-entity-id "http://www.okta.com/exk103foxaa8gk5qy4x7"  
set idp-single-sign-on-uri "https://fortinet01.okta.com/app/fortinetorg878484_fortigate_1/exk103foxaa8gk5qy4x7/sso/saml"  
set idp-single-login-uri "https://fortinet01.okta.com/app/fortinetorg878484_fortigate_1/exk103foxaa8gk5qy4x7/slo/saml"  
set idp-cert "Okta-IDP_Certificate"  
set user-name "username"  
set group-name "group"  
next  
end 
```

2. Configure user group assertion on Okta as part of the SAML assertion attributes. It is important that the group attribute value received is locally matched with the group-name value: 

```txt
config user group edit "corporate-saml" set member "okta-idp" config match edit 1 set server-name "okta-idp" set group-name "corporate-saml" next end next end 
```

3. Go to VPN > Agentless VPN Settings. Configure VPN settings as desired. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/64bf7ba881b9819c5ac28941b3b4b33440f18761adb20b9d544118420e769da6.jpg)


4. Configure a local or RADIUS user as a backup. This setting also provides a login web user with a choice of local or SSO login. 

5. Go to Policy and Objects $>$ Firewall Policies. Configure a policy as desired. 

6. Increase the global authentication timeout period to allow users to fill in their credentials in time. The default timeout is five seconds: 

```txt
config system global set remoteauthtimeout 60 end 
```

# To test the configuration:

1. Install the SAML-tracer plugin to Firefox browser. 

2. In Firefox, go to the FortiOS Agentless VPN login page. In this example, this is https://10.0.3.254:10443. 

3. Open the SAML tracer. 

4. The browser redirects to the Okta SAML login page. Enter the Okta credentials, then click Sign in. 

5. Upon successful authentication, the browser redirects to the authenticated Agentless VPN page. If authentication does not succeed, review the SAML tracer to confirm the SAML assertion attributes that are passed during the authentication session. Select the POST message with the SAML information. On the SAML tab, confirm the username and group attributes. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/38c5bdebf7156e4b5bfc42c1f13342bf732a564a2d89e981f46e9b4b44c6d2f9.jpg)


# To troubleshoot the configuration:

You can view FortiOS event logs in Log & Report $>$ Events to verify successful authentication and user group allocation. 

You can also run the diagnose debug application samld -1 command to verify that the SAML IdP sent the correct information. The following shows example output for this scenario: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/ca542d442c7e242607d50f4080343e876e6f9e513d2fe6f14c3a7c438eb85ef2.jpg)


# Agentless VPN with Microsoft Entra SSO integration

You can use SAML single sign-on to authenticate Agentless VPN users against Microsoft Entra ID, using similar SSL VPN web mode configuration. See: 

l Configuring SAML SSO login for SSL VPN with Entra ID acting as SAML IdP 

l Tutorial: Microsoft Entra SSO integration with FortiGate SSL VPN 

# Disable the clipboard for Agentless VPN RDP connections

In Agentless VPN portals, the clipboard can be disabled for RDP/VNC connections, and the user will be unable to copy and paste content to or from the internal server. 

# Example

In this example, two groups of users are using Agentless VPN to access internal servers with RDP/VNC. One group is allowed to copy and paste content to and from the internal server using the clipboard, while the other is not. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/f4aaaaef993aacafd153a1b6f6b435c34e754c8ea7a6f589e0326af84b81cd2f.jpg)


# To configure Agentless VPN portals in the GUI:

1. Go to VPN > Agentless VPN Portals and click Create New. 

2. Enter a name for the portal, such as testportal1. 

3. Enable RDP/VNC clipboard to allow copying and pasting. 

4. Configure the remaining settings as needed. 

New Agentless VPN Portal 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/6dea8e72c810cee715101d1387e942b18c384beab97306d58818e57759b6f912.jpg)


5. Click OK. 

6. Click Create New again. 

7. Enter a name for the portal, such as testportal2. 

8. Disable RDP/VNC clipboard to prevent copying and pasting. 

9. Configure the remaining settings as needed. 

New Agentless VPN Portal 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/920661ff9397c4e0e3561598cb2c594cf7698e8e11a97fbb2bec3ac1162b43f8.jpg)


10. Click OK. 

11. Click Create New again, and enter Name as portal-access-disabled. 

12. Disable Agentless VPN on the portal using CLI. 

```txt
config vpn ssl web portal edit "portal-access-disabled" set web-mode disable next end 
```

# To configure the Agentless VPN settings in the GUI:

1. Go to VPN > Agentless VPN Settings. 

2. Set Agentless VPN status to Enable. 

3. Set Listen on Interface to port2. 

4. In the Authentication/Portal Mapping table, add the users to each of the portals: 

a. Click Create New. 

b. Set Users/Groups to u1 and Portal to testportal1. 

c. Click OK, then click Create New again. 

d. Set Users/Groups to u2 and Portal to testportal2. 

e. Click OK. 

f. Set all Other User/Groups to portal-access-disabled. 

5. Configure the remaining settings as needed. 

6. Click Apply. 

# To configure a firewall policy for Agentless VPN in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Set a name for the policy, such as policy_to_agentlessvpn. 

3. Set Incoming Interface to the Agentless VPN tunnel interface (ss.root) and Outgoing Interface to port1. 

4. Set Source to all and Users/groups to u1 and u2. 

5. Set Destination to all addresses. 

6. Set Schedule to always, Service to All, and Action to Accept. 

7. Configure the remaining settings as needed. 

8. Click OK. 

# To test the if the users can use the clipboard:

1. On the PC, open a web browser and log in to the web portal as user u1. 

2. Access the internal server using RDP/VNC. 

3. The clipboard is available and you can copy and paste content to and from the remote server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/4634e6127b0a7df857296581fe3675ed806a7fe5377fd09c5240bcffc7886a20.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/014daf3c5113e3386fee2582e8bad918f025f02a704e424d90aad26566120e43.jpg)


4. Log out of the web portal, then log back in as user u2 and access the internal server using RDP/VNC. The clipboard is disabled. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/27773ae9c360238e30e4e5f97c9f87f482dc0b803a8dbd12cb9ec1957608f423.jpg)


# To configure the Agentless VPN portals and settings in the CLI:

1. Configure the Agentless VPN portals: 

```txt
config vpn ssl web portal  
edit "testportal1"  
set web-mode enable  
set clipboard enable  
...  
next  
edit "testportal2"  
set web-mode enable  
set clipboard disable  
...  
next  
end 
```

2. Configure the Agentless VPN settings: 

```tcl
config vpn ssl settings
set banned-cipher SHA1 SHA256 SHA384
set servercert "Server_Certificate"
set login-attempt-limit 0
set port 1443
set source-interface "port2"
set source-address "all"
set source-address6 "all"
set default-portal "portal-access-disabled"
config authentication-rule
edit 1
    set users "u1"
    set portal "testportal1"
    next
    edit 2
    set users "u2"
    set portal "testportal2"
    next
end
end 
```

3. Configure a firewall policy for Agentless VPN: 

```tcl
config firewall policy  
edit 1  
set name "policy_to_Agentless_VPN"  
set srcintf "ssl.root"  
set dstintf "port1"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set nat enable  
set users "u1" "u2"  
next  
end 
```

4. On the PC, open a web browser, log in to the web portal as user u1, access the internal server using RDP/VNC, and use the clipboard. 

5. Check the Agentless VPN session monitor using FortiOS CLI: 

```txt
get vpn ssl monitor   
Agentless VPN Login Users: Index User Group Auth Type Timeout Auth-Timeout From HTTP in/out HTTPS in/out Two-factor Auth 0 u1 1(1) N/A 10.1.100.146 0/0 0/364 0   
Agentless VPN sessions: Index User Group Source IP Duration I/O Bytes Tunnel/Dest IP 
```

6. On the PC, open a web browser, log in to the web portal as user u2, access the internal server using RDP/VNC, and note that the clipboard is not available. 

7. Check the Agentless VPN session monitor: 

```txt
get vpn ssl monitor   
Agentless VPN Login Users: Index User Group Auth Type Timeout Auth-Timeout From HTTP in/out HTTPS in/out Two-factor Auth 0 u2 1(1) N/A 10.1.100.146 0/0 0/2681 0 Agentless VPN sessions: Index User Group Source IP Duration I/O Bytes Tunnel/Dest IP 
```

# Post-Quantum Cryptography for Agentless VPN

# NEW

FortiOS supports Post-Quantum Cryptography (PQC) for Agentless VPN. Pure and hybrid PQC algorithms to prepare for future quantum computing threats can be selected in the CLI. Using OpenSSL library version 3.5 

enables initial PQC algorithm support and establishes a foundation for broader quantum-resistant capabilities across FortiGate platforms. 

In FIPS mode, Known Answer Tests (KATs) are available for PQC algorithms, including OSSL-ML-DSA-KAT_ Signature, OSSL-SLH-DSA-KAT_Signature, and OSSL-ML-KEM, along with key generation and encapsulation tests. Legacy RSA encrypt/decrypt tests are not available to align with modern cryptographic standards. 

Additionally, SSL VPN supports TLS group configuration in the CLI: 

```txt
config vpn ssl settings set TLS-groups <groups> end 
```

Supported groups include traditional elliptic curves (P-256, P-384, P-521), finite field Diffie-Hellman (FFDHE2048–8192), pure PQC (ML-KEM512, ML-KEM768, ML-KEM1024), and hybrid combinations (such as P-384-MLKEM1024, X25519-MLKEM768). PQC groups are currently unavailable in FIPS-CC mode pending FIPS 140-3 approval. 

# Use Case 1: FIPS-CC compliance customer

Strict FIPS-CC compliance for all cryptographic operations is required in a FortiGate deployment supporting employees using Agentless VPN with only FIPS-compliant algorithms. 

1. The FortiGate in FIPS-CC mode can boot up successfully with new KATs added: 

```txt
[smit] Installing and loading FIPS provider:  
HMAC : KAT_Integrity : Pass  
HMAC : Module_Integrity : Pass  
SHA2 : KAT_Digest : Pass  
SHA3 : KAT_Digest : Pass  
AES_GCM : KAT_Cipher : Pass  
AES_ECB_Decrypt : KAT_Cipher : Pass  
TDES : KAT_Cipher : Pass  
RSA : KAT_Signature : Pass  
ECDSA : KAT_Signature : Pass  
ECDSA : KAT_Signature : Pass  
EDDSA : KAT_Signature : Pass  
EDDSA : KAT_Signature : Pass  
DSA : KAT_Signature : Pass  
ML-DSA : KAT_Signature : Pass  
SLH-DSA : KAT_Signature : Pass  
SLH-DSA : KAT_Signature : Pass  
TLS13_KDF_EXTRACT : KAT_KDF : Pass  
TLS13_KDF_EXPAND : KAT_KDF : Pass  
TLS12_PRF : KAT_KDF : Pass  
PBKDF2 : KAT_KDF : Pass  
KBKDF : KAT_KDF : Pass  
KBKDF_KMAC : KAT_KDF : Pass  
HKDF : KAT_KDF : Pass  
SSKDF : KAT_KDF : Pass 
```

X963KDF : KAT_KDF : Pass 

X942KDF : KAT_KDF : Pass 

HASH : DRBG : Pass 

CTR : DRBG : Pass 

HMAC : DRBG : Pass 

DH : KAT_KA : Pass 

ECDH : KAT_KA : Pass 

ML-KEM : KAT_AsymmetricKeyGeneration : Pass 

ML-DSA : KAT_AsymmetricKeyGeneration : Pass 

SLH-DSA : KAT_AsymmetricKeyGeneration : Pass 

KEM_Encap : KAT_KEM : Pass 

KEM_Decap : KAT_KEM : Pass 

KEM_Decap_Reject : KAT_KEM : Pass 

[smit] FIPS provider installed. 

System file integrity init check failed! 

FIPS-CC mode: Starting self-tests. 

Running Configuration/VPN Bypass test... passed 

Running AES test... passed 

Running SHA1-HMAC test... passed 

Running SHA256-HMAC test... passed 

Running SHA384/512-HMAC test... passed 

Running IKEv1-KDF test... passed 

Running IKEv2-KDF test... passed 

Running Primitive-Z test... passed 

Running Firmware integrity test... passed 

Running RBG-instantiate test... passed 

Running RBG-reseed test... passed 

Running RBG-generate test... passed 

Self-tests passed 

[ipshelper] Installing and loading FIPS provider: 

HMAC : KAT_Integrity : Pass 

HMAC : Module_Integrity : Pass 

SHA2 : KAT_Digest : Pass 

SHA3 : KAT_Digest : Pass 

AES_GCM : KAT_Cipher : Pass 

AES_ECB_Decrypt : KAT_Cipher : Pass 

TDES : KAT_Cipher : Pass 

RSA : KAT_Signature : Pass 

ECDSA : KAT_Signature : Pass 

ECDSA : KAT_Signature : Pass 

EDDSA : KAT_Signature : Pass 

EDDSA : KAT_Signature : Pass 

DSA : KAT_Signature : Pass 

ML-DSA : KAT_Signature : Pass 

SLH-DSA : KAT_Signature : Pass 

SLH-DSA : KAT_Signature : Pass 

TLS13_KDF_EXTRACT : KAT_KDF : Pass 

TLS13_KDF_EXPAND : KAT_KDF : Pass 

TLS12_PRF : KAT_KDF : Pass 

```txt
PBKDF2 : KAT_KDF : Pass KBKDF : KAT_KDF : Pass KBKDF_KMAC : KAT_KDF : Pass HKDF : KAT_KDF : Pass SSKDF : KAT_KDF : Pass X963KDF : KAT_KDF : Pass X942KDF : KAT_KDF : Pass HASH : DRBG : Pass CTR : DRBG : Pass HMAC : DRBG : Pass DH : KAT_KA : Pass ECDH : KAT_KA : Pass ML-KEM : KAT_AsymmetricKeyGeneration : Pass ML-DSA : KAT_AsymmetricKeyGeneration : Pass SLH-DSA : KAT_AsymmetricKeyGeneration : Pass KEM Encap : KAT_KEM : Pass KEM_Decap : KAT_KEM : Pass KEM_Decap_Reject : KAT_KEM : Pass [ipshelper] FIPS provider installed. 
```

```txt
get sys status   
Version: FortiGate-121G v8.0.0,buildXXXXX   
Virtual domains status: 1 in NAT mode, 0 in TP mode Virtual domain configuration: disable   
FIPS-CC mode: enable   
Current HA mode: standalone   
System time: Mon Sep 22 15:59:24 2025 Last reboot reason: warm reboot 
```

2. TLS groups can be set when configuring Agentless VPN: 

```txt
config vpn ssl settings set TLS-groups P-521 P-384 FFDHE4096 FFDHE8192 end 
```

# Use Case 2: Normal mode customer testing PQC

An enterprise is testing PQC capabilities in preparation for future regulatory requirements and to evaluate quantum-resistant security options without current compliance restrictions in a FortiGate deployment supporting remote workers that use Agentless VPN. 

In this example TLSv1.3 is used and the client is a Chrome web browser. 

1. TLS groups can be set when configuring Agentless VPN: 

```txt
config vpn ssl settings set TLS-groups ML-KEM512 ML-KEM768 ML-KEM1024 X25519 P-384-MLKEM1024 P-256-MLKEM768 X25519-MLKEM768 end 
```

2. The Client Hello message shows groups supported by the Chrome browser: 

```txt
Supported Groups (5 groups)  
Supported Group: Reserved (GREASE) (0xcaca)  
Supported Group: X25519MLKEM768 (0x11ec)  
Supported Group: x25519 (0x001d)  
Supported Group: secp256r1 (0x0017)  
Supported Group: secp384r1 (0x0018) 
```

3. The Server Hello message shows the group that the FortiGate picked: 

```txt
Extension: key_share (len=1124) X25519MLKEM768  
Type: key_share (51)  
Length: 1124  
Key Share extension 
```

# Agentless VPN troubleshooting

The following topics provide information about Agentless VPN troubleshooting: 

l Debug commands on page 3197 

l Troubleshooting common issues on page 3198 

# Debug commands

# Agentless VPN debug command

Use the following diagnose commands to identify Agentless VPN issues. These commands enable debugging of Agentless VPN with a debug level of -1 for detailed results. 

```txt
diagnose debug application sslvpn -1  
diagnose debug enable 
```

The CLI displays debug output similar to the following: 

```txt
FGT60C3G10002814 # [282:root]SSL state: before/accept initialization (172.20.120.12)  
[282:root]SSL state: SSLv3 read client hello A (172.20.120.12)  
[282:root]SSL state: SSLv3 write server hello A (172.20.120.12)  
[282:root]SSL state: SSLv3 write change cipher spec A (172.20.120.12)  
[282:root]SSL state: SSLv3 write finished B (172.20.120.12)  
[282:root]SSL state: SSLv3 flush data (172.20.120.12)  
[282:root]SSL state: SSLv3 read finished A:system lib(172.20.120.12)  
[282:root]SSL state: SSLv3 read finished A (172.20.120.12)  
[282:root]SSL state: SSL negotiation finished successfully (172.20.120.12)  
[282:root]SSL established: DHE-RSA-AES256-SHA SSLv3 Kx=DH Au=RSA Enc=AES(256) Mac=SHA1 
```

# To disable the debug:

```txt
diagnose debug disable  
diagnose debug reset 
```

# Remote user authentication debug command

Use the following diagnose commands to identify remote user authentication issues. 

```txt
diagnose debug application fnbamd -1  
diagnose debug reset 
```

# Troubleshooting common issues

# To troubleshoot no visible Agentless VPN menus in the GUI:

Enable the feature visibility in the GUI or CLI. 

In the GUI: 

1. Go to System $>$ Feature Visibility. 

2. In the Core Features section, enable Agentless VPN. 

3. Click Apply. 

In the CLI: 

```txt
config system settings set gui-sslvpn enable end 
```

# To troubleshoot no visible Agentless VPN options in the GUI or CLI:

```txt
config system global set sslvpn-web-mode enable end 
```

# To troubleshoot getting no response from the Agentless VPN URL:

1. Go to VPN > Agentless VPN Settings. 

a. Confirm that Agentless VPN is enabled. 

b. Check the Agentless VPN port assignment. 

c. Check the Restrict Access setting to ensure the host you are connecting from is allowed. 

2. Go to Policy $>$ Firewall Policy. 

a. Check that the policy for Agentless VPN traffic is configured correctly. 

b. Check the URL you are attempting to connect to. It should follow this pattern: 

```txt
https://FortiGate IP::<Port> 
```

c. Check that you are using the correct port number in the URL. Ensure FortiGate is reachable from the computer. 

```txt
ping <FortiGate IP> 
```

d. Check the browser has TLS 1.1, TLS 1.2, and TLS 1.3 enabled. 

# To troubleshoot FortiGate connection issues:

1. Check the Release Notes to ensure that the web browser version is compatible with your version of FortiOS. 

2. Check that your browser has TLS 1.1 and TLS 1.2 enabled. 

# To troubleshoot Agentless VPN connections shutting down after a few seconds:

This might occur if there are multiple interfaces connected to the Internet, for example, SD-WAN. This can cause the session to become “dirty”. To allow multiple interfaces to connect, use the following CLI commands. 

If you are using a FortiOS 6.0.1 or later: 

```txt
config system interface edit <name> set preserve-session-route enable next end 
```

# User & Authentication

In User & Authentication, you can control network access for different users and devices in your network. FortiGate authentication controls system access by user group. By assigning individual users to the appropriate user groups you can control each user’s access to network resources. You can define local users and peer users on the FortiGate unit. You can also define user accounts on remote authentication servers and connect them to FortiOS. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/a91dc21d068d8cc21a4c555fc4ae02e6de6b068115f1f011f2033416cb4f406c.jpg)


When configuring an LDAP connection to an Active Directory server, an administrator must provide Active Directory user credentials. 

l To secure this connection, use LDAPS on both the Active Directory server and FortiGate. See Configuring an LDAP server on page 3225 and Configuring client certificate authentication on the LDAP server on page 3240. 

l Apply the principle of least privilege. For the LDAP regular bind operation, do not use credentials that provide full administrative access to the Windows server when using credentials. See Configuring least privileges for LDAP admin account authentication in Active Directory on page 3233. 

To secure RADIUS connections, consider using RADSEC over TLS instead. See Configuring a RADSEC client on page 3283. 

You can control network access for different device types in your network by doing the following: 

l Identifying and monitoring the types of devices connecting to your network 

l Using MAC address based access control to allow or deny individual devices 

l Using Telemetry data received from FortiClient endpoints to construct a policy to deny access to endpoints with known vulnerabilities or to quarantine compromised endpoints 

The following sections provide information about users and devices: 

l User definition, groups, and settings on page 3201 

l Basic authentication with cached client certificates on page 3223 

l LDAP servers on page 3225 

l RADIUS servers on page 3243 

l SAML on page 3290 

l TACACS+ servers on page 3336 

l SCIM servers on page 3338 

l FortiTokens on page 3348 

l PKI on page 3378 

l FSSO on page 3386 

l Include usernames in logs on page 3403 

# User definition, groups, and settings

FortiGate authentication controls system access by user groups. By assigning individual users to the appropriate user groups, this controls each user’s access to network resources. The user groups members are user accounts, of which there are several types. Local and peer users are defined in FortiOS. User accounts can also be defined on remote authentication servers. 

This section contains information about configuring the following: 

l Users on page 3201 

l User groups on page 3203 

l Authentication settings on page 3211 

l Retail environment guest access on page 3216 

l Customizing complexity options for the local user password policy on page 3219 

For information about configuring authentication servers, see the LDAP servers on page 3225, RADIUS servers on page 3243, TACACS+ servers on page 3336, and SAML on page 3290 sections. 

# Users

A user is a user account consisting of a username, password, and sometimes other information, that is configured in FortiOS or on an external authentication server. There are several types of user accounts with slightly different methods of authentication. 

<table><tr><td>User type</td><td>Authentication method</td></tr><tr><td>Local</td><td>The username and password must match a user account stored in FortiOS. Authentication is done by a firewall policy.</td></tr><tr><td>Remote</td><td>Remote users consist of usernames defined in FortiOS that are authenticated by a remote server. For example, RADIUS, TACACS+, LDAP, or FortiNAC. The server must be configured in FortiOS before creating a user.</td></tr><tr><td>FSSO</td><td>Users on a Microsoft Windows, Citrix, or Novell network can use their network authentication to access resources through the FortiGate. Access is controlled through FSSO user groups, which contain Windows, Citrix, or Novell user groups as members. The FSSO agent must be configured in FortiOS before creating a user (see FSSO on page 3386).</td></tr><tr><td>PKI or peer</td><td>A PKI or peer user is a digital certificate holder that authenticates using a client certificate. No password is required, unless two-factor authentication is enabled. In the GUI, the User &amp; Authentication &gt; PKI menu is only available after a PKI user is configured in the CLI (see Configuring a PKI user on page 3378).</td></tr><tr><td>SAML</td><td>Local entries for SAML users, usable in firewall policies and agentless VPNs. See Local entries for SAML users on page 3326 for more information. A working SAML IdP connection must already be configured. See SAML on page 3290 for more information.</td></tr></table>

Some user types have an option to enable multi-factor authentication using FortiToken or FortiIdentity Cloud. In some cases, the user must be defined first, and then can be edited to add multi-factor authentication. See FortiTokens on page 3348 for more information. 

# To create a user:

1. Go to User Authentication $>$ User Definition and click Create New. The Users/Groups Creation Wizard appears. 

2. Select a User Type and click Next. 

3.  The remaining wizard steps depend on the user type: 

l Local User: 

i. Enter a Username and Password, then click Next. 

ii. Optionally, enable Two-factor Authentication and configure the following: 

<table><tr><td>Authentication Type</td><td>Select FortiToken Cloud or FortiToken.</td></tr><tr><td>Token</td><td>If using FortiToken to authenticate, select a token.</td></tr><tr><td>Email Address</td><td>Enter an email address.</td></tr><tr><td>SMS</td><td>Enable to send an SMS message to activate the token.</td></tr><tr><td>Country Dial Code</td><td>Select the country code.</td></tr><tr><td>Phone Number</td><td>Enter a phone number.</td></tr></table>

iii. Click Next 

iv. Set the User Account Status and, optionally, add the user to one or more user groups. 

v. Click Submit. 

l Remote RADIUS User, Remote TACACS+ User, and SAML User: 

i. Enter a Username and select the server. 

ii. Click Next. 

iii. Optionally, enable Two-factor Authentication and configure the settings as needed. 

iv. Click Next 

v. Set the User Account Status and, optionally, add the user to one or more user groups. 

vi. Click Submit. 

l Remote LDAP User: 

i. Select an LDAP Server, then click Next. 

ii. Select the users to add from the LDAP server. If the user ID matches an existing configured username, it cannot be added. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/27a4661ffe507cc9418826a2ca150ed6395bf8bee668a3f60cbcdcafc91ffee2.jpg)


iii. Click Submit. 

l FSSO: 

i. Select an FSSO Agent, click the $^ +$ to add AD Groups, then click Next. 

ii. Select an FSSO group to add the AD Groups to. If an FSSO group already exists (see Configuring FSSO user groups on page 3209), click Choose Existing and select the group. Otherwise, click Create New, enter a name, and click OK. 

iii. Click Next 

iv. Set the User Account Status and, optionally, add the user to one or more user groups. 

v. Click Submit. 

# User groups

A user group is a list of user identities. A user identity can be a: 

l Local user account (username/password) stored on the FortiGate 

l Remote user account (password stored on a RADIUS, LDAP, or TACACS+ server) 

l PKI user account with a digital client authentication certificate stored on the FortiGate 

l RADIUS, LDAP, or TACACS+ server, optionally specifying particular user groups on that server 

l User group defined on an FSSO server 

User groups provide the ability to combine users that require the same permissions so they can be referenced at once, which enables consistency in configurations. User groups allow for remote servers to be referenced by leveraging the pre-existing user accounts, instead of redefining them on the FortiGate. 

For example, when a new employee joins a department, they can be added to their respective group, whether in the remote authentication server or local group, and be subject to the same access as their colleagues in the same department. In FortiOS, user groups can be used when configuring firewall policies, traffic shaping policies, proxy policies, Agentless VPN portals, IPsec VPN XAUTH, ZTNA, wireless networks (SSIDs), web filtering profiles, identity-based routing, and system administrators with remote authentication. 

In most cases, the FortiGate authenticates users by requesting their username and password. The FortiGate checks local user accounts first. If a match is not found, the FortiGate checks the RADIUS, LDAP, or TACACS+ servers that belong to the user group. Authentication succeeds when a matching username and password are found. If the user belongs to multiple groups on a server, those groups will also be matched. 

Four types of user groups can be configured: 

l Firewall 

l FSSO 

l RSSO 

l Guest 

# Configuring firewall user groups

Firewall user groups are used locally as part of authentication. For example, when a firewall policy allows access only to specified user groups, users must authenticate before matching the policy. If the user authenticates successfully and is a member of one of the permitted groups, the policy is applied to the user. A firewall user group may contain local users (defined locally or authenticated remotely), PKI users, or authentication servers. 

There are two options to add users in a firewall group configuration: members or remote groups. Members are the individual users who have been defined in FortiOS. Remote groups are remote server that users may authenticate to. One or more user groups can be specified within that server to limit which users can authenticate to the firewall user group. Both options may be used at the same time. The FortiGate attempts to authenticate users in the members list first, and then the remote groups if the initial authentication does not succeed. 

When adding remote groups to user groups, FortiTokens cannot be applied to the users. To use remote authentication servers and FortiToken for multi-factor authentication, a remote user type must be created and then added as a user group member. 

The following user group configuration examples have local members and a remote authentication server user group. There are two LDAP users, but the principle applies to other remote authentication server types. 

Both LDAP users (shudson and tflenderson) belong to the primary group, Domain Users. The user, shudson belongs to the Sales group; tflenderson belongs to the HR group. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/d6c9c52b7e15f97b2ee438f17b55a6486f6ccf59bf3d4f1972267d089c1abf7c.jpg)


# Example 1: Adding multiple remote groups to a user group

In this example, two remote groups (HR and Sales) are added to a firewall group called SSL_VPN_ACCESS. 

# To add multiple remote groups to a user group:

1. Go to User & Authentication $>$ User Groups and click Create New. Firewall is selected as the default Type. 

2. Enter the group name, SSL_VPN_ACCESS. 

3. In the Remote Groups Section, click Add. 

4. Set Remote Server to the LDAP server (ldap). 

5. In the Groups table, select Sales, then right-click and select Add Selected. 

6. Select HR, then right-click and select Add Selected. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/5c9fd0e58e04a948074dad8890bcced84d18c2f95e53d7716e6fdab44fab0ea3.jpg)


7. Click OK. 

Both user group paths are specified under the Group Name. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/d2368b7b0383c0d8e2203da0a41ec32c4c16bd23feb39c31452d40a37b2a3057.jpg)


8. Click OK. 

In this configuration, shudson and tflenderson would be able to authenticate to this group. 

# Example 2: combining remote groups and local users in a user group

In this example, the firewall group (SSL_VPN_ACCESS) is configured to contain the HR remote group and a local LDAP user (shudson) with multi-factor authentication. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/3cd91308f36ce9e7ebc7cb3b050029e7d1a1200ac330cabc266866036ceb6609.jpg)


# To combine remote groups and local users in a user group:

1. Go to User & Authentication $>$ User Groups and click Create New. Firewall is selected as the default Type. 

2. Enter the group name, SSL_VPN_ACCESS. 

3. In the Remote Groups Section, click Add. 

4. Set Remote Server to the LDAP server (ldap). 

5. In the Groups table, select HR, then right-click and select Add Selected. 

6. Click OK. 

7. In the Members field, click the $^ +$ and add shudson. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/caaef0bc9f07b5c71bdc2aad9fbb19568b5cb0a9a4f5c7cb3cdc3cd0fafbdc72.jpg)


8. Click OK. 

In this configuration, shudson, tflenderson, and any members of the HR LDAP group would be able to authenticate to the user group. Other users in the Sales group are not allowed. 

# Example 3: adding a user as a member and their group as a remote groups

This example uses a combination of the previous examples. The HR and Sales groups are added as remote groups similar to example 1. The local LDAP user, shudson (using a FortiToken), from example 2 is added as a group member. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/666e22adfa5a2c6cf71974f83aa2c1b15ad4e7d435d7ee42b55d264888d5491e.jpg)


This example is for demonstration only. It may cause unwanted results, so this configuration is not advised. 

# To add a user as a member and their group as a remote groups:

1. Refer to example 1 to configure the two remote groups. 

2. In the Members field, click the $^ +$ and add shudson. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/7b834298be40718db536b7d020003566038eac4176fe766b77855e4f92418dd9.jpg)


# 3. Click OK.

One unwanted scenario from this configuration is that a user might be able to bypass multi-factor authentication on LDAP by changing the username case (see the related PSIRT advisory). By default, the username of the remote LDAP user is case sensitive. This means the username has to match what is configured (shudson). If a user types sHudson, for example, this will not match the user shudson, so it falls through to remote group authentication. It will match the Sales group in this example. To prevent this, disable username case sensitivity (see Agentless VPN for remote users with MFA and user sensitivity on page 3121 for more details). 

# To disable case sensitivity on the remote user:

```txt
config user local  
edit <name>  
    set type ldap  
    set two-factor fortitoken  
    set fortitoken "FTKMOBxxxxxxxxxx"  
    set email-to <email_address>  
    set username-sensitivity disable  
    set ldap-server <server_name>  
    next  
end 
```

There is another unwanted scenario from this configuration than can occur to bypass multi-factor authentication. The LDAP server, ldap, has a user named shudson. Another LDAP server, ldap2, also has a user named shudson, but with a different password. If the ldap and ldap2 servers are added to the user group in addition to the remote shudson user, if a user tries to log in using shudson and the password on the ldap2 server, they would be able to bypass multi-factor authentication. 

# Configuring FSSO user groups

FSSO user groups contain only Windows, Citrix, and Novell network users. Information about these user groups and their member logon activities are provided by the corresponding FSSO connector. See the FSSO on page 3386 section for more information. 

# Configuring RSSO user groups

RADIUS single sign-on user groups leverage a RADIUS server to authenticate connecting users. This requires users to log in to their computer using their RADIUS account. The FortiGate does not interact with the remote RADIUS server. It only monitors RADIUS accounting records that the server forwards (originating from the RADIUS client). These records include the user IP address and user group. See RADIUS single signon agent on page 4356 for more information. 

# Configuring guest user groups

In some scenarios, an administrator might need to create temporary user accounts with a defined expiry time to access network resources. For example, if there is a large conference and may attendees require temporary network access for a few days. Guest Management can be used to combine many guest users into a group. Many guest accounts can be created at once using randomly-generated user IDs and passwords. 

A guest group must be configured first. The guest user account user ID can be an email address, a randomly generated string, or an ID that the assigned by the administrator. The password can be assigned by the administrator or randomly generated. The guest group configuration determines the fields that are provided when creating guest user accounts in Guest Management. 

# To create a guest user group:

1. Go to User & User & Authentication $>$ User Groups and click Create New. 

2. Enter a name, and set the Type to Guest. 

3. Configure the following: 

<table><tr><td>Batch Guest Account Creation</td><td>Create multiple accounts automatically. When enabled:
· The user ID and password are automatically generated.
· The accounts only have user ID, password, and expiration fields.
The expiration field is editable in the GUI in the Start Countdown and Time settings.
· An administrator can print the account information.
· Users do not receive an email or SMS notification.</td></tr><tr><td>User ID</td><td>Select one of the following:
· Email: use the user's email address
· Auto Generate: FortiOS creates a random user ID
· Specify: the administrator assigns a user ID</td></tr><tr><td>Maximum Accounts</td><td>Enable to set a maximum number of guest accounts that can be created for this group (disabled = unlimited).</td></tr><tr><td colspan="2">Guest Details</td></tr><tr><td>Enable Name</td><td>If enabled, the user form has a field to enter a name.</td></tr><tr><td>Enable Email</td><td>If enabled, the user is notified by email.</td></tr><tr><td>Enable SMS</td><td>If enabled, the user is notified by SMS.</td></tr><tr><td>Password</td><td>Select one of the following:
• Auto Generate: FortiOS creates a random password
• Specify: the administrator assigns a password
If the setting is disabled, no password is used.</td></tr><tr><td>Sponsor</td><td>If enabled, the user form has a field to enter a sponsor (Optional). Select Required if the sponsor field is mandatory.</td></tr><tr><td>Company</td><td>If enabled, the user form has a field to enter a company (Optional). Select Required if the company field is mandatory.</td></tr><tr><td colspan="2">Expiration</td></tr><tr><td>Start Countdown</td><td>Select one of the following:
• On Account Creation: the countdown starts from the time the account is created
• After First Login: the countdown starts from the time the first time the user logs in</td></tr><tr><td>Time</td><td>Set the expiry time. There are fields to enter values for Days, Hours, Minutes, and Seconds.</td></tr></table>

4. Click OK. 

# To manually create a guest user account:

1. Go to User & User & Authentication $>$ Guest Management. 

2. If more than one guest user group is configured, select the group from the dropdown beside the search box. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/7414089ad1994db8df8c34cd486d881ee204c9653d448c0ddc8f479a045f898b.jpg)


3. Click Create New and enter the information in the Create User pane. The fields are based on the guest group configuration. Optional fields can be left blank, such as Sponsor in this example. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/8739bdc365aac52bdff21ecaa08c3e3d3c5d84baba9c44adee617fca9ec2db7e.jpg)



4. Click OK.


# To automatically create multiple guest user accounts:

1. Go to User & User & Authentication $>$ Guest Management. 

2. If more than one guest user group is configured, select the group from the dropdown beside the search box. The group must have Batch Guest Account Creation enabled. 

3. Click Create New $>$ Multiple Users and enter the Number of Accounts. 

4. Optionally, edit the Expiration date and time. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/070a4e2149cb5c618535c21bc850b1e6eaae07d4b13a7a2681b812c7426330d8.jpg)



5. Click OK.


# Authentication settings

General authentication settings include: 

l Timeout on page 3212 

l Preserve authentication sessions after reboot on page 3213 

l Protocols on page 3213 

l Certificates on page 3214 

l Lockouts on page 3214 

l Authentication policy extensions on page 3215 

Only some of the settings can be configured in the GUI. 

# To configure authentication settings in the GUI:

1. Go to User & Authentication $>$ Authentication Settings. 

2. Configure the following settings: 

<table><tr><td>Setting</td><td>Description</td></tr><tr><td>Authentication Timeout</td><td>Enter the desired timeout, in minutes, from 1 to 1440 (24 hours). The default time is 5 minutes. Only idle timeout can be configured in the GUI.</td></tr><tr><td>Protocol support</td><td>Select the protocols to challenge during firewall user authentication.</td></tr><tr><td>HTTP redirect</td><td>Redirect HTTP challenge to a secure channel (HTTPS). This option is only available if HTTP is selected in the Protocol Support options.</td></tr><tr><td>Certificate</td><td>Select the local certificate to use for authentication.</td></tr></table>

# 3. Click OK.

# Timeout

Authenticated users and user groups can have timeout values per user or group, in addition to FortiGatewide timeouts. Three types of user timeouts can be configured: 

<table><tr><td>Timeout type</td><td>Description</td></tr><tr><td>Idle</td><td>The idle timer starts when a user initiates a session. As long as data are transferred in this session, the timer continually resets. If the data flow stops, the timer is allowed to advance until it reaches its limit. When the user has been idle for too long, they must re-authenticate before traffic is allowed to continue in that session.
This is the default setting. It can be configured in the GUI and CLI.</td></tr><tr><td>Hard</td><td>The hard timer starts when a user initiates a session. When the timeout is reached, all the sessions for that user must be re-authenticated. This timeout is not affected by any events.
This setting can be configured in the CLI.</td></tr><tr><td>Session</td><td>The session timer starts when a user initiates a session. When the timeout is reached, existing sessions may continue. New sessions are not allowed until the user re-authENTICates. This timeout is not affected by any events.
This setting can be configured in the CLI.</td></tr></table>

The authentication timeout time is configured in minutes. The default is five minutes. If VDOMs are enabled, the global level auth-timeout user setting is the default that all VDOMs inherit. If the timeout time is set to zero, 

# To configure timeout for authenticated users:

```txt
config user setting
    set auth-timeout-type {idle-timeout | hard-timeout | new-session}
    set auth-timeout <integer> 
```

# To configure the authentication timeout for a user group:

```txt
config user group edit <name> set authttimeout <integer> next end 
```

If the group timeout time is zero (the default) or the user belongs to multiple RADIUS groups, then the user group timeout values are ignored and the global user timeout value is used. 

# Preserve authentication sessions after reboot

FortiGate models with a log disk can preserve authentication sessions a firewall reboot. This eliminates the need to reauthenticate after rebooting. 

When session authentication backup is enabled, authenticated sessions are backed up at the configured interval. By default, session authentication backup is disabled. 

```typescript
config system global set auth-session-auto-backup {enable | disable} set auth-session-auto-backup-interval {1min | 5min | 15min | 30min | 1hr} end 
```

# To configure authentication session backup:

1. Enable authentication backup and specify a backup interval. 

In this example, authentication backup runs every minute. 

```txt
config system global set auth-session-auto-backup enable set auth-session-auto-backup-interval 1min end 
```

# Protocols

When you enable user authentication within a security policy, the authentication challenge is normally issued for any of four protocols, depending on the connection protocol: 

l HTTP (you can set this to redirect to HTTPS) 

l HTTPS 

l FTP 

l Telnet 

The selected protocols control which protocols support the authentication challenge. Users must connect with a supported protocol first so that they can subsequently connect with other protocols. If HTTPS is selected as a protocol support method, it allows the user to authenticate with a customized local certificate. 

When you enable user authentication within a security policy, FortiOS challenges the security policy user to authenticate. For user ID and password authentication, the user must provide their username and 

password. For certificate authentication (HTTPS, or HTTP redirected to HTTPS only), you can install customized certificates on the unit and the user can also install customized certificates on their browser. Otherwise, users see a warning message and must accept a default Fortinet certificate. The network user's web browser may deem the default certificate invalid. 

Enable auth-secure-http to redirect HTTP challenges to a secure channel. Enable auth-ssl-allowrenegotiation to allow SSL re-negotiation for HTTPS authentication. 

Enable auth-http-basic to use HTTP basic authentication for identity-based firewall policies. HTTP basic authentication usually causes a browser to display a pop-up authentication window instead of an authentication web page. Some basic web browsers, such as those on older mobile devices, may only support HTTP basic authentication. 

FTP and Telnet authentication replacement messages cannot be customized. 

# To configure the protocols to challenge during firewall user authentication:

```txt
config user setting set auth-type {http https ftp telnet} set auth-secure-http {enable | disable} set auth-http-basic {enable | disable} set auth-ssl-allow-renegotiation {enable | disable} end 
```

# Certificates

Configure the HTTPS certificate and CA certificate to use for policy authentication. 

# To configure certificates for policy authentication:

```txt
config user setting
    set auth-cert <certificate>
    set auth-ca-cert <CA certificate>
end 
```

# Lockouts

Failed log in attempts can indicate malicious attempts to gain access to your network. To prevent this security risk, you can limit the number of failed log in attempts. After the configured maximum number of failed log in attempts is reached (1 - 10, default $= 3$ ), access to the account is blocked for the configured lockout duration (0 - 4294967295 seconds, default $= 0$ ) 

# To configure the maximum failed log in attempts and the lockout duration:

```txt
config user setting
    set auth-lockout-threshold <integer>
    set auth-lockout-duration <integer> 
```

# Authentication policy extensions

By default, unauthenticated traffic is permitted to fall to the next policy. This means that unauthenticated users are only forced to authenticate against a policy when there are no other matching policies. To avoid this, you can force authentication to always take place. 

# To set that authentication requirement:

```txt
config user setting
set auth-on-demand {always | implicitly}
end 
```

Where: 

always 

Always trigger firewall authentication on demand. 

implicitly 

Implicitly trigger firewall authentication on demand. This is the default setting (and the behavior in FortiOS 6.0 and earlier). 

In the following example, authentication is required; traffic that would otherwise be allowed by the second policy is instead blocked by the first policy. 

# To use forced authentication:

```txt
config user setting set auth-on-demand always end 
```

```tcl
config firewall policy  
edit 1  
set name"QA to Database"  
set srcintf "port10"  
set dstintf "port9"  
set srcaddr"QA_subnet"  
set dstaddr"Database"  
set action accept  
set schedule"always"  
set service"ALL"  
set fsso disable  
set groups"qa_group"  
set nat enable  
next  
edit 2  
set name"QA to Internet"  
set srcintf "port10"  
set dstintf "port9"  
set srcaddr"QA_subnet"  
set dstaddr"All"  
set action accept  
set schedule"always"  
set service"ALL" 
```

```txt
set fsso disable set nat enable next end 
```

# Retail environment guest access

Businesses such as coffee shops provide free Internet access for customers. In this scenario, you do not need to configure guest management, as customers can access the WiFi access point without logon credentials. 

However, consider that the business wants to contact customers with promotional offers to encourage future patronage. You can configure an email collection portal to collect customer email addresses for this purpose. You can configure a firewall policy to grant network access only to users who provide a valid email address. The first time a customer’s device attempts WiFi connection, FortiOS requests an email address, which it validates. The customers' subsequent connections go directly to the Internet without interruption. 

This configuration consists of the following steps: 

1. Creating an email collection portal on page 3216 

2. Creating a firewall policy on page 3217 

3. Checking for collected emails on page 3217 

# Creating an email collection portal

The customer’s first contact with your network is a captive portal that presents a webpage requesting an email address. When FortiOS has validated the email address, the customer’s device MAC address is added to the collected emails device group. 

This example modifies the freewifi WiFi interface to present an email collection captive portal. 

# To configure the freewifi SSID to use an email collection portal in the GUI:

1. Enable email collection: 

a. Go to System $>$ Feature Visibility. 

b. In the Additional Features section, enable Email Collection. 

c. Click Apply. 

2. Edit the freewifi SSID: 

a. Go to WiFi & Switch Controller $>$ SSIDs and edit the freewifi SSID. 

b. In the Security Mode Settings section, set the Security mode to Captive Portal. 

c. Set the Portal type to Email Collection. 

d. Click OK. 

# To configure the freewifi SSID to use an email collection portal in the CLI:

```txt
config wireless-controller vapedit freewifi 
```

```txt
set security captive-portal set portal-type email-collect next end 
```

# Creating a firewall policy

You must configure a firewall policy that allows traffic to flow from the WiFi SSID to the internet interface only for members of the collected emails device group. This policy must be listed first. Unknown devices are not members of the collected emails device group, so they do not match the policy. 

# To create a firewall policy:

```txt
config firewall policy  
edit 3  
set srcintf "freewifi"  
set dstintf "wan1"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set nat enable  
set email-collect enable  
next  
end 
```

# Checking for collected emails

When a WiFi user connects to the freewifi SSID, they are presented with a captive portal to enter their email address. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/c48110664c7a11421dda725a5f3b58cd185034396a988feda89a4ffffacfe2a2.jpg)


# Terms and Disclaimer Agreement

```txt
You are about to access Internet content that is not under the control of the network access provider. The network access provider is therefore not responsible for any of these sites, their content or their privacy policies. The network access provider and its staff do not endorse nor make any representations about these sites, or any information, software 
```

```txt
I accept the Terms and Disclaimer Agreement 
```

```txt
Please enter your Email address to continue. 
```

```txt
Email @@com 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/dd0a8712f876bf720892261cb31411fe7d77b9f8b22fc4a902653582b2c3c147.jpg)


Once the user enters their email and clicks Continue, they will have access to the Internet. The collected emails can be verified in FortiOS. 

# To check for collected emails in the GUI:

1. Go to Dashboard $>$ Assets & Identities and click Add Widget. 

2. In the User & Authentication section, select Collected Email and click Add Widget. 

3. Click Close. 

4. Click the Collected Email to expand to full view. The list of emails is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/f54cea0a6cf955bb04bb9a33f7ccb518ab58767176f5739658f490772c08e01f.jpg)


5. Optionally, click Export to export the data as a CSV or JSON file. 

# To check for collected emails in the CLI:

```markdown
# diagnose firewallauth mac list   
72:4d:e1:\*\*\*\*\*,admin@fortinet.com type: email, id: 0,duration: 937,idled: 19 expire:863980,allow-idle:864000 flag(1000):src_idle packets: in 4753 out 4592,bytes: in 2662403 out 2458644   
-----1 listed,0 filtered - - - - 
```

# Customizing complexity options for the local user password policy

The local firewall user password policy can be customized with various settings, such as minimum length, character types, and password reuse. These settings are similar to the ones available for the system administrator password policy, which offer more security and flexibility than the previous local user password policy. 

```txt
config user password-policy  
edit <name>  
    set minimum-length <integer>  
    set min-lower-case-letter <integer>  
    set min-upper-case-letter <integer>  
    set min-non-alphanumeric <integer>  
    set min-number <integer>  
    set min-change-characters <integer>  
    set expire-status {enable | disable}  
    set reuse-password {enable | disable}  
next  
end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>minimum-length &lt;integer&gt;</td><td>Set the minimum password length (8 - 128, default = 8).</td></tr><tr><td>min-lower-case-letter &lt;integer&gt;</td><td>Set the minimum number of lowercase characters in the password (0 - 128, default = 0).</td></tr><tr><td>min-upper-case-letter &lt;integer&gt;</td><td>Set the minimum number of uppercase characters in the password (0 - 128, default = 0).</td></tr><tr><td>min-non-alphanumeric &lt;integer&gt;</td><td>Set the minimum number of non-alphanumeric in the password (0 - 128, default = 0).</td></tr><tr><td>min-number &lt;integer&gt;</td><td>Set the minimum number of numeric characters in the password (0 - 128, default = 0).</td></tr><tr><td>min-change-characters &lt;integer&gt;</td><td>Set the minimum number of unique characters in new password, which do not exist in the old password (0 - 128, default = 0). This attribute overrides reuse-password if both are enabled.</td></tr><tr><td>expire-status {enable | disable}</td><td>Enable/disable password expiration (default = disable).</td></tr><tr><td>reuse-password {enable | disable}</td><td>Enable/disable password reuse (default = enable. If both reuse-password and min-change-characters are enabled, min-change-characters overrides it.</td></tr></table>

After upgrading to 7.4.1 from 7.4.0, users must activate the user password policy using the CLI. The previous password policy settings will remain valid, but they will not be effective unless the password policy password expiration is enabled (expire-status). If the password policy password expiration is not enabled, the expire-days <integer> option will not force users to change their password after number of specified days. 

# Example

The following user password policy is configured before upgrading to 7.4.1: 

```txt
config user password-policy  
edit "1"  
set expire-days 1  
set warn-days 1  
set expired-password-renewal enable next  
end 
```

# To configure the user password policy options:

1. Check the user password policy settings after the upgrade: 

```txt
config user password-policy edit 1 get name : 1 expire-days : 1 warn-days : 1 expired-password-renewal: enable minimum-length : 8 min-lower-case-letter: 0 min-upper-case-letter: 0 min-non-alphanumeric: 0 min-number : 0 min-change-characters: 0 expire-status : disable reuse-password : enable next end 
```

2. Edit the user password policy settings, including enabling password expiration: 

```txt
config user password-policy  
edit "1"  
set expire-days 1  
set warn-days 1  
set expired-password-renewal enable  
set min-lower-case-letter 1  
set min-upper-case-letter 1  
set min-non-alphanumeric 3  
set min-number 3  
set min-change-characters 2  
set expire-status enable  
set reuse-password disable  
next  
end 
```

3. Change a password for a local user. 

a. In the CLI when the password meets the criteria: 

```txt
config user local edit pwd-test1 setpasswd CCbcset123!!! next end 
```

b. In the CLI when the password does not meet the criteria (only two numbers, so an error message appears): 

```txt
config user local
edit pwd-test1
set passwd CCbXsetup23!!! 
```

c. In the GUI: 

i. Go to User & Authentication $>$ User Definition and edit a local user. 

ii. Click Change Password. 

iii. Enter the New Password. 

iv. Enter the password again (Confirm Password). A warning will appear when the password does not match the criteria and indicates which parameters must be fixed. In this example, there are less than three numbers used. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/bbebf132284202219e8edcdf241d69ccfb0e1533aa767b54b5a77b83b769c407.jpg)


v. Click OK. 

# Sample prompt when a local user needs to update their password for firewall authentication:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/d1ede2a11fcf56cf5d114c0abae1d57b7edf63049127f8a994a9e40bcb79f5ba.jpg)


# Password Expired

Password must: 

Include at least 1 lower case letter(s) (a-z) 

password 

password 

Re-enter 

Continue 

Skip 

# Sample prompt when a local user needs to update their password for SSL VPN portal access:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/9473fb233143dd05ab9ebb30d7ab773dcb0893fdb6fb39d26c1e17ff797c96f7.jpg)


# SSL-VPN Portal

# Login

Your password will expire today. Would you like 

to change it? 

Password must: 

Be a minimum lenght of 8 

Include at least 1 upper case letter(s) (A-Z) 

Include at least 1 lower case letter(s) (a-z) 

Include at least 3 non-alphanumeric 

character(s) 

Include at least 3 number(s) (0-9) 

Must have at least 2 unique character(s), 

which don't exist in the old password 

Must not be same as last password 

Launch FortiClient 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/a8cf6584eba1046209e495ab2ecfb8dee337ad3ea8533f658f1795852cde9779.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/c36f855ba1abf4a86a164633694a11a08eb937f6f4005379662fcbb1047ff90c.jpg)


# Basic authentication with cached client certificates

With basic authentication, client certificates can be cached and used as authentication cookies, eliminating the need for repeated user authentication. 

In this example, a CA signs a client certificate. The client certificate is installed on two endpoints, and the root CA certificate is imported to FortiGate. 

During the authentication process, the client certificate from the endpoint is verified against the CA certificate. Once this verification is successful, the user is prompted to enter login credentials for user authentication. Once authenticated, the client certificate is stored as an authentication cookie so that subsequent access does not require any user authentication as long as the client certificate remains present on the endpoint. 

# To configure client certificates as authentication cookies:

1. Prepare the certificate: 

a. Use a CA to sign the client certificate. 

b. Import the root CA certificate that signed the client certificate to FortiGate. 

c. Install the client certificate on all endpoints. 

2. In FortiOS, configure an authentication scheme to apply authentication against the local user database. 

```txt
config authentication scheme edit "test" set method basic set user-database "local-user-db" next end 
```

3. Configure an authentication rule to enable the client certificate to be cached. 

```txt
config authentication rule  
edit "test"  
set srcaddr "all"  
set ip-based disable  
set active-auth-method "test"  
set cert-auth-cookie enable  
next  
end 
```

4. Configure verification of the client certificate with the root CA. 

```ruby
config authentication setting
set user-cert-ca "root_ca"
end 
```

When the user accesses a resource, such as a web site, for the first time: 

1. The browser prompts the user for a client certificate. The user selects the certificate (client2.fortinet.com), and clicks OK. Then the endpoint device (IP address 10.1.100.59) presents the client certificate to FortiGate for verification. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/66d38e6c925356b71ddb1f15b7f8eaba4e82b59e813ad5b7d0e9b3bf0c846ffb.jpg)


2. Once the certificate verification passes, an authentication dialog box is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/d384cce1e6949f89fdfd6584bb1fa0dab687ef131a2bfbeb67a9897b132cbb8d.jpg)


3. The user enters their username and password to authenticate with FortiGate and successfully access the web site. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/9b7a792a443fa3e993105e72ac3b6c2cb7cb01935751b73da3a5187e1b939423.jpg)


FortiGate also logs the first access in the traffic log: 

9: date=2024-04-24 time=12:28:51 eventtime=1713918531092354265 tz="+1200" logid="0005000024" type $^ { \ast = }$ "traffic" subtype $=$ "ztna" level $\mathbf { \Psi } _ { \cdot } =$ "notice" vd $=$ "vdom1" srcip=10.1.100.59 srcport=63615 

```txt
srcintf="port2" srcintfrole="undefined" dstcountry="United States" srccountry="Reserved" dstip=142.251.33.69 dstport=443 dstintf="port3" dstintfrole="undefined" sessionid=51442 service="web" proxyapertype="http" proto=6 action="accept" policyid=10 policytype="proxy-policy" poluid="e272fe7e-00d2-51ef-5fe0-09d157495e71" duration=73 user="localhost" group="localhost" authserver="localhost" gatewayid=1 realserverid=1 vip="ztna" accessproxy="ztna" clientdevicemanageable="manageable" clientcert="yes" wanin=5734 rcvbyte=5734 wanout=1505 lanin=3226 sentbyte=3226 lanout=42588 appcat="unscanned" 
```

When the user accesses the resource from the same endpoint device for the second and subsequent times, FortiGate uses the cached authentication cookie to grant access, as long as the client certificate remains present on the endpoint. 

When the user has multiple endpoint devices with the same certificate installed, the certificate will match the cached authentication cookie on the FortiGate, and the user can access resources without additional authentication. 

This log shows a user accessing a website from a different PC (IP address 10.1.100.78) without needing to provide user credentials. 

```txt
2: date=2024-04-24 time=12:30:42 eventtime=1713918642320943415 tz="+1200" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="vdom1" srcip=10.1.100.78 srcport=63799
srcintf="port2" srcintfrole="undefined" dstcountry="United States" srccountry="Reserved"
dstip=142.251.33.69 dstport=443 dstintf="port3" dstintfrole="undefined" sessionid=51819
service="web" proxyapptype="http" proto=6 action="accept" policyid=10 policytype="proxy-policy"
poluuid="e272fe7e-00d2-51ef-5fe0-09d157495e71" duration=9 user="localhost" group="localhost"
gatewayid=1 realserverid=1 vip="ztna" accessproxy="ztna" clientdevicemanageable="manageable"
clientcert="yes" wanin=5737 rcvddbte=5737 wanout=1295 lanin=3102 sentbyte=3102 lanout=7651
appcat="unscanned" 
```

# LDAP servers

The following topics provide information about LDAP servers: 

l Configuring an LDAP server on page 3225 

l Enabling Active Directory recursive search on page 3229 

l Configuring LDAP dial-in using a member attribute on page 3230 

l Configuring wildcard admin accounts on page 3231 

l Configuring least privileges for LDAP admin account authentication in Active Directory on page 3233 

l Tracking users in each Active Directory LDAP group on page 3234 

l Tracking rolling historical records of LDAP user logins on page 3237 

l Configuring client certificate authentication on the LDAP server on page 3240 

# Configuring an LDAP server

FortiOS can be configured to use an LDAP server for authentication. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/74128b218a1e57c397795b385225d7d13c2c13c6a0ac7420e787ac7eb8b2f6b7.jpg)


When configuring an LDAP connection to an Active Directory server, an administrator must provide Active Directory user credentials. 

l To secure this connection, use LDAPS on both the Active Directory server and FortiGate. See relevant LDAPS information in this topic and Configuring client certificate authentication on the LDAP server on page 3240. 

l Apply the principle of least privilege. For the LDAP regular bind operation, do not use credentials that provide full administrative access to the Windows server when using credentials. See Configuring least privileges for LDAP admin account authentication in Active Directory on page 3233. 

# To configure an LDAP server on the FortiGate:

1. Go to User & Authentication $>$ LDAP Servers. 

2. Click Create New. 

3. Configure the following: 

<table><tr><td>Name</td><td>This connection name is for reference within the FortiGate only.</td></tr><tr><td>Server IP/Name</td><td>LDAP server IP address or FQDN resolvable by the FortiGate.</td></tr><tr><td>Server Port</td><td>By default, LDAP uses port 389 and LDAPs uses 636. Use this field to specify a custom port if necessary.</td></tr><tr><td>Common Name Identifier</td><td>Attribute field of the object in LDAP that the FortiGate uses to identify the connecting user. The identifier is case sensitive. Common attributes are: 
• cn (Common Name) 
• sAMAccountName (SAMAccountName) 
• uid (User ID)</td></tr><tr><td>Distinguished Name</td><td>Used to look up user account entries on the LDAP server. It reflects the hierarchy of LDAP database object classes above the CN identifier in which you are doing the lookup. 
Enter dc=COMPANY,dc=com to specify the root of the domain to include all objects. 
Enter ou=VPN-Users,dc=COMPANY,dc=com to look up users under a specific organization unit.</td></tr><tr><td>Exchange server</td><td>Enable to specify the exchange server connector to collect information about authenticated users from a corporate exchange server. See Exchange Server connector on page 4360 for more details.</td></tr><tr><td>Bind Type</td><td>Select one of the following options: 
• Simple: bind using simple password authentication using the client name. The LDAP server only looks up against the distinguished name (DN), but does not search on the subtree. 
• Anonymous: bind using an anonymous user, and search starting from the DN and recurse over the subtrees. Many LDAP servers do not allow this.</td></tr><tr><td></td><td>• Regular: bind using the username and password provided, and search starting from the DN and recurse over the subtrees.</td></tr><tr><td>Username</td><td>If using regular bind, enter a username with sufficient privileges to access the LDAP server. The following formats are supported: • username|administrator • administrator@domain • cn=administrator,cn=users,dc=domain,dc=com</td></tr><tr><td>Password</td><td>If using regular bind, enter the password associated with the username.</td></tr><tr><td>Secure Connection</td><td>Enable to apply security to the LDAP connection through STARTTLS or LDAPs.</td></tr><tr><td>Protocol</td><td>If Secure Connection is enabled, select STARTTLS or LDAPs. Selecting STARTTLS changes the port to 389 and selecting LDAPs changes the port to 636.</td></tr><tr><td>Certificate</td><td>Enable and select the root CA certificate so that the FortiGate will only accept a certificate from the LDAP server that is signed by this CA. The root CA certificate should be in the Remote CA Certificate store on the FortiGate. If this setting is not enabled (meaning that no certificate is chosen), the server certificate validation will not be performed even if Secure Connection is enabled. If the wrong certificate is chosen, which is not the issuing CA for the server certificate, then the LDAP connection will fail.</td></tr><tr><td>Server identity check</td><td>This check verifies the server domain or IP address against the server certificate. This option is enabled by default when Certificate is chosen and it is recommended to leave it enabled for a secure configuration.</td></tr><tr><td colspan="2">When specifying a secure connection, there are some considerations for the certificate used by LDAP to secure the connection. The FortiGate checks the certificate presented by the LDAP server for the IP address or FQDN as specified in the Server IP/Name field with the following logic: • If there is a Subject Alternative Name (SAN), it will ignore any Common Name (CN) value and look for a match in any of the SAN fields. • If there is no SAN, it will check the CN for a match.</td></tr></table>

4. Optionally, click Test User Credentials to ensure that the account has sufficient access rights. 

5. Click OK. 

The FortiGate checks the connection and updates the Connection Status. 

# To configure a secure connection to the LDAP server in the GUI:

1. Go to User & Authentication $>$ LDAP Servers. 

2. Click Create New. 

3. Configure the following: 

<table><tr><td>Name</td><td>LDAP-fortiad</td></tr><tr><td>Server IP/Name</td><td>10.88.0.1</td></tr><tr><td>Server Port</td><td>636</td></tr><tr><td>Common Name Identifier</td><td>sAMAccountName</td></tr><tr><td>Distinguished Name</td><td>dc=fortiad,dc=info</td></tr><tr><td>Exchange server</td><td>Disabled</td></tr><tr><td>Bind Type</td><td>Regular
Enter theUsername and Password for LDAP binding and lookup.</td></tr><tr><td>Secure Connection</td><td>Enabled
• Set Protocol to LDAPS.
• Enable Certificate and select the CA certificate to validate the server certificate.</td></tr><tr><td>Server identity check</td><td>Enable to verify the domain name or IP address against the server certificate.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/5b39736ad611cdc9a41690e25a2195d4b5bf82f63b7528f656bf034b4f3a4214.jpg)


4. Click Test Connectivity to verify the connection to the server. 

5. Click OK. 

To configure a secure connection to the LDAP server in the CLI: 

```txt
config user ldap edit "LDAP-fortiad" set server "10.88.0.1" set cnid "sAMAccountName" set dn "dc=fortiad,dc=info" set type regular set username "fortiad\Administrator" set password <password> set secure ldaps set ca-cert "CA_Cert_1" set port 636 
```

```txt
next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/9bc211545f88e4f2a83c58b5be3ef955461d518d98eda07cfdf3b6d3b937ebe7.jpg)


To account for dynamic IP address changes, such as those governed by SD-WAN rules, interface names can be used to define the source IP addresses in RADIUS, LDAP, and DNS configurations using the source-ip-interface command. See Implement the interface name as the source IP address in RADIUS, LDAP, and DNS configurations on page 336. 

# Enabling Active Directory recursive search

By default, nested groups (groups that are members or other groups) are not searched in Windows Active Directory (AD) LDAP servers because this can slow down the group membership search. There is an option in FortiOS to enable the searching of nested groups for user group memberships on AD LDAP servers. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/761f349c96a07b8779d45259d5fbe79900bb7775c9d4bf44884e9a78176a7730.jpg)


This option is not available for other LDAP servers, such as OpenLDAP-based servers. 

The default behavior does not include nested groups: 

```txt
config user ldap  
edit "ldap-ad"  
set server "10.1.100.131"  
set cnid "cn"  
set dn "dc=fortinet-fsso,dc=com"  
set type regular  
set username "cn=Administrator,cn=users,dc=fortinet-fsso,dc=com"  
set passwordXXXXXXXXXXXXXXX  
next  
end 
```

The default search results only show groups that have the user as member, and no groups that have groups as members: 

```javascript
diagnose test authserver ldapldap-ad nuser nuser authenticate 'nuser' against 'ldap-ad' succeeded! Group membership(s) - CN=nested3,OU=Testing,DC=Fortinet-FSSO,DC=COM CN=Domain Users,CN=Users,DC=Fortinet-FSSO,DC=COM 
```

# To enable recursive search to include nested groups in the results:

```txt
config user ldap  
edit "ldap-ad"  
set server "10.1.100.131"  
set cnid "cn"  
set dn "dc=fortinet-fssso,dc=com" 
```

```txt
set type regular   
set username "cn=Administrator,cn=users,dc=fortinet-fss0,dc=com"   
set password xxxxxxxxxxxxxxxxxxxxxx   
set search-type recursive   
next   
end 
```

The search results now include groups that have other groups as members: 

```javascript
diagnose test authserver ldapldap-ad nuser nuser authenticate 'nuser' against 'ldap-ad' succeeded! Group membership(s) - CN=nested3,OU=Testing,DC=Fortinet-FSSO,DC=COM CN=Domain Users,CN=Users,DC=Fortinet-FSSO,DC=COM CN=nested2,OU=Testing,DC=Fortinet-FSSO,DC=COM CN=nested1,OU=Testing,DC=Fortinet-FSSO,DC=COM 
```

The group nested3 is a member of the group nested2, which is a member of the group nested1. 

# Configuring LDAP dial-in using a member attribute

In this configuration, users defined in Microsoft AD can set up a VPN connection based on an attribute that is set to TRUE, instead of their user group. You can activate the Allow Dialin property in AD user properties, which sets the msNPAllowDialin attribute to TRUE. You can use this procedure for other member attributes as your system requires. 

This configuration consists of the following steps: 

1. Ensure that the AD server has the msNPAllowDialin attribute set to TRUE for the desired users. 

2. Configure user LDAP member attribute settings. 

3. Configure LDAP group settings. 

4. Ensure that you configured the settings correctly. 

# To configure user LDAP member attribute settings:

```batch
config user ldap  
edit "ldap_server"  
set server "192.168.201.3"  
set cnid "sAMAccountName"  
set dn "DC=fortilabanz, DC=com, DC=au"  
set type regular  
set username "fortigate@sample.com"  
set password ***  
set member-attr "msNPAllowDialin"  
next  
end 
```

# To configure LDAP group settings:

```txt
config user group edit "ldap_GRP" set member "ldap_server" config match edit 1 set server-name "ldap_server" set group-name "TRUE" next end next end 
```

# To ensure that you configured the settings correctly:

Users that are members of the ldap_grp user group should be able to authenticate. The following shows sample diagnose debug output when the Allow Dial-in attribute is set to TRUE: 

get_member_of_groups-Get the memberOf groups.   
get_member_of_groups- attr $\equiv$ 'msNPAllowDialin', found 1 values   
get_member_of_groups-val[0] $\equiv$ 'TRUE'   
fnbamd_ldap_get_result-Auth accepted   
fnbamd_ldap_get_result-Going to DONE state res $= 0$ fnbamd_auth_poll_ldap-Result for ldap svr 192.168.201.3 is SUCCESS   
fnbamd.auth_poll_ldap-Passed group matching 

If the attribute is not set to TRUE but is expected, you may see the following output: 

```txt
get_member_of_groups-Get the memberOf groups. get_member_of_groups- attr='msNPAllowDialin', found 1 values get_member_of_groups-val[0]='FALSE' fnbamd_ldap_get_result-Auth accepted fnbamd_ldap_get_result-Going to DONE state res=0 fnbamd_auth_poll_ldap-Result for ldap svr 192.168.201.3 is SUCCESS fnbamd.auth_poll_ldap-Failed group matching 
```

The difference between the two outputs is the last line, which shows passed or failed depending on whether the member attribute is set to the expected value. 

# Configuring wildcard admin accounts

To avoid setting up individual admin accounts in FortiOS, you can configure an admin account with the wildcard option enabled, allowing multiple remote admin accounts to match one local admin account. This way, multiple LDAP admin accounts can use one FortiOS admin account. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/b77494e82dd6ce14f4b5fd295a06d70c4c5bc534589967a0ab9bf133dba24074.jpg)


You can create one global wildcard system admin account or one wildcard system admin account for each VDOM but not both. 

# Benefits include:

l Fast configuration of the FortiOS admin account to work with your LDAP network, saving effort and avoiding potential errors incurred when setting up multiple admin accounts 

l Reduced ongoing maintenance. As long as LDAP users belong to the same group and you do not modify the wildcard admin account in FortiOS, you do not need to configure changes on the LDAP accounts. If you add or remove a user from the LDAP group, you do not need to perform changes in FortiOS. 

# Potential issues include:

l Multiple users may be logged in to the same account simultaneously. This may cause issues if both users make changes simultaneously. 

l Security is reduced since multiple users have login access to the same account, as opposed to an account for each user. 

Wildcard admin configuration also applies to RADIUS. If configuring for RADIUS, configure the RADIUS server and RADIUS user group instead of LDAP. When using the GUI, wildcard admin is the only remote admin account that does not require you to enter a password on account creation. That password is normally used when the remote authentication server is unavailable during authentication. 

This example uses default values where possible. If a specific value is not mentioned, the example sets it to its default value. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/e00da2ac090a27912b6ae2473d3e32a6c103f3c75272855afc9c14fc4954af21.jpg)


When configuring an LDAP connection to an Active Directory server, an administrator must provide Active Directory user credentials. To secure this connection, use LDAPS on both the Active Directory server and FortiGate. See Configuring an LDAP server on page 3225 and Configuring client certificate authentication on the LDAP server on page 3240. 

To secure RADIUS connections, consider using RADSEC over TLS. See Configuring a RADSEC client on page 3283. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/d44fae2689d58a5ad7d73722ce2c1fefb3ae326ea641cd91289a3da1c3a0bbe0.jpg)


You can configure an admin account in Active Directory for LDAP authentication to allow an admin to perform lookups and reset passwords without being a member of the Account Operators or Domain Administrators built-in groups. See Configuring least privileges for LDAP admin account authentication in Active Directory on page 3233. 

# To configure the LDAP server:

The important parts of this configuration are the username and group lines. The username is the domain administrator account. The group binding allows only the GRP group access. 

This example uses an example domain name. Configure as appropriate for your own network. 

```csv
config user ldap
edit "ldap_server"
set server "192.168.201.3"
set cnid "sAMAccountName"
set dn "DC=example,DC=com,DC=au"
set type regular
set username "CN=Administrator,CN=Users,DC=example,DC=COM" 
```

```txt
set password *  
set group-member-check group-object  
set group-object-filter (&amp;  
(objectcategory=group) member="CN=GRP,OU=training,DC=example,DC=COM")  
next  
end 
```

# To configure the user group and add the LDAP server:

```txt
config user group edit "ldap grp" set member "ldap_server" config match edit 1 set server-name "ldap_server" set group-name "CN=GRP,OU=training,DC=example,DC=COM" next end end end end 
```

# To configure the wildcard admin account:

```txt
config system admin  
edit "test"  
set remote-auth enable  
set accprofile "super_admin"  
set wildcard enable  
set remote-group "ldap_GRP"  
next  
end 
```

# Configuring least privileges for LDAP admin account authentication in Active Directory

An administrator should only have sufficient privileges for their role. In the case of LDAP admin bind, you can configure an admin account in Active Directory for LDAP authentication to allow an admin to perform lookups and reset passwords without being a member of the Account Operators or Domain Administrators built-in groups. 

For information about Active Directory, see the product documentation. 

# To configure account privileges for LDAP authentication in Active Directory:

1. In the Active Directory Users and Computers administrative console, right-click the Organizational Unit (OU) or the top-level domain you want to configure and select Delegate Control. 

2. In the Delegation of Control Wizard dialog, click Next. 

3. In the Users or Groups dialog, click Add... and search Active Directory for the users or groups. 

4. Click OK and then click Next. 

5. In the Tasks to Delegate dialog, select Create a custom task to delegate and click Next. 

6. Select Only the following objects in the folder and scroll to the bottom of the list. Select User objects and click Next. 

7. In the Permissions dialog, select General. 

8. From the Permissions list, select the following: 

l Change password 

l Reset password 

9. Clear the General checkbox and select Property-specific. 

10. From the Permissions list, select the following: 

l Write lockoutTime 

l Read lockoutTime 

l Write pwdLastSet 

l Read pwdLastSet 

l Write UserAccountControl 

l Read UserAccountControl 

11. Click Next then click Finish. 

# Tracking users in each Active Directory LDAP group

When LDAP users log on through firewall authentication, the active users per Active Directory LDAP group is counted and displayed in the Firewall Users widget and the CLI. 

# Example

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/569e427db8f4e8266bc9c613e483cc16ed1dd47b1a2ddc2698e2e447ee447fb7.jpg)


The Active Directory LDAP server, FORTINET-FSSO.com, is configured with two groups that contain two users each: group1 consists of users test1 and test3; group2 consists of users test2 and test4. 

# To configure AD LDAP user groups in the GUI:

1. Configure the Active Directory LDAP server, FORTINET-FSSO: 

a. Go to User & Authentication $>$ LDAP Servers and click Create New. 

b. Enter the following: 

<table><tr><td>Name</td><td>FORTINET-FSSO</td></tr><tr><td>Server IP/Name</td><td>10.1.100.131</td></tr><tr><td>Distinguished Name</td><td>dc=FORTINET-FSSO,dc=com</td></tr><tr><td>Bind Type</td><td>Regular</td></tr><tr><td>Username</td><td>cn=administrator,cn=users,dc=FORTINET-FSSO,dc=com</td></tr><tr><td>Password</td><td>Enter the password.</td></tr></table>

c. Click OK. 

2. Configure the LDAP user groups: 

a. Go to User & Authentication $>$ User Groups and click Create New. 

b. Enter the name, ldap1. 

c. In the Remote Groups table, click Add. The Add Group Match pane opens. 

d. For Remote Server, select FORTINET-FSSO. 

e. In the search box, enter group1, and select the result in the table. 

f. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/17d019175317b5e9809f11a71d2ee0960952d9f9419baec2d824784434b2a382.jpg)


g. Repeat these steps to configure ldap2 with the FORTINET-FSSO group2. 

h. Click OK. 

3. Configure a firewall policy with both LDAP groups: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

b. For Source, select ldap1 and ldap2. 

c. Configure the other settings as needed. 

d. Click OK. 

4. Get users test1 and test2 to log in. 

5. In FortiOS, go to Dashboard $>$ Assets & Identities and click the Firewall Users widget to expand to full screen view. 

Hover over a group in the User Group donut chart to view how many users are logged on from that group, and the number of users as a percentage of all logged on users. The chart shows that two users are logged in. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/3d1a92acd22146cb43cedc3afd76d2f1a377a6a219fa96c432ebe1c05d525792.jpg)


6. Get users test3 and test4 to log in, and refresh the Firewall Users widget. Each LDAP group has two users logged in, with a total of four active users. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/216dde70eceda7155c44f1439072c917fd78fc80f8181b5e28d7fbc38d3f1553.jpg)


7. Get user test2 to log out, and refresh the Firewall Users widget. There is a total of three active users, and the ldap2 group only has one user that is logged in. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/958d24f8bffe78564502fe3f0ea824a9b5d7c3ecfe688cc8be67d99e886311f8.jpg)


# To verify the user group count in the CLI:

# diagnose user-device-store user-count list <integer> 

# diagnose user-device-store user-count query <FQDN of AD group> 

# Tracking rolling historical records of LDAP user logins

Authenticated LDAP users can be tracked by logging the users' group memberships, logon timestamps, and logout timestamps into local files on a log disk over a rolling four-week period. The historical records can be queried from the CLI. This feature is only enabled on FortiGate models with a log disk. 

# To view active user logged information:

# diagnose user-device-store user-stats query <yyyy-mm-dd> <range_in_days> 

# Example

In this example, the FortiGate is configured with an explicit web proxy and an LDAP server. When an LDAP user is authenticated by an IP-based authentication method in WAD, the WAD user is considered to be in an active logon status. This WAD user is listed in the diagnose wad user list output. If the user is removed from WAD as an authenticated, such as when the IP-based authentication expires, then the user is considered to become inactive (logout status). The user is no longer listed in the diagnose wad user list output. 

The WAD user's group membership information and their logon and logout timestamps are written into local files on the FortiGate's disk. There is one log file for each day, and the FortiGate can maintain up to 28 log files over a rolling period of 28 days (four weeks). This means after 28 days with 28 files stored, on the 29th day, the first file will be removed and a new file will be created for the 29th day. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/5a5072bbfd53f9677c57ae182fd55aeb8740f9ca226a239c39798886c9c29b93.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/f375fb30bbdfddfda84aa7be9184159117a3390d486258501cc8a7073a18fb48.jpg)


This feature works on other configurations such as firewall authentication, transparent web proxy, ZTNA, and Agentless VPN where an LDAP server is used. 

# To configure the FortiGate:

1. Enable the explicit web proxy on port1: 

```txt
config system interface edit "port1" set explicit-web-proxy enable set explicit-ftp-proxy enable set snmp-index 3 next end 
```

2. Configure the LDAP server: 

```txt
config user ldap
edit "ldap-test"
set server "172.16.200.98"
set cnid "cn"
set dn "dc=fortinetqa,dc=local"
set type regular
set username "CN=root,CN=Users,DC=fortinetqa,DC=local"
set password*****
next
end 
```

3. Configure the authentication scheme: 

```txt
config authentication scheme edit "basic-ldap" set method basic set user-database "ldap-test" next end 
```

4. Configure the authentication rule: 

```shell
config authentication rule  
edit "basic-ldap"  
set srcaddr "all"  
set active-auth-method "basic-ldap"  
set web-portal disable  
next  
end 
```

5. Configure the user group: 

```batch
config user group edit "ldap-group" set member "ldap" "ldap-test" next end 
```

6. Configure the proxy policy: 

```txt
config firewall proxy-policy edit 1 set proxy explicit-web set.dstif "port3" set srcaddr "all" set dstaddr "all" set service "web" set action accept set schedule "always" set groups "ldap-group" set utm-status enable set ssl-ssh-profile "deep-custom" set av-profile "av" next end 
```

When users pass through the explicit proxy and log in and out through LDAP, their login and logout records will be logged to the disk. 

In this example, there are two LDAP users, test1 and test3, with the following activity: 

1. test3 logs on at 22:30:22 on February 23, 2022, then logs out at 22:31:09 on the same day. 

2. test1 logs on at 23:55:02 on February 23, 2022, then logs out at 00:05:02 on February 24, 2022. 

3. test3 logs on at 16:29:44 on February 24, 2022, then logs out at 16:39:44 on the same day. 

The logon and logout timestamp information, and the group membership information for users test1 and test3 will be logged into two local files on the log disk. 


To view the active user logged information for two days back from February 24, 2022:


```txt
# diagnose user-device-store user-stats query 2022-02-24 2   
Record #0: 'username' = 'test3' 'username' = 'CN=Domain Admins, CN=Users, DC=FORTINETQA, DC=local' 'username' = 'CN=FSSO, OU=QA, DC=FORTINETQA, DC=local' 'logon' = '2022-02-23 22:30:22' 'logout' = '2022-02-23 22:31:09'   
Record #1: 'username' = 'test1' 'username' = 'CN=Domain Admins, CN=Users, DC=FORTINETQA, DC=local' 'username' = 'CN=FSSO, OU=QA, DC=FORTINETQA, DC=local' 'GROUPS' = 'CN=mytest-grp, OU=QA, DC=FORTINETQA, DC=local' 'logon' = '2022-02-23 23:55:02'   
Record #2: 'username' = 'test1' 'username' = 'CN=Domain Admins, CN=Users, DC=FORTINETQA, DC=local' 'GROUPS' = 'CN=FSSO, OU=QA, DC=FORTINETQA, DC=local' 'GROUPS' = 'CN=mytest-grp, OU=QA, DC=FORTINETQA, DC=local' 'logon' = '2022-02-23 23:55:02' 'logout' = '2022-02-24 00:05:02' 
```

```txt
Record #3:  
'username' = 'test3'  
'groupname' = 'CN=Domain Admins, CN=Users, DC=FORTINETQA, DC=local'  
'groupname' = 'CN=FSSO, OU=QA, DC=FORTINETQA, DC=local'  
'logon' = '2022-02-24 16:29:44'  
'logout' = '2022-02-24 16:39:44'  
Returned 4 records. 
```

There is one record (logon) for test1 on 2022-02-23 because they remained active after midnight (until 00:05:02). There is another record for 2022-02-24 with logon and logout timestamps for test1. 

# Configuring client certificate authentication on the LDAP server

Administrators can configure a FortiGate client certificate in the LDAP server configuration when the FortiGate connects to an LDAPS server that requires client certificate authentication. 

```txt
config user ldap  
edit <ldap_server>  
set client-cert-auth {enable | disable}  
set client-cert <source>  
next  
end 
```

# Example

In this example, the FortiGate is configured as an explicit web proxy. It connects to the Windows AD server through LDAPS, where the Windows server requires a client certificate to connect. The client certificate is configured in the CLI. 

The endpoint PC connecting to the web server will first need to authenticate to the explicit web proxy before accessing the server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/ec8170cc1975aac0a2d93b75650991eae557d2177c63efbdeb503a97c762c6cc.jpg)


While this example demonstrates an LDAP client certificate for an explicit proxy configuration, LDAP client certificates can be used in firewall authentication, transparent proxy, ZTNA, and where ever LDAP configurations are used on the FortiGate. 

# To configure a client certificate on the LDAP server:

1. Enable the explicit web proxy on port2: 

```txt
config system interface edit "port2" set explicit-web-proxy enable next end 
```

2. Upload the client certificate to the FortiGate: 

```txt
config vpn certificate local  
edit "Zach"  
set password *****  
set private-key <private key>  
set certificate <certificate>  
next  
end 
```

3. Configure the LDAP server settings: 

```txt
config user ldap  
edit "ldap"  
set server "172.16.200.57"  
set server-identity-check disable  
set cnid "CN"  
set dn "CN=Users,DC=ftnt,DC=com"  
set secure ldap  
set port 636  
set client-cert-auth enable  
set client-cert "Zach"  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/46bf3c7300fef0d6f17ea77b329ea3aa812a2e2cd70986ff6450fb11d42d884b.jpg)


To ensure the proper operation of LDAPS authentication, make sure that the CA that signed the server certificate for the LDAPS server, typically a private CA, is trusted by the FortiGate by uploading the private CA certificate. This is especially important for an existing configuration where this was not previously done to ensure proper operation after upgrades. See CA certificate on page 3870. 

4. Configure the authentication scheme: 

```txt
config authentication scheme edit "1" set method basic set user-database "ldap" next end 
```

5. Configure the authentication rule: 

```txt
config authentication rule  
edit "1"  
set srcintf "port2"  
set srcaddr "all"  
set dstaddr "all"  
set active-auth-method "1"  
next  
end 
```

6. Configure the user group: 

```txt
config user group edit "test" set member "ldap" next end 
```

7. Configure the proxy policy with the user group: 

```txt
config firewall1 proxy-policy edit 1 set proxy explicit-web set dstintf"port3" set srcaddr "all" set dstaddr "all" set service "webproxy" set action accept set schedule "always" set srcaddr6 "all" set dstaddr6 "all" set groups "test" set utm-status enable set ssl-ssh-profile "deep-inspection-clone" set av-profile "av" next end 
```

# Testing and verification

When traffic from the endpoint PC matches a policy and triggers authentication, the FortiGate starts the LDAPS TLS connection handshake with the Windows AD. The LDAPS server requests a client certificate to identify the FortiGate as a client. The FortiGate provides a configured client certificate, issued to zach.com, to the LDAPS server. 

The following communication between the FortiGate and the LDAPS server shows the client certificate is sent by the FortiGate: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/3fa8a6bd56a07076111922ccabe89a242363c7f9c97b27283a2967243cc89d90.jpg)


# RADIUS servers

Remote Authentication and Dial-In User Service (RADIUS) is a broadly supported client-server protocol that provides centralized authentication, authorization, and accounting functions. RADIUS clients are built into gateways that allow access to networks such a VPN server, network access server (NAS), and a network switch or firewall that uses authentication. 

RADIUS servers use UDP packets to communicate with the RADIUS clients on the network to authenticate users before allowing them access to the network, authorize access to resources by appropriate users, and account or bill for those resources that are used. RADIUS servers are currently defined by RFC 2865 (RADIUS) and RFC 2866 (RADIUS Accounting), and listen on either UDP ports 1812 (authentication) and 1813 (accounting), or ports 1645 (authentication) and 1646 (accounting) requests. RADIUS servers exist for all major operating systems. 

The RADIUS server must be configured to accept the FortiGate as a client so it can use the authentication and accounting functions of the RADIUS server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/1724d0cf5d96b6774bc27188520c88405a4172943fd7d831a6ac821ebdf72d66.jpg)


To secure RADIUS connections, consider using RADSEC over TLS. See Configuring a RADSEC client on page 3283. 

RADIUS authentication with a FortiGate requires the following: 

l Configuring one or more RADIUS server profiles on the FortiGate. 

l Assigning the RADIUS server profile to a user or user group. 

l Applying the user or user group to a firewall policy. 

RADIUS authentication can be applied to many FortiGate functions, such as firewall authentication, SSL and IPsec VPNs, administrator profiles, ZTNA, explicit proxy, wireless, 802.1X, and more. 

The RADIUS server uses a shared secret key with MD5 hashing to encrypt information passed between RADIUS servers and clients. Typically, only user credentials are encrypted. Additional security can be configured through IPsec tunnels by placing the RADIUS server behind another VPN gateway. 

The following topics provide more information about RADIUS servers: 

l Configuring a RADIUS server on page 3244 

l Using multiple RADIUS servers on page 3247 

l RADIUS AVPs and VSAs on page 3250 

l RADIUS VSAs for captive portal redirects on page 3252 

l Restricting RADIUS user groups to match selective users on the RADIUS server on page 3254 

l Configuring RADIUS SSO authentication on page 3255 

l Trigger RADIUS authentication with DNS and ICMP queries on page 3261 

l RSA ACE (SecurID) servers on page 3264 

l Support for Okta RADIUS attributes filter-Id and class on page 3268 

l Sending multiple RADIUS attribute values in a single RADIUS Access-Request on page 3270 

l Traffic shaping based on dynamic RADIUS VSAs on page 3271 

l RADIUS Termination-Action AVP in wired and wireless scenarios on page 3279 

l Configuring a RADSEC client on page 3283 

l RADIUS integrated certificate authentication for Agentless VPN on page 3287 

# Configuring a RADIUS server

A RADIUS server can be configured in the GUI by going to User & Authentication $>$ RADIUS Servers, or in the CLI under config user radius. 

# Basic configuration

The following table summarizes the common RADIUS settings that can be configured in the GUI and CLI. 

<table><tr><td>GUI field</td><td>CLI setting</td><td>Description</td></tr><tr><td>Name</td><td>edit &lt;name&gt;</td><td>Define the RADIUS server object within FortiOS.</td></tr><tr><td>Authentication method</td><td>set auth-type {auto | mschap_v2 | mschap | chap | pap}</td><td>Specify the authentication method, or select Default/auto to negotiate PAP, MSCHAP_v2, and CHAP in that order.</td></tr><tr><td>NAS IP</td><td>set nas-ip &lt;IPv4_address&gt;</td><td>Optional setting, also known as Calling-Station-Id. Specify the IP address the FortiGate uses to communicate with the RADIUS server. If left unconfigured, the FortiGate will use the IP address of the interface that communicates with the RADIUS server.</td></tr><tr><td>Include in every user group</td><td>set all-usergroup {enable | disable}</td><td>Optional setting to add the RADIUS server to each user group.</td></tr><tr><td></td><td></td><td>This allows each user group to try and authenticate users against the RADIUS server if local authentication fails.</td></tr><tr><td colspan="3">Primary Server</td></tr><tr><td>IP/Name</td><td>set server &lt;string&gt;</td><td>Enter the IP address or resolvable FQDN of the RADIUS server.</td></tr><tr><td>Secret</td><td>set secret &lt;password&gt;</td><td>Enter the password used to connect to the RADIUS server.</td></tr></table>

There is an option in the GUI to configure a second server, and a third server can be configured in the CLI (see Using multiple RADIUS servers on page 3247). 

# Advanced settings

Advanced settings for RADIUS servers can be configured in the CLI. The following are some commonly used settings. 

To edit the port used to connect with the RADIUS server: 

```txt
config system global set radius-port <integer> end 
```

To edit the default setting for password encoding and username case sensitivity: 

```txt
config user radius edit <name> set password-encoding {auto | ISO-8859-1} set username-case-sensitive {enable | disable} next end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>password-encoding {auto | ISO-8859-1}</td><td>Set the password encoding to use the original encoding or ISO-8859-1 (default = auto). The auth-type must be auto or pap to change this setting.</td></tr><tr><td>username-case-sensitive {enable | disable}</td><td>Enable/disable case sensitive usernames (default = disable).</td></tr></table>

To configure different transport protocols: 

```txt
config user radius edit <name> 
```

```txt
set transport-protocol {udp | tcp | TLS} next end 
```

# Command

# Description

```txt
transport-protocol {udp | Set the type of transport protocol to use: tcp | TLS} ·udp:use UDP(default) ·tcp:use TCP,but no TLS security ·t1s:use TLS over TCP 
```


To configure a RADSEC client with TLS:


```tcl
config user radius  
edit <name>  
    set transport-protocol TLS  
    set ca-cert <string>  
    set client-cert <string>  
    set TLS-min-proto-version {default | SSLv3 | TLSv1 | TLSv1-1 | TLSv1-2}  
    set server-identity-check {enable | disable}  
next  
end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>ca-cert &lt;string&gt;</td><td>Set the CA certificate of server to trust under TLS.</td></tr><tr><td>client-cert &lt;string&gt;</td><td>Set the client certificate to use under TLS.</td></tr><tr><td>tls-min proto-version {default | SSLv3 | TLSv1 | TLSv1-1 | TLSv1-2}</td><td>Set the minimum supported protocol version for TLS connections: 
• default: follow the system global setting 
• SSLv3: use SSLv3 
• TLSv1: use TLSv1 
• TLSv1-1: use TLSv1.1 
• TLSv1-2: use TLSv1.2</td></tr><tr><td>server-identity-check {enable | disable}</td><td>Enable/disable RADIUS server identity check, which verifies the server domain name/IP address against the server certificate (default = enable).</td></tr></table>

For RADSEC over TLS example configuration, see Configuring a RADSEC client on page 3283. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/f216d3b9d9292dd237bce68104ad88ba445e73def299058fa1bd0aebf10c2df4.jpg)


It is best practice to enable RadSec over TLS whenever the FortiGate and RADIUS connection must pass through unencrypted transport. When using TCP and UDP transport modes, it is recommended to ensure the FortiGate and RADIUS connection passes through a trusted network or the connection passes through an encrypted tunnel over untrusted networks. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/f642e388a8257038bdc7b1ee0be24592fea58403ee0f7d73ae1520f6b3e78aa6.jpg)


To account for dynamic IP address changes, such as those governed by SD-WAN rules, interface names can be used to define the source IP addresses in RADIUS, LDAP, and DNS configurations using the source-ip-interface command. See Implement the interface name as the source IP address in RADIUS, LDAP, and DNS configurations on page 336. 

# RADIUS Connection

When using TCP or UDP as transport, it is possible for the RADIUS protocol to be compromised by the vulnerability described in CVE-2024-3596. In order to protect against this RADIUS vulnerability, as a RADIUS client, FortiGate will: 

1. Force the validation of message authenticator. 

2. Reject RADIUS response with unrecognized proxy-state attribute. 

Message authenticator checking is made mandatory under UDP/TCP. It is not mandatory when using TLS. 

Therefore, if FortiGate is using UDP/TCP mode without RADSEC, the RADIUS server should be patched to ensure the message authenticator attribute is used in its RADIUS messages. Check with your RADIUS server vendor for information about support for the message authenticator attribute. 

In the case that the RADIUS server cannot be immediately patched, you may optionally disable message authenticator checking from the CLI under your RADIUS server configurations: 

```html
config user radius edit <server> set require-message-authenticated disable next end 
```

The require-message-authenticator setting is enable by default. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/65bf2325e4eb7af93bbc344f5734a73a9bfd157fd23af748634aeddba661d2b3.jpg)


It is best practice to enable RadSec over TLS whenever the FortiGate and RADIUS connection must pass through unencrypted transport. When using TCP and UDP transport modes, it is recommended to ensure the FortiGate and RADIUS connection passes through a trusted network or the connection passes through an encrypted tunnel over untrusted networks. 

# Using multiple RADIUS servers

There are several ways to implement multiple RADIUS servers, and each has a different effect on user authentication. The three main options available are: 

l Add a second (or third) RADIUS server in the same profile. 

l Add a second RADIUS server profile, and add both to the same user group. 

l Use two RADIUS server profiles for two user groups (one for each). 

# Adding a second server in a RADIUS profile

A second RADIUS server can be configured in the same RADIUS profile so in the event the first RADIUS server does not respond, the second server can be checked. If the first RADIUS server responds with an Access-Reject, no further servers are queried. 

# To add a second server in a RADIUS profile:

1. Go to User & Authentication $>$ RADIUS Servers and click Create New. 

2. Enter the following: 

<table><tr><td>Name</td><td>RADIUS_with_2ndary</td></tr><tr><td>Authentication method</td><td>Default</td></tr><tr><td>Primary Server</td><td></td></tr><tr><td>IP/Name</td><td>1.1.1.1</td></tr><tr><td>Secret</td><td>Enter the password used to connect to the RADIUS server.</td></tr><tr><td>Secondary Server</td><td></td></tr><tr><td>IP/Name</td><td>2.2.2.2</td></tr><tr><td>Secret</td><td>Enter the password used to connect to the RADIUS server.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/60c67554cd4dde53771c107fe1f9da179fb81a1d1a508607bc9d12313e9aa6d0.jpg)


# 3. Click OK.

# Adding two RADIUS server profiles in the same user group

When two separate RADIUS profiles are added to a user group, the FortiGate sends an Access-Request simultaneously to both RADIUS servers, and authentication succeeds if either server sends back an Access-Accept. This example includes the settings from the previous example where one or more of the RADIUS server profiles has a secondary server configured.In this case, the secondary server in the RADIUS_ 

with_2ndary profile, 2.2.2.2, is only checked if the primary server of this profile times out and the fac_radius_ server profile does not return an Access-Accept. 

# To add two RADIUS server profiles in the same user group:

1. Go to User & Authentication $>$ RADIUS Servers, click Create New, and configure the RADIUS servers as needed (refer to the previous example). 

2. Go to User & Authentication $>$ User Groups and click Create New. 

3. Enter the following: 

<table><tr><td>Name</td><td>RADIUS_GROUP</td></tr><tr><td>Type</td><td>Firewall</td></tr></table>

4. In the Remote Groups table, click Add. 

5. Select RADIUS_with_2ndary and click OK. 

6. Click Add, select fac_radius_server, then click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/d27773db91a189564db84cd956545b8de24df0fd6cceee13915c55addd6c5716.jpg)


# 7. Click OK.

# Using separate RADIUS server profiles for separate user groups

In this example, the FortiGate first evaluates if the user belongs to the first listed group (radius_group) in the policy. If the user fails to authenticate to this group, then the FortiGate checks if the user can successfully authenticate to the second user group (radius_group_2). Refer to the first and second examples for detailed instructions. 

# To use separate RADIUS server profiles for separate user groups:

1. Configure the RADIUS server profiles: 

a. Go to User & Authentication $>$ RADIUS Servers and click Create New. 

b. Configure two RADIUS servers, fac_radius_server and RADIUS_with_2ndary, as needed (refer to the previous example). 

# 2. Configure the firewall groups:

a. Go to User & Authentication $>$ User Groups and click Create New. 

b. Configure two firewall groups, one named radius_group with remote server member fac_radius_ server, and one named radius_group_2 with remote server member RADIUS_with_2ndary (refer to the previous example). 

<table><tr><td>Group Name</td><td>Group Type</td><td>Members</td><td>Ref.</td></tr><tr><td>radius_group</td><td>Firewall</td><td>fac_radius_server</td><td>1</td></tr><tr><td>radius_group_2</td><td>Firewall</td><td>RADIUS_with_2ndary</td><td>1</td></tr></table>

# 3. Configure the firewall policy:

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

b. For Source, click User then select radius_group and radius_group_2. Click Address and select LAN address. 

c. Configure the other settings as needed. 

d. Click OK. 

<table><tr><td>Name</td><td>From</td><td>To</td><td>Source</td><td>Destination</td><td>Schedule</td><td>Service</td><td>Action</td><td>NAT</td></tr><tr><td>LAN to WAN</td><td>LAN (LAN)</td><td>WAN</td><td>radius_group
radius_group_2
LAN address</td><td>all</td><td>always</td><td>ALL</td><td>ACCEPT</td><td>Enabled</td></tr></table>

# RADIUS AVPs and VSAs

This topic describes RADIUS Attribute Value Pairs (AVPs) and Vendor-Specific Attributes (VSAs). 

# AVPs

RADIUS packets include a set of AVPs to identify information about the user, their location, and other information. The IETF defined a set of 255 standard attributes, which are well known and come in the form of Type, Length, Value (for more details, refer to RFC 2865). Of the standard 255, the FortiGate sends the following RADIUS attributes: 

<table><tr><td>RADIUS attribute number</td><td>Name</td><td>Description</td></tr><tr><td>1</td><td>User-Name</td><td>Name of the user being authenticated by the RADIUS server.</td></tr><tr><td>4</td><td>NAS-IP-Address</td><td>IP address of the network access server (NAS) that is requesting authentication. The NAS is the FortiGate.</td></tr><tr><td>8</td><td>Framed-IP-Address</td><td>IP address to be configured for the user, by sending the IP address of a user to the RADIUS server in the Access-Request packet.</td></tr><tr><td>25</td><td>Class</td><td>Used in accounting packets and requests for firewall, WiFi, and proxy authentication. The attribute is returned in the Access-Accept message and is added to all accounting packets.</td></tr><tr><td>26</td><td>Fortinet-VSA</td><td>See VSAs.</td></tr><tr><td>32</td><td>NAS-Identifier</td><td>Identifier or IP address of the NAS that is requesting authentication. The NAS is the FortiGate.</td></tr><tr><td>42</td><td>Acct-Input-Octets</td><td>Number of octets received from the port over the course of this service being provided. Used to charge the user for the amount of traffic they used.</td></tr><tr><td>43</td><td>Acct-Output-Octets</td><td>Number of octets sent to the port while delivering this service. Used to charge the user for the amount of traffic they used.</td></tr><tr><td>44</td><td>Acct-Session-Id</td><td>Unique number assigned to each start and stop record to make it easy to match them, and to eliminate duplicate records.</td></tr><tr><td>55</td><td>Event-Timestamp</td><td>Records the time that the event occurred on the NAS. The timestamp is measured in seconds since January 1, 1970 00:00 UTC. Before the Event-Timestamp attribute can be sent in a packet, make sure that the correct time is set on the FortiGate.</td></tr></table>

# VSAs

Some vendors want or need to send attributes that do not match any of the defined IETF attributes. This can be accomplished by using RADIUS attribute type 26, which allows a vendor to encapsulate their own specific attributes in this standard AVP. 

In order to support VSAs, the RADIUS server requires a dictionary to define the VSAs. This dictionary is typically supplied by the client or server vendor. 

The Fortinet RADIUS vendor ID is 12356 and contains the following attributes: 

<table><tr><td>Attribute name</td><td>Attribute number</td><td>Attribute value format</td></tr><tr><td>Fortinet-Group-Name</td><td>1</td><td>String</td></tr><tr><td>Fortinet-Client-IP-Address</td><td>2</td><td>IP address</td></tr><tr><td>Fortinet-Vdom-Name*</td><td>3</td><td>String</td></tr><tr><td>Fortinet-Client-IPv6-Address</td><td>4</td><td>Octets</td></tr><tr><td>Fortinet-Interface-Name</td><td>5</td><td>String</td></tr><tr><td>Fortinet-Access-Profile</td><td>6</td><td>String</td></tr><tr><td>Fortinet-SSID</td><td>7</td><td>String</td></tr><tr><td>Fortinet-AP-Name</td><td>8</td><td>String</td></tr><tr><td>Fortinet-FAC-Auth-Status</td><td>11</td><td>String</td></tr><tr><td>Fortinet-FAC-Token-ID</td><td>12</td><td>String</td></tr><tr><td>Fortinet-FAC-Challenge-Code</td><td>15</td><td>String</td></tr><tr><td>Fortinet-Webfilter-Category-Allow</td><td>16</td><td>String</td></tr><tr><td>Fortinet-Webfilter-Category-Block</td><td>17</td><td>Octets</td></tr><tr><td>Fortinet-Webfilter-Category-Monitor</td><td>18</td><td>Octets</td></tr><tr><td>Fortinet-AppCtrl-Category-Allow</td><td>19</td><td>Octets</td></tr><tr><td>Fortinet-AppCtrl-Category-Block</td><td>20</td><td>Octets</td></tr><tr><td>Fortinet-AppCtrl-Risk-Allow</td><td>21</td><td>Octets</td></tr><tr><td>Fortinet-AppCtrl-Risk-Block</td><td>22</td><td>Octets</td></tr><tr><td>Fortinet-WirelessController-Device-MAC</td><td>23</td><td>Ether</td></tr><tr><td>Fortinet-WirelessController-WTP-ID</td><td>24</td><td>String</td></tr><tr><td>Fortinet-WirelessController-Assoc-Time</td><td>25</td><td>Date</td></tr><tr><td>Fortinet-FortiWAN-AVPair</td><td>26</td><td>String</td></tr><tr><td>Fortinet-Captive-Portal-URL</td><td>27</td><td>String</td></tr><tr><td>Fortinet-FDD-Access-Profile</td><td>30</td><td>String</td></tr><tr><td>Fortinet-FDD-Trusted-Hosts</td><td>31</td><td>String</td></tr><tr><td>Fortinet-FDD-SPP-Name</td><td>32</td><td>String</td></tr><tr><td>Fortinet-FDD-Is-System-Admin</td><td>33</td><td>String</td></tr><tr><td>Fortinet-FDD-Is-SPP-Admin</td><td>34</td><td>String</td></tr><tr><td>Fortinet-FDD-SPP-Policy-Group</td><td>35</td><td>String</td></tr><tr><td>Fortinet-FDD-Allow-API-Access</td><td>36</td><td>String</td></tr><tr><td>Fortinet-Fpc-User-Role</td><td>40</td><td>String</td></tr><tr><td>Fortinet-Tenant-Identification</td><td>41</td><td>String</td></tr><tr><td>Fortinet-Host-Port-AVPair</td><td>42</td><td>String</td></tr><tr><td>Fortinet-PreShared-Key-Name</td><td>43</td><td>String</td></tr><tr><td>Fortinet-AS-Creditual-Hash</td><td>44</td><td>String</td></tr></table>


* For Fortinet-Vdom-Name, users can be tied to a specific VDOM on the FortiGate. Refer to the documentation provided by your RADIUS server for configuration details. 


# RADIUS VSAs for captive portal redirects

RADIUS Vendor-Specific Attributes (VSA) for captive portal redirects provide a smoother user experience during captive portal redirects, especially in environments where vendor-specific attributes are heavily used, such as corporate networks or public Wi-Fi hotspots. 

# To configure RADIUS VSA for captive portal redirects:

1. Configure a RADIUS user: 

```txt
config user radius edit "pc05" set server "172.16.200.55" set secret \*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* next end 
```

2. Add the user to a group: 

```txt
config user group edit "radius-group" set member "pc05" next end 
```

3. Configure the interface to use captive portal authentication and the group: 

```txt
config system interface edit "port2" set security-mode captive-portal set security-groups "radius-group" next end 
```

4. Configure the firewall policy: 

```txt
config firewall policy edit 1 set name "1" set srcintf "port2" set dstintf "mgmt" set action accept set srcaddr "all" set dstaddr "all" set schedule "always" set service "ALL" set utm-status enable set logtraffic all set nat enable next end 
```

5. To check the configuration, on a client PC: 

a. Use a browser to access a web server. 

b. Authenticate using RADIUS. 

c. Browse the redirect to https://www.fortinet.com. 

d. Check the list of authenticated users: 

```txt
diagnose firewallauthlist   
10.1.100.11,962341 src_mac:00:0c:29:61:d4:13 type:fw,id:0,duration:752,idled:2 expire:298,allow-idle:300 flag(10):radius server:pc05 packets:in8531out7654,bytes:in7972540out1104574 group_id:1 group_name: radius-group   
-----1listed,0 filtered------ 
```

# Restricting RADIUS user groups to match selective users on the RADIUS server

When a user group is configured in FortiOS to authenticate against a RADIUS server, it will allow any valid user account on the RADIUS server to match that user group. Sometimes you might want to specify which users on the RADIUS server should match a particular user group on the FortiGate. This can be accomplished using the RADIUS attribute value pair (AVP) 26, known as a Vendor-Specific Attribute (VSA). This attribute allows the Fortinet-Group-Name VSA to be included in the RADIUS response. In FortiOS, the user group must be configured to specifically match this group. 

In the following example, a RADIUS Network Policy Server (NPS) has been configured to have the Fortinet-Group-Name be IT, and assumes that the user group, RADIUS_IT has been created, which authenticates to the RADIUS_NPS server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/87f798785a75acf4d2fdb8ec633d47da517439a02a67fa42f8ad29c09d4a4502.jpg)


# To configure specific group matching in the GUI:

1. Go to User & Authentication $>$ User Groups and edit the RADIUS_IT group. 

2. In the Remote Groups table, select the RADIUS_NPS server and click Edit. The Add Group Match pane opens. 

3. For Groups, select Specify and enter the group name configured on the RADIUS server (IT). 

4. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/dfff002041cfdebe33876aba8adb7e6dbcb71a2c156ee8fd44cbab0b739e836d.jpg)


5. Click OK. 

To configure specific group matching in the CLI: 

```batch
config user group edit "RADIUS_IT" set member "RADIUS_NPS" config match edit 1 set server-name "RADIUS_NPS" set group-name "IT" next end next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/4882f01d6d200434af838f953146d14acdc400190381b6538c0ece5ce7a50258.jpg)


To change the matching back to any group, under config match, enter delete 1. Changing the group-name to "Any" will cause the FortiGate to match the Fortinet-Group-Name with the literal string, Any. 

# Configuring RADIUS SSO authentication

A common RADIUS SSO (RSSO) topology involves a medium-sized company network of users connecting to the Internet through the FortiGate and authenticating with a RADIUS server. The following describes how to configure FortiOS for this scenario. The example makes the following assumptions: 

l VDOMs are not enabled. 

l The super_admin account is used for all FortiGate configuration. 

l A RADIUS server is installed on a server or FortiAuthenticator and uses default attributes. 

l BGP is used for any dynamic routing. 

l You have configured authentication event logging under Log & Report. 

Example.com has an office with 20 users on the internal network who need access to the Internet. The office network is protected by a FortiGate-60C with access to the Internet through the wan1 interface, the user network on the internal interface, and all servers are on the DMZ interface. This includes an Ubuntu sever running FreeRADIUS. This example configures two users: 

<table><tr><td>User</td><td>Account</td></tr><tr><td>Pat Lee</td><td>plee@example.com</td></tr><tr><td>Kelly Green</td><td>kgreen@example.com</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/bc2c015ee2e52678fdd3d134e5f8abfbe343257da4b181c9959a72a95518176b.jpg)


Configuring this example consists of the following steps: 

1. Configure RADIUS. 

2. Configure FortiGate interfaces. 

3. Configure a RSSO agent. 

4. Create a RSSO user group. 

5. Configure security policies. 

6. Test the configuration. 

# To configure RADIUS:

Configuring RADIUS includes configuring a RADIUS server such as FreeRADIUS on user's computers and configuring users in the system. In this example, Pat and Kelly belong to the exampledotcom_employees group. After completing the configuration, you must start the RADIUS daemon. The users have a RADIUS client installed on their PCs that allow them to authenticate through the RADIUS server. 

For any problems installing FreeRADIUS, see the FreeRADIUS documentation. 

# To configure FortiGate interfaces:

You must define a DHCP server for the internal network, as this network type typically uses DHCP. The wan1 and dmz interfaces are assigned static IP addresses and do not need a DHCP server. The following table shows the FortiGate interfaces used in this example: 

<table><tr><td>Interface</td><td>Subnet</td><td>Act as DHCP server</td><td>Devices</td></tr><tr><td>wan1</td><td>172.20.120.141</td><td>No</td><td>Internet service provider</td></tr><tr><td>dmz</td><td>10.11.101.100</td><td>No</td><td>Servers including RADIUS server</td></tr><tr><td>internal</td><td>10.11.102.100</td><td>Yes: x.x.x.110-250</td><td>Internal user network</td></tr></table>

1. Go to Network > Interfaces. 

2. Edit wan1: 

<table><tr><td>Alias</td><td>Internet</td></tr><tr><td>Addressing Mode</td><td>Manual</td></tr><tr><td>IP/Network Mask</td><td>172.20.120.141/255.255.255.0</td></tr><tr><td>Administrative Access</td><td>HTTPS, SSH</td></tr><tr><td>Enable DHCP Server</td><td>Not selected</td></tr><tr><td>Comments</td><td>Internet</td></tr><tr><td>Administrative Status</td><td>Up</td></tr></table>

3. Click OK. 

4. Edit dmz: 

<table><tr><td>Alias</td><td>Servers</td></tr><tr><td>Addressing Mode</td><td>Manual</td></tr><tr><td>IP/Network Mask</td><td>10.11.101.100/255.255.255.0</td></tr><tr><td>Administrative Access</td><td>HTTPS, SSH, PING, SNMP</td></tr><tr><td>Enable DHCP Server</td><td>Not selected</td></tr><tr><td>Listen for RADIUS Accounting Messages</td><td>Select</td></tr><tr><td>Comments</td><td>Servers</td></tr><tr><td>Administrative Status</td><td>Up</td></tr></table>

5. Click OK. 

6. Edit internal: 

<table><tr><td>Alias</td><td>Internal network</td></tr><tr><td>Addressing Mode</td><td>Manual</td></tr><tr><td>IP/Network Mask</td><td>10.11.102.100/255.255.255.0</td></tr><tr><td>Administrative Access</td><td>HTTPS, SSH, PING</td></tr><tr><td>Enable DHCP Server</td><td>Select</td></tr><tr><td>Address Range</td><td>10.11.102.110 - 10.11.102.250</td></tr><tr><td>Netmask</td><td>255.255.255.0</td></tr><tr><td>Default Gateway</td><td>Same as Interface IP</td></tr></table>

Comments Internal network 

Administrative Status Up 

# To create a RADIUS SSO agent:

1. Go to Security Fabric $>$ External Connectors. 

2. Click Create New. 

3. Under Endpoint/Identity, select RADIUS Single Sign-On Agent. 

4. Enable Use RADIUS Shared Secret. Enter the RADIUS server's shared secret. 

5. Enable Send RADIUS Responses. Click OK. 

# To create a RADIUS SSO user group:

1. Go to User & Authentication $>$ User Groups. 

2. Click Create New. 

3. For Type, select RADIUS Single Sign-On (RSSO). 

4. In RADIUS Attribute Value, enter the name of the RADIUS user group that this local user group represents. 

5. Click OK. 

# Configuring security policies

The following security policies are required for RADIUS SSO: 

<table><tr><td>Sequence Number</td><td>From</td><td>To</td><td>Type</td><td>Schedule</td><td>Description</td></tr><tr><td>1</td><td>internal</td><td>wan1</td><td>RADIUS SSO</td><td>Business hours</td><td>Authentication outgoing user traffic</td></tr><tr><td>2</td><td>internal</td><td>wan1</td><td>Regular</td><td>Always</td><td>Allow essential network services and VoIP</td></tr><tr><td>3</td><td>dmz</td><td>wan1</td><td>Regular</td><td>Always</td><td>Allow servers to access the Internet</td></tr><tr><td>4</td><td>internal</td><td>dmz</td><td>Regular</td><td>Always</td><td>Allow users to access servers</td></tr><tr><td>5</td><td>any</td><td>any</td><td>Deny</td><td>Always</td><td>Implicit policy denying all traffic that has not been matched</td></tr></table>

You must place the RADIUS SSO policy at the top of the policy list so that it is matched first. The only exception to this is if you have a policy to deny access to a list of banned users. In this case, you must put that policy at the top so that the RADIUS SSO does not mistakenly match a banned user or IP address. 

You must configure lists before creating security policies. 

# Schedule

You must configure a business_hours schedule. You can configure a standard Monday to Friday 8 AM to 5 PM schedule, or whatever days and hours covers standard work hours at the company. 

# Address groups

You must configure the following address groups: 

<table><tr><td>Name</td><td>Interface</td><td>Address range included</td></tr><tr><td>internal_network</td><td>internal</td><td>10.11.102.110 to 10.11.102.250</td></tr><tr><td>company_servers</td><td>dmz</td><td>10.11.101.110 to 10.11.101.250</td></tr></table>

# Service groups

You must configure the service groups. The services listed are suggestions and you may include more or less as required: 

<table><tr><td>Name</td><td>Interface</td><td>Description of services to be included</td></tr><tr><td>essential_network-services</td><td>internal</td><td>Any network protocols required for normal network operation such as DNS, NTP, BGP</td></tr><tr><td>essential_server-services</td><td>dmz</td><td>All the protocols required by the company servers such as BGP, HTTP, HTTPS, FTP, IMAP, POP3, SMTP, IKE, SQL, MySQL, NTP, TRACEROUTE, SOCKs, and SNMP</td></tr><tr><td>user-services</td><td>internal</td><td>Any protocols required by users such as HTTP, HTTPS, FTP</td></tr></table>

The following security policy configurations are basic and only include logging and default AV and IPS. These policies allow or deny access to non-RADIUS SSO traffic. These are essential as network services including DNS, NTP, and FortiGuard require access to the Internet. 

# To configure security policies:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Click Create New. 

3. Configure the policy as follows, then click OK: 

<table><tr><td>Incoming Interface</td><td>Internal</td></tr><tr><td>Source Address</td><td>internal_network</td></tr><tr><td>Outgoing Interface</td><td>wan1</td></tr><tr><td>Destination Address</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>essential_network-services</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>NAT</td><td>ON</td></tr><tr><td>Security Profiles</td><td>ON: AntiVirus, IPS</td></tr><tr><td>Log Allowed Traffic</td><td>ON</td></tr><tr><td>Comments</td><td>Essential network services</td></tr></table>

4. Click Create New, and configure the new policy as follows, then click OK: 

<table><tr><td>Incoming Interface</td><td>dmz</td></tr><tr><td>Source Address</td><td>company_servers</td></tr><tr><td>Outgoing Interface</td><td>wan1</td></tr><tr><td>Destination Address</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>essential_server-services</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>NAT</td><td>ON</td></tr><tr><td>Security Profiles</td><td>ON: AntiVirus, IPS</td></tr><tr><td>Log Allowed Traffic</td><td>enable</td></tr><tr><td>Comments</td><td>Company servers accessing the Internet</td></tr></table>

5. Click Create New, and configure the new policy as follows, then click OK: 

<table><tr><td>Incoming Interface</td><td>Internal</td></tr><tr><td>Source Address</td><td>internal_network</td></tr><tr><td>Outgoing Interface</td><td>dmz</td></tr><tr><td>Destination Address</td><td>company_servers</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>all</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>NAT</td><td>ON</td></tr><tr><td>Security Profiles</td><td>ON: AntiVirus, IPS</td></tr><tr><td>Log Allowed Traffic</td><td>enable</td></tr><tr><td>Comments</td><td>Access company servers</td></tr></table>

6. Click Create New, and configure the RADIUS SSO policy as follows, then click OK. This policy allows access for members of specific RADIUS groups. 

<table><tr><td>Incoming Interface</td><td>Internal</td></tr><tr><td>Source Address</td><td>internal_network</td></tr><tr><td>Source User(s)</td><td>Select the user groups that you created for RSSO.</td></tr><tr><td>Outgoing Interface</td><td>wan1</td></tr><tr><td>Destination Address</td><td>all</td></tr><tr><td>Schedule</td><td>business_hours</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>NAT</td><td>ON</td></tr><tr><td>Security Profiles</td><td>ON: AntiVirus, Web Filter, IPS, and Email Filter. In each case, select the default profile.</td></tr></table>

7. Place the RSSO policy higher in the security policy list than more general policies for the same interfaces. Click OK. 

# To test the configuration:

Once configured, a user only needs to log in to their PC using their RADIUS account. After that, when they attempt to access the Internet, the FortiGate uses their session information to get their RADIUS information. Once the user is verified, they can access the website. 

1. The user logs on to their PC and tries to access the Internet. 

2. The FortiGate contacts the RADIUS server for the user's information. Once confirmed, the user can access the Internet. Each step generates logs that enable you to verify that each step succeeded. 

3. If a step does not succeed, confirm that your configuration is correct. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/d137e388cb3de3aa653bf1e9ec4addf34e29e6cc77ad506d18c97a7b98d0e788.jpg)


# Trigger RADIUS authentication with DNS and ICMP queries

DNS and ICMP queries can trigger RADIUS authentication. In some situations, a RADIUS client cannot trigger authentication with only HTTP, HTTPS, or Telnet traffic, such as VoIP gateways or servers. Without RADIUS authentication there is no RADIUS accounting, which can be required in some circumstances. 

In this example, a Client PC is used as a VoIP gateway. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/702d115fc0607cfe874c4f7a3e6eccb6e8da7930b918aea02c8d4a85861787a2.jpg)


# To configure FGT-B:

1. Configure a RADIUS user: 

```tcl
config user radius  
edit "FreeRADIUS"  
set server "172.18.60.203"  
set secret******************  
set acct-interim-interval 600  
set auth-type pap  
set password-renewal disable  
config accounting-server  
edit 1  
set status enable  
set server "172.18.60.203"  
set secret******************  
next  
end  
next 
```

2. Find the MAC address on the interface. In the RADIUS accounting start message it will be the Called-Station-Id. 

```txt
get hardware nic port10 | grep HW
Current_Hwaddr 80:80:2c:a3:50:f3
Permanent_Hwaddr 80:80:2c:a3:50:f3 
```

3. Add the RADIUS user to a group: 

```batch
config user group edit "remote-radius" set member "FreeRADIUS" next end 
```

4. Configure the interface: 

```txt
config system interface  
edit "port10"  
set vdom "root"  
set ip 10.1.100.8 255.255.255.0  
set allowaccess ping https ssh http telnet 
```

```tcl
set type physical   
set security-mode captive-portal   
set security-ip-auth-bypass enable   
set security-groups "remote-radius"   
set device-identification enable   
set snmp-index 12   
config ipv6 set ip6-address 2008::8/64 set ip6-allowaccess ping https http end next   
end 
```

5. Configure a policy: 

```txt
config firewall policy edit 1 set name "pol1" set srcintf "port10" set dstintf "port9" set action accept set srcaddr "all" set dstaddr "all" set schedule "always" set service "ALL" set utm-status enable set ssl-ssh-profile "custom-deep-inspection" set av-profile "default" set logtraffic all set nat enable set groups "remote-radius" set radius-ip-auth-bypass enable next end 
```

# To test the configuration:

1. Trigger RADIUS authentication on the Client PC using the ip-auth-bypass feature configured on the FortiGate. This can be done by either: 

l Pinging any external resource (ICMP query). 

l Connecting to an external webpage using an FQDN URL in a browser with an empty cache, which requires a new DNS query. 

The FortiGate will use the Client PC IP address as the credentials for authentication. If successful, this will be followed by a RADIUS accounting start message. 

2. On FGT-B, check the local firewall authentication list. 

The RADIUS user that is used for ip-auth-bypass is the IP address of the Client PC. The source MAC address is the MAC address of the Client PC. 

```txt
diagnose firewallauthlist 
```

```txt
10.1.100.188, 10.1.100.188  
src_mac: 00:0c:29:44:be:b9  
type: fw, id: 0, duration: 16, idled: 10  
expire: 284, allow-idle: 300, max-life: 2384  
flag(14): hard radius  
server: FreeRADIUS  
packets: in 4 out 5, bytes: in 1105 out 1044  
group_id: 5  
group_name: remote-radius  
----- 1 listed, 0 filtered ----- 
```

3. Check the RADIUS accounting start messages in the traffic between FGT-B and the RADIUS server. The MAC address of FGT-B is the Called-Station-Id, and the IP address of the Client PC is the User-Name. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/792733fda90c09f95610ee5173431622fbfb6db1365b57bacf36f0e5ba817882.jpg)


# RSA ACE (SecurID) servers

SecurID is a two-factor system produced by the company RSA that uses one-time password (OTP) authentication. This system consists of the following: 

l Portable tokens that users carry 

l RSA ACE/Server 

l Agent host (the FortiGate) 

When using SecurID, users carry a small device or "token" that generates and displays a pseudo-random password. According to RSA, each SecurID authenticator token has a unique 64-bit symmetric key that is combined with a powerful algorithm to generate a new code every 60 seconds. The token is timesynchronized with the SecurID RSA ACE/Server. 

The RSA ACE/Server is the SecurID system's management component. It stores and validates the information about the SecurID tokens allowed on your network. Alternately, the server can be an RSA SecurID 130 appliance. 

The agent host is the server on your network. In this case, this is the FortiGate, which intercepts user logon attempts. The agent host gathers the user ID and password entered from the SecurID token and sends the information to the RSA ACE/Server for validation. If valid, the RSA ACE/Server returns a reply indicating that it is a valid logon and FortiOS allows the user access to the network resources specified in the associated security policy. 

Configuring SecurID with FortiOS consists of the following: 

1. Configure the RSA and RADIUS servers to work with each other. See RSA server documentation. 

2. Do one of the following: 

a. Configure the RSA SecurID 130 appliance. 

b. Configure the FortiGate as an agent host on the RSA ACE/Server. 

3. Configure the RADIUS server in FortiOS. 

4. Create a SecurID user group. 

5. Create a SecurID user. 

6. Configure authentication with SecurID. 

The following instructions are based on RSA ACE/Server 5.1 and RSA SecurID 130 appliance. They assume that you have successfully completed all external RSA and RADIUS server configuration. 

In this example, the RSA server is on the internal network and has an IP address of 192.168.100.102. The FortiOS internal interface address is 192.168.100.3. The RADIUS shared secret is fortinet123, and the RADIUS server is at IP address 192.168.100.202. 

# To configure the RSA SecurID 130 appliance:

1. Log on to the SecurID IMS console. 

2. Go to RADIUS $>$ RADIUS clients, then select Add New. 

<table><tr><td colspan="2">RADIUS Client Basics</td></tr><tr><td>Client Name</td><td>FortiGate</td></tr><tr><td>Associated RSA Agent</td><td>FortiGate</td></tr><tr><td colspan="2">RADIUS Client Settings</td></tr><tr><td>IP Address</td><td>Enter the FortiOS internal interface. In this example, it is 192.168.100.3.</td></tr><tr><td>Make / Model</td><td>Select Standard Radius.</td></tr><tr><td>Shared Secret</td><td>Enter the RADIUS shared secret. In this example, it is fortinet123.</td></tr><tr><td>Accounting</td><td>Leave unselected.</td></tr><tr><td>Client Status</td><td>Leave unselected.</td></tr></table>

3. Configure your FortiGate as a SecurID client: 

4. Click Save. 

# To configure the FortiGate as an agent host on the RSA ACE/Server:

1. On the RSA ACE/Server, go to Start $>$ Programs $>$ RSA ACE/Server, then Database Administration - Host Mode. 

2. From the Agent Host menu, select Add Agent Host. 

3. Configure the following: 

<table><tr><td>Name</td><td>FortiGate</td></tr><tr><td>Network Address</td><td>Enter the FortiOS internal interface. In this example, it is 192.168.100.3.</td></tr><tr><td>Secondary Nodes</td><td>You can optionally enter other IP addresses that resolve to the FortiGate.</td></tr></table>

For more information, see the RSA ACE/Server documentation. 

# To configure the RADIUS server in FortiOS:

1. Go to User & Authentication $>$ RADIUS Servers, then click Create New. 

2. Configure the following: 

<table><tr><td>Name</td><td>RSA</td></tr><tr><td>Authentication method</td><td>Select Default.</td></tr><tr><td>Primary Server</td><td></td></tr><tr><td>IP/Name</td><td>192.168.100.102. You can click Test to ensure the IP address is correct and that FortiOS can contact the RADIUS server.</td></tr><tr><td>Secret</td><td>fortinet123</td></tr></table>

3. Click OK. 

# To create a SecurID user group:

1. Go to User & Authentication $>$ User Groups. Click Create New. 

2. Configure the following: 

<table><tr><td>Name</td><td>RSA_group</td></tr><tr><td>Type</td><td>Firewall</td></tr></table>

3. In Remote Groups, click Add, then select the RSA server. 

4. Click OK. 

# To create a SecurID user:

1. Go to User & Authentication $>$ User Definition. Click Create New. 

2. Configure the following: 

User Type 

Remote RADIUS User 

<table><tr><td>Type</td><td>woman</td></tr><tr><td>RADIUS Server</td><td>RSA</td></tr><tr><td>Contact Info</td><td>(Optional) Enter email or SMS information.</td></tr><tr><td>User Group</td><td>RSA_group</td></tr></table>

# 3. Click Create.

You can test the configuration by entering the diagnose test authserver radius RSA auto wloman 111111111 command. The series of 1s is the OTP that your RSA SecurID token generates that you enter for access. 

# Configuring authentication with SecurID

You can use the SecurID user group in several FortiOS features that authenticate by user group: 

l Security policy on page 3267 

l IPsec VPN XAuth on page 3268 

l PPTP VPN on page 3268 

l Agentless VPN 

Unless stated otherwise, the following examples use default values. 

# Security policy

The example creates a security policy that allows HTTP, FTP, and POP3 traffic from the internal interface to WAN1. If these interfaces are not available in FortiOS, substitute other similar interfaces. 

# To configure a security policy with SecurID authentication:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Click Create New. 

3. Configure the following: 

<table><tr><td>Incoming Interface</td><td>internal</td></tr><tr><td>Source Address</td><td>all</td></tr><tr><td>Source User(s)</td><td>RSA_group</td></tr><tr><td>Outgoing Interface</td><td>wan1</td></tr><tr><td>Destination Address</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>HTTP, FTP, POP3</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>NAT</td><td>On</td></tr><tr><td>Shared Shaper</td><td>If you want to limit traffic or guarantee minimum bandwidth for traffic that uses the SecurlD security policy, enable and use the default shaper, guarantee-100kbps.</td></tr><tr><td>Log Allowed Traffic</td><td>Enable if you want to generate usage reports on traffic that this policy has authenticated.</td></tr></table>

4. Click OK. 

# IPsec VPN XAuth

In VPN > IPsec Wizard, select the SecurID user group on the Authentication page. The SecurID user group members must enter their SecurID code to authenticate. 

# PPTP VPN

When configuring PPTP in the CLI, set usrgrp to the SecurID user group. 

# Agentless VPN

You must map the SecurID user group to the portal that will serve SecurID users and include the SecurID user group in the security policy's Source User(s) field. 

# To map the SecurID group to an Agentless VPN portal:

1. Go to VPN > Agentless VPN Settings. 

2. Under Authentication/Portal Mapping, click Create New. 

3. Configure the following: 

<table><tr><td>Users/Groups</td><td>RSA_group</td></tr><tr><td>Portal</td><td>Select the desired portal.</td></tr></table>

4. Click OK. 

# Support for Okta RADIUS attributes filter-Id and class

RADIUS user group membership information can be returned in the filter-Id (11) and class (25) attributes in RADIUS Access-Accept messages. The group membership information can be used for group matching in FortiGate user groups in firewall policies and for FortiGate wildcard administrators with remote RADIUS authentication. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/b41fa6d6bfc1f3d321753b86ba75a2d10bcf0c8f84674a7635f81ca930b290c2.jpg)


In this example, a FortiAuthenticator is used as the RADIUS server. A local RADIUS user on the FortiAuthenticator is configure with two groups in the filter-Id attribute: okta-group1 and okta-group2. 

# To create the RADIUS user and set the attribute type to override group information:

```batch
config user radius edit "FAC193" set server "10.1.100.189" set secret \*\*\*\*\*\*\* set group-override-attr-type filter-Id next end 
```

FortiOS will only use the configured filter-Id attribute, even if the RADIUS server sends group names in both class and filter-id attributes. To return group membership information from the class attribute instead, set group-override-attr-type to class. 

# To configure group match in the user group:

1. Go to User & Authentication $>$ User Groups. 

2. Click Create New. 

3. Enter a name for the group, and set Type to Firewall. 

4. In the Remote Groups table, click Add. 

5. Set Remote Server to the just created RADIUS server, FAC193. 

6. Set Groups to Specify, and enter the group name, okta-group2. The string must match the group name configured on the RADIUS server for the filter-Id attribute. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/935b62800c7e45a0e90e8d14e1061f3e3c17d7b921f14aa51e74b8958cd33cef.jpg)


7. Click OK. 

The remote server is added to the Remote Groups table. 

8. Click OK. 

9. Add the new user group to a firewall policy and generate traffic on the client PC that requires firewall authentication, such as connecting to an external web server. 

10. After authentication, on the FortiGate, verify that traffic is authorized in the traffic log: 

a. Go to Log & Report $>$ Forward Traffic. 

b. Verify that the traffic was authorized. 

# To use the remote user group with group match in a system wildcard administrator configuration:

1. Go to System $>$ Administrators. 

2. Edit an existing administrator, or create a new one. 

3. Set Type to Match all users in a remote server group. 

4. Set Remote User Group to the remote server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/f075c7e2c74a8682fb3f3e35bc5c1e698f14c516eb4e6d5e80896beacd08713d.jpg)


5. Configure the remaining settings as required. 

6. Click OK. 

7. Log in to the FortiGate using the remote user credentials on the RADIUS server. If the correct group name is returned in the filter-Id attribute, administrative access is allowed. 

# Sending multiple RADIUS attribute values in a single RADIUS Access-Request

A managed FortiSwitch can be configured to send multiple RADIUS attribute values in a single RADIUS Access-Request. This option is configured per RADIUS user, and is set to none by default. 

The available service type options are: 

<table><tr><td>login</td><td>User should be connected to a host.</td></tr><tr><td>framed</td><td>User use Framed Protocol.</td></tr><tr><td>callback-login</td><td>User disconnected and called back.</td></tr><tr><td>callback-framed</td><td>User disconnected and called back, then a Framed Protocol.</td></tr><tr><td>outbound</td><td>User granted access to outgoing devices.</td></tr><tr><td>administrative</td><td>User granted access to the administrative unsigned interface.</td></tr><tr><td>nas-prompt</td><td>User provided a command prompt on the NAS.</td></tr><tr><td>authENTICate-only</td><td>Authentication requested, and no authentication information needs to be returned.</td></tr><tr><td>callback-nas-prompt</td><td>User disconnected and called back, then provided a command prompt.</td></tr><tr><td>call-check</td><td>Used by the NAS in an Access-Request packet, Access-Accept to answer the call.</td></tr><tr><td>callback-administrative</td><td>User disconnected and called back, granted access to the admin unsigned interface.</td></tr></table>

To configure a managed FortiSwitch to the RADIUS attributes login, framed, and authenticate-only all at the same time: 

```txt
config user radius edit "Radius Servers" set switch-controller-service-type login framed authenticate-only next end 
```

# Traffic shaping based on dynamic RADIUS VSAs

A FortiGate can use the WISPr-Bandwidth-Max-Down and WISPr-Bandwidth-Max-Up dynamic RADIUS VSAs (vendor-specific attributes) to control the traffic rates permitted for a certain device. The FortiGate can apply different traffic shaping to different users who authenticate with RADIUS based on the returned RADIUS VSA values. When the same user logs in from an additional device, the RADIUS server will send a CoA (change of authorization) message to update the bandwidth values to 1/N of the total values, where N is the number of logged in devices from the same user. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/86f13faac40747818fed5a93326b8f4616d61031ae6b6496fd1574c0ee468bad.jpg)


This feature is not supported on NP hardware. NP offloading is automatically disabled on the policy if this feature is enabled. 

When a user logs in to two devices through RADIUS authentication. The authentication and authorization flow is as follows: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/4bebcc36b0d8bfb7bb3254fb7cd245821ad7861cdddb79223400dd410e094c20.jpg)


1. The user logs in to a device and the authentication is sent to the FortiGate. 

2. The FortiGate sends the Access-Request message to the RADIUS server. 

3. The RADIUS server sends the Access-Accept message to the FortiGate. The server also returns the WISPr-Bandwidth-Max-Up and WISPr-Bandwidth-Max-Down VSAs. 

4. Based on the VSA values, the FortiGate applies traffic shaping for the upload and download speeds based on its IP. 

5. The user logs in to a second device and the authentication is sent to the FortiGate. 

6. The FortiGate sends the Access-Request message to the RADIUS server. 

7. The RADIUS server sends the Access-Accept message to the FortiGate. The server also returns the WISPr-Bandwidth-Max-Up and WISPr-Bandwidth-Max-Down VSAs at half the value from the first device. 

8. Based on the VSA values, the FortiGate applies traffic shaping for the upload and download speeds on the second device based on its IP. 

9. The RADIUS server sends a CoA message and returns WISPr-Bandwidth-Max-Up and WISPr-Bandwidth-Max-Down VSAs for the first device at half the value. 

10. Based on the VSA values, the FortiGate updates traffic shaping for the upload and download speeds on the first device based on its IP. 

# Example

In this example, the FortiGate is configured to dynamically shape user traffic based on the WISPr-Bandwidth-Max-Up and WISPr-Bandwidth-Max-Down VSAs returned by the RADIUS server when the user logs in through firewall authentication. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/3eaf4b69600f211a9a77a82c6b971f41494858846ac0fcb2ec7c8db3ecdac01c.jpg)


# To configure traffic shaping based on dynamic RADIUS VSAs:

1. Configure the RADIUS server users file to identify WISPr-Bandwidth-Max-Up and WISPr-Bandwidth-Max-Down: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/15a7f658c9164addcc44e4265101bcdc68a64c96dbd57d3189e5c6e506723325.jpg)


The WISPr-Bandwidth is measured in bps, and the FortiOS dynamic shaper is measured in Bps. 

WISPr-Bandwidth-Max-Up $= 1004857$ WISPr-Bandwidth-Max-Down $= 504857$ 

2. In FortiOS, configure the RADIUS server: 

```txt
config user radius  
edit "rad1"  
set server "172.16.200.44"  
set secret ***  
set radius-coa enable 
```

```txt
set acct-all-servers enable   
config accounting-server edit 1 set status enable set server "172.16.200.44" set secret \*\*\*\*\*\*\*\*\* next end next end 
```

3. Configure the RADIUS user group: 

```txt
config user group edit "group_radius" set member "rad1" next end 
```

4. Configure the firewall policy with dynamic shaping and the RADIUS group: 

```txt
config firewall policy  
edit 2  
set srcintf "port2"  
set dstintf "wan1"  
set srcaddr "all"  
set dstaddr "all"  
set srcaddr6 "all6"  
set dstaddr6 "all6"  
set action accept  
set schedule "always"  
set service "ALL"  
set dynamic-shaping enable  
set groups "group_radius"  
set nat enable  
next  
end 
```

# Verification

After a client PC is authenticated by the RADIUS server, dynamic shaping is applied to the client based on the IP address. 

Use the following commands to monitor the dynamic shaper: 

```txt
diagnose firewallshaperdynamic-shaperstats 
```

```txt
diagnose firewallshaperdynamic-shaperlist{ip|ipv6|user} <addressor username> 
```

# Use case 1

User1 is paying for rate plan A that limits their maximum bandwidth to 10 Mbps download and 5 Mbps upload. User2 is paying for rate plan B that limits their maximum bandwidth to 5 Mbps download and 5 Mbps upload. The speeds in both plans are provided by best effort, so there is no guaranteed minimum bandwidth. 

User1 logs in to pc1 with RADIUS authentication and IP-based dynamic shaping is applied. User2 logs in to pc2 with RADIUS authentication and IP-based dynamic shaping is applied. 

# To verify the dynamic shaping:

1. On pc1, verify the bandwidth and transfer speed: 

root@pc1:~#iperf-c 172.16.200.44 -u -t 25 -b 20M   
Client connecting to 172.16.200.44, UDP port 5001   
Sending 1470 byte datagrams   
UDP buffer size: 208 KByte (default)   
[3] local 10.1.100.11 port 50510 connected with 172.16.200.44 port 5001 [ID] Interval Transfer Bandwidth [3] 0.0-25.0 sec 59.6 MBytes 20.0 Mbits/sec [3] Sent 42518 datagrams   
[3] Server Report:   
[3] 0.0-25.3 sec 30.1 MBytes 9.99 Mbits/sec 15.651 ms 21058/42518 $(50\%)$ 

2. On pc2, verify the bandwidth and transfer speed: 

root@pc2:\~#iperf-c172.16.200.44-u-t25-b20M   
Client connecting to 172.16.200.44, UDP port 5001   
Sending 1470 byte datagrams   
UDP buffer size: 208 KByte (default)   
[3] local 10.1.100.22 port 52814 connected with 172.16.200.44 port 5001 [ID]Interval Transfer Bandwidth [3] 0.0-25.0 sec 59.6 MBytes 20.0 Mbits/sec [3] Sent 42518 datagrams   
[3] Server Report:   
[3] 0.0-25.3 sec 15.1 MBytes 5.03 Mbits/sec 15.652 ms 31710/42514 $(75\%)$ 

3. In FortiOS, check the authentication list: 

```csv
diagnose firewallauth list   
10.1.100.11，test-shaper1 src_mac: \*\*::\*\*::\*\*::\*\* type:fw,id:0,duration:38,idled:16 expire:562 flag(814):hard radius no_idle server:rad1 packets:in 8207 out 3999,bytes: in 12306164 out 226963 group_id:3 
```

```txt
group_name: group_radius  
10.1.100.22, test-shaper2  
src_mac: **:**:**:**:**:** type: fw, id: 0, duration: 24, idled: 24 expire: 156, max-life: 35976 flag(814): hard radius no Idle server: rad1 packets: in 0 out 5, bytes: in 0 out 300 group_id: 3 group_name: group_radius  
---- 2 listed, 0 filtered ---- 
```


4. Check the dynamic shaper list:


```txt
# diagnose firewall shaper dynamic-shaper list  
addr:10.1.100.11  
bandwidth(original-reply):1250000Bps/625000Bps  
current bandwidth(original-reply):1237072Bps/0Bps  
allow packets(original-reply):38524/14  
allow bytes(original-reply):55270378/11285  
drop packets(original-reply):10136/0  
drop bytes(original-reply):13516198/0  
life:441  
idle:0/40  
idle time limit:600s  
addr:10.1.100.22  
bandwidth(original-reply):625000Bps/625000Bps  
current bandwidth(original-reply):622909Bps/0Bps  
allow packets(original-reply):3232/3  
allow bytes(original-reply):4841536/243  
drop packets(original-reply):2753/0  
drop bytes(original-reply):4123994/0  
life:10  
idle:0/10  
idle time limit:36000s 
```


5. Check the session list:


```txt
# diagnose sys session list  
session info: proto=6 proto_state=05 duration=3 expire=116 timeout=3600 flags=00000004  
socktype=4 sockport=10001 avidx=0 use=4  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/0  
state=redir log local may_dirty auth dst-vis f00 dynamic_shaping  
statistic(bytes/packets/allow_err): org=0/0/0 reply=638/4/1 tuples=2  
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 185/1  
origin->sink: org pre->post, reply pre->post dev=20->17/17->20 gwy=172.16.200.44/0.0.0.0  
hook=pre dir=org act=noop 10.1.100.22:35561->172.16.200.44:80(0.0.0.0:0)  
hook=post dir-reply act=noop 172.16.200.44:80->10.1.100.22:35561(0.0.0.0:0) 
```

pos/(before,after) 0/(0,0), 0/(0,0)  
src_mac $=^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}):$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{*}$ : $^{*}$ ):  
misc=0 policy_id=2 auth_info=0 chk_client_info=0 vd=1  
serial=0005994d tos=ff/ff app_list=0 app=0 url_cat=0  
sdwan_mbr_seq=0 sdwan_service_id=0  
rpdb_link_id=00000000 rpdb_svc_id=0 ngfwid=n/a  
npu_state=0x000001 no_offload  
no_ofld_reason: redirect-to-av auth disabled-by-policy  
session info: proto=6 proto_state=05 duration=122 expire=38 timeout=3600 flags=00000000  
socktype=0 sockport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255  
user=*test-shaper1 auth_server=*rad1 state=*log may_dirty authored f00 dynamic_shaping acct-ext  
statistic(bytes/packets/allow_err): org=383611/6604/1 reply=26382470/17592/1 tuples=2  
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0  
origin->sink: org pre->post, reply pre->post dev=20->17/17->20 gwy=172.16.200.44/10.2.2.1  
hook=post dir=org act=snat 10.1.100.11:54140->172.16.200.44:80(172.16.200.2:54140)  
hook=*pre dir=*reply act=dnat 172.16.200.44:80->172.16.200.2:54140(10.1.100.11:54140)  
pos/(before,after) 0/(0,0), 0/(0,0)  
src_mac $=^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}:$ : $^{**}$ ):  
misc=0 policy_id=2 auth_info=3 chk_client_info=0 vd=1  
serial=000598c5 tos=ff/ff app_list=0 app=0 url_cat=0  
sdwan_mbr_seq=0 sdwan_service_id=0  
rpdb_link_id=00000000 rpdb_svc_id=0 ngfwid=n/a  
npu_state=0x00001 no_offload  
no_ofld_reason: disabled-by-policy  
total session 2 

6. Check the policy traffic: 

# diagnose firewall iprope list 100004   
policy index $= 2$ uuid_idx $\coloneqq$ 60 action $\equiv$ accept   
flag (8052128): redir auth nat nids_raw master use_src pol.stats   
flag2 (4030): fw wsso resolve_sso   
flag3 (200000b0): !sp link-local best-route dynamic-shaping   
schedule(always)   
cos_fwd $= 255$ cos_rev $= 255$ group $\coloneqq$ 00100004 av $\coloneqq$ 00004e20 au $\coloneqq$ 00000003 split $\coloneqq$ 0000000   
host $\coloneqq$ 1 chk_client_info $\coloneqq$ 0x1 app_list $\coloneqq$ 0 ips_view $\coloneqq$ 0 misc $\coloneqq$ 0   
zone(1): 20 -> zone(1): 17   
source(1): 0.0.0.0-255.255.255.255, uuid_idx $= 32$ dest(1): 0.0.0.0-255.255.255.255, uuid_idx $= 32$ user group(1): 3   
service(1): [O:OxO:O/ (O,65535)->(O,65535)] helper:auto 

# Use case 2

A user logs in to a device (pc1, 10.1.100.11 ) and has a maximum bandwidth of 10 Mbps download and 5 Mbps upload. The same user logs in to a second device (pc2, 10.1.100.22) and the RADIUS server sends a CoA request with the WISPr-Bandwidth-Max to pc1. The maximum bandwidth on pc1 changes to 5 Mbps download and 2.5Mbps upload. On pc2, the maximum bandwidth is also 5 Mbps download and 2.5Mbps upload. 

When the user logs out from pc1, the RADIUS server sends CoA request with the new WISPr-Bandwidth-Max for pc2. The FortiGate updates the authentication user list and dynamic shaper for pc2. The maximum bandwidth on pc2 changes to 10 Mbps download and 5 Mbps upload. 

# To verify the dynamic shaping:

1. Check the dynamic shaper list after the user logs in to pc1: 

```txt
# diagnose firewall shaper dynamic-shaper list
addr: 10.1.100.11
bandwidth(original-reply): 1250000 Bps/625000 Bps
current bandwidth(original-reply): 0 Bps/0 Bps
allow packets(original-reply): 0/3
allow bytes(original-reply): 0/243
drop packets(original-reply): 0/0
drop bytes(original-reply): 0/0
life: 491
idle: 4/4
idle time limit: 86400 s 
```

2. Check the dynamic shaper list after the user logs in to pc2: 

```txt
diagnose firewallshaperdynamic-shaperlist   
addr:10.1.100.11   
bandwidth(original-reply):625000Bps/312500Bps   
currentbandwidth(original-reply):0Bps/0Bps   
allow packets(original-reply):0/0   
allow bytes(original-reply):0/0   
drop packets(original-reply):0/0   
drop bytes(original-reply):0/0   
life:652   
idle:5/5   
idle time limit:600s   
addr:10.1.100.22   
bandwidth(original-reply):625000Bps/312500Bps   
currentbandwidth(original-reply):0Bps/0Bps   
allow packets(original-reply):0/3   
allow bytes(original-reply):0/243   
drop packets(original-reply):0/0   
drop bytes(original-reply):0/0   
life:3   
idle:3/3   
idle time limit:86400s 
```


3. Check the authentication list:


```txt
diagnose firewallauthlist   
10.1.100.11, test src_mac: \*\*\*\*\*\*\*\*\*\*\*\* type:fw,id:0,duration:171,idled:11 expire:589,max-life:589 flag(814):hard radius no_idle server: rad1 packets: in 0 out 0,bytes: in 0 out 0 group_id:15 group_name:group_radius   
10.1.100.22, test src_mac: \*\*\*\*\*\*\*\*\*\*\*\*\* type:fw,id:0,duration:9,idled:9 expire:86391 flag(814):hard radius no_idle server: rad1 packets: in 0 out 0,bytes: in 0 out 0 group_id:15 group_name: group_radius   
-----2listed,0 filtered------ 
```


4. Check the dynamic shaper list after the user logs out from pc1:


```txt
diagnose firewallshaperdynamic-shaperlist   
addr:10.1.100.22   
bandwidth(original-reply):1250000Bps/625000Bps   
currentbandwidth(original-reply):0Bps/0Bps   
allow packets(original-reply):0/0   
allowbytes(original-reply):0/0   
drop packets(original-reply):0/0   
drop bytes(original-reply):0/0   
life:414   
idle:9/9   
idle time limit:600s 
```


5. Check the authentication list again:


```txt
# diagnose firewall auth list
10.1.100.22, test
    src_mac: **:**:**:**:**
type: fw, id: 0, duration: 453, idled: 49
expire: 551, max-life: 551
flag(814): hard radius no Idle
server: rad1
packets: in 0 out 0, bytes: in 0 out 0
group_id: 15
group_name: group_radius
---- 1 listed, 0 filtered ---- 
```

# RADIUS Termination-Action AVP in wired and wireless scenarios

When authenticating with RADIUS in a wired or wireless scenario, the FortiGate can support proper handling of the Termination-Action AVP. 

In a wired scenario, a hardware switch configured with 802.1X security authentication can read the Termination-Action attribute value from the RADIUS Access-Accept response. If the Termination-Action is 1, the FortiGate will initiate re-authentication when the session time has expired. During re-authentication, the port stays authorized. If the Termination-Action is 0, the session will be terminated. 

In a wireless scenario, when a virtual AP is configured with WPA2-Enterprise security with RADIUS and has CoA enabled, it processes the RADIUS CoA request immediately upon receiving it and re-authenticates when the Termination-Action is 1. 

# Wired example

This example has a FortiGate configured with a hardware switch with two ports: port3 and port5. The hardware switch is enabled with 802.1X security and assigned to a RADIUS user group. Upon a successful authentication, the RADIUS server responds with an Access-Accept containing the authentication Session-Timeout and Termination-Action attributes. In this example, the Termination-Action value is 1, which informs the client to re-authenticate when the session time expires. During this time, the FortiGate keeps the client/port authorized while it initiates the re-authentication with the RADIUS server. 

The message exchange is as follows: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/a301db3800c97d637b0e9fb5c0df1c90a35bf6758c7fcf98c9ce152363d68828.jpg)


# To configure the RADIUS server and the FortiGate to handle the Termination-Action AVP:

1. On the RADIUS server, configure the Termination-Action AVP with the value RADIUS-Request (1) to indicate that re-authentication should occur upon expiration of the Session-Time. 

2. On the FortiGate, configure the RADIUS server: 

```tcl
config user radius  
edit "rad1"  
set server "172.18.60.203"  
set secret ENC******************  
set radius-coa enable  
config accounting-server  
edit 1  
set status enable  
set server "172.18.60.203"  
set secret ENC******************  
next  
end  
next 
```

3. Configure the RADIUS user group: 

```txt
config user group edit "group_radius" set member "rad1" next end 
```

4. Configure the hardware switch with 802.1X enabled. 

a. Configure the virtual switch settings: 

```txt
config system virtual-switch edit hw2 set physical-switch "sw0" config port edit port3 next edit port5 next end next end 
```

b. Configure the interface settings: 

```txt
config system interface edit hw2 set vdom vdom1 set ip 6.6.6.1 255.255.255.0 set allowaccess ping https ssh set stp enable set security-mode 802.1X set security-groups "group_radius" next end 
```

WARNING: Changing 802.1X could interrupt network connectivity on affected interfaces. Do you want to continue? (y/n)y 

5. On the client device, initiate 802.1X authentication, then verify that the switch port shows as authorized: 

```txt
diagnose sys 802-1x status  
Virtual switch 'hw2' (default mode) 802.1x member status:  
port3: Link up, 802.1X state: unauthorized  
port5: Link up, 802.1X state: authorized 
```

6. After successful authentication, wait for the session to timeout. 

7. The FortiGate will keep the 802.1X port authenticated, and initiate re-authentication with the same Acct-Session-Id to the RADIUS server. The 802.1X status of the port remains unchanged: 

```txt
diagnose sys 802-1x status  
Virtual switch 'hw2' (default mode) 802.1x member status:  
    port3: Link up, 802.1X state: unauthorized  
    port5: Link up, 802.1X state: authorized 
```

# Wireless example

In this example, a virtual AP is configured with WPA2-Enterprise security with RADIUS and has CoA enabled. After a wireless user authenticates and connects to the wireless SSID, the RADIUS server triggers a CoA event with AVPs Session-timeout and a Termination-Action of 1. This signals the FortiGate to trigger re-authentication of the client, which the client immediately performs to stay connected to the wireless SSID. 

The message exchange is as follows: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/21ac36610da069b8559e6028c174a5d2e213bd905ccb2c3a59a9225db980b50f.jpg)


# To configure the FortiGate to handle the Termination-Action AVP:

1. Configure the RADIUS server: 

```txt
config user radius  
edit "peap"  
set server "172.16.200.55"  
set secret ***  
set radius-coa enable  
next  
end 
```

2. Configure the VAP: 

```txt
config wireless-controller vap  
edit "wifi"  
set ssid "FWF-60F-coa"  
set security wpa2-only-enterprise  
set auth radius  
set radius-server "peap"  
set schedule "always"  
next  
end 
```

3. Verify that the wireless station connects to the SSID: 

```txt
# diagnose wireless-controller wlac -d sta online
    vf=0 wtp=1 rId=1 wlan=wifi vlan_id=0 ip=10.10.80.2 ip6::: mac=*:*::**::**: ** vci=
host=wifi-qa-01 user test1 group=group1 signal=-28 noise=-95 idle=1 bw=0 use=6 chan=149 radio_
type=11AC security=wpa2_only-enterprise mpsk= encrypt=aes cp_authed=no online=yes mimo=2 
```

4. From the RADIUS server, manually trigger a RADIUS CoA event. 

a. RADIUS CoA sent to the FortiGate: 

```powershell
Sent CoA-Request Id 7 from 0.0.0.0:54158 to 172.16.200.201:3799 length 39
User-Name = "test1"
Session-Timeout = 120
Termination-Action = RADIUS-Request 
```

b. RADIUS CoA-ACK received from the FortiGate: 

```txt
Received CoA-ACK Id 7 from 172.16.200.201:3799 to 0.0.0.0:0 length 44  
Event-Timestamp = "Jan 5 2022 14:43:12 PST"  
Message-Authentication = 0x3311ba3b763d68da653ab34351b0308 
```

5. On the wireless station console, verify that the re-authentication happens immediately: 

```makefile
root@wifi-qa-01:/home/wpa-test# wlan1: CTRL-EVENT-EAP-STARTED EAP authentication started  
wlan1: CTRL-EVENT-EAP-PROPOSED-METHOD vendor=0 method=25  
wlan1: CTRL-EVENT-EAP-METHOD EAP vendor 0 method 25 (PEAP) selected  
EAP-TLV: TLV Result - Success - EAP-TLV/Phase2 Completed  
wlan1: CTRL-EVENT-EAP-SUCCEED EAP authentication completed successfully  
wlan1: PMKSA-CACHE-removed **:**:**:**:**:** 0 
```

```txt
wlan1: PMKSA-CACHE-ADDED **:**:**:**:**:**: 0  
wlan1: WPA: Key negotiation completed with **:**:**:**:**:**:** [PTK=CCMP GTX=CCMP] 
```

# Configuring a RADSEC client

FortiOS supports RADSEC clients in order to secure the communication channel over TLS for all RADIUS traffic, including RADIUS authentication and RADIUS accounting over port 2083. A FortiGate acting as a TLS client can initiate the TLS handshake with a remote RADIUS server. Administrators can specify a client certificate, perform a server identity check (enabled by default), and verify against a particular trust anchor (CA certificate). During a TLS handshake, the SNI check will use the RADIUS server FQDN if configured. 

TCP connections are also supported, which use port 1812 for authentication and port 1813 for accounting. 

```txt
config user radius edit <name> set transport-protocol {udp | tcp | TLS} set ca-cert <string> set client-cert <string> set TLS-min proto-version {default | SSLv3 | TLSv1 | TLSv1-1 | TLSv1-2} set server-identity-check {enable | disable} next end 
```

```txt
transport-protocol {udp | tcp | tls} Set the type of transport protocol to use: · UDP: use UDP (default) · tcp: use TCP, but no TLS security · t1s: use TLS over TCP 
```

```txt
ca-cert <string> Set the CA certificate of server to trust under TLS.  
client-cert <string> Set the client certificate to use under TLS. 
```

```txt
tls-min proto-version Set the minimum supported protocol version for TLS connections: {default | SSLv3 | TLSv1 | TLSv1-1 | TLSv1-2} default: follow the system global setting SSLv3: use SSLv3 TLSv1: use TLSv1 TLSv1-1: use TLSv1.1 TLSv1-2: use TLSv1.2 
```

```txt
server-identity-check Enable/disable RADIUS server identity check, which verifies the server {enable | disable} domain name/IP address against the server certificate (default = enable). 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/bd3f8af8ae8e7f3bb152d514b3456becdb23a652acb6880fcec288182ab3abbb.jpg)


It is best practice to enable RadSec over TLS whenever the FortiGate and RADIUS connection must pass through unencrypted transport. When using TCP and UDP transport modes, it is recommended to ensure the FortiGate and RADIUS connection passes through a trusted network or the connection passes through an encrypted tunnel over untrusted networks. 

# Examples

The following topology is used to demonstrate configurations using RADSEC over TLS and RADIUS over TCP. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/52b202528907f0c674bfdf497b77b49783541a52a0e997c91d6c95d34964f326.jpg)


# Example 1: RADSEC over TLS

When using TLS, FortiOS uses port 2083 for RADIUS authentication and RADIUS accounting. There is no need to configure the RADIUS accounting separately. 

Before configuring RADSEC over TLS, make sure that the CA certificate (which issues the remote RADIUS server certificate) is imported into the FortiGate trusted root store. If a customized local FortiGate client certificate is used, both the certificate and private key are imported into local FortiGate certificate store. 

# To configure RADSEC over TLS:

1. Configure the RADIUS server: 

```tcl
config user radius  
edit "radius-tls"  
set server "10.1.100.41"  
set secret ***  
set acct-interim-interval 600  
set radius-port 2083  
set auth-type pap  
set transport-protocol TLS  
set ca-cert "CA_Cert_2"  
set client-cert "portal.fortinet-fsso"  
config accounting-server  
edit 1  
set status enable  
set server "10.1.100.41"  
set secret ***  
next  
end  
next 
```

2. Enable fnbamd debug messages on the FortiGate to verify the RADIUS authentication triggered by client traffic requesting access to external networks, which requires user authentication by the firewall policy. Note the highlighted initial RADSEC TLS authentication, successfully completed TLS handshake, and RADIUS accounting using TLS over port 2083: 

```markdown
# diagnose debug application fnbamd -1 Debug messages will be on for 30 minutes. 
```

```txt
diagnose debug enable 
```

```txt
[629] __fnbamd_cfg_add_radius_by_user-
```

```txt
[1726] fnbamd_MATCH_and_update_auth_user-Found a matching user in CMDB 'test1' 
```

```txt
[462] fnbamd_rad_get-vfid=0, name='radius-tls' 
```

```txt
[635] __fnbamd_cfg_add_radius_by_user-Loaded RADIUS server 'radius-tls' for user 'test1' (16777236) 
```

```txt
[905] fnbamd_cfg_get_radius_list-Total rad servers to try: 1 
```

```txt
. 
```

```txt
[806] _fnbamd_rad_get_next_addr-Next available address of rad 'radius-tls': 10.1.100.41:2083. 
```

```txt
[981] __authctx_start-Connection starts radius-tls:10.1.100.41, addr 10.1.100.41:2083 proto: TCP over TLS 
```

```txt
[449] __rad tcpsp_open-vfid 0, addr 10.1.100.41, src_ip (null), ssl_opt 1284 
```

```txt
[618] create_auth_session-Total 1 server(s) to try 
```

```ini
[1772] handle_req-r=4 
```

```txt
[418] __rad.tcp_connect-tcps_connect(10.1.100.41) is established. 
```

```txt
[716] __rad_rxtx-fd 10, state 1(Auth) 
```

```txt
[565] fnbamd_rad.make_access_request 
```

```txt
[329] __create_access_request-Compose RADIUS request 
```

```txt
[549] __create_access_request-Created RADIUS Access-Request. Len: 139. 
```

```txt
[963] __authctx_svr.push-Added addr 10.1.100.41:2083 from rad 'radius-tls' 
```

```txt
[806] _fnbamd_rad_get_next_addr-Next available address of rad 'radius-tls': 10.1.100.41:2083. 
```

```txt
[981] _authctx_start-Connection starts radius-tls:10.1.100.41, addr 10.1.100.41:2083 proto: TCP over TLS 
```

```txt
[449] __rad tcpsp_open-vfid 0, addr 10.1.100.41, src_ip (null), ssl_opt 1284 
```

```txt
[481] __rad.tcp_open-Server identity check is enabled. 
```

```txt
[495] __rad.tcp_open-Still connecting 10.1.100.41. 
```

```txt
[1393] create_acct_session-Acct type 6 session created, 0x9827960 
```

```txt
[418] __rad.tcp_connect-tcp_connect(10.1.100.41) is established. 
```

```txt
[716] __rad_rxtx-fd 10, state 4(Acct) 
```

```txt
[956] fnbamd_rad.make_acct_request-
```

```txt
[905] __create_acct_request-Compose RADIUS request 
```

```txt
[944] create_acct_request-Created RADIUS Acct-Request. Len: 129. 
```

```txt
[572] __rad.tcp_send-Sent 129/129. 
```

```txt
[574] __rad tcpsp_send-Sent all. Total 129. 
```

```txt
[749] _rad_rxtx-Sent radius req to server 'radius-tls': fd=10, IP=10.1.100.41 (10.1.100.41:2083) code=4 id=33 len=123 
```

```txt
[758] __rad_rxtx-Start rad conn timer. 
```

# Example 2: RADIUS over TCP

When using TCP, the default RADIUS ports remain same as with UDP: 1812 for authentication and 1813 for accounting. 

# To configure RADIUS over TCP:

1. Configure the RADIUS server: 

```tcl
config user radius  
edit "radius-tcp"  
set server "10.1.100.41"  
set secret ***  
set acct-interim-interval 600  
set transport-protocol tcp  
config accounting-server  
edit 1  
set status enable  
set server "10.1.100.41"  
set secret ***  
next  
end  
next 
```

2. Enable fnbamd debug messages on the FortiGate to verify the RADIUS authentication triggered by client traffic requesting access to external networks, which requires user authentication by the firewall policy. Note the highlighted initial RADIUS authentication over TCP: 1812 and initial RADIUS accounting over TCP: 1813: 

```markdown
# diagnose debug application fnbamd -1
Debug messages will be on for 30 minutes.
# diagnose debug enable
...
[806] __fnbamd_rad_get_next_addr-Next available address of rad 'radius-tcp': 10.1.100.41:1812.
[981] __authctx_start_Connection starts radius-tcp:10.1.100.41, addr 10.1.100.41:1812 proto:
TCP
[449] __rad.tcp_open-vfid 0, addr 10.1.100.41, src_ip (null), ssl_opt 0
...
[1772] handle_req-r=4
[418] __rad.tcp_connect-tcps_connect(10.1.100.41) is established.
[716] __rad_rrxx-fd 10, state 1(Auth)
...
[565] fnbamd_rad.make_access_request-
[329] __create_access_request-Compose RADIUS request
[549] __create_access_request-Created RADIUS Access-Request. Len: 139.
[572] __rad.tcp_send-Sent 139/139.
[574] __rad.tcp_send-Sent all. Total 139.
[749] __rad_rxtx-Sent radius req to server 'radius-tcp': fd=10, IP=10.1.100.41 
```

```txt
(10.1.100.41:1812) code=1 id=40 len=139  
[758] __rad_rxtx-Start rad conn timer.  
...  
[806] __fnbamd_rad_get_next_addr-Next available address of rad 'radius-tcp': 10.1.100.41:1813.  
[981] __authctx_start_Connection starts radius-tcp:10.1.100.41, addr 10.1.100.41:1813 proto: TCP  
[449] __rad tcpspopen-vfid 0, addr 10.1.100.41, src_ip (null), ssl_opt 0  
...  
[1393] create_acct_session-Acct type 6 session created, 0x982b280  
[418] __rad.tcpps_connect-tcps_connect(10.1.100.41) is established.  
[716] __rad_rxtx-fd 10, state 4(Acct)  
...  
[574] __rad.tcpps_send-Sent all. Total 129.  
[749] __rad_rxtx-Sent radius req to server 'radius-tcp': fd=10, IP=10.1.100.41  
(10.1.100.41:1813) code=4 id=41 len=123  
[758] __rad_rxtx-Start rad conn timer.  
... 
```

# RADIUS integrated certificate authentication for Agentless VPN

Secure connections to Agentless VPNs can be established using certificate-based authentication. Access can be granted to the user by using the content inside the Subject Alternative Name (SAN) of the user certificate to authenticate to the RADIUS server. An extra layer of security is added by ensuring that only users with valid certificates can access the VPN. 

Certificate-based authentication with RADIUS supports UserPrincipalName (UPN), RFC822 Name (corporate email address) defined in the SAN extension of the certificate, the DNS defined in the user certificate as the unique identifier in the SAN field for peer user certificates, and the Subject Common Name (CN) defined in the certificate. 

```txt
config user radius
edit <name>
    set account-key-processing {same | strip}
    set account-key-cert-field {othername | RFC822name | dnsname | cn}
next
end 
```

```txt
account-key-processing {same | strip} Account key processing operation. The FortiGate will keep either the whole domain or strip the domain from the subject identity. same: Same as subject identity field (default). strip: Strip domain string from subject identity field. 
```

```txt
account-key-cert-field Define subject identity field in certificate for user access right checking. {othername | othername: match to UPN in SAN (default). rfc822name | dnsname} rfc822name: match to RFC822 email address in SAN. dnsmame: match to DNS name in SAN. cn: match to CN in subject. 
```

The RADIUS server configurations are applied to the user peer configuration when the PKI user is configured. 

```txt
config user peer edit <name> set ca <string> set subject <string> set cn <string> set mfa-mode subject-identity set mfa-server <string> next end 
```

When a user authenticates to FortiGate over Agentless VPN, the user presents a user certificate signed by a trusted CA to FortiGate. This CA should also be trusted by the FortiGate. See CA certificate on page 3870 for more information about importing a CA certificate to FortiGate trusted CA store. The following sequence of events occurs as the FortiGate processes the certificate for authentication: 

1. The FortiGate checks whether the certificate is issued by a trusted CA. If the CA is not a public CA, FortiGate ensures that the CA certificate is uploaded and trusted by the FortiGate, and applies it to the user peer configurations (set ca <string>). 

2. The FortiGate verifies that the CN field of the certificate matches the CN specified in the user peer configurations (set cn <string>). 

3. If the user peer configuration has mfa-mode set to subject-identity and the mfa-server is configured, then the FortiGate uses a unique identifier in the certificate to authenticate against the RADIUS server. 

l If account-key-cert-field is set to othername (the default setting), then the FortiGate uses the UPN in the certificate's SAN field to authenticate against RADIUS. 

l If account-key-cert-field is set to rfc822name, then the FortiGate uses the RFC822 Name in the certificate's SAN field to authenticate against RADIUS. 

l If account-key-cert-field is set to dnsname, then the FortiGate uses the DNS name in the certificate's SAN field to authenticate against RADIUS. 

l If account-key-cert-field is set to cn, then the FortiGate uses the CN in the certificate's subject to authenticate against RADIUS. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/0c9b59e11772668dad08b386b937ad79571cd6498baae7851e31b138702463f3.jpg)


Some RADIUS servers do not require a password in an Access Request, while others need a valid password to return an ACCESS ACCEPT. If your RADIUS server requires a valid password to return an ACCESS ACCEPT, then you can configure an MFA password for each peer user using the set mfa-password command. 

When you configure a user MFA password in a user peer, you must need to have a user peer configuration on the FortiGate for each user with cn=USER. 

# Example

In this example, a user certificate is issued to a user by a customer’s CA. The certificate is used to authenticate the user to the Agentless VPN web portal. The administrator uses the RFC822 Name in the SAN field to authenticate against their corporate RADIUS. The Active Directory mail attribute is used to check against the RFC822 Name field. 

The configuration used in this example assumes the following: 

l The CA certificate has already been uploaded to the FortiGate. 

l Agentless VPN has already been configured, pending the assignment of the PKI user group. 

# To configure the authentication settings:

# 1. Configure the RADIUS server:

```batch
config user radius edit "NPS-MFA" set server "172.18.60.214" set secret xxxxxxxxx set auth-type pap set password-encoding ISO-8859-1 set account-key-processing strip set account-key-cert-field/rfc822name next end 
```

# 2. Configure the local peer user:

```txt
config user peer  
edit "peer2"  
set ca "CA_Cert_1"  
set subject "L = Burnaby"  
set cn "test2"  
set mfa-mode subject-identity  
set mfa-server "NPS-MFA"  
next  
end 
```

# 3. Configure the firewall user group for Agentless VPN authentication:

```txt
config user group edit "sslvpn-mfa" set member "peer2" next end 
```

# 4. Apply the user group to the Agentless VPN configuration and firewall policy.

# To verify the configuration:

When a user authenticates to Agentless VPN using their browser, the FortiOS fnbamd daemon first validates the certificate supplied by the user. If the certificate check is successful, the information in the SAN field of the user certificate is used to find a matching user record on the RADIUS server. See Agentless VPN on page 3065 for information about configuring Agentless VPN. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/09d174974e86b71fa661bf842e9f131bac0f060664f66a85de7a13f227a25342.jpg)


# SAML

SAML authentication allows a user to complete authentication and authorization between a Service Provider (SP) and an Identity Provider (IdP). It enables Single Sign-On (SSO) by allowing users who have been authenticated against an IdP to be allowed access to different applications (the SPs providing a service such as a web application). 

A FortiGate (SP) can provide a web service, such as an Agentless VPN connection, that requires users to be authenticated through SAML. The user identities for the company can be stored remotely in an IdP, such as Microsoft Entra ID. Other applications might also require authentication from the same IdP, so after a user is authenticated once, the same SAML assertion carrying user and group information can be used to authorize the user access to the FortiGate Agentless VPN, as well as other applications. 

To illustrate the communication between the user or browser, SP, and IdP: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/42ad29672c19e63c13d77deeb58d6ce68870325a3cee6fce8ca012af41c90527.jpg)


1. The user initiates an Agentless VPN connection to the FortiGate. 

2. The FortiGate SP redirects the user to the SAML IdP. 

3. The user connects to the Microsoft log in page for the SAML authentication request. 

4. The SAML IdP authenticates the user and sends the SAML assertion containing the user and group within the SAML response. 

5. The browser forwards the SAML response to the FortiGate SP. If the user and group are allowed by the FortiGate, the user is allowed to access the application, in this case, connecting to Agentless VPN. 

# Usage

There are many practical uses and applications for SAML authentication on the FortiGate. For example: 

l Authentication for Agentless VPN 

l Authentication for IPsec VPN (with compatible FortiClient endpoint 7.2.4 and above) 

l Firewall authentication for firewall policy access 

l Authentication for ZTNA 

l Authentication for Explicit Proxy 

l Authentication for Administrative Access 

# Identity providers

FortiGate’s SAML SSO configurations can be integrated with any common Identity providers, such as Microsoft Entra ID, Okta, Google Workspace, Onelogin, and others. You can also use FortiAuthenticator as an identity provider with local or remote user integration, or as an IdP Proxy to other IdP providers. 

For more information on using FortiAuthenticator, see the FortiAuthenticator Administration Guide and FortiAuthenticator Examples Guide. 

# Response and assertion signing

For security purposes, FortiGate can perform signature verification for both the SAML response message and the SAML assertion carried inside the SAML response. This means that the SAML response must have a valid signature, and the SAML assertion must also have a valid signature. If the Identity Provider (IdP) provides an invalid signature, or fails to sign one of these, the FortiGate will reject the SAML response. 

This check is disabled by default but can be enabled using the following configuration: 

```txt
config user saml
edit <name>
    set require-signed-resp-and-asrt {enable | disable}
    next
end 
```

# Option

# Description

enable 

Both response and assertion must be signed and valid. 

disable 

At least one of response or assertion must be signed and valid (default). 

When disabled, the FortiGate performs a signature check using the following logic: 

1. If the SAML response is missing signature, each SAML assertion must have a valid signature. 

2. If the SAML response signature is invalid, check fails. 

3. If the SAML response signature is valid, check the following: 

a. If the SAML assertion signature is missing, check passes. 

b. If the SAML assertion signature is invalid, check fails. 

c. If the SAML assertion signature is valid, check passes. 

# Example

Some SAML IdPs defaults to signing the SAML assertions only. To increase security, you can enable signing both the SAML response and assertion to work natively with the FortiGate. 

# To enable Sign SAML response and assertion in Microsoft Entra ID:

1. Go to the Microsoft Entra admin center. 

2. Navigate to Enterprise Applications. 

3. Select your application. 

4. Go to Single sign-on $>$ SAML. 

5. Scroll to SAML Signing Certificate and click Edit (the pencil icon). 

6. For Signing Option, choose Sign SAML response and assertion. 

SAML Signing Certificate 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/15da281fb91574593f7289131411824eeff198bb91e99afb0779e32492218700.jpg)


Save 

New Certificate 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/fcbfa1e0bd2ef1347e689d03e99e588923265a082188dc3a93f374917da4ed34.jpg)


Import Certificate 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/fa8872ece1ebbd87bc6f2ce9d5613ca174ac5da50440b43204c6c266f3e915a9.jpg)


Got feedback? 

Status 

Expiration Date 

Thumbprint 

Active 

3/25/2027, 12:22:47 PM 

1247DB6ABE0F0F9BECD9B8314F106B1270EBBA5A 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/eb83d80b1a357a69b3f797b4f520ccf9d10526d27fbbf8e012089adab468ddac.jpg)


Signing Option 

Sign SAML response and assertion 

Signing Algorithm 

SHA-256 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/36c0caa3f049b4184ee36f683c4ddaf6a85bf0be3f52bc40cbac754b54464147.jpg)


# 7. Click Save.

For details, see Certificate signing options in a SAML token - Microsoft Entra ID | Microsoft Learn. 

For other SAML IdP vendors, check the setting to enable signing both the SAML response and assertion. 

If the SAML IdP vendor does not have a setting to sign both the SAML response and assertion, or fails to sign both even when configured, you can considering loosening up the requirement on the FortiGate per Response and assertion signing on page 3291. 

# Configuring SAML SSO

SAML Single Sign-On (SSO) can be configured from the GUI or CLI. The configurations allow administrators to set up the FortiGate as a SAML Service Provider (SP) while inputting the necessary settings for the Identity Provider (IdP). 

There are many use cases for applying SAML authentication, as explained in the SAML introduction. For each use case, the configuration steps vary slightly. In general, to successfully configure SAML authentication for an application, you will need to perform the following: 

1. Obtain IdP configurations from the Identity Provider. This is outside the scope of the FortiGate. 

2. Create a Single Sign-On object in User & Authentication $>$ Single Sign-On. 

3. Apply the FortiGate SP URLs to the IdP. 

4. Install appropriate IdP and SP certificates. 

5. Configure user group with the SSO object as member. 

After these steps are completed, the user group object can be applied to whatever type of policy is applicable to the use case. 

# Common SAML SSO settings

Configuring the IdP is outside the scope of this topic, but to successfully configure SAML on the FortiGate the following information must be obtained from the Identity Provider: 

<table><tr><td>From IdP</td><td>Description</td></tr><tr><td>Entity ID</td><td>The identifier URL for the IdP used to identify the issuer of the SAML response or assertion.</td></tr><tr><td>Assertion consumer service (ACS) URL</td><td>The ACS URL, sometimes called the Login URL, informs the SP and end user where to send the Login request to the IdP.</td></tr><tr><td>Single logout service URL</td><td>The Single logout service URL, sometimes called theLogout URL, informs the SP and end user where to send theLogout request to the IdP.</td></tr><tr><td>SAML Signing Certificate</td><td>The certificate used to sign the SAML response originating from the IdP. This must be trusted by the SP in order to verify the identity of the messages from the IdP.To upload a remote certificate from the IdP, follow the instructions in Remote certificate on page 3871.Starting in FortiOS 7.6.4, the SAML IdP must sign both the SAML assertion and response. See Identity providers on page 3291.</td></tr></table>

At the same time, to complete the configurations on the IdP, it will require information about the SP from the FortiGate. The following describes the settings configured on the FortiGate, including the information needed for the IdP configuration. 

# To configure the FortiGate SP settings for SSO in the GUI:

1. Go to User & Authentication $>$ Single Sign-On and click Create new. 

2. Configure the SP settings: 

<table><tr><td>Setting</td><td>Description</td></tr><tr><td>Name</td><td>Name of the SSO object.</td></tr><tr><td>Address</td><td>FQDN or IP address that clients will be connecting to. If this requires a non-standard port (eg. 443), specify the port in this format &lt;address&gt;:&lt;port&gt;.</td></tr><tr><td>Entity ID</td><td>The identifier URL for the SP used to identify the issuer of the SAML request. This URL must be provided to the IdP. Modifying the URL must be done in CLI.</td></tr><tr><td>Assertion consumer service URL</td><td>The ACS URL, sometimes referred to as the reply URL or the single sign-on URL, informs the IdP and end user the URL to send the SAML Assertion for login to. This URL must be provided to the IdP. Modifying the URL must be done in CLI.</td></tr><tr><td>Single logout service URL</td><td>The logout URL informs the IdP and end user the URL to send the request to logout to. This URL must be provided to the IdP. Modifying the URL must be done in CLI.</td></tr><tr><td>Certificate</td><td>The certificate used to sign the SAML messages originating from the SP to the IdP. This is typically an optional configuration.</td></tr></table>

# 3. Click Next.

# 4. Configure the IdP settings:

<table><tr><td>Setting</td><td>Description</td></tr><tr><td>Type</td><td>Fortinet Product: If the IdP is a FortiAuthenticator or FortiTrust-ID, IdP configurations are simplified. See FortiAuthenticator Admin Guide &gt; Authentication &gt; SAML IdP for more informationCustom: If the IdP is any other vendor, or you want to configure each field manually, select this option.</td></tr><tr><td>Fortinet Product setup</td><td></td></tr><tr><td>Address</td><td>Enter the address of the FortiAuthenticator or FortiTrust-ID that users will access to authenticate to the IdP.</td></tr><tr><td>Prefix</td><td>Enter the prefix specified by the FortiAuthenticator or FortiTrust-ID.</td></tr><tr><td>Certificate</td><td>Select the SAML Signing certificate from the IdP. If this is not yet uploaded, use the Import option to import the remote certificate.</td></tr><tr><td>Custom setup</td><td></td></tr><tr><td>Entity ID</td><td>Input the Entity ID URL from the IdP. See Entity ID on page 3293.</td></tr><tr><td>Assertion consumer service URL</td><td>Input the ACS URL from the IdP. See Assertion consumer service (ACS) URL on page 3293.</td></tr><tr><td>Single logout service URL</td><td>Input the Single logout service URL from the IdP. See Single logout service URL on page 3293.</td></tr><tr><td>Certificate</td><td>Select the SAML Signing certificate from the IdP. If this is not yet uploaded, use the Import option to import the remote certificate. See SAML Signing Certificate on page 3293.</td></tr><tr><td>Additional SAML Attributes</td><td></td></tr><tr><td>AD FS claim</td><td>This setting is only available after the initial SSO object has been configured.Enable this setting to select the attribute names based on Active Directory Federated Services (AD FS) claim types.</td></tr><tr><td>User claim type</td><td>Select the AD FS claim type that will be used to match the user within the SAML assertion statement.</td></tr><tr><td>Group claim type</td><td>Select the AD FS claim type that will be used to match the group within the SAML assertion statement.</td></tr><tr><td>Attribute used to identify users</td><td>Specify the name of the attribute for a user within the SAML assertion statement. This value is case sensitive.
If AD FS claim is enabled, this field will be auto-populated to reflect the claim type.</td></tr><tr><td>Attribute used to identify groups</td><td>Specify the name of the attribute for a group within the SAML assertion statement. This value is case-sensitive.
If AD FS claim is enabled, this field will be auto-populated to reflect the claim type.</td></tr></table>

# 5. Click Submit.

# To configure the FortiGate SP settings for SSO in the CLI:

```tcl
config user saml  
edit <name>  
set adfs-claim [enable|disable]  
set cert {string}  
set clock-tolerance {integer}  
set digest-method [sha1|sha256]  
set entity-id {string}  
set group-claim-type [email|given-name|...]  
set group-name {string}  
set idp-cert {string}  
set idp-entity-id {string}  
set idp-single-login-uri {string}  
set idp-single-sign-on-uri {string}  
set limit-relaystate [enable|disable]  
set reauth [enable|disable]  
set single-login-uri {string}  
set single-sign-on-uri {string}  
set user-claim-type [email|given-name|...]  
set user-name {string}  
next  
end 
```

<table><tr><td>Setting</td><td>Description</td></tr><tr><td>adfs-claim</td><td>See AD FS claim on page 3294.</td></tr><tr><td>cert</td><td>The SP certificate used to sign SAML messages.</td></tr><tr><td>clock-tolerance</td><td>A SAML assertion is only valid for a specific duration. When the FortiGate SP and the SAML IdP clocks are not in synchronization, use clock-tolerance to define the number of seconds that the skew in time is tolerated.The setting is only available in the CLI.</td></tr><tr><td>digest-method</td><td>The type of hash used to compute the hash value of the content of the SAML assertion.The setting is only available in the CLI.</td></tr><tr><td>entity-id</td><td>The SP Entity ID.</td></tr><tr><td>group-claim-type</td><td>Specify the group claim type when adfs-claim is enabled.</td></tr><tr><td>group-name</td><td>The attribute used to identify a group within the SAML assertion statement.</td></tr><tr><td>idp-cert</td><td>The SAML Signing certificate from the IdP.</td></tr><tr><td>idp-entity-id</td><td>The Entity ID from the IdP.</td></tr><tr><td>idp-single-login-uri</td><td>The Single logout service URI from the IdP.</td></tr><tr><td>idp-single-sign-on-uri</td><td>The ACS URL, sometimes called the Login URI, from the IdP.</td></tr><tr><td>limit-relaystate</td><td>Enable/disable limiting the relay-state parameter when it exceeds SAML 2.0 specification limits (80 bytes).The setting is only available in the CLI.</td></tr><tr><td>reauth</td><td>Enable/disable signaling the IdP to force user re-authentication. The SAML AuthnRequest is set to ForceAuthn="true".The setting is only available in the CLI.</td></tr><tr><td>single-login-uri</td><td>The Single logout service URI from the SP.</td></tr><tr><td>single-sign-on-uri</td><td>The ACS URI, sometimes referred to as the reply URI or the single sign-on URI, from the SP.</td></tr><tr><td>user-claim-type</td><td>Specify the user claim type when adfs-claim is enabled.</td></tr><tr><td>user-name</td><td>The attribute used to identify a user within the SAML assertion statement.</td></tr></table>

# Other SAML related global settings

# Authentication port

By default, the FortiGate listens on port 1003 for incoming authentication requests when traffic matches an identity based firewall policy. As a SAML SP with an identity based firewall policy configured for the SAML user group, the FortiGate will use the same port to listen for SAML authentication requests and redirect them to the IdP. 

# To change the default port:

```txt
config system global set auth-https-port <port> end 
```

# Configuring the user authentication setting

When the FortiGate receives an authentication request in an identity based firewall policy, the authentication daemon uses a local server certificate to secure the connection. The client making the authentication request must trust the certificate presented by the FortiGate that is acting as the TLS server. 

In SAML authentication, when a user initiates traffic to the SP, the traffic matches the identity based firewall policy which triggers the authentication request to hit the authentication daemon. The server certificate used by the authentication daemon must be trusted by the user, otherwise they will receive a certificate warning. To avoid a certificate warning, use a custom certificate that the user trusts. 

# To configure a custom certificate in the GUI:

1. Go to User & Authentication $>$ Authentication Settings. 

2. Set Certificate to the custom certificate. 

If the certificate is not available, click Create to create or import a new custom certificate. 

The custom certificate's SAN field should have the FQDN or IP address from the SP URL. 

# To configure a custom certificate in the CLI:

```txt
config user setting set auth-cert <custom certificate name> end 
```

Alternatively, assigning a CA certificate allows the FortiGate to automatically generate and sign a certificate for the authentication daemon. This will override any assigned server certificate. 

# To assign a CA certificate:

1. Edit the user setting : 

```txt
config user setting set auth-ca-certCA certificate name> end 
```

2. Go to System $>$ Certificates and download the certificate. 

3. Install the certificate into the client’s certificate store. 

# Agentless VPN with FortiAuthenticator as a SAML IdP

A FortiGate can act as a SAML service provider (SP) for Agentless VPN that requests authentication from a SAML identity provider (IdP), such as Entra ID, Okta, Fortinet’s FortiAuthenticator, or others. The following 

example shows the use of FortiAuthenticator as the IdP. 

# Using FortiAuthenticator as an IdP

In this example, FortiGate AA is the inside firewall (172.16.200.101). The other FortiGate is the outside firewall that only does port forwarding from 172.16.116.151:55443 to 172.16.200.101:443. FortiGate AA is configured to allow full Agentless VPN access to the network in port2. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/c21acf94df1cbd7a7c2b180bf5a2eb102ca44b5fd8338040d440b7d3c8eb9eaf.jpg)


This Agentless VPN portal allows users from the user group saml_grp and SAML server saml_test to log in. The FortiAuthenticator acts as the SAML identity provider (IdP), while the FortiGate is the SAML SP. External users are directed to the FortiAuthenticator IdP login URL to authenticate. 

The FortiAuthenticator in this example has the following configuration: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/31cbd0f7a5cacb99d378acb8b153fef3d2eeaf078bfdb09eb7bc94ddc07cff59.jpg)


For a deep-dive into how to configure FortiAuthenticator as an IdP, including integration with Windows AD via LDAP for user authentication, see the FortiGate Agentless VPN with FortiAuthenticator as SAML IdP section in the FortiAuthenticator Examples Guide. 

This example also demonstrates using FortiAuthenticator to act as a root CA to sign certificates for the SP, IdP, and Agentless VPN portal. 

# To configure FortiGate AA as an SP:

# 1. Create a new SAML server entry:

a. Go to User & Authentication $>$ Single Sign-On and click Create New. The single-sign on wizard opens. 

b. Enter a name (saml_test). The other fields will automatically populate based on the FortiGate's WAN IP and port. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/bd29654df0e7f26cbf10ecd202729e4e4a594a98adb4890ae36f26b12c10df55.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/62d61ac3962cb6815045e307a0d8fa9f107de36c29d863cd6aea5df6e6636041.jpg)


Click the icon beside the SP entity ID, SP single sign-on URL, and SP single logout URL fields to copy the text. 

# c. Click Next.

d. Enter the FortiAuthenticator IdP details: 

<table><tr><td>IdP address</td><td>172.18.58.93:443</td></tr><tr><td>Prefix</td><td>43211234</td></tr><tr><td>IdP certificate</td><td>REMOTE_Cert_1</td></tr></table>

e. Enter the additional SAML attributes that will be used to verify authentication attempts: 

<table><tr><td>Attribute used to identify 
users</td><td>users</td></tr><tr><td>Attribute used to identify 
groups</td><td>groupId</td></tr></table>

The IdP must be configured to include these attributes in the SAML attribute statement. In FortiAuthenticator, this is configured in the Assertion Attributes section. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/fb0d3821-16f8-4225-b649-ef987ce922c7/617a92bbad8a9e45ffbe121ee607e2f1c454a1e999df59365246ac08b1960759.jpg)


# f. Click Submit.

The following is created in the backend: 

```txt
config user saml  
edit "saml_test"  
set cert "fgt_guiautomation"  
set entity-id "http://172.16.116.151:55443/remote/saml/metadata/"  
set single-sign-on-uri "https://172.16.116.151:55443/remote/saml/login/"  
set single-login-uri "https://172.16.116.151:55443/remote/saml/login/"  
set idp-entity-id "http://172.18.58.93:443/saml-ldap/43211234/metadata/"  
set idp-single-sign-on-uri "https://172.18.58.93:443/saml-ldap/43211234/login/"  
set idp-single-login-uri "https://172.18.58.93:443/saml-ldap/43211234/login/"  
set idp-cert "REMOTE_Cert_1"  
set user-name "users"  
set group-name "groupname"  
set digest-method sha1  
next  
end 
```

# 2. Create the SAML group:

a. Go to User & Authentication $>$ User Groups and click Create New. 

b. Enter a name, saml_grp. 

c. In the Remote Groups table, click Add. 

d. In the Remote Server dropdown, select saml_test and click OK. 