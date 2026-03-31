![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/4c7c6a722caf26cc0dd97450022d186b72b4ef5e8bc7e989cf582426daef82d4.jpg)


e. Click OK. 

The following is created in the backend: 

```txt
config user group edit "saml_grp" set member "saml_test" next end 
```

3. Add the SAML group in the Agentless VPN settings: 

a. Go to VPN > Agentless VPN Settings. 

b. In the Authentication/Portal Mapping table, click Create New. 

c. For Users/Groups, click the $^ +$ and select saml_grp. 

d. Select the Portal (testportal1). 

e. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/fcadcc0d7fb0b3911e6390a0e7ea05798703625f34f34a86ffc618e1c852724c.jpg)


f. Click Apply. 

4. Configure the firewall policy: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

b. Enter the following: 

Incoming Interface ssl.root 

Outgoing Interface port2 

Source all, saml_grp, saml_test 

c. Configure the other settings as needed. 

d. Click OK. 

5. On the client, log in with SAML using the Agentless VPN web portal. 

6. In FortiOS, go to Dashboard $>$ Agentless VPN Monitor to expand to full view and verify the connection information. 

If the Agentless VPN Monitor is hidden, click $^ +$ under the Dashboard, search for Agentless VPN Monitor, and add it to the display. 

# IPsec VPN with SAML IdP

For information about configuring IPsec VPN with SAML IdP, see SAML-based authentication for FortiClient remote access VPNs on page 2789. 

# Outbound firewall authentication with Microsoft Entra ID as a SAML IdP

In this example, users are managed through Microsoft Entra ID (formerly Azure Active Directory). The FortiGate is configured for SSO firewall authentication for outbound traffic, with authentication performed by the Microsoft Entra ID as a SAML identity provider (IdP). 

The SAML interaction occurs as follows: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/fb034345d05cbd83828ec38896a846f95a5e8dcd0672f107247eceaa741c14da.jpg)


1. The user initiates web traffic to the internet. 

2. The FortiGate redirects to the local captive portal port (default is 1003), then redirects the user to the SAML IdP. 

3. The user connects to the Microsoft log in page for the SAML authentication request. 

4. The SAML IdP sends the SAML assertion containing the user and group. 

5. The browser forwards the SAML assertion to the SAML SP. 

6. If the user and group are allowed by the FortiGate, the user is allowed to access the internet. 

In this example environment, a user is added in the Microsoft Entra ID belonging to the security group called Firewall. 

l Username: John Locus 

l User login: jlocus@azure.kldocs.com 

l Group: Firewall (ID 62b699ce-4f80-48c0-846e-c1dfde2dc667) 

The goal is to allow users in the Firewall group to access the internet after passing firewall authentication. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/a4a85f19c26b6eef1c19bda973d282efbdfe84f2b9eb913164656efaceed6f32.jpg)


# Configuring the Microsoft Entra ID

The following Microsoft Entra ID configuration demonstrates how to add the FortiGate as an enterprise nongallery application. This application provides SAML SSO connectivity to the Microsoft Entra IdP. Some steps are performed concurrently on the FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/86467e276077405bd6352596798e8f163122d0e1e8d9a2f219bc89f3cefd6e62.jpg)


This example is configured with an Microsoft Entra ID free-tier directory. There may be limitations to managing users in Azure in this tier that are not limited in other tiers. Consult the Microsoft Entra ID documentation for more information. 

There are three steps to configure the Microsoft Entra ID: 

1. Create a new enterprise application. 

2. Configure the SAML SSO settings on the application and FortiGate. 

3. Assign Microsoft Entra ID users and groups to the application. 

# To create a new enterprise application:

1. Log in to the Azure portal. 

2. In the Azure portal menu, click Microsoft Entra ID. 

3. In the left-side menu go Manage $>$ Enterprise applications. 

4. Click New application. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/a8af4b00162290e104e4d5e30c1b3b1947fb92bc52bee72cd15afdc906caaacb.jpg)


# 5. Click Create your own application.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/faf57d5577fb7e7f3d8b432ac89b500e2f492caccb8374e3a9bebb9ac21eb324.jpg)


# 6. Enter a name for the application (SAML-FW-Auth) and select Integrate any other application you don't find in the gallery (Non-gallery).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/0cd29c3715d628e6d743efdf60ee0104abfea835bb26cd2a6b899a7c70cac169.jpg)


# 7. Click Create.

# To configure the SAML SSO settings on the application and FortiGate:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/f2a88c17bbebd1b80f92704d3f66b7094bd8068e00f32c39c407f1872691e029.jpg)


This procedure requires going back and forth between Azure and the FortiGate GUI. Leave the FortiGate GUI open for the entire procedure. 

1. On the Overview page for your new application, go to Manage $>$ Single sign-on and select SAML as the single sign-on method. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/5ce1bbc9ed643b2ed90e06165966f7794071ed9babd6bc11635dc5f7f9d138f6.jpg)


2. The Basic SAML Configuration section in Azure describes the SAML SP entity and links that Azure will reference. Configure these settings on the FortiGate by creating a new SAML server object and defining the SP address. The SP (IP or FQDN) address should be accessible by the user who is authenticating against the firewall. The port used should match the port used by the FortiGate firewall authentication captive portal. By default, this is port 1003 for HTTPS. A captive portal does not need to be configured separately. 

a. Go to User & Authentication $>$ Single Sign-On and click Create New. 

b. Enter a Name for the SAML object, Entra-ID-SAML. 

c. Enter the SP address, 10.1.0.1:1003. The three SP URLs are automatically populated. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/49c2a985a41ad2e95776cb67db2df4b4e9c26c291ebaeb33c1168727dc8e2a89.jpg)


3. In Azure on the Set up Single Sign-On with SAML page, copy the following URLs from the FortiGate to the Basic SAML Configuration section: 

<table><tr><td>From FortiGate</td><td>To Azure field</td></tr><tr><td>Entity ID
(http://10.1.0.1:1003/remote/saml/metadata/)</td><td>Identifier (Entity ID), set to Default</td></tr><tr><td>Assertion consumer service URL
(https://10.1.0.1:1003/remote/saml/login/)</td><td>Reply URL and Sign on URL</td></tr></table>

# From FortiGate

# To Azure field

Single logout service URL 

Logout URL 

(https://10.1.0.1:1003/remote/saml/logout/) 

# 4. Click Save.

Basic SAML Configuration 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/66093c1ac05ce1661f4afb308d6f238c7cb248743a2568be630689c8659963db.jpg)


Identifier (Entity ID) 

http://10.1.0.1:1003/remote/saml/metadata/ 

Reply URL (Assertion Consumer Service URL) 

https://10.1.0.1:1003/remote/saml/login/ 

Sign on URL 

https://10.1.0.1:1003/remote/saml/login/ 

Relay State 

Logout Url 

https://10.1.0.1:1003/remote/saml/logout/ 

# 5. Under the SAML Signing Certificate section, download the Base64 certificate.

SAML Signing Certificate 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/da3c31816c884ede4a986eec32ee5555e8b4d51a2df37c41cf241487fd41778e.jpg)


Status 

977B10FB9D1C087E3105564B1D31B09D247BEBCD 

Thumbprint 

Expiration 

Notification Email 

App Federation Metadata Url 

Certificate (Base64) 

Certificate (Raw) 

# 6. Import the certificate from Azure on the FortiGate as the IdP certificate:

a. Go to System $>$ Certificates and click Create/Import $>$ Remote Certificate. 

b. Upload the certificate from Azure and click OK. The new certificate appears under the Remote Certificate section with the name REMOTE_Cert_(N). 

c. Optionally, rename the certificate in the CLI to give it a more recognizable name: 

```ruby
config vpn certificate remote  
    rename REMOTE_Cert_3 to ENTRA_ID_SAML_FW  
end 
```

# 7. In the Set up <application name> section, copy the URLs from Azure to the FortiGate in the IdP Details section:

Set up SAML-FW-Auth 

You'll need to configure the application to link with Microsoft Entra ID. 

Login URL 

https://login.microsoftonline.com/d7cf19c6-620c-..D 

Microsoft Entra Identifier 

https://sts.windows.net/d7cf19c6-620c-4e76-9d6e... 

Logout URL 

https://login.microsoftonline.com/d7cf19c6-62oc 

a. On the FortiGate, click Next. 

b. For IdP type, select Custom and copy the following from Azure to the corresponding field: 

<table><tr><td>From Azure</td><td>To FortiGate field</td></tr><tr><td>Microsoft Entra Identifier</td><td>Entity ID</td></tr><tr><td>Login URL</td><td>Assertion consumer service URL</td></tr><tr><td>Logout URL</td><td>Single logout service URL</td></tr></table>

c. For Certificate, select the remote certificate imported earlier. 

# 8. In Azure, edit the User Attributes & Claims section. The attributes are returned in the SAML assertion, which the FortiGate uses to verify the user and group. Configuring group matching is optional.

a. Click Add new claim, name it username, and set the Source attribute to user.displayname. The source attribute can be any of the related username fields. The value of the username returned to the FortiGate will be used in logs and monitors to identify the user. 

b. Click Save. 

c. Click Add a group claim and in the Group Claims pane, select All groups. 

d. In Advanced Options, select Customize the name of the group claim. Set the name to group. 

Group Claims × 

Source attribute * 

# Advanced options

group 

Namespace (optional) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/5b26a1da7c1b78081f00a02b1889eca2ec4258fcf31e7e1bdf3efee61d2b0be9.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/c25e18fa736e3c6e9d7fdecbc29c729364c951d6bfc8c33fc684743d6b09cf93.jpg)


e. Click Save. The User Attributes & Claims section displays the update settings. 

User Attributes & Claims 

givenname 

surname 

emailaddress 

name 

username 

group 

Unique User ldentifier 

user.givenname 

usersurname 

user.mail 

user.userprincipalname 

user.displayname 

user.groups 

user.userprincipalname 

9. On the FortiGate, update the Additional SAML Attributes section with the username and group created in Azure: 

a. For Attribute used to identify users, enter username. 

b. For Attribute used to identify groups, enter group. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/51827bf902aabb58e9ffc92f7220b193efdcc545560f6167909d73f61c0ea9dc.jpg)



c. Click Submit.


# To assign Microsoft Entra users and groups to the application:

1. In Azure, go to the application's Overview page. 

2. Go to Manage $>$ Users and groups and click Add user/group. 

3. Click Users to select the users or groups (John Locus is selected in this example). 

4. Click Assign to add the assignment. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/3d3b75f145090b109b85a8b2f69102ac6abc1a4f01b7cd809d34ee474a1dac09.jpg)


# Configuring the FortiGate

The user group, user authentication settings, and firewall policies must be configured on the FortiGate. 

# Configuring the user group

A user group named Azure-FW-Auth is created with the member Entra-ID-SAML. 

Configuring group matching is optional, and the Object ID from Azure is needed for the config match settings. In the Azure default directory, go to Manage $>$ Groups and locate the Object ID for the Firewall group. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/c2f26b6c68eaee533060472a689e81a9a2c8f9d96f035f56152221319f04f396.jpg)


# To configure the user group:

```txt
config user group edit "Azure-FW-Auth" set member "Entra-ID-SAML" config match edit 1 set server-name "Entra-ID-SAML" set group-name "62b699ce-4f80-48c0-846e-c1dfde2dc667" next end next end 
```

# Configuring the user authentication setting

When a user initiates traffic, the FortiGate will redirect the user to the firewall authentication captive portal before redirecting them to the SAML IdP portal. After the SAML IdP responds with the SAML assertion, the user is again redirected to the firewall authentication captive portal. If the firewall portal’s certificate is not trusted by the user, they will receive a certificate warning. Use a custom certificate that the user trusts to avoid the certificate warning. 

# To configure a custom certificate:

1. Go to User & Authentication $>$ Authentication Settings. 

2. For Certificate, select the custom certificate. The custom certificate’s SAN field should have the FQDN or IP from the SP URL. 

Alternatively, assigning a CA certificate allows the FortiGate to automatically generate and sign a certificate for the portal page. This will override any assigned server certificate. In this example, the built-in Fortinet_ CA_SSL is used. 

# To assign a CA certificate:

1. Edit the user setting: 

```ruby
config user setting
set auth-ca-cert "Fortinet_CA_SSL"
end 
```

2. Go to System $>$ Certificates and download the certificate. 

3. Install the certificate into the client’s certificate store. 

# Configuring the firewall policies

Firewall policies must be configured to apply user authentication and still allow users behind the FortiGate to access the Microsoft log in portal without authentication. 

# To configure the firewall policies:

1. Configure a policy to allow traffic to the Microsoft Azure internet service: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

b. Enter the following: 

<table><tr><td>Name</td><td>LAN-to-AuthPortal</td></tr><tr><td>Incoming Interface</td><td>port3</td></tr><tr><td>Outgoing Interface</td><td>Underlay</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>Microsoft-Azure (under Internet Service)</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>NAT</td><td>Enable and select NAT.</td></tr><tr><td>Log Allowed Traffic</td><td>Enable and select All Sessions.</td></tr></table>

c. Configure the other settings as needed. 

d. Click OK. 

2. Configure a policy to apply user authentication: 

a. Click Create New and enter the following: 

<table><tr><td>Name</td><td>LAN-auth-policy</td></tr><tr><td>Incoming Interface</td><td>port3</td></tr><tr><td>Outgoing Interface</td><td>Underlay</td></tr><tr><td>Source</td><td>all, Azure-FW-Auth</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>NAT</td><td>Enable and select NAT.</td></tr><tr><td>Log Allowed Traffic</td><td>Enable and select All Sessions.</td></tr></table>

b. Configure the other settings as needed. 

c. Click OK. 

# Connecting from the client

When the client connects to the internet from a browser, they will be redirected to the Microsoft log in page to authenticate against the Microsoft Entra ID. The FortiGate’s authentication portal certificate should be installed on the client. 

# To connect from the client:

1. On the client, open a browser (such as Firefox) and go to a website. The user is redirected to the Microsoft log in page. 

2. Enter the user credentials. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/fbe20f803d7c9f7fda86e3c4c8047a9ddd0846e753d05916ccdd9a778ba07572.jpg)


3. If the log in attempt is successful, the user is allowed to access the internet 

# Viewing logs and diagnostics

To verify user logins, go to the Dashboard $>$ Assets & Identities and expand the Firewall Users widget, or enter the following in the CLI: 

```txt
diagnose firewallauthlist   
10.1.0.100,John Locus src_mac:02:09:0f:00:03:03 type:fw,id:0,duration:152,idled:7 expire:292,allow-idle:300 server:Entra-ID-SAML packets:in 2097out932,bytes:in 2208241out143741 group_id:2 group_name:Azure-FW-Auth   
-----1listed,0 filtered 
```

To verify user login logs, go to Log & Report $>$ System Events and select the User Events card, or enter the following in the CLI: 

execute log filter category event # execute log filter field subtype user # execute log display 17 logs found. 10 logs returned. 7: date $= 2021 - 09 - 30$ time $= 09:49:25$ eventtime $= 1633020565577584390$ tz $= \text{一} 0 7 0 0$ "logid $=$ "0102043039" type $=$ "event" subtype $=$ "user" level $=$ "notice" vd $=$ "root" logdesc $=$ "Authentication logon" srcip $= 10.1.0.100$ user $=$ "John Locus" authserver $=$ "Entra-ID-SAML" action $=$ "auth-logon" status $=$ "logon" msg="User John Locus added to auth logon" 8: date $= 2021 - 09 - 30$ time $= 09:49:25$ eventtime $= 1633020565577075629$ tz $= \text{一} 0 7 0 0$ "logid $=$ "0102043008" type $=$ "event" subtype $=$ "user" level $=$ "notice" vd $=$ "root" logdesc $=$ "Authentication success" srcip $= 10.1.0.100$ dstip $= 10.1.0.1$ policyid $= 11$ interface $=$ "port3" user $=$ "John Locus" group="Azure-FWAuth" authproto $=$ "HTTPS(10.1.0.100)" action $=$ "authentication" status $=$ "success" reason $=$ "N/A" msg="User John Locus succeeded in authentication" 

If user authentication is successful in Microsoft Entra ID, but their group does not match the one defined in the FortiGate user group, the user will receive a Firewall Authentication Failed message in the browser. A log is also recorded: 

```shell
# execute log filter category event
# execute log filter field subtype user
# execute log display
1: date=2021-09-30 time=10:39:35 eventtime=1633023575381139214 tz=-0700" logid="0102043009"
type="event" subtype="user" level="notice" vd="root" logdesc="Authentication failed"
srcip=10.1.0.100 dstip=10.1.0.1 policyid=11 interface="port3" user="Adam Thompson" group="N/A"
authproto="HTTPS(10.1.0.100)" action="authentication" status="failure" reason="No matched SAML"
user or group name in auth resp" msg="User Adam Thompson failed in authentication" 
```

If a user receives the following error message, this means the user is not assigned to the enterprise application SAML-FW-Auth in Azure. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/2109e5297faeb38d51228053b00e56cfb5d2b6f0f2dadc46195c2bc2b1387104.jpg)


# To troubleshoot SAML issues:

# diagnose debug application samld -1 # diagnose debug enable 

# SAML authentication in a proxy policy

SAML user authentication can be used in explicit web proxies and transparent web proxies with the FortiGate acting as a SAML SP. SAML can be used as an authentication method for an authentication scheme that requires using a captive portal. 

# Topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/c95808fbcb25215b0a5c9f9eb9728867f2fcc6ef00e95ef0f4f2f6eb1b9e3b7f.jpg)


In this configuration, SAML authentication is used with an explicit web proxy. The IdP is a Windows 2016 server configured with ADFS. The LDAP and IdP servers are on the same server. The LDAP server is used as the user backend for the IdP to perform authentication; however, they are not required to be on the same server. 

The authentication and authorization flow is as follows: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/d047971273e2a7721466ca807e482fa35d75bba1452adf99dfd53b3c9ebfd204.jpg)


1. The client opens a browser and visits https://www.google.com. 

2. The browser is redirected by the web proxy the captive portal. 

3. The request is redirected to the IdP's sign-in page. 

4. If the user signs in, the IdP authenticates the user and sends back a SAML assertion message to the user's browser with the user group information. 

5. The browser forwards the SAML assertion response as a HTTP POST to the FortiGate SAML assertion consumer service URL (https://fgt9.myqalab.local:7831/XX/YY/ZZ/saml/login/). 

6. If the FortiGate authentication scheme has a user database configured, the FortiGate will query the LDAP server for the user group information and ignore the user group information from the SAML message. 

7. The user group information is returned. The FortiGate matches the user group information against the LDAP group in the proxy policy group settings. If there is a match, the request is authorized and the proxy policy is matched. 

8. If all policy criteria match successfully, then the webpage is returned to the client. 

# To configure SAML authentication with an explicit web proxy:

1. Enable the web proxy: 

```txt
config web-proxy explicit set status enable set http-incoming-port 8080 end 
```

2. Enable the proxy captive portal: 

```txt
config system interface  
edit "port10"  
set vdom "vdom1"  
set ip 10.1.100.1 255.255.255.0  
set allowaccess ping https ssh snmp http telnet  
set type physical  
set explicit-web-proxy enable  
set explicit-ftp-proxy enable  
set proxy-captive-portal enable  
set snmp-index 12  
next  
end 
```

3. Configure the LDAP server: 

```txt
config user ldap
edit "ldap-10.1.100.198"
set server "10.1.100.198"
set cnid "cn"
set dn "dc=myqalab,dc=local"
set type regular
set username "cn=fosqa1,cn=users,dc=myqalab,dc=local"
set password*****
set group-search-base "dc=myqalab,dc=local"
next
end 
```

4. Configure the user group: 

```txt
config user group edit "ldap-group-saml" set member "ldap-10.1.100.198" next end 
```

5. Configure SAML: 

```shell
config user saml  
edit "saml_user"  
set cert "Fortinet_CA_SSL"  
set entity-id "https://fgt9.myqalab.local:7831/XX/YY/ZZ/saml/metadata/"  
set single-sign-on-uri "https://fgt9.myqalab.local:7831/XX/YY/ZZ/saml/login/" 
```

```batch
set single-loginurl "https://fgt9.myqalab.local:7831/XX/YY/ZZ/saml/login/"  
set idp-entity-id "http://MYQALAB.LC/LA/dads/services/trust"  
set idp-single-sign-on?url "https://myqalab.local/adfs/1s"  
set idp-single-loginurl "https://myqalab.local/adfs/1s"  
set idp-cert "REMOTE_Cert_4"  
set digest-method sha256  
set adfs-claim enable  
set user-claim-type name  
set group-claim-type group  
next  
end 
```

6. Configure the authentication scheme, rule, and setting: 

```txt
config authentication scheme  
edit "saml"  
set method saml  
set saml-server "saml_user"  
set user-database "ldap-10.1.100.198"  
next  
end 
```

```txt
config authentication rule edit "saml" set srcaddr "all" set active-auth-method "saml" next end 
```

```txt
config authentication setting set captive-portal "fgt9.myqalab.local" end 
```

7. Configure the proxy policy: 

```txt
config firewall proxy-policy edit 3 set proxy explicit-web set dstintf "port9" set srcaddr "all" set dstaddr "all" set service "webproxy" set action accept set schedule "always" set logtraffic all set groups "ldap-group-saml" set utm-status enable set profile-protocol-options "protocol" set ssl-ssh-profile "deep-custom" set av-profile "av" next end 
```

When a user goes to www.google.com in a browser that is configured to use the FortiGate as a proxy, the IdP sign-in page appears. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/ee9c9411e474df8cc34dbff6d1aee46f1d2eb50556af41fc59b2ed2e95e1990f.jpg)


# Sample log

7: date=2021-03-16 time=21:11:19 eventtime=1615954279072391030 tz="-0700" logid="0000000010" type $=$ "traffic" subtype $=$ "forward" level $=$ "notice" vd $=$ "vdom1" srcip=10.1.100.143 srcport=53544 srcintf $\stackrel { \cdot } { = }$ "port10" srcintfrole $^ { \ast = }$ "undefined" dstcountry="United States" srccountry="Reserved" dstip=173.194.219.99 dstport $= 4 4 3$ dstintf="port9" dstintfrole="undefined" sessionid=1751272387 service $=$ "HTTPS" wanoptapptype $=$ "web-proxy" proto ${ } = 6$ action $=$ "accept" policyid $^ { = 3 }$ policytype $^ { \ast = }$ "proxypolicy" poluuid="052ae158-7d40-51eb-c1d8-19235c4500c2" trandisp="snat" transip=172.16.200.1 transport=14844 duration $\scriptstyle = 2 6 8$ user="test1@MYQALAB.local" group $=$ "ldap-group-saml" authserver $" =$ "ldap-10.1.100.198" wanin=345633 rcvdbyte=345633 wanout=13013 lanin=5098 sentbyt $\scriptstyle : = 5 6 9 8$ lanout=340778 appcat $=$ "unscanned" 

# SAML authentication in a proxy policy using SCIM

The existing SCIM client support extends to authentication scheme using SAML, allowing scim-client to be used as user-database. 

```txt
config authentication scheme edit <name> set method sm1 set sm1-server <string> set user-database <Authentication server name> next end 
```

# Example

In this example, FortiGate is configured as the SCIM server Service Provider (SP), and FortiAuthenticator is configured as the SCIM client Identity Provider (IdP). Two groups are configured on FortiAuthenticator: scim_group and scim_group2. The scim_group contains one user: example@fortinet-us.com. 

Upon successful configuration, users and groups are provisioned on FortiGate. This setup can leverage SAML to provide access to authenticated users when using explicit web proxy policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/eba276c5ec766bcee3e5903aaecd77f9828a65cf35c6f7dc0c90e254289393ca.jpg)


Ensure the IdP root CA is imported into the FortiGate. Without this, the FortiGate will be unable to verify the IdP server certificate during the synchronization of SCIM client user information. In this example, we are using FortiAuthenticator as the IdP, and after importing, the FortiAuthenticator root certificate is referred to as REMOTE_ Cert_2 in the FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/1de002a9bd9ca8ba81714b1d3325802202d677ce58b49f6a126249a034ad148e.jpg)


# To configure SAML authentication using SCIM with an explicit web proxy in the GUI:

1. Configure FortiGate as an SCIM server: 

a. Allow SCIM access on an interface: 

i. Go to Network $>$ Interfaces and edit the interface. 

ii. In the Administrative Access section, select SCIM. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/cb519e5015eaab1cf07084c5a32282f6b3ff43279205047b983cea99e4f4e6df.jpg)


iii. Click OK. 

b. Configure SCIM client entries: 

i. Go to User & Authentication $>$ SCIM Clients. 

ii. Click Create New. 

iii. Set Status to Enabled, enter a Name, then configure the remaining settings as needed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/e45e7a7e124b9fe6e8942200b86ceabef897da8ee3d97a9ac8193fbe86cd50ff.jpg)


# iv. Click OK.

2. Configure FortiAuthenticator as an SCIM client: 

a. On FortiAuthenticator, use your admin account to log in. 

b. Click Authentication $>$ SCIM $>$ Service Provider. 

c. Click Create New. 

d. Configure the following settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>Test-SCIM</td></tr><tr><td>SCIM endpoint</td><td>https://172.16.200.6:44559/fac-scim/scim/v2</td></tr><tr><td>Access token</td><td>**********</td></tr></table>

e. Configure the remaining settings as required. 

f. Click Save. 

g. Once the setting is saved, double-click the newly created entry to open the settings pane, and click Sync to automatically add existing users to the SCIM server. 

See Service providers for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/08d4cbaa8341f2575ebc5a329ccb455fe83730e79c1592f803e4862e9f8fe325.jpg)


The SCIM endpoint and access token must match the base-url and secret respectively, as configured on the FortiGate. 

Furthermore, an initial synchronization is necessary to commence provisioning for the first time. However, when alterations to identities occur in the IdP, including creation, updating, and deletion, these changes are automatically synchronized with SP in accordance with the SCIM protocol. 

3. In the CLI, verify whether users and groups are provisioned on the FortiGate: 

```txt
# diagnose test scim list-users fac-scim  
example@fortinet-us.com  
total:1  
# diagnose test scim list-groups fac-scim  
displayName externalId  
scim_group 1  
scim_group2 2  
total:2  
# diagnose test scim get-user fac-scim example@fortinet-us.com  
schemas num:1 
```

```txt
[0]:schema:1 id: user_2 userName: example@fortinet-us.com externalId: local3 name: meta: resourceType:User, created:2025-05-27T22:54:15Z,lastModified:2025-05-29T18:11:20Z, location:https://172.16.200.6/fac-scim/scim/v2//Users/user_2,version: 1.0 emails num: 0 groups num:1 groups[O]:value:group_3,\(ref:https://172.16.200.6/fac-scim/scim/v2//Groups/group_3, display:scim_group Active: 1 index: 0 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/d8f12dd05d48b95b845b64a560a04aa6aea73daec17f9ea02f20f84d57fa637a.jpg)


For brevity, only the commands relevant to this enhancement are included. See SAML on page 3290 for more information about configuring SP and IdP. 

4. Configure an authentication scheme and authentication rule to use scim-client as a user-database: 

a. Go to Policy & Objects $>$ Authentication and select Authentication Schemes. 

b. Click Create New $>$ Authentication Scheme. 

c. Configure the following settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>saml</td></tr><tr><td>Method</td><td>SAML</td></tr><tr><td>SAML SSO server</td><td>test_example_saml</td></tr><tr><td>User database</td><td>fac-scim</td></tr></table>

d. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/92668fe1b5a9c31f5c3e4bc45f1c8478babc378792d7f946ce1a05d0d19dfc04.jpg)


e. Click Create New $>$ Authentication Rule. 

f. Configure the following settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>saml</td></tr><tr><td>Source Address</td><td>all</td></tr><tr><td>Authentication Scheme</td><td>Enabled; saml</td></tr></table>

g. Click OK. 

5. Configure the user group: 

a. Go to User & Authentication $>$ User Groups. 

b. Click Create New. 

c. Enter the name saml. 

d. Set Type to Firewall. 

e. Under Remote groups, click Add. 

f. Select test_example_saml from the drop-down menu 

g. Click OK to save the Remote Group. 

h. Click OK to save the User Group. 

6. Enable the web proxy: 

a. Go to Network $>$ Explicit Proxy. 

b. Enable Explicit Web Proxy. 

c. Click Apply to save the setting. 

7. Apply SAML authentication using SCIM with an explicit web proxy: 

a. Go to Policy & Objects $>$ Proxy Policy. 

b. Click Create new. 

c. Configure the following settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>saml</td></tr><tr><td>Type</td><td>Explicit Web</td></tr><tr><td>Outgoing Interface</td><td>port3</td></tr><tr><td>Source</td><td>Address: all
User: saml</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>Always</td></tr><tr><td>Service</td><td>webproxy</td></tr><tr><td>Action</td><td>Accept</td></tr><tr><td>Log Allowed Traffic</td><td>Enabled; All Sessions</td></tr></table>

When a user goes to www.fortinet.com in a browser that is configured to use the FortiGate as a proxy, the authentication window will pop-up in the browser. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/5b93e190da355940ffe5f7a9e8b9831a18a63c83f8b1a2aad0db5207333f181b.jpg)


After entering user credentials and successfully passing authentication, the Fortinet page opens successfully. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/f03501d8e5b41f0c4898e553f386afdb11f9bce259ad755c9902d5338cc7e83e.jpg)


Log are displayed in Log & Report. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/63dbbef506807b47338daab4964daf28d77d1a35e0f0634b739cc302593d8444.jpg)


# To configure SAML authentication using SCIM with an explicit web proxy in the CLI:

1. Configure FortiGate as an SCIM server: 

a. Allow SCIM access on an interface: 

```txt
config system interface edit port3 append allowaccess scim next end 
```

b. Configure SCIM client entries: 

```shell
config user scim  
edit "fac-scim"  
set status enable  
set base-uri "https://172.16.200.6/fac-scim/scim/v2/"  
set auth-method base  
set secret ******  
set certificate REMOTE_Cert_2  
set client-identity-check disable  
next  
end 
```

2. Configure FortiAuthenticator as an SCIM client: 

a. On FortiAuthenticator, use your admin account to log in. 

b. Click Authentication $>$ SCIM > Service Provider. 

c. Click Create New. 

d. Configure the following settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>Test-SCIM</td></tr><tr><td>SCIM endpoint</td><td>https://172.16.200.6:44559/fac-scim/scim/v2</td></tr><tr><td>Access token</td><td>**********</td></tr></table>

e. Configure the remaining settings as required. 

f. Click Save. 

g. Once the setting is saved, double-click the newly created entry to open the settings pane, and click Sync to automatically add existing users to the SCIM server. 

See Service providers for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/bcc871f6d63cacadbeebe773ab3b26a0eb5b3b1d79aab13c44a3c3bda6046964.jpg)


The SCIM endpoint and access token must match the base-url and secret respectively, as configured on the FortiGate. 

Furthermore, an initial synchronization is necessary to commence provisioning for the first time. However, when alterations to identities occur in the IdP, including creation, updating, and deletion, these changes are automatically synchronized with SP in accordance with the SCIM protocol. 

3. Verify whether users and groups are provisioned on the FortiGate: 

```yaml
# diagnose test scim list-users fac-scim
example@fortinet-us.com
total:1
# diagnose test scim list-groups fac-scim
displayName externalId
scim_group 1
scim_group2 2
total:2
# diagnose test scim get-user fac-scim example@fortinet-us.com
schemas num: 1
[0]:schema: 1
id: user_2
userName: example@fortinet-us.com
externalId: local3
name:
meta: resourceTypecolon, created:2025-05-27T22:54:15Z, lastModified:2025-05-29T18:11:20Z,
location:https://172.16.200.6/fac-scim/scim/v2//Users/user_2,version: 1.0
emails num: 0
groups num:1
groups[0]: value:group_3, $ref:https://172.16.200.6/fac-scim/scim/v2//Groups/group_3,
display:scim_group
Active: 1
index: 0 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/62b5bb19b9f63d7cddbd7b5bb5dcd121e3c0ece21c354ea29f96e8158094614d.jpg)


For brevity, only the commands relevant to this enhancement are included. See SAML on page 3290 for more information about configuring SP and IdP. 

4. Configure an authentication scheme and authentication rule to use scim-client as a user-database: 

```txt
config authentication scheme
edit "saml"
set method saml
set saml-server "test_example_saml"
set user-database "fac-scim"
next
end
config authentication rule
edit "saml"
set srcaddr "all"
set active-auth-method "saml"
next
end 
```

5. Configure the user group: 

```txt
config user group edit "ldap-group-saml" set member "ldap-10.1.100.198" 
```

```txt
next end 
```

6. Enable the web proxy: 

```txt
config web-proxy explicit set status enable set http-incoming-port 8080 end 
```

7. Apply SAML authentication using SCIM with an explicit web proxy: 

```txt
config firewall proxy-policy edit 1 set name"saml" set proxy explicit-web set dstintf"port3" set srcaddr "all" set dstaddr "all" set service"webproxy" set action accept set schedule"always" set logtraffic all set groups"saml" next end 
```

When a user goes to www.fortinet.com in a browser that is configured to use the FortiGate as a proxy, the authentication window will pop-up in the browser. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/ab1eccd359de1023ab891de4d18db760f140c1e2684095b1eaafa935e75a9e08.jpg)


After entering user credentials and successfully passing authentication, the Fortinet page opens successfully. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/df48cb0316164a8e9389e5f6f085693f065299b97bb996fccb83d723b41ba737.jpg)


Log are displayed in Log & Report. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/38a8b496788cbc4fbadb6631633d6b6d84d8b395d185a0b5f81b85f6034c3a20.jpg)


# Local entries for SAML users

FortiOS supports SAML users when configuring local users, expanding its ability to define individual remote users for policy enforcement. 

Administrators can create local entries for SAML users, enabling precise, user-specific control in both firewall policies and agentless VPNs. This streamlines policy management and enhances flexibility for environments using SAML authentication. 

A working SAML IdP connection must already be configured. 

# To configure a local SAML user in the GUI:

1. Go to User & Authentication $>$ Single Sign-On and confirm that a SAML IdP connection is configured. See SAML for more information. 

2. Go to User & Authentication $>$ User Definition and click Create New. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/97e2a9083af8f0d13a1fd3f988008ce9c215c89f6afe9264093f79a114a9634a.jpg)


3. Select SAML User, then click Next. 

4. Enter a Username and select a SAML SSO Server, then click Next. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/4f9e0905f982cc37980dd3d8c841853d17b245d50ff270957667527f104309e8.jpg)


5. Optionally, enable and configure Two-factor Authentication, then click Next. 

6. Add the SAML user to a local user group, then click Submit. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/5f3a341f36e5d0e90a7c88688dabf7f1a6ae19f040fd680c0d785eec6cc89f98.jpg)


# To configure a local SAML user in the CLI:

1. Make sure that a SAML server is configure: 

```shell
show user saml  
edit "FW-saml-fac"  
set entity-id "http://10.1.100.7:1000/metadata/"  
set single-sign-on-uri "https://10.1.100.7:1003/saml/acs"  
set single-login-uri "https://10.1.100.7:1003/saml/sls"  
set idp-entity-id "http://10.1.100.195/saml-idf/77778888/metadata/"  
set idp-single-sign-on-uri "https://10.1.100.195/saml-idf/77778888/login/"  
set idp-single-login-uri "https://10.1.100.195/saml-idf/77778888/login/"  
set idp-cert "REMOTE_Cert_2"  
set user-name "username"  
set group-name "group"  
set digest-method sha1  
next  
end 
```

2. Configure the local user as a SAML user, and map them to the SAML user: 

```txt
config user local  
edit "facusr"  
set type saml  
set saml-server "FW-saml-fac"  
next  
end 
```

3. Optionally, add the user to a group: 

```txt
config user group edit "local-saml-group" set member "facusr" next end 
```

# Verification

# To test the local SAML user on an agentless VPN portal in the GUI:

1. Add the user to an agentless VPN portal mapping: 

a. Go to VPN > Agentless VPN Settings. 

b. In the Authentication/Portal Mapping table click Create New. 

c. Set Users/Groups to the SAML user. The user group that the SAML user was added to could also be used. 

d. Set Portal to web-access. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/07b0b89f9b32943a61d6b4a33e50fb5663956d0b2d12831e27b43e619d56e45f.jpg)


e. Click OK. 

f. Click Apply. 

2. On a client PC, connect to the agentless VPN portal and enter valid SAML user credentials for authentication to access the portal page. 

3. On the FortiGate, check the connection in the FortiView VPN widget. 

# To test the local SAML user on an agentless VPN portal in the CLI:

1. Add the user to an agentless VPN portal mapping: 

```txt
config vpn ssl settings config authentication-rule edit 1 set users "facusr" set portal "web-access" next end   
end 
```

The user group that the SAML user was added to could also be used: 

```txt
config vpn ssl settings
    config authentication-rule
    edit 1
    set groups "local-saml-group"
    next
    end
end 
```

2. On a client PC, connect to the agentless VPN portal and enter valid SAML user credentials for authentication to access the portal page. 

3. On the FortiGate, check the connection: 

```txt
get vpn ssl monitor   
Agentless VPN Login Users: Index|User |Group|Auth Type|Idle-Timeout|Auth-Timeout|From HTTP in/out|HTTPS in/out|Two-factor Auth|   
0| facuser|N/A |256(1)|273|28772 10.1.100.188|0/0|0/0|0| 
```

# To test the local SAML user used in a policy in the CLI:

1. Add the user to a firewall policy: 

```txt
config firewall policy edit2 set users"facusr" next end 
```

The user group that the SAML user was added to could also be used: 

```txt
config firewall policy edit2 set groups"local-saml-group" next end 
```

2. On a client PC, use a browser to connect to an external website. The browser will redirect to the IdP login screen for authentication. 

3. Enter valid SAML user credentials for authentication. After successful authentication, the browser reroutes to the external website. 

4. On the FortiGate, check the list of authenticated users: 

```txt
diagnose firewallauthlist   
10.1.100.188, facuser src_mac:00:0c:29:44:be:b9 type:fw,id:0,duration:63,idled:12 expire:237 flag(804):hard no_idle server:FW-saml-fac packets:in 29 out 39,bytes: in 12594 out 4409 user_id:16777229 group_id: group_name:   
-----1listed,0filtered------ 
```

# Per-Session SAML authentication logging and logout support for ZTNA and explicit proxy users NEW

FortiGate supports per-session SAML authentication logging for identical usernames from the same IP address for proxy policies, which are used with ZTNA and explicit proxy configurations. When sessionbased authentication with cookies is enabled and SAML is configured, with the added session logout option enabled, ZTNA and explicit proxy users can log out individually from each browser session. 

The FortiGate configured as SAML Service Provider (SP) generates a unique logout URL for the individual user or session that can be used to sign the user out from both the SP and the SAML Identity Provider (IdP). The SAML single signout flow between client, SP (FortiGate), and IdP is as follows: 

1. The client uses the SP single-logout-url configured on the FortiGate to send a logout request to the FortiGate as SP. 

2. The FortiGate logs out of the local user corresponding to the SAML assertion and returns a unique IdP logout URL to the client. 

3. The client uses this unique IdP logout URL to send a logout request to the IdP. 

4. When the session has been logged out on the IdP, the FortiGate receives a SAML logout response. 

The session-logout option in the proxy policy authentication rule can be enabled to turn on additional session tracking to support SAML single sign out: 

config authentication rule edit $<$ name $>$ set ip-based disable set active-auth-method $<  <$ auth_method $>$ set web-auth cookie enable set session-login enable next end 

By default, session-logout is disabled. The option is only available when the following conditions are satisfied: 

1. Session-based authentication is enabled (set ip-based disable). 

2. Device certificate as authentication cookie is enabled (set web-auth-cookie enable). 

3. SAML authentication is used: 

a. set active-auth-method refers to an authentication scheme using SAML. 

b. SAML configuration for SP and IdP are validly configured on the FortiGate. See SAML on page 3290. 

# Example

This example demonstrates an explicit proxy configuration using SAML SSO authentication with sessionlogout enabled to enable session tracking, required for SAML single sign out. 

# To configure a SAML server and SAML user group:

```shell
config user saml  
edit "saml"  
set cert "Fortinet_CA_SSL"  
set entity-id "http://192.0.2.1/remote/saml/metadata/"  
set single-sign-on-uri "https://192.0.2.1:7831/remote/saml/login"  
set single-login-uri "https://192.0.2.1:7831/remote/saml/login"  
set idp-entity-id "http://198.51.100.1/saml-idp/saml/metadata/"  
set idp-single-sign-on-uri "https://198.51.100.1/saml-idp/saml/login/"  
set idp-single-login-uri "https://198.51.100.1/saml-idp/saml/login/"  
set idp-cert "SAML"  
set user-name "Username"  
set group-name "Group" 
```

```txt
set digest-method sha1 next end 
```

```txt
config user group edit "saml_group" set member "saml" next end 
```

The single-logout-URL of https://192.0.2.1:7831/remote/saml/logout will be used by the client to initiate SAML single sign out. 


To configure the authentication rule and scheme to match the new SAML server:


```ruby
config authentication rule
edit "saml_rule"
set srcaddr "all"
set ip-based disable
set active-auth-method "samlscheme"
set web-auth-cookie enable
set cors-stateful enable
set cors-depth 8
set session-login enable
next
end 
```

```txt
config authentication scheme edit "samlscheme" set method sml set sml-server "saml" next end 
```


To enable user group authentication in a firewall proxy-policy:


```txt
config firewall proxy-policy edit 1 set proxy explicit-web set dstintf "port3" set srcaddr "all" set dstaddr "all" set service "webproxy" set action accept set schedule "always" set logtraffic all set groups "saml_group" set ssl-ssh-profile "deep-custom" next end 
```

# To test SAML session tracking and single sign out :

1. On a client PC, access one website (website 1) from one web browser (browser 1) and access another web site (website 2) from another web browser (browser 2). The FortiGate will record user information from different browsers with the same IP address. 

2. The SAML IdP will present an authentication page when accessing website 1 from browser 1. Enter your username and password in the authentication page. Observe website 1 load as expected. 

3. The SAML IdP will present an authentication page when accessing website 2 from browser 2. Enter your username and password in the authentication page. Observe website 2 load as expected. 

4. In the CLI, check the WAD user list 

```asm
# diagnose wad user list  
ID: 2, VDOM: vdom1, IPv4: 10.1.100.52  
user name : smluser  
worker : 22  
duration : 40  
auth_type : Session  
auth_method : SAML  
pol_id : 1  
g_id : 10  
user_based : 0  
expire : no  
LAN:  
bytes_in=461676 bytes_out=5421390  
WAN:  
bytes_in=5331093 bytes_out=597696  
ID: 3, VDOM: vdom1, IPv4: 10.1.100.52  
user name : smluser  
worker : 22  
duration : 12  
auth_type : Session  
auth_method : SAML  
pol_id : 1  
g_id : 10  
user_based : 0  
expire : no  
LAN:  
bytes_in=33402 bytes_out=2253163  
WAN:  
bytes_in=2238161 bytes_out=81347 
```

Observe two sets of user information entries corresponding to the two SAML authenticated sessions. 

5. Go to Dashboard $>$ Status and expand the Firewall Users widget. Observe the two user sessions: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/d4beff6da72da9af6e8285d8b527f86519b4e683a06d4e68200decd58d6e7a82.jpg)


6. View the traffic logs and note the unique session IDs for the websites visited: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/0c92cb6635597f54bcec01b9c08abedc93bd3bffb004d6a437c9f3c7c8ae4db1.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/829025d5e8df2a9f7763f9640e887d479d0f730beebcf2db6423f7e8d9b76f77.jpg)


7. Recall from the SAML server configuration that the single-logout-URL of https://192.0.2.1:7831/remote/saml/logout was configured. On the client in web browser 2, initiate a SAML single sign out by accessing https://192.0.2.1:7831/remote/saml/logout. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/cf1689be5003916db28cd9b88d29b45e8e22697e82e14ed16b7d30a52d691127.jpg)


# SAML Single Sign-Out

User samluser has been logged out. You can close the browser. 

8. Check that the user information for the first SAML authenticated session for web browser 1 is still present: 

```txt
diagnose wad user list   
ID:2,VDOM:vdom1,IPv4:10.1.100.52 user name :samluser worker :22 duration :133 auth_type :Session auth_method :SAML pol_id :1 g_id :10 user_based :0 expire :no LAN: 
```

```txt
bytes_in=461676 bytes_out=5421755  
WAN:  
bytes_in=5331434 bytes_out=597899 
```

9. Go to Dashboard $>$ Status, expand the Firewall Users widget, and see the first user session corresponding to web browser 1: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/c172fc7cf34673a03aa177d3aef41f9e752a19a82ba55d9091c6cdf74ab4c9d2.jpg)


10. Check the traffic logs and note the unique session ID for the SAML log out request: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/b8a973638489bdf163be5ee9fdf0485668604ae19bacb4e61258ec1c5cffc9e9.jpg)


# TACACS+ servers

TACACS+ is a remote authentication protocol that provides access control for routers, network access servers, and other network devices through one or more centralized servers. 

FortiOS sends the following proprietary TACACS+ attributes to the TACACS+ server during authorization requests: 

<table><tr><td>Attribute</td><td>Description</td></tr><tr><td>service=&lt;name&gt;</td><td>User must be authorized to access the specified service.</td></tr><tr><td>memberof</td><td>Group that the user belongs to.</td></tr><tr><td>admin PROF</td><td>Administrator profile (admin access only).</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/f0e93b65f7848037116e6ed0082805db0b31d08fd10b54bad15943f1186528db.jpg)


Only memberof and admin_prof attributes are parsed in authentication replies. 

You can configure up to ten remote TACACS $^ +$ servers in FortiOS. You must configure at least one server before you can configure remote users. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/843e1980264ec02889232858e2d310287aa96402637d1e7f76c6d790678fab76.jpg)


A TACACS+ server must first be added in the CLI to make the option visible in the GUI. 

# To configure TACACS+ authentication in the CLI:

1. Configure the TACACS+ server entry: 

```txt
config user tacacs+ edit "TACACS-SERVER" set server <IP address> set key <string> set authen-typeascii set source-ip <IP address> next end 
```

2. Configure the remote user group: 

```txt
config user group edit "TACACS-GROUP" set group-type firewall set member "TACACS-SERVER" next   
end 
```

3. Configure the remote user: 

```tcl
config system admin  
edit TACACS-USER  
set remote-auth enable  
set accprofile "super_admin"  
set vdom "root"  
set wildcard enable  
set remote-group "TACACS-GROUP" 
```

```txt
next end 
```

# To configure a TACACS+ server in the GUI:

1. Go to User & Authentication $>$ TACACS+ Servers. 

2. Click Create New. 

3. Configure the following settings: 

<table><tr><td>Name</td><td>Enter the TACACS+ server name.</td></tr><tr><td>Authentication Type</td><td>Select the authentication type used for the TACACS+ server. Selecting Auto tries PAP, MSCHAP, and CHAP, in that order.</td></tr><tr><td>Server IP/Name</td><td>Enter the domain name or IP address for the primary server.</td></tr><tr><td>Server Secret</td><td>Enter the key to access the primary server.</td></tr></table>

4. Click OK. 

# SCIM servers

System for Cross-domain Identity Management (SCIM) is an open-standard protocol that facilitates the exchange of identity data between platforms. See the following RFCs for more information: 

l See RFC 7642 for information about definitions, overview, concepts, and requirements. 

l See RFC 7643 for information about the core schema. 

l See RFC 7644 for information about the protocol. 

SCIM is based on a client-server model where the client is usually an identity provider (IdP) that maintains a directory of user identities, and the server is typically a service provider (SP). The client sends user and group information to the server, enabling automatic provisioning of users and groups between the SP and IdP. 

With SCIM servers, FortiGate can communicate with an Identity Provider (IdP) using the SCIM 2.0 protocol, which facilitates the automatic provisioning of users and groups on FortiGate. Once users and groups are provisioned on FortiGate, they can be used with SAML to provide user authentication. 

The config system global command includes SCIM settings: 

```html
config system global set scim-http-port <integer> set scim-https-port <integer> set scim-server-cert <string> end 
```

```txt
scim-http-port <integer> Specify the port on which the SCIM server will listen for HTTP requests (default = 44558). 
```

<table><tr><td>scim-https-port &lt;integer&gt;</td><td>Specify the port on which the SCIM server will listen for HTTPS requests (default = 44559).</td></tr><tr><td>scim-server-cert &lt;string&gt;</td><td>Specify the certificate that will be used if the HTTPS protocol is being used to communicate with the SCIM client. The certificate used by FortiGate must be trusted by the SCIM client.</td></tr></table>

# To allow SCIM access in the GUI:

1. Go to Network $>$ Interfaces. 

2. Create or edit an interface. 

3. In the Administrative Access section, select SCIM. 

4. Click OK. 

# To allow SCIM access in the CLI:

For IPv4: 

```txt
config system interface edit <name> append allowaccess scim next end 
```

For IPv6: 

```txt
config system interface edit <name> .. config ipv6 append ip6-allowaccess scim end next   
end 
```

# To specify the SCIM server certificate and HTTP(S) port in the GUI:

1. Go to System $>$ Settings. 

2. In the SCIM Settings section, configure the HTTP port, HTTPS port, and Server certificate as required. 

3. Click Apply. 

# To specify the SCIM server certificate and HTTP(S) port in the CLI:

```txt
config system global set scim-http-port <port> set scim-https-port <port> set scim-server-cert <certificate> end 
```

# To configure SCIM clients in the GUI:

1. Go to User & Authentication $>$ SCIM Clients, and click Create New. 

2. Set Status to Enabled, enter a Name, then configure the remaining settings as needed. 

3. Click OK. 

# To configure SCIM clients in the CLI:

```txt
config user scim  
edit <name>  
    set status {enable| disable}  
    set base-uri <string>  
    set authe-method {token | base}  
    set token-certificates <name>  
    set secret <passwd>  
    set certificate <name>  
    set client-identity-check {enable| disable}  
    next  
end 
```

```txt
status {enable| disable} Enable/disable System for Cross-domain Identity Management (SCIM).   
base-uri <string> Server URL to receive SCIM create, read, update, delete (CRUD) requests. 
```

```txt
auth-method {token | base} TLS client authentication methods (default = bearer token).  
token-certificate <name> Certificate for token verification. 
```

```txt
secret <passwd> Secret for token verification or base authentication. 
```

```txt
certificate <name> Certificate for client verification during TLS handshake. 
```

```txt
client-identity-check Enable/disable client identity check. {enable| disable} 
```

# To add a SCIM client to SAML server configuration in the GUI:

1. Go to User & Authentication $>$ Single Sign-On and edit an existing entry or click Create New to create a new single sign-on. 

2. In the Additional SAML Attributes section, enable SCIM client and select a SCIM client. 

3. Click OK. 

# To add a SCIM client to SAML server configuration in the CLI:

```txt
config user saml
edit <name>
    set scim-client <name>
    set scim-group-attr-type {display-name | external-id}
    next
end 
```

# Example

In this example, FortiGate is configured as the SCIM server (SP), and FortiAuthenticator is configured as the SCIM client (IdP). Two groups are configured on FortiAuthenticator: IT and Pochiya clan. The groups contain the following users: 

l The IT group contains three users: admin, sk, and sy. 

l The Pochiya clan group contains two users: naynay and kiki. 

Upon successful configuration, users and groups are provisioned on FortiGate. This setup can leverage SAML to provide access to authenticated users. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/fc58dc70af26fdab8757dc2ab03f1582a50d6ab316c589ccee53a7eb2ab7ee68.jpg)


# To configure FortiGate as an SCIM server in the GUI:

1. Allow SCIM access on an interface: 

a. Go to Network $>$ Interfaces and edit the interface. 

b. In the Administrative Access section, select SCIM. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/8872edff3841578f7bfebd3e6a75bc73fa329f7f728b7c5a6b153650cbe2c104.jpg)


c. Click OK. 

2. Specify the SCIM server certificate: 

a. Go to System $>$ Settings. 

b. In the SCIM Settings section, set Server certificate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/f8b33772c66d5141751278aa4d4cebc7fae0de02f664b8786ba3d15dde7bee2a.jpg)


c. Click Apply. 

3. Configure SCIM client entries: 

a. Go to User & Authentication $>$ SCIM Clients, and click Create New. 

b. Set Status to Enabled, enter a Name, then configure the remaining settings as needed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/9c81a36089e7bbb93e451b4726a08eef59a644fd4752bdffa15438143efe2eb8.jpg)


c. Click OK. 

# To configure FortiGate as an SCIM server in the CLI:

1. Allow SCIM access on an interface: 

In IPv4: 

```txt
config system interface edit port2 append allowaccess scim next   
end 
```

In IPv6: 

```txt
config system interface  
edit port2  
...  
config ipv6  
append ip6-allowaccess scim  
end  
next  
end 
```

2. Specify the SCIM server certificate: 

```txt
config system global set scim-server-cert SCIM-Demo-CA-SSL end 
```

3. Configure SCIM client entries: 

```shell
config user scim  
edit "SCIM-server-to-FAC"  
set status enable  
set base-uri https://10.88.0.254/scim/v2  
set auth-method base  
set secret *** 
```

```txt
set certificate REMOTE_Cert_2 set client-identity-check enable next end 
```

# To configure FortiAuthenticator as an SCIM client:

1. On FortiAuthenticator, use your admin account to log in. 

2. Click Authentication $>$ SCIM > Service Provider. 

3. Click Create New, and configure the following settings: 

Name 

Test-SCIM 

SCIM endpoint 

https://10.88.0.254:44559/scim/v2 

Access token 

********** 

4. Configure the remaining settings as required, and click Save. 

5. Once the setting is saved, double-click the newly created entry to open the settings pane, and click Sync to automatically add existing users to the SCIM server. 

See Service providers for more information 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/c096136ca077cf2ca3dc753724eea4b7861de38d48bce9a3d9b58bce81fdc135.jpg)


The SCIM endpoint and access token must match the base-url and secret respectively, as configured on the FortiGate. 

Furthermore, an initial synchronization is necessary to commence provisioning for the first time. However, when alterations to identities occur in the IdP, including creation, updating, and deletion, these changes are automatically synchronized with SP in accordance with the SCIM protocol. 

# To verify whether users and groups are provisioned on FortiGate:

```txt
diagnose test scim list-clients There are 1 clients in vdom. id:1 name:SCIM-server-to-FAC 
```

```txt
diagnose test scim list-groups SCIM-server-to-FAC IT   
pochiya clan   
total:2 
```

```txt
diagnose test scim list-users SCIM-server-to-FAC   
admin   
kiki   
naynay   
sk   
sy 
```

# To add a SCIM client to SAML server configuration in the GUI:

1. Go to User & Authentication $>$ Single Sign-On and edit an existing entry or click Create New to create a new single sign-on. 

2. In the Additional SAML Attributes section, enable SCIM client and select the SCIM client. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/08b7b1c4bde7f3db9476b999a4aa2c275685fa2e9bac097ec25589962ba1578a.jpg)


3. Click OK. 

# To add the SCIM group to a SAML server configuration in the CLI:

```txt
config user saml edit "SCIM-SAML" set scim-client "SCIM-server-to-FAC" set scim-group-attr-type {display-name | external-id} next end 
```

# Modify the SAML user group used in the firewall policy

The configuration in this topic incorporates all the SCIM groups configured on FortiAuthenticator and enables all users to authenticate. However, if you want to limit authentication to users who belong to specific groups, such as the IT group, the following additional configuration is necessary: 

# To modify the SAML user group used in the firewall policy in the GUI:

1. Go to User & Authentication $>$ User Groups and click Create New. Firewall is selected as the default Type. 

2. Enter the group name, such as saml-scim. 

3. In the Remote Groups section, click Add. 

4. Set Remote Server to the SAML user, SCIM-SAML. 

5. For the Groups, select Specify, then click the text box to see the groups pulled from SCIM client as Suggestions. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/4d595d60a0222521d3bb4cdd3b4285bbe5c0305382a284b97f5e42af3b13cd41.jpg)


6. Select the required group then click OK. 

# To modify the SAML user group used in the firewall policy in the CLI:

```txt
config user group edit saml-scim set member "SCIM-SAML" config match edit 1 set server-name "SCIM-SAML" set group-name "IT" next end next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/03609d9d970d642ef2c6ff0b23e1f281a85f9b190e436103e1b2c518caa2b15b.jpg)


For brevity, only the commands relevant to this enhancement are included. See SAML on page 3290 for more information about configuring SP and IdP. 

# Bearer token authentication for SCIM servers

Bearer token authentication can be used for SCIM to improve security between the SCIM server and client. Bearer tokens generated by FortiOS can be temporary or long lived, and the SCIM client can verify the token. 

Use the execute gen-token command to generate bearer tokens. The command is available for each VDOM. 

<table><tr><td colspan="2">execute gen-token &lt;type&gt;&lt;string&gt;&lt;algorithm&gt;&lt;expire&gt;</td></tr><tr><td>(type)</td><td>Type for token generation:
• cert: certificate
• key: pre-shared key</td></tr><tr><td>&lt;string&gt;</td><td>Name of the certificate or pre-shared key for token generation.</td></tr><tr><td>&lt;algorithm&gt;</td><td>Algorithm for token generation. Ensure that the signing algorithm supports the type.
Available algorithms:</td></tr><tr><td colspan="2">·When the type is cert: RS256, RS384, RS512, ES256, ES384, or ES512.
·When the type is key: HS256, HS384, or HS512.</td></tr><tr><td>&lt;expire&gt;</td><td>Expire interval, in hours (1 - 32767, 0 = long lived).
When the token expires, administrators must manually generate another token on FortiGate and copy it to the SCIM client.</td></tr></table>

Use the config user scim command to configure token verification. 

# Example

This example explains how to generate a certificate type of bearer token and configure verification of the bearer token. 

When generating a bearer token on FortiGate, remember: 

l You can use any of the built-in or custom certificates available in the local certificate store. 

l You must select a signing algorithm that supports the certificates. 

l When the bearer token expires, the administrator must manually generate a new bearer token on FortiGate and copy the token to the SCIM client. 

# To generate a bearer token:

1. Enter execute gen-token cert to display the list of certificates available in the local certificate store: Custom and built-in certificates are displayed, and either can be used to generate tokens. In this example, FGT401E-II-SAN-all is a custom certificate, and Fortinet_CA_SSL is a built-in certificate. 

```txt
execute gen-token cert <string> Certificate or preshared-key for token generation. Available certificates: FGT401E-II-SAN-all local Fortinet_CA_SSL local Fortinet_CA_untrusted local Fortinet_Factory local Fortinet_Factory_Backup local Fortinet_GUI_PServer local Fortinet_SSL local Fortinet_SSL_DSA1024 local Fortinet_SSL_DSA2048 local Fortinet_SSL_ECDSA256 local Fortinet_SSL_ECDSA384 local Fortinet_SSL_ECDSA521 local Fortinet_SSL_ED448 local Fortinet_SSL_ED25519 local Fortinet_SSL_RSA1024 local Fortinet_SSL_RSA2048 local Fortinet_SSL_RSA4096 local 
```

2. Enter ? to display additional information: 

```markdown
# execute gen-token cert
Please specify <certificate or preshaled-key> <algorithm> <expire>. 
```

3. Enter the certificate name and ? to display additional information: 

In this example, the FGT401E-II-SAN-all certificate is specified. 

```txt
execute gen-token cert FGT401E-II-SAN-all  
<Algorithm> Algorithm for token generation.  
Please ensure that the signing algorithm matches the type of certificate and its corresponding private key.  
Available Algorithms:  
RS256, RS384, RS512, ES256, ES384, ES512 for cert.  
HS256, HS384, HS512 for key. 
```

4. Enter the algorithm and ? to display additional information: 

In this example, the RS256 algorithm is specified. 

```txt
execute gen-token cert FGT401E-II-SAN-all RS256 <Expire> Expire interval in hours, 0 for long live token. 
```

5. Enter the expiration value: 

In this example, no expiration time (0) is specified. 

```batch
execute gen-token cert FGT401E-II-SAN-all RS256 0 
```

The following values display after successful token generation: 

```txt
Added key:iat val:1732547333  
Generated token:eyAidHlwIjogIkpXVCIsICJhbGciOxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx 
```

6. Copy the Generated token to your SCIM client. 

```javascript
Generated token:eyAidHlwIjogIkpXVCIsICJhbGciOXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX 
```

l On FortiAuthenticator, the generated token is called an access token. 

l For Azure, the generated token is called a secret token. 

# To configure verification of the bearer token:

1. Configure the certificate name or pre-shared key to use for verification of the bearer token. 

In this example, a certificate (cert) type of bearer token is configured. You must specify the same certificate used to generate the bearer token: 

```tcl
config user scim  
edit "SCIM-server-to-FAC"  
set id 1  
set status enable  
set baseurl "https://10.1.100.7/SCIM-server-to-FAC/scim/v2/"  
set auth-method token  
set token-certificate "FGT401E-II-SAN-all"  
set certificate "REMOTE_Cert_1" 
```

```txt
set client-identity-check disable next end 
```

When using a pre-shared key (key), you must specify the same value used to generate the bearer token, for example: 

```txt
config user scim  
edit "SCIM-server-to-FAC"  
set id 1  
set status enable  
set baseurl "https://10.1.100.8/SCIM-server-to-FAC/scim/v2/"  
set auth-method token  
set secret ENC mSoyZXvQ/tM1v1V0uS31D0rCZRNQ383JiXXXXXXXXXXXXXX"  
set certificate "REMOTE_Cert_2"  
set client-identity-check disable  
next  
end 
```

# FortiTokens

FortiTokens are security tokens used as part of a multi-factor authentication (MFA) system on FortiGate and FortiAuthenticator. A security token is a 6-digit or 8-digit (configurable) one-time password (OTP) that is used to authenticate one's identity electronically as a prerequisite for accessing network resources. FortiToken is available as either a mobile or a physical (hard) token. Mobile tokens can be purchased as a license, or consumed with points as part of the FortiIdentity Cloud (formerly FortiToken Cloud) service. 

FortiToken Mobile and physical FortiTokens store their encryption seeds on the cloud. FortiToken Mobile seeds are generated dynamically when the token is provisioned. They are always encrypted whether in motion or at rest. 

You can only register FortiTokens to a single FortiGate or FortiAuthenticator for security purposes. This prevents malicious third parties from making fraudulent requests to hijack your FortiTokens by registering them on another FortiGate or FortiAuthenticator. If re-registering a FortiToken Mobile or Hard Token on another FortiGate is required, you must contact Fortinet Customer Support. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/1510a9a4e391d8c8fc901a7027f5dbdb593516340c2854f33885afb5ce5c6b64.jpg)


To migrate FortiToken Mobile tokens from FortiAuthenticator to FortiIdentity Cloud, see Migrating FTM tokens from FortiAuthenticator to FortiIdentity Cloud. 

Common usage for FortiTokens includes: 

l Applying MFA to a VPN dialup user connecting to the corporate network 

l Applying MFA to FortiGate administrators 

l Applying MFA to firewall authentication and captive portal authentication 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/de21fe44bd6ef748b9a6763f23b469172e4ab44a658f2c85c91e7856aa5c7d42.jpg)


The MFA process commonly involves: 

l Something you know: User password 

l Something you have: The FortiToken OTP 

A third factor of authentication is added to the authentication process: 

l Something you are: Your fingerprint or face 

To enable the third factor, refer to the Activating FortiToken Mobile on a mobile phone on page 3353 section. 

# The following illustrates the FortiToken MFA process:

1. The user attempts to access a network resource. 

2. FortiOS matches the traffic to an authentication security policy and prompts the user for their username and password. 

3. The user enters their username and password. 

4. FortiOS verifies their credentials. If valid, it prompts the user for the FortiToken code. 

5. The user views the current code on their FortiToken. They enter the code at the prompt. 

6. FortiOS verifies the FortiToken code. If valid, it allows the user access to network resources. 

# If the FortiToken has drifted, the following must take place for the FortiToken to resynchronize with FortiOS:

1. FortiOS prompts the user to enter a second code to confirm. 

2. The user gets the next code from the FortiToken. They enter the code at the prompt. 

3. FortiOS uses both codes to update its clock to match the FortiToken. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/ba7ae7e284eb43f63cd88c4e093ada57e13ebed733b3afeb5580f51e7ef1689a.jpg)


This section includes the following topics to quickly get started with FortiTokens: 

l FortiToken Mobile quick start on page 3350 

l FortiIdentity Cloud on page 3358 

l Registering hard tokens on page 3358 

l Managing FortiTokens on page 3361 

l FortiToken Mobile Push on page 3363 

l Synchronizing LDAP Active Directory users to FortiIdentity Cloud using the two-factor filter on page 3365 

l Enable the FortiIdentity Cloud free trial directly from the FortiGate on page 3369 

l FortiGuard distribution of updated Apple certificates for push notifications on page 3371 

l Configure FTM push with dynamic IP handling in the GUI on page 3372 

l Troubleshooting and diagnosis on page 3374 

# FortiToken Mobile quick start

FortiToken Mobile is an OATH compliant, event- and time-based one-time password (OTP) generator for mobile devices. It provides an easy and flexible way to deploy and provision FortiTokens to your end users through mobile devices. FortiToken Mobile produces its OTP codes in an application that you can download onto your Android or iOS mobile device without the need for a physical token. 

You can download the free FortiToken Mobile application for Android from the Google Play Store, and for iOS from the Apple App Store. 

This section focuses on quickly getting started and setting up FortiToken Mobile for use on a FortiGate: 

l Registering FortiToken Mobile on page 3351 

l Provisioning FortiToken Mobile on page 3352 

l Activating FortiToken Mobile on a mobile phone on page 3353 

l Applying multi-factor authentication on page 3358 

# Registering FortiToken Mobile

To deploy FortiToken Mobile for your end users, you must first register the tokens on your FortiGate. After registering the tokens, you can assign them to your end users. 

Each FortiGate comes with two free FortiToken Mobile tokens. These tokens should appear under User & Authentication $>$ FortiTokens. If no tokens appear, you may import them. Ensure that your FortiGate is registered and has internet access to connect to the FortiToken servers to import the tokens. 

# To import FortiTokens from the FortiGate GUI:

1. Go to User & Authentication $>$ FortiTokens. 

2. Click the Import Free Trial Tokens icon at the top. The two free tokens are imported. 

# To import FortiTokens from the FortiGate CLI:

# execute fortitoken-mobile import 0000-0000-0000-0000-0000 # show user fortitoken 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/12c66095cde84cce2e4dfa7df2a7638527323954ebf412eada1c4cacfc1439f0.jpg)


If only one free token appears, you can first delete that token and then follow the procedure to import the two free tokens from either the GUI or the CLI. 

If you have the FortiToken Mobile redemption certificate, you can register FortiToken Mobile on a FortiGate. 

# To register FortiToken Mobile from the FortiGate GUI:

1. Go to User & Authentication $>$ FortiTokens and click Create New. The New FortiToken dialog appears. 

2. For the Type field, select Mobile Token. 

3. Locate the 20-digit code on the redemption certificate and type it in the Activation Code field. 

4. Click OK. The token is successfully registered. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/15061cd8661b924516feaf046ef31b37283c8d37a045a33d48ebedba898dda8f.jpg)


If you attempt to add invalid FortiToken serial numbers, there is no error message. FortiOS does not add invalid serial numbers to the list. 

# To register FortiToken Mobile from the FortiGate CLI:

# execute fortitoken-mobile import <20-digit activation code> # show user fortitoken 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/222994a81ccff9c43ea8290ba7eb573aac46d0f55b883c2627594dde33d01166.jpg)


FortiToken Mobile stores its encryption seeds on the cloud. You can only register it to a single FortiGate or FortiAuthenticator. 

# Provisioning FortiToken Mobile

Once registered, FortiTokens need to be provisioned for users before they can be activated. In this example, you will provision a mobile token for a local user. Similar steps can be taken to assign FortiTokens to other types of users. 

# To create a local user and assign a FortiToken in the FortiGate GUI:

1. Go to User & Authentication $>$ User Definition, and click Create New. The Users/Groups Creation Wizard appears. 

2. In the User Type tab, select Local User, and click Next. 

Users/Groups Creation Wizard 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/d6b9b80e7829218790ab9cfb0d15ddcf3913042931870480c4fa7fc3f4e709ab.jpg)


User Type 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/5803fd13ffade796004f19bfb97eaaf3da219b3abf45bf828e83f3611ae105b5.jpg)


LoginCredentials 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/5aaecaf507639c0dd84114d2b8dd6496c1cbb80092aca0d1147bd6dba8ac712d.jpg)


Contact Info 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/9bab82c46ea40964d8d618fb70ef9770eb986dc098ceefb4e4d65af198c74c43.jpg)


Extra Info 

# Local User

Remote RADIUS User 

Remote TACACS+ User 

Remote LDAP User 

FSSO 

FortiClient EMS User 

FortiNAC User 

Next 

Cancel 

3. In the Login Credentials tab, enter a Username and Password for the user, and click Next. 

Users/Groups Creation Wizard 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/db2a0f575064e9fa546798fbbcf9143522f7750748a952ee71ecf6711b9b5a91.jpg)


User Type 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/09cb48473dc7bb081fa57fa0260308629c267aa5724a667b0d5da8daf4e3d07e.jpg)


Login Credentials 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/cfeac84234c670b74a6ba77ebea0db7be55723f1afa407197fbae2d15f9f54bb.jpg)


Contact Info 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/bedece3a81800456df87d5e657932d1eafe00e88a4f4eafd9c07e92672e9ab4a.jpg)


Extra Info 

Username 

Password 

<Back 

Cancel 

4. In the Contact Info tab: 

a. Enable the Two-factor Authentication toggle. 

b. Select FortiToken for Authentication Type. 

c. Select a Token to assign to the user from the drop-down list. 

d. Enter the user's email address in the Email Address field. This is the email where the user will receive the QR code for activation of the FortiToken. 

# e. Click Next.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/7b579ca18c2a021cbb84ccd544214434ff27e3ed2290f1ff77dedbc654978723.jpg)


5. In the Extra Info tab, make sure the User Account Status field is set to Enabled. You can also optionally assign the user to a user group by enabling the User Group toggle. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/b5bd68c35dafcfb6bbba23a640c9c3199c2dd5fd35f2bca556c526391a8b07da.jpg)


6. Click Submit. An activation code should be sent to the created user by email or SMS, depending upon the delivery method configured above. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/fb35c3da9603f16bac37a538d8d08c41eab2d42e1ea7f05c0d7dd7761e4e7f2b.jpg)


FortiGate has the Email Service setting configured using the server notifications.fortinet.net by default. To see configuration, go to System $>$ Settings > Email Service. 

The activation code expires if not activated within the 3-day time period by default. However, the expiry time period is configurable. 

# To configure the time period (in hours) for FortiToken Mobile, using the CLI:

```txt
config system global set two-factor-ftm-expiry <1-168> end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/b6c5c80a75e76e6cf2c1ef30729159441d61743c3edabf4e5de4a2c266d122b7.jpg)


To resend the email or SMS with the activation code, refer to the Managing FortiTokens on page 3361 section. 

# Activating FortiToken Mobile on a mobile phone

After your system administrator provisions your token, you receive a notification with an activation code and expiry date via SMS or email. If you do not activate your token by the expiry date, you must contact your system administrator so that they can reassign your token for activation. 

Platforms that support FortiToken Mobile: 

<table><tr><td>Platform</td><td>Device and firmware support</td></tr><tr><td>iOS</td><td>iPhone, iPad, and iPod Touch with iOS 6.0 and later.</td></tr><tr><td>Android</td><td>Phones and tablets with Android Jellybean 4.1 and later.</td></tr><tr><td>Windows</td><td>Windows 10 (desktop and mobile), Windows Phone 8.1, and Windows Phone 8.</td></tr><tr><td></td><td>FortiToken is a Windows Universal Platform (UWP) application. To download FortiToken for Windows 10 desktop and mobile platforms, see FortiToken for Windows on the Microsoft Store.</td></tr></table>

The following instructions describe procedures when using FortiToken Mobile for iOS on an iPhone. Procedures may vary depending on your device and firmware. 

# To activate FortiToken Mobile on iOS:

1. On your iOS device, tap on the FortiToken application icon to open the application. If this is your first time opening the application, it may prompt you to create a PIN for secure access to the application and tokens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/978e9b2c37ec09e1866258649de42f4e3c643e0523f5fd09f42f24f54ad8871f.jpg)


2. Tap on the $^ +$ icon. The Scan Barcode screen appears. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/4adb0ce2ff58484aff1836ba61afffa212dff2a373c697738223d714ab44415a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/0e9aef282109ef2001ad87c04d9e1af37cd41a6650498371efea1f265a961de4.jpg)



3.


If you received the QR code via email, locate and scan the QR code in your email. 

# OR

If you received the activation key via SMS, tap on Enter Manually at the bottom of the screen, and tap on Fortinet. Enter your email address in the Name field, the activation key in the Key field, and tap Done. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/31e285c15158277a8bc399c2a07d7adb87327d3201d5e8a54dab65a7aa778e41.jpg)


4. FortiToken Mobile activates your token, and starts generating OTP digits immediately. To view or hide the OTP digits, tap the eye icon. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/d66be63586f413ba8ab68e499eb456d64f716da17640fdfafbe7d1e6ab3956be.jpg)


After you open the application, FortiToken Mobile generates a new 6-digit OTP every 30 seconds. All configured tokens display on the application homescreen. 

The FortiToken Mobile activation process described above caters to the MFA process that involves two factors (password and OTP) of the authentication process. A third factor (fingerprint or face) can be enabled as well. 

# To enable Touch/Face ID on iOS for FortiToken Mobile:

1. Open the FortiToken application and tap on Info. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/b3443be5ca5d8fbd2ba40db24ab852c555c230c83b0911229f78a224bbd21ec9.jpg)


2. Tap on Touch/Face ID & PIN. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/c656881dd7647fc42b004bff36cd59ee942bf2b149a321c6da423a943e157efa.jpg)


3. Enable and set up a 4-digit PIN for the application. The PIN is required to be enabled before you can enable Touch/Face ID. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/c5b2fd62c34e6e427486746a123ebfbe86f4052f1f09173767add2df97369963.jpg)


4. Enable Touch/Face ID. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/f6ef6544ed3993d70c12d8969147a3f25e16db36520603087c7c0d91bb3fc9af.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/293b16187ecd5491b52ea4e6151e078fbce9c767f4b0838efe88d627e0908e37.jpg)


You cannot enable Touch/Face ID for FortiToken if Touch/Face ID is not set up and enabled for device unlock (iPhone Unlock in this case) on iOS. You must first set up and enable Touch/Face ID from Settings on your iOS device. 

5. When prompted by iOS, allow the FortiToken application to use Touch/Face ID by tapping on OK in the prompt. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/38223c68cf8ad46c939c0134a205bc650c69a30add9a9b874bc6e154c0f737d0.jpg)


# Applying multi-factor authentication

Multi-factor authentication (MFA) may also be set up for Agentless VPN users, administrators, firewall policy, wireless users, and so on. The following topics explain more about how you may use the newly created user in such scenarios: 

l MFA for IPsec VPN: Add FortiToken multi-factor authentication on page 2753 

l MFA for Administrators: Administrator account options on page 3423 

l MFA with Captive Portal 

l MFA for wireless users via Captive Portal 

l Configuring FSSO firewall authentication on page 3397 

# FortiIdentity Cloud

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/6bead67ca50ed1fa195978968dd135646a4aaeae632f98258bc5a2d5b7204806.jpg)


FortiToken Cloud is now called FortiIdentity Cloud. 

FortiIdentity Cloud is an Identity and Access Management as a Service (IDaaS) cloud service offering by Fortinet. It enables FortiGate and FortiAuthenticator customers to add MFA for their respective users, through the use of Mobile tokens or Hard tokens. It protects local and remote administrators as well as firewall and VPN users. 

For information, see Getting started—FGT-FIC users in the FortiIdentity Cloud Administration Guide. 

# Registering hard tokens

Registering FortiTokens consists of the following steps: 

1. Adding FortiTokens to FortiOS. 

2. Activating FortiTokens. 

3. Associating FortiTokens with user accounts. 

# Adding FortiTokens to FortiOS

You can add FortiTokens to FortiOS in the following ways: 

l Add FortiToken serial numbers using the GUI 

l Add FortiToken serial numbers using the CLI 

l Import FortiTokens using a serial number or seed file using the GUI 

# To manually add single hard token to FortiOS using the GUI:

1. Go to User & Authentication $>$ FortiTokens. 

2. Click Create New. 

3. For Type, select Hard Token. 

4. In the Serial Number field, enter one or more FortiToken serial numbers. 

5. Click OK. 

New FortiToken 

Type 

Comments 

Serial Number 

Hard Token 

bile Token 

0/255 

+ 

OK 

Cancel 

# To add multiple FortiTokens to FortiOS using the CLI:

```ruby
config user fortitoken
edit <serial_number>
next
edit <serial_number2>
next
end 
```

# To import multiple FortiTokens to FortiOS using the GUI:

1. Go to User & Authentication $>$ FortiTokens. 

2. Click Create New. 

3. For Type, select Hard Token. 

4. Click Import. The Import Tokens section slides in on the screen. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/682a50d7a353b4f0c2202cb2b80a8369858cdba69afcb37d4a7bf0ec77dec2a5.jpg)


5. Select Serial Number File. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/eb78b056311d5922f3575ab9f421f2daf986d2f7b52414c02191669d57a4a2e2.jpg)


Seed files are only used with FortiToken-200CD. These are special hardware tokens that come with FortiToken seeds on a CD. See the FortiToken Comprehensive Guide for details. 

6. Click Upload. 

7. Browse to the file's location on your local machine, select the file, then click OK. 

8. Click OK. 

# Activating FortiTokens

You must activate the FortiTokens before starting to use them. FortiOS requires connection to FortiGuard servers for FortiToken activation. During activation, FortiOS queries FortiGuard servers about each token's validity. Each token can only be used on a single FortiGate or FortiAuthenticator. If tokens are already registered, they are deemed invalid for re-activation on another device. FortiOS encrypts the serial number and information before sending for added security. 

# To activate a FortiToken using the GUI:

1. Go to User & Authentication $>$ FortiTokens. 

2. Select the desired FortiTokens that have an Available status. 

3. Click Activate from the menu above. 

4. Click Refresh. The selected FortiTokens are activated. 

# To activate a FortiToken using the CLI:

```txt
config user fortitoken edit <token_transaction_num> set status activate next end 
```

# Associating FortiTokens with user accounts

You can associate FortiTokens with local user or administrator accounts. 

# To associate a FortiToken to a local user account using the GUI:

1. Ensure that you have successfully added your FortiToken serial number to FortiOS and that its status is Available. 

2. Go to User & Authentication $>$ User Definition. Edit the desired user account. 

3. Enable Two-factor Authentication. 

4. From the Token dropdown list, select the desired FortiToken serial number. 

5. In the Email Address field, enter the user's email address. 

6. Click OK. 

# To associate a FortiToken to a local user account using the CLI:

```txt
config user local  
edit <username>  
    set type password  
    setpasswd "myPassword"  
    set two-factor fortitoken  
    set fortitoken <serial_number>  
    set email-to "username@example.com"  
    set status enable  
    next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/1b2ee1f581de30cb6131c4d6fc82c4741c7fde72a29bbceb88a86933e7837909.jpg)


Before you can use a new FortiToken, you may need to synchronize it due to clock drift. 

To associate a FortiToken to an administrator account, refer to the Administrator account options on page 3423 section. 

# Managing FortiTokens

This section focuses on the following: 

l Resending an activation email on page 3361 

l Locking/unlocking FortiTokens on page 3362 

l Managing FortiTokens drift on page 3362 

l Deactivating FortiTokens on page 3363 

l Moving FortiTokens to another device on page 3363 

# Resending an activation email

# To resend an activation email/SMS for a mobile token on a FortiGate:

1. Go to User & Authentication $>$ User Definition and edit the user. 

2. Click Send Activation Code Email from the Two-factor Authentication section. 

# Locking/unlocking FortiTokens

To change FortiToken status to active or to lock: 

```txt
config user fortitoken edit <token_transaction_num> set status <active | lock> next end 
```

A user attempting to log in using a locked FortiToken cannot successfully authenticate. 

# Managing FortiTokens drift

If the FortiToken has drifted, the following must take place for the FortiToken to resynchronize with FortiOS: 

1. FortiOS prompts the user to enter a second code to confirm. 

2. The user gets the next code from the FortiToken. They enter the code at the prompt. 

3. FortiOS uses both codes to update its clock to match the FortiToken. 

If you still experience clock drift, it may be the result of incorrect time settings on your mobile device. If so, make sure that the mobile device clock is accurate by confirming the network time and the correct timezone. 

If the device clock is set correctly, the issue could be the result of the FortiGate and FortiTokens being initialized prior to setting an NTP server. This will result in a time difference that is too large to correct with the synchronize function. To avoid this, selected Tokens can be manually drift adjusted. 

# To show current drift and status for each FortiToken:

```txt
# diagnose fortitoken info  
FORTITOKEN DRIFT STATUS  
FTK200XXXXXXXXXXC 0 token already activated, and seed won't be returned  
FTK200XXXXXXXXXe 0 token already activated, and seed won't be returned  
FTKMOBXXXXXXXXXA 0 provisioned  
FTKMOBXXXXXXXXX4 0 new  
Total activated token: 0  
Total global activated token: 0  
Token server status: reachable 
```

This command lists the serial number and drift for each configured FortiToken. You can check if it is necessary to synchronize the FortiGate and any particular FortiTokens. 

# To adjust Mobile FortiToken for drift:

# execute fortitoken sync <FortiToken_ID> <token_code1> <next_token_code2> 

# Deactivating FortiTokens

# To deactivate FortiToken on a FortiGate:

1. Go to User & Authentication $>$ User Definition. 

2. Select and edit the user for which you want to deactivate the token. 

3. Disable the Two-factor Authentication toggle. 

4. Click OK. The token will be removed from the user's Two-factor Authentication column. The user will also be removed from the token's User column under User & Authentication $>$ FortiTokens. 

# Moving FortiTokens to another device

FortiTokens can only be activated on a single FortiGate or FortiAuthenticator. To move FortiTokens to another device, you would first have to reset the registered FortiTokens on a device and then reactivate them on another device. 

To reset Hard tokens registered to a FortiGate appliance (non-VM model), you can reset all hardware FTK200 tokens from the Support Portal, or during RMA transfer. See the Migrating users and FortiTokens to another FortiGate KB article, for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/7ca201f1a5de0063f8a91fa5679fc9066408ede4cd9fb3345a4e50473269b53b.jpg)


The above process will reset all Hard tokens and you cannot select individual tokens to reset. 

To reset FortiToken Mobile, a single Hard token, a Hard token registered to a VM, and so on, an administrator must contact Customer Support and/or open a ticket on the Support Portal. 

Once reset, the FortiTokens can be activated on another FortiGate or FortiAuthenticator. 

# FortiToken Mobile Push

FortiToken Mobile Push allows authentication requests to be sent as push notifications to the end user's FortiToken Mobile application. 

The FortiToken Mobile push service operates as follows: 

1. FortiGate sends a DNS query to the FortiToken Mobile Push proxy server (push.fortinet.com). 

2. FortiGate connects to the proxy server via an encrypted connection over TCP/443. 

3. The proxy server handles the notification request by making a TLS connection with either Apple (for iOS) or Google (for Android) notification servers. Notification data may include the recipient, session, FortiGate callback IP and port, and so on. 

4. The notification service from either Apple or Google notifies the user's mobile device of the push request. 

5. The FortiToken Mobile application on the user's mobile displays a prompt for the user to either Approve or Deny the request. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/e692516096a53bba363b98bbc6d657306e245fa27fe10fc9e8a128b75dfffbcc.jpg)



To configure FortiToken Mobile push services using the CLI:


```txt
config system ftm-push set proxy {enable | disable} set interface <string> set server-port [1-65535] set server-cert <certificate-name> set server <ip-address> set status enable   
end 
```

The default server port is 4433. 

The server IP address is the public IP address of the FortiOS interface that FortiToken Mobile calls back to. FortiOS uses this IP address for incoming FortiToken Mobile calls. 

If an SSL VPN user authenticates with their token, then logs out and attempts to reauthenticate within a minute, a Please wait x seconds to login again message displays. This replaces a previous error/permission denied message. The x value depends on the calculation of how much time is left in the current time step. 

```txt
config system interface edit "guest" set allowaccess ftm 
```

next end 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/f85e38345bcc95876f5fc8120cb0dcebed8fa36b65eec97d83aa335a98de4ebf.jpg)


FortiOS supports FortiAuthenticator-initiated FortiToken Mobile Push notifications for users attempting to authenticate through an SSL VPN and/or RADIUS server (with FortiAuthenticator as the RADIUS server). 

# Synchronizing LDAP Active Directory users to FortiIdentity Cloud using the two-factor filter

To synchronize Active Directory users and apply two-factor authentication using FortiIdentity Cloud (formerly FortiToken Cloud), two-factor authentication can be enabled in the user ldap object definition in FortiOS. By default, FortiOS retrieves all Active Directory users in the LDAP server with a valid email or mobile number (mail and mobile attributes), and synchronizes the users to FortiIdentity Cloud. Users are then created on FortiIdentity Cloud and activation is sent out using email or SMS. 

Two-factor filters can be used to reduce the number of the Active Directory users returned, and only synchronize the users who meet the filter criteria. 

```txt
config user ldapedit <name>set dn <string>set two-factor {disable | fortitoken-cloud} set two-factor-filter string>next   
end 
```

```erb
dn <string> 
```

Set the distinguished name used to look up entries on the LDAP server. The search for users and groups starts here based on what is defined. 

```css
two-factor {disable | fortitoken-cloud} 
```

Enable/disable two-factor authentication: 

l disable: disable two-factor authentication 

l fortitoken-cloud: use the FortiIdentity Cloud service 

```txt
two-factor-filter <string> 
```

Set the filter used to synchronize users to FortiIdentity Cloud. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/e9cc35540536ebbb9b8350a7a78e0560ea7f5d71f03dfdbe7f20bf5a115473f6.jpg)


When configuring an LDAP connection to an Active Directory server, an administrator must provide Active Directory user credentials. 

l To secure this connection, use LDAPS on both the Active Directory server and FortiGate. See Configuring an LDAP server on page 3225 and Configuring client certificate authentication on the LDAP server on page 3240. 

l Apply the principle of least privilege. For the LDAP regular bind operation, do not use credentials that provide full administrative access to the Windows server when using credentials. See Configuring least privileges for LDAP admin account authentication in Active Directory on page 3233. 

# Two-factor filter examples

In the following examples, a user ldap object is defined to connect to an Active Directory on a Windows server. The search will begin in the root of the fortinet-fsso.com directory. 

To configure a default LDAP server configuration without a two-factor filter: 

```csv
config user ldap
edit "ad-ldap-auth"
set server <ip_address>
set cnid "cn"
set dn "dc=fortinet-fss0,dc=com"
set type regular
set two-factor fortitoken-cloud
set username "cn=Administrator,cn=users,dc=fortinet-fss0,dc=com"
set password *** next
end 
```

When a two-factor filter is not used, all users in the Active Directory with a valid email or mobile number will be retrieved. 

# Example 1: specific users and email address with wildcard

With this two-factor-filter, users under fortinet-fsso.com that have oliver* in their username and *fortinet* in their email will be matched. 

```txt
config user ldap
edit "ad-ldap-auth"
set two-factor-filter "&(SAMAccountName=oliver*)(mail=*fortinet*)"
next
end 
```

# Example 2: all users with matching email

With this two-factor-filter, all users under fortinet-fsso.com with *fortinet* in their email will be matched. 

```txt
config user ldap
edit "ad-ldap-auth"
set two-factor-filter "&(SAMAccountName=*)(mail=*fortinet*)"
next
end 
```

# Example 3: all users in a group

With this two-factor-filter, all users within the group fortinet-fsso.com $>$ Testing $>$ ftc-users will be matched. 

```txt
config userldap edit"ad-ldap-auth" 
```

```txt
set two-factor-filter "&(objectCategory=Person)(sAMAccountName=*)(memberOf=cn=ftc-users,ou=Testing,dc=fortinet-fsso,DC=com))"  
next  
end 
```

# Example configuration

In this example, Active Directory users are configured to be synchronized to FortiIdentity Cloud. The same two-factor filter is used from example 1 and searches the Active Directory for users named oliver* with email *fortinet*. 

Before configuring the FortiGate: 

1. Gather the information to connect to the Active Directory server through LDAP. Include all necessary fields, such as the server IP, port, CN name identifier, DN for the start of the search, bind type, and username associated with a regular bind. 

2. Consider the users or groups that require two-factor authentication and should be synchronized. If necessary, group the users under the same group in the Active Directory. 

3. If using a two-factor filter, formulate the two-factor-filter string to limit the match. For this example, (&(SAMAccountName $\Bumpeq$ oliver*)(mail=*fortinet*)). 

4. Test the filter by using the FortiOS CLI to perform a quick LDAP search: 

```txt
# diagnose test authserver ldap-search <server_ip> 389 "ou=Testing,dc=fortinet-fsso,DC=com" cn Administrator@fortinet-fsso.com PASSWORD 0 '(&(SAMAccountName=oliver*)(mail=*fortinet*))' 2 searching 'ou=Testing,dc=fortinet-fsso,DC=com, cn=cn' on 10.1.100.131:389 for (Administrator@fortinet-fsso.com, PASSWORD), secure(0), filter((&(SAMAccountName=oliver*)(mail=*fortinet*)), flag(0x2), page_no(0)... CN=oliver2022,OU=Testing,DC=Fortinet-FSSO,DC=com (oliver2022, 0 entries) 
```

The user, oliver2022, was found. 

5. Estimate how many users will be retrieved, and ensure that the FortiIdentity Cloud account has enough user licenses to support the number of users. 

# To configure Active Directory users to be synchronized to FortiIdentity Cloud:

1. Configure the user LDAP settings: 

```txt
config user ldap
edit "ad-ldap-auth"
set server "10.1.100.131"
set cnid "cn"
set dn "dc=fortinet-fsso,dc=com"
set type regular
set two-factor fortitoken-cloud
set username "cn=Administrator,cn=users,dc=fortinet-fsso,dc=com"
set password*****
set two-factor-filter "&(SAMAccountName=oliver*)(mail=*fortinet*)"
next
end 
```

2. In the background, the FortiGate FAS daemon scans the LDAP server for users to be synchronized based on the two-factor filter pattern, but will not send them to the FortiIdentity Cloud server yet. Optionally, verify the users that are retrieved from the Active Directory based on the filter: 

```txt
# diagnose fortitoken-cloud debug enable
# diagnose debug enable
# diagnose fortitoken-cloud sync
...
fas-sync_ftc[2788]: Sending packet to FTC server: "IP-of-FTC-server" Port: 8686(length:444)
fas-sync_ftc[2792]: FTC User Sync Packet(length:444):
POST /api/v1/user_sync HTTP/1.1
Host: ftc.fortinet.com
Connection: keep-alive
User-Agent: FortiGate-401E v7.0.6, build*****
Content-Type: application/json
Content-Length: 246
{"users": ["username":"oliver2022","vdom":"vdom1","email":"o***@fortinet.com","mobile_number":"XXXXXXX","user_data":1,"action":"create"], "sn":"FG4H1E5819900000","clusterMembers": ["FG4H1E5819900000"], "group_name":"FGT400D", "group_id":"0"}\nReminder: User sync packet not actually sent out because of diagnose purpose! 
```

As expected, only the user that matches the current filter is returned. 

3. Manually trigger the synchronization process with FortiIdentity Cloud: 

```txt
execute fortitoken-cloud sync 
```

The user is added to FortiIdentity Cloud, and an activation email or SMS message is sent to the user. 

4. In FortiIdentity Cloud, go to User Management $>$ Users to verify that the user was added. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/a9bd57bcc279fe4d3f88d1337d2a476daf1c70145a7415ccba80578d3af0c7f6.jpg)


If the activation email was sent, but user has not downloaded and activated the mobile token yet, a pending symbol appears in the Status column (such as for the admin, test6, and test3 users). 

5. In FortiOS, add the ad-ldap-auth object in a user group. The user group can be used for VPN, firewall authentication, and so on. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/229de30610d10562dec97ae0d4419531b5f8c3331e1d3ae4fb8e4fe76efe606e.jpg)


The ldap user object should not be used in remote LDAP user groups that require group matching because it is not supported. 

# Enable the FortiIdentity Cloud free trial directly from the FortiGate

A free trial of FortiIdentity Cloud (formerly FortiToken Cloud) with a maximum of three seats is available from FortiGates with a valid support contract registered to a FortiCare/FortiCloud account with Fortinet Technical Support. See Product registration with FortiCare on page 100 for more information. 

You can access the free trial by enabling two-factor authentication within a user or administrator configuration. 

The free trail of FortiIdentity Cloud remains active as long as the support contract is valid. 

# To enable the FortiIdentity Cloud free trial for a local user:

1. Go to User & Authentication $>$ User Definition. 

2. Click Create new. 

3. Configure settings as needed. 

4. Enable Two-factor Authentication. 

5. Set Authentication Type to FortiToken Cloud. 

The FortiToken Cloud license field displays Licensed and the expiration date of the license. 

The Usage field displays the number of available and used seats. In this example, 0 of 3 (0/3) seats are used because the user configuration hasn't been saved yet. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/543d22a03db55c8a5db3182848d5f66500ff2d6d9c3f744312086e015fc9a5ad.jpg)


6. Complete the remaining fields, and click OK. 

A FortiIdentity Cloud enrollment email is sent to the provided email. 

# To enable the FortiIdentity Cloud free trial for an administrator:

1. Go to System $>$ Administrators. 

2. Click Create new $>$ Administrator. 

3. Enable Two-factor Authentication. 

4. Set Authentication Type to FortiToken Cloud. 

The FortiToken Cloud license field displays Licensed and the expiration date of the license. 

The Usage field displays the number of available and used seats. In this example, 1 of 3 (1/3) seats are used. After this administrator configuration is saved, a second seat will be used. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/687f03963e98076e8f60dcacc6bc8ea48f16828058851072a59182135c3f46f9.jpg)


5. Complete the remaining fields, and click OK. 

A FortiIdentity Cloud enrollment email is sent to the provided email. 

# To view the FortiIdentity Cloud status in the CLI:

# execute fortitoken-cloud show 

FortiToken Cloud service status: licensed. Region code: 01. Region name: eu. 

Service balance: 1.00 users. Expiration date: 2026-07-29. Customer ID: 1336761. 

FortiToken Cloud account number of users: 2, max number of users: 3. 

# FortiGuard distribution of updated Apple certificates for push notifications

Push notifications for iPhone (for the purpose of two-factor authentication) require a TLS server certificate to authenticate to Apple. As this certificate is only valid for one year, a service extension allows FortiGuard to distribute updated TLS server certificates to FortiGate when needed. 

FortiGuard update service updates local Apple push notification TLS server certificates when the local certificate is expired. FortiGuard update service also reinstalls certificates when the certificates are lost. 

You can verify that the feature is working on the FortiGate by using the CLI shell. 

# To verify certificate updates:

1. Using FortiOS CLI shell, verify that all certificates are installed: 

```shell
/data/etc/apns # ls -al  
drwxr-xr-x 20 0 0 Tue Jan 15 08:42:39 2019 1024 .  
drwxr-xr-x 12 0 0 Tue Jan 15 08:45:00 2019 2048 ..  
-rw-r--r-- 10 0 0 Sat Jan 12 00:06:30 2019 2377 apn-dev-cert.pem  
-rw-r--r-- 10 0 0 Sat Jan 12 00:06:30 2019 1859 apn-dev-key.pem  
-rw-r--r-- 10 0 0 Sat Jan 12 00:06:30 2019 8964 apn-dis-cert.pem  
-rw-r--r-- 10 0 0 Sat Jan 12 00:06:30 2019 4482 apn-dis-key.pem 
```

2. Rename all current Apple certificates. 

Apple push notification no longer works after you rename the certificates. 

```shell
/data/etc/apns # mv apn-dis-cert.pem apn-dis-cert.pem.save  
/data/etc/apns # mv apn-dev-key.pem apn-dev-key.pem.save  
/data/etc/apns # mv apn-dev-cert.pem apn-dev-cert.pem.save  
/data/etc/apns # mv apn-dis-key.pem apn-dis-key.pem.save  
/data/etc/apns # ls -al  
drwxr-xr-x 20 0 Tue Jan 15 08:51:15 2019 1024 .  
drwxr-xr-x 12 0 0 Tue Jan 15 08:45:00 2019 2048 ..  
-rw-r--r-- 10 0 Sat Jan 12 00:06:30 2019 2377 apn-dev-cert.pem.save  
-rw-r--r-- 10 0 Sat Jan 12 00:06:30 2019 1859 apn-dev-key.pem.save  
-rw-r--r-- 10 0 Sat Jan 12 00:06:30 2019 8964 apn-dis-cert.pem.save  
-rw-r--r-- 10 0 Sat Jan 12 00:06:30 2019 4482 apn-dis-key.pem.save 
```

3. Run a FortiGuard update, and verify that all certificates are installed again: 

```shell
/data/etc/apns # ls -al  
drwxr-xr-x 2 0 0 Tue Jan 15 08:56:20 2019 1024 .  
drwxr-xr-x 12 0 0 Tue Jan 15 08:56:15 2019 2048 ..  
-rw-r--r-- 1 0 0 Sat Jan 12 00:06:30 2019 2377 aprn-dev-cert.pem.save  
-rw-r--r-- 1 0 0 Sat Jan 12 00:06:30 2019 1859 aprn-dev-key.pem.save  
-rw-r--r-- 1 0 0 Tue Jan 15 08:56:20 2019 2167 aprn-dis-cert.pem <-- downloaded from FortiGuard  
-rw-r--r-- 1 0 0 Sat Jan 12 00:06:30 2019 8964 aprn-dis-cert.pem.save  
-rw-r--r-- 1 0 0 Tue Jan 15 08:56:20 2019 1704 aprn-dis-key.pem <-- downloaded from FortiGuard  
-rw-r--r-- 1 0 0 Sat Jan 12 00:06:30 2019 4482 aprn-dis-key.pem.save  
-rw-r--r-- 1 0 0 Tue Jan 15 08:56:20 2019 41 aprn-version.dat <-- downloaded from FortiGuard  
/data/etc/apns # 
```

# Configure FTM push with dynamic IP handling in the GUI

A new GUI-based configuration page for FTM push has been added to complement the existing CLI setup. Previously, users had to manually enter the IPv4 address or domain name of the FortiToken Mobile push services server, which required updates when the IP address changed. The new option allows users to select an interface instead. The system will automatically use the current IP address of the selected interface, making it ideal for environments where the WAN IP is dynamically assigned. 

# To configure FTM push dynamic IP handling in the GUI:

1. Go to User & Authentication $>$ FortiTokens and select the Local token settings tab. 

2. Set Push notifications to Enabled. 

3. By default, Direct push responses to in set to Interface. The IP address of the selected interface is used. This is useful if your WAN IP is dynamically assigned. 

4. Set Interface to a physical interface. 

5. Optionally, change the default listening Port. 

6. Click Apply. 

7. If FortiToken mobile administrative access is not enabled on the selected interface, a pop-up message will ask to enable it. Click Enable. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/76cbecbe2da24ca3d12a68ad56b1521fb07cf51224cca3b5584ab8017f8e246f.jpg)


FortiToken mobile administrative access can also be configured in the interface settings; see Configure administrative access to interfaces on page 206. 

When an interface is configured in the GUI, the server option is empty in the CLI: 

```txt
config system ftm-push   
set proxy enable   
set interface "port9"   
set server ''   
set server-port 4433   
set server-cert "Fortinet_GUI服务器"   
set status enable   
end
```

If the IP/FQDN is configured in the GUI, after upgrading from previous FortiOS version, the interface option (server-ip in previous versions) will be empty and the server options will contain the static IP address or FQDN: 

```txt
config system ftm-push set proxy enable 
```

```txt
set interface''
set server "172.18.60.184"
set server-port 4433
set server-cert "Fortinet_GUI服务器"
set status enable
end
```

# Troubleshooting and diagnosis

This section contains some common scenarios for FortiTokens troubleshooting and diagnosis: 

l FortiToken Statuses on page 3374 

l Recovering trial FortiTokens on page 3375 

l Recovering lost Administrator FortiTokens on page 3376 

l Agentless VPN with multi-factor authentication expiry timers on page 3377 

# FortiToken Statuses

When troubleshooting FortiToken issues, it is important to understand different FortiToken statuses. FortiToken status may be retrieved either from the CLI or the GUI, with a slightly different naming convention. 

Before you begin, verify that the FortiGate has Internet connectivity and is also connected to both the FortiGuard and registration servers: 

```txt
execute ping fds1.fortinet.com 
```

```txt
execute ping directregistration.fortinet.com 
```

```txt
execute ping globalftm.fortinet.net 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/a8ccc58333c959652cf4815261e129218a75b30c7e382b0275938d561a787ad4.jpg)


The globalftm.fortinet.net server is the Fortinet Anycast server added in FortiOS 6.4.2. 

If there are connectivity issues, retrieving FortiToken statuses or performing FortiToken activation could fail. Therefore, troubleshoot connectivity issues before continuing. 

# To retrieve FortiToken statuses:

l In the CLI: 

```markdown
# diagnose fortitoken info 
```

l In the GUI: 

Go to User & Authentication $>$ FortiTokens. 

Various FortiToken statuses in either the CLI or the GUI may be described as follows: 

<table><tr><td>CLI</td><td>GUI</td><td>Description</td></tr><tr><td>new</td><td>Available</td><td>Newly added, not pending, not activated, not yet assigned.</td></tr><tr><td>active</td><td>Assigned</td><td>Assigned to a user, hardware token.</td></tr><tr><td>provisioning</td><td>Pending</td><td>Assigned to a user and waiting for activation on the FortiToken Mobile app.</td></tr><tr><td>provisioned</td><td>Assigned</td><td>Assigned to user and activated on the FortiToken Mobile app.</td></tr><tr><td>provision timeout</td><td></td><td>Token provided to user but not activated on the FortiToken Mobile app. To fix, the token needs to be re-provisioned and activated in time.</td></tr><tr><td>token already activated, and seed won&#x27;t be returned</td><td>Error</td><td>Token is locked by FortiGuard FDS. The hardware token was already activated on another device and locked by FDS.</td></tr><tr><td>locked</td><td></td><td>Either manually locked by an Administrator (set status lock), or locked automatically, for example, when the token is unassigned and the FortiCare FTM provisioning server was unreachable to process that change.</td></tr></table>

# Recovering trial FortiTokens

You can recover trial FortiTokens if deleted from a FortiGate, or if stuck in a state where it is not possible to provision to a user. 

When a token is stuck in an unusual state or with errors, delete the FortiTokens from the unit and proceed to recover trial FortiTokens. 

# To recover trial tokens via the GUI:

1. Go to User & Authentication $>$ FortiTokens. 

2. Click the Import Free Trial Tokens button at the top. The two free trial tokens are recovered. 

# To recover trial tokens via the CLI:

# execute fortitoken-mobile import 0000-0000-0000-0000-0000 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/26f473829ba9cc875f238a5e6564ba30bd1dcd1ece2370a904ab736e54b69b02.jpg)


l Before attempting to recover the trial tokens, both the tokens should be deleted from the unit first. 

l If VDOMs are enabled, trial tokens are in the management VDOM (root by default). 

# Following error codes might come up in the CLI:

l If the device is not registered: 

```txt
execute fortitoken-mobile import 0000-0000-0000-0000-0000  
import fortitoken license error: -7571 
```

l If the serial number format is incorrect: 

```txt
execute fortitoken-mobile import 0000-0000-0000-0000-00  
import fortitoken license error: -7566 
```

# Recovering lost Administrator FortiTokens

If an Administrator loses their FortiToken or the FortiToken is not working, they will not be able to log into the admin console through the GUI or the CLI. If there is another Administrator that can log into the device, they may be able to reset the two-factor settings configured for the first Administrator, or create a new Admin user for them. Note that a super_admin user will be able to edit other admin user settings, but a prof_ admin user will not be able to edit super_admin settings. 

In the case where there are no other administrators configured, the only option is to flash format the device and reload a backup config file. You must have console access to the device in order to format and flash the device. It is recommended to be physically on site to perform this operation. 

Before formatting the device, verify that you have a backup config file. You may or may not have the latest config file backed up, though you should consider using a backed up config file, and reconfigure the rest of the recent changes manually. Otherwise, you may need to configure your device starting from the default factory settings. 

# To recover lost Administrator FortiTokens:

1. If you have a backed up config file: 

a. Open the config file and search for the specific admin user. For representational purposes we will use Test in our example. 

```txt
edit "Test" set accprofile "super_admin" set vdom "root" set two-factor fortitoken set fortitoken "FTKXXXXXXXXXX" set email-to "admin@email.com" set password *** next end 
```

b. Once you find the settings for the Test user, delete the fortitoken-related settings: 

```txt
edit "Test" set accprofile "super_admin" set vdom "root" set password \*\*\*\*\*\* 
```

```txt
next end 
```

2. Format the boot device during a maintenance window and reload the firmware image using instructions in the Formatting and loading FortiGate firmware image using TFTP KB article. 

3. Once the reload is complete, log into the admin console from the GUI using the default admin user credentials, and go to Configuration $>$ Restore from the top right corner to reload your config file created in Step 1 above. 

4. Once the FortiGate reboots and your configuration is restored, you can log in with your admin user credentials. 

# Agentless VPN with multi-factor authentication expiry timers

When Agentless VPN is configured with multi-factor authentication (MFA), sometimes you may require a longer token expiry time than the default 60 seconds. 

# To configure token expiry timers using the CLI:

```txt
config system global set two-factor-ftk-expiry <number of seconds> set two-factor-ftm-expiry <number of seconds> set two-factor-sms-expiry <number of seconds> set two-factor-fac-expiry <number of seconds> set two-factor-email-expiry <number of seconds> end 
```

These timers apply to the tokens themselves and remain valid for as long as configured above. However, Agentless VPN does not necessarily accept tokens for the entire duration they are valid. To ensure SSLVPN accepts the token for longer durations, you need to configure the remote authentication timeout setting accordingly. 

# To configure the remote authentication timeout:

```txt
config system global set remoteauthtimeout <1-300 seconds> end 
```

Agentless VPN waits for a maximum of five minutes for a valid token code to be provided before closing down the connection, even if the token code is valid for longer. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/4dd637665dd5a0a8b3283cacdd5324ac09a185da15ac6d6517a920e467150a50.jpg)


The remoteauthtimout setting shows how long Agentless VPN waits not only for a valid token to be provided before closing down the connection, but also for other remote authentication like LDAP, RADIUS, and so on. 

# PKI

The following topics include information about public key infrastructure (PKI): 

l Configuring a PKI user on page 3378 

l Using the SAN field for LDAP-integrated certificate authentication on page 3382 

l Agentless VPN with certificate authentication on page 3108 

l Agentless VPN with LDAP-integrated certificate authentication on page 3114 

# Configuring a PKI user

PKI users are users who are identified by a digital certificate they hold. Defining a PKI user in FortiOS specifies: 

l Which CA certificate to use to validate the user’s certificate 

l The field and value of the user’s certificate that FortiOS will check to verify a user 

These peer users can then be used in a FortiGate user group, or as a peer certificate group used for IPsec VPN configurations that accept RSA certificate authentication. 

# Example X.509 certificate

The following certificate demonstrates which FortiGate settings can be used to match on different fields. 

# Subject:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/cc1e9cee245ee009f3b533779f60e260483e1cc4bada1b8ce474f6e7a5bfa140.jpg)


Subject Alternative Name: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/5578d4ee9f1247a113b9d03c7c84d755ee7cc9dca102c57a5b023ae5bf7a93d1.jpg)


# Certification path:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/d5f08c57fdb82dd6e42ced3380b435b088c9fcde410b3f18848df22ff6ac1bcd.jpg)


# To configure a PKI user:

```txt
config user peer edit <name> set ca <string> set mandatory-ca-verify {enable | disable} set subject <string> set cn <string> set cn-type {string | email | FQDN | ipv4 | ipv6} set mfa-server <string> set mfa-username <string> set mfa-password <string> set mfa-mode {none | password | subject-identity} next end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>ca &lt;string&gt;</td><td>Specify which certificate on the FortiGate is used to validate the client&#x27;s certificate. This can be any CA in the client&#x27;s certificate chain. You may need to upload a CA certificate to the FortiGate specifically to identify PKI peer users (see CA certificate on page 3870).</td></tr><tr><td>mandatory-ca-verify {enable | disable}</td><td>Control the action if the CA certificate used to sign the client&#x27;s certificate is not installed on the FortiGate (default = enable). Disabling this setting makes the FortiGate consider any certificate presented by the peer as valid.In the example certificate, the certification path shows that VF_CA signed jcarrey&#x27;s certificate.</td></tr><tr><td>subject &lt;string&gt;</td><td>Enter the peer certificate name constraints.</td></tr><tr><td>cn &lt;string&gt;</td><td>Enter the peer certificate common name.</td></tr><tr><td>cn-type {string | email | FQDN | ipv4 | ipv6}</td><td>Set the peer certificate common name type: string, email, FQDN, IPv4 address, or IPv6 address. See CN on page 3381 for more details.</td></tr><tr><td>mfa-server &lt;string&gt;</td><td>Enter the name of a multi-factor authentication server defined under config user 1dap for performing client access rights checks. See LDAP servers on page 3225 for more details.</td></tr><tr><td>mfa-mode {none | password | subject-identity}</td><td>Set the mode for remote peer authentication, either by password or subject identity extracted from certificate. See LDAP on page 3382 for more details.</td></tr><tr><td>mfa-username &lt;string&gt;</td><td>Enter the username for the remote multi-factor authentication server bind when the MFA mode is password.</td></tr><tr><td>mfa-password &lt;string&gt;</td><td>Enter the password for the multi-factor authentication server bind when the MFA mode is password.</td></tr></table>

# Identifying users based on their client certificate

When the client’s certificate is valid, or mandatory-ca-verify is disabled, the FortiGate can then inspect the certificate to check specific fields for matching values. There are three ways of specifying which certificate field to verify: by subject, CN, or LDAP. All string comparisons are case sensitive. 

# Subject

This basic method verifies that the subject string defined in the PKI user setting matches a value or substring in the subject field of the user certificate. Further matching is controlled in the following VPN certificate settings. 

```tcl
config vpn certificate setting
set subject-match {substring | value}
set subject-set {superset | subset}
set cn-match {substring | value} 
```

```txt
set cn-allow-multi {enable | disable} end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>subject-match {substring | value}</td><td>Control how to do relative distinguished name (RDN) value matching with the certificate subject name: 
• substring: find a match if any string in the certificate subject name matches the name being searched for (such as set subject jcarrey). 
• value: find a match if any attribute value string in a certificate subject name is an exact match with the name being searched for (such as set subject &quot;OU=TAC&quot; or set subject &quot;C=CA, CN=jcarrey, OU=TAC&quot;).</td></tr><tr><td>subject-set {superset | subset}</td><td>Control how to do RDN value matching with the certificate subject name: 
• superset: a certificate only passes verification if it contains all the RDNs defined in the subject settings (such as set subject &quot;E = jcarrey@fortinet.com, CN = jcarrey, OU = TAC, O = Fortinet, L = Burnaby, S = British Columbia, C = CA&quot;). 
• subset: a certificate passes verification if the RDN is a subset of the certificate subject (such as set subject &quot;CN = jcarrey, OU = TAC&quot;).</td></tr><tr><td>cn-match {substring | value}</td><td>Control how to do CN value matching with the certificate subject name: 
• substring: find a match if any string in the certificate subject name matches the name being searched for. 
• value: find a match if any attribute value string in a certificate subject name is an exact match with the name being searched for.</td></tr><tr><td>cn-allow-multi {enable | disable}</td><td>Enable/disable allowing multiple CN entries with the certificate subject name (default = enable).</td></tr></table>

# CN

Common name (CN) certificate verification compares the CN in the subject field with the configured string (such as set cn "jcarrey". The following logic is used when configuring different CN types: 

<table><tr><td>Type</td><td>Action</td></tr><tr><td>string</td><td>Based on the cn-match setting, perform a substring or exact match in the certificate subject.</td></tr><tr><td>email</td><td>Look for a match in the certificate subject.</td></tr><tr><td>FQDN</td><td>Look for a match in the certificate subject, then compare the mapped IP and client IP. The FQDN is only retrieved from the CN.</td></tr><tr><td>ipv4</td><td>Look for a match in the certificate subject, then compare the IP.</td></tr><tr><td>ipv6</td><td>Look for a match in the certificate subject, then compare the IP.</td></tr></table>

The CN type also controls the format checking of the CN string. In this example, if the CN type is set to email, the CN must be in email format (set cn "jcarrey@fortinet.com"). 

# LDAP

LDAP-integrated user authentication allows the FortiGate to check the connecting user against an LDAP server in two ways: through a username and password, or the certificate’s principal name. The password method requires the username and password of each authenticating user to be entered, so it is not recommended when configuring PKI users. The subject-identity method is recommended. 

The UPN in the user certificate’s Subject Alternative Name (SAN) field is used to look up the user in the LDAP directory. The SAN in the certificate for UPN matching can the UPN on the AD LDAP server (default), RFC 822 Name (corporate email address), or DNS name. If a match is found, then authentication succeeds. This type of configuration scales well since only one PKI user needs to be created on the FortiGate. 

Connecting clients use their unique user certificate to match within the configured LDAP server. See Using the SAN field for LDAP-integrated certificate authentication on page 3382 for an example. 

# Using the SAN field for LDAP-integrated certificate authentication

Certificate-based authentication against Active Directory LDAP (AD LDAP) supports the UserPrincipalName (UPN), RFC822 Name (corporate email address) defined in the Subject Alternative Name (SAN) extension of the certificate, the DNS defined in the user certificate as the unique identifier in the SAN field for peer user certificates, and the Subject Common Name (CN) defined in the certificate. 

```txt
config user ldap edit <name> set account-key-cert-field {othername | RFC822name | dnsname | cn} next end 
```

# Command

# Description

```txt
account-key-cert-field  
{othername |RFC822name | dnsname |cn} 
```

Define subject identity field in certificate for user access right checking: 

l othername: match to UPN in SAN (default). 

l rfc822name: match to RFC822 email address in SAN. 

l dnsname: match to DNS name in SAN. 

l cn: match to CN in subject. 

The LDAP server configurations are applied to the user peer configuration when the PKI user is configured. 

```txt
config user peer edit <name> set ca <string> set cn <string> set mfa-server <string> set mfa-mode subject-identity 
```

next end 

When a user authenticates to the FortiGate for an administrative log in, Agentless VPN, IPsec dialup, or firewall authentication using a user certificate, it presents a signed certificate issued by a trusted CA to the FortiGate. The following sequence of events occurs as the FortiGate processes the certificate for authentication: 

1. The FortiGate verifies if the certificate is issued by a trusted CA. If the CA is not a public CA, ensure that the CA certificate is uploaded and trusted by the FortiGate, and is applied to the user peer configurations (set ca <string>). 

2. The FortiGate verifies that the CN field of the certificate matches the CN specified in the user peer configurations (set cn <string>). 

3. If the user peer configuration has mfa-server configured and the mfa-mode is set to subject-identity, the FortiGate uses the unique identifier in the certificate to authenticate against the LDAP server. 

l If set account-key-cert-field othername is configured (the default setting), the FortiGate uses the UPN in the certificate’s SAN field to authenticate against LDAP. 

l If set account-key-cert-field rfc822name is configured, the FortiGate uses the RFC822 Name in the certificate’s SAN field to authenticate against LDAP. 

l If set account-key-cert-field dnsname is configured, the FortiGate uses the DNS name in the certificate’s SAN field to authenticate against LDAP. 

l If account-key-cert-field is set to cn, then the FortiGate uses the CN in the certificate's subject to authenticate against LDAP. 

4. By default, the FortiGate tries to match the UPN attribute on the AD LDAP. If this needs to be changed to another field, configure the account-key-filter setting on the LDAP configuration: 

```txt
config user ldap edit <name> set account-key-filter <string> next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/c2a1f2dc208ba413ab5282724f40418f7013409355bb7727d573abf597274bed.jpg)


When configuring an LDAP connection to an Active Directory server, an administrator must provide Active Directory user credentials. 

l To secure this connection, use LDAPS on both the Active Directory server and FortiGate. See Configuring an LDAP server on page 3225 and Configuring client certificate authentication on the LDAP server on page 3240. 

l Apply the principle of least privilege. For the LDAP regular bind operation, do not use credentials that provide full administrative access to the Windows server when using credentials. See Configuring least privileges for LDAP admin account authentication in Active Directory on page 3233. 

# Example

In this example, a user certificate is issued by a customer’s CA to a user. The user uses this certificate to authenticate to the Agentless VPN web portal. The administrator decides to use the RFC822 Name in the 

SAN field to authenticate against their corporate AD LDAP. The Active Directory attribute to check against the RFC822 Name field is the mail attribute. 

User certificate information: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/c7355ec7e8c0bead2b95da73002ebaaf067d3411ff9787095097aff9812db9ef.jpg)


The configuration used in this example assumes the following: 

l The CA certificate has already been uploaded to the FortiGate. 

l The Agentless VPN configurations have already been configured, pending the assignment of the PKI user group. 

# To configure the authentication settings:

1. Configure the LDAP server: 

config user ldap
edit "ad-ldap-peer-user"
set server "10.1.100.131"
set cnid "cn"
set dn "dc=fortinet-fsso,dc=com"
set type regular
set username "cn=Administrator,cn=users,dc=fortinet-fsso,dc=com"
set password ENCXXXXXXXXXXXXXX
set password-renewal enable
set account-key-cert-field/rfc822name
set account-key-filter "&( $\text{mail}$ =%s)!(UserAccountControl:1.2.840.113556.1.4.803:=2))")
next
end 

By default, the account-key-filter filters on the UPN attribute uses the following string: (& (userPrincipalName=%s)(!(UserAccountControl:1.2.840.113556.1.4.803:=2))). 

l (userPrincipalName $= \% s$ ) matches the UPN attribute on the AD LDAP. 

l (!(UserAccountControl:1.2.840.113556.1.4.803:=2)) filters out inactive and locked AD accounts. 

2. Configure the local peer user: 

```batch
config user peer  
edit "peer-RFC822-name"  
set ca "CA_Cert_2"  
set cn "test2"  
set mfa-server "ad-ldap-peer-user"  
set mfa-mode subject-identity  
next  
end 
```

3. Configure the firewall user group for Agentless VPN authentication: 

```txt
config user group edit "vpn-group" set member "peer-RFC822-name" next end 
```

4. Apply the user group to the Agentless VPN configuration and firewall policy. 

# Verification

When the Agentless VPN user authenticates in a browser, the FortiOS fnbamd daemon first validates the certificate supplied by the user. If the certificate check is successful, the information in the SAN field of the user certificate is used to find a matching user record on the AD LDAP. 

# To verify the configuration:

```shell
diagnose debug app fnbamd -1  
# diagnose debug enable 
```

The output includes the following information. 

l Validate the certificate: 

```ini
check_crl-***CERTIFICATE IS GOOD***
[567] fnbamd_cert_VERIFY-Issuer found: CA_Cert_2 (SSL_DPI opt 1)
[500] fnbamd_cert_check-Following cert chain depth 1
[675] fnbamd_cert_check_group_list-checking group with name 'vpn-group'
[490] _check_add-peer-check 'peer-RFC822-name'
[366] peersubject_cncheck-Cert subject 'C = CA, ST = BC, L = Burnaby, CN = test2'
[294] _RDN_MATCH-Checking 'CN' val 'test2' -- match.
[404] peersubject_cncheck-CN is good. 
```

l Bind to LDAP and try to match the content of the SAN in the user certificate with the user record in the AD LDAP: 

```txt
...   
__certldap_query-LDAP query, idx 0   
[448] __certldap_query-UPN = 'test2@fortinet-fsso.com'   
[1717] fnbamdldap_init-search filter is: (&(mail=test2@fortinet-fsso.com)！! (UserAccountControl1:1.2.840.113556.1.4.803:=2))) 
```

l Confirm the successful match: 

```ini
__cert_ldap_query_cb-LDAP ret=0, server='ad-ldap-peer-user', req_id=269178889
[388] __cert_ldap_query_cb-Matched peer 'peer-RFC822-name'
...
[1066] fnbamd_cert_auth_copy_cert_status_req_id=269178889
[1074] fnbamd_cert.auth_copy_cert_status-Matched peer user 'peer-RFC822-name'
[833] fnbamd_cert_check.matched_groups-checking group with name 'vpn-group'
[895] fnbamd_cert_check.matched_groups-matched
[1193] fnbamd_cert.auth_copy_cert_status-Cert st 290, req_id=269178889
[209] fnbamd_comm_send_result-Sending result 0 (nid 672) for req 269178889, len=2155 
```

# FSSO

FortiOS can provide single sign-on capabilities to Windows AD, Citrix, VMware Horizon, Novell eDirectory, Microsoft Exchange, and third-party access point users with the help of FortiAuthenticator or agent software installed on these networks. These entities send information about user logons to the FortiGate unit. With user information such as IP address and user group memberships from the network, FortiGate security policies can allow authenticated network access to users who belong to the appropriate user groups without requesting their credentials again. 

Fortinet Single Sign-On (FSSO), through FortiAuthenticator or agents installed on the network, monitors user logons and passes that information to the FortiGate unit. When a user logs on at a workstation in a monitored domain, FSSO: 

l Detects the logon event and records the workstation name, domain, and user, 

l Resolves the workstation name to an IP address, 

l Determines which user groups the user belongs to, 

l Sends the user logon information, including IP address and groups list, to the FortiGate unit, and 

l Creates one or more log entries on the FortiGate unit for this logon event as appropriate. 

When the user tries to access network resources, the FortiGate unit selects the appropriate security policy for the destination. If the user belongs to one of the permitted user groups associated with that policy then the connection is allowed, otherwise the connection is denied. 

# FortiAuthenticator

One or more FortiAuthenticator devices can act as the central source for FSSO on the network. They can collect real-time user logon/logoff information from the widest variety of sources, distill that information into FSSO events, and distribute these FSSO events to one or a large number of FortiOS devices. On busy networks, it can relieve FortiOS devices from the burden of processing the heavy user activity from many network devices into a single authoritative source and supports redundancy options when high availability is required. 

FortiAuthenticator can collect user events from: 

l SSO Mobility Agent (SSOMA): Standalone agent installed on endpoints reporting real-time user logon/logoff events to the FortiAuthenticator. This is the only FSSO method that allows quick and reliable detection of endpoints going offline. 

l FortiClient: Include an SSOMA sub-component that can be enabled for FSSO. 

l Third-party network access devices: FortiAuthenticator is able to receive Syslog and/or RADIUS accounting messages from network devices to extract real-time user logon/logoff events. 

l Domain Controllers (DC): In a Windows AD network, FortiAuthenticator can optionally obtain logon information by polling the AD domain controllers. 

l Domain Controller and Terminal Server agents: Gather information from one or many agents on the network. 

l Web-based portals: FortiAuthenticator offer a variety of friendly user portals that can be integrated within a network as a central point of authentication for the network users. 

# Agent-based FSSO

Several different FSSO agents can be used in an FSSO implementation: 

l Domain Controller (DC) agent 

l eDirectory agent 

l Citrix/Terminal Server (TS) agent 

l Collector Agent 

Consult the latest FortiOS Release Notes for operating system compatibility information. 

# Domain Controller agent

The Domain Controller (DC) agent must be installed on every domain controller when you use DC Agent mode. The DC agents monitor user logon events and pass the information to the Collector agent, which stores the information and sends it to the FortiGate unit. 

# eDirectory agent

The eDirectory agent is installed on a Novell network to monitor user logons and send the required information to the FortiGate unit. It functions much like the Collector agent on a Windows AD domain controller. The agent can obtain information from the Novell eDirectory using either the Novell API or LDAP. 

# Terminal Server agent

The Terminal Server (TS) agent can be installed on a Citrix, VMware Horizon 7.4, or Windows Terminal Server to monitor user logons in real time. It functions much like the DC Agent on a Windows AD domain controller. 

# Collector agent

The Collector Agent (CA) is installed as a service on a server in the Windows AD network to monitor user logons and send the required information to the FortiGate unit. The Collector agent can collect information from a DC agent (Windows AD) and TS agent (Citrix or VMware Horizon Terminal Server). 

In a Windows AD network, the Collector agent can optionally obtain logon information by polling the AD domain controllers. In this case, DC agents are not needed. 

The CA is responsible for DNS lookups, group verification, workstation checks, and updating FortiGates on logon records. The FSSO CA sends Domain Local Security Group and Global Security Group information to FortiGate units. The CA communicates with the FortiGate over TCP port 8000 and it listens on UDP port 8002 for updates from the DC agents. 

The FortiGate device can have up to five CAs configured for redundancy. If the first CA on the list is unreachable, the next is attempted, and so on down the list until one is contacted. 

All DC agents must point to the correct CA port number and IP address on domains with multiple DCs. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/091e8159db7cd792956b9c4639a6e167db3aeae04dc2363f9b45222dda60892e.jpg)


A FortiAuthenticator device can act much like a CA, collecting Windows AD user logon information and sending it to the FortiGate device. It is particularly useful in large installations with several FortiGate units. For more information, see the FortiAuthenticator Administration Guide. 

# Agentless FSSO

For Windows AD networks, FortiGate devices can also provide SSO capability by directly polling Windows Security Event log entries on Windows DC for user log in information. This configuration does not require a CA or DC agent. 

# FortiGate configuration

To configure FSSO on a FortiGate, go to Security Fabric $>$ External Connectors. 

When creating a new connector, several options for connectors are available under Endpoint/Identity: 

l Fortinet single sign-on agent on page 4347 

For most FSSO Agent-based deployments, this connector option will be used. Specify either Collector Agent or Local as User Group Source to collect user groups from the Collector Agent, or to match users to user groups from a LDAP server. 

l Poll Active Directory server on page 4348 

This connection option directly polls Windows Security Event log entries on Windows DC for user log in information. 

l RADIUS single sign-on agent on page 4356 

FortiGate can authenticate users who have authenticated on a remote RADIUS server by monitoring the RADIUS accounting records forwarded by the RADIUS server to the FortiGate. 

l Exchange Server connector on page 4360 

FortiGate collects information about authenticated users from corporate Microsoft Exchange Servers. 

l Symantec endpoint connector on page 4349 

This connector uses client IP information from Symantec Endpoint Protection Manager (SEPM) to assign dynamic IP addresses on FortiOS. 

Since FSSO is commonly associated with Agent-based FSSO and Agentless FSSO, this chapter will primarily focus on the first two Security Fabric External Connector options. 

# FSSO polling connector agent installation

This topic gives an example of configuring a local FSSO agent on the FortiGate. The agent actively polls Windows Security Event log entries on Windows Domain Controller (DC) for user login information. The FSSO user groups can then be used in a firewall policy. 

This method does not require any additional software components, and all the configuration can be done on the FortiGate. 

# To configure a local FSSO agent on the FortiGate:

1. Configure an LDAP server on the FortiGate on page 3389 

2. Configure a local FSSO polling connector on page 3389 

3. Add the FSSO groups to a policy on page 3390 

# Configure an LDAP server on the FortiGate

Refer to Configuring an LDAP server on page 3225. The connection must be successful before configuring the FSSO polling connector. 

# Configure a local FSSO polling connector

# To configure a local FSSO polling connector:

1. Go to Security Fabric $>$ External Connectors and click Create New. 

2. In the Endpoint/Identity section, select Poll Active Directory Server. 

3. Fill in the required information. 

4. For LDAP Server, select the server you just created. 

5. Configure the group settings: 

a. For Users/Groups, click Edit. The structure of the LDAP tree is shown in the Users/Groups window. 

b. Click the Groups tab. 

c. Select the required groups, right-click on them, and select Add Selected. Multiple groups can be selected at one time by holding the CTRL or SHIFT keys. The groups list can be filtered or searched to limit the number of groups that are displayed. 

d. Click the Selected tab and verify that the required groups are listed. To remove a group, right-click and select Remove Selected. 

e. Click OK to save the group settings. 

6. Click OK to save the connector settings. 

7. Go back to Security Fabric $>$ External Connectors. 

8. There should be two new connectors: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/c888bcf5e851acbfaf51720a4f91ac0edd145c8ac65e09c2cf422546e47b9459.jpg)


l The Local FSSO Agent is the backend process that is automatically created when the first FSSO polling connector is created. 

l The Active Directory Connector is the front end connector that can be configured by FortiGate administrators. 

To verify the configuration, hover the cursor over the top right corner of the connector; a popup window will show the currently selected groups. A successful connection is also shown by a green up arrow in the lower right corner of the connector. 

If you need to get log in information from multiple DCs, then you must configure other Active Directory connectors for each additional DC to be monitored. 

# Add the FSSO groups to a policy

FSSO groups can be used in a policy by either adding them to the policy directly, or by adding them to a local user group and then adding the group to a policy. 

# To add the FSSO groups to a local user group:

1. Go to User & Authentication $>$ User Groups and click Create New. 

2. Enter a name for the group in the Name field. 

3. Set the Type to Fortinet Single Sign-On (FSSO). 

4. In the Members field, click the $^ +$ and add the FSSO groups. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/eea8927da0c2e1b71089d1e81a40c5e8fe94336f0afd0dd740a3e854265f3939.jpg)


5. Click OK. 

6. Add the local FSSO group to a policy. 

# To add the FSSO groups directly to a firewall policy:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. In the Source field, click the $^ +$ . In the Select Entries pane, select the User tab. 

3. Select the FSSO groups. 

4. Configure the remaining settings as required. 

5. Click OK. 

# Troubleshooting

If an authenticated AD user cannot access the internet or pass the firewall policy, verify the local FSSO user list: 

```txt
diagnose debug authd fsso list ----FSS0 logons---- 
```

```txt
IP: 10.1.100.188 User: test2 Groups: CN=group2,OU=Testing,DC=Fortinet-FSSO,DC=COM Workstation:MemberOf: CN=group2,OU=Testing,DC=Fortinet-FSSO,DC=COM Total number of logons listed: 1, filtered: 0 ----end of FSSO logons---- 
```

1. Check that the group in MemberOf is allowed by the policy. 

2. If the expected AD user is not in list, but other users are, it means that either: 

l The FortiGate missed the log in event, which can happen if many users log in at the same time, or 

l The user's workstation is unable to connect to the DC, and is currently logged in with cached credentials, so there is no entry in the DC security event log. 

3. If there are no users in the local FSSO user list: 

a. Ensure that the local FSSO agent is working correctly: 

```markdown
# diagnose debug enable
# diagnose debug authd fsso server-status
Server Name Connection Status Version Address
-------- FGT_A (vdom1) # Local FSSO Agent connected FSAE server 1.1 127.0.0.1 
```

The connection status must be connected. 

b. Verify the Active Directory connection status: 

```txt
# diagnose debug fsso-polling detail 1  
AD Server Status (connected):  
ID=1, name(10.1.100.131),ip=10.1.100.131,source security),users(0)  
port=auto username=Administrator  
read log eof=1, latest logon timestamp: Fri Jul 26 10:36:20 2019  
polling frequency: every 10 second(s) success(274), fail(0)  
LDAP query: success(), fail()  
LDAP max group query period(seonds): 0  
LDAP status: connected  
Group Filter: CN=group2,OU=Testing,DC=Fortinet-FSSO,DC=com+CN=group21,OU=Testing,DC=Fortinet-FSSO,DC=COM 
```

If the polling frequency shows successes and failures, that indicates sporadic network problems or a very busy DC. If it indicates no successes or failures, then incorrect credentials could be the issue. 

If the LDAP status is connected, then the FortiGate can access the configured LDAP server. This is required for AD group membership lookup of authenticated users because the Windows Security Event log does not include group membership information. The FortiGate sends an LDAP search for group membership of authenticated users to the configure LDAP server. 

FortiGate adds authenticated users to the local FSSO user list only if the group membership is one of the groups in Group Filter. 

4. If necessary, capture the output of the local FortiGate daemon that polls Windows Security Event logs: 

```txt
# diagnose debug application fssod -1 
```

This output contains a lot of detailed information which can be captured to a text file. 

# Limitations

l NTLM based authentication is not supported. 

l If there are a large number of user log ins at the same time, the FSSO daemon may miss some. Consider using FSSO agent mode if this will be an issue. See Public and private SDN connectors on page 4263 for information. 

l The FSSO daemon does not support all of the security log events that are supported by other FSSO scenarios. For example, only Kerberos log in events 4768 and 4769 are supported. 

# FSSO using Syslog as source

This example describes how to configure Fortinet Single Sign-On (FSSO) agent on Windows using syslog as the source and a custom syslog matching rule. 

The FSSO collector agent must be build 0291 or later, and in advanced mode (see How to switch FSSO operation mode from Standard Mode to Advanced Mode). 

# To configure the FSSO agent on Windows:

1. Open the FSSO agent on Windows. 

2. Click Advanced Settings. 

3. Go to the Syslog Source List tab. 

4. Select Enable this feature. 

5. Set Syslog Listening Port, or use the default port. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/7a1535d72d4575902121e1f1590ba5a4cdd3f5ed21c882f6a84feed27ec531aa.jpg)


6. Click Manage Rule. 

7. Create a new syslog rule: 

a. Click Add. 

b. Configure the rule: 

Trigger 

722051 

Logon 

assigned to session 

<table><tr><td>Username Field</td><td>User &lt;:{:username} &gt;</td></tr><tr><td>Client IPv4 Field</td><td>IPv4 Address &lt;:{:client_ip} &gt;</td></tr><tr><td>Client IPv6 Field</td><td>IPv6 Address &lt;:{:client_ipv6} &gt;</td></tr><tr><td>Group Field</td><td>Group &lt;:{:group} &gt;</td></tr><tr><td>Groups List Separator</td><td>,</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/7c66559a8c17952797c247022715f50b1d7ff3cd2a9fd5a80b94ae2092d23e0f.jpg)


c. To test the rule, enter a sample log line, then click Test. 

d. Click OK. 

8. Create a new syslog source: 

a. On the Advanced Settings window, click Add. 

b. Configure the source: 

<table><tr><td>Name</td><td>VPN-Connection</td></tr><tr><td>IP Address</td><td>192.168.100.12</td></tr><tr><td>Matching Rule</td><td>VPN</td></tr><tr><td>UserID</td><td>External: Users are not defined on the CA and user groups come from the source.
Remote User: Users are defined on a remote LDAP server and user groups are retrieved from the specified LDAP server. Any group from the syslog messages are ignored. See Connect to a remote LDAP server on page 3394.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/cfa1901616136e396117e4d83b82bb40876c2cd1a57e719b7b0cd8c54f6d4bee.jpg)


c. Click OK. 

9. Click OK. 

# Connect to a remote LDAP server

This section describes how to connect to a remote LDAP server to match the user identity from the syslog server with an LDAP server. 

# To connect to a remote LDAP server:

1. Open the FSSO agent on Windows. 

2. Click Advanced Settings. 

3. Go to the Syslog Source List tab. 

4. Click Manage LDAP Server. 

5. Click Add and configure the LDAP server settings: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/d95de40e682eb50beb7d3d6ef18d2315ff4e629df37031cc4fd16cc1f208578b.jpg)


6. Click OK. 

7. Select the syslog source and click Edit. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/098616c8d6d9aa40d118ef0230d5cb769b41a2602f068caecfb05fbd7d923b19.jpg)


8. Set User Type to Remote User, and select the LDAP server from the drop-down list. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/1ff8980ec795cb1f29488ad18d8da8a3552e5e474a627df0060ae89315bc2096.jpg)


9. Click OK. 

# Managing collector agent connection failures

Maintaining a stable connection to the collector agent is vital to the operations of FSSO. However, it is also important to plan for failures and mitigate against connection issues. 

One option is to configure multiple collector agent servers. The primary server (first server in the configuration) will be preferred. If it is offline, then the second server will be polled and so on down the list of five servers. The FortiGate polls every 10 seconds to check connectivity. If the FortiGate fails over to the next server, there is no automatic fail back mechanism when a preferred server comes back online. You must disconnect the current server for the preferred server to become primary. 

Another method to mitigate against connection issues is to configure the logon-timeout option. This option is used to manage how long authenticated FSSO users on the FortiGate will remain on the list of authenticated FSSO users when a network connection to the collector agent is lost. 

```txt
config user fsso edit <name> set server <string> set password <string> set logon-timeout <integer> next end 
```

# Option

# Description

logon-timeout <integer> 

Enter the interval to keep logons after the FSSO server is down, in minutes (1 - 2880, default $= 5$ ). 

# Example

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/29ba1472453541f6cfb91cc601bf480d0c671a9b36455f3f9eb391ada630e377.jpg)


In this example, the logon timeout is set for four minutes. 

# To configure the FSSO logon timeout:

1. Set the timeout value: 

```batch
config user fsso edit "ad" set server "10.1.100.141" set password \*\*\*\*\*\* set logon-timeout 4 next end 
```

2. Log on to a PC with a valid FSSO user account. 

3. Enable real-time debugging and check for authd polling collector agent information. During this time, the connection to the collector agent is lost: 

```txt
# diagnose debug enable
# diagnose debug application authd -1
# diagnose debug application fssod -1
021-06-10 16:20:41 authd_timer_run: 2 expired
2021-06-10 16:20:41 authd_epoll_work: timeout 39970
2021-06-10 16:20:46 fsae_ioCtx_process msg[ad]: received heartbeat 100031
2021-06-10 16:20:46 authd_epoll_work: timeout 1690
2021-06-10 16:20:47 authd_timer_run: 1 expired
2021-06-10 16:20:47 authd_epoll_work: timeout 39990
2021-06-10 16:20:56 fsae_ioCtx_process msg[ad]: received heartbeat 100032
2021-06-10 16:20:56 authd_epoll_work: timeout 31550
2021-06-10 16:21:00 _event_error[ad]: error occurred in epoll_in: Success
2021-06-10 16:21:00 disconnect_server_only[ad]: disconnecting
2021-06-10 16:21:00 authd_timer_run: 1 expired
2021-06-10 16:21:00 authd_epoll_work: timeout 9620 
```

4. After about three minutes, check that the FSSO user is still in the list of authenticated users and can connect to the internet: 

diagnose firewallauth1   
10.1.100.188，TEST1 type:fsso,id:0,duration:229,idled:229 server:ad packets:in0out0,bytes:in0out0 user_id:16777219 group_id:333554433 group_name:adCN=GROUP1,OU=TESTING,DC $\equiv$ FORTINET-FSSO,DC $=$ COM   
-----1listed,0filtered------ 

5. After four minutes, check the debugs again. Note that the FSSO users are cleared: 

```python
2021-06-10 16:24:57 authd_timer_run: 3 expired  
2021-06-10 16:24:57 authd_epoll_work: timeout 60000  
2021-06-10 16:24:59 [fsae_db_logoff:248]: vfid 0, ip 10.1.100.188, id(0), port_range sz(0)  
2021-06-10 16:24:59 [authd.fp_notify_logoff:444]: vfid 0, ip 10.1.100.188, id 0 
```

2021-06-10 16:24:59 [authd_fp_on_user_logoff:412]: vfid 0, ip 10.1.100.188 

2021-06-10 16:24:59 [authd_fp_on_user_logoff:412]: vfid 0, ip 10.1.100.188 

2021-06-10 16:24:59 [authd_fp_on_user_logoff:412]: vfid 0, ip 10.1.100.188 

2021-06-10 16:24:59 [authd_fpc_on_msg:545]: code 0, type 132, len 28 seq 0 

2021-06-10 16:24:59 [authd_fp_on_user_logoff:412]: vfid 0, ip 10.1.100.188 

2021-06-10 16:24:59 authd_epoll_work: timeout 21990 

# diagnose firewall auth l 

----- 0 listed, 0 filtered ------ 

After the connection to the collector agent is restored, all users remain in the list of authenticated users and are synchronized to the FortiGate. The users do not need to log in again for authentication. 

# Configuring FSSO firewall authentication

In this example, a Windows network is connected to the FortiGate on port 2, and another LAN, Network_1, is connected on port 3. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/2ae4bb3d91c13d3002adbbd8be7d7e03a6d71c1a2093c451b24943877ae803ec.jpg)


All Windows network users authenticate when they log on to their network. Engineering and Sales groups members can access the Internet without reentering their authentication credentials. The example assumes that you have already installed and configured FSSO on the domain controller. 

LAN users who belong to the Internet_users group can access the Internet after entering their username and password. The example shows two users: User1, authenticated by a password stored in FortiOS; and User 2, authenticated on an external authentication server. Both users are local users since you create the user accounts in FortiOS. 

1. Create a locally authenticated user account 

2. Create a RADIUS-authenticated user account 

3. Create an FSSO user group 

4. Create a firewall user group 

5. Define policy addresses 

6. Create security policies 

# Creating a locally authenticated user account

User1 is authenticated by a password stored in FortiOS. 

# To create a locally authenticated user account in the GUI:

1. Go to User & Authentication $>$ User Definition and click Create New. 

2. Configure the following settings: 

```txt
User Type Local User
User Name User1
Password hardtoguess1@@1
User Account Status Enabled 
```

3. Click Submit. 

# To create a locally authenticated user account in the CLI:

```txt
config user local  
edit user1  
set type password  
set passwd hardtoguess1@@1  
next  
end 
```

# Creating a RADIUS-authenticated user account

You must first configure FortiOS to access the external authentication server, then create the user account. 

# To create a RADIUS-authenticated user account in the GUI:

1. Go to User & Authentication $>$ RADIUS Servers and click Create New. 

2. Configure the following settings: 

```txt
Name OurRADIUSsrv   
Authentication method Default   
Primary Server   
IP/Name 10.11.101.15   
Secret OurSecret 
```

3. Click OK. 

4. Go to User & Authentication $>$ User Definition and click Create New. 

5. Configure the following settings: 

```txt
User Type Remote RADIUS User   
User Name User2   
RADIUS Server OurRADIUSsrvr   
User Account Status Enabled 
```

# 6. Click Submit.

# To create a RADIUS-authenticated user account in the CLI:

```txt
config user radius edit OurRADIUSsrv set server 10.11.102.15 set secret OurSecret set auth-type auto next   
end   
config user local edit User2 set name User2 set type radius set radius-server OurRADIUSsrv next   
end 
```

# Creating an FSSO user group

This example assumes that you have already set up FSSO on the Windows network and that it used advanced mode, meaning that it uses LDAP to access user group information. You must do the following: 

l Configure LDAP access to the Windows AD global catalog 

l Specify the collector agent that sends user log in information to FortiOS 

l Select Windows user groups to monitor 

l Select and add the Engineering and Sales groups to an FSSO user group 

# To create an FSSO user group in the GUI:

1. Configure LDAP for FSSO: 

a. Go to User & Authentication $>$ LDAP Servers and click Create New. 

b. Configure the following settings: 

```txt
Name ADserver   
Server Name / IP 10.11.101.160   
Distinguished Name dc=office,dc=example,dc=com   
Bind Type Regular   
Username cn=FSSO_Admin,cn=users,dc=office,dc=example,dc=com   
Password Enter a secure password. 
```

c. Leave other fields as-is. Click OK. 

2. Specify the collector agent for FSSO; 

a. Go to Security Fabric $>$ External Connectors and click Create New. 

b. Under Endpoint/Identity, select FSSO Agent on Windows AD. 

# c. Configure the following settings:

<table><tr><td>Name</td><td>Enter the Windows AD server name. This name appears in the Windows AD server list when you create user groups. In this example, the name is WinGroups.</td></tr><tr><td>Server IP/Name</td><td>Enter the IP address or name of the server where the agent is installed. The maximum name length is 63 characters. In this example, the IP address is 10.11.101.160.</td></tr><tr><td>Password</td><td>Enter the password of the server where the agent is installed. You only need to enter a password for the collector agent if you configured the agent to require authenticated access.
If the TCP port used for FSSO is not the default, 8000, you can run the config user fsso command to change the setting in the CLI.</td></tr><tr><td>Collector Agent AD access mode</td><td>Advanced</td></tr><tr><td>LDAP Server</td><td>Select the previously configured LDAP server. In this example, it is ADserver.</td></tr><tr><td>User/Groups/Organization Units</td><td>Select the users, groups, and OUs to monitor.</td></tr></table>

# d. Click OK.

3. Create the FSSO_Internet_users user group: 

a. Go to User & Authentication $>$ User Groups and click Create New. 

b. Configure the following settings: 

<table><tr><td>Name</td><td>FSSOINTERNET_users</td></tr><tr><td>Type</td><td>Fortinet Single Sign-On (FSSO)</td></tr><tr><td>Members</td><td>Engineering, Sales</td></tr></table>

# c. Click OK.

# To create an FSSO user group in the CLI:

```txt
config user ldap  
edit "ADserver"  
set server "10.11.101.160"  
set dn "cn=users,dc=office,dc=example,dc=com"  
set type regular  
set username "cn=administrator,cn=users,dc=office,dc=example,dc=com"  
set password set_a Secure_password  
next  
end  
config user fsso  
edit "WinGroups"  
set ldap-server "ADserver"  
set password ***  
set server "10.11.101.160" 
```

```txt
next   
end   
config user group edit FSSOINTERNET_users set group-type fsso-service set member CN=Engineering,cn=users,dc=office,dc=example,dc=com CN=Sales,cn=users,dc=office,dc=example,dc=com next   
end 
```

# Creating a firewall user group

This example shows a firewall user group with only two users. You can add additional members. 

# To create a firewall user group in the GUI:

1. Go to User & Authentication $>$ User Groups and click Create New. 

2. Configure the following settings: 

```txt
Name Internet_users   
Type Firewall   
Members User1,User2 
```

3. Click OK. 

# To create a firewall user group in the CLI:

```ruby
config user group edit Internet_users set group-type firewall1 set member User1 User2 next   
end 
```

# Defining policy addresses

# To define policy addresses:

1. Go to Policy & Objects $>$ Addresses and select Address. 

2. Click Create New. 

3. Configure the following settings: 

```txt
Name Internal_net   
Type Subnet 
```

<table><tr><td>IP/Netmask</td><td>10.11.102.0/24</td></tr><tr><td>Interface</td><td>Port 3</td></tr></table>

4. Click OK. 

5. Create another new address by repeating steps 2-4 using the following settings: 

<table><tr><td>Name</td><td>Windows_net</td></tr><tr><td>Type</td><td>Subnet</td></tr><tr><td>IP/Netmask</td><td>10.11.101.0/24</td></tr><tr><td>Interface</td><td>Port 2</td></tr></table>

# Creating security policies

You must create two security policies: one for the firewall group connecting through port 3, and one for the FSSO group connecting through port 2. 

# To create security policies using the GUI:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Click Create New. 

3. Configure the following settings: 

<table><tr><td>Incoming Interface</td><td>Port2</td></tr><tr><td>Source Address</td><td>Windows_net</td></tr><tr><td>Source User(s)</td><td>FSSOINTERNET_users</td></tr><tr><td>Outgoing Interface</td><td>Port1</td></tr><tr><td>Destination Address</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>NAT</td><td>Enabled.</td></tr><tr><td>Security Profiles</td><td>You can enable security profiles as desired.</td></tr></table>

4. Click OK. 

5. Create another new policy by repeating steps 2-4 using the following settings: 

<table><tr><td>Incoming Interface</td><td>Port3</td></tr><tr><td>Source Address</td><td>Internal_net</td></tr><tr><td>Source User(s)</td><td>Internet_users</td></tr><tr><td>Outgoing Interface</td><td>Port1</td></tr></table>

<table><tr><td>Destination Address</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>NAT</td><td>Enabled.</td></tr><tr><td>Security Profiles</td><td>You can enable security profiles as desired.</td></tr></table>

6. Click OK. 


To create security policies using the CLI:


```tcl
config firewall policy  
edit0  
set srcintf port2  
set dstintf port1  
set srcaddr Windows_net  
set dstaddr all  
set action accept  
set groups FSSO_Internet_users  
set schedule always  
set service ANY  
set nat enable  
next  
edit1  
set srcintf port3  
set dstintf port1  
set srcaddr internal_net  
set dstaddr all  
set action accept  
set schedule always  
set groups Internet_users  
set service ANY  
set nat enable  
next  
end 
```

# Include usernames in logs

Usernames can be included in logs, instead of just IP addresses. The benefits of doing this include: 

l FortiOS monitors and FortiAnalyzer reports display usernames instead of IP addresses, allowing you to quickly determine who the information pertains to. Without the usernames, it is difficult to correlate the IP addresses with specific users. 

l User activity can be correlated across multiple IP addresses. 

For example, if DHCP is used a user might receive different IP addresses every day, making it difficult to track a specific user by specifying an IP address as the match criterion. 

In this example, a collector agent (CA) is installed on a Windows machine to poll a domain controller (DC) agent (seeFSSO on page 3386 for more information). On the FortiGate, an external connector to the CA is configured to receives user groups from the DC agent. The received group or groups are used in a policy, and some examples of the usernames in logs, monitors, and reports are shown. 

# Install and configure FSSO Agent

# To download the FSSO agent:

1. Sign in to your FortiCloud account. 

2. Go to Support $>$ Firmware Download and select the Download tab. 

3. Browse to the appropriate directory for the version of the FSSO agent that you need to download. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/78bf5c5b8c185b6f43aa355257ef16207c5f0d5fae72302bc79c00565624b997.jpg)


4. Click HTTPS to download the appropriate FSSO_Setup file. 

# To install the FSSO agent:

1. Run the FSSO_Setup file with administrator privileges. 

2. Click Next, accept the terms of the license agreement, and click Next again. 

3. Select the installation directory, or use the default location, then click Next. 

4. Enter the User Name and Password, then click Next. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/2258b3c6bce778ac46ab53ef643f7f2dc34ef39a8a01d2e08f0453930799128b.jpg)


5. On the Install Options, select Advanced, then click Next. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/e273846a304c5be93170d1c262abd56bcd33bedb291dd46ae36c054fea8d2062.jpg)


6. Click Install. 

7. After the FSSO Agent installs, run Install DC Agent. 

8. Update the Collector Agent IP address and listening port as needed, then click Next. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/ca652ab381217bebc3a24638e30791d692e5431d5c89a919e5c2f0df3bbc0741.jpg)


9. Select the domain, in this example LAB:lab.local, then click Next. 

10. Set the Working Mode to DC Agent Mode, then click Next to install the agent. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/ada04dc37a0ac4c95a39a6d3764bf5fd3fe9dad964ef05085c896db799b70e14.jpg)


11. After the DC agent mode installation finishes, Reboot the DC to complete the setup. 

# To configure the FSSO agent:

1. Open the FSSO agent. 

2. Enable Require authentication from FortiGate and enter a password for FortiGate authentication. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/9f353144b7fe7421f6e0e9d0f4714a465ac719e787cace29690848b545ce914a.jpg)


3. Click Set Group Filters, and create a default group filter to limit the groups that are sent to the FortiGate. 

4. Click Save&close. 

# Configure the FortiGate

Create an external connector to the FSSO agent to receive the AD user groups. Add the user group or groups as the source in a firewall policy to include usernames in traffic logs. Enable security profiles, such as web filter or antivirus, in the policy to include the usernames in UTM logs. 

Event logs include usernames when the log is created for a user action or interaction, such as logging in. 

# To create an external connector:

1. On the FortiGate, go to Security Fabric $>$ External Connectors. 

2. Click Create New and select FSSO Agent on Windows AD. 

3. Set the Primary FSSO agent to the previously configured Collector Agent IP address and authentication password. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/4d7db24596f01b39b5bed037e13445ab3e6d615d2bfce86028f2c8e00766d4d9.jpg)


4. Click OK 

The connector shows a green arrow when the connection is established, and a number in the top right indicating the number of AD groups received from the DC agent. Edit the connector to view the user groups. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/f75ccddc127a1ba5c0f52325afbfa50f8c22b9b92b902be21dab314934d03742.jpg)


# To configure a policy with an imported user group and web filter in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Edit an existing policy, or create a new one. See Firewall policy on page 1686 for information. 

3. Add the FSSO groups or groups as sources: 

a. Click in the Source field. 

b. Select the User tab. 

c. Select the group or groups. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/0d8009b4cad2ffe2c089ee3574a38c6f775803feb9a4fd5bd988418e5eee166f.jpg)


d. Click Close. 

4. Under Security Profiles, enable Web Filter and select a profile that monitors or blocks traffic, such as the monitor-all profile. See Web filter on page 2138 for information. 

5. Click OK. 

To configure a policy with an imported user group and web filter in the CLI: 

config firewall policy edit0 set name"LAN to WAN" set srcintf"port5" set dstintf"port1" set action accept set srcaddr"LAN" set dstaddr"all" set schedule"always" set service"ALL" set utm-status enable set ssl-ssh-profile "certificate-inspection" set webfilter-profile "monitor-all" set logtraffic all set nat enable set fsso-groups"CN=USERS,DC $\equiv$ LAB,DC $\equiv$ LOCAL" next   
end 

# Log, monitor, and report examples

For more information about logs, see the FortiOS Log Message Reference. 

Traffic logs: 

Without a web filter profile applied: 

```html
date=2022-05-24 time=13:50:47 eventtime=1653425447661722283 tz=-0700" logid="000000015" type="traffic" subtype="forward" level="notice" vd="root" srcip=10.1.0.11 identifier=0 srcintf="port5" srcintfrole="lan" dstip=192.168.2.200 dstintf="port1" dstintfrole="wan" srccountry="Reserved" dstcountry="Reserved" sessionid=708558 proto=1 action="start" policyid=15 policytype="policy" poluuid="5bf426fe-794b-51ec-dedf-4318a843c5b5" policymname="LAN to WAN" user="USER2" authserver="Corp_Users" service="PING" trandisp="snat" transip=192.168.2.99 transport=0 duration=0 sentbyte=0 rcvdbyte=0 sentpkt=0 rcvdpkt=0 appcat="unscanned" 
```

With a web filter profile applied: 

```txt
date=2022-05-25 time=12:16:54 id=7101754911016091650 itime=2022-05-25 12:16:07 euid=1039 epic=1037  
dsteuid=3 dstepid=101 type=traffic subtype=forward level=notice action=close utmaction=allow  
policyid=15 sessionid=683 srcip=10.1.0.11 dstip=104.26.1.188 transip=192.168.2.99 srcport=64494  
dstport=443 transport=64494 trandisp=snat duration=7 proto=6 sentbyte=1855 rcvdbyte=18631  
sentpkt=16 rcvdpkt=21 logid=000000013 user=USER2 group=CN=USERS,DC=LAB,DC=LOCAL service=HTT  
PS app=HTTSS appcat=unscanned srcintfrole=lan dstintfrole=wan srcserver=0 policytype=policy  
eventtime=1653506215490475553 countweb=1 poluuid=5bf426fe-794b-51ec-dcdf-4318a843c5b5  
srcmac=00:0c:29:5e:f5:25 mastersrcmac=00:0c:29:5e:f5:25 srchwendor=VMware  
srchwversion=Workstation pro srcfamily=Virtual Machine srcswversion=10 devtype=Server  
osname=Windows srccountry=Reserved dstcountry=United States srcinf port5 dstinf port1  
authserver=Corp_Users policyname=LAN to WAN hostname www-yellow.com catdesc=Reference tz=-0700  
devid=FGVM01TM22000459 vd=root dtime=2022-05-25 12:16:54 itime_t=1653506167 
```

# UTM log:

```txt
date=2022-05-25 time=12:16:46 id=7101754876656353280 itime=2022-05-25 12:15:59 euid=1039 epid=1037  
dsteuid=3 dstepid=101 type=utm subtype=webfilter level=notice action=passthrough sessionid=683  
policyid=15 srcip=10.1.0.11 dstip=104.26.1.188 srcport=64494 dstport=443 proto=6 cat=39  
logid=0317013312 service=HTTPS user=USER2 group=CN=USERS,DC=LAB,DC=LOCAL  
eventtime=1653506207694977460 sentbyte=548 rcvbyte=0 srcintfrole=lan dstintfrole=wan  
direction=outgoing method=domain reqtype=direct url=https://www-yellow.com/  
hostname=www-yellow.com profile=default catdesc=Reference eventtype=ftgd.allow srcintf=port5  
dstintf=port1 authserver=Corp_Users msg=URL belongs to an allowed category in policy tz=-0700  
srcuuid=41cad638-794b-51ec-a8c9-8128712cb495 dstuuid=e1067f08-8e38-51eb-4b07-64f219140388  
policytype=policy srccountry=Reserved dstcountry=United States poluuid=5bf426fe-794b-51ec-dcdf-4318a843c5b5 devid=FGVM01TM22000459 vd=root dtime=2022-05-25 12:16:46 itime_t=1653506159 
```

# Event log:

```batch
date=2019-05-13 time=11:20:54 logid="0100032001" type="event" subtype="system" level="information"
vd="vdom1" eventtime=1557771654587081441 logdesc="Admin login successful" sn="1557771654"
user="admin" ui="ssh(172.16.1.1)" method="ssh" srcip=172.16.200.254 dstip=172.16.200.2
action="login" status="success" reason="none" profile="super_admin" msg="Administrator admin
logged in successfully from ssh(172.16.200.254)" 
```

# FortiOS monitors:

The FortiView Web Sites by Bytes monitor shows a list of visited websites. Double click a specific domain (or manually create a filter), such as microsoft.com, to see a breakdown of the usernames and IP addresses that visited that domain. See Monitors on page 166 for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/82d5b1c438c28eb2368420b9505e50adbfb6fe166f1e1c1adb64d9747ebd26ac.jpg)


# FortiAnalyzer reports:

The User Detailed Browsing Log report require a username or IP address to run. If a username is used, the report includes logs related to that user regardless of their IP address. For example, the following report show two source IP addresses: 

# FORTINET

User: USER2 

Source IP: 10.1.0.11, 10.1.0.222 

Hostname (MAC): 00:0c:29:5e:f5:25,LAB, PC1 

Source Interface:port5 

Devices:FGVM01TM22000459 

<table><tr><td>#</td><td>Timestamp</td><td>Category</td><td>Website</td><td>Action</td><td>Bytes</td></tr><tr><td>1</td><td>2022-05-25 13:05:50</td><td>InformationTechnology</td><td>edgedl.me.gvt1.com</td><td>allow</td><td>10.82 MB</td></tr><tr><td>2</td><td>2022-05-25 12:39:02</td><td>Sports</td><td>bdata-producedclips.mlb.com</td><td>allow</td><td>6.44 MB</td></tr><tr><td>3</td><td>2022-05-25 12:39:00</td><td>Streaming Media and Download</td><td>rr8--sn-uxa0n-t8gl.googlevideo.com</td><td>allow</td><td>3.22 MB</td></tr><tr><td>4</td><td>2022-05-25 13:02:07</td><td>Personal Vehicles</td><td>www.dodge.com</td><td>allow</td><td>3.10 MB</td></tr><tr><td>5</td><td>2022-05-25 12:16:54</td><td>Reference</td><td>www.yellow.com</td><td>allow</td><td>2.97 MB</td></tr><tr><td>6</td><td>2022-05-25 12:39:02</td><td>Sports</td><td>builds.mlbstatic.com</td><td>allow</td><td>2.92 MB</td></tr><tr><td>7</td><td>2022-05-25 13:01:47</td><td>Business</td><td>www.ford.com</td><td>allow</td><td>1.44 MB</td></tr><tr><td>8</td><td>2022-05-25 12:39:02</td><td>Sports</td><td>www.mlbstatic.com</td><td>allow</td><td>1.20 MB</td></tr><tr><td>9</td><td>2022-05-25 13:05:44</td><td>InformationTechnology</td><td>www.googletagmanager.com</td><td>allow</td><td>1.10 MB</td></tr><tr><td>10</td><td>2022-05-25 12:39:02</td><td>Search Engines and Portals</td><td>ampcid.google.com</td><td>allow</td><td>914.17 KB</td></tr><tr><td>11</td><td>2022-05-25 12:39:01</td><td>Sports</td><td>ca.global.nba.com</td><td>allow</td><td>802.94 KB</td></tr><tr><td>12</td><td>2022-05-25 12:39:02</td><td>Information</td><td>imasdk.googleapiis.com</td><td>allow</td><td>715.34 KB</td></tr></table>

The Web Usage report includes all usernames and IP addresses that match the specified conditions, like most visited categories. 

<table><tr><td>Web Usage Report</td></tr><tr><td>Web Usage Summary</td></tr><tr><td>Requests Summary</td></tr><tr><td>Browsing Time Summary</td></tr><tr><td>Bandwidth Summary</td></tr><tr><td>Web Activity</td></tr><tr><td>Top 20 Most Active Users</td></tr><tr><td>Top 20 Most Visited Categories</td></tr><tr><td>Top 50 Most Visited Sites</td></tr><tr><td>Web Browsing</td></tr><tr><td>Top 10 Online Users</td></tr><tr><td>Top 10 Categories</td></tr><tr><td>Top 50 Sites By Browsing Time</td></tr><tr><td>Internet Bandwidth Usage</td></tr><tr><td>Top 20 Bandwidth Users</td></tr><tr><td>Top 20 Categories By Bandwidth</td></tr><tr><td>Top 50 Sites (and Category) by Bandwidth</td></tr><tr><td>Most Restricted</td></tr><tr><td>Top 20 Most Restricted Users</td></tr><tr><td>Top 20 Most Restricted</td></tr></table>


Top 20 Most Active Users


<table><tr><td>#User (or IP)</td><td>Hostname</td><td>Requests</td></tr><tr><td>1 10.1.0.11</td><td>PC1</td><td>513</td></tr><tr><td>2 USER2</td><td>PC1</td><td>506</td></tr><tr><td>3 USER2</td><td>10.1.0.222</td><td>181</td></tr><tr><td>4 ADMINISTRATOR</td><td>DC</td><td>38</td></tr><tr><td>5 10.1.0.10</td><td>DC</td><td>15</td></tr></table>


Top 20 Most Visited Categories


<table><tr><td>#</td><td>Category</td><td>Requests</td></tr><tr><td>1</td><td>Information Technology</td><td>470</td></tr><tr><td>2</td><td>Advertising</td><td>216</td></tr><tr><td>3</td><td>Business</td><td>140</td></tr><tr><td>4</td><td>Search Engines and Portals</td><td>77</td></tr><tr><td>5</td><td>Web Analytics</td><td>50</td></tr><tr><td>6</td><td>Sports</td><td>45</td></tr><tr><td>7</td><td>Content Servers</td><td>36</td></tr><tr><td>8</td><td>Personal Vehicles</td><td>24</td></tr><tr><td>9</td><td>Meaningless Content</td><td>19</td></tr><tr><td>10</td><td>Streaming Media and Download</td><td>17</td></tr><tr><td>11</td><td>Social Networking</td><td>12</td></tr><tr><td>12</td><td>Information and Computer Security</td><td>8</td></tr><tr><td>13</td><td>Shopping</td><td>7</td></tr><tr><td>14</td><td>Instant Messaging</td><td>6</td></tr><tr><td>15</td><td>Internet Radio and TV</td><td>5</td></tr><tr><td>16</td><td>Reference</td><td>3</td></tr><tr><td>17</td><td>Newsgroups and Message Boards</td><td>2</td></tr><tr><td>18</td><td>Web-based Applications</td><td>2</td></tr><tr><td>19</td><td>Games</td><td>1</td></tr><tr><td>20</td><td>File Sharing and Storage</td><td>1</td></tr></table>


Top 50 Most Visited Sites


<table><tr><td># Website</td><td>Category</td><td>Requests</td></tr><tr><td>1 edgedl.me.gvtl.com</td><td>Information Technology</td><td>58</td></tr><tr><td>2 v10 events data microsoft.com</td><td>Information Technology</td><td>24</td></tr><tr><td>3 settings-win data microsoft.com</td><td>Information Technology</td><td>20</td></tr><tr><td>4 cms.nhl.bamgrid.com</td><td>Streaming Media and Download</td><td>12</td></tr><tr><td>5 websocket.dg toyota.com</td><td>Personal Vehicles</td><td>11</td></tr></table>

See Reports in the FortiAnalyzer Administration guide for more information. 

# Wireless configuration

See the FortiWiFi and FortiAP Configuration Guide. 

# Switch Controller

Use the Switch Controller function, also known as FortiLink, to remotely manage FortiSwitch units. In the commonly-used layer 2 scenario, the FortiGate that is acting as a switch controller is connected to distribution FortiSwitch units. The distribution FortiSwitch units are in the top tier of stacks of FortiSwitch units and connected downwards with Convergent or Access layer FortiSwitch units. To leverage CAPWAP and the Fortinet proprietary FortiLink protocol, set up data and control planes between the FortiGate and FortiSwitch units. 

FortiLink allows administrators to create and manage different VLANs, and apply the full-fledged security functions of FortiOS to them, such as 802.1X authentication and firewall policies. Most of the security control capabilities on the FortiGate are extended to the edge of the entire network, combining FortiGate, FortiSwitch, and FortiAP devices, and providing secure, seamless, and unified access control to users. 

FortiLink is not supported if there is a 3rd party switch in between the FortiGate and FortiSwitch in a layer 2 network. However, FortiLink is supported over a layer 3 network. See FortiLink mode over a layer-3 network in the FortiLink Guide. 

See FortiSwitch devices managed by FortiOS. 

# System

This topic contains information about FortiGate administration and system configuration that you can do after installing the FortiGate in your network. 

# Basic system settings

# Administrators

By default, FortiGate has an administrator account with the username admin and no password. See Administrators on page 3417 for more information. 

# Administrator profiles

An administrator profile defines what the administrator can see and do on the FortiGate. See Administrator profiles on page 3454 for more information. 

# Password policy

Starting in FortiOS 7.6.5, the password policy is enabled and enforced. See Password policy on page 3438 for more information. 

# Interfaces

Physical and virtual interface allow traffic to flow between internal networks, and between the internet and internal networks. See Interfaces on page 199 for more information. 

# Advanced system settings

# SNMP

The simple network management protocol (SNMP) allows you to monitor hardware on your network. See SNMP on page 3786 for more information. 

# DHCP server

You can configure one or more DHCP servers on any FortiGate interface. See DHCP servers and relays on page 497 for more information. 

# VDOM

You can use virtual domains (VDOMs) to divide a FortiGate into multiple virtual devices that function independently. See Virtual Domains on page 3542 for more information. 

# High availability

You can configure multiple FortiGate devices, including private and public cloud VMs, in HA mode. See High Availability on page 3585 for more information. 

# Certificates

You can manage certificates on the FortiGate. See Certificates on page 3856 for more information. 

# Operating modes

A FortiGate or VDOM (in multi-vdom mode) can operate in either NAT/route mode or transparent mode. 

# NAT/route mode

The FortiGate or VDOM is installed as a gateway or router between multiple networks, such as a private network and the internet. One function of NAT/route mode is to allow the FortiGate to hide the IP addresses on the private network using NAT. NAT/route mode can also be used to connect to multiple ISPs in an SD-WAN setup, and to route traffic between different networks. . 

By default, new VDOMs are set to NAT/route operation mode. 

# Transparent mode

The FortiGate or VDOM operates in layer 2 to forward traffic between network devices such as routers, firewalls, and switches. For example. it can be installed inline between a router and a switch to perform security scanning without changing the network topology or modifying the IP addresses. When you add a FortiGate that is in transparent mode to a network, it only needs to be provided with a management IP address in order to access the device. It is recommended that a dedicated interface is used to connect to the management network in transparent mode. 

The following topology is an example of a transparent mode FortiGate inserted inline between a router and a switch: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/17b62643d5e2f9ec86a938c8e37a85dce58186a543eca04074be7944f151b4f3.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/d947cc5457daf6097c8ccae40f176d3f34bbf45c13dbf9dfbadf8df3bf835d0e.jpg)


Using transparent mode VDOMs is recommended when multiple VLANs pass through the FortiGate. Otherwise, they must be separated into different forwarding domains within the same VDOM. 

# Changing modes

The following is a sample configuration for changing from NAT/route operation mode to transparent operation mode in the CLI: 

```txt
config system settings set opmode transparent set manageip <IP_address> set gateway <gateway_address> end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/f4d1e8eb4d1d6a06d5d284517bb8b8dfb80a8f1f6397829e36c694fae3346887.jpg)


The gateway setting is optional. However, once the operation mode is changed from NAT/route to transparent, the gateway configuration is found under the static router settings: 

```txt
config router static edit <seq-num> set gateway <IP_address> next end 
```

The following is a sample configuration for changing from transparent operation to NAT/route operation mode in the CLI: 

```txt
config system settings set opmode nat set ip <IP_address> set device <interface> set gateway <gateway_address> end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/88634781e7074c4c622201d8dd01a6954ea17b9ff2a930d9b3c0127a13e05bff.jpg)


The IP and device settings are mandatory. Once the operation mode is changed from transparent to NAT/route, the IP address configuration is found under the corresponding interface settings: 

```txt
config system interface edit <interface> set ip <IP_address> next end The gateway setting is optional. However, once the operation mode is changed, the gateway configuration is found under the static router settings: 
```

```txt
config router static  
edit <seq-num>  
set gateway <IP_address>  
device <interface>  
next  
end 
```

# Administrators

By default, FortiGate has an administrator account with the username admin and no password. To prevent unauthorized access to the FortiGate, this account must be protected with a password. Additional administrators can be added for various functions, each with a unique username, password, and set of access privileges. 

The following topics provide information about administrators: 

l Local authentication on page 3418 

l Remote authentication for administrators on page 3420 

l Administrator account options on page 3423 

l REST API administrator on page 3430 

l SSO administrators on page 3432 

l FortiCloud SSO on page 3432 

l Allowing the FortiGate to override FortiCloud SSO administrator user permissions on page 3433 

l Password policy on page 3438 

l Public key SSH access on page 3443 

l Separating the SSHD host key from the administration server certificate on page 3445 

l Restricting SSH and Telnet jump host capabilities on page 3446 

l Restricting local administrator logins through the console on page 3447 

l Remote administrators with TACACS+ VSA attributes on page 3449 

# Local authentication

By default, FortiGate has one super admin named admin. You can create more administrator accounts with different privileges. 

# To create an administrator account in the GUI:

1. Go to System $>$ Administrators. 

2. Select Create New $>$ Administrator. 

3. Specify the Username. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/2e79b140a74b3e73ce846e63d3ae1e386a721084574e8b62e1486b8afdacc96c.jpg)


l Usernames can include lower and upper case letters (a-z, A-Z), numbers (0- 9), underscores (_), and dashes (-) 

l Usernames cannot start with a dash (-) 

l Usernames can end with dollar symbol ($) 

l Usernames must not use the following characters: < > ( ) # " '. Using these characters in an administrator username might have a cross site scripting (XSS) vulnerability. 

4. Set Type to Local User. 

5. Set the password. 

6. Set Administrator profile to a profile. 

7. Set other fields as needed. 

8. Click OK. The Enter your administrative password to proceed dialog box displays. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/e435a22cad350bff7a2a882c807ed3a894761977301d1e50a3bb0d9e0e39bfaa.jpg)


9. Enter your password and click OK. 

# To create an administrator account in the CLI:

```txt
config system admin  
edit <admin_name>  
set accprofile <profile_name>  
set vdom <vdom_name>  
set password <password for this admin>  
Please enter current administrator password: <your password>  
next  
end 
```

# Administrative authentication and session monitoring

A http_authd daemon performs all administrative authentication, enhancing the efficiency and centralization of authentication processes. 

The diagnose http_authd command is available to monitor session entries, providing improved oversight and management of authentication activities. 

<table><tr><td>Command</td><td>Description</td></tr><tr><td>http_authd session list</td><td>List all HTTP authentication database entries.</td></tr><tr><td>http_authd saml-dump clean</td><td>Run a manual SAML dump clean up.</td></tr></table>

The following example demonstrates reviewing HTTP authentication session entries: 

```txt
diagnose http_authd session list   
http_authd session list   
[   
{"login_context":"admin_name":"Local_Process_Access", "login_name":"Local_Process_Access", "admin_profile":"LOCAL_PROCESS_PROFILE", "gui/custom_PROF":"name":"LOCAL_PROCESS_PROFILE", "global":true, "adminttimeout_override":0, "cli(diagnose":true, "cli_get":false, "cli_show":false, "cli_exec":false, "exec_ssh":false, "exec_telnet":false, "accgrp":"secfabgrp":"read", "ftviewgrp":"read", "netgrp":"read", "sysgrp":"read", "fwgrp":"read", "utmgrp":"read", "vpngrp":"read", "authgrp":"read", "wifi":"read", "loggrp":"read" } }, "userfrom":"Node.js", "login_method":"https", "is_remote_auth":"false", "radius_vdom_override sz":0 }, "request_source":"local", 
```

```javascript
"remote_vdom":"root", "source_addr":"","destination_addr":"","auth_method":"Fabric trusted access", "login_type":"none", "timeout":1750981662, "login_time":1750981362 }, 
```

# Remote authentication for administrators

Administrators can use remote authentication, such as LDAP, RADIUS, and TACACS+ to connect to the FortiGate. 

Configuring remote authentication with an LDAP server is shown. For more information about configuring LDAP, see Configuring an LDAP server on page 3225. 

For information about configuring RADIUS or TACACS+ servers, see Configuring a RADIUS server on page 3244 and TACACS+ servers on page 3336. To use a RADIUS or TACACS+ server for remote authentication, configure the server, and then add it to the user group instead of the LDAP server. 

Local logins can also be restricted when remote authentication servers are available, see Restricting logins from local administrator accounts when remote servers are available on page 3423. 

Configuring remote authentication for administrators using LDAP includes the following steps: 

1. Configuring the LDAP server on page 3420 

2. Adding the LDAP server to a user group on page 3421 

3. Configuring the administrator account on page 3421 

# Configuring the LDAP server

# To configure the LDAP server in the GUI:

1. Go to User & Authentication $>$ LDAP Servers and click Create New. 

2. Enter the server Name and Server IP/Name. 

3. Enter the Common Name Identifier and Distinguished Name. 

4. Set the Bind Type to Regular and enter the Username and Password. 

5. Click OK. 

# To configure the LDAP server in the CLI:

```txt
config user ldap
edit <name>
    set server <server_ip>
    set cnid "cn"
    set dn "dc=XYZ,dc=fortinet,dc=com" 
```

set type regular   
set username "cn=Administrator,dc $\equiv$ XYA, dc $=$ COM"   
set password <password>   
next   
end 

# Adding the LDAP server to a user group

After configuring the LDAP server, create a user group that includes that LDAP server. 

# To create a user group in the GUI:

1. Go to User & Authentication $>$ User Groups and click Create New. 

2. Enter a Name for the group. 

3. In the Remote groups section, select Create New. 

4. Select the Remote Server from the dropdown list. 

5. Click OK. 

# To create a user group in the CLI:

```txt
config user group edit <name> set member <ldap_server_name> next end 
```

# Configuring the administrator account

After configuring the LDAP server and adding it to a user group, create a new administrator. For this administrator, instead of entering a password, use the new user group for authentication. 

A remote authentication server can allow authentication of either a single user or any user from a specified group. 

Public key infrastructure (PKI) administrator authentication requires a PKI user instead of a remote server. For information about creating a PKI user, see Configuring a PKI user on page 3378. 

# To create an administrator to match a single user in the GUI:

1. Go to System $>$ Administrators and click Create New $>$ Administrator. 

2. Specify the Username. 

This username is used when the administrator logs in, and is what FortiOS sends to the remote authentication server for authorization. 

3. Set Type to Match a user on a remote server group. 

4. In Remote User Group, select the user group that you created. 

5. Select an Administrator Profile. 

6. Enter a Backup Password, to be used if the remote authentication server is unreachable. 

# 7. Click OK.

# To create an administrator match a single user in the CLI:

```txt
config system admin  
edit <name>  
    set remote-auth enable  
    set accprofile super_admin  
    set remote-group <ldap_group_name>  
    set password ***  
    next  
end 
```

# To create an administrator to match all users in a remote server group in the GUI:

1. Go to System $>$ Administrators and click Create New $>$ Administrator. 

2. Specify the Username. 

This username is only used to identify this administrator group. Administrators can log in with any username in the remote user group. 

3. Set Type to Match all users in a remote server group. 

4. In Remote User Group, select the user group that you created. 

5. Select an Administrator Profile. 

6. Click OK. 

# To create an administrator to match all users in a remote server group in the CLI:

```txt
config system admin  
edit <name>  
    set remote-auth enable  
    set accprofile super_admin  
    set wildcard enable  
    set remote-group <ldap_group_name>  
    next  
end 
```

# To create an administrator that uses a PKI group in the GUI:

1. Go to System $>$ Administrators and click Create New $>$ Administrator. 

2. Specify the Username. 

3. Set Type to Use public key infrastructure (PKI) group. 

4. In Remote User Group, select the user group that you created. 

5. Select an Administrator Profile. 

6. Click OK. 

# To create an administrator that uses a PKI group in the CLI:

```ruby
config system admin  
edit <name>  
    set remote-auth enable  
    set accprofile super_admin  
    set peer-group <pki_group_name>  
    next  
end 
```

# Restricting logins from local administrator accounts when remote servers are available

Logins from local administrator accounts can be restricted when remote servers are available. When enabled, FortiOS will check if all of the remote servers used by administrators are down before allowing a local administrator to log in. This option is applied globally, and is disabled by default. 

# To restrict local administrator authentication when a remote authentication server available:

```txt
config system global set admin-restrict-local enable end 
```

# Administrator account options

Options to further define the access and abilities of an administrator account include: 

l Multi-factor authentication on page 3423 

l Restricting logins to trusted hosts on page 3425 

l Restricting administrators to guest account provisioning on page 3426 

l Global and VDOM administrators on page 3426 

l Using FortiAuthenticator and FortiToken for 2FA on page 3426 

# Multi-factor authentication

Multi-factor authentication (MFA) requires authenticating administrators to supply more than one factor to identify themselves in addition to their password, such as a FortiToken. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/a832d22ece3652e5829a5ed24f0ffa52b6ec16060b8fcc71f2d2e5218aeeae0a.jpg)


Before enabling MFA, it is recommended that you create second administrator account that is configured to guarantee administrator access to the FortiGate if you are unable to authenticate on the main account for any reason. 

Multi-factor authentication options include: 

l FortiToken 

l FortiIdentity Cloud 

Email 

l SMS 

# FortiToken

# To associate a FortiToken to an administrator account using the GUI:

1. Ensure that you have successfully added your FortiToken serial number to FortiOS and that its status is Available. 

2. Go to System $>$ Administrators. Edit the admin account. This example assumes that the account is fully configured except forMFA. 

3. Enable Two-factor Authentication and for Authentication Type, select FortiToken. 

4. From the Token dropdown list, select the FortiToken serial number. 

5. In the Email Address field, enter the administrator's email address. 

6. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/a46f53ffa393de4dd0c1b6f78c910893b560dbb3d0abe0709235563fc6b734ac.jpg)


For a mobile token, click Send Activation Code to send the activation code to the configured email address. The admin uses this code to activate their mobile token. You must have configured an email service in System $>$ Settings to send the activation code. 

# To associate a FortiToken to an administrator account using the CLI:

```txt
config system admin  
edit <username>  
    set password "myPassword"  
    set two-factor fortitoken  
    set fortitoken <serial_number>  
    set email-to "username@example.com"  
    next  
end 
```

The fortitoken keyword is not visible until you select fortitoken for the two-factor option. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/53253cfa120cdbfd237cd59b11f6b519e35c1083d140ed3bd5157758f0b50496.jpg)


Before you can use a new FortiToken, you may need to synchronize it due to clock drift. 

# FortiIdentity Cloud

FortiIdentity Cloud (formerly FortiToken Cloud) is an Identity and Access Management as a Service (IDaaS) cloud service provided by Fortinet. It enables FortiGate and FortiAuthenticator customers to add MFA for their users using Mobile or Hard tokens. 

For more information, see Getting started—FGT-FTC users in the FortiIdentity Cloud Administration Guide. 

# Email

Enter an email address to send an MFA code to that address. 

# SMS

Enable SMS then select the Country Dial Code and enter the Phone Number (sms-phone in the CLI) to send an MFA code to. 

SMS messages can also be sent to the FortiGuard SMS server or a custom server. 

config system admin edit "admin" .. set sms-server {fortiguard | custom} set sms-server-custom $\ldots$ next   
end 

# Restricting logins to trusted hosts

Administrator accounts can be configured to only be accessible to a user using a trusted host. You can set a specific IP address for the trusted host, or use a subnet. Up to ten trusted hosts can be specified for an administrator. 

When trusted hosts are defined for all of the administrators on the FortiGate, the administrative access on each interface will be restricted to the trusted hosts that are defined for the administrator, except for ping. If ping is enabled on an interface, it works regardless of the trusted hosts. 

# Configuring a trusted host for SSO administrator accounts

Trusted Hosts can only be configured for local and REST API administrator accounts. It is not possible to directly configure trusted hosts on SAML-based SSO administrator accounts, but an SSO administrator account must be able to access the FortiGate GUI in order to login. 

A scenario could arise where local administrators all have trusted hosts defined for a particular management subnet and an SSO administrator needs to log in from a different subnet but is unable to define a trusted host. 

Instead, create another local administrator account that has trusted hosts configured but no actual administrative access to anything (that is, a dummy account). The general steps to do this are: 

1. Create an administrator profile in System $>$ Admin Profile called no-access that has all of its permissions set to None. 

2. Create a dummy local administrator account in System $>$ Administrator and assign it the no-access administrator profile. Give the administrator a long, random password to secure the account, even though this account does not have access to anything. 

3. Configure trusted hosts (enable Restrict login to trusted hosts) and add the source subnets/addresses that the SSO administrator will access the FortiGate from. 

4. Save the configuration. 

# Restricting administrators to guest account provisioning

To simplify guest account creation, an administrator account can be created exclusively for guest user management. This allows new accounts to be created without requiring full administrative access to FortiOS. 

When enabling this option, a guest group must be specified for the administrator to provision new accounts to. See Configuring guest user groups on page 3209 for information about creating such a group. 

# Global and VDOM administrators

When a FortiGate is in multi-VDOM mode, it can be managed by either global or per-VDOM administrators. Each type of administrator will have a different view of the GUI that corresponds to their role. For more information, see Administrator roles and views on page 3544. 

For information about configuring per-VDOM administrators, see Create per-VDOM administrators on page 3551. 

# Using FortiAuthenticator and FortiToken for 2FA

FortiAuthenticator can be used to centralize identity and access management and to enforce 2FA with FortiTokens. 

In this example, FortiAuthenticator has local users configured with a FortiToken applied to each user. A remote user group is configured on the FortiGate to connect to the FortiAuthenticator via MSCHAPv2. This user group is applied to the Administrator account. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/9396ab4d08c3d63d4acba94379ce2daf6c3c8a9cdd5783fefbd645e59c7cace5.jpg)


If you encounter the error No Message-Authenticator attribute when you test your RADIUS connection, ensure that your FortiAuthenticator is running a version that resolves CVE-2024-3596. 

See RADIUS Connection on page 3247 for details. 

# To configure the FortiAuthenticator:

1. Go to Authentication $>$ User Management $>$ Local Users to define a Local User. 

2. Enable One-Time Password (OTP) authentication. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/a70fd193ed5e25ee0649871ad8dc5a3f30e0f5f44b0c60f851029de4ec192eea.jpg)


3. Save the user. 

4. Go to Authentication $>$ RADIUS Service $>$ Clients to create a new client: 

a. Enter the IP of the connecting FortiGate. 

b. Create a Secret. 

c. Save the client. 

5. Go to Authentication $>$ RADIUS Service $>$ Policies to create a new policy: 

a. Select the newly created RADIUS Client. 

b. Set Identity Source to local for Local Users. 

c. Save the policy. 

# To configure the FortiGate:

1. Add a RADIUS server: 

a. Go to User & Authentication $>$ RADIUS Servers and click Create New. 

b. Optionally, specify your Authentication method. For example, specify MS-CHAP-v2. 

c. For the Primary Server, set IP/Name to the IP address of the FortiAuthenticator and enter the Secret. 

d. Click OK. 

2. Create a user group: 

a. Go to User & Authentication $>$ User Groups and click Create New. 

b. In the Remote Groups table, click Add. 

c. Add the Remote Server that was just created and click OK. 

d. Click OK. 

3. Create a new admin user: 

a. Go to System $>$ Administrators and click Create New $>$ Administrator. 

b. Set Type to Match all users in a remote server group. 

c. Choose an Administrator profile. 

d. Set Remote User Group to the new group that was just created. 

e. Click OK. 

4. Log out and then back into the FortiGate. 

5. When prompted, enter the user credentials for the FAC users. 

6. If the password is correct, you will be prompted for the FortiToken key. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/b9201056eaf0644e181706b09d1fd6aaa9938ee4cc910380e0c830d4763dc93a.jpg)


7. Enter the key or approve the push notification. 

You are now logged into the FortiGate. 

8. Go to Log & Events $>$ System Events and find the user logs indicating the remote user has logged in successfully. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/541bcb2bb219afeb37a0083063ee2639e9e4bdd7a4067dc043459e0f6dc1af59.jpg)


FGT-Corp $ execute log filter category event 

FGT-Corp $\$ 1$ execute log display 1028 logs found. 10 logs returned. 

1: date=2025-12-11 time=19:38:34 eventtime=1765510714165848638 tz $=$ "-0800" logid="0100032001" type $^ { \ast = }$ "event" subtype $^ { \ast = }$ "system" level $\mathbf { \Psi } _ { \cdot } =$ "information" vd="root" logdesc $=$ "Admin login successful" sn="1765510714" user $: =$ "jsmith" ui $=$ "jsconsole(172.16.7.254)" method="jsconsole" srcip=172.16.7.254 dstip=172.16.7.1 action="login" status $=$ "success" reason="none" profile $=$ "prof_admin" msg="Administrator jsmith logged in successfully from jsconsole (172.16.7.254)" 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/42b115eb35bed843e51f84fc4f3be6ceafa1ea3cfbf385a6a88132eff4eff57c.jpg)


When using MSCHAP or MSCHAPv2, the FortiToken must be managed by the FortiAuthenticator. It will not function when using FortiTokens managed by FortiIdentity Cloud. 

When the token code is entered by the user, this code is encoded into the MSCHAP message as it is sent to FortiAuthenticator. FortiAuthenticator cannot decode the original code, but it can perform a comparison by calculating the hash from the FortiToken seed that resides on the FortiAuthenticator. To work with FortiIdentity Cloud, PAP must be used, preferably with RadSec. 

# Changing your remote user password after expiry

When a user password expires on the FortiAuthenticator, the FortiGate can force the admin user to change their password. To support this feature, the FortiGate must use MSCHAP or MSCHAPv2 to communicate with the FortiAuthenticator. 

When a password is expired and an administrator logs into the FortiGate, after passing authentication and 2FA, they will be prompted to change their password. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/f93836dda62a27ee1e6d0db009ef65f4aac3d0806396ac886f56b79e10c83dfd.jpg)


On the FortiAuthenticator, find the logs for the password change in Logging $>$ Log Access > Logs. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/920679e271a8537cbf7256840b137a432bde72290b0b47e7a3f6804b00d25675.jpg)


# REST API administrator

REST API administrator accounts are used for automated configuration, backup creation, and monitoring of the FortiGate. 

For more information about the REST API, see the Fortinet Development Network (FNDN). Note that an account is required to access the FNDN. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/d2f2a175d73e1e8b489bd8ef108b9dd9cfec1f1aa9a934030630bc6943660524.jpg)


Only an administrator with the super_admin profile can create a REST API administrator by using the GUI or CLI. 

# To create a REST API administrator in the GUI:

1. Go to System $>$ Administrators. 

2. Select Create New $>$ REST API Admin. 

3. Configure the administrator: 

Username 

The username of the administrator. 

Do not use the characters < > ( ) # " ' in the administrator username. Using these characters in an administrator username might have a cross site scripting (XSS) vulnerability. 

Administrator Profile 

Where permissions for the REST API administrator are defined. 

<table><tr><td></td><td>A REST API administrator should have the minimum permissions required to complete the request.</td></tr><tr><td>PKI Group</td><td>Certificate matching is supported as an extra layer of security. Both the client certificate and token must match to be granted access to the API.</td></tr><tr><td>CORS Allow Origin</td><td>Cross Origin Resource Sharing (CORS) allows third-party web apps to make API requests to the FortiGate using the token.</td></tr><tr><td>Trusted Hosts</td><td>The following can be used to restrict access to FortiGate API:
• Multiple trusted hosts/subnets can be configured
• IPv6 hosts are supported
• Allow all (0.0.0.0/0) is not allowed
You need your Source Address to create the trusted host.</td></tr></table>

# 4. Click OK.

An API token is generated. Make note of the token, as it is only shown once. 

# To create a REST API administrator in the CLI:

# 1. Create the REST API administrator:

```tcl
config system api-user  
edit "api-admin"  
set comments <string>  
set api-key ******  
set accprofile "API profile"  
set vdom "root"  
set peer-auth enable  
set peer-group <group>  
config trusthost  
edit 1  
set ipv4-trusthost <class_ip&net_netmask>  
next  
...  
end  
next 
```

# 2. Generate the API token:

```txt
execute api-user generate-key <API username> [expiry in minutes] 
```

Make note of the token, as it is only shown once. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/3e064d25ef4c1eca72af61b4282f1f8b13ba72a6b215a373c057ec9a81128f92.jpg)


It is highly recommended to apply the principle of least privilege to the REST API administrator account and avoid using the generic super_admin profile for permissions. The profiles admin_no_access or super_admin_readonly can be used for generic read-only access. However, consider defining a new administrator profile with the required permissions for the account. For example, you could use a specific API user to query the FortiGate for just their own status. In that case, the profile would be configured as read-only. 

# SSO administrators

SSO administrators are automatically created when the FortiGate acts as a SAML service provider (SP) with SAML Single Sign-On enabled in the Security Fabric settings. 

On the system login page, an administrator can log in with their username and password against the root FortiGate acting as the identity provider (IdP) in the Security Fabric. After the first successful log in, this user is added to the administrators table (System $>$ Administrators under Single Sign-On Administrator). The default profile selected is based on the SP settings (Default admin profile). See Configuring a downstream FortiGate as an SP on page 4126 for more information. 

SSO administrators can be manually configured in FortiOS. 

# To manually configure an SSO administrator in the GUI:

1. Go to System $>$ Administrators and click Create New $>$ SSO Admin. 

2. Enter the username. 

3. Select an administrator profile. 

4. Click OK. 

# To manually configure an SSO administrator in the CLI:

```txt
config system sso-admin  
edit <name>  
set accprofile <profile>  
set vdom <vdom>  
next  
end 
```

# FortiCloud SSO

FortiGate can be configured to allow administrators to log in using FortiCloud single sign-on. Both IAM and non-IAM users on the FortiCloud support portal are supported. Non-IAM users must be the FortiCloud account that the FortiGate is registered to. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/9f794c9bca61b9d932065c709cf9882fab8c85330728502265cef27cddb878b5.jpg)


It is recommended to only allow administrative access through a non-public facing interface. In addition, use the principle of least privileges when determining user permissions. If a public interface must be used, apply local-in policy to allow only trusted hosts. 

# To configure an IAM user in FortiCloud:

1. Log in to your FortiCloud account at support.fortinet.com. 

2. Select Services $>$ IAM. 

3. See the FortiCloud Identity & Access Management (IAM) guide for more information. 

# To manually enable FortiCloud single sign-on in the GUI:

1. Log in to the FortiGate and go to System $>$ Settings. 

2. In the Administration Settings section, enable Allow administrative login using FortiCloud SSO. 

3. Click Apply. 

# To manually enable FortiCloud single sign-on in the CLI:

```txt
config system global set admin-forticloud-sso-login {enable | disable} end 
```

# To log in to the FortiGate with the FortiCloud user:

1. Go to the FortiGate log in screen. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/ce449e30df2fe5b9da22bd24203ee1fc4d198fe8187b15f044b9f2c97607c7c2.jpg)


2. Click Sign in with FortiCloud. The FortiCloud log in page opens. 

3. Enter the FortiCloud account credentials and click Login. 

You are logged in to the FortiOS GUI. The SSO username is shown in the top right corner of the GUI. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/6ea560b917046e7a5e40089eb2a9a6fc304018f809466736bc1e1b0daefc7ec9.jpg)


# Allowing the FortiGate to override FortiCloud SSO administrator user permissions

The FortiGate can allow single sign-on (SSO) from FortiCloud and FortiCloud IAM users with administrator profiles inherited from FortiCloud or overridden locally by the FortiGate. Similarly, users accessing the FortiGate remotely from FortiGate Cloud can have their permissions inherited or overridden by the FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/a17af423266d28c72de8ce0d4114ac4db033f0c2a0ae00e92d82440dfca33295.jpg)


It is recommended to only allow administrative access through a non-public facing interface. In addition, use the principle of least privileges when determining user permissions. If a public interface must be used, apply local-in policy to allow only trusted hosts. 

# To enable FortiCloud SSO in the GUI:

1. Go to System $>$ Settings. 

2. In the Single Sign-On section, enable FortiCloud SSO. 

3. Set the default Administrator profile to assign: Inherit from FortiCloud, or Specify and select a profile from the dropdown. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/2213fbbfb52dd0e450d00a68e664e94fefd0f986b6ef175d53069647d401f155.jpg)


4. Click Apply. 

# To enable FortiCloud SSO in the CLI:

```txt
config system global set admin-forticloud-sso-login enable set admin-forticloud-sso-default-profile <profile> end 
```

The following administrator profiles are assigned based on the inherited or overwritten permissions: 

<table><tr><td>User type</td><td>Inherited from FortiCloud/FortiGate Cloud</td><td>Specify</td></tr><tr><td>FortiCloud</td><td>Uses the super_admin profile.</td><td>Local user profile</td></tr><tr><td>FortiCloud IAM</td><td>Is based on the IAM permission profile&#x27;s FortiOS SSO portal settings: 
• If Access is disabled = no access 
• If Access is enabled and the Access Type is set to SuperAdmin = super_admin profile 
• If Access is enabled and the Access Type is set to Read Only= super_admin_readonly profile</td><td>Local user profile</td></tr><tr><td>FortiGate Cloud subscription tier</td><td>Uses the super_admin profile.</td><td>Local user profile</td></tr><tr><td>FortiGate Cloud free tier</td><td>Has read-only access.</td><td>Cannot override</td></tr></table>

This topic includes four use case examples: 

l Example 1: specifying permissions for a FortiCloud SSO user 

l Example 2: inheriting FortiCloud permissions for a FortiCloud SSO user 

l Example 3: specifying a local user profile for a FortiCloud IAM user 

l Example 4: accessing a FortiGate remotely from FortiGate Cloud 

# Example 1: specifying permissions for a FortiCloud SSO user

In this example, a FortiCloud SSO user is configured to override permissions and use the prof_admin profile, which is a local read-only profile. 

# To configure the FortiCloud SSO user:

1. Go to System $>$ Settings. 

2. In the Single Sign-On section, enable FortiCloud SSO. 

3. Set Administrator profile to Specify, and select prof_admin. The FortiCloud SSO user will be created upon the first login. 

4. Get the user to log in to the FortiGate: 

a. On the FortiOS login screen, click Sign in with FortiCloud. The FortiCloud log in page opens. 

b. Click Email Login. 

c. Enter the FortiCloud account credentials and click Log In. 

The new SSO user is created. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/3d21fa1cb6aff4f1e340ff17f098f97badbaabfa30c6a71cbd98fdefd95b6ce8.jpg)


Since the profile has read-only access, the SSO user can only view items (such as interfaces) and cannot edit them. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/8617ca722d33cc4ce7f1d9138673d61eb7adff62e8dd28ee4cb186c7ee006bcb.jpg)


# Example 2: inheriting FortiCloud permissions for a FortiCloud SSO user

In this example, a local administrator changes the permissions of an existing FortiCloud SSO user (created in the previous example) to Inherit from FortiCloud, which means the super_admin profile will be used. 

# To configure the existing SSO user:

1. Go to System $>$ Administrators and edit the user in the FortiCloud SSO Administrator section (********@gmail.com). 

2. Set Administrator profile to Inherit from FortiCloud. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/e95b82f8af5c4506744867ce6030403882594aaee6e26dbe7fc431900d78ca76.jpg)


3. Click OK. 

4. Get the user to log in to the FortiGate. Since the profile changed to super_admin, they can modify items (such as interfaces). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/c54580fc5dbb0af50cac1ff2f28df88b30ea76e0eb4c5a62e0876f90b28ca53b.jpg)


# Example 3: specifying a local user profile for a FortiCloud IAM user

In this example, a FortiCloud IAM user is configured to have read-only SSO access based on the settings in the FortiOS SSO portal. Once the FortiCloud IAM user logs in, an administrator with super_admin access changes the permission of the IAM user to have super_admin access. 

This example assumes the FortiOS SSO portal has already been added to the IAM permission profile. See Creating a permission profile and Managing permission profiles in the Identity & Access Management (IAM) Guide for more information about configuring permission profiles in FortiCloud. 

# To configure the FortiCloud IAM user:

1. In FortiCloud, configure the permission profile: 

a. Go to Services > IAM, then click Permission Profiles. 

b. Select a profile and click Edit. 

c. In the FortiOS SSO portal, enable Access. Set the Access Type to Read Only. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/806b76daa10d2dbd4792134bacc9303c670c9c0d315a7094f6c3f750417ef6ca.jpg)


d. Click Update. 

2. Get the user to log in to the FortiGate: 

a. On the FortiOS login screen, click Sign in with FortiCloud. The FortiCloud log in page opens. 

b. Click IAM Login. 

c. Enter the IAM account credentials and click Log In. The new SSO user is created with a super_admin_readonly profile. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/0a668e8e369e9b33dcd1e2e60ee904e65067cb3d638ee5f5e0a21b299276706c.jpg)


3. Update the IAM user permission to have super_admin access: 

a. Log in to the FortiGate with a super_admin administrator account. 

b. Go to System $>$ Administrators and edit the IAM user (2022). 

c. Set Administrator profile to Specify and select super_admin. 

d. Click OK. 

4. Get the user to log in to the FortiGate again. Since the profile changed to super_admin, they can modify items. 

# Example 4: accessing a FortiGate remotely from FortiGate Cloud

In this example, a FortiGate Cloud user with a paid subscription accesses the FortiGate remotely from FortiGate Cloud. When the user logs in with SSO, the profile has super_admin access. After the FortiGate Cloud user logs in, an administrator with super_admin access changes the permission of the FortiGate Cloud user to have prof_admin (read-only) access. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/d5c27a666bc7f7349c25a67d67003f34e7b0061a17fa8918644a1bcd56d2ea01.jpg)


FortiGate Cloud must be accessed from a FortiGate Cloud 2.0 portal (also called FortiGate Cloud Premium) in order to have remote access using the FortiGate Cloud proxy. See Getting started with FortiGate Cloud 2.0 for more details. 

# To access a FortiGate remotely from FortiGate Cloud:

1. Log in to the FortiGate Cloud 2.0 portal. 

2. Go to Inventory $>$ Asset List. Select the desired FortiGate, then click Remote Access. 

FortiGate Cloud accesses the FortiGate using the FortiGate Cloud proxy and creates a super_admin user. The FortiOS interface is displayed in the current browser window. 

3. Log out of FortiGate Cloud. 

4. Update the FortiGate Cloud user permission to have prof_admin access: 

a. Log in to the FortiGate with a super_admin administrator account. 

b. Go to System $>$ Administrators and edit the user in the FortiGate Cloud SSO Administrator section (********@gmail.com). 

c. Set Administrator profile to Specify and select prof_admin. 

d. Click OK. 

5. Log in to the FortiGate Cloud 2.0 portal and access the FortiGate remotely again. Since the profile changed to prof_admin, they can only view items (such as interfaces). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/5741ba0410b3d3005e6f4d4f924922d4490c11bb903731ea2b9045a12e59bcc4.jpg)


# Password policy

Brute force password software can launch more than just dictionary attacks. It can discover common passwords where a letter is replaced by a number. For example, if p4ssw0rd is used as a password, it can be cracked. 

Using secure passwords is vital for preventing unauthorized access to your FortiGate. Starting in FortiOS 7.6.5, the password policy is enabled by default and enforced. Your password must meet the following requirements before you can log in to FortiOS: 

l 1 uppercase letter 

l 1 lowercase letter 

l 1 special character 

l 1 number (0-9) 

l A minimum length of 12 characters 

If your password meets the requirements, you can log in to FortiOS after upgrade. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/d951b3f1a66a437cc03f08c10ad5969dcf68e3895c9d388c52b3a3c70f1e21ae.jpg)


During upgrade to FortiOS 7.6.5 or later, any pre-shared secrets (psksecret) for VPN remote gateways are retained, even when they fail to meet the password policy length requirements. This allows FortiOS to retain the IPsec configuration during upgrade. 

If your password does not meet the requirements, you must change your password before you can log in to the GUI or CLI. 

When changing the password, consider the following to ensure better security: 

l Do not use passwords that are obvious, such as the company name, administrator names, or other obvious words or phrases. 

l Use numbers in place of letters, for example: passw0rd. 

l Administrator passwords can be up to 64 characters. 

l Include a mixture of numbers, symbols, and upper and lower case letters. 

l Use multiple words together, or possibly even a sentence, for example: correcthorsebatterystaple. 

l Use a password generator. 

l Change the password regularly and always make the new password unique and not a variation of the existing password. For example, do not change from password to password1. 

l Limit the number of passwords that can be reused. 

l Make note of the password and store it in a safe place away from the management computer, in case you forget it; or ensure at least two people know the password in the event one person becomes unavailable. Alternatively, have two different admin logins. 

FortiGate allows you to create a password policy for administrators and IPsec pre-shared keys. With this policy, you can enforce regular changes and specific criteria for a password policy. 

If you add a password policy or change the requirements on an existing policy, the next time that administrator logs in to the FortiGate, the administrator is prompted to update the password to meet the new requirements before proceeding to log in. 

For information about setting passwords, see Default administrator password on page 3513. 

Although not recommended, you can disable the password policy. 

# To disable the password policy in the GUI:

1. Go to System $>$ Settings. 

2. In the Security section, set Password scope to Off. 

3. Click Apply. 

# To disable a system password policy in the CLI:

```txt
config system password-policy set status disable end 
```

# To create or edit a system password policy the GUI:

1. Go to System $>$ Settings. 

2. In the Security section, configure the options: 

<table><tr><td>Password history threshold</td><td>Global maximum number of previous passwords saved for each local user and system administrator.</td></tr><tr><td>Password scope</td><td>Where the password policy applies:
• Off - Password policy is disabled.
• Admin - Password policy applies to administrators.
• IPsec - Password policy applies to IPsec pre-shared keys.
• Both - Password policy applies to both administrators and IPsec pre-shared keys.</td></tr><tr><td>Minimum length</td><td>The minimum length, between 12 and 128 characters.</td></tr><tr><td>Character requirements</td><td>Enable to specify character requirements for the password:
• Upper case - If the password must contain uppercase (A, B, C) characters.
• Lower case - If the password must contain lowercase (a, b, c) characters.
• Numbers (0 - 9) - If the password must contain numbers (1, 2, 3).
• Special - If the password must contain special or non-alphanumeric characters:!, @, #, $, %, ^, &amp;, *, (, and)</td></tr><tr><td>Allow password reuse</td><td>Applies only to administrators. Available when Password scope set to Admin or Both.
Disable for unlimited password reuse.
Enable to specify the number of passwords that can be reused.
Choose from:
• No limit - Allow unlimited password reuse.
• Specify - Specify how many times a password can be reused.
Must be lower than the Password history threshold.
Password history is visible in the backup configuration.</td></tr><tr><td>Password expiration</td><td>Enable to specify the duration of the password before a new one must be entered.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/c00bd1c9f12d3b78a2f3c7d0a80e03e99e15b723ecf5dbbca1827fc2a33e7a15.jpg)


# 3. Click Apply.

# To create or edit a system password policy the CLI:

The password policy applies to all administrator accounts when enabled, including the built-in admin account named admin. If an existing system administrator account fails to comply with the enabled password policy, the administrator is forced to change passwords on next login. 

1. Configure a global history password limit. 

In this example, the global policy is to save three passwords for each local user and system administrator. 

```txt
config system global set user-history-password-threshold 3 end 
```

2. Configure a password policy for system administrators: 

a. Enable the password policy. 

```txt
config system password-policy set status enable end 
```

b. Enable password expiration: 

```txt
config system password-policy set expire-status enable end 
```

c. Set the number of days after which passwords expire, the password criteria, and password reuse limit. 

In this example, the reuse-password-limit is set to 1, which means one of the globally-set three saved passwords can be reused. 

```css
config system password-policy set apply-to {admin-password | ipsec-preshared-key} 
```

```txt
set minimum-length <12-128>  
set min-lower-case-letter <0-128>  
set min-upper-case-letter <0-128>  
set min-non-alphanumeric <0-128>  
set min-number <0-128>  
set expire-day 90  
set reuse-password enable  
set reuse-password-limit 1  
end 
```

# To create a password policy for a local user in the CLI:

Multiple password policies can be created and applied to different local user accounts. 

1. Configure a global password history limit. 

In this example, the global policy is to save three passwords for each local user and system administrator. 

```txt
config system global set user-history-password-threshold 3 end 
```

2. Configure a password policy for local users: 

a. Before you can configure the password limit, enable expire-status and reuse-password. 

```txt
config user password-policy  
edit 1  
set expire-status enable  
set reuse-password enable  
next  
end 
```

b. Specify the maximum number of times a user can reuse a password. 

In this example, the reuse-password-limit is set to 1, which means one of the globally-set three saved passwords can be reused. 

```txt
config user password-policy edit 1 set reuse-password-limit 1 next end 
```

3. Assign the password policy to a local user. 

In this example, password policy 1 is assigned to local user local2. 

```txt
config user local
edit "local2"
set type password
setpasswd-policy "1"
setpasswd*****
next
end 
```

4. Add the local user to a firewall policy, an Agentless VPN policy, or to FortiGate user groups used in policies. 

Before the password for the local user expires, the FortiOS GUI provides the option to change the password during login or skip the password change. 

If the password for the local user has expired, the FortiOS GUI provides the option to change the password during login. When the local user enters a password that adheres to the policy, the login continues. If the new password has been used too many times before, a warning message is displayed. 

# Public key SSH access

Public-private key pairs can be used to authenticate administrators connecting to the CLI using an SSH client. These keys can be RSA, ECDSA, or EdDSA. 

Weigh the pros and cons of using key-pair authentication, versus passwords, when considering their use: 

<table><tr><td></td><td>Key-pair</td><td>Password</td></tr><tr><td rowspan="4">Pros</td><td>More secure (higher complexity)</td><td>Easy to remember</td></tr><tr><td>Restricts logon to hosts that have the private key</td><td>Easy to update</td></tr><tr><td>Never sent to the FortiGate</td><td>Can log in from any system</td></tr><tr><td>Can add a password in addition to the key</td><td></td></tr><tr><td rowspan="4">Cons</td><td>More complex to implement</td><td>Might be guessable or brute forced</td></tr><tr><td>The private key is only as secure as the system storing it</td><td>Could be reused and compromised on another system</td></tr><tr><td>More complicated to train users and administrators to use keys</td><td>Might be stored in plain text on an authenticating device (This does not apply to FortiGates)</td></tr><tr><td></td><td>Can be phished or observed if written down</td></tr></table>

Key-pair authentication is often implemented when connecting to the FortiGate without any human interaction, such as when using a script. The script can leverage existing mechanisms to secure private keys, instead of trying to develop a way to securely store a username and password. 

# Generating the key pair

Key pairs can be generated and added in multiple different ways. This example shows generating a key pair using PuTTY Key Generator and adding the private key to the endpoint using PuTTY Pageant. 

# To create the key pair using PuTTY:

1. Download and install PuTTY. 

2. Run PuTTYgen.exe. 

3. Set Type of key to generate to RSA, ECDSA, or EdDSA. 

4. Click Generate, then move the mouse cursor around in the blank space to generate randomness while the keys are generated. 

5. Save both the public and private keys. Optionally, a key passphrase can be entered to protect the private key. This passphrase will be requested during login. 

# To add the public key to the FortiGate:

1. Ensure that you have configured an appropriate admin account profile for this new user, that only has the permissions that this admin will use to satisfy the rule of least privileges. 

2. Delete the Key comment, then copy the public key from the PuTTY Key Generator. 

Conversely, you can also open the saved public key in Notepad, remove the line breaks from the key, then remove extraneous lines: 

```txt
---- BEGIN SSH2 PUBLIC KEY ---- Comment:"rsa-key-2022XXXX" 
```

```pem
--- END SSH2 PUBLIC KEY --- 
```

3. Add the key to the FortiGate: 

```txt
config system admin  
edit <admin>  
    set vdom <vdom>  
    set accprofile <profile>  
    set ssh-public-key1 "<key_type>" <key_value>"  
    set password <password>  
    next  
end 
```

Where <key_value> is the copied key, and <key_type> depends on the type of key that was generated: 

```txt
RSA ssh-rsa  
ECDSA ecDSA-sha2-nistp256  
ecDSA-sha2-nistp384  
ecDSA-sha2-nistp521  
EdDSA ssh-ed25519 
```

# To add the private key to the endpoint:

1. Open PuTTY Pageant. 

2. Click Add Key or Add Key (encrypted) and select the previously saved private key. 

3. Click Close. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/e21887fe19bbaab0a0421d5b061e8d2953cc2f4b6947ffe1a1d32842ccd53dbc.jpg)


When creating the user, several requirements must be met: 

l When multi-vdom mode is enabled, a VDOM must be specified. 

l An admin account profile must be selected. Use the rule of least privileges. 

l A password must be set for backup. Since the objective is to login with a private key, you may want to assign a long random string as the password. 

l The administrator must enter its own password to verify its credentials. 

You can now log in to the FortiGate on an SSH connection without using a password. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/319d04b733373682edd89e1bddf1baad24d6dbf13c83a7e9499e25a9dc717aa1.jpg)


If using PuTTY, the username can be entered under Connection $>$ Data in the Auto-login username field. The key can be applied under Connection $>$ SSH > Auth $>$ Credentials. 

If a key passphrase was specified during key creation, then the SSH session will require the user to enter the passphrase during login: 

```txt
Using username "ssh-user".   
Authentication with public key "rsa-key-20251215"   
Passphrase for key "rsa-key-20251215": <enter the passphrase here>   
FGDocs \$ 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/43eb8c6474fee7ddd16f466d27935803c8af9d6fb0fec7ce9d6dab60ce895c72.jpg)


The generated keys can also be used in a certificate to authenticate with the FortiGate. 

See Administrative access using certificates on page 3885 for information about generating and using certificates for administrative authentication. 

# Separating the SSHD host key from the administration server certificate

Separating the SSHD host key from the administration server certificate addresses the issue where the administration server key tends to overwrite one of the key files, which can lead to complications. This resolves the problem where the SSH module regenerates the host key files after a factory reset. This action previously prompted a warning message when an older SSH client attempted to log in to the FortiGate using SSH. 

```txt
config system global
    set ssh-hostkey-override {enable | disable}
    set ssh-hostkey-password <password>
    set ssh-hostkey <encrypted_private_key>
end 
```

The ssh-hostkey-algo option under config system global supports ECDSA 384 and ECDSA 256, allowing the SSHD to accommodate the most commonly used host key algorithms. 

# To configure SSH host key override in SSHD:

1. Using the ssh-keygen tool, generate the host key (ecdsa-sha2-nistp384 is used in this example). 

2. Configure the SSH host key override settings: 

```txt
config system global set ssh-hostkey-override enable set ssh-hostkey-algo ecDSA-sha2-nistp384 set ssh-hostkey-password \*\*\*\*\*\*\*\* set ssh-hostkey <encrypted_private_key> end 
```

3. On a PC, attempt to log in to the FortiGate with the defined ecdsa-sha2-nistp384 algorithm: 

```txt
root@PC05:~# ssh admin@172.16.200.1  
The authenticity of host '172.16.200.1 (172.16.200.1)' can't be established.  
ECDSA key fingerprint is SHA256:mcrMXSjtn/YjY3zQgZpxk77ezxPVGGGOL/GUOG80ijs.  
Are you sure you want to continue connecting (yes/no)? yes  
Warning: Permanently added '172.16.200.1' (ECDSA) to the list of known hosts. 
```

4. Verify the server host key algorithms: 

```txt
root@PC05:~# nmap -sV --script ssh2-enum-algos 172.16.200.1  
Starting Nmap 7.01 (https://nmap.org) at 2023-11-07 15:47 PST  
Nmap scan report for FGT_A (172.16.200.1)  
Host is up (0.00013s latency).  
Not shown: 995 filtered ports  
PORT STATE SERVICE VERSION  
22/tcp open ssh (protocol 2.0)  
| ssh2-enum-algos:  
| kex_algorithms: (8)  
| diffie-hellman-group14-sha256  
| diffie-hellman-group16-sha512  
| diffie-hellman-group18-sha512  
| diffie-hellman-group-exchange-sha256  
| curve25519-sha256@libssh.org  
| ecdh-sha2-nistp256  
| ecdh-sha2-nistp384  
| ecdh-sha2-nistp521  
| server_host_key_algorithms: (1)  
| ecDSA-sha2-nistp384  
| encryption_algorithms: (3) 
```

# Restricting SSH and Telnet jump host capabilities

Jump hosts are used to access devices in separate security zones, such as the internet and an internal network. Administrator access profiles can be configured to prevent administrators from using the FortiGate as a jump host for SSH and Telnet connections. 

To configure permission to execute SSH or Telnet commands in an access profile: 

```txt
config system accprofile edit <name> set system-execute-ssh {enable | disable} set system-execute-telnet {enable | disable} next end 
```

# To block SSH and Telnet connections for an administrator:

1. Disable permission to execute SSH or Telnet commands in an administrator access profile: 

```txt
config system accprofile edit "test_accprofile" set system-execute-ssh disable set system-execute-telnet disable next end 
```

2. Configure an administrator in the profile: 

```txt
config system admin  
edit "admin1"  
set accprofile "test_accprofile"  
set vdom "root"  
set password ***  
next  
end 
```

3. Log in as the new administrator, and attempt to connect to another host using SSH or Telnet: 

```txt
execute ssh root@172.16.200.55  
You are not entitled to run the command.  
Command fail. Return code -37 
```

```txt
execute ssh6 root@2000:172:16:200::55  
You are not entitled to run the command.  
Command fail. Return code -37 
```

```txt
execute telnet 172.16.200.55  
You are not entitled to run the command.  
Command fail. Return code -37 
```

# Restricting local administrator logins through the console

FortiOS can now restrict local administrator logins using the console when FortiGate can reach the remote authentication server. This enhancement provides more control over local administrator logins to improve system security. 

```txt
config system global set admin-restrict-local {all | non-console-only | disable} end 
```

# Command

# Description

```txt
admin-restrict-local {all |
non console-only |
disable} 
```

Restrict local administrator logins when the remote authentication server is reachable. 

l all: Enable local administrator authentication restriction, including the console. 

l non-console-only: Enable local administrator authentication restriction, excluding the console. 

l disable: Disable local administrator authentication restriction. 

# Example 1

In this example, the local administrator restriction is set to non-console-only. As a result, local administrators cannot use non-console methods, such as SSH, to log in to FortiGate when the remote authentication server is reachable. However, local administrators can use the console to log in to FortiGate. 

# To exclude the console from local administrator login restrictions:

1. In FortiOS, set the administrator restriction to non-console-only: 

```txt
config system global set admin-restrict-local non-conSOLE-only end 
```

2. Using SSH and the local administrator account, log in to FortiOS. 

Login is denied: 

```txt
ssh admin@<ip address>  
admin@<ip address>'s password:  
Permission denied, please try again. 
```

The login failure is captured in the logs: 

```txt
1: date=2024-04-01 time=15:42:08 eventtime=1712011328452918375 tz=-0700" logid="0100032002"
type="event" subtype="system" level="alert" vd="root" logdesc="Admin login failed" sn="0"
user="admin" ui="ssh(172.16.200.100)" method="ssh" srcip=172.16.200.100 dstip=172.16.200.1
action="login" status="failed" reason="none" msg="Administrator admin login failed from ssh (172.16.200.100)" 
```

3. Using the FortiGate console and the local administrator account, log in to FortiOS. 

Login is allowed: 

```txt
FGT login: admin  
Password:  
Welcome! 
```

The successful login is captured in the logs: 

```txt
1: date=2024-04-01 time=15:43:36 eventtime=1712011415358013250 tz=-0700" logid="0100032001"
type="event" subtype="system" level="information" vd="root" logdesc="Admin login successful"
sn="1712011415" user="admin" ui="console" method="console" srcip=0.0.0.0 dstip=0.0.0.0
action="login" status="success" reason="none" profile="super_admin" msg="Administrator admin
logged in successfully from console" 
```

# Example 2

In this example, the local administrator restriction is set to all. As a result, local administrators cannot use any method to log in to FortiGate when the remote authentication server is reachable. 

# To restrict all local administrator logins:

1. In FortiOS, set the local administrator restriction to all: 

```txt
config system global set admin-restrict-local all end 
```

2. Using SSH and the local administrator account, log in to FortiOS. 

Login is denied and the failure is captured in the logs. 

3. Using the FortiGate console and the local administrator account, log in to FortiOS. 

Login is denied, and the failure is captured in the logs: 

```txt
2: date=2024-04-01 time=16:26:56 eventtime=1712014017124846849 tz=-0700" logid="0100032002"
type="event" subtype="system" level="alert" vd="root" logdesc="Admin login failed" sn="0"
user="admin" ui="console" method="console" srcip=0.0.0.0 dstip=0.0.0.0 action="login"
status="failed" reason="none" msg="Administrator admin login failed from console" 
```

# Remote administrators with TACACS+ VSA attributes

Vendor-Specific Attributes (VSAs) can be used with TACACS+ authentication and authorization in wildcard system administrator access to FortiGates from browsers and SSH. The memberof VSA can be used in remote TACACS+ user group for group matching. The vdom VSA returned from TACACS+ can be used to overwrite the VDOM in the system admin settings. The admin_prof VSA returned from TACACS+ can be used to overwrite the accprofile in the system admin settings. 

# Example

In this example, a FortiGate is configured with multiple VDOMs, and the root acts as the management VDOM. Administrators attempt to log in with SSH or HTTPS through each VDOM. 

Using the VSA values for the vdom and admin_prof attributes returned from the TACACS+ server, the FortiGate can allow access only to the VDOMs returned with the permissions from the corresponding 

administrator profile. If no VSA values are returned from TACACS+ , then the FortiGate uses the default values under the config system admin settings. 

The TACACS+ server settings are configured as follows: 

user $=$ admin-all-vdom { default service $=$ permit member $=$ sys_admin_all_vdom }   
}   
user $=$ admin-vdom1 { default service $=$ permit member $=$ sys_admin_vdom1   
}   
group $=$ sys_admin_all_vdom { default service $=$ permit service $=$ fortigate { memberof $=$ group3 admin PROF $=$ admin_all_vdom }   
}   
group $=$ sys_admin_vdom1 { default service $=$ permit service $=$ fortigate { memberof $=$ group3 admin PROF $=$ admin_vdom1 vdom $=$ vdom1 }   
} 

For multiple VDOMs, each VDOM must be specified in a separate field. For example, for access to vdom1 and vdom2: 

$\begin{array}{rl}\mathsf{vdom} & = \mathsf{vdom1}\\ \mathsf{vdom} & = \mathsf{vdom2} \end{array}$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/e2beb3deabda2727ec0f54d0ab1716022ee2c7b4a116b7591958cb7f010c1a81.jpg)


Some TACACS+ servers, such as Linux TACACS $^ +$ servers, may only return the last VDOM specified. 

The authentication process is as follows: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/26be4a1c7c4a408ac90976c083a9b6ab91be9575d638423899097dea849b0d3d.jpg)


# Authentication for admin-all-vdom:

1. The administrator attempts to log in to the FortiGate over the remote TACACS+ user group, remotetacacs. 

2. The FortiGate sends an authorization request to the TACACS+ server. 

3. TACACS+ authenticates the admin-all-vdom user. The user matches the sys_admin_all_vdom TACA $\mathsf { C S + }$ group. TACACS+ returns following VSA values: 

l memberof $=$ group3 

l admin_prof $=$ admin_all_vdom 

4. The FortiGate authenticates and authorizes the user based on the returned memberof group. The admin_ prof value overwrites the accprofile setting configured under system admin. Since no other VDOM VSA is returned, the FortiGate matches the user to the default VDOM configured under system admin, which is admin_no_access. 

# Authentication for admin-vdom1:

1. The administrator attempts to log in to the FortiGate over the remote TACACS+ user group, remotetacacs. 

2. vdom1 forwards the request to the management VDOM, which is the root. 

3. The FortiGate sends an authorization request to the TACACS+ server through the management VDOM. 

4. TACACS+ authenticates the admin-vdom1 user. The user matches the sys_admin_vdom1 TACACS+ group. TACACS+ returns following VSA values: 

l memberof $=$ group3 

l admin_prof $=$ admin_vdom1 

l vdom $=$ vdom1 

5. The FortiGate authenticates and authorizes the user based on the returned memberof group. The other VSA values overwrite the accprofile and VDOM settings configured under system admin. The user is only allowed to access vdom1 with the administrative permissions allowed for admin_vdom1. 

# To configure the FortiGate:

1. Create two system administrator profiles. 

a. Configure admin_vdom1 who has read-write access to vdom1 (except for firewall policies) and is redistricted from using diagnose commands in the CLI: 

```tcl
config system accprofile  
edit "admin_vdom1"  
set secfabgrp read-write  
set ftviewgrp read-write  
set authgrp read-write  
set fwgrp custom  
set cli-diagnose disable  
config fwgrp-permission  
set policy read  
set address read  
set service read  
set schedule read  
set others read 
```

```txt
end next end 
```

b. Configure admin_all_vdom who has read-write access to all VDOMs, but not with super_admin permissions: 

```txt
config system accprofile  
edit "admin_all_vdom"  
set secfabgrp read-write  
set ftviewgrp read-write  
set authgrp read-write  
set sysgrp read  
set netgrp read-write  
set loggrp read-write  
set fwgrp read-write  
set vpngrp read  
set utmgrp read  
set wanoptgrp read  
set wifi read  
next  
end 
```

2. Configure the TACACS+ server: 

```txt
config user tacacs+ edit "tac1" set server "10.1.100.34" set key xxxxxxxxxxxxx set authorization enable next end 
```

3. Configure the remote TACACS+ group with group matching: 

```txt
config user group edit "remote-tacacs" set member "tac1" config match edit 1 set server-name "tac1" set group-name "group3" next end next end 
```

4. Configure the wildcard administrative user assigned to the remote TACACS+ group: 

```txt
config system admin  
edit "remote-admin"  
set remote-auth enable 
```

```txt
set accprofile "admin_no_access"  
set vdom "root" "vdom1"  
set wildcard enable  
set remote-group "remote-tacacs"  
set accprofile-override enable  
set vdom-override enable  
next  
end 
```

# To verify the configuration:

1. Log in as admin-vdom1 using a browser and SSH. The following behavior is expected: 

l The user can only access vdom1 (returned by TACACS+ in the vdom VSA). 

l The user can view firewall policies, but they cannot not create new policies. 

l The user cannot run diagnose debug application commands in the PuTTY SSH session. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/9876c7d003dc909a338dd3987f41374751069ab031012710da5725b2fbb2cc17.jpg)


2. Log in as admin_all_vdom using a browser and SSH. The following behavior is expected: 

l The user has no VSA VDOM configured on the TACACS+ server, so the default setting in the system admin configuration should apply. The user can access the root and vdom1 VDOMs. 

l The user has no access to system global in the CLI, and the prompt symbol is a $\$ 1$ instead of a #. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/eb774612073aa48887d61db3c3857ab72d941570a700fb49329acf60d68be62d.jpg)


# Administrator profiles

Administrator profiles define what the administrator can do when logged into the FortiGate. When you set up an administrator account, you also assign an administrator profile which dictates what the administrator sees. Depending on the nature of the administrator’s work, access level or seniority, you can allow them to view and configure as much or as little as is required. Access to CLI diagnose commands can also be disabled for global and VDOM level administrators. 

By default, the FortiGate has an admin administrator account that uses the super_admin profile. 

# super_admin profile

This profile has access to all components of FortiOS, including the ability to add and remove other system administrators. For certain administrative functions, such as backing up and restoring the configuration, super_admin access is required. To ensure that there is always a method to administer the FortiGate, the super_admin profile cannot be deleted or modified. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/d9fe5eb72aa98c819ee407da0ceece69a1e79d3788ec322b66573b33e6bdbe7a.jpg)


Lower level administrator profiles cannot backup or restore the FortiOS configuration. 

The super_admin profile is used by the default admin account. It is recommended that you add a password and rename this account once you have set up your FortiGate. In order to rename the default account, a second admin account is required. 

# Creating customized profiles

# To create a profile in the GUI:

1. Go to System $>$ Admin Profiles and click Create New. 

2. Configure the following settings: 

l Name 

l Access permissions 

l Usage of CLI commands 

l Override idle timeout 

3. Click OK. 

# To create a profile in the CLI:

```twig
config system accprofile edit <name> set secfabgrp {none | read | read-write} set ftviewgrp {none | read | read-write} 
```

```tcl
set authgrp {none | read | read-write}  
set sysgrp {none | read | read-write | custom}  
set netgrp {none | read | read-write | custom}  
set loggrp {none | read | read-write | custom}  
set fwgrp {none | read | read-write | custom}  
set vpngrp {none | read | read-write}  
set utmgrp {none | read | read-write | custom}  
set wanoptgrp {none | read | read-write}  
set wifi {none | read | read-write}  
set adminttimeout-override {enable | disable}  
set cli-diagnose {enable | disable}  
set cli-get {enable | disable}  
set cli-show {enable | disable}  
set cli-exec {enable | disable}  
set cli-config {enable | disable}  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/c6a583b233db11aeab93fb11280ae027f2ae9f1ee0a01d38916a3a459ab33f17.jpg)


The CLI profile configuration includes additional options to allow usage of the get, show, execute, and config CLI commands. 

Many diagnostic commands have privileged access. As a result, using them could unintentionally grant unexpected access or cause serious problems, so understanding the risks involved is crucial. 

# Controlling CLI system permissions

Administrator profiles can control administrator access to CLI commands based on role, access level, or seniority. 

# To configure CLI command access in administrative profiles:

```tcl
config system accprofile  
edit <name>  
    set cli-diagnose {enable | disable}  
    set cli-get {enable | disable}  
    set cli-show {enable | disable}  
    set cli-exec {enable | disable}  
    set cli-config {enable | disable}  
    next  
end 
```

This command allows the administrator to configure the administrator profiles by enabling specific CLI commands as needed. The default setting for all the CLI command options is disable. 

# Displaying execute commands for custom system permissions

A custom access profile can have customized system permissions. In this example, a profile is created for maintenance read access, and the profile is applied to a new system administrator account. Once the administrator logs in, they can view the available execute commands by entering execute ? in the CLI. 

# To create the profile:

1. Configure the access profile: 

```txt
config system accprofile edit "mnt test" set sysgrp custom config sysgrp-permission set mnt read end next end 
```

2. Configure the system administrator account: 

```txt
config system admin  
edit "mnt"  
set accprofile "mnt test"  
set vdom "root"  
set password ***  
next  
end 
```

# To display the list of the execute commands:

```txt
$ execute ?
backup
fctems
ping
ping-options
ping6
ping6-options
ssh-options
ssh6-options
telnet-options
traceroute
traceroute-options
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8
tracer8 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/de9e318c710b1c0c1e49bb5344a86c1aa96e7904020ca8e4cfb1f00614ff4d1f.jpg)


The output will vary based on the FortiGate model. A FortiGate VM is used in this example. For more information about using the CLI, see CLI basics on page 73. 

# Editing profiles

# To edit a profile in the GUI:

1. Go to System $>$ Admin Profiles. 

2. Select the profile to be edited and click Edit. 

3. Make the required changes. 

4. Click OK to save any changes. 

# To edit a profile in the CLI:

```txt
config system accprofile edit "sample" set secfabgrp read next end 
```

# Deleting profiles

# To delete a profile in the GUI:

1. Go to System $>$ Admin Profiles. 

2. Select the profile to be deleted and click Delete. 

3. Click OK. 

# To delete a profile in the CLI:

```txt
config system accprofile delete "sample" end 
```

# Firmware & Registration

The Firmware & Registration page allows administrators to manage the firmware running on all supported devices, including FortiGate, FortiAP, FortiSwitch, and FortiExtender devices. You can upgrade individual devices or all devices. Supports Security Fabric and non-Security Fabric devices. 

From the Firmware & Registration page, administrators can also authorize, deauthorize, and register devices. 

The Firmware & Registration page displays a summary of devices that includes: 

l Total number of devices and how many devices of each type 

l Upgrade status of all devices 

l Device name 

l Device status 

l Registration status 

l Firmware version and maturity level 

l Upgrade status 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/250b871bcd3b5c02ba03e59d66dc6d54d6fb3f94c1c6d690e1d2685121fa194a.jpg)


If the Firmware & General Updates (FMWR) license is invalid or the FortiGate appliance has reached End of Support (EOS), the FortiGate will enforce an automatic update to the latest patch of the current minor version. A valid FMWR license is required to update to the next minor or major version; without it, the FortiGate cannot be upgraded to these versions. See Automatic firmware upgrades for FortiGate appliances with invalid support contracts or that have reached EOES on page 3480. 

From the Firmware & Registration page, you can: 

<table><tr><td>Upgrade all</td><td>Click Upgrade all and choose whether to upgrade all devices, extension devices, FortiAPs, FortiSwitches, or FortiExtenders. Available for Security Fabric and non-Security Fabric devices.See Upgrading all devices on page 3469.</td></tr><tr><td>Upgrade</td><td>Select one or more FortiGate, FortiAP, FortiSwitch, or FortiExtender devices to display and click the Upgrade button. Available for Security Fabric and non-Security Fabric devices.See Upgrading individual devices on page 3466.</td></tr><tr><td>Register</td><td>Select one or more devices to display and click the Register button. Use to register selected devices to FortiCare. See Registering devices on page 3473.The FortiGate, and then its service contract, must be registered to have full access to Fortinet Customer Service and Support, and FortiGuard services. The FortiGate can be registered in either the FortiGate GUI or the FortiCloud support portal. The service contract can be registered from the FortiCloud support portal.See also Registering FortiGate on page 35.</td></tr><tr><td>Authorization</td><td>Select one or more devices to display and click the Authorization or Deauthorize buttons. Use to authorize, deauthorize, or reject selected devices.See Authorizing devices on page 3490.</td></tr><tr><td>Reports</td><td>After a successful upgrade, view the firmware upgrade report. It compares statistics and configurations before and after a firewall upgrade.See Viewing firmware upgrade reports on page 3486.</td></tr></table>

Before upgrading FortiGate firmware, it is recommended to learn about firmware updates, firmware maturity levels, Special Technical Support (STS) firmware, and selected availability (SA) versions. See About firmware installations on page 3459 and Firmware labels on page 3460. 

This section also includes the following topics: 

l Enabling automatic firmware upgrades on page 3474 

l Firmware upgrade notifications on page 3492 

l Downloading a firmware image on page 3493 

l Testing a firmware version on page 3493 

l Installing firmware from system reboot on page 3495 

l Restoring from a USB drive on page 3497 

l Using controlled upgrades on page 3498 

l Downgrading individual device firmware on page 3499 

l Downloading the EOS support package for supported Fabric devices on page 3501 

l How the FortiGate firmware license works on page 3505 

l Enhanced firmware upgrade management for extension devices on page 3508 

# About firmware installations

Fortinet periodically releases new FortiGate firmware to include new features and resolve important issues. After successful registration of your FortiGate unit, firmware updates are available from FortiGuard and from the Fortinet Customer Service & Support website. See Registering FortiGate on page 35 for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/7c7726eac78f80721d116c4531f01a8323978edbe8218a906e5aff0f1bf46c35.jpg)


If the Firmware & General Updates (FMWR) license is invalid or the FortiGate appliance has reached End of Support (EOS), the FortiGate will enforce an automatic update to the latest patch of the current minor version. A valid FMWR license is required to update to the next minor or major version; without it, the FortiGate cannot be upgraded to these versions. See Automatic firmware upgrades for FortiGate appliances with invalid support contracts or that have reached EOES on page 3480. 

Installing a new firmware image replaces the current antivirus and attack definitions, along with the definitions included with the firmware release that is being installing. After you install new firmware, make sure that the antivirus and attack definitions are up to date. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/129e4ab348fc52c3698fc4b8717b2ec0d61cab22e42fd1b688117727c30a1772.jpg)


It is recommended to back up your configuration before making any firmware changes. You will be prompted to back up your configuration as part of the upgrade process. See also Configuration backups and reset on page 3952. 

Before you install any new firmware, follow the below steps: 

1. Understand the maturity level of the current and target firmware releases to help you determine whether to upgrade. See Firmware maturity levels on page 3460. See also Selected availability (SA) versions on page 3465. 

2. Review the Release Notes for a new firmware release. 

3. Review the Supported Upgrade Paths. 

4. Download a copy of the currently installed firmware, in case you need to revert to it. See Downloading a firmware image on page 3493 and Downgrading individual device firmware on page 3499 for details. 

5. Have a plan in place in case there is a critical failure, such as the FortiGate not coming back online after the update. 

This could include having console access to the device (Connecting to the CLI on page 70), ensuring that your TFTP server is working (Installing firmware from system reboot on page 3495), and preparing a USB drive (Restoring from a USB drive on page 3497). 

6. Back up the current configuration, including local certificates. The upgrade process prompts you to back up the current configuration. See also Configuration backups and reset on page 3952 for details. 

7. Test the new firmware until you are satisfied that it applies to your configuration. See Testing a firmware version on page 3493 and Using controlled upgrades on page 3498 for details. 

Installing new firmware without reviewing release notes or testing the firmware may result in changes to settings and unexpected issues. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/335091886bb78bfd672253660fbdf94a71c877114ffda1cf93c365473f8d974c.jpg)


Only FortiGate admin users and administrators whose access profiles contain system read and write privileges can change the FortiGate firmware. 

# Firmware labels

Fortinet uses the following labels to communicate important information about the version of FortiOS firmware running on FortiGate: 

<table><tr><td>Maturity level</td><td>Identifies whether the firmware includes new, major features in addition to bug fixes and vulnerability patches. See Firmware maturity levels on page 3460.</td></tr><tr><td>Special Technical Support</td><td>Identifies a non-GA build of firmware issued by Fortinet support. See Special Technical Support firmware on page 3463.</td></tr><tr><td>Selected Availability</td><td>Identifies a special build of firmware issued by Fortinet to use for a long time. See Selected availability (SA) versions on page 3465.</td></tr></table>

# Firmware maturity levels

Starting with FortiOS 7.2.0, released FortiOS firmware images use tags to indicate the following maturity levels: 

l The Feature tag indicates that the firmware release includes new features. It can also include bug fixes and vulnerability patches where applicable. 

l The Mature tag indicates that the firmware release includes no new, major features. Mature firmware will contain bug fixes and vulnerability patches where applicable. 

Administrators can use the tags to identify the maturity level of the current firmware in the GUI or CLI. 

Administrators can view the maturity level of each firmware image that is available for upgrade on the Firmware & Registration page. When upgrading from mature firmware to feature firmware, a warning message is displayed. 

# To view maturity levels for firmware in the GUI:

1. Go to Dashboard $>$ Status. The Firmware field in the System Information widget displays the version with build number and either (Mature) or (Feature). 

The following is an example of firmware with the (Mature) tag: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/cb6a3bd02cd47e41414944146af4eb1358c1117392f06840c2db9cfa6b828163.jpg)


The following is an example of firmware with the (Feature) tag: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/094e29fd54392227abe9bb6cdc3a9c722e80def256605e8befb316ab35cec271.jpg)


2. Go to System $>$ Firmware & Registration. The Firmware Version column displays the version with build number and either (Mature) or (Feature). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/64570cd853373aef62d028d08fdc510b8af97067d845baad5a9decb23e692134.jpg)


3. Select a device and click Upgrade. The FortiGate Upgrade pane is displayed. 

l Click the Latest tab to view the latest available firmware version with its maturity level. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/83c53eb6c37b7c6c33e4ebc7f8840b4f5a74da4ef5c3c98654bf76592798ca96.jpg)


l Click the All Upgrades tab to view all available firmware versions and their maturity levels. 

A gray box around the version number and the label Feature identifies feature firmware version. A green box around the version with the label Mature identifies a mature firmware version. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/be0078a67a8d6d290a23a6f7fa8b09466f68578b67e04820f222332cc5fd79fa.jpg)


4. Select a version and click Confirm and Backup Config. 

When the firmware version is a feature release, a warning is displayed; click Confirm Switch to Feature Maturity. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/f463233dc0e9ebedd2c3f326fe4b58fe42a9692300211f3e9e6cd4cfee5a6c47.jpg)


# To view maturity levels for firmware in the CLI:

In this example, the Version field includes .F to indicate that the maturity level is feature: 

```txt
get system status  
Version: FortiWiFi-81F-2R-POE v7.2.4, build1396, 230131 (GA.F)  
... 
```

In this example, the Version field includes .M to indicate that the maturity level is mature: 

```txt
get system status Version: FortiWiFi-81F-2R-POE v7.0.10, build0450, 230221 (GA.M) 
```

# Special Technical Support firmware

Special Technical Support firmware was formerly known as Top3 builds. When Special Technical Support (STS) firmware is running on FortiGate instead of General Availability (GA) firmware, it is labeled as STS in the FortiOS GUI and CLI, and warning messages about the risks are displayed. STS builds are signed by Fortinet. 

This example shows how to use the FortiOS GUI and CLI to identify when FortiGate is running an STS build of firmware. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/2eab31a825c0a6897c5851d3f3d079e90d53ae01c3cb28370c75bb9cf62b8e13.jpg)


The STS firmware warning message does not apply to FIPS-CC certified builds. FIPS-CC certified builds (non-GA) are categorized as STS builds, which means that the warning message might be displayed upon login even though, unlike STS builds, FIPS-CC certified builds are available to all customers and the warning does not apply. 

See also BIOS-level signature and file integrity checking on page 3908. 

# To view an STS build in the GUI:

1. Log in to FortiOS. A warning message is displayed. 

Special Technical Support (STS)firmware installed 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/0f0e63d62d6bafa0ec635b28d4b0d2b7511d7283e381b822537f2c9d22a7a877.jpg)


use caution when running STS firmware in production and consult withauthorized Fortinet support personnelregardingconfiguration 

I Understand The Risk 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/a8137831fbe2f6a5b9dfb758a71b67c9b538fc5c3b22d88462e4b9b34636cb55.jpg)


2. Click I Understand The Risk to acknowledge the warning and complete the login process. 

3. View the STS build label and warnings: 

l Go to Dashboard $>$ Status $>$ System Information widget to view the red (STS) label in the Firmware field, for example, 7.4.1 build4291 (STS). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/581ac03dd1230dff616a46c94d5b2d482798c64de7b2cde5037afd57ed9361ef.jpg)


l Hover over the FortiGate name on the left corner of the banner to display a tooltip. The Version fields displays (STS), for example, 7.4.1 build4295 (STS). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/2dbc6e734b66a156bf262be445b6da54639e2c4d9f3f6074dd53c7c4dcae3036.jpg)


l Click admin on the top-right of the banner to display a menu. The (STS) label appears at the end of the version, for example, 7.4.1 build4295 (STS). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/2ddb284cf0c9ff2c8b561d11784e7cf146bc0f470356809c10f753805a620272.jpg)


l Hover over the exclamation mark beside STS on the top-right of the banner. A Special Technical Support (STS) firmware installed warning is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/480226d83032a5047d1355344d5c3bc65860ba6c38ccc8acb588ea0c84720331.jpg)


# To view an STS build in the CLI:

1. Log in to the CLI. The console prints the following warning message: 

```txt
Login: admin  
Password  
**********WARNING: This is a Special Technical Support (STS) firmware.**********  
STS firmware is issued by Fortinet to select customers in order to provide features and fixes that are not yet generally available. Plesae use caution when running STS firmware in 
```

production and consult with authorized Fortinet support personnel regarding configuration changes, fabric integration, and firmware upgrades. 

Welcome! 

2. Get the system status. 

In this example, the STS build is identified by (STS) and a certified firmware signature. 

```txt
get system status   
Version: FortiGate-201F v7.4.1,build4295,230817 (STS)   
Security Level: 2   
Firmware Signature: certified   
... 
```

# Selected availability (SA) versions

A selected availability (SA) version and label identifies special builds that are provided to customers to use for a long time. The SA version uses an odd number as the minor version and a four digit number for the patch version. The SA version and label are visible in the GUI and CLI. 

SA builds are dual-signed by the Fortinet CA and a third-party CA. 

In the following example, special build 0107 is based on FortiOS 7.4.0 build 8016 and is labeled v7.5.0107 build8016 (SA). 

# To view the SA version and label in the GUI:

1. Go to Dashboard $>$ Status $>$ System Information. The Firmware option displays the SA version and label of v7.5.0107 build8016 (SA). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/0ecaf4f214f0bf419afad87ba2ba888957129556dc3d073746200473f8142e33.jpg)


2. On the top-right of the banner, click <administrator name>, such as admin. The SA version and label is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/e1a0d34f96b6f3e86613ec2aec87be5f9bcd9299cb101a84dc6a6d84d55f1af1.jpg)


3. On the top-left corner of the banner, click the FortiGate name. A tooltip displays the SA version and label. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/50c80c5992b0e79f1f1a8959d2e0927393ffc50b297948fa565cf9042d9b67a6.jpg)


# To view the SA version and label in the CLI:

```txt
get system status   
Version: FortiGate-2600F v7.4.0, build8016, 230711 (SA)   
SA Version: v7.5.0107, build8016   
Security Level: 0   
Firmware Signature: certified   
... 
```

The SA Version is displayed as v7.5.0107, build8016. 

# Upgrading individual devices

On the System $>$ Firmware & Registration page, select one or more supported devices to display the Upgrade button. Supported devices include FortiGate, FortiAP, FortiExtender, or FortiSwitch. Click the Upgrade button to open the FortiGate Upgrade wizard and complete the following steps: 

l Choose Upgrade Type 

l Select Firmware 

l Choose Schedule 

l Review 

# To upgrade individual device firmware in the GUI:

1. Log in to the FortiGate GUI as an administrative user. 

2. Go to System $>$ Firmware & Registration. 

3. Select one or more devices, and click Upgrade to open the FortiGate Upgrade wizard. 

The following devices and scenarios are supported: 

l Select one or more FortiGate devices. 

l Select one or more FortiAP devices. 

l Select one or more FortiExtender devices. 

l Select one or more FortiSwitch devices. 

l Select a mix of FortiAP, FortiExtender, and/or FortiSwitch devices. 

When upgrading non-FortiGate devices, the wizard opens at the Select Firmware step. 

4. If the Choose Upgrade Type step is displayed, select FortiGate only then click Next. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/afae8fa0851908f4a0d8cc881ae0e8fa89816270aea966854d5615f18c418255.jpg)


# 5. For the Select Firmware step:

a. Select firmware from one of the following tabs: 

<table><tr><td>Recommended</td><td>Displays the recommended firmware from FortiGuard. 
When FortiGate is running the latest firmware from FortiGuard, the following message is displayed: The firmware is up to date.</td></tr><tr><td>All Upgrades</td><td>Displays all available firmware from FortiGuard. 
When FortiGate is running the latest firmware from FortiGuard, the following message is displayed: No upgrades available.</td></tr><tr><td>All Downgrades</td><td>Displays all available firmware downgrades from FortiGuard. 
Downgrading the firmware is not recommended. See Downgrading individual device firmware on page 3499.</td></tr><tr><td>File Upload</td><td>Upload a firmware file that you previously downloaded from the Fortinet Customer Service &amp; Support website. 
See Downloading a firmware image on page 3493.</td></tr></table>

b. If the selected firmware version spans multiple builds in the upgrade path, choose one of the following options: 

<table><tr><td>Follow upgrade path</td><td>Automatically upgrade FortiGate to each firmware in the upgrade path before upgrading to the selected version. Recommended. FortiGate automatically completes the upgrades, including any required reboots, by downloading the chosen firmware directly from FortiGuard.</td></tr><tr><td>Directly update to v&lt;version and build number&gt;</td><td>Bypass the upgrade path to immediately upgrade FortiGate to the selected firmware. A warning message is displayed: Upgrading to FortiOS v&lt;version and build number&gt; directly may result in the loss of configuration.</td></tr></table>

Information about the selected firmware is displayed for you to consider. For example, when upgrading from mature firmware to feature firmware, a warning message appears about the 

maturity level of the selected firmware for the upgrade. See Firmware maturity levels on page 3460 for more information. 

c. Click Next. 

6. For the Choose Schedule step: 

a. Choose a schedule: 

<table><tr><td>Immediate</td><td>Select to start the upgrade immediately after completing the FortiGate Upgrade wizard.</td></tr><tr><td>Specify</td><td>Select to schedule a date and time to start the upgrade after completing the FortiGate Upgrade wizard.</td></tr><tr><td></td><td>Scheduling an upgrade using a manually uploaded file is only available for FortiGate devices that have physical disk storage.
· If the FortiGate has a disk, File Upload upgrades can be scheduled for it and its extension units both in the GUI and using the Security Fabric.
· If the FortiGate does not have a disk, File Upload upgrades cannot be scheduled for it or its extension units.</td></tr></table>

b. Click Next to proceed to the Review step. 

7. For the Review step, review the upgrade plan, and click Confirm and Backup Config to proceed. The Confirm dialog box is displayed. 

8. Click Yes to start the upgrade. The Important dialog box is displayed. 

9. Read the information and click Close. 

10. Use the Firmware Upgrade tray to monitor upgrade progress. 

The FortiGate unit backs up the current configuration to the management computer, uploads the firmware image file, upgrades to the new firmware version, and restarts. This process takes a few minutes. 

# To upgrade individual device firmware in the CLI:

1. Make sure that the TFTP server is running. 

2. Copy the new firmware image file to the root directory of the TFTP server. 

3. Log in to the CLI. 

4. Ping the TFTP server to ensure that the FortiGate can connect to it: 

# execute ping <tftp_ipv4> 

5. Enter the following command to copy the firmware image from the TFTP server to the FortiGate unit: 

# execute restore image tftp <filename> <tftp_ipv4> 

The FortiGate unit responds with the message: 

This operation will replace the current firmware version! Do you want to continue? (y/n) 

6. Type y. The FortiGate unit uploads the firmware image file, verifies the signature of the firmware image, and determines the firmware maturity level. 

When you are upgrading to a feature firmware image, you are asked to confirm whether to continue with the upgrade. 

When you proceed with the upgrade, the upgrade image is installed and FortiGate restarts. This process takes a few minutes. 

```txt
Please wait...   
Connect to tftp server 172.16.200.55 ...   
Get image from tftp server OK.   
Verifying the signature of the firmware image..   
Warning: Upgrading to an image with Feature maturity notation. Image file uploaded is marked as a Feature image, are you sure you want to upgrade? Do you want to continue? (y/n)y Please confirm again. Are you sure you want to upgrade using uploaded file? Do you want to continue? (y/n)y Checking new firmware integrity ... pass Please wait for system to restart. Firmware upgrade in progress ...   
Done.   
The system is going down NOW !! 
```

7. Reconnect to the CLI. 

8. Update the antivirus and attack definitions: 

```txt
execute update-now 
```

# Upgrading all devices

On the System $>$ Firmware & Registration page, use the Upgrade all button to upgrade firmware on all supported devices. Supported devices include FortiGate, FortiAP, FortiExtender, and FortiSwitch, and the option is available for Security Fabric and non-Security Fabric devices. 

Click the Upgrade all button and choose what device types to upgrade. The FortiGate Upgrade wizard opens to help you complete the following steps: 

l Choose Upgrade Type 

l Select Firmware 

l Choose Schedule 

l Review 

During a full Fabric upgrade, FortiGate upgrades devices by groups in the following order: 

1. PoE PD (Power over Ethernet Powered Devices) 

2. PoE PSE (Power Source Equipment) and non-PoE devices 

3. FortiGate itself 

Group 2 (PoE PSE and non-POE devices) waits until group 1 (PoE PD) finishes upgrading to new firmware before starting its upgrade. 

Once all upgrades are complete, and the FortiGate is back up, it verifies that all devices are using the new firmware version before labeling the upgrade as done. 

# To upgrade all device firmware in the GUI:

1. Log in to the FortiGate GUI as an administrative user. 

When you are upgrading the Security Fabric, you must log in to the root FortiGate. 

2. Go to System $>$ Firmware & Registration, click Upgrade all, and select one of the following options: 

<table><tr><td>Upgrade all &gt; Devices</td><td>Upgrades all devices, including FortiGate, FortiAP, FortiSwitch, and FortiExtender devices.</td></tr><tr><td>Upgrade all &gt; Extension devices</td><td>Upgrades all FortiAP, FortiSwitch, and FortiExtender devices.</td></tr><tr><td>Upgrade all &gt; FortiAPs</td><td>Upgrades all FortiAP devices.</td></tr><tr><td>Upgrade all &gt; FortiExtenders</td><td>Upgrades all FortiExtender devices.</td></tr><tr><td>Upgrade all &gt; FortiSwitches</td><td>Upgrades all FortiSwitch devices.</td></tr></table>

The FortiGate Upgrade wizard opens to the Choose Upgrade Type step. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/89dce380f2e65bbcf692b4ab14922bf044e7e5649cefc0d7e8be02a3aa729480.jpg)


3. On the Choose Upgrade Type step, select Full Fabric upgrade, and click Next to proceed to the Select Firmware step. 

4. For the Select Firmware step: 

a. Select firmware from one of the following tabs: 

<table><tr><td>Recommended</td><td>Displays the recommended firmware from FortiGuard.
When the devices are running the latest firmware from FortiGuard, the following message is displayed: The firmware is up to date.</td></tr><tr><td>All Upgrades</td><td>Displays all available firmware from FortiGuard.
When the devices are running the latest firmware from FortiGuard, the following message is displayed: No upgrades available.</td></tr><tr><td>All Downgrades</td><td>Displays all available firmware downgrades from FortiGuard.
Downgrading the firmware is not recommended. See Downgrading individual device firmware on page 3499.</td></tr><tr><td></td><td>On managed FortiAP, FortiExtender, and FortiSwitch devices, the upgrade adheres to the respective compatibility matrix information maintained on the FortiGuard Distribution Network (FDN).</td></tr></table>

b. If the selected firmware version spans multiple builds in the upgrade path, choose one of the following options: 

<table><tr><td>Follow upgrade path</td><td>Automatically upgrade to each firmware in the upgrade path before upgrading to the selected version. Recommended.
FortiGate automatically completes the upgrades, including any required reboots, by downloading the chosen firmware directly from FortiGuard.</td></tr><tr><td>Directly update to v&lt;version and build number&gt;</td><td>Bypass the upgrade path to immediately upgrade FortiGate to the selected firmware. A warning message is displayed: Upgrading to v&lt;version and build number&gt; directly may result in the loss of configuration.</td></tr></table>

Information about the selected firmware is displayed for you to consider. For example, when upgrading from mature firmware to feature firmware, a warning message appears about the maturity level of the selected firmware for the upgrade. See Firmware maturity levels on page 3460 for more information. 

c. Click Next to proceed to the Choose Schedule step. 

5. For the Choose Schedule step: 

# a. Choose a schedule:

<table><tr><td>Immediate</td><td>Select to start the upgrade immediately after completing the FortiGate Upgrade wizard.</td></tr><tr><td>Specify</td><td>Select to schedule a date and time to start the upgrade after completing the FortiGate Upgrade wizard.</td></tr><tr><td></td><td>The configuration is backed up when the upgrade is scheduled, not when the upgrade occurs.
If configuration changes are made after the upgrade is scheduled but before the upgrade occurs, those changes will not be saved in the configuration backup.</td></tr><tr><td></td><td>Scheduling an upgrade using a manually uploaded file is only available for FortiGate devices that have physical disk storage.
• If the FortiGate has a disk, File Upload upgrades can be scheduled for it and its extension units both in the GUI and using the Security Fabric.
• If the FortiGate does not have a disk, File Upload upgrades cannot be scheduled for it or its extension units.</td></tr></table>

b. Click Next to proceed to the Review step. 

6. For the Review step, review the upgrade plan, and click Confirm and Backup Config to proceed. The Confirm dialog box is displayed. 

7. Click Yes to start the upgrade. The Important dialog box is displayed. 

8. Read the information and click Close. 

9. Use the Firmware Upgrade tray to monitor upgrade progress. 

The FortiGate unit backs up the current configuration to the management computer, uploads the firmware image file, upgrades to the new firmware version, and restarts. This process takes a few minutes. 

# To upgrade all device firmware in the CLI:

The following options are available in execute federated-upgrade <option>: 

<table><tr><td>Option</td><td>Description</td></tr><tr><td>cancel</td><td>Cancel the currently configured upgrade.</td></tr><tr><td>initialize</td><td>Set up a federated upgrade.</td></tr><tr><td>status</td><td>Show the current status of a federated upgrade.</td></tr><tr><td>restart</td><td>Restart the currently configured federated upgrade.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/26f3c6b9978a35c0f73fafccd68260a6f1cfec2a57cf960fe0b4d9846cbc226b.jpg)


The config system federated-upgrade command is read-only. Attempting to configure federated upgrade using the config command will show the following error message: 

Federated upgrade cannot be configured directly. 

Please use 'execute federated-upgrade ...' to configure. 

# Registering devices

All Fortinet devices (FortiGates, FortiAPs, and FortiSwitches) that are in the same Security Fabric can be registered to the same FortiCare account at the same time, as opposed to having to register each device individually. 

# To register devices from the Firmware & Registration page:

1. On the Fabric root FortiGate, go to System $>$ Firmware & Registration. The Registration Status column shows whether or not a device has been registered to FortiCare. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/dfa38cd9fa7b8cda944cd0dc9b27428dd8848165d0c97e75ebe25eabc8e0cea7.jpg)


2. Click Register All. 

3. Fill in the Device registration pane, adding all of the unregistered devices in the Devices field. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/f48531831bec5b6b5e8b0991049b4b02db76a37071631b91e096d90511ffe207.jpg)


If the root FortiGate device is already registered, the Email address will already be set. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/3625af29f43c82d074a406c1a9258619a181ff3d464c72dc14e7b862d443dff3.jpg)


4. Click Register. A registration request for all of the selected devices is sent to FortiCare and the Device registration summary table is shown. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/d5f05bed0ab198036aca997b017c9d17b31858ecc9fb925cd9b48bde040de284.jpg)


5. Click Close. The Firmware & Registration page shows the updated registration statuses. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/ab97fe2cd019cc08e4dce709c5b9ee366c3f46d8b713f482390c7784174c89a5.jpg)


# Enabling automatic firmware upgrades

Automatic firmware upgrades are enabled by default on all FortiGate models, including FortiGate VMs, for increased device security. The FortiGate automatically upgrades when a new FortiOS patch release is available. 

Automatic firmware upgrades can be configured from the FortiGate Setup wizard, the System $>$ Firmware & Registration pane, or in the CLI with the following commands: 

<table><tr><td colspan="2">config system fortiguard
set auto-firmware-upgrade {enable | disable}
set auto-firmware-upgrade-day {sunday monday tuesday wednesday thursday friday saturday}
set auto-firmware-upgrade-delay &lt;integer&gt;
set auto-firmware-upgrade-start-hour &lt;integer&gt;
set auto-firmware-upgrade-end-hour &lt;integer&gt;</td></tr><tr><td colspan="2">end</td></tr><tr><td>auto-firmware-upgrade
{enable | disable}</td><td>Enable/disable automatic patch-level firmware upgrades from FortiGuard.</td></tr><tr><td>auto-firmware-upgrade-day
{sunday monday tuesday wednesday thursday friday saturday}</td><td>Enter the allowed day or days of the week to start the automatic patch-level firmware upgrade from FortiGuard.</td></tr><tr><td>auto-firmware-upgrade-delay &lt;integer&gt;</td><td>Enter the number of days to wait before automatically installing the automatic patch-level firmware upgrade from FortiGuard (default = 3).</td></tr><tr><td>auto-firmware-upgrade-start-hour &lt;integer&gt;</td><td>Set the start time of the designated time window for the automatic patch-level firmware upgrade from FortiGuard (in hours, 0 - 23, default = 2).
The actual upgrade time is randomly selected in the time window. See Reviewing upgrade status on page 3476 for more information on confirming the scheduled upgrade time.</td></tr><tr><td>auto-firmware-upgrade-end-hour &lt;integer&gt;</td><td>Set the end time of the designated time window for the automatic patch-level firmware upgrade from FortiGuard (in hours, 0 - 23, default = 4).
When this value it is smaller than the start time, it will be treated as the same time in the next day.
The actual upgrade time is randomly selected in the time window. See Reviewing upgrade status on page 3476 for more information on confirming the scheduled upgrade time.</td></tr><tr><td colspan="2">The auto-firmware-upgrade-delay and auto-firmware-upgrade-day commands are mutually exclusive. The auto-firmware-upgrade-delay command overrides the auto-firmware-upgrade-day command. Disable auto-firmware-upgrade-delay by setting it to zero if you would rather use the auto-firmware-upgrade-day command to select a day of the week for automatic installation, regardless of when the patch release is detected.</td></tr></table>

When enabled, FortiGates use the FortiGuard upgrade path to check FortiGuard for firmware updates within the same minor release. Checks are performed within a specified time period. When a new patch release is available, a firmware upgrade is scheduled. 

After the patch release is successfully installed, an email is sent to the FortiCloud account that the FortiGate is registered to. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/486be4a138a382bce684341538eab226ed455cf7c83f9fed22455809a94bb647.jpg)


l Automatic firmware upgrades cannot be enabled for FortiGates that are part of a Security Fabric, managed by FortiManager, or serving as a secondary unit in a high availability (HA) pair. However, HA groups will still receive automatic firmware upgrades through the primary FortiGate. In such cases, the enforced upgrade proceeds as intended on the primary unit, while the secondary FortiGate receives the upgrade through a cluster upgrade initiated by the primary, since automatic upgrades are disabled on secondary units. 

l Automatic upgrades will only upgrade to a newer patch within that minor version. For example, a FortiOS version 7.2.x image will only auto-upgrade to another 7.2.x image. It will not upgrade to a 7.4.x image. 

For information on special considerations when upgrading with an invalid FMWR license or a FortiGate at End of Support, see Automatic firmware upgrades for FortiGate appliances with invalid support contracts or that have reached EOES on page 3480. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/5b9231788c37c1c1d49db9fe7261f7959627b44db531336fe614d5c4d39607a3.jpg)


For FortiGates managed by FortiGate Cloud, automatic firmware patch may be enabled depending on the FortiGate Cloud version and portal in use. See the Administration Guide for the applicable FortiGate Cloud version and portal: 

l Standard Portal Administration Guide 

l 25.1.a Portal (Beta) Administration Guide 

l Premium Portal Administration Guide 

# Reviewing upgrade status

The following commands can be used to review the status of the automatic upgrade. 

The diagnose test application forticldd 13 command lists when the most recent firmware image upgrade check occurred as well as when the next check is scheduled. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/9d3cdb91ae62882322f173c239f3d8d4861065395d97e019a683889eb0946636.jpg)


If the FortiGate is part of a Fabric or managed by FortiManager, the Automatic image upgrade option will be set to disabled. 

# diagnose test application forticldd 13 

Automatic image upgrade: disabled. 

If a newer, valid firmware patch is detected, the show sys federated-upgrade command will list when the firmware upgrade will occur. The firmware upgrade schedule will depend on the configured automatic upgrade settings. If the settings are changed before the upgrade occurs, the image installation will be rescheduled to respect the new requirements. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/fb2711dda845ce4b0f9547240d354b7a85c6d1b6d633211ac72cccbeb0ef9cec.jpg)


The show sys federated-upgrade command also lists previous firmware upgrades. 

The following debug commands are available for troubleshooting: 

```shell
# diagnose debug en
# diagnose debug application forticldd -1
# diagnose debug application sfupgraded -1 
```

# Example

The following example demonstrates setting automatic firmware upgrades after a delay of three days. 

# To configure automatic firmware upgrades in the GUI:

1. Log in to the FortiGate GUI and click Begin. 

# FortiGate Setup

A Perform the following steps to complete the setup of this FortiGate. 

· Migrate Config with FortiConverter 

· Automatic Patch Upgrades 

· Dashboard Setup 

Begin 

2. Select Enable automatic patch upgrades for v7.4 (default setting). 

3. Edit the upgrade and installation settings as needed (Upgrade schedule, Delay by number of days, Install during specified time), then click Save and continue. 

# Setup Progress

Migrate Config with FortiConverter 

〉Automatic Patch Upgrades 

Dashboard Setup 

# Automatic Patch Upgrades for v7.4

$\circledcirc$ Enable automatic patch upgrades for v7.4 

If any are available,automatically download and install them.The device will reboot during the 

$\bigcirc$ Disable automatic patch upgrades 

Do not automatically download or install patch upgrades. 

Upgrade schedule 

Delay by number of days 

Install during specified time 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/7fc89e052455b3f4bb3199c1bfb85ab42f3e9faf3d63259f5057dbb742cd4796.jpg)


01:00 AM 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/fb6c065cedd6b920b4cd2d0b2b1be1b5c95f9e69de495a72366334a75e21defd.jpg)


Previous 

Save and continue 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/d458fd7eb2183001a6b0b3af5b3103168f10ea8d719ed407a60942fae3181d18.jpg)


If Disable automatic patch upgrades is selected, this can be changed later from the System $>$ Firmware & Registration page by clicking the Disable automatic patch upgrades notification. 

4. The Enable Automatic Patch Upgrades dialog opens. Select I acknowledge and click OK to proceed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/a9a5d31813fbe721e9eb5b573482b6d188334dcdb40111acaadef4dc12ea0dcc.jpg)


The FortiGate will be updated based on the configured schedule when a new patch is available. 

5. An email is sent to alert the administrator that the firmware upgrade schedule has changed. Sample email after configuring automatic firmware upgrades: 

```txt
From: DoNotReply@fortinet-notifications.com <DoNotReply@fortinet-notifications.com>   
Sent: Tuesday, July 25, 2023 11:08 AM   
To: \*\*\*\*\*\*\*\*@fortinet.com>   
Subject: Automatic firmware upgrade schedule changed   
date=2023-07-25 time=11:07:34 devid="FG81EPTK1900000" devname="FortiGate-81E-POE"   
eventtime=1690308454221334719 tz=-0700" logid="0100032263" type="event" subtype="system"   
level="notice" vd="root" logdesc="Automatic firmware upgrade schedule changed" user="system"   
msg="System patch-level auto-upgrade regular check enabled." 
```

6. Once a patch is detected, an email is sent to alert the administrator that a new image installation is scheduled. 

Sample email after a new image installation is scheduled: 

```txt
From: DoNotReply@fortinet-notifications.com <DoNotReply@fortinet-notifications.com>   
Sent: Friday, July 21, 2023 1:17 PM   
To: \*\*\*\*\*\*\*\* @fortinet.com>   
Subject: Automatic firmware upgrade schedule changed   
date=2023-07-21 time=13:16:50 devid="FG81EPTK19000000" devname="FortiGate-81E-POE"   
eventtime=1689970609076391174 tz=-0700" logid="0100032263" type="event" subtype="system"   
level="notice" vd="root" logdesc="Automatic firmware upgrade schedule changed" user="system"   
msg="System patch-level auto-upgrade new image installation scheduled between local time Sat Jul 22 13:03:56 2023 and local time Sat Jul 22 14:00:00 2023." 
```

7. After the image installation is completed, an email is sent to alert the administrator that the federated upgrade is complete. 

Sample email after the federated upgrade is complete: 

```txt
From: DoNotReply@fortinet-notifications.com <DoNotReply@fortinet-notifications.com>  
Sent: Friday, July 22, 2023 2:00 PM  
To: ***@fortinet.com>  
Subject: A federated upgrade was completed by the root FortiGate  
date=2023-07-22 time=14:00:09 devid="FG81EPTK1900000" devname="FortiGate-81E-POE"  
eventtime=1689973183346851869 tz=-0700" logid="0100022094" type="event" subtype="system" 
```

```html
level="information" vd="root" logdesc="A federated upgrade was completed by the root FortiGate" msg="Federated upgrade complete" version="7.4.2" 
```

# To configure automatic firmware upgrades in the CLI:

1. Configure the automatic firmware upgrade schedule: 

```txt
config system fortiguard set auto-firmware-upgrade enable set auto-firmware-upgrade-delay 3 set auto-firmware-upgrade-start-hour 2 set auto-firmware-upgrade-end-hour 4 end 
```

The FortiGate will perform a check between the start and end hours set for the firmware upgrade to review if there is an upgrade available. 

2. Review the firmware upgrade check schedule: 

```txt
diagnose test application forticldd 13   
Scheduled push image upgrade: no   
Scheduled Config Restore: no   
Scheduled Script Restore: no   
Automatic image upgrade: Enabled. Next upgrade check scheduled at (local time) Thu Mar 29 03:10:56 2023 
```

When an available patch upgrade is detected, the automatic firmware update will be scheduled based on the set upgrade delay. 

# Sample event log after a new patch upgrade is detected:

```txt
date=2023-03-29 time=03:10:56 eventtime=1679336380720695924 tz=-0700"  
logid="0100032263" type="event" subtype="system" level="notice" vd="vdom1"  
logdesc="Automatic firmware upgrade schedule changed" user="system"  
msg="System patch-level auto-upgrade new image installation scheduled between local time Sat Apr 01 03:10:56 2023 and local time Sat Apr 01 04:00:00 2023." 
```

3. Review the installation window of the new patch release: 

```txt
diagnose test application forticldd 13   
Scheduled push image upgrade: no   
Scheduled Config Restore: no   
Scheduled Script Restore: no   
Automatic image upgrade: Enabled. Next upgrade check scheduled at (local time) Mon Mar 30 03:10:56 2023 New image 7.4.1b2305(07004000FIMG0021204001) installation is scheduled to start at Sat Apr 01 03:10:56:21 2023 end by Sat Apr 01 04:00:00 2023 
```

Once the firmware patch is successfully installed, an event log is created to track the change and an email is sent to the FortiCloud account under which the FortiGate is registered. 

# Sample event log after successfully updating firmware:

```toml
date=2023-04-01 time=03:13:04 devid="FG3H1E5819904039" devname="D"
eventtime=1679590383750408029 tz=-0700"
logid="0100022094" type="event" subtype="system" level="information" vd="vdom1"
logdesc="A federated upgrade was completed by the root FortiGate"
msg="Federated upgrade complete" version="7.4.1" 
```

# Automatic firmware upgrades for FortiGate appliances with invalid support contracts or that have reached EOES

To enhance security and reduce vulnerabilities, FortiGates that are no longer under a valid Firmware & General Updates (FMWR) license or that have reached End of Engineering Support (EOES) will automatically upgrade to the latest patch within their current minor version. This proactive measure ensures that all devices remain protected with the most up-to-date security features. 

The FortiGate checks for a new patch upgrade on FortiGuard daily. If a new patch is discovered and the firmware license is invalid or the FortiGate has reached EOES, it will schedule an upgrade to the new firmware image. While this enforced compliance upgrade cannot be canceled, the installation schedule can be adjusted in this way: 

l Use the execute auto-upgrade delay-installation command to postpone the installation for a fixed 7-day period. This can be run an unlimited number of times. However, it cannot be run on the same day that the update is scheduled. 

The firmware will upgrade to the latest patch in its current minor version. For example, if the current version is FortiOS 7.4.8, the firmware will automatically upgrade to the latest 7.4.x version. It will not upgrade to another minor version, such as 7.6.x. If there are multiple steps on the upgrade path, it will follow the upgrade path to reach the final patch. 

The decision tree for whether to upgrade can be summarized by: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/0c3b153b1d70f1f0cb0defe1d1108d0aabe5e985d3aad13a539d543c17e1b6a4.jpg)


# Example

The following example demonstrates the process of an automatic firmware upgrade from 7.4.8 to 7.4.9 when the current license is found to be invalid. It would also apply if the firmware had passed its EOES date. 

At the time that this example was created, FortiOS 7.4.9 was the latest GA build for the 7.4 minor version. If a higher patch is available for this minor version, such as 7.4.10 or later, the firmware would be updated to that version instead. 

# To review the automatic firmware update:

1. The FortiGate will check the license status and for new firmware images daily: 

a. Review the configured firmware check schedule: 

```txt
show full system fortiguard set auto-firmware-upgrade-start-hour 1 set auto-firmware-upgrade-end-hour 4 
```

b. Determine when the next firmware check will occur: 

```txt
diagnose test application forticldd 13   
Scheduled push image upgrade: no   
Scheduled Config Restore: no   
Scheduled Script Restore: no   
Automatic image upgrade: Enabled. New image information may be fetched.. Next new image info fetch scheduled at (local time) Mon Oct 20 01:04:11 2025 New image installation may be cancelled by the user. Last new image info fetch executed at (local time) Sun Oct 19 01:34:44 2025 
```

2. The FortiGate determines that the license has expired and that a new firmware image is available for a later patch of the current minor version: 

a. Review the status of the firmware license: 

```txt
diagnose test update info ... System contracts: FMWR,Fri Jan 2 2009 
```

The license has expired. 

b. Review the current firmware image version: 

```txt
get system status | grep Version  
Version: FortiGate-40F v7.4.8, build2702, 250513 (GA.M) 
```

c. Check if there is a new firmware image available: 

```txt
diagnose fdsm image-list   
07004000FIMGXXXXXXX v7.4 MR4-GA-M P9 b2829 (upgrade) 
```

d. The FortiGate will determine if an automatic upgrade is needed. 

```markdown
# diagnose debug application forticldd -1
...
2025-10-21 08:37:20 [206] fmwr_contractexpired: Contract expired!
2025-10-21 08:37:20 [1705] auto_upg_img_check: News from FGT: FMWR contract expired? 1
2025-10-21 08:37:20 [1706] auto_upg_img_check: News: Should we force it? 1 
```

In this instance, 1 represents an affirmative to the posed questions, so the automatic firmware upgrade should occur due to the expired license. Once the upgrade has been scheduled, it cannot be canceled. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/d833b7855180503fd1a2ecc8b65f6ef34b3a7e0bc9dacc5ee3faaa4a29b0a2d9.jpg)


If you were reviewing the procedure for automatically upgrading the firmware when the FortiGate has reached EOES, the debug will display as follows: 

```markdown
# diagnose debug app forticloudd -1
...
[1704] auto_upg_img_check: News from FDS: EOL reached? 1
[1706] auto_upg_img_check: News: Should we force it? 1 
```

3. The FortiGate schedules the firmware upgrade based on the defined FortiGuard system configurations. 

```txt
diagnose test application forticldd 13   
Scheduled push image upgrade: no   
Scheduled Config Restore: no   
Scheduled Script Restore: no   
Automatic image upgrade: Enabled (Forced). New image information may be fetched. Next new image info fetch scheduled at (local time) Tue Oct 28 11:21:40 2025 New image installation will be forced. New image 7.4.9b2829(XXXXXXXXX) installation is scheduled to: start at Thu Oct 30 11:28:44 2025 end by Thu Oct 30 12:00:00 2025 Last new image info fetch executed at (local time) Mon Oct 27 11:45:18 2025 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/43a3750a4158f87db2a23bc636ad723ad6c771ea5f088d12b8dabb6c6daa93cf.jpg)


The schedule defined by the FortiGuard system configurations can be a day set numerically using auto-firmware-upgrade-day on any specific days for Monday to Sunday. Disable auto-firmware-upgrade-delay first by setting it to zero. See Enabling automatic firmware upgrades on page 3474 for more information. 

4. It is possible to postpone the firmware installation by one week using the following command: 

```txt
execute auto-upgrade delay-installation  
Postponing auto-upgrade image installation to a week later...  
Auto-upgrade image installation rescheduled to: start at local time Thu Nov 6 11:29:55 2025  
end by local time Thu Nov 6 12:00:00 2025 
```

5. Review the new installation time: 

```txt
diagnose test application forticldd 13  
Scheduled push image upgrade: no  
Scheduled Config Restore: no 
```

```txt
Scheduled Script Restore: no   
Automatic image upgrade: Enabled (Forced). New image information may be fetched. Next new image info fetch scheduled at (local time) Tue Oct 28 11:21:40 2025 New image installation will be forced. New image 7.4.9b2829(XXXXXXXXX) installation is scheduled to: start at Thu Nov 6 11:29:55 2025 end by Thu Nov 6 12:00:00 2025 Last new image info fetch executed at (local time) Mon Oct 27 11:45:18 2025 
```

6. An upgrade cannot be canceled. Attempting to cancel the scheduled upgrade results in an error: 

```txt
execute federated-upgrade cancel  
The existing upgrades cannot be cancelled.  
Command fail. Return code 1 
```

The upgrade cannot be canceled once it has been scheduled. 

7. During the scheduled upgrade window, the FortiGate will upgrade the firmware. The federated-upgrade configuration will update for the automatic firmware upgrade. 

```txt
config system federated-upgrade  
set status initialized  
set source forced-upgrade  
set upgrade-id 1  
set ha-reboot-controller "FGT40FXXXXXX"  
config node-list  
edit "FGT40FXXXXXX"  
set timing immediate  
set maximum-minutes 45  
set setup-time 07:14 2025/10/16 UTC  
set upgrade-path 7-4-7  
next  
end  
end 
```

8. Once an upgrade is scheduled, a log with logid 0100032263 is added to the Event logs: 

```txt
date=2026-02-12 time=10:46:34 devid="FGT40FTK19004135" devname="FGT"  
eventtime=1770921993402415340 tz=-0800" logid="0100032263" type="event" subtype="system"  
level="notice" vd="root" logdesc="Automatic firmware upgrade schedule changed" user="system"  
msg="System patch-level auto-upgrade new image installation (re)scheduled to between local time Sun Feb 15 15:05:48 2026 and local time Sun Feb 15 16:00:00 2026. This installation is forced and cannot be cancelled." 
```

# Special considerations

The status of the FortiGate may affect the automatic upgrade as follows: 

l If the FortiGate is a part of the Security Fabric, it will not automatically upgrade the firmware. Alternatively, if an upgrade is scheduled, the FortiGate will be unable to join a Security Fabric. 

l If the FortiGate is connected to a FortiManager, it will not automatically upgrade the firmware. Likewise, if an upgrade is scheduled, the FortiGate will still be able to connect with the FortiManager and the 

automatic firmware upgrade will be canceled. 

l If a FortiGate is part of an HA pair, the enforced, automatic firmware upgrade will proceed as intended for the primary FortiGate. The secondary FortiGate will not perform an enforced, automatic firmware upgrade on its own because the automatic upgrade is disabled on secondary; however, it will receive the upgrade through a cluster upgrade initiated by the primary FortiGate. 

l If an automatic firmware upgrade has been scheduled, it will block any new federated upgrades from occurring. 

# Upgrade prompt when a critical vulnerability is detected upon login

When FortiOS detects a critical vulnerability, an upgrade prompt is shown after logging into the FortiGate. A warning message is displayed in the GUI about the critical vulnerability and allows the administrator to either upgrade or skip it. This ensures that the administrator is aware of any potential security risks and can take immediate action to address them. 

Installed Firmware Contains a Critical Vulnerability 

administrative interface 

Immediately upgradingis recommended.An upgrade can be scheduled to be installed within1week.The devicewillreboot during the upgrade. 

To continue logging in without upgrading,please acknowledge and be willing toacceptheriskofdoing so. 

Upgrade 

Skip upgrade & Iunderstand the risk 

Clicking the hyperlinked vulnerability name opens the Security Fabric $>$ Security Rating page, which displays more information about the vulnerability. See PSIRT-related notifications on page 4143 for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/43190016a9a706d284907fed6e45ad6fa1f716678b0956252f1de3fb55922a9b.jpg)


Clicking the Upgrade button opens the System $>$ Firmware & Registration page where the administrator can upgrade the device. See Firmware & Registration on page 3457 for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/875448c83c7f81d31973d5af89924433fb79c4b4dc48d73e0a55f6e1daffaba0.jpg)


Clicking the Skip upgrade & I understand the risk button continues the log in process as usual. 

# Diagnostics

To view vulnerability results after performing security rating scan: 

```markdown
# diagnose reportrunner vuln-read  
Index: 0  
Name: FG-IR-23-001: FortiOS / FortiManager / FortiAnalyzer / FortiWeb / FortiProxy / FortiSwitchManager - Heap buffer underflow in administrative interface  
FortiGate Serial: FGVM02TM23000000 
```

# To clear the vulnerability result:

# diagnose report-runner vuln-clean  Deleted temporary critical vulnerability file 

# Viewing firmware upgrade reports

FortiOS now includes a firmware upgrade report that compares statistics and configurations before and after a firewall upgrade. Automatic generation of the report is enabled by default, and the report enhances the upgrade process by providing detailed assurance of successful upgrades. 

The config system global command includes a new option: 

```typescript
config system global set upgrade-report {enable | disable} end 
```

# Command

# Description

upgrade-report {enable | Enable/disable automatic generation of an upgrade report when disable} upgrading firmware (default $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ enable). 

The diagnose command includes new options: 

```txt
# diagnose sys upgrade-report
current Display the stats currently.
on-disk Display the stats saved on disk.
generate Generate upgrade report and replace the one on disk. 
```

# Command

# Description

```txt
diagnose sys upgrade-report current Display the current statistics.   
diagnose sys upgrade-report on-disk Display the upgrade report saved on disk.   
diagnose sys upgrade-report generate Generate an upgrade report and replace the report saved on disk. 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/a15d3cecad469d876008abd680203124bc4b7851e60d3511da8db26381596ee9.jpg)


For FortiGates without disks, the report is stored on flash memory. All FortiGate models are equipped with flash memory. 

# Example

The firmware upgrade report is available after a successful FortiOS upgrade. 

You can disable automatic generation of the firmware upgrade report in the CLI. 

# To view the firmware upgrade report in the GUI:

1. After a successful upgrade, log in to the GUI, and view the Firmware Upgrade monitor in the bottomright corner. The following buttons are available: 

l View reports <number> 

The <number> indicates how many FortiGates have an available firmware upgrade report. 

l View device list 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/bfa0c92820f6088390340558effdd55e84ddccad491d8343de07553b70089ec9.jpg)


2. Click the View reports <number> button or the document icon beside Done. A Firmware Upgrade Reports pane opens to show the list of FortiGates with an available firmware upgrade report: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/fbd7865e9c165182d69341bb73c9d0d908a9ef08f423daab77db31baebd0e109.jpg)


3. Double-click a FortiGate to display its firmware upgrade report. The firmware upgrade report contains the following tabs: Statistics and Configuration diff. 

l The Statistics tab displays general information at the top about Upgrade path, Upgrade time, and Initiated by. 

Below the general section are categories of information from before and after the upgrade. The categories of information depend on whether the FortiGate is part of a Security Fabric. 

In this example, the FortiGate is not part of a Security Fabric, and the following categories of information are displayed: FortiAPs, FortiSwitches, FortiExtenders, Endpoint Devices, Routing, Traffic, Connectivity, and Resources. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/ee574e2556b1fc87f9eeaf74e70394d3f90d23743e0e31c86fb614bbbeb81830.jpg)


l Click Refresh to retrieve the latest current statistics. 

l Click the Configuration diff tab to display a comparison of the current (green) and previous (red) configurations. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/2b994b18bac67b5a6e2b5275936e2e37fec224702d9063962901ae745f46bd7d.jpg)


4. In the Firmware Upgrade monitor, click View device list to display the Firmware & Registration pane. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/684f46046e0e72afa1b2e807b60af2ce1bf8d7f22e0742c3fe822ae25176de29.jpg)


# To display the firmware upgrade report in the CLI:

1. After a successful firmware upgrade, display the firmware upgrade report: 

```txt
diagnose sys upgrade-report on-disk 
```

# To regenerate the firmware upgrade report in the CLI:

1. Regenerate the firmware upgrade report: 

diagnose sys upgrade-report generate   
This act will delete the upgrade report on disk and create a new one.   
Do you want to continue? $(y / n)$ 

2. Display the firmware upgrade report: 

```txt
diagnose sys upgrade-report on-disk 
```

# To view current statistics in the CLI:

```txt
diagnose sys upgrade-report current  
IPv4 session count = 24  
IPv6 session count = 0  
SSLVPN tunnel count = 0  
IPSEC tunnel count = 6  
CPU usage = 0%  
Memory usage = 36%  
Total routes = 18  
Total OSPF routes = 0  
Total BGP routes = 5  
Total FortiGates = 1  
Online = 1 
```

Unauthorized $= 0$ Total FortiAPs $= 0$ Online $= 0$ Offline $= 0$ Unauthorized $= 0$ Rejected $= 0$ Total FortiSwitches $= 0$ Online $= 0$ Offline $= 0$ Unauthorized $= 0$ Rejected $= 0$ Total FortiExtenders $= 0$ Online $= 0$ Offline $= 0$ Unauthorized $= 0$ Rejected $= 0$ Total Endpoints $= 0$ Online $= 0$ Offline $= 0$ Quarantined $= 0$ 

# Authorizing devices

If there are any notifications in the top banner dropdown for unauthorized devices or devices that require authorization, clicking the notification redirects the user to the System $>$ Firmware & Registration page. In this example, two devices require authorization. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/deddb508b8cb13e25b9d979980b8eb4fc42e9c16c4dd04aeb3187451d292684b.jpg)


On the Firmware & Registration page, the unauthorized devices are grayed out, and their status is Unauthorized. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/86f250fe9e1b1a6c86046dc7bebb1e56f48fce9289afc12fbc60150b713481af.jpg)


# To authorize a Security Fabric device from the Firmware & Registration page:

1. Go to System $>$ Firmware & Registration, and select an unauthorized device. 

2. Click Authorization $>$ Authorize (below the donut charts), or right-click and select Authorization > Authorize. 

A notification appears when the device is authorized. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/6ae6d5f7669d20e0b6c672bc70348c5b93c047b5a1cf1ad212e56df5e2edc1b5.jpg)


3. Refresh the page. The device's status should now be Online. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/90c45868989de396545057fd858f98550597d79d8ae4a8e4badb5ce8abf671d9.jpg)


# To deauthorize a Security Fabric device from the Firmware & Registration page:

1. Go to the System $>$ Firmware & Registration page, and select a device. 

2. Click Deauthorize. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/a4ce2bd663e440e9aea4e034ffce1eba1d7f1d8a50214b2e467803578761c3b2.jpg)


3. Refresh the page to see that the device has been deauthorized. 

# Firmware upgrade notifications

FortiGates with a firmware upgrade license that are connected to FortiGuard display upgrade notifications in the setup window, banner, and FortiGuard menu. The firmware notifications are enabled by default. 

# To configure firmware notifications in the CLI:

```txt
config system global set gui-firmware-upgrade-warning{enable|disable} end 
```

# To use the firmware upgrade notifications in the GUI:

1. When you log in to FortiGate, the FortiGate Setup window includes an Upgrade firmware step. Click Begin. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/8b830b5db2d37fe5374291d9d382edc8a937c8ec4755d1ee23d81cce26c72496.jpg)


2. Follow the steps in the Setup Progress, then click Review Firmware Upgrade. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/cb7fe13485756ca495bcd500d43d43019b19c9616a7c577ddc4d98cce8a00ba8.jpg)


The System $>$ Firmware & Registration page opens. 

3. Notifications appear below the Notification icon in the banner, and beside Firmware & Registration in the tree menu. 

# Downloading a firmware image

Firmware images for all FortiGate units are available on the Fortinet Customer Service & Support website. 

# To download firmware:

1. Log into the support site with your user name and password. 

2. Go to Support $>$ Firmware Download. 

A list of Release Notes is shown. If you have not already done so, download and review the Release Notes for the firmware version that you are upgrading your FortiGate unit to. 

3. Select the Download tab. 

4. Navigate to the folder for the firmware version that you are upgrading to. 

5. Find your device model on the list. FortiWiFi devices have file names that start with FWF. 

6. Click HTTPS in the far right column to download the firmware image to your computer. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/d8b3f699a5118620a76c53729111012939e4da39fdd0ccd8cb47b59154bc7495.jpg)


Firmware can also be downloaded using FTP, but as FTP is not an encrypted file transferring protocol, HTTPS downloading is recommended. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/fc849f1d19803218de28db61509ebf347b21fb2005c50c153b9fcc213f58032a.jpg)


Security levels are pre-configured on the BIOS. See BIOS-level signature and file integrity checking on page 3908 and Real-time file system integrity checking on page 3912 for more information. 

# Testing a firmware version

The integrity of firmware images downloaded from Fortinet's support portal can be verified using a file checksum. A file checksum that does not match the expected value indicates a corrupt file. The corruption could be caused by errors in transfer or by file modification. A list of expected checksum values for each build of released code is available on Fortinet’s support portal. 

Image integrity is also verified when the FortiGate is booting up. This integrity check is done through a cyclic redundancy check (CRC). If the CRC fails, the FortiGate unit will encounter an error during the boot process. 

Firmware images are signed and the signature is attached to the code as it is built. When upgrading an image, the running OS will generate a signature and compare it with the signature attached to the image. If the signatures do not match, the new OS will not load. 

# Testing before installation

FortiOS lets you test a new firmware image by installing the firmware image from a system reboot and saving it to system memory. After completing this procedure, the FortiGate unit operates using the new firmware image with the current configuration. The new firmware image is not permanently installed. The next time the FortiGate unit restarts, it operates with the originally installed firmware image using the 

current configuration. If the new firmware image operates successfully, you can install it permanently using the procedure explained in Upgrading individual devices. 

For this procedure, you must install a TFTP server that you can connect to from the FortiGate internal interface. The TFTP server should be on the same subnet as the internal interface. 

# To test the new firmware version:

1. Connect to the CLI using an RJ-45 to USB (or DB-9) or null modem cable. 

2. Ensure that the TFTP server is running. 

3. Copy the new firmware image file to the root directory on the TFTP server. 

4. Ensure that the FortiGate unit can connect to the TFTP server using the execute ping command. 

5. Restart the FortiGate unit: execute reboot. The following message is shown: 

This operation will reboot the system! Do you want to continue? (y/n) 

6. Type y. As the FortiGate unit starts, a series of system startup messages appears. 

7. When the following messages appears: 

Press any key to display configuration menu.......... 

Immediately press any key to interrupt the system startup. 

You have only three seconds to press any key. If you do not press a key during this time, the FortiGate will reboot, and you will have to log in and repeat the execute reboot command. 

If you successfully interrupt the startup process, the following messages appears: 

[G]: Get firmware image from TFTP server. 

[F]: Format boot device. 

[B]: Boot with backup firmware and set as default 

[C]: Configuration and information 

[Q]: Quit menu and continue to boot with default firmware. 

[H]: Display this list of options. 

Enter G, F, Q, or H: 

8. Type G to get the new firmware image from the TFTP server. The following message appears: Enter TFTP server address [192.168.1.168]: 

9. Type the address of the TFTP server, then press Enter. The following message appears: Enter Local Address [192.168.1.188]: 

10. Type the IP address of the FortiGate unit to connect to the TFTP server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/eee9a81fa2d8a0ab2fdd797f7ecdeee314a7ca280426feb2ea14cc11cd2343ba.jpg)


The IP address must be on the same network as the TFTP server. 

Make sure that you do not enter the IP address of another device on this network. 

The following message appears: 

Enter File Name [image.out]: 

11. Enter the firmware image file name then press Enter. The TFTP server uploads the firmware image file to the FortiGate unit and the following message appears: 

Save as Default firmware/Backup firmware/Run image without saving: [D/B/R] 

12. Type R. The FortiGate image is installed to system memory and the FortiGate unit starts running the new firmware image, but with its current configuration. 

Test the new firmware image as required. When done testing, reboot the FortiGate unit, and the it will resume using the firmware that was running before you installed the test firmware. 

# Installing firmware from system reboot

In the event that the firmware upgrade does not load properly and the FortiGate unit will not boot, or continuously reboots, it is best to perform a fresh install of the firmware from a reboot using the CLI. If configured, the firmware can also be automatically installed from a USB drive; see Restoring from a USB drive on page 3497 for details. 

This procedure installs a firmware image and resets the FortiGate unit to factory default settings. You can use this procedure to upgrade to a new firmware version, revert to an older firmware version, or re-install the current firmware. 

To use this procedure, you must connect to the CLI using the FortiGate console port and a RJ-45 to USB (or DB-9), or null modem cable. You must also install a TFTP server that you can connect to from the FortiGate internal interface. The TFTP server should be on the same subnet as the internal interface. 

Before beginning this procedure, ensure that you backup the FortiGate unit configuration. See 

Configuration backups and reset on page 3952 for details. If you are reverting to a previous FortiOS version, you might not be able to restore the previous configuration from the backup configuration file. 

Installing firmware replaces your current antivirus and attack definitions, along with the definitions included with the firmware release you are installing. After you install new firmware, make sure that antivirus and attack definitions are up to date. 

# To install firmware from a system reboot:

1. Connect to the CLI using the RJ-45 to USB (or DB-9) or null modem cable. 

2. Ensure that the TFTP server is running. 

3. Copy the new firmware image file to the root directory of the TFTP server. 

4. Ensure that the FortiGate unit can connect to the TFTP server using the execute ping command. 

5. Restart the FortiGate unit: execute reboot. The following message is shown: 

This operation will reboot the system! Do you want to continue? (y/n) 

6. Type y. As the FortiGate unit starts, a series of system startup messages appears. 

7. When the following messages appears: 

Press any key to display configuration menu.......... 

Immediately press any key to interrupt the system startup. 

You have only three seconds to press any key. If you do not press a key during this time, the FortiGate will reboot, and you will have to log in and repeat the execute reboot command. 

If you successfully interrupt the startup process, the following messages appears: 

```txt
[C]: Configure TFTP parameters.  
[R]: Review TFTP parameters.  
[T]: Initiate TFTP firmware transfer.  
[F]: Format boot device.  
[I]: System information.  
[B]: Boot with backup firmware and set as default.  
[Q]: Quit menu and continue to boot.  
[H]: Display this list of options.  
Enter C,R,T,F,I,B,Q,or H: 
```

8. If necessary, type C to configure the TFTP parameters, then type Q to return to the previous menu: 

```txt
[P]: Set firmware download port.  
[D]: Set DHCP mode.  
[I]: Set local IP address.  
[S]: Set local subnet mask.  
[G]: Set local gateway.  
[V]: Set local VLAN ID.  
[T]: Set remote TFTP server IP address.  
[F]: Set firmware file name.  
[E]: Reset TFTP parameters to factory defaults.  
[R]: Review TFTP parameters.  
[N]: Diagnose networking(ping).  
[Q]: Quit this menu.  
[H]: Display this list of options.  
Enter P,D,I,S,G,V,T,F,E,R,N,Q,or H: 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/ad2c9a2e7df0880e54dd2e00dc03a01d686db6c3c04e0ddcb5ea57facfc9e5e4.jpg)


The IP address must be on the same network as the TFTP server. 

Make sure that you do not enter the IP address of another device on this network. 

9. Type T get the new firmware image from the TFTP server. 

The FortiGate unit loads the firmware. 

10. Save the firmware as the default (D) or backup (B) firmware image, or run the image without saving it (R). 

The FortiGate unit installs the new firmware image and restarts. The installation might take a few minutes to complete. 

# Factory resetting the FortiGate when the password is lost

For security reasons, users who lose their password must have physical access to the FortiGate and perform a TFTP restore of the firmware in order to regain access to the FortiGate. They will not have access to the current running configurations through the FortiGate. Configurations will be reset to the factory 

default once the firmware is reloaded. This process requires a connection to the TFTP server where the firmware image is stored. 

# To restore the FortiGate:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/6de258ebfc45d85d1b2cb754ae94cd13688156473f51396ada861d84983291b0.jpg)


This procedure may vary depending on whether the FortiGate is a physical appliance or a VM. 

1. Connect to the console port. 

2. Ensure you can see the FortiGate prompt from the console terminal. 

3. Physically power off the device, then power on the device. 

4. Boot into the boot menu by pressing a key when prompted. 

5. Follow the steps in the previous procedure to reload the firmware. Configurations will be reset to the factory default once the firmware is installed. 

6. Once the firmware reload is complete, log in to the FortiGate to reconfigure the settings. 

It is recommended to preform regular configuration backups and to store the backup on a secure server (see Configuration changes in the FortiOS Best Practices for more details). In the event that a password is lost, the configuration backup can be used to restore a configuration after the user completes the firmware installation process. This assumes the user knows the password from the previous backed up configuration. If the user does not know the password, they can still reload the configuration if it is not encrypted. 

The following procedure describes how to edit an unencrypted backup configuration file so that the administrator password can be replaced before restoring the file. 

# To edit the configuration file when a password is lost:

1. Locate the line in the configuration file where config system admin is defined. 

2. Edit an administrator account with an accprofile set to super_admin. This will ensure you can log in and perform any operations afterward. 

3. Locate the line with set password ENC xxxxxx, and edit it to set a temporary new password in clear text (such as set password cleartextpassword). 

4. Reload the configuration file. 

5. Log in to the console using the temporary password, and then change the password. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/3c2e2c8fd38ae2452924f680126402016509daabaf27386e4b8c1860ce814a1c.jpg)


The configuration backup allows the administrator to confirm the firmware that the FortiGate is running, so the same firmware can be restored. This information is listed in the first line of the configuration: config-version $=$ FGT61F-7.2.4-FW-build1396- 230131:opmode ${ } = 0$ :vdom ${ \mathsf { \Pi } } = { \mathsf { \boldsymbol { \theta } } }$ :user=admin. 

# Restoring from a USB drive

The FortiGate firmware can be manually restored from a USB drive, or installed automatically from a USB drive after a reboot. 

# To restore the firmware from a USB drive:

1. Copy the firmware file to the root directory on the USB drive. 

2. Connect the USB drive to the USB port of the FortiGate device. 

3. Connect to the FortiGate CLI using the RJ-45 to USB (or DB-9) or null modem cable. 

4. Enter the following command: 

```txt
execute restore image usb <filename> 
```

The FortiGate unit responds with the following message: 

```txt
This operation will replace the current firmware version! Do you want to continue? (y/n) 
```

5. Type y. The FortiGate unit restores the firmware and restarts. This process takes a few minutes. 

6. Update the antivirus and attack definitions: 

```txt
execute update-now 
```

# To install firmware automatically from a USB drive:

1. Go to System $>$ Settings. 

2. In the Start Up Settings section, enable Detect firmware and enter the name of the firmware file. 

3. Copy the firmware file to the root directory on the USB drive. 

4. Connect the USB drive to the USB port of the FortiGate device. 

5. Reboot the FortiGate device. 

# Using controlled upgrades

Using a controlled upgrade, you can upload a new version of the FortiOS firmware to a separate partition in the FortiGate memory for later upgrade. The FortiGate unit can be configured so that when it is rebooted, it will automatically load the new firmware. Using this option, you can stage multiple FortiGate units to upgrade simultaneously using FortiManager or a script. 

# To load the firmware for later installation:

```twig
execute restore secondary-image {ftp | tftp | usb} <filename_str> 
```

# To set the FortiGate unit so that when it reboots, the new firmware is loaded:

```txt
execute set next reboot {primary | secondary} 
```

where {primary | secondary} is the partition with the preloaded firmware. 

# Downgrading individual device firmware

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/8930bef3f2b32d1fab6449f21581809f0b9ab8cac580fd42d6605934bb606c10.jpg)


Downgrading the firmware is not recommended. 

Downgrading FortiGates in an HA cluster causes all cluster members to be downgraded simultaneously. This process, also known as an interrupted downgrade, leads to a temporary interruption in the cluster’s communication. 

This procedure downgrades the FortiGate to a previous firmware version. After downgrading, you may be unable to restore the backup configuration. 

# To downgrade to a previous firmware version in the GUI:

1. Log into the FortiGate GUI as the admin administrative user. 

2. Go to System $>$ Firmware & Registration. The Firmware Version column displays the version and either (Feature) or (Mature). 

3. Select the FortiGate, and click Upgrade. The FortiGate Upgrade pane opens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/6a9bbabd44e882b0505e1e9eab1601b32133a8cd1f9136a6269c6813331df3a6.jpg)


4. Select FortiGate only, and click Next to proceed to the Select Firmware step. 

5. For the Select Firmware step: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/d12ad5743271ab0147e2554f2e2add78192fe68c27257a7eb3742350d0a37672.jpg)


a. On the All Downgrades tab, select a firmware version, and click Select. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/8e1e37dbf6b6a39b90b42a2955004c676a24bffec229d11a552f26acc45bcc5d.jpg)


You can also click the File Upload tab to upload a firmware file that you previously downloaded from the Fortinet Customer Service & Support website. 

See Downloading a firmware image on page 3493. 

b. Click Next. A Downgrade confirmation message is displayed 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/7a32569391d54f1d82ec5c6e4a7bd53ff9db8d20e4ee107eae730d2dc7470f25.jpg)


c. Click Yes to proceed to the Choose Schedule step. 

6. For the Choose Schedule step: 

a. Choose a schedule: 

<table><tr><td>Immediate</td><td>Select to start the upgrade immediately after completing the FortiGate Upgrade wizard.</td></tr><tr><td>Specify</td><td>Select to schedule a date and time to start the upgrade after completing the FortiGate Upgrade wizard.</td></tr></table>

b. Click Next to proceed to the Review step. 

7. For the Review step, review the downgrade plan, and click Confirm and Backup Config to proceed. The Confirm dialog box is displayed. 

8. Click Yes to continue with the downgrade. 

The FortiGate unit backs up the current configuration to the management computer, uploads the firmware image file, downgrades to the firmware version, and restarts. This process takes a few minutes. 

# To downgrade to a previous firmware version in the CLI:

1. Make sure that the TFTP server is running. 

2. Copy the new firmware image file to the root directory of the TFTP server. 

3. Log into the CLI. 

4. Ping the TFTP server to ensure that the FortiGate can connect to it: 

```txt
execute ping <tftp_ipv4> 
```

5. Enter the following command to copy the firmware image from the TFTP server to the FortiGate unit: 

```txt
execute restore image tftp <filename> <tftp_ipv4> 
```

The FortiGate unit responds with the message: 

```txt
This operation will replace the current firmware version! Do you want to continue? (y/n) 
```

6. Type y. The FortiGate unit uploads the firmware image file, then a message similar to the following is shown: 

Get image from tftp server OK.   
Check image OK.   
This operation will downgrade the current firmware version!   
Do you want to continue? $(y / n)$ 

7. Type y. The FortiGate unit downgrades to the old firmware version and restarts. This process takes a few minutes. 

8. Reconnect to the CLI. 

9. Update the antivirus and attack definitions: 

```txt
execute update-now 
```

# Downloading the EOS support package for supported Fabric devices

FortiGates, FortiSwitches, FortiAPs, and FortiExtenders can download an EOS (end of support) package automatically from FortiGuard during the bootup process or by using manual commands. Based on the downloaded EOS package files, when a device passes the EOS date, a warning message is displayed in the device's tooltip. The device is also highlighted in the following GUI locations: 

l System $>$ Firmware & Registration page 

l Security Fabric $>$ Physical Topology and Logical Topology pages 

l Dashboard $>$ Status $>$ System Information widget 

# FortiGuard updates

The EOS packages can be downloaded automatically from FortiGuard, but they can also be downloaded manually. 

To manually download the EOS package from the FortiGuard server: 

# diagnose fortiguard-resources update <product>-end-of-support 

<table><tr><td>Product</td><td>Description</td></tr><tr><td>fortigate-end-of-support</td><td>FortiGate product life cycle information.</td></tr><tr><td>fortiswitch-end-of-support</td><td>FortiSwitch product life cycle information.</td></tr><tr><td>fortiap-end-of-support</td><td>FortiAP product life cycle information.</td></tr><tr><td>fortiextender-end-of-support</td><td>FortiExtender product life cycle information.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/da198ec8188baca515942042cbc7d2c0b58e7e6968e65e531beff2acdce5c1f0.jpg)


In the event the EOS package files are not downloaded due to a connection issue, use diagnose fortiguard-resources update <product>-end-of-support to download the package files. 

# GUI warnings

On the System $>$ Firmware & Registration page, devices that have reached EOS are highlighted in red, and their Status is EOS - Unable to upgrade. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/148ae3b2aaf61f4ba49c35b81a4c7d7dda9f25244b3ee239cbad612fdfe80de1.jpg)


Hover over a device name to view the tooltip, which includes an EOS warning. 

l Sample FortiGate tooltip: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/2bd3378d82815ee952f9ce67afa6d513772e076dd27fac68c4c7cd151310bec4.jpg)


l Sample FortiSwitch tooltip: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/a33f7c783c673b3745aea0bc5a2342fd44302407a8528a023f480f33fc775c7c.jpg)


l Sample FortiAP tooltip: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/4c7012fa93edb644b64d45b0ad6750a32ad9f907e3dfa2b36ac5c6f675259676.jpg)


On the Security Fabric $>$ Physical Topology and Logical Topology pages, devices that have reached EOS are highlighted in red. The device tooltips also include an EOS warning. 

l Sample Security Fabric $>$ Physical Topology page with tooltip: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/0fb8dc59dc809e7d733fbc863b5236ec9012535d7e4c6851a91eaaea540394fc.jpg)


l Sample Security Fabric $>$ Logical Topology page with tooltip: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/111e488730920b53d67363f2e23c6d6b6980fdb41606586499538a3c9b0a28b3.jpg)


The Dashboard $>$ Status $>$ System Information widget includes a warning at the bottom of the widget that the Device has reached EOS status. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/b3ea09b08e441e542c37d950fc4a8292502903166bc95539dadf7687a36bb19c.jpg)


# How the FortiGate firmware license works

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/5e2dbffe4a0f00db4097c5b95d5a6e2c2603b99230efa759af58757c9ecc7904.jpg)


Firmware upgrades are performed in the System $>$ Firmware & Registration page or in the CLI. To demonstrate the functionality of this feature, the following explanations and examples use FortiGates that are running and upgrading to fictitious build numbers with fictitious release dates. For more information on performing an upgrade, see Upgrading individual devices on page 3466. 

You can confirm the Firmware & General Updates (FMWR) contract expiry date in the System $>$ FortiGuard page, by using the diagnose test update info contract | grep FMWR command, or by hovering your mouse over the Updates tile in the Licenses widget in Dashboard $>$ Status. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/e318e45e8be207e842432c28aaba94486a7174be0b5a265d5bf1b10f941a6aae.jpg)


Maintaining an active support contract for your FortiGate allows you to access the latest firmware upgrades and downgrades including: 

l Updates between major versions, such as upgrading from FortiOS 7.0 to 8.0 

l Updates between minor versions, such as upgrading from FortiOS 7.4 to 7.6 

l Updates between patch versions, such as upgrading from FortiOS 7.6.1 to 7.6.2 

If you have an invalid support contract or the FortiGate version is End of Support, enforced, automatic firmware upgrades will upgrade the FortiGate to the latest patch of the current, minor version. For example, if the current version is FortiOS 7.4.3, the firmware will automatically upgrade to the latest 7.4.x version. It will not upgrade to another minor version, such as 7.6.x. See Automatic firmware upgrades for FortiGate appliances with invalid support contracts or that have reached EOES on page 3480. 

In FortiOS 7.4.2 and above, enforcement is based on the expiry date of the current firmware license compared to the release date of the first GA release of a major or minor version. For example, for FortiOS 7.4.x firmware upgrades, enforcement is based on the expiry date of the current support contract compared to the release date of FortiOS 7.4.0 GA. 

Therefore, upgrades and downgrades between major and minor versions are only allowed if the firmware license is valid relative to the release date of the first GA release of a major or minor version. If the firmware license expiry date is earlier than the firmware first GA major or minor release date, then the firmware update to that version will not be allowed. 

For example, the release dates of minor versions are as follows: 

l 7.4.0 GA release on May 8, 2023 

l 7.6.0 GA release on March 31, 2024 

l 7.8.0 GA release on March 31, 2025 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/572197f004a33e6f607ac533deee8bc3f070cc169c6b98c01ef2c0d2a01367b9.jpg)


This example is using fictitious GA release dates of future versions for illustrative purposes only. These dates do not indicate the official FortiOS release schedule. 

<table><tr><td>Firmware license expiry date</td><td colspan="3">Is a FortiGate firmware upgrade allowed to the target version?</td></tr><tr><td></td><td>7.4.x</td><td>7.6.x</td><td>7.8.x</td></tr><tr><td>March 31, 2025 or later</td><td>Yes</td><td>Yes</td><td>Yes</td></tr><tr><td>March 25, 2025</td><td>Yes</td><td>Yes</td><td>No</td></tr><tr><td>March 25, 2024</td><td>Yes</td><td>No</td><td>No</td></tr><tr><td>May 2, 2023</td><td>No</td><td>No</td><td>No</td></tr></table>

Downgrades from one major or minor version to another are not blocked because the FortiGate should have had a firmware expiry date that is later than the release date of the older firmware major or minor version. 

For example, if the firmware license expiry date was March 25, 2024, the FortiGate is currently running 7.4.2 and you wanted to downgrade to 7.2.7, since the release date of 7.2.0 GA was March 31, 2022 then this firmware downgrade would be allowed. The firmware license expiry date is later than the release date of the older firmware minor version, 7.2.0 GA. 

# Upgrading firmware in the GUI through file upload

If the contract is expired relative to the major firmware GA .0 version release date, the following upgrade attempt will be blocked in the GUI System $>$ Firmware & Registration page. 

If the contract expiry date is earlier than the release date for the GA .0 version of a higher major, minor, or patch version of firmware that is being uploaded, then the upgrade is denied and an error is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/49fe7adfb9b727674cc5ea9fbe59e25e026940723bdfe09b86cd7615ee7efe3b.jpg)


# Upgrading firmware in the GUI through FortiGuard

Until the support contract is renewed, FortiGuard upgrades will be unavailable, namely, the Confirm and Backup Config button will be grayed out. However, you will be able to view the FortiGate firmware images 

available on FortiGuard using Latest, All Upgrades, and All Downgrades tabs and this functionality will be restored upon support contract renewal. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/c41c7351059ccee7d2387eca5a942a876fd8fa871d0b637db0a6efe96d68c9da.jpg)


# Upgrading firmware in the CLI

The following example demonstrates what occurs when upgrading the firmware to a patch build and to a higher version with a license expiry date that is earlier than the major GA .0 version release date in the CLI. The major upgrade attempts and fails to upgrade the firmware from FortiOS 7.4.0 to 7.6.3. 

This behavior is also observed for minor and patch upgrades with a license expiry date that is earlier than the major GA .0 version release date of the minor or patch firmware targeted for the upgrade. 

# To upgrade the firmware to a higher major version:

1. Confirm the current firmware version: 

```txt
get system status Version: FortiGate-301E v7.4.0, build2303, 230307 (interim) 
```

2. Upgrade the firmware: 

```txt
execute restore image tftp v763-B1505-GA-F_B234847_FGT_301E.out 172.16.200.55   
Firmware update licence is expired! Please update to a valid licence.   
Command fail. Return code -180 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/b4c5a69325daac20a9cdb3661e6315876ba1c86e86f1888dcf6826282fe2a957.jpg)


If your firmware support contract has expired, please contact your Fortinet Sales/Partner for details on renewing it. 

# Troubleshooting


To verify the presence of the FMWR license:


# diagnose test update info contract   
...   
System contracts: ENHN,Thu May 1 2025 COMP,Thu May 1 2025 FMWR,Thu May 1 2025   
...   
Support contract: pending-registration=255 got_contract_info=1 account_id=[xxxxxx@fortinet.com] company=[Fortinet] industry=[Technology] SerialNumber $\equiv$ FGVMxxxxxxx|Contract $=$ AVDB-1-06-20250503:0:1:1:0\*AVEN-1-06-20250503:0:1:1:0\*NIDS-1- 06-20250503:0:1:1:0\*SPRT-1-20-202 50503:0:1:1:0\*ZHVO-1-06-20250503:0:1:1:0\*SWNO-1-06-20250503:0:1:1:0\*SWNM-1-06- 20250503:0:1:1:0\*SWNC-1-06-20250503:0:1:1:0\*FGSA-1-06-2 0250503:0:1:1:0\*SPAM-1-06-20250503:0:1:1:0\*ISSS-1-06-20250503:0:1:1:0\*IPMC-1-06- 20250503:0:1:1:0\*IOTH-1-06-20250503:0:1:1:0\*FURL-1-06 -20250503:0:1:1:0\*FRVS-1-06-20250503:0:1:1:0\*FMWR-1-06-20250503:0:1:1:0\*FMGC-1-06- 20250503:0:1:1:0\*FCSS-1-10-20250503:0:1:1:0\*FAZC-1- 06-20250503:0:1:1:0\*DLDB-1-06-20250516:0:1:1:0\*ENHN-1-20-20250503:0:1:1:0\*COMP-1-2O- 20250503: $^{\mathrm{.} 0 : 1 : 1 : 0}$ | 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/86b7f531ba3aba73fd28d45e8391363ebfff63ef4a6a41273dcdd2a197dae551.jpg)


In the special scenario where the FMWR license information is missing, the FortiGate will not be allowed to upgrade. This scenario may occur when running on an EVAL license, where FMWR license is not supported. 

# Enhanced firmware upgrade management for extension devices

FortiGate allows users to dismiss specific firmware upgrade prompts for extension devices, helping reduce unnecessary notifications. When a recommended firmware release is available, an Upgrade Available notification appears on both the System $>$ Firmware & Registration page and the device management pages. Users can choose to hide notifications for builds they do not intend to install. 

Upgrade logs IDs have been added to distinguish between automatic and manual upgrades, and email alerts include detailed status updates. Logs are triggered when auto-upgrade is enabled or disabled, a new firmware is detected, and when the upgrade completes or fails. After disabling auto-upgrade and performing an update, the login GUI prompts users to manually confirm their auto-upgrade preference. 

# New log IDs:

l Log ID 22096: Auto-upgrade completed successfully 

16: date=2025-07-12 time=16:24:45 eventtime=1752362683502957740 tz $=$ "-0700" logid="0100022096" type $^ { \ast = }$ "event" subtype $^ { \ast = }$ "system" level $\mathbf { \Psi } _ { \cdot } =$ "information" vd="root" logdesc $=$ "An automatic firmware upgrade was completed" msg="Automatic upgrade complete" upgradesource="auto-firmware-upgrade" version="7.6.4" nodecount $^ { = 1 }$ fgtcount $^ { = 1 }$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/4bb2f02e70d90ba45a7c1a857d451ffb7debf1696f92d0a555e269bbc09543d6.jpg)


An automatic firmware upgrade was completed 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/12436e794f4fb015c39a94af6b94d9c7c9ed9284f7254ac940b99f49809bca22.jpg)


Time:2025-07-12 16:24:45 

Device:FGT40F（root） 

Level: information 

Event: An automatic firmware upgrade was completed Raw log: 

date=2025-07-12 time=16:24:45 devid="FGT40Fg"devname="FortiGate-40F" 

eventtime=1752362683502957740 tz="-0700" logid="0100022096" type="event" 

subtype="system" level="information" vd="root" logdesc="An automatic firmware upgrade was 

completed" msg="Automatic upgrade complete"upgradesource="auto-firmware-upgrade" 

version="7.6.4" nodecount=1 fgtcount=1 

l Log ID 22097: Auto-upgrade failed 

date=2025-07-12 time=18:12:58 eventtime=1752369177089407840 tz $\mathbf { \equiv }$ "-0700" logid="0100022097" type $^ { \ast = }$ "event" subtype $^ { \ast = }$ "system" level $\mathbf { \Psi } _ { \cdot } =$ "warning" vd="root" logdesc $=$ "An automatic firmware upgrade failed" msg="Automatic upgrade failed after reaching state confirmed" upgradesource $^ { \ast = }$ "autofirmware-upgrade" reason $=$ "firmware changed" version="7.6.7" nodecount $^ { = 1 }$ fgtcount $^ { = 1 }$ failuredev="FGT40F0000000000" 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/e65ca1485966ffec572f2be5ae6100ef8bab961a9e8345b073d509fd4902f8ef.jpg)


An automatic firmware upgrade failed 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/f5c485de6cce6e609a4233711f32f579df8c7db4e1e646503afd2f161d32c5f1.jpg)


Time:2025-06-19 19:29:01 

Device:FGT40F（root） 

Level: warning 

Event: An automatic firmware upgrade failed Raw log: 

date=2025-06-19 time=19:29:01devid="FGT40F" devname="FortiGate-40F" 

eventime=1750386540995569039 tz="-0700" logid="0100022097" type="event" subtype="system" 

level="warning" vd="root" logdesc="An automatic firmware upgrade failed" msg="Automatic upgrade failed 

after reaching state confirmed" upgradesource="auto-firmware-upgrade" reason="reboot failed" 

version="7.6.8" nodecount=1 fgtcount=1 failuredev="FGT4oF 

# Login prompt:

l When auto-upgrade is disabled, no option is preselected in the setup wizard and Enable is marked as recommended. Enable or Disable must be selected to proceed. 

<table><tr><td>Setup Progress
Register with FortiCare
Migrate Config with FortiConverter
&gt; Automatic Patch Upgrades
 Dashboard Setup √
Change Your Password</td><td>Automatic Patch Upgrades for v7.6
○ Enable automatic patch upgrades for v7.6 Recommended
Regularly check for available patch upgrades within the v7.6 version during a configured time window.
If any are available, automatically download and install them. The device will reboot during the upgrade.
○ Disable automatic patch upgrades
Do not automatically download or install patch upgrades.
Previous Save and continue</td></tr></table>

l When auto-upgrade is enabled, Enable is pre-selected. 

# To dismiss extension device upgrade notifications in the GUI:

1. Go to System $>$ Firmware & Registration. 

The recommended upgrade notifications are shown in the Upgrade Status column. 

2. Hover over a notification and click Dismiss reminder to remove the notification. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/08b4ff41ffddb64b01de68616c1cdcf80128f1cdb88b6f1fffa18ed425cc7f31.jpg)


The page refreshes and the notification is no longer displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/a43896e12ed353f6ce154da670103016b4a9cb03434bbf60ddf8d8d2533b6f83.jpg)


3. Go to WiFi & Switch Controller $>$ Managed FortiSwitches. 

The notification is also no longer displayed on the page. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/fd23da803979dd5372771211d1af7e2ec20dc2e0181ca7ca73ddce5ab33867f2.jpg)


4. Hover over a notification on this page and click Dismiss reminder to remove the notification. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/73d27dcfb1f249a4e5ef0f76acc1bf1a1db16662bd12180363edc01c3ca838b5.jpg)


The page refreshes and the notification is no longer displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/e9e634ae2830693aaba56fb41b2029d6723f9439b95ab350438600f93d6aa05c.jpg)


# To dismiss extension device upgrade notifications in the CLI:

```txt
config system device-upgrade-exemptions edit 1 set fortinet-device <device> set version <version> next end 
```

<table><tr><td>Option</td><td>Description</td></tr><tr><td>fortinet-device &lt;device&gt;</td><td>Fortinet extension device (FortiAP, FortiSwitch, FortiExtender).</td></tr><tr><td>version &lt;version&gt;</td><td>Highest version of Fortinet firmware to exempt (format in Major.minor.patch, such as 7.6.4).</td></tr></table>

For example, to dismiss the version 7.6.2 notification for the FortiSwitch 248E-POE: 

```txt
config system device-upgrade-exemptions  
edit 1  
set fortinet-device "S248EP"  
set version 7.6.2  
next  
end 
```

# Settings

The default administrator password should be configured immediately after the FortiGate is installed, see Default administrator password on page 3513. 

After that, there are several system settings that should also be configured in System $>$ Settings: 

l Changing the host name on page 3514 

l Setting the system time on page 3515 

l Configuring ports on page 3519 

l Setting the idle timeout time on page 3520 

l Setting the password policy on page 3521 

l Changing the view settings on page 3521 

l Setting the administrator password retries and lockout time on page 3522 

l TLS configuration on page 3522 

l Controlling return path with auxiliary session on page 3523 

l Email alerts on page 3527 

l Using configuration save mode on page 3532 

l Trusted platform module support on page 3533 

l Using the default certificate for HTTPS administrative access on page 3536 

l Configure TCP NPU session delay globally on page 3540 

# Default administrator password

By default, your FortiGate has an administrator account set up with the username admin and no password. 

Starting in FortiOS 7.6.5, the password policy is enabled by default and enforced, and your password must meet the policy requirements. If not, you are prompted to change your password when you log in to FortiOS. See Password policy on page 3438 for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/2fde8f4c5c1e01036d0cadaa5befccd7f6f1600179ab6e1548d6a7e403c06067.jpg)


Adding a password to the admin administrator is mandatory. You will be prompted to configure it the first time you log in to the FortiGate using that account, after a factory reset, and after a new image installation. 

# To change the default password in the GUI:

1. Go to System $>$ Administrators. 

2. Edit the admin account. 

3. Click Change Password. 

4. Enter a password in the New Password field, then enter it again in the Confirm Password field. If the password does not conform to the password policy, an error is shown: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/e70aa908913bac82b6fe595edf65fc512cd9404cd05dedf86b49abf3b834c2be.jpg)


If the password conforms to the password policy, no error message is shown: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/acf19be02e544a80186fb6a802130ce4a82ba2dd34ebf9422d93c5cfddc2cfb9.jpg)


5. Click OK. 

# To change the default password in the CLI:

```txt
config system admin  
edit admin  
set password <new password>  
Please enter current administrator password: <your password>  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/19766e98398f8f0aa24e1f54637ac437f3ff3589a3700085eb9e2dc5abc8b93e.jpg)


It is also recommended that you change the user name of this account; however, since you cannot change the user name of an account that is currently in use, a second administrator account must be created in order to do this. 

# Changing the host name

The FortiGate host name is shown in the Hostname field in the System Information widget on a dashboard, as the command prompt in the CLI, as the SNMP system name, as the device name on FortiGate Cloud, and other places. If the FortiGate is in an HA cluster, use a unique host name to distinguish it from the other devices in the cluster. 

An administrator requires System $>$ Configuration read/write access to edit the host name. See Administrator profiles on page 3454 for details. 

# To change the host name in the GUI:

1. Go to System $>$ Settings. 

2. In the Host name field, enter a new name. 

3. Click Apply. 

# To change the host name in the CLI:

```txt
config system global set hostname <hostname> end 
```

# Setting the system time

You can either manually set the FortiOS system time, or configure the device to automatically keep its system time correct by synchronizing with a Network Time Protocol (NTP) or Precision Time Protocol (PTP) server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/730512bf8ae11bca4d5f9dc957cbac6df0175a9c600bdd78ce61043d77659d1b.jpg)


For many features to work, including scheduling, logging, and SSL-dependent features, the FortiOS system time must be accurate. 

# To configure the date and time in the GUI:

1. Go to System $>$ Settings. 

2. In the System Time section, configure the following settings to either manually set the time or use an NTP server: 

<table><tr><td>Time Zone</td><td>Select a time zone from the list. This should be the time zone that the FortiGate is in.</td></tr><tr><td>Set Time</td><td>Select either NTP, PTP, or Manual settings.</td></tr><tr><td>NTP</td><td>To use an NTP server other than FortiGuard, the CLI must be used.
In the Sync interval field, enter how often, in minutes, that the device synchronizes its time with the NTP server.</td></tr><tr><td>PTP</td><td>• Set the Mode to Multicast or Hybrid.
• Select the Delay mechanism: E2E or P2P.
• Set the Request interval, in seconds.
• Select the Interface.</td></tr><tr><td>Manual settings</td><td>Manually enter the Date, and Time.</td></tr><tr><td>Setup device as local NTP server</td><td>Enable to configure the FortiGate as a local NTP server. This option is not available if Set Time is PTP.
In the Listen on Interfaces field, set the interface or interfaces that the FortiGate will listen for NTP requests on.</td></tr></table>

3. Click Apply. 

# To configure the date and time in the CLI:

1. Configure the timezone: 

```txt
config system global settimezone <integer> end 
```

2. Either manually configure the date and time, or configure an NTP or PTP server: 

l Manual: 

```txt
execute date <yyyy-mm-dd> execute time <hh:mm:ss> 
```

l NTP server: 

```txt
config system ntp   
set ntpsync enable   
set type {fortiguard | custom}   
set syncinterval <integer>   
set source-ip <ip_address>   
set source-ip6 <ip6_address>   
set server-mode {enable | disable}   
set interface <interface>   
set authentication {enable | disable}   
set key-type {MD5 | SHA1}   
set key <password>   
set key-id <integer>   
config ntpserver edit <server_id> set server <ip_address or hostname> set ntpv3 {enable | disable} set authentication {enable | disable} set interface-select-method {auto | sdwan | specify} set key <password> set key-id <integer> next   
end 
```

l PTP server: 

```txt
config system ptp set status enable set mode{multicast|hybrid} set delay-mechanism{E2E|P2P} set request-interval<integer> set interface <string>   
end 
```

# Cryptographic hash function authentication support

Cryptographic hash function authentication support allows the NTP client to verify that severs are known and trusted and not intruders masquerading (accidentally or intentionally) as legitimate servers. 

The supported cryptographic hash functions include: 

l MD5: Supported by NTPv3 for authentication. 

l MD5, SHA-1, and SHA-256: Supported by NTPv4, providing stronger security and greater flexibility. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/9e58a713b8b21c26ef1c924240940eefabb0fcd8de37fba5cd617e1457f9de55.jpg)


Cryptographic hash function authentication support is only available for NTP clients, not NTP servers. 

# To configure authentication on a FortiGate NTP client:

```txt
config system ntp  
set ntpsync enable  
set type custom  
set syncinterval 1  
config ntpserver  
edit "883502"  
set server "10.1.100.11"  
set authentication enable  
set key-type MD5  
set key ******  
set key-id 1  
next  
end  
end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>authentication &lt;enable | disable&gt;</td><td>Enable/disable MD5/SHA1/SHA256 authentication (default = disable).</td></tr><tr><td>key-type</td><td>Select NTP authentication type (default = MD5): 
• MD5: Enable MD5(NTPv3) authentication. 
• SHA1: Enable SHA1(NTPv4) authentication. 
• SHA256: Enable SHA256(NTPv4) authentication.</td></tr><tr><td>key &lt;passwd&gt;</td><td>Key for MD5(NTPv3)/SHA1(NTPv4)/SHA256(NTPv4) authentication. 
Enter a password value.</td></tr><tr><td>key-id &lt;integer&gt;</td><td>Key ID for authentication. Enter an integer value from 0 to 4294967295.</td></tr></table>

# To confirm that NTP authentication is set up correctly:

```txt
# diagnose sys ntp status  
synchronized: yes, ntpsync: enabled, server-mode: disabled  
ipv4 server(10.1.100.11) 10.1.100.11 -- reachable(0xff) S:4 T:6 selected  
server-version=4, stratum=3 
```

If NTP authentication is set up correctly, the server version is equal to 4. 

# PTPv2

The Precision Time Protocol (PTP) is used to synchronize network clocks. It is best suited to situations where time accuracy is of the utmost importance, as it supports accuracy in the sub-microsecond range. Conversely, NTP accuracy is in the range of milliseconds or tens of milliseconds. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/d919943aa9e756064be7cab8f2843c63a1afcdb7be087bbdff58ff69e4b7ba35.jpg)


Before configuring the PTP settings, ensure that NTP synchronization is disabled. Otherwise, the config system ptp command is not available. 

```txt
config system ntp set ntpsync disable end 
```

The following CLI commands are available: 

```typescript
config system ptp set status {enable | disable} set mode {multicast | hybrid} set delay-mechanism {E2E | P2P} set request-interval <integer> set interface <interface> end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>status {enable | disable}</td><td>Enable or disable the FortiGate system time by synchronizing with a PTP server (default = disable).</td></tr><tr><td>mode {multicast | hybrid}</td><td>Use multicast or hybrid transmission (default = multicast).</td></tr><tr><td>delay-mechanism {E2E | P2P}</td><td>Use end-to-end (E2E) or peer-to-peer (P2P) delay detection (default = E2E).</td></tr><tr><td>request-interval &lt;integer&gt;</td><td>The logarithmic mean interval between the delay request messages sent by the client to the server in seconds (default = 1).</td></tr><tr><td>interface &lt;interface&gt;</td><td>The interface that the PTP client will reply through.</td></tr></table>

# Sample configuration

This example uses the following topology: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/ad2663f7a8665b7a117a7d39269be34891b8d584c2a0bd35aea2df8d8042723e.jpg)


# To configure a FortiGate to act as a PTP client that synchronizes itself with a Linux PTP server:

1. Enable debug messages: 

```txt
# diagnose debug application ttpd -1 
```

This command will provide details to debug the PTP communication with the server. 

2. Check the system date: 

```txt
execute date current date is: 2021-04-01 
```

3. Configure PTP in global mode: 

```txt
config system ptp set status enable set interface wan2 end 
```

4. Check the system date again after synchronization with the PTP server: 

```txt
execute date current date is: 2021-04-27 
```

# Configuring ports

To improve security, the default ports for administrative connections to the FortiGate can be changed. Port numbers must be unique. If a conflict exists with a particular port, a warning message is shown. 

When connecting to the FortiGate after a port has been changed, the port number be included, for example: https://192.168.1.99:100. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/9f53b5ab70a4c27b070f72a42c392eb05ccbd4449cc4f734e4cd2e44973caccd.jpg)


Be aware of port conflicts with the IKE/IPsec TCP port. In 7.6.1 and later, the default IKE/IPsec TCP port is 443. If IPsec and GUI Management access are configured on the same interface, then IPsec access will take precedence. 

See GUI warnings for IKE-TCP port conflicts on page 2652 for more details. 

# To configure the ports in the GUI:

1. Go to System $>$ Settings. 

2. In the Administration Settings section, set the HTTP, HTTPS, SSH, and Telnet ports. 

3. Enable Redirect to HTTPS to prevent HTTP from being used by administrators. 

4. Click Apply. 

# To configure the ports in the CLI:

```txt
config system global  
set admin-port <port>  
set admin-sport <port>  
set admin-https-redirect {enable | disable}  
set admin-ssh-port <port>  
set admin-telnet-port <port>  
end 
```

# Custom default service port range

The default service port range can be customized using the following CLI command: 

```txt
config system global set default-service-source-port <port range> end 
```

Where <port range> is the new default service port range, that can have a minimum value of 0 and a maximum value up to 65535. The default value is 1 to 65535. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/6ca85dd241884edab6768bd6424bba6f365e154d7b49113689c59b96314419d3.jpg)


This change effects the TCP/UDP protocol. 

# Setting the idle timeout time

The idle timeout period is the amount of time that an administrator will stay logged in to the GUI without any activity. This is to prevent someone from accessing the FortiGate if the management PC is left unattended. By default, it is set to five minutes. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/ea096550708cee25c4d51cd1305a093bdca7f20d659ed8b8ffec239159a7296b.jpg)


A setting of higher than 15 minutes will have a negative effect on a security rating score. See Security rating on page 4138 for more information. 

# To change the idle timeout in the GUI:

1. Go to System $>$ Settings. 

2. In the Administration Settings section, set the Idle timeout to up to 480 minutes. 

3. Click Apply. 

# To change the idle timeout in the CLI:

```txt
config system global set adminttimeout <1-480> 
```

end 

# Setting the password policy

Starting in FortiOS 7.6.5, the password policy is enabled by default and enforced for administrators, and your password must meet the policy requirements. See Password policy on page 3438 for information. You can edit the password policy and also enable a policy for IPsec pre-shared keys. 

# Changing the view settings

The view settings change the look and language of the FortiOS GUI. 

# To change the view settings in the GUI:

1. Go to System $>$ Settings. 

2. In the View Settings section, configure the following settings: 

<table><tr><td>Language</td><td>Set the GUI language: English, French, Spanish, Portuguese, Japanese, Traditional Chinese, Simplifies Chinese, Korean.</td></tr><tr><td>Theme</td><td>Set the theme color: Jade, Neutrino, Mariner, Graphite, Melongene, Retro, Dark Matter, Onyx, or Eclipse.</td></tr><tr><td>Date/Time Display</td><td>Set the date and time to display using the FortiGate&#x27;s or the browser&#x27;stimezone.</td></tr><tr><td>NGFW Mode</td><td>Set the NGFW mode to either Profile-based (default) or Policy-based.</td></tr><tr><td>Central SNAT</td><td>Optionally, enable central SNAT. This option is only available in Profile-based mode.</td></tr></table>

3. Click Apply. 

# To change the view settings in the CLI:

```txt
config system global set language {english | french | spanish | portuguese | japanese | trach | simch | korean} set gui-theme {jade | neutrino | mariner | graphite | melongene | retro | dark-matter | onyx | eclipse} set gui-date-time-source {system | browser}   
end   
config system settings set ngfw-mode {profile-based | policy-based} set central-nat {enable | disable}   
end 
```

# Setting the administrator password retries and lockout time

By default, the number password retry attempts is set to three, allowing the administrator a maximum of three attempts at logging in to their account before they are locked out for a set amount of time (by default, 60 seconds). 

The number of attempts and the default wait time before the administrator can try to enter a password again can be configured using the CLI. 

A maximum of ten retry attempts can be configured, and the lockout period can be 1 to 2147483647 seconds (over 68 years). The higher the retry attempts, the higher the risk that someone might be able to guess the password. 

# To configure the lockout options:

```txt
config system global
    set admin-lockout-threshold <failed Attempts>
    set admin-lockout-duration <seconds> 
```

For example, to set the number of retry attempts to 1, and the lockout time to 5 minutes: 

```txt
config system global set admin-lockout-threshold 1 set admin-lockout-duration 300 end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/71c0a5016171eafcdde5b9b6ac2cea4de412567a685f16ffc6a24e9505394ca2.jpg)


If the time span between the first failed log in attempt and the lockout threshold failed attempt is less than lockout time, the lockout will be triggered. 

# TLS configuration

The minimum TLS version that is used for local out connections from the FortiGate can be configured in the CLI: 

```txt
config system global
set ssl-min-proto-version {SSLv3 | TLSv1 | TLSv1-1 | TLSv1-2 | TLSv1-3} end 
```

By default, the minimum version is TLSv1.2. The FortiGate will try to negotiate a connection using the configured version or higher. If the server that FortiGate is connecting to does not support the version, then the connection will not be made. Some FortiCloud and FortiGuard services do not support TLSv1.3. 

Minimum SSL/TLS versions can also be configured individually for the following settings, not all of which support TLSv1.3: 

<table><tr><td>Setting</td><td>CLI</td></tr><tr><td>Email server</td><td>config system email-server</td></tr><tr><td>Certificate</td><td>config vpn certificate setting</td></tr><tr><td>FortiSandbox</td><td>config system fortisandbox</td></tr><tr><td>FortiCloud</td><td>config log fortiguard setting</td></tr><tr><td>FortiAnalyzer</td><td>config log fortianalyzer setting</td></tr><tr><td>Syslog</td><td>config log syslogd setting</td></tr><tr><td>User Authentication</td><td>config user setting</td></tr><tr><td>LDAP server</td><td>config user ldap</td></tr><tr><td>POP3 server</td><td>config user pop3</td></tr><tr><td>Exchange server</td><td>config user exchange</td></tr></table>

A minimum (ssl-min-proto-ver) and a maximum (ssl-max-proto-ver) version can be configured for Agentless VPN. See TLS 1.3 support on page 3087 

# Controlling return path with auxiliary session

When multiple incoming or outgoing interfaces are used in ECMP or for load balancing, changes to routing, incoming, or return traffic interfaces impacts how an existing sessions handles the traffic. Auxiliary sessions can be used to handle these changes to traffic patterns. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/eb6028520f9da788905b5c1bf07cd6b6f80e8413af33fb9f05f13e96ac53bf16.jpg)


l In FortiOS 6.0 and earlier, the auxiliary session feature is not supported. 

l In FortiOS 6.2.0 to 6.2.2, the auxiliary session feature is permanently enabled. 

l In FortiOS 6.2.3 and later, the auxiliary session feature is disabled by default, and can be enabled if required. 

# To enable or disable the auxiliary session feature:

```txt
config system settings set auxiliary-session {enable | disable\*} end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/ef5c8c1bb4d205dc9fb789b90d398db7fc0597f05b117cc7dce53ac8161de112.jpg)


When enabling auxiliary sessions, consider the impact of routing in both traffic directions. In topologies such as SD-WAN hub and spoke or ADVPN deployments, the symmetry of the return traffic is important for maintaining the stability of the session. It is expected that the spoke selects the outbound interface and path, and the other nodes obey and reply symmetrically. It is recommended to disable auxiliary in these scenarios, and others where incoming and return traffic symmetry is expected. 

# Scenarios

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/108e77979d1cf29170affd578494d5746a777831ff2cc0d41fae2bc5c4a6c26f.jpg)


Incoming traffic is from the client to the server. Return traffic is from the server to the client. 

# Scenario 1 - Return traffic returns on the original outgoing interface

In this scenario, a session is established between port1 and port3. When the return traffic hits port3: 

# Auxiliary sessions disabled:

The reply to the client egresses on the original incoming interface, port1. If policy routes or SD-WAN rules are configured, the next hop gateway is applied if the output device is the same as the original incoming interface. 

# Auxiliary sessions enabled:

The reply to the client egresses on the best route in the routing table: 

l If the best route is port1, then it will egress on port1. 

l If the best route is port2, then it will egress on port2. 

If policy routes or SD-WAN rules are configured, they must be matched to determine the egress interface. If both are configured, policy routes have higher priority. 

# Scenario 2 - Return traffic returns on an interfaces other than the original outgoing interfaces

In this scenario, a session is established between port1 and port3. When the return traffic hits port4: 

# Auxiliary sessions disabled:

l The session is dirtied and then gets refreshed, and interfaces on the session are updated. This continuous state change to dirty prevents the session from being offloaded. 

l If there is a high traffic volume or flapping between the interfaces, the CPU usage increases. 

# Auxiliary sessions enabled:

An auxiliary session is created for the existing session, and traffic returns to the client as normal on the auxiliary session. 

# Scenario 3 - Incoming traffic enters on an interfaces other than the original incoming interfaces

In this scenario, a session is established between port1 and port3. When the incoming traffic hits port2: 

# Auxiliary sessions disabled:

The session is dirtied and then gets refreshed, and interfaces on the session are updated. This continuous state change to dirty prevents the session from being offloaded. 

# Auxiliary sessions enabled:

An auxiliary session is created for the existing session, and traffic is forwarded to the server as normal on the auxiliary session. 

# Scenario 4 - the routing table is changed

In this scenario, a session has been established between port1 and port3, when a new route on port4 is updated as the route to the server. 

# Auxiliary sessions disabled:

As long as there is a route to the destination, the session will not be dirtied or refreshed. Even though there is a better route, traffic continues on the original path between port1 and port3. 

# Auxiliary sessions enabled:

The session is dirtied and then gets refreshed, and interfaces on the session are updated. This continuous state change to dirty prevents the session from being offloaded. 

# Effect on NPU offloading sessions

When the auxiliary session feature is disabled, there is always one session. If the incoming or return interface changes, the FortiGate marks the session as dirty and updates the session's interfaces. This cannot be done by the NPU, so the session is not offloaded to the NPU, and is processed by the CPU instead. If Equal-Cost Multi-Path (ECMP) causes the interface to keep changing, then it will use significant CPU resources. 

When the auxiliary session feature is enabled and the incoming or return interface changes, it creates an auxiliary session, and all traffic can continue to be processed by the NPU. 

# Verification

When an auxiliary, or reflect, session is created, it will appear as a reflect session below the existing session: 

```txt
# diagnose sys session list  
session info: proto=17 proto_state=00 duration=111 expire=175 timeout=0 flags=00000000 socktype=0  
sockport=0 avidx=0 use=4  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255  
state=may_dirty npu 
```

```txt
statistic(bytes/packets/allow_err): org=131/4/1 reply=0/0/0 tuples=2  
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0  
origin->sink: org pre->post, reply pre->post dev=36->38/38->36 gwy=10.1.2.3/0.0.0.0  
hook=pre dir=org act=noop 10.1.100.22:51926->172.16.204.44:5001(0.0.0.0:0)  
hook=post dir=reply act=noop 172.16.204.44:5001->10.1.100.22:51926(0.0.0.0:0)  
src_mac=90:6c:ac:19:19:58  
misc=0 policy_id=1 auth_info=0 chk_client_info=0 vd=2  
serial=00002b11 tos=ff/ff app_list=0 app=0 url_cat=0  
sdwan_mbr_seq=0 sdwan_service_id=0  
rpdb_link_id=0000000 rpdb_svc_id=0 ngfwid=n/a  
npu_state=0x000400  
npu info: flag=0x91/0x00, offload=8/0, ips_offload=0/0, epid=129/0, ipid=142/0, vlan=0x0016/0x0000  
vlifid=142/0, vtag_in=0x0016/0x0000 in_npu=1/0, out_npu=1/0, fwd_en=0/0, qid=4/0  
no_ofld_reason:  
reflect info 0:  
dev=37->38/38->37  
npu_state=0x000400  
npu info: flag=0x91/0x00, offload=8/0, ips_offload=0/0, epid=129/0, ipid=142/0, vlan=0x0017/0x0000  
vlifid=142/0, vtag_in=0x0017/0x0000 in_npu=1/0, out_npu=1/0, fwd_en=0/0, qid=4/0  
total reflect session num: 1  
total session 1 
```

When a session is dirtied, a dirty flag is added to it: 

```txt
# diagnose sys session list  
session info: proto=17 proto_state=00 duration=28 expire=152 timeout=0 flags=00000000 socktype=0  
socketport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255  
state=dirty may_dirty npu  
statistic(bytes/packets/allow_err): org=68/2/1 reply=0/0/0 tuples=2  
tx speed(Bps/kbps): 2/0 rx speed(Bps/kbps): 0/0  
origin->sink: org pre->post, reply pre->post dev=0->0/0->0 gwy=0.0.0.0/0.0.0.0  
hook=pre dir=org act=noop 10.1.100.22:51926->172.16.204.44:5001(0.0.0.0:0)  
hook=post dir=reply act=noop 172.16.204.44:5001->10.1.100.22:51926(0.0.0.0:0)  
src_mac=90:6c:ac:19:19:58 dst_mac=02:6c:ac:5c:c6:f9  
misc=0 policy_id=1 auth_info=0 chk_client_info=0 vd=2  
serial=00002b2c tos=ff/ff app_list=0 app=0 url_cat=0  
sdwan_mbr_seq=0 sdwan_service_id=0  
rpdb_link_id=0000000 rpdb_svc_id=0 ngfwid=n/a  
npu_state=0x000400  
npu info: flag=0x00/0x00, offload=0/0, ips_offload=0/0, epid=0/0, ipid=0/0, vlan=0x0000/0x0000  
vlifid=0/0, vtag_in=0x000/0x000 in_npu=0/0, out_npu=0/0, fwd_en=0/0, qid=0/0  
no_ofld_reason:  
total session 1 
```

When an auxiliary session is created, NPU offloading will continue in the reflect session: 

```ini
# diagnose sys session list  
session info: proto=17 proto_state=01 duration=169 expire=129 timeout=0 flags=00000000 socktype=0  
sockport=0 avidx=0 use=4 
```

origin-shaper=   
reply-shaper=   
per_ip_shaper=   
class_id $\equiv$ 0 ha_id $=$ 0 policy_dir $=$ 0 tunnel=/ vlan_cos $= 0 / 255$ state $\equiv$ may_dirty npu   
statistic(bytes/packets/allow_err): org $\equiv$ 131/4/1 reply $= 66 / 2 / 1$ tuples $= 2$ tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0   
orgin->sink: org pre->post, reply pre->post dev $= 36\mathrm{-} > 38 / 38\mathrm{-} > 36$ gwy $= 10.1.2.3 / 172.17.2.1$ hook $\equiv$ pre dir $\equiv$ org act $\equiv$ noop 10.1.100.22:51926->172.16.204.44:5001(0.0.0.0:0)   
hook $\equiv$ post dir $\equiv$ reply act $\equiv$ noop 172.16.204.44:5001->10.1.100.22:51926(0.0.0.0:0)   
src_mac $= 90:6c:$ ac:19:19:58   
misc $= 0$ policy_id $= 1$ auth_info $= 0$ chk_client_info $= 0$ vd $= 2$ serial $= 00002b11$ tos $\equiv$ ff/ff app_list $= 0$ app $= 0$ url_cat $= 0$ sdwan_mbr_seq $= 0$ sdwan_service_id $= 0$ rpdb_link_id $=$ 00000000 rpdb_svc_id $=$ 0 ngfwid=n/a   
npu_state $= 0x000c00$ npu info: flag $= 0\times 91 / 0\times 81$ , offload $= 8 / 8$ , ips_offload $= 0 / 0$ , epid $= 129 / 142$ , ipid $= 142 / 128$ .   
vlan $= 0\times 0016 / 0\times 0016$ vlifid $= 142 / 128$ , vtag_in $= 0\times 0016 / 0\times 0016$ in_npu $= 1 / 1$ , out_npu $= 1 / 1$ , fwd_en $= 0 / 0$ , qid $= 4 / 4$ reflect info O:   
dev $= 37\mathrm{-} > 38 / 38\mathrm{-} > 37$ npu_state $= 0x000400$ npu info: flag $= 0\times 91 / 0\times 00$ , offload $= 8 / 0$ , ips_offload $= 0 / 0$ , epid $= 129 / 0$ , ipid $= 142 / 0$ , vlan $= 0\times 0017 / 0\times 0000$ vlifid $= 142 / 0$ , vtag_in $= 0\times 0017 / 0\times 0000$ in_npu $= 1 / 0$ , out_npu $= 1 / 0$ , fwd_en $= 0 / 0$ , qid $= 4 / 0$ total reflect session num: 1   
total session I 

# Email alerts

Alert emails are used to notify administrators about events on the FortiGate device, allowing a quick response to any issues. 

There are two methods that can be used to configure email alerts: 

l Automation stitches on page 3528 

l Alert emails on page 3531 

The FortiGate has a default SMTP server, fortinet-notifications.com, that provides secure mail service with SMTPS. It is used for all emails that are sent by the FortiGate, including alert emails, automation stitch emails, and FortiToken Mobile activations. You can also configure a custom email service. 

# To configure a custom email service in the GUI:

1. Go to System $>$ Settings. 

2. In the Email Service section, enable Use custom settings. 

3. Configure the following settings: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/3ed79bcb43937c8e85dabb8f02f7bf58094520484bda7af30bf1a6ac98a8dae4.jpg)


<table><tr><td>SMTP Server</td><td>If required, change the address or name of the SMTP server, such as smtp.example.com.</td></tr><tr><td>Port</td><td>If required, select Specify and enter a specific port number. The default is port depends on the selected security mode: None and STARTTLS default to port 25 and SMTPS defaults to 465.</td></tr><tr><td>Authentication</td><td>If required by the email server, enable authentication. If enabled, enter theUsername and Password.</td></tr><tr><td>Security Mode</td><td>Set the security mode: None, SMTPS, or STARTTLS.</td></tr></table>

# 4. Click Apply.


To configure a custom email service in the CLI:


```txt
config system email-server  
set server "smtp.example.com"  
set port 465  
set authenticate enable  
set username "fortigate"  
set password ***  
set security smtps  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/e9edf670f2ecff6ec686dfbb79a16d57237787ad6cc457a8fa9044099dae59c9.jpg)


The reply-to address for the source email is automatically set to DoNotReply@fortinet-notifications.com for all servers, including custom servers. For custom servers, if a username is configured, then MAIL FROM is set to the username, but if no username is configured, then MAIL FROM is the same as MAIL TO. You cannot customize the address when configuring a custom email server in the GUI or CLI. 

# Automation stitches

Automation stitches can be configured to send emails based on a variety of triggers, giving you control over the events that cause an alert, and who gets alerted. For more information, see Automation stitches on page 4155. 

In this example, the default mail service sends an email to two recipients when an Admin login failed event occurs or there is a configuration change. 

# To configure the automation stitch in the GUI:

1. On the root FortiGate, go to Security Fabric $>$ Automation and, on the Stitch tab, click Create New. 

2. Enter a name for the stitch, such as Admin Fail. 

3. Configure the trigger: 

a. Click Add Trigger. 

b. Click Create and select FortiOS Event Log. 

c. Enter a name for the trigger, such as Admin Fail. 

d. Click in the Event field, and in the slide out pane, search for and select Admin login failed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/3397095d601b8607d54ce78bc66849891e92deb3c87121c620b4175afa11dce2.jpg)


e. Click OK. 

f. Select the trigger in the list and click Apply. 

4. Configure the action: 

a. Click Add Action. 

b. Click Create and select Email. 

c. Configure the following settings: 

<table><tr><td>Name</td><td>Enter a name for the action, such as Admin Fail_email.</td></tr><tr><td>To</td><td>Enter the two email recipients&#x27; addresses, such as admin@example.com and manager@example.com.</td></tr><tr><td>Subject</td><td>Enter an subject, such as Admin log in failed.</td></tr><tr><td>Body</td><td>Edit as required. By default, the email body will include all the fields from the log event that triggered the stitch.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/e8ccc2cf677ceccd6339ab74333843395dd6b949200b1f4f9f20d6db20d0ba35.jpg)


d. Click OK. 

e. Select the action in the list and click Apply. 

5. Click OK. 

6. Create a second stitch with Configuration Change as the trigger, and an email action with a different subject line (such as Configuration Change Detected). 

# To configure the automation stitch in the CLI:

1. Create the automation triggers: 

```txt
config system automation-trigger edit "Admin Fail" set event-type event-log set logid 32002 next edit "Config Change" set event-type config-change next end 
```

2. Create automation actions to send the email messages: 

```batch
config system automation-action
edit "Admin Fail_email"
set action-type email
set email-to "admin@example.com" "manager@example.com"
set email-subject "Admin log in failed"
next
edit "Config Change_email"
set action-type email
set email-to "admin@example.com" "manager@example.com" 
```

```txt
set email-subject "Configuration Change Detected" next end 
```


3. Create the automation stitches:


```tcl
config system automation-stitch  
edit "Admin Fail"  
set trigger "Admin Fail"  
config actions  
edit 1  
set action "Admin Fail_email"  
set required enable  
next  
end  
next  
edit "Config Change"  
set trigger "Config Change"  
config actions  
edit 1  
set action "Config Change_email"  
set required enable  
next  
end  
next 
```

# Alert emails

When configuring an alert email, you can define the threshold when an issue becomes critical and requires attention. When the threshold is reached, an email is sent to up to three recipients on the configured schedule to notify them of the issue. 

Alert email messages can be configured in the CLI. For more information on the available CLI commands, see Configure alert email settings. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/a4c8445ca98e1cc318c83d3019f2c906ee5bdb80f29db57d7793387dc454d1f5.jpg)


Alert email messages (under config alertemail setting) cannot monitor and notify users of the current logging status or the status of the miglogd daemon. In the event that the miglogd daemon is unresponsive, alert email messages cannot be triggered. 

IPS, SSH, violation traffic, antivirus, and web filter logs are supported as triggers in automation stitches. For more information, see Event log category triggers on page 4187. 

In this example, the FortiGate is configured to send email messages to two addresses, admin@example.com and manager@example.com, every two minutes when multiple intrusions, administrator log in or out events, or configuration changes occur. 

# To configure an alert email:

```txt
config alertemail setting  
set username fortigate@example.com  
set mailto1 admin@example.com  
set mailto2 manager@example.com  
set filter-mode category  
set email-interval 2  
set IPS-logs enable  
set configuration-changes-logs enable  
set admin-login-logs enable  
end 
```

# Using configuration save mode

Administrators can use configuration save mode set to Manual to implement strict change control by requiring changes to be manually committed to the flash. To configure the setting in the GUI, go to System > Settings. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/390a2d65e88fe3d9f214eb683c24338f160fbbb503fbcab9eb4b7715cf296ae9.jpg)


When Configuration save mode is set to Automatic (default), configuration changes are automatically saved to both memory and flash. 

When Configuration save mode is set to Manual, configuration changes are saved to memory, but not to flash. The changes take effect immediately, but must be manually saved to flash. Unsaved changes are reverted when the device is rebooted. If Revert upon timeout is enabled, the system might be unresponsive for a short time after the configured timeout while it reverts the changes back to the previous save point. Prior to the timeout expiring, a pop-up warning gives you the option to postpone reverting the configuration by one minute, revert the configuration immediately, or save the configuration changes. 

In Manual mode, a warning is shown in the banner when there are unsaved changes. Click the warning to save, view, or revert the changes. When Reboot and revert changes is clicked, the system might be unresponsive for a short time while it reverts the changes back to the previous save point. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/13dd26054d058b630c2cb1b0986b71a18102140c03adbfdb33458d54dcaac243.jpg)


Clicking View Unsaved Changes opens a pane highlighting the changes that have not been committed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/52a1ea56ccc16610a78869559547fd1f483c7eff144566875d66f43c46ed4dc5.jpg)


This feature is also available in the CLI: 

```txt
config system global setcfg-save{automatic|manual|revert} setcfg-revert-timeout<integer> end #executecfg{reload|save} 
```

# Trusted platform module support

On supported FortiGate hardware devices, the Trusted Platform Module (TPM) can be used to protect your password and key against malicious software and phishing attacks. The dedicated module hardens the FortiGate by generating, storing, and authenticating cryptographic keys. To help prevent tampering, the chip is soldered on the motherboard to reduce the risk of data transaction interceptions from attackers. 

By default, the TPM is disabled. When enabling private data encryption, the FortiGate will generate a random master-encryption-password that encrypts sensitive data on the FortiGate using AES128-CBC. With the password, TPM generates a 2048-bit primary key to secure the master-encryption-password through RSA-2048 encryption. The master-encryption-password protects the data. The primary key protects the master-encryption-password. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/a21de62104c6abe41fee2b78613b86fe54e164a642c72d9b269bb4e67039e7b7.jpg)


# The TPM module does not encrypt the disk drive of eligible FortiGates.

The primary key binds the encrypted configuration file to a specific FortiGate unit and never leaves the TPM. When backing up the configuration, the TPM uses the primary key to encrypt the master-encryption-password in the configuration file. When restoring a configuration that includes a TPM protected master-encryption-password: 

l If TPM is disabled, then the configuration cannot be restored. 

l If TPM is enabled but has a different master-encryption-password than the configuration file, then the configuration cannot be restored. 

l If TPM is enabled and the master-encryption-password is the same in the configuration file, then the configuration can be restored. 

For information on backing up and restoring the configuration, see Configuration backups and reset on page 3952. 

Passwords and keys that can be encrypted by the master-encryption-key include: 

l Alert email user's password 

l BGP and other routing related configurations 

l External resource 

l FortiGuard proxy password 

l FortiToken/FortiToken Mobile’s seed 

l HA password 

l IPsec pre-shared key 

l Link Monitor, server side password 

l Local certificate's private key 

l Local, LDAP. RADIUS, FSSO, and other user category related passwords 

l Modem/PPPoE 

l NST password 

l NTP Password 

l SDN connector, server side password 

l SNMP 

l Wireless Security related password 

# To check if your FortiGate device has a TPM:

Verify all the following commands exist. Otherwise, the platform does not support it. 

```yaml
diagnose hardware test info List of test cases: bios:sysid bios: checksum bios:license bios: detect 
```

```txt
# diagnose hardware deviceinfo tpm  
TPM capability information of fixed properties:  
**********  
TPM_PT_FAMILY_INDICATOR: 2.0  
TPM_PT_LEVEL: 0  
TPM_PT_REVISION: 138  
TPM_PT_DAY_OF_YEAR: 8  
TPM_PT_YEAR: 2018  
TPM_PT_MANUFACTURER: NTC  
# diagnose hardware test tpm  
***************** Fortinet Hardware Test Report ***  
TPM  
TPM Device Detection. PASS  
***************** Fortinet Hardware Test PASSED ***  
# diagnose tpm  
get-property Get TPM properties. [Take 0-1 arg(s)]  
get-var-property Get TPM var properties.  
read-clock Read TPM internal clock.  
shutdown-prepare Prepare for TPM power cycle.  
selftest Perform self tests.  
generate-random-number Generate a 4-byte random number  
SHA-1 HASH a sequence of num with SHA-1 algo  
SHA-256 HASH a sequence of num with SHA-256 algo 
```


To enable TPM and input the master-encryption-password:


```txt
config system global set private-data-encryption enable   
end   
This operation will generate a random private data encryption key!   
Previous config files encrypted with the system default key cannot be restored after this operation!   
Do you want to continue? (y/n)y   
Private data encryption key generation succeeded! 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/6d121f947a0b573ebe24332276a7698806b92a3dbed4d89061e0e2fc86f33f90.jpg)


When enabling private-data-encryption the FortiGate will generate a random password itself. This increases security as the master-encryption-password is not known and cannot be stolen or leaked. 

As such, a configuration that is backed up while private-data-encryption is enabled cannot be restored when private-data-encryption is disabled or when private-dataencryption is re-enabled with a different random key. 

For FortiGates managed by FortiManager, refer to Verifying devices with private data encryption enabled in the FortiManager Administration Guide for steps on managing the FortiGate. 

# HA behavior

HA will form when both units have the basic matching HA required settings, including the HA group and HA password, regardless of whether private-data-encryption is enabled on both units before or after forming HA. 

If private-data-encryption is enabled separately before forming HA, the FortiGates will first form HA and then synchronize the private-data-encryption key after. Once both devices have the same private-dataencryption key, configurations are synchronized from the primary to the secondary. 

If private-data-encryption is enabled after the HA cluster is formed, then the primary unit will generate the random master-encryption-password. The password is synchronized from the primary to the secondary immediately after it is created. 

# Using the default certificate for HTTPS administrative access

By default, the FortiGate uses the certificate named Fortinet_GUI_Server for HTTPS administrative access. This certificate is generated and signed by the built-in Fortinet_CA_SSL certificate, which dynamically updates the SAN field of the Fortinet_GUI_Server certificate with the IP addresses of all interfaces enabled for HTTPS. After installing the Fortinet_CA_SSL CA certificate on a PC, administrators can access the FortiGate GUI through a browser without any warnings. 

# How the certificate works

The Fortinet_GUI_Server certificate is generated by the built-in certificate authority (CA) with the Fortinet_ CA_SSL certificate, which is unique to each FortiGate. This CA certificate is also used in SSL deep inspection. When the Fortinet_GUI_Server certificate is generated, the SAN (Subject Alternative Name) extension field is populated with the IP addresses of all physical and logical (VLAN, loopback, and so on) interfaces enabled for HTTPS. It is also populated with the management IP address whenever this field is an IP address and not an FQDN. If there are any changes to the IP addresses on the interface or management IP, the Fortinet_GUI_Server certificate is updated and regenerated with the new IP. If the Fortinet_CA_SSL certificate itself is updated, the Fortinet_GUI_Server certificate is regenerated. 

Because the root CA is not a public CA, the Fortinet_CA_SSL CA certificate must be installed in the trusted certificate store on the client PC in order for the trusted certificate chain to be recognized by a browser. This certificate can be downloaded from the FortiGate in several ways. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/1832fa2c3a9c23b6a6ddd51acb7ce9ce41afa4a32f884295bb551cb53a2aafdf.jpg)


The Fortinet_GUI_Server certificate can only be used for HTTPS administrative access. It cannot be used anywhere else. 

# Example

The HTTPS server certificate can be configured in the GUI or CLI. 

# To configure the HTTPS server certificate in the GUI:

1. On an administrative PC, log in to the FortiGate GUI and go to System $>$ Settings. 

2. In the Administration Settings section, set the HTTPS server certificate to Fortinet_GUI_Server. 

3. Download the Fortinet_CA_SSL certificate using one of the following methods: 

l On the System $>$ Settings page, click Download HTTPS CA certificate (below the HTTPS server certificate option). 

l Go to System $>$ Certificates. In the Local CA Certificate section, select Fortinet_CA_SSL, and click Download. 

l Go to Dashboard $>$ Status. In the Administrator widget, click Download HTTPS CA certificate. 

4. Install the certificate in the PC’s trusted certificate store. Refer to your OS documentation if needed. 

5. Reload the FortiGate GUI. The browser now trusts the certificate and does not display a certificate warning. 

6. If you are connecting to the FortiGate over DNAT or port forwarding, the certificate needs to add the NATed management IP into the SAN field so that the browser does not display a warning about an invalid CN. Configure the management IP in the global settings: 

```txt
config system global set management-ip <IP_address> end 
```

# To configure the HTTPS server certificate in the CLI:

1. Configure the HTTPS server certificate: 

```txt
config system global set admin-server-cert Fortinet_GUI服务器 end
```

2. Download the Fortinet_CA_SSL certificate on the administrative PC through TFTP: 

```txt
execute vpn certificate local export tftp Fortinet_CA_SSL cer <file_name> <server_IP> Done. 
```

# To verify the connection:

1. Access the FortiGate from a browser and verify the certificate information. For example, in Chrome: 

a. In the left side of the address bar, click the icon to view the site information. 

b. Click Certificate. 

c. Click the Details tab. 

d. Locate the Subject Alternative Name (SAN) field, and note the IP addresses that are listed (1.1.1.1). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/00670da236f8dfd95eeb1ea78c25976a5d5df5972321ea365fb34e917996d175.jpg)


e. Click OK. 

2. In FortiOS, change one of the interface addresses. In this example, the port11 address is changed from 1.1.1.1 to 3.3.3.3. 

3. Reload the browser and review the certificate information again. The IP 1.1.1.1 in the SAN field is updated to 3.3.3.3. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/fd1852eee59d6524c8877d6cf7af0749a40a8a39d42a7b8e011310c104e18421.jpg)


4. In FortiOS, go to System $>$ Certificates and double-click Fortinet_GUI_Server to view the Certificate Details. 

5. At the bottom of the pane, the X509v3 Subject Alternative Name field displays the IP addresses from the certificate. 

6. Verify the logs when the certificate is regenerated: 

```txt
execute log filter category 1  
# execute log display  
12 logs found.  
10 logs returned. 
```

```txt
1: date=2022-06-23 time=09:11:44 eventtime=1656000704674434910 tz=-0700" logid="0100022205"
type="event" subtype="system" level="information" vd="root" logdesc="Certificate succeed to auto-create" user="system" action="certificate-produce" status="successful" name="Fortinet_GUI_Server" msg="Successfully generated GUI management cert" 
```

```html
2: date=2022-06-23 time=09:11:44 eventtime=1656000704674432668 tz=-0700" logid="0101041986"
type="event" subtype="vpn" level="information" vd="root" logdesc="Certificate regenerated"
action="info" user="N/A" ui="forticron" name="Fortinet_GUI服务器" msg="A certificate is regenerated" cert-type="Local" status="success"
```

```txt
3: date=2022-06-23 time=09:11:31 eventtime=1656000691825397831 tz=-0700" logid="0100044547"
type="event" subtype="system" level="information" vd="root" logdesc="Object attribute
configured" user="admin" ui="ssh(172.16.200.254)" action="Edit" cfgtid=35782662
cfgpath="system.interface"cfgobj="port11"cfgattr="ip[1.1.1.1 255.255.255.0->3.3.3.3
255.255.255.0]" msg="Edit system.interface port11" 
```

# Configure TCP NPU session delay globally

The TCP NPU session delay can be applied globally, eliminating the need to set this command for each firewall policy. 

```txt
config system global set delay-tcp-npu-session {enable | disable} end 
```

This global setting is disabled by default. When it is disabled, if the host interface is busy, it is possible that the third TCP session establishment ACK received from the client is transmitted to the server after the data packets. When it is enabled, the packet order of the three-way handshake is guaranteed. 

A sniffer trace will display the following when the setting is disabled: 

```txt
# diagnose sniffer packet port1 'tcp' 6 0 a   
interfaces=[port1]   
filters=[tcp]   
2024-04-17 20:42:48.920621 port1 -- 172.16.200.55.45028 -> 10.1.100.11.80: syn 1844864123   
0x0000 8439 8ff2 9c30 000c 2960 1955 0800 4500 .9..0..)`U..E.   
0x0010 003c 868a 4000 4006 d1dd ac10 c837 0a01 <..@.@.....7..   
0x0020 640b afe4 0050 6df6 647b 0000 0000 a002 d....Pm.d{...   
0x0030 70bc 3f42 0000 0204 05a3 0402 080a 5026 p.?B.....P&   
0x0040 e2f1 0000 0000 0103 0307 .........   
2024-04-17 20:42:48.921391 port1 -- 10.1.100.11.80 -> 172.16.200.55.45028: syn 2427492278 ack   
1844864124   
OxOoOo OooC 296O 1955 8439 8ff2 9c3O 08Oo 45OO ..)`U.9...O..E.   
OxOoI OooC Oooo 4Ooo 3eO6 5a68 OaO1 64Ob ac1O ..<..@.@>Zh..d...   
OxOoOo c837 OooO afe4 9ObO 97b6 6df6 647c aO12 .7.P.....m.d|..   
OxOoOo T712D d861 Oooo O2o4 O576 O4O2 O8Oa 5O29 q..a.....v....P)   
OxOoAo eeO7 5O26 e2f1 O1O3 O3O7 ..P&....   
2024-04-17 2O:42:48.921586 port1 -- 172.16.200.55.45O28 -> 1O.1.1OO.11.8O: ack 2427492279   
OxOoOo 8439 8ff2 9c3O Oooo C 296O 1955 O8Oo 45OO ..9...O..)`U..E.   
OxOoI OooC 868b 4Oooo 4Ooo d1e4 ac1O c837 OaO1 ..4..@.@.....7..   
OxOoOo 64OB afe4 Oooo Sdf6 647c 9ObO 97b7 8OIO d....Pm.d|....   
OxOo3O OooE2 772e Oooo O1o1 O8OA 5O26 e2f1 5O29 ..w.....P&..P)   
OxOoAo eeO7 ..   
2024-04-17 2O:42:48.922499 port1 -- 1O.1.1OO.11.8O -> 172.16.2OO.55.45O28: ack 1844864277   
OxOoOo OooC 296O 1955 8439 8ff2 9c3O O8OO 45OO ..)`U.9...O..E.   
OxOoI OooC Oooo 3eO6 eObf OaO1 64Ob acIoo ..4y.@>....d...   
OxOo2o c837 Oooo afe4 9OBo 97b7 Sdf6 6515 8OIoo ..?P.....m.e... 
```

```txt
0x0030 00eb 768c 0000 0101 080a 5029 ee07 5026 ..v.....P)..P&   
0x0040 e2f1 
```

A sniffer trace will display the following when the setting is enabled: 

```txt
# diagnose sniffer packet port1 'tcp' 6 0 a   
interfaces=[port1]   
filters=[tcp]   
2024-04-17 20:37:11.440240 port1 -- 172.16.200.55.43672 -> 10.1.100.11.80: syn 780932462   
0x0000 8439 8ff2 9c30 000c 2960 1955 0800 4500 .9...0...)`U..E.   
0x0010 003c 8c31 4000 4006 cc36 ac10 c837 0a01 .<.1@.@...6...7...   
0x0020 640b aa98 0050 2e8c 156e 0000 0000 a002 d....P..n.....   
0x0030 70bc 1c99 0000 0204 05a3 0402 080a 5025 p.... ..P%   
0x0040 995f 0000 0000 0103 0307 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   
2024-04-17 20:37:11.440925 port1 -- 10.1.100.11.80 -> 172.16.200.55.43672: syn 3325091396 ack   
780932463   
OxOoo OooC 296O 1955 8439 8ff2 9c3o 08Oo 45Oo ...`U.9...O..E.   
OxOoo OooC 0o3c 0ooo 4OOo 3eO6 5a68 0aO1 64Ob ac1O ..<..@>.Zh..d...   
OxOoo C837 OooO aa98 c63o de44 2e8c 156f aO12 ..7.P...O.D...o..   
OxOoo OooC 712O 833c OooO 02O4 O576 O4O2 O8Oa 5O28 q..<....v....P(   
OxOoo A476 5O25 995f 01O3 O3O7 vP%._..   
2024-04-17 2O:37:11.441126 port1 -- 172.16.200.55.43672 -> 1O.1.1OO.11.8O: ack 3325O91397   
OxOoo OooC 8439 8ff2 9c3o 0ooo c 296O 1955 08Oo 45Oo ..9...O..)`U..E.   
OxOoo OooC 8o34 8c32 4OOo 4OO6 cc3d ac1O c837 OaO1 ..4.2@.@...=...7..   
OxOoo OooC 64OB aa98 OooO 2e8c 156f c63o de45 8OIO d....P...o.O.E..   
OxOoo OooE 22O9 OooO o1O1 O8OA 5O25 995f 5O28 ..".....P%._P(   
OxOoo a476 V   
2024-04-17 2O:37:11.441518 port1 -- 172.16.2OO.55.43672 -> 1O.1.1OO.11.8O: psh 780932463 ack   
3325O91397   
OxOoo O8439 8ff2 9c3o OooC 296O 1955 O8Oo 45Oo ..9...o..)`U..E..   
OxOoo OooC 8ooC 8c33 4OOo 4OO6 cba3 acI O c837 OaO1 ..3@.@...>..7..   
OxOoo OooC 64OB aa98 OooO 2e8c 156f c63o de45 8OIO d....P...o.O.E..   
OxOoo OooC OooE o1O1 O8OA a5O25 995f 5O28 ..".....P%._P(   
OxOoo a476 V   
2024-04-17 2O:37:11.441883 portl-- -10.1.1OO.11.8O-> 172.16.2OO.55.43672: ack 780932616   
OxOoo OooC 8ooC 296O 1955 8439 8ff2 9c3o O8OO 45OO ..U.9...o..E..   
OxOoo OooC 8o34 7a33 4OOo 3eO6 eO3c oAoI O6b acI O ..4z3@.@>..<..d...   
OxOoo C837 OooO aa98 c63o de45 2e8c I6OH OIO ..7.P...o.E....   
OxOoo OooB oI67 Oooo OIOI OIOI OIOI ...!g.....P(.vP% 
```

# Virtual Domains

Virtual Domains (VDOMs) are used to divide a FortiGate into two or more virtual units that function independently. VDOMs can provide separate security policies and, in NAT mode, completely separate configurations for routing and VPN services for each connected network. 

Multiple VDOMs can be created and managed as independent units in multi-VDOM mode. 

The number of FortiGate units is dependent on the FortiGate series and many FortiGate models support purchasing a license key to increase the maximum number. For example, 200 to 400 series FortiGates support 25 VDOMs while 500 to 900 series FortiGates support 50 VDOMs. Some exceptions may apply. 

The following topics provide an overview of VDOM concepts, topologies, best practices, and the general configurations involved when working with multi-VDOM mode: 

l VDOM overview on page 3542 

l General configurations on page 3547 

l Configuring global profiles on page 3556 

l Backing up and restoring configurations in multi-VDOM mode on page 3557 

The following topics provide examples of configuring VDOMs: 

l Inter-VDOM routing configuration example: Internet access on page 3561 

l Inter-VDOM routing configuration example: Partial-mesh VDOMs on page 3571 

# VDOM overview

The following sections provide conceptual information on VDOMs: 

l Multi-VDOM mode on page 3542 

l Global settings on page 3543 

l Global and per-VDOM resources on page 3543 

l Management VDOM on page 3543 

l VDOM types on page 3543 

l Administrator roles and views on page 3544 

l Inter-VDOM routing on page 3544 

The following sections provide information on methods of VDOM configuration: 

l Topologies on page 3545 

l Best practices on page 3546 

# Multi-VDOM mode

In multi-VDOM mode, the FortiGate can have multiple VDOMs that function as independent units. When multi-VDOM mode is first enabled, all VDOM configurations will move to the root VDOM by default. The root VDOM cannot be deleted, and remains in the configuration even if it is not processing any traffic. New VDOMs can be created, up to the VDOM limit allowable on your device. 

# Global settings

Global settings are configured outside of a VDOM. They effect the entire FortiGate, and include settings such as interfaces, firmware, DNS, some logging and sandboxing options, and so on. Global settings should only be changed by top level administrators. 

# Global and per-VDOM resources

Global and per-VDOM resources can be configured when the FortiGate is in multi-VDOM mode. Global resources apply to resources that are shared by the whole FortiGate, while per-VDOM resources are specific to each VDOM. 

By default, all per-VDOM resource settings are set to have no limits. This means that any single VDOM can use all of the FortiGate device's resources. This could deprive other VDOMs of the resources that they require, to the point that could be unable to function. We recommend setting maximum values on the resources that are vital to you. 

# Management VDOM

The management VDOM refers to the specific role that must be designated to one of the VDOMs. By default, the root VDOM is the management VDOM, and management-related services such as FortiGuard updates and other local out (self-originating) traffic such as logs to remote servers originate from the management VDOM. The management VDOM cannot be deleted. See Management VDOM on page 3548 for configuration details. 

# VDOM types

When a FortiGate is in multi-VDOM mode, a VDOM can be configured as an Admin, Traffic, or LAN extension type VDOM. 

When the VDOM type is set to Admin, the VDOM is used to administer and manage the FortiGate. Usually, the Admin VDOM resides in a management network which is only accessible by administrators. Global and VDOM administrators can log in to the FortiGate using SSH, HTTPS, and so on but traffic cannot pass through this Admin VDOM. A FortiGate does not need to have an Admin VDOM and, at most, there can only be one Admin VDOM per FortiGate. 

When VDOM type is set to Traffic, the VDOM can pass traffic like a regular firewall. Most VDOMs will be Traffic type VDOMs. Network interfaces on a Traffic VDOM can also enable SSH, HTTPS, and so on for administrative and management purposes. 

In general, an Admin VDOM has a subset of a Traffic VDOM’s capabilities. See Configure an administrative VDOM type on page 3551 for configuration details. 

A LAN extension mode VDOM allows a remote FortiGate to provide remote connectivity to a local FortiGate over a backhaul connection. It can only be configured in the CLI. See FortiGate LAN extension on page 912 for details. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/0941567b2d079e7d03d977cdec1091fc759cb8ff61ac6bc03cfe91e6cc22bfde.jpg)


FortiGate-VM supports having at least two VDOMs; one that supports an administrative VDOM and another that supports a traffic VDOM. 

# Administrator roles and views

When a FortiGate has been configured in multi-VDOM mode, the device can be managed by global administrators and per-VDOM administrators. Each type of administrator will have a different view of the GUI in multi-VDOM mode which corresponds to their role. 

# Global administrators

Global administrators have complete visibility and access because the scope of their role is to manage the entire physical FortiGate device. An example of a global administrator is an administrator working for a managed security services provider (MSSP) providing the FortiGate as a multi-tenant environment to its clients. 

When global administrators log into the GUI, from the VDOM: Global view they will see all pages for global settings shared between VDOMs, and VDOM-specific settings. 

To create a global administrator that has access to all VDOMs and access to global settings, it must be created at the global level and must use the super_admin administrator profile. 

See Administrator profiles on page 3454 and Local authentication on page 3418 for configuration details. 

# VDOM administrators

VDOM administrators will be unable to view global settings or VDOMs not assigned to them because the scope of their role is restricted to managing specific VDOMs only. An example of a VDOM administrator is the administrator working for a company which is a client, or tenant, of an MSSP’s multi-tenant FortiGate. 

When VDOM administrators log into the GUI, from the VDOM:<VDOM> view they will see pages for settings specific to the VDOM they have been configured to administer such as interfaces, routes, firewall policies, and security profiles. 

See Create per-VDOM administrators on page 3551 for configuration details. 

# Inter-VDOM routing

VDOM links are virtual interfaces that allow VDOMs to communicate internally without using additional physical interfaces. A VDOM link contains a pair of interfaces, each one connected to a VDOM to form each end of the inter-VDOM connection. Inter-VDOM routing can be configured in order to communicate between one VDOM to another. 

When VDOMs are configured on your FortiGate unit, configuring inter-VDOM routing and VDOM links is similar to creating a VLAN interface. VDOM links can be managed in either the CLI or in the network interface list in the GUI. 

See Inter-VDOM routing configuration example: Internet access on page 3561 for more information. 

# Topologies

These are the main configuration types in multi-VDOM mode: 


Independent VDOMs


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/090714f812c03ecfabdbf0e51e8785a31363b610688ae5effabc0b95f7688792.jpg)


Multiple, completely separate VDOMs are created. Any VDOM can be the management VDOM, as long as it has Internet access to connect to FortiGuard services and other management resources. There are no inter-VDOM links, and each VDOM is independently managed. 


Internet access VDOM


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/cac37b0e432cb6d3b3611c1fddc75149dcd1334845770b84b6bfb0e1f14348dd.jpg)


In the Internet access VDOM configuration, Internet access is provided primarily by a single VDOM; for example, the management VDOM (depicted as root VDOM in the preceding diagram). Each tenant connects to the management VDOM via an inter-VDOM link. The management VDOM has complete control over Internet access, including the types of traffic that are allowed in both directions. This can improve security, as there is only one point of ingress and egress. 

There is no communication between the other VDOMs. 


Meshed VDOMs


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/e638cf0c3df90166665a545446b1ba220b1544b804e8c1c9f1430f99253f5040.jpg)


VDOMs can communicate with inter-VDOM links. In full-mesh configurations, all the VDOMs are interconnected. In partial-mesh configurations, only some of the VDOMs are interconnected. 

In this configuration, inter-vdom links between tenants are created by the global administrator, but each tenant controls the firewall policies to allow access to other tenants. 

See Inter-VDOM routing on page 3553 and Inter-VDOM routing configuration example: Internet access on page 3561 for configuration details. 


Administrative VDOM on a management network


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/cf920199290ebdd006e6e3acc9b3603a0c9904a8ebf28fe9eb15d5b6b98f6132.jpg)


The administrative VDOM type can be used to limit administrative access to the FortiGate using SSH, HTTPS and so on to administrators working from a management network. Administrators may be limited to management settings or may have global privileges to access other VDOMs. The user or tenant network (depicted as Network A in the diagram) uses a traffic type VDOM, which allows traffic to pass through it like a regular firewall and allows configuration of firewall-related settings. This configuration can improve security if the management network is a closed network and administrative access is not enabled on any interfaces on the traffic VDOM. 

# Best practices

VDOMs can provide separate firewall policies and, in NAT mode, completely separate configurations for routing and VPN services for each connected network or organization. This section provides a list of best practices for configuring VDOMs. 

# Per-VDOM resource setting

All per-VDOM resource settings are set to no limit by default. To ensure proper functionality of all VDOMs, it is recommended that you set some maximum values for the most vital resources. See Global and per-VDOM resources on page 3549 for configuration details. 

# Virtual domains in NAT mode

Once the virtual domains have been enabled and one or more VDOMs have been created, they must be configured. The following steps provide a general overview of the configuration process. 

# To configure VDOMs:

1. Change the management virtual domain. 

2. Configure FortiGate interfaces for your VDOMs in NAT mode. 

3. Configure VDOM routing. 

4. Configure security policies for VDOMs in NAT mode. 

5. Configure UTM profiles for VDOMs in NAT mode. 

6. Test the configuration. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/203565e30d9ff66ce91ff604522dc0c7067a446f772b7fba6807105ed490530f.jpg)


While you may not require all of the steps for your network topology, it is recommended that you perform them in the order given. 

See General configurations on page 3547 for configuration details. 

# Virtual clustering

Virtual clustering is an extension of FGCP HA that provides failover protection between two instances of one or more VDOMs operating on two FortiGates that are in a virtual cluster. A standard virtual cluster consists of FortiGates that are operating in active-passive HA mode with multiple VDOMs enabled. See HA virtual cluster setup on page 3615 for more details. 

Typically, virtual clustering is configured with override enabled and uses device priorities to distribute traffic between the primary and secondary FortiGates. 

If you decide to disable override for clustering, as a result of persistent renegotiating, you should disable it for both cluster units. 

# General configurations

VDOMs can be configured in the GUI and the CLI. To ensure that no VDOMs are accidentally configured in the CLI, prompts can be enabled. These prompts will display to ask for confirmation that the VDOM is meant to be configured in the CLI. 

# To configure confirmation prompts:

```txt
config system global set edit-vdom-prompt enable end 
```

The following topics provide information on general VDOM configurations: 

l Enable multi-VDOM mode on page 3548 

l Management VDOM on page 3548 

l Global and per-VDOM resources on page 3549 

l Create per-VDOM administrators on page 3551 

l Configure an administrative VDOM type on page 3551 

l Assign interfaces to a VDOM on page 3552 

l Inter-VDOM routing on page 3553 

l Allow FortiGuard services and updates to initiate from a traffic VDOM on page 3554 

# Enable multi-VDOM mode

Enable multi-VDOM mode and create the VDOMs in the GUI and CLI. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/8b2234ab94d8ea04726c801478e2e339ea76022a93cb26a21a561245a8e0e0c5.jpg)


On FortiGate 90 series models and lower, VDOMs can only be enabled using the CLI. 

# To enable VDOMs in the GUI:

1. Go to System $>$ Settings. 

2. In the System Operation Settings sections, enable Virtual Domains. 

3. Click OK. 

# To enable VDOMs in the CLI:

```txt
config system global set vdom-mode multi-vdom end 
```

You will be logged out of the device when the VDOM mode is enabled. 

# Management VDOM

By default, the management VDOM is root. The management VDOM can be manually assigned from the GUI or the CLI. 

# To assign the management VDOM in the GUI:

1. In the Global VDOM, go to System $>$ VDOM. 

2. Select the VDOM you want to assign as the management VDOM. 

3. Click Switch Management. 

4. Click OK. 

# To assign the management VDOM in the CLI:

```txt
config global config system global set management-vdom <vdom> end end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/7c27b4a737916dbc756912d3e04705b1e939f269d73b14d7fddca6c97f20f93a.jpg)


Only one management VDOM can exist at a time. It is strongly recommended that the management VDOM have Internet access otherwise management-related services, such as FortiGuard updates and queries, will not work. 

# Global and per-VDOM resources

Global resources apply to resources that are shared by the whole FortiGate, while per-VDOM resources are specific to each VDOM. 

# To configure global resources:

1. In the Global VDOM, go to System $>$ Global Resources. 

2. Enable the resource's override in the Override Maximum column, then enter the override value. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/7cc3f15bbe8d373c4771572da7f637aef2ad49348f11cba36281b403ac0ca251.jpg)


3. Click Apply. 

To reset all of the override values, click Reset All. 

# To configure per-VDOM resources:

1. In the Global VDOM, go to System $>$ VDOM. 

2. Select the VDOM whose resources need to be configured and click Edit. 

3. Enable the resource's override in the Override Maximum column, then enter the override value. 

4. Optionally, enter a value in the Guaranteed column. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/48454c5d1bc2529e2e1954f7aa226b8a77837be6bfa6056e7cc04c0600827043.jpg)


5. Click OK. 

To reset all of the override values, click Reset All. 

# Create per-VDOM administrators

Per-VDOM administrators can be created that can access only the administrative or traffic VDOM. These administrators must use either the prof_admin administrator profile, or a custom profile. 

A per-VDOM administrator can only access the FortiGate through a network interface that is assigned to the VDOM that they are assigned to. The interface must also be configured to allow management access. They can also connect to the FortiGate using the console port. 

To assign an administrator to multiple VDOMs, they must be created at the global level. When creating an administrator at the VDOM level, the super_admin administrator profile cannot be used. 

# To create a per-VDOM administrator in the GUI:

1. On the FortiGate, connect to the Global VDOM. 

2. Go to System $>$ Administrators and click Create New $>$ Administrator. 

3. Fill in the required information, setting the Type as Local User. 

4. In the Virtual Domains field, add the VDOM that the administrator will be assigned to, and if necessary, remove the other VDOM from the list. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/ed3b76b876590f09433fee210239882fc32c8260b32126353521245e90dde7fd.jpg)


5. Click OK. 

# To create a per-VDOM administrator using the CLI:

```txt
config global
config system admin
edit <name>
set vdom <VDOM_name>
set password <password>
set accprofile <admin_profile>
...
next
end
end 
```

# Configure an administrative VDOM type

Individual VDOMs can be configured as an administrative type in multi-VDOM mode. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/2105c02b87c5cdb80964fa9f8f1eb55254655cd66d8f93d98752be03b084136c.jpg)


Only one administrative VDOM can exist at a time and cannot be set on a FortiWifi. A VDOM cannot be an administrative type and in transparent mode at the same time. 

# To configure an administrative VDOM in the GUI:

1. Go to System $>$ VDOM. 

2. Click Create New. 

3. Enter a Virtual Domain name and set the Type to Admin. 

4. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/ec61783f7a237612b408930a008c0fd08f21a5b8a9219d84da2269963676690a.jpg)


5. Click OK in the confirmation pane. The administrative VDOM is created. 

# To configure the VDOM type in the CLI:

```txt
config system settings set vdom-type {traffic | admin} end 
```

# Assign interfaces to a VDOM

An interface can only be assigned to one of the VDOMs. An interface cannot be moved if it is referenced in an existing configuration. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/09b6ba6787f074f7b7f5a06ad667c5b78308bb95b79cf3765c9a30c295cbcae6.jpg)


In the GUI, the interface list Ref. column shows if the interface is referenced in an existing configuration, and allows you to quickly access and edit those references. 

# To assign an interface to a VDOM in the GUI:

1. In the Global VDOM, go to Network $>$ Interfaces. 

2. Select the interface that will be assigned to a VDOM and click Edit. 

3. Select the VDOM that the interface will be assigned to from the Virtual Domain list. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/eecae6d2afd10bb4e721c7da6816931bfc90cf8e40b378a93558a0d90c4d352e.jpg)


4. Click OK. 

To assign an interface to a VDOM using the CLI: 

```ruby
config global
config system interface
edit <interface>
set vdom <VDOM_name>
next
end
end 
```

# Inter-VDOM routing

VDOM links allow VDOMs to communicate internally without using additional physical interfaces. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/6e7d72e64a7e7a51f386556197079e230143472aedb8e566b1c393114c79e5e3.jpg)


A VDOM link cannot share the same name as a VDOM. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/2af3b5e98d3e0fc473f9fc9763ca43c15862f90864e472eec729e4cb9045a064.jpg)


VDOM link does not support traffic offload. If you want to use traffic offload, use NPU-VDOM-LINK. See Configuring inter-VDOM link acceleration with NP6 processors in the Hardware Acceleration guide for details. 

# To configure a VDOM link in the GUI:

1. In the Global VDOM, go to Network $>$ Interfaces. 

2. Click Create New $>$ VDOM Link. 

3. Configure the fields, including the Name, Virtual Domain, IP information, Administrative Access, and so on, then click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/853cca4659d61d692f2bfd0c555d7747ac1588b93997197f044c5dcae722ab65.jpg)


By default, VDOM links are created as point-to-point (ppp) links. If required, the link type can be changed in the CLI. 

For example, when running OSPF in IPv6, a link-local address is required in order to communicate with OSPF neighbors. For a VDOM link to obtain a link-local address, its type must be set to ethernet. 


To configure a VDOM link in the CLI:


```tcl
config global
config system vdom-link
edit "<vdom-link-name>";
set type {ppp | ethernet}
next
end
config system interface
edit "<vdom-link-name0>";
set vdom "<VDOM Name>";
set type vdom-link
next
edit "<vdom-link-name1>";
set vdom "<VDOM Name>";
set type vdom-link
next
end
end 
```

# To delete a VDOM link in the GUI:

1. In the Global VDOM, go to Network $>$ Interfaces. 

2. Select a VDOM Link and click Delete. 


To delete a VDOM link in the CLI:


```txt
config global config system vdom-link delete <VDOM-LINK-Name> end end 
```

# Allow FortiGuard services and updates to initiate from a traffic VDOM

In multi-VDOM mode, users can choose from which VDOM FortiGuard services and updates are initiated from, instead of being locked to the management VDOM. This allows deployment scenarios where the management VDOM resides in a closed management network. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/d389892c11a36bef605b672f7b877ccc8b472f22760814b2833da9b1bc0a837e.jpg)


When the management VDOM resides in a closed network, it does not have internet access. FortiGuard services (FortiGuard updates, web filters, DNS proxy, DDNS, and so on) must be configured in a VDOM with Internet access in order to work. Therefore, in the example above, change the FortiGuard settings to initiate from the root VDOM. 

# To configure FortiGuard services on a traffic VDOM:

1. Set up a traffic VDOM for FortiGuard services: 

```txt
config global config system fortiguard set vdom "root" end end 
```

2. Ensure the traffic VDOM has the correct gateway to reach the internet: 

```txt
config vdom  
edit root  
config router static  
edit 1  
set gateway 172.16.200.254  
set device "wan1"  
next  
end  
next  
end 
```

3. Configure the DNS servers to ensure the FortiGuard services can resolve the server name through the traffic VDOM: 

```txt
config vdom  
edit root  
config system vdom-dns  
set vdom-dns enable  
set primary 208.91.112.53  
set secondary 208.91.112.52  
end  
next  
end 
```

# Configuring global profiles

Global profiles can be configured globally across multiple VDOMs, even when multi-VDOM mode is disabled. When used in multi-VDOM mode, some or all profiles may be commonly-shared across VDOMs. Global profiles are available as read-only for VDOM-level administrators and can only be edited or deleted from within the global settings. The name for any global profile must begin with g- for identification. Each security feature has at least one default global profile, available for all VDOMs to use. 

Some security profile features, such as URL filters under web-filter, are not available for use in a global profile. 

External feeds also support global profile setting by specifying the g- prefix. When the FortiGate is in multi-VDOM mode, a global external feed will connect to the feed through one of the management VDOM’s interfaces. A per-VDOM external feed will connect to the feed through the specific VDOM’s interfaces. 

In a non-VDOM setup, a profile with a $g -$ prefix is accepted and, when created, is applied in the root VDOM. If the FortiGate is changed to multi-VDOM mode, the g- profile will automatically be moved to the global VDOM. 

The following examples demonstrate configuring and editing Web Filter global security profiles. Similarly, you can view, edit, and configure other global security profiles for Antivirus, Application Control, Intrusion Prevention, and File Filter. 

# To configure a global security profile:

1. Go to Security Profile $>$ Web Filter. 

2. Click Create new. 

3. Enter any suitable name that begins with g- and configure the web-filter settings required. 

4. Click OK. This global web-filter is now available to be used in different VDOMs as required. 

# To view and edit a global security profile:

1. In the Global VDOM, go to Security Profiles $>$ Web Filter. The names of the global web-filter security profile begins with $g \cdot$ - for identification. 

2. Select the default global web-filter profile named $g$ -default and click Edit. 

3. Under FortiGuard Category Based Filter select Drug Abuse and set the Action to Block. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/4b389631c700cecccda8079633c5097ee26086ed637ecdd901c2430e2490ef17.jpg)



4. Click OK.


# Backing up and restoring configurations in multi-VDOM mode

When a FortiGate is in multi-VDOM mode, the configuration can be backed up or restored using the GUI or the CLI. Back up and restoration permissions depend on the VDOM administrator when in multi-VDOM mode: 

l A global super_admin can back up and restore the global configuration or the configuration of a specific VDOM. 

l A VDOM administrator of one VDOM can only back up and restore the configuration of the current VDOM. 

l A VDOM administrator of multiple VDOMs can back up and restore the configuration of multiple VDOMs. 

# To back up the configuration using the GUI:

1. Click on the user name in the upper right-hand corner of the screen and select Configuration $>$ Backup. 

2. Select VDOM for the Scope. The VDOM dropdown menu is displayed. 

3. Select the VDOM you want to back up. 

4. Direct the backup to your Local PC or to a USB Disk. 

5. Enable Encryption. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/2bc40ce0cf0c799b3cfeb7153760c38089c86321e5d30008ccaaa8da5df070ae.jpg)


This is recommended to secure your backup configurations and prevent unauthorized parties from reloading your configuration. 

6. Enter a password, and enter it again to confirm it. This password will be required to restore the configuration. 

7. Click OK. 

8. When prompted, select a location on the PC or USB disk to save the configuration file. The configuration file will have a .conf extension. 

# To restore the FortiGate configuration using the GUI:

1. Click on the user name in the upper right-hand corner of the screen and select Configuration $>$ Restore. 

2. Select VDOM for the Scope. The VDOM dropdown menu is displayed. 

3. Select the VDOM that you want to restore the configuration for. 

4. Identify the source of the configuration file to be restored: your Local PC or a USB Disk. The USB Disk option will not be available if no USB drive is inserted in the USB port. You can restore from the FortiManager using the CLI. 

5. Click Upload, locate the configuration file, and click Open. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/5e4fff699618c3660b51a14a2d9fca34c884340f5622d1148136e25ae83f7e1f.jpg)


Confirm that the configuration file you are uploading is for the same VDOM selected from the dropdown menu. 

6. Enter the password if required. 

7. Click OK. 

# Backing up configurations in the CLI

Configuration backups can be performed in the CLI using the execute backup commands. If you are backing up a VDOM configuration instead of the global configuration, first enter the commands: 

```txt
config vdom edit <vdom_name> 
```

Configurations can be backed up in FortiOS and YAML format. 

Configuration files can be backed up to various locations depending on the command: 

l flash: Backup the configuration file to the flash drive. 

l ftp: Backup the configuration file to an FTP server. 

l sftp: Backup the configuration file to a SFTP server. 

l tftp: Backup the configuration file to a TFTP server. 

l usb: Backup the configuration file to an external USB drive. 

<table><tr><td>Command</td><td>Description</td></tr><tr><td># execute backup config</td><td>Back up the configuration in FortiOS format. 
Backup your configuration file to: 
• flash 
• ftp 
• sftp 
• tftp 
• usb</td></tr><tr><td># execute backup full-config</td><td>Backup the configuration, including backups of default configuration settings. 
Backup your configuration file to: 
• ftp 
• sftp 
• tftp 
• usb</td></tr><tr><td># execute backup yaml-config</td><td>Backup the configuration in YAML format. 
Backup your configuration file to: 
• ftp 
• tftp</td></tr></table>

# To back up the configuration in FortiOS format using the CLI:

For FTP, note that port number and username are optional depending on the FTP site: 

```tcl
config vdom  
edit <vdom_name>  
execute backup config ftp <backup Filename> <ftp_server>[<:ftp_port>] [<user_name>]  
[<password>] [<backup_password>] 
```

or for TFTP: 

```txt
config vdom
edit <vdom_name>
    execute backup config tftp <backup Filename> <tftp_servers> [<backup_password>] 
```

or for SFTP: 

```txt
config vdom  
edit <vdom_name>  
execute backup config sftp <backup Filename> <sftp_server>[<sftp_port>] <user> <password>  
[<backup_password>] 
```

or for an external USB: 

```txt
config vdom
edit <vdom_name>
    execute backup config usb <backup_password> [<backup_password>] 
```

# To back up the configuration in YAML format using the CLI:

For FTP: 

```txt
config vdom  
edit <vdom_name>  
execute backup yaml-config ftp <file_path> <ftp_server>[<:port>] [<user_name>] [<FTP password>] 
```

or for TFTP: 

```txt
config vdom
edit <vdom_name>
    execute backup.yaml-config tftp <file_path> <tftp_server> 
```

# Restoring configurations in the CLI

Restoring configurations can be performed in the CLI using the execute restore command. If you are restoring a VDOM configuration instead of the global configuration, first enter the commands: 

```txt
config vdom edit <vdom_name> 
```

When restoring a VDOM configuration, ensure that the configuration file is for the correct VDOM specified. 

<table><tr><td>Command</td><td>Description</td></tr><tr><td># execute restore config</td><td>Restore a configuration that is in FortiOS or YAML format.Configurations can be loaded from:· dhcp: Load the configuration though DHCP· flash: Load the configuration file from flash to firewall.· ftp: Load the configuration file from an FTP server.· tftp: Load the configuration from a TFTP server.· usb: Load the configuration file from an external USB disk to firewall.</td></tr></table>

# To restore the FortiGate configuration in FortiOS or YAML format using the CLI:

For FTP, note that port number and username are optional depending on the FTP site: 

```txt
config vdom  
edit <vdom_name>  
execute restore config ftp <file_path> <ftp_server>[<:port>] [<user_name>] [<FTP password>] [<password>] 
```

or for TFTP: 

```txt
edit <vdom_name>
    execute restore config tftp <file_name> <tftp_server> [<password>] 
```

or for DHCP: 

```yaml
config vdom
edit <vdom_name>
    execute restore config dhcp <port> [<VLAN_ID>] 
```


or for flash:


```txt
config vdom
edit <vdom_name>
    execute restore config flash <revision_ID> 
```


or for an external USB:


```txt
config vdom
edit <vdom_name>
execute restore config usb <file_name> [<password>] 
```

# Inter-VDOM routing configuration example: Internet access

This example shows how to configure a FortiGate unit to use inter-VDOM routing to route outgoing traffic from individual VDOMs to a root VDOM with Internet access. See Inter-VDOM routing on page 3553 for more information. 

Two departments of a company, Accounting and Sales, are connected to one FortiGate. The company uses a single ISP to connect to the Internet. This is an example of the Internet access configuration. See Topologies on page 3545 for details. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/bc09fa673eac248c3d4e0e695bcb8192407249ef571f3e80642c1324fff60310.jpg)


This example assumes that the interfaces of the FortiGate have already been configured with the IP addresses depicted in the preceding diagram. 

# General steps for this example

This example includes the following general steps. We recommend following the steps in the order below: 

1. Enable multi-VDOM mode and create the VDOMs on page 3562 

2. Assign interfaces to VDOMs on page 3562 

3. Configure the VDOM links on page 3563 

4. Configure inter-VDOM routing on page 3564 

5. Configure the firewall policies on page 3565 

6. Test the configuration on page 3567 

This example demonstrates how to configure these steps first using the GUI and then, at the end of the section, using the CLI. See Configuration with the CLI on page 3567 for details. 

# Enable multi-VDOM mode and create the VDOMs

Create the Accounting and Sales VDOMs. 

# To enable VDOMs in the GUI:

1. Go to System $>$ Settings. 

2. In the System Operation Settings section, enable Virtual Domains. 

3. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/c48686f81ff6fb19b624118b7fdd7697c29b56e7d9ec8e15a6aa5f8b0232ce40.jpg)


On FortiGate 90 series models and lower, VDOMs can only be enabled using the CLI. 

# To create the Sales and Accounting VDOMs in the GUI:

1. In the Global VDOM, go to System $>$ VDOM. 

2. Click Create New. 

3. In the Virtual Domain field, enter Sales. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/a7d7592a23a582605f198e30d582bb974a3d218280193dfe089ad3b6bc1d54d2.jpg)


4. If required, set the NGFW Mode. If the NGFW Mode is Profile-based, Central SNAT can be enabled. 

5. Click OK to create the VDOM. 

6. Repeat the above steps for Accounting. 

# Assign interfaces to VDOMs

This example uses three interfaces on the FortiGate unit: port2 (AccountingLocal), port3 (SalesLocal), and port1 (WAN). Port2 and port3 interfaces each have a department’s network connected. Port1 is for all traffic to and from the Internet and uses DHCP to configure its IP address, which is common with many ISPs. 

# To assign interfaces to VDOMs in the GUI:

1. In the Global VDOM, go to Network $>$ Interfaces. 

2. Select port2 and click Edit. 

3. From the Virtual domain list, select Accounting. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/71bf18361f1cf33158366acbec56842c158f2513fc8d95b384a5c2bf6be177ac.jpg)


4. Click OK. 

5. Repeat the preceding steps to assign port3 to the Sales VDOM. 

6. Repeat the preceding steps to assign port1 to the root VDOM. 

# Configure the VDOM links

To complete the connection between each VDOM and the management VDOM, add the two VDOM links. One pair is the Accounting – management link and the other is the Sales – management link. Each side of these links will be assigned IP addresses since they will be handy in configuring inter-VDOM routing in the next step. 

# To configure the Accounting and management VDOM link in the GUI:

1. In the Global VDOM, go to Network $>$ Interfaces. 

2. Select Create New $>$ VDOM Link. 

3. Enter the following information: 

<table><tr><td>Name</td><td>AccountVlnk</td></tr><tr><td>Interface 0</td><td></td></tr><tr><td>Virtual Domain</td><td>Accounting</td></tr><tr><td>IP/Netmask</td><td>11.11.11.2/255.255.255.252</td></tr><tr><td>Administrative Access</td><td>HTTPS, PING, SSH</td></tr><tr><td>Comment</td><td>Accounting side of the VDOM link</td></tr><tr><td>Interface 1</td><td></td></tr><tr><td>Virtual Domain</td><td>root</td></tr><tr><td>IP/Netmask</td><td>11.11.11.1/255.255.255.252</td></tr><tr><td>Administrative Access</td><td>HTTPS, PING, SSH</td></tr><tr><td>Comment</td><td>Management side of the VDOM link</td></tr></table>

4. Click OK. 

# To configure the Sales and management VDOM link in the GUI:

1. In the Global VDOM, go to Network $>$ Interfaces. 

2. Select Create New $>$ VDOM link. 

3. Enter the following information: 

<table><tr><td>Name</td><td>SalesVlnk</td></tr><tr><td colspan="2">Interface 0</td></tr><tr><td>Virtual Domain</td><td>Sales</td></tr><tr><td>IP/Netmask</td><td>12.12.12.2/255.255.255.252</td></tr><tr><td>Administrative Access</td><td>HTTPS, PING, SSH</td></tr><tr><td>Comment</td><td>Accounting side of the VDOM link</td></tr><tr><td colspan="2">Interface 1</td></tr><tr><td>Virtual Domain</td><td>root</td></tr><tr><td>IP/Netmask</td><td>12.12.12.1/255.255.255.252</td></tr><tr><td>Administrative Access</td><td>HTTPS, PING, SSH</td></tr><tr><td>Comment</td><td>Management side of the VDOM link</td></tr></table>

4. Click OK. 

# Configure inter-VDOM routing

A default static route can be configured on each VDOM to provide Internet access. In other words, this static route would provide inter-VDOM routing between each department VDOM and the root VDOM. 

For this static route, these settings are used: 

l Default Gateway: IP address of the management side of the VDOM link 

l Accounting VDOM: 11.11.11.1 

l Sales VDOM: 12.12.12.1 

l Interface: Interface on the department VDOM side of the VDOM link 

l Accounting VDOM: AccountVlnk0 

l Sales VDOM: SalesVlnk0 

l IP address: 0.0.0.0/0.0.0.0 (default) 

# To configure the default static route to the Internet in the Accounting VDOM:

1. In the Accounting VDOM, go to Network $>$ Static Routes. 

2. Click on Create New and select the version you need. 

3. Enter the following information: 

<table><tr><td>Destination</td><td>Subnet</td></tr><tr><td>IP address</td><td>0.0.0.0/0.0.0.0</td></tr><tr><td>Gateway</td><td>11.11.11.1</td></tr><tr><td>Interface</td><td>AccountVlink0</td></tr><tr><td>Administrative Distance</td><td>10</td></tr></table>

4. Click OK. 

# To configure the default static route to the Internet in the Sales VDOM:

1. In the Sales VDOM, go to Network $>$ Static Routes. 

2. Click on Create New and select the version you need. 

3. Enter the following information: 

<table><tr><td>Destination</td><td>Subnet</td></tr><tr><td>IP address</td><td>0.0.0.0/0.0.0.0</td></tr><tr><td>Gateway</td><td>12.12.12.1</td></tr><tr><td>Interface</td><td>SalesVlink0</td></tr><tr><td>Administrative Distance</td><td>10</td></tr></table>

4. Click OK. 

# Configure the firewall policies

With the VDOMs, physical interfaces, VDOM links, and static routes configured, the firewall must now be configured to allow the proper traffic. Firewalls are configured per-VDOM, and firewall objects and routes must be created for each VDOM separately. 

# To configure the firewall policies from AccountingLocal to Internet in the GUI:

1. In the Accounting VDOM, go to Policy & Objects $>$ Firewall Policy. 

2. Click Create New. 

3. Enter the following information: 

<table><tr><td>Name</td><td>Account-Local-to-Management</td></tr><tr><td>Incoming Interface</td><td>port2</td></tr><tr><td>Outgoing Interface</td><td>AccountVInk0</td></tr><tr><td>Source</td><td>All</td></tr><tr><td>Destination</td><td>All</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>NAT</td><td>enabled</td></tr></table>

4. Click OK. 

5. In the root VDOM, go to Policy & Objects $>$ Firewall Policy. 

6. Click Create New. 

7. Enter the following information: 

<table><tr><td>Name</td><td>Account-VDOM-to-Internet</td></tr><tr><td>Incoming Interface</td><td>AccountVlnk1</td></tr><tr><td>Outgoing Interface</td><td>port1</td></tr><tr><td>Source</td><td>All</td></tr><tr><td>Destination</td><td>All</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>NAT</td><td>enabled</td></tr></table>

8. Click OK. 

# To configure the firewall policies from SalesLocal to Internet in the GUI:

1. In the Sales VDOM, go to Policy & Objects $>$ Firewall Policy. 

2. Click Create New. 

3. Enter the following information: 

<table><tr><td>Name</td><td>Sales-Local-to-Management</td></tr><tr><td>Incoming Interface</td><td>port3</td></tr><tr><td>Outgoing Interface</td><td>SalesVlnk0</td></tr><tr><td>Source</td><td>All</td></tr><tr><td>Destination</td><td>All</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

NAT enabled 

4. Click OK. 

5. In the root VDOM, go to Policy & Objects $>$ Firewall Policy. 

6. Click Create New. 

7. Enter the following information: 

<table><tr><td>Name</td><td>Sales-VDOM-to-Internet</td></tr><tr><td>Incoming Interface</td><td>SalesVlnk1</td></tr><tr><td>Outgoing Interface</td><td>port1</td></tr><tr><td>Source</td><td>All</td></tr><tr><td>Destination</td><td>All</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>NAT</td><td>enabled</td></tr></table>

# 8. Click OK.

# Test the configuration

When the inter-VDOM routing has been configured, test the configuration to confirm proper operation. Testing connectivity ensures that physical networking connections, FortiGate unit interface configurations, and firewall policies are properly configured. 

The easiest way to test connectivity is to use the ping and traceroute commands on hosts in the Accounting and Sales networks, respectively, to confirm the connectivity of different routes on the network. Test connectivity with hosts connected to port2 (AccountingLocal) in the Accounting VDOM to the internet and hosts connected to port3 (SalesLocal) in the Sales VDOM to the internet. 

# Configuration with the CLI

The example can also be configured in the CLI. 

# To configure inter-VDOM routing in the CLI:

1. Enable multi-VDOM mode: 

```txt
config system global set vdom-mode multi-vdom end 
```

You will be logged out of the device when VDOM mode is enabled. 

2. Create the Sales and Accounting VDOMs: 

```txt
config vdom  
edit Accounting  
next  
edit Sales  
next  
end 
```

3. Assign interfaces to the VDOMs: 

```tcl
config global
config system interface
edit port2
set vdom Accounting
next
edit port3
set vdom Sales
next
edit port1
set vdom root
next
end
end 
```

4. Configure the Accounting and management VDOM link: 

```tcl
config global
config system vdom-link
edit AccountV1nk
next
end
config system interface
edit AccountV1nk0
set vdom Accounting
set ip 11.11.11.2 255.255.255.252
set allowaccess https ping ssh
set description "Accounting side of the VDOM link"
next
edit AccountV1nk1
set vdom root
set ip 11.11.11.1 255.255.255.252
set allowaccess https ping ssh
set description "Management side of the VDOM link"
next
end 
```

5. Configure the Sales and management VDOM link: 

```txt
config global
config system vdom-link
edit SalesVlnk
next 
```

```txt
end   
config system interface edit SalesVlnk0 set vdom Sales set ip 12.12.12.2 255.255.255.252 set allowaccess https ping ssh set description "Sales side of the VDOM link" next edit SalesVlnk1 set vdom root set ip 12.12.12.1 255.255.255.252 set allowaccess https ping ssh set description "Management side of the VDOM link" next   
end   
end 
```

6. Configure the default static route to the Internet in the Accounting VDOM: 

```txt
config vdom  
edit Accounting  
config router static  
edit 1  
set gateway 11.11.11.1  
set device "AccountVlnk0"  
next  
end  
end 
```

7. Configure the default statis route to the Internet in the Sales VDOM: 

```tcl
config vdom  
edit Sales  
config router static  
edit 1  
set gateway 12.12.12.1  
set device "SalesVlnk0"  
next  
end  
end 
```

8. Configure the firewall policies from AccountingLocal to the Internet: 

```txt
config vdom  
edit Accounting  
config firewall policy  
edit 1  
set name"Accounting-Local-to-Management"  
set srcintf port2  
set dstintf AccountV1nk0  
set srcaddr all  
set dstaddr all 
```

```txt
set action accept  
set schedule always  
set service ALL  
set nat enable  
next  
end  
next  
edit root  
config firewall policy  
edit 2  
set name "Accounting-VDOM-to-Internet"  
set srcintf AccountVlnk1  
set dstintf port1  
set srcaddr all  
set dstaddr all  
set action accept  
set schedule always  
set service ALL  
set nat enable  
next  
end  
next  
end 
```

9. Configure the firewall policies from SalesLocal to the Internet: 

```txt
config vdom  
edit Sales  
config firewall policy  
edit 3  
set name "Sales-local-to-Management"  
set srcintf port3  
set dstintf SalesVlnk0  
set srcaddr all  
set dstaddr all  
set action accept  
set schedule always  
set service ALL  
set nat enable  
next  
end  
next  
edit root  
config firewall policy  
edit 4  
set name "Sales-VDOM-to-Internet"  
set srcintf SalesVlnk1  
set dstintf port1  
set srcaddr all  
set dstaddr all  
set action accept  
set schedule always 
```

```txt
set service ALL set nat enable next end next end 
```

# Inter-VDOM routing configuration example: Partial-mesh VDOMs

This example shows how to configure a FortiGate unit to use inter-VDOM routing to route traffic between an internal network and FTP server that are each behind separate VDOMs. See Inter-VDOM routing on page 3553 for more information. 

The following example shows how to configure per-VDOM settings, such as operation mode, routing, and firewall policies, in a network that includes the following VDOMs: 

l VDOM-A: allows the internal network to access the Internet. 

l VDOM-B: allows external connections to an FTP server. 

l root: the management VDOM. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/040b09857cff6d111ac65d3effc65862e4a184816f26467215b7de114bfa21f6.jpg)


You can use VDOMs in either NAT or transparent mode on the same FortiGate. By default, VDOMs operate in NAT mode. In this example, both VDOM-A and VDOM-B use NAT mode. An inter-VDOM link is created and inter-VDOM routes configured to allow users on the internal network to access the FTP server. 

This is an example of the partial-mesh VDOMs configuration since only VDOM-A is connected to VDOM-B but neither of those VDOMs are connected to the root VDOM. See Topologies on page 3545 for details. 

This example assumes that the interfaces of the FortiGate have already been configured with the IP addresses depicted in the preceding diagram. 

# General steps for this example

This configuration requires the following general steps: 

1. Enable Multi-VDOM mode and create the VDOMs on page 3572 

2. Assign interfaces to VDOMs on page 3573 

3. Configure VDOM-A on page 3573 

4. Configure VDOM-B on page 3574 

5. Configure the VDOM link on page 3576 

6. Configure inter-VDOM routing on page 3577 

7. Configure firewall policies using the VDOM link on page 3578 

This example demonstrates how to configure these steps first using the GUI and then, at the end of the section, using the CLI. See Configuration with the CLI on page 3579 for details. 

# Enable Multi-VDOM mode and create the VDOMs

Multi-VDOM mode can be enabled in the GUI or CLI. Enabling it does not require a reboot, but does log you out of the device. The current configuration is assigned to the root VDOM. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/1f87abdacc12ce491d51870510a15d7fcde177d8fed42fd2e32a50d6301e3cc8.jpg)


On FortiGate 90 series models and lower, VDOMs can only be enabled using the CLI. 

# To enable multi-VDOM mode in the GUI:

1. On the FortiGate, go to System $>$ Settings. 

2. In the System Operation Settings section, enable Virtual Domains. 

3. Click OK. 

# To create the VDOMs in the GUI:

1. In the Global VDOM, go to System $>$ VDOM. 

Click Create New. 

2. In the Virtual Domain field, enter VDOM-A. 

New Virtual Domain 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/921e8e28e3936ca174a33e7baee32cedfb6b29c14730b5cae93a82eea846a975.jpg)


3. If required, set the NGFW Mode. If the NGFW Mode is Profile-based, Central SNAT can be enabled. 

4. Click OK to create the VDOM. 

5. Repeat the above steps for VDOM-B. 

# Assign interfaces to VDOMs

This example uses three interfaces on the FortiGate unit: port1 (internal network), port2 (FTP server), wan1 (WAN link for VDOM-A), and wan2 (WAN link for VDOM-B). The port1 and port2 interfaces are connected to the internal network and FTP server, respectively. The wan1 and wan2 interfaces are static assigned with IP addresses and default gateways provided by the ISPs for those WAN links. 

# To assign interfaces to VDOMs in the GUI:

1. In the Global VDOM, go to Network $>$ Interfaces. 

2. Select port1 and click Edit. 

3. From the Virtual domain list, select VDOM-A. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/cf4dcc5ca7ab2722f19b2bca0be5b1d93ea825bebb59e34275ae3d2c72614b59.jpg)


4. Click OK. 

5. Repeat the preceding steps to assign port2 to VDOM-B. 

6. Repeat the preceding steps to assign wan1 to VDOM-A. 

7. Repeat the preceding steps to assign wan2 to VDOM-B. 

# Configure VDOM-A

VDOM-A allows connections from devices on the internal network to the Internet. WAN1 and port1 are assigned to this VDOM. 

The per-VDOM configuration for VDOM-A includes the following: 

l A firewall address for the internal network 

l A static route to the ISP gateway 

l A firewall policy allowing the internal network to access the Internet 

All procedures in this section require you to connect to VDOM-A, either using a global or per-VDOM administrator account. 

# To add the firewall addresses in the GUI:

1. Go to Policy & Objects $>$ Addresses and select Address. 

2. Click Create new. 

3. Enter the following information: 

<table><tr><td>Name</td><td>internal-network</td></tr><tr><td>Type</td><td>Subnet</td></tr><tr><td>IP/Netmask</td><td>192.168.10.0/255.255.255.0</td></tr><tr><td>Interface</td><td>port1</td></tr></table>

4. Click OK. 

# To add a default route in the GUI:

1. Go to Network $>$ Static Routes and create a new route. 

2. Enter the following information: 

<table><tr><td>Destination</td><td>Subnet</td></tr><tr><td>IP address</td><td>0.0.0.0/0.0.0.0</td></tr><tr><td>Gateway</td><td>172.20.201.254</td></tr><tr><td>Interface</td><td>wan1</td></tr><tr><td>Administrative Distance</td><td>10</td></tr></table>

3. Click OK. 

# To add the firewall policy in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Click Create New. 

3. Enter the following information: 

<table><tr><td>Name</td><td>VDOM-A-Internet</td></tr><tr><td>Incoming Interface</td><td>port1</td></tr><tr><td>Outgoing Interface</td><td>wan1</td></tr><tr><td>Source</td><td>internal-network</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>NAT</td><td>enabled</td></tr></table>

4. Click OK. 

# Configure VDOM-B

VDOM-B allows external connections to reach an internal FTP server. WAN2 and port2 are assigned to this VDOM. 

The per-VDOM configuration for VDOM-B includes the following: 

l A firewall address for the FTP server 

l A virtual IP address for the FTP server 

l A static route to the ISP gateway 

l A firewall policy allowing external traffic to reach the FTP server 

The procedures described above require you to connect to VDOM-B, either using a global or per-VDOM administrator account. 

# To add the firewall addresses in the GUI:

1. Go to Policy & Objects $>$ Addresses and select Address. 

2. Click Create new. 

3. Enter the following information: 

<table><tr><td>Name</td><td>FTP-server</td></tr><tr><td>Type</td><td>Subnet</td></tr><tr><td>IP/Netmask</td><td>192.168.20.10/255.255.255.255</td></tr><tr><td>Interface</td><td>port2</td></tr></table>

4. Click OK. 

# To add the virtual IP address in the GUI:

1. Go to Policy & Objects $>$ Virtual IPs and navigate to the Virtual IP tab. 

2. Click Create new. 

3. Enter the following information: 

<table><tr><td>Name</td><td>FTP-server-VIP</td></tr><tr><td>Interface</td><td>wan2</td></tr><tr><td>External IP address/range</td><td>172.20.10.2</td></tr><tr><td>Map To</td><td>192.168.20.10</td></tr></table>

4. Click OK. 

# To add a default route in the GUI:

1. Go to Network $>$ Static Routes and create a new route. 

2. Enter the following information: 

<table><tr><td>Destination</td><td>Subnet</td></tr><tr><td>IP address</td><td>0.0.0.0/0.0.0.0</td></tr><tr><td>Gateway</td><td>172.20.201.254</td></tr><tr><td>Interface</td><td>wan2</td></tr></table>

Administrative Distance 10 

3. Click OK. 

# To add the firewall policy in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Click Create New. 

3. Enter the following information: 

<table><tr><td>Name</td><td>Access-server</td></tr><tr><td>Incoming Interface</td><td>wan2</td></tr><tr><td>Outgoing Interface</td><td>port2</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>FTP-server-VIP</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>FTP</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>NAT</td><td>enabled</td></tr></table>

4. Click OK. 

# Configure the VDOM link

The VDOM link allows connections from VDOM-A to VDOM-B. The VDOM link interface configured in this step will be used for inter-VDOM routing. 

This step requires you to connect to the global VDOM using a global administrator account. 

# To add the VDOM link in the GUI:

1. In the Global VDOM, go to Network $>$ Interfaces. 

2. Create New $>$ VDOM link. 

3. Enter the following information: 

<table><tr><td>Name</td><td>VDOM-link</td></tr><tr><td>Interface 0</td><td></td></tr><tr><td>Virtual Domain</td><td>VDOM-A</td></tr><tr><td>IP/Netmask</td><td>11.11.11.1/255.255.255.252</td></tr><tr><td>Interface 1</td><td></td></tr><tr><td>Virtual Domain</td><td>VDOM-B</td></tr><tr><td>IP/Netmask</td><td>11.11.11.2/255.255.255.252</td></tr></table>

# 4. Click OK.

# Configure inter-VDOM routing

Inter-VDOM routing allows users on the internal network to route traffic to the FTP server through the FortiGate. 

The configuration of inter-VDOM routing includes the following: 

l Firewall addresses for the FTP server on VDOM-A and for the internal network on VDOM-B 

l Inter-VDOM routing using static routes for the FTP server on VDOM-A and for the internal network on VDOM-B 

l Policies allowing traffic using the VDOM link 

The procedures described above require you to connect to both VDOM-A and VDOM-B, either using a global or per-VDOM administrator account. 

# To add the firewall address on VDOM-A in the GUI:

1. In the VDOM-A VDOM, go to Policy & Objects $>$ Addresses and select Address. 

2. Click Create new. 

3. Enter the following information: 

<table><tr><td>Name</td><td>FTP-server</td></tr><tr><td>Type</td><td>Subnet</td></tr><tr><td>IP/Netmask</td><td>192.168.20.10/32</td></tr><tr><td>Interface</td><td>VDOM-link2</td></tr><tr><td>Static route configuration</td><td>enabled</td></tr></table>

# 4. Click OK.

# To add the static route on VDOM-A in the GUI:

1. Connect to VDOM-A. 

2. Go to Network $>$ Static Routes and create a new route. 

3. Enter the following information: 

<table><tr><td>Destination</td><td>Named Address</td></tr><tr><td>Named Address</td><td>FTP-server</td></tr><tr><td>Gateway</td><td>11.11.11.2</td></tr><tr><td>Interface</td><td>VDOM-link0</td></tr></table>

# 4. Click OK.

# To add the firewall address on VDOM-B in the GUI:

1. In the VDOM-B VDOM, go to Policy & Objects $>$ Addresses and select Address. 

2. Click Create new. 

3. Enter the following information: 

<table><tr><td>Name</td><td>internal-network</td></tr><tr><td>Type</td><td>Subnet</td></tr><tr><td>IP/Netmask</td><td>192.168.10.0/24</td></tr><tr><td>Interface</td><td>VDOM-link1</td></tr><tr><td>Static route configuration</td><td>enabled</td></tr></table>

# 4. Click OK.

# To add the static route on VDOM-B in the GUI:

1. In the VDOM-B VDOM, go to Network > Static Routes and create a new route. 

2. Enter the following information: 

<table><tr><td>Destination</td><td>Named Address</td></tr><tr><td>Named Address</td><td>internal-network</td></tr><tr><td>Gateway</td><td>11.11.11.1</td></tr><tr><td>Interface</td><td>VDOM-link1</td></tr></table>

# 3. Click OK.

# Configure firewall policies using the VDOM link

Firewall policies using the VDOM link allows users on the internal network to access the FTP server through the FortiGate. 

Configuring policies allowing traffic using the VDOM link require you to connect to both VDOM-A and VDOM-B, respectively, either using a global or per-VDOM administrator account. 

# To add the firewall policy on VDOM-A in the GUI:

1. In the VDOM-A VDOM, go to Policy & Objects $>$ Firewall Policy. 

2. Click Create New. 

3. Enter the following information: 

<table><tr><td>Name</td><td>Access-FTP-server</td></tr><tr><td>Incoming Interface</td><td>port1</td></tr><tr><td>Outgoing Interface</td><td>VDOM-link0</td></tr><tr><td>Source</td><td>internal-network</td></tr><tr><td>Destination</td><td>FTP-server</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>FTP</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>NAT</td><td>disabled</td></tr></table>

4. Click OK. 

# To add the firewall policy on VDOM-B in the GUI:

1. In the VDOM-B VDOM, go to Policy & Objects $>$ Firewall Policy. 

2. Click Create New. 

3. Enter the following information: 

<table><tr><td>Name</td><td>Internal-server-access</td></tr><tr><td>Incoming Interface</td><td>VDOM-link1</td></tr><tr><td>Outgoing Interface</td><td>port2</td></tr><tr><td>Source</td><td>internal-network</td></tr><tr><td>Destination</td><td>FTP-server</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>FTP</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>NAT</td><td>disabled</td></tr></table>

4. Click OK. 

# Configuration with the CLI

The example can also be configured in the CLI. 

# To configure the two VDOMs:

1. Enable multi-VDOM mode: 

```txt
config system global set vdom-mode multi-vdom end 
```

You will be logged out of the device when VDOM mode is enabled. 

2. Create the VDOMs: 

```txt
config vdom edit VDOM-A 
```

```txt
next edit VDOM-B next end 
```

3. Assign interfaces to the VDOMs: 

```txt
config global
config system interface
edit port1
set vdom VDOM-A
next
edit port2
set vdom VDOM-B
next
edit wan1
set vdom VDOM-A
next
edit wan2
set vdom VDOM-B
next
end 
```

4. Add the firewall addresses to VDOM-A: 

```txt
config vdom  
edit VDOM-A  
config firewall address  
edit internal-network  
set associated-interface port1  
set subnet 192.168.10.0 255.255.255.0  
next  
end  
next  
end 
```

5. Add a default route to VDOM-A: 

```tcl
config vdom  
edit VDOM-A  
config router static  
edit 0  
set gateway 172.20.201.254  
set device wan1  
next  
end  
next 
```

6. Add the firewall policy to VDOM-A: 

```tcl
config vdom  
edit VDOM-A  
config firewall policy  
edit 1  
set name"VDOM-A-Internet"  
set srcintf"port1"  
set dstintf"wan1"  
set srcaddr"internal-network"  
set dstaddr"All"  
set action accept  
set schedule"always"  
set service"ALL"  
set nat enable  
next  
end  
next 
```

7. Add the firewall addresses to VDOM-B: 

```txt
config vdom  
edit VDOM-B  
config firewall address  
edit FTP-server  
set associated-interface port2  
set subnet 192.168.20.10 255.255.255.255  
next  
end  
next 
```

8. Add the virtual IP address to VDOM-B: 

```tcl
config vdom  
edit VDOM-B  
config firewallvip  
edit FTP-server-VIP  
setextip172.20.10.2  
setextinf wan2  
setmappedip192.168.20.10  
next  
end  
next 
```

9. Add a default route to VDOM-B: 

```batch
config vdom  
edit VDOM-B  
config router static  
edit 0  
set gateway 172.20.10.254 
```

```txt
set device wan2 next end next end 
```

10. Add the firewall policy to VDOM-B: 

```tcl
config vdom  
edit VDOM-B  
config firewall policy  
edit 1  
set name "Access-server"  
set srcintf "wan2"  
set dstintf "port2"  
set srcaddr "all"  
set dstaddr "FTP-server-VIP"  
set action accept  
set schedule "always"  
set service "FTP"  
set nat enable  
next  
end  
next 
```

# To configure the VDOM link:

1. Configure the VDOM link: 

```txt
config global
config system vdom-link
edit "VDOM-link"
next
end
config system interface
edit VDOM-link0
set vdom VDOM-A
set ip 11.11.11.1 255.255.255.252
set allowaccess https ping ssh
set description "VDOM-A side of the VDOM link"
next
edit VDOM-link1
set vdom VDOM-B
set ip 11.11.11.2 255.255.255.252
set allowaccess https ping ssh
set description "VDOM-A side of the VDOM link"
next
end
end 
```

2. Configure the firewall addresses on VDOM-A: 

```tcl
config vdom  
edit VDOM-A  
config firewall address  
edit"FTP-server"  
set associated-interface"VDOM-link0"  
set allow-routing enable  
set subnet 192.168.20.10 255.255.255.255  
next  
end  
next 
```

3. Add the firewall policy to VDOM-B: 

```tcl
config vdom  
edit VDOM-B  
config firewall policy  
edit 1  
set name "Access-server"  
set srcintf "wan2"  
set dstintf "port2"  
set srcaddr "all"  
set dstaddr "FTP-server-VIP"  
set action accept  
set schedule "always"  
set service "FTP"  
set nat enable  
next  
end  
next 
```

4. Add the static route on VDOM-A: 

```tcl
config vdom  
edit VDOM-A  
config router static  
edit 0  
set device VDOM-link0  
set dstaddr FTP-server  
set gateway 11.11.11.2  
next  
end  
next 
```

5. Configure the firewall addresses on VDOM-B: 

```txt
config vdom  
edit VDOM-B  
config firewall address  
edit internal-network 
```

```txt
set associated-interface VDOM-link1 set allow-routing enable set subnet 192.168.10.0 255.255.255.0 next end next end 
```

6. Add the static route on VDOM-B: 

```txt
config vdom  
edit VDOM-B  
config router static  
edit 0  
set device VDOM-link1  
set dstaddr internal-network  
set gateway 11.11.11.1  
next  
end  
next 
```

7. Add the security policy on VDOM-A: 

```tcl
config vdom  
edit VDOM-A  
config firewall policy  
edit 0  
set name Access-FTP-server  
set srcintf port1  
set dstnf VDOM-link0  
set srcaddr internal-network  
set dstaddr FTP-server  
set action accept  
set schedule always  
set service FTP  
next  
end  
next 
```

8. Add the firewall policy on VDOM-B: 

```txt
config vdom  
edit VDOM-B  
config firewall policy  
edit 0  
set name Internal-server-access  
set srcintf VDOM-link1  
set dstintf port2  
set srcaddr internal-network  
set dstaddr FTP-server 
```

```txt
set action accept set schedule always set service FTP next end next end 
```

# High Availability

Whether your FortiGate is used as a security gateway, an internal segmentation firewall, in the cloud, or in an MSSP environment, as long as there is critical traffic passing through it, there is risk of it being a single point of failure. Physical outages can occur due to power failures, physical link failures, transceiver failures, or power supply failures. Non-physical outages can be caused by routing, resource issues, or kernel panic. 

Network outages cause disruptions to business operations, downtime, and frustration for users and in some situations may have financial setbacks. In designing your network and architecture, it is important to weigh the risks and consequences associated with unexpected outages. 

There are many ways to build redundancy and resiliency. In a switching network, you can accomplish this by adding redundant links and switches in partial or full mesh topologies. Using redundant and aggregate links, you can avoid a single link failure causing a network to go down. Using SD-WAN, you can build redundant and intelligent WAN load balancing and failover architectures. 

FortiGate HA offers several solutions for adding redundancy in the case where a failure occurs on the FortiGate, or is detected by the FortiGate through monitored links, routes, and other health checks. These solutions support fast failover to avoid lengthy network outages and disruptions to your traffic. 

# FortiGate Clustering Protocol (FGCP)

FGCP provides a solution for two key requirements of critical enterprise networking components: enhanced reliability and increased performance. Enhanced reliability is achieved through device failover protection, link failover protection, and remote link failover protection. Session failover protection for most IPv4 and IPv6 sessions also contributes to enhanced reliability. Increased performance is achieved though activeactive HA load balancing. 

# FortiGate Session Life Support Protocol (FGSP)

In a network that already includes load balancing (either with load balancers or routers) for traffic redundancy, two entities (either standalone FortiGates or FGCP clusters) can be integrated into the load balancing configuration using the FortiGate Session Life Support Protocol (FGSP). The external load balancers or routers can distribute sessions among the FortiGates and the FGSP performs session synchronization of IPv4 and IPv6 TCP, SCTP, UDP, ICMP, expectation, and NAT sessions to keep the 

session tables of both entities synchronized. In the event of a failure, the load balancer can detect the failed unit and failover the sessions to other active members to continue processing the traffic. 

# VRRP

FortiGates can function as primary or backup Virtual Router Redundancy Protocol (VRRP) routers. The FortiGates can quickly and easily integrate into a network that has already deployed VRRP. A FortiGate can be integrated into a VRRP group with any third-party VRRP devices, and VRRP can provide redundancy between multiple FortiGates. FortiOS supports VRRP version 2 and 3. 

The following topics provide more information about each HA solution and other HA related topics: 

l FGCP on page 3586 

l FGSP on page 3698 

l Standalone configuration synchronization on page 3758 

l VRRP on page 3763 

l Session failover on page 3779 

# FGCP

High availability (HA) is usually required in a system where there is high demand for little downtime. There are usually hot-swaps, backup routes, or standby backup units and as soon as the active entity fails, backup entities will start functioning. This results in minimal interruption for the users. 

The FortiGate Clustering Protocol (FGCP) is a proprietary HA solution whereby FortiGates can find other member FortiGates to negotiate and create a cluster. A FortiGate HA cluster consists of at least two FortiGates (members) configured for HA operation. All FortiGates in the cluster must be the same model and have the same firmware installed. Cluster members must also have the same hardware configuration (such as the same number of hard disks). All cluster members share the same configurations except for their host name and priority in the HA settings. The cluster works like a device but always has a hot backup device. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/44804d1ef438284ca71807df07ed47a45853a59d46bf2a6dd6fceaf827ce6396.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/8e33945fa57d745b26cf5ec97e89987cc53a2a360cbdea859cab5dfc80379aeb.jpg)


All FortiGates that are in the same HA cluster must be registered under the same FortiCare account. Registering cluster members to different FortiCare accounts will result in licensing issues and potential downtime. 

# Critical cluster components

The following are critical components in an HA cluster: 

l Identical heartbeat connections and interfaces: members will use this to communicate with each other. In general, a two-member cluster is most common. We recommend double back-to-back heartbeat connections (as demonstrated in the topology). 

l Identical connections for internal and external interfaces: we recommend similar connections from each member to the switches for the cluster to function properly (as demonstrated in the topology). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/db815707228e8ec88e4cd62017d84d5778ccc957073f43b7d06aeadc8c4e171f.jpg)


The HA heartbeat interface communicates with each unit in the cluster using the same heartbeat interface for each member. 

For example, if port1 and port2 are the heartbeat interfaces for the HA cluster, then in a cluster consisting of two members: 

l port1 of the primary FortiGate should be connected to port1 of the secondary FortiGate. 

l port2 of the primary FortiGate should be connected to port2 of the secondary FortiGate. 

# General operation

The following are best practices for general cluster operation: 

l Ensure that heartbeat communication is present (see HA heartbeat interface on page 3591). 

l Enable the session synchronization option in daily operation (see FGSP basic peer setup on page 3701). 

l Monitor traffic flowing in and out of the interfaces. 

# Failover

FGCP provides failover protection in the following scenarios: 

l The active device loses power. 

l A monitored interface loses a connection. 

After failover occurs, the user will not notice any difference, except that the active device has changed. See Failover protection on page 3589 for more information. 

# Synchronizing the configuration

FGCP uses a combination of incremental and periodic synchronization to make sure that the configuration of all cluster units is synchronized to that of the primary unit. 

The following settings are not synchronized between cluster units: 

l The FortiGate host name 

l GUI Dashboard widgets 

l HA override 

l HA device priority 

l The virtual cluster priority 

l The system interface settings of the HA reserved management interface 

l The HA default route for the reserved management interface, set using the ha-mgmt-interface-gateway option of the config system ha command 

Most subscriptions and licenses are not synchronized, as each FortiGate must be licensed individually. FortiToken Mobile is an exception; they are registered to the primary unit and synchronized to the secondary units. 

The primary unit synchronizes all other configuration settings, including the other HA configuration settings. 

All synchronization activity takes place over the HA heartbeat link using TCP/703 and UDP/703 packets. 

The following topics provide more information about FGCP: 

l Failover protection on page 3589 

l HA heartbeat interface on page 3591 

l Unicast HA heartbeat on page 3601 

l HA active-passive cluster setup on page 3601 

l HA active-active cluster setup on page 3609 

l HA and load balancing on page 3612 

l HA virtual cluster setup on page 3615 

l HA primary unit selection criteria on page 3621 

l Check HA synchronization status on page 3626 

l Out-of-band management with reserved management interfaces on page 3631 

l In-band management on page 3638 

l Upgrading FortiGates in an HA cluster on page 3639 

l Distributed HA clusters on page 3640 

l HA between remote sites over managed FortiSwitches on page 3641 

l HA using a hardware switch to replace a physical switch on page 3646 

l VDOM exceptions on page 3648 

l Override FortiAnalyzer and syslog server settings on page 3650 

l Routing NetFlow data over the HA management interface on page 3654 

l Force HA failover for testing and demonstrations on page 3656 

l Disabling stateful SCTP inspection on page 3659 

l Resume IPS scanning of ICCP traffic after HA failover on page 3660 

l Querying autoscale clusters for FortiGate VM on page 3663 

l Cluster virtual MAC addresses on page 3665 

l Abbreviated TLS handshake after HA failover on page 3673 

l Session synchronization during HA failover for ZTNA proxy sessions on page 3674 

l FGCP HA between FortiGates of the same model with different AC and DC PSUs on page 3677 

l FGCP multi-version cluster upgrade on page 3687 

l Manual failover of FortiGates deployed in an A-P architecture with VWP and using wildcard VLAN on page 3692 

l Troubleshoot an HA formation on page 3697 

# Failover protection

The FortiGate Clustering Protocol (FGCP) provides failover protection, meaning that a cluster can provide FortiGate services even when one of the devices in the cluster encounters a problem that would result in the complete loss of connectivity for a stand-alone FortiGate unit. Failover protection provides a backup mechanism that can be used to reduce the risk of unexpected downtime, especially in mission-critical environments. 

FGCP supports failover protection in four ways: 

1. If a link fails. 

2. If a device loses power. 

3. If an SSD fails. 

4. If memory utilization exceeds the threshold for a specified amount of time. 

When session-pickup is enabled in the HA settings, existing TCP session are kept, and users on the network are not impacted by downtime as the traffic can be passed without reestablishing the sessions. 

# When and how the failover happens

# 1. Link fails

Before triggering a failover when a link fails, the administrator must ensure that monitor interfaces are configured. Normally, the internal interface that connects to the internal network, and an outgoing interface for traffic to the internet or outside the network, should be monitored. Any of those links going down will trigger a failover. 

# 2. Loss of power for active unit

When an active (primary) unit loses power, a backup (secondary) unit automatically becomes the active, and the impact on traffic is minimal. There are no settings for this kind of fail over. 

# 3. SSD failure

An HA failover can be triggered by an SSD failure. 

# To enable an SSD failure triggering HA fail over:

```txt
config system ha set ssd-failover enable end 
```

# 4. Memory utilization

An HA failover can be triggered when memory utilization exceeds the threshold for a specific amount of time. 

Memory utilization is checked at the configured sample rate (memory-failover-sample-rate). If the utilization is above the threshold (memory-failover-threshold) every time that it is sampled for the entire monitor period (memory-failover-monitor-period), then a failover is triggered. 

If the FortiGate meets the memory utilization conditions to cause failover, but the last memory triggered failover happened within the timeout period (memory-failover-flip-timeout), then the failover does not occur. Other HA cluster members can still trigger memory based failovers if they meet the criteria and have not already failed within the timeout period. 

After a memory based failover from FortiGate A to FortiGate B, if the memory usage on FortiGate A goes down below the threshold but the memory usage on FortiGate B is still below the threshold, then a failover is triggered, and FortiGate A becomes the primary device. 

When you disable memory based failover, a new HA primary selection occurs to determine the primary device. 

# To configure memory based HA failover:

```html
config system ha set memory-based-failover {enable | disable} set memory-failover-threshold <integer> set memory-failover-monitor-period <integer> set memory-failover-sample-rate <integer> set memory-failover-flip-timeout <integer> end 
```

```txt
memory-based-failover {enable | disable} Enable/disable memory based failover (default = disable).  
memory-failover-threshold <integer> The memory usage threshold to trigger a memory based failover, in percentage (0 - 95, 0 = use the conserve mode threshold, default = 0).  
memory-failover-monitor-period <integer> The duration of the high memory usage before a memory based failover is triggered, in seconds (1 - 300, default = 60).  
memory-failover-sample-rate <integer> The rate at which memory usage is sampled in order to measure memory usage, in seconds (1 - 60, default = 1).  
memory-failover-flip-timeout <integer> The time to wait between subsequent memory based failovers, in minutes (6 - 2147483647, default = 6). 
```

# Configuring HA failover time

On supported models, the HA heartbeat interval unit can be changed from the 100ms default to 10ms. This allows for a failover time of less than 50ms, depending on the configuration and the network. 

```txt
config system ha set hb-interval-in-milliseconds {100ms | 10ms} end 
```

In this example, the HA heartbeat interval unit is changed from 100ms to 10ms. As the default heartbeat interval is two, this means that a heartbeat is sent every 20ms. The number of lost heartbeats that signal a failure is also changed to two. So, after two consecutive heartbeats are lost, a failover will be detected in 40ms. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/5e8d23acf310403d39481433cab86a1827a48edd9f6ff0fdc94dd424d4397021.jpg)


# To configure the HA failover time:

```txt
config system ha  
set group-id 240  
set group-name "300D"  
set mode a-p  
set password *****  
set hbdev "port3" 50 "port5" 100  
set hb-interval 2  
set hb-interval-in-milliseconds 10ms  
set hb-lost-threshold 2  
set override enable  
set priority 200 
```

# HA heartbeat interface

The HA heartbeat allows cluster units to communicate with each other. The heartbeat consists of hello packets that are sent at regular intervals by the heartbeat interface of all cluster units. The hello packets describe the state of the cluster unit (including communication sessions) and are used by other cluster units to keep the cluster synchronized. While the cluster is operating, the HA heartbeat confirms that all cluster units are functioning normally. 

HA heartbeat packets are Layer 2 Ethernet frames that use EtherType values of 0x8890 and 0x8891 rather than $0 \times 0 8 0 0$ for normal 802.3 IP packets. The default time interval between HA heartbeats is 200 ms. 

As a best practice, it is recommended to isolate the heartbeat devices from the user networks by connecting the heartbeat devices to a dedicated switch that is not connected to any network. The heartbeat packets contain sensitive information about the cluster configuration and may use a considerable amount of network bandwidth. If the cluster consists of two FortiGates, connect the heartbeat device interfaces back-to back using a crossover cable. If there are more than two FortiGates, each heartbeat interface should be connected to a dedicated switch. For example, in a four-member HA cluster with two heartbeat interfaces, there would be two switches (one switch dedicated to each interface). 

Upon starting up, a FortiGate configured for HA broadcasts HA heartbeat hello packets from its HA heartbeat interface to find other FortiGates configured to operate in HA mode. If two or more FortiGates operating in HA mode connect with each other, they compare HA configurations (mode, password, and group ID). If the HA configurations match, then the units negotiate to form a cluster. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/f7d608c2e341ec215eb7a2d198a182c868f75c0350970247901fe69194578397.jpg)


The HA heartbeat interface communicates with each unit in the cluster using the same heartbeat interface for each member. 

For example, if port1 and port2 are the heartbeat interfaces for the HA cluster, then in a cluster consisting of two members: 

l port1 of the primary FortiGate should be connected to port1 of the secondary FortiGate. 

l port2 of the primary FortiGate should be connected to port2 of the secondary FortiGate. 

# Configuring an HA heartbeat interface

A heartbeat interface is an Ethernet network interface in a cluster that is used by the FGCP for HA heartbeat communications between cluster units. 

By default, two interfaces are configured to be heartbeat interfaces on most FortiGate models. The heartbeat interface configuration can be changed to select an additional or different heartbeat interface. It is possible to select only one heartbeat interface; however, this is not a recommended configuration (see Split brain scenario on page 3593). 

Another important setting in the HA configuration is the heartbeat interface priority. In all cases, the heartbeat interface with the highest priority is used for all HA heartbeat communication. If the interface fails or becomes disconnected, then the selected heartbeat interface with the next highest priority handles all HA heartbeat communication. 

If more than one heartbeat interface has the same priority, the heartbeat interface with the highest priority that is also highest in the heartbeat interface list is used for all HA heartbeat communication. If this interface fails or becomes disconnected, then the selected heartbeat interface with the highest priority that is next highest in the list handles all heartbeat communication (see Selecting heartbeat packets and interfaces on page 3594). 

The default heartbeat interface configuration sets the priority of both heartbeat interfaces to 50, and the range is 0 to 512. When selecting a new heartbeat interface, the default priority is 0. The higher the number, the higher the priority. 

In most cases, the default heartbeat interface configuration can be maintained as long the heartbeat interfaces are connected. Configuring HA heartbeat interfaces is the same for virtual clustering and for standard HA clustering. Up to eight heartbeat interface can be selected. This limit only applies to FortiGates with more than eight physical interfaces. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/a4e9803d42845c65961f688538e54167c321a5d0c0c125f31ab58bff1329adee.jpg)


Heartbeat communications can be enabled on physical interfaces, but not on switch ports, VLAN subinterfaces, IPsec VPN interfaces, redundant interfaces, or 802.3ad aggregate interfaces. 

# To change the heartbeat interfaces in the GUI:

1. Go to System > HA and select a Mode. 

2. Click the $^ +$ in the Heartbeat interfaces field to select an interface. 

3. Click OK. 

# To configure two interfaces as heartbeat interfaces with the same priority in the CLI:

```txt
config system ha set hbdev port4 150 port5 150 end 
```

In this example, port4 and port5 are configured as the HA heartbeat interfaces and they both have a priority of 150. 

# To configure two interfaces as heartbeat interfaces with different priorities in the CLI:

```txt
config system ha set hbdev port4 100 port1 50 end 
```

In this example, port4 and port1 are configured as the HA heartbeat interfaces. The priority for port4 is higher (100) than port1 (50), so port4 is the preferred HA heartbeat interface. 

# Split brain scenario

At least one heartbeat interface must be selected for the HA cluster to function correctly. This interface must be connected to all the units in the cluster. If heartbeat communication is interrupted and cannot fail over to a second heartbeat interface, then the cluster units will not be able to communicate with each other and more than one cluster unit may become a primary unit. As a result, the cluster stops functioning normally because multiple devices on the network may be operating as primary units with the same IP and MAC addresses creating a split brain scenario. See Split brain scenario: on page 3698 for more information. 

A backup heartbeat interface is available to help prevent split-brain scenarios. 

The backup heartbeat can be configured in the GUI on the System > HA page, or in the CLI: 

```txt
config system ha set backup-hbdev <interface(s)> end 
```

The backup heartbeat is a dedicated interface that is automatically used when a secondary unit detects no heartbeats from the primary unit through the heartbeat interface(s). The backup heartbeat interface is no longer used when the secondary unit detects a heartbeat again. 

Consider the following when using a backup heartbeat interface: 

l A split-brain happens specifically when the secondary unit cannot detect heartbeats from the primary unit, and it promotes itself to primary. Therefore, the backup-hbdev is used only when the secondary unit cannot detect heartbeats. When the backup-hbdev is in use, the setting cannot be changed. 

l The backup heartbeat interface does not bind to the virtual port_ha interface. Its main purpose is to operate efficiently to maintain the HA cluster and continue the flow of traffic. Therefore, some functions are not available by design. 

l Configuration changes are not synchronized to the secondary member in the HA cluster while the backup heartbeat interface is in use. 

l Without using session-sync-dev, the session-sync and session-pickup events will not occur. 

# Sharing heartbeat interfaces with traffic ports

HA heartbeat and data traffic is supported on the same cluster interface. In NAT mode, if the heartbeat interfaces are used for processing network traffic, then the interface can be assigned any IP address. The IP address does not affect HA heartbeat traffic. 

In transparent mode, the heartbeat interface can be connected to the network with management access enabled on the same interface. A management connection would then be established to the interface using the transparent mode management IP address. This configuration does not affect HA heartbeat traffic. 

While these configurations are allowable, they are not recommended. When possible, use dedicated interfaces for heartbeat traffic. 

# Selecting heartbeat packets and interfaces

HA heartbeat hello packets are sent constantly by all of the enabled heartbeat interfaces. Using these hello packets, each cluster unit confirms that the other cluster units are still operating. The FGCP selects one of the heartbeat interfaces to be used for communication between the cluster units. This interface is used for heartbeat communication and is based on the linkfail states of the heartbeat interfaces, the heartbeat interface priority, and the interface index. The connected heartbeat interface with the highest priority is selected for heartbeat communication. 

If more than one connected heartbeat interface has the highest priority, then the FGCP selects the heartbeat interface with the lowest interface index. The interface index order is visible in the CLI by running the diagnose netlink interface list command. 

If the interface that is processing heartbeat traffic fails or becomes disconnected, the FGCP uses the same criteria to select another heartbeat interface for heartbeat communication. If the original heartbeat interface is fixed or reconnected, the FGCP selects this interface again for heartbeat communication. 

The HA heartbeat interface communicates cluster session information, synchronizes the cluster configuration, synchronizes the cluster kernel routing table, and reports individual cluster member statuses. The HA heartbeat constantly communicates HA status information to make sure that the cluster is operating properly. 

# Modifying heartbeat timing

The heartbeat interval and heartbeat lost threshold are two variables that dictate the length of time one cluster unit will wait before determining a peer is dead. 

config system ha set hb-interval <integer> set hb-interval-in-milliseconds $\{100\mid 10\}$ set hb-lost-threshold <integer>   
end   
hb-interval <integer> Set the time between sending heartbeat packets; increase to reduce false positives (1 - 20, default = 2).   
hb-interval-in-milliseconds $\{100\mid 10\}$ Set the number of milliseconds for each heartbeat interval (100 or 10, default $= 100$ ).   
hb-lost-threshold <integer> Set the number of lost heartbeats to signal a failure; increase to reduce false positives (1 - 60, default $= 20$ 

Heartbeats are sent out every $2 \times 1 0 0 ~ \mathsf { m s } _ { \cdot }$ , and it takes 20 consecutive lost heartbeats for a cluster member to be detected as dead. Therefore, it takes by default $2 \times 1 0 0 ~ { \mathsf { m s } } \times 2 0 = 4 0 0 0 ~ { \mathsf { m s } }$ , or 4 seconds, for a failure to be detected. 

Sub-second heartbeat failure detection can be achieved by lowering the interval and threshold or lowering the heartbeat interval unit of measurement from 100 ms to $1 0 ~ \mathsf { m s }$ . 

If the primary unit does not receive a heartbeat packet from a subordinate unit before the heartbeat threshold expires, the primary unit assumes that the subordinate unit has failed. 

If a subordinate unit does not receive a heartbeat packet from the primary unit before the heartbeat threshold expires, the subordinate unit assumes that the primary unit has failed. The subordinate unit then begins negotiating to become the new primary unit. 

The HA heartbeat packets consume more bandwidth if the heartbeat interval is short. But if the heartbeat interval is very long, the cluster is not as sensitive to topology and other network changes. Therefore, gauge your settings based on the amount of traffic and CPU usage sustainable by the cluster units versus the tolerance for an outage when the primary unit fails. Avoid using the heartbeat interfaces as traffic ports to prevent congesting the interfaces. 

# Changing the time to wait in the hello state

The hello state hold down time is the number of seconds that a cluster unit waits before changing from hello state to work state. After a failure or when starting up, cluster units operate in the hello state to send and receive heartbeat packets so that all the cluster units can find each other and form a cluster. A cluster unit should change from the hello state to work state after it finds all the other FortiGates to form a cluster with. 

If all cluster units cannot find each other during the hello state, then some cluster units may join the cluster after it has formed. This can cause disruptions to the cluster and affect how it operates. A delay could occur if the cluster units are located at different sites or if communication is delayed between the heartbeat interfaces. If delays occur, increase the cluster units wait time in the hello state. 

```txt
config system ha
set hello-holddown <integer>
end 
```

```txt
hello-holddown <integer> Set the time to wait before changing from hello to work state, in seconds (5 - 300, default = 20). 
```

# Configuring HA heartbeat encryption and authentication

HA heartbeat encryption and authentication to encrypt and authenticate HA heartbeat packets can be enabled. HA heartbeat packets should be encrypted and authenticated if the cluster interfaces that send HA heartbeat packets are also connected to the networks. HA heartbeat encryption and authentication are disabled by default. Note that enabling these settings could reduce cluster performance. 

```txt
config system ha
set authentication {enable | disable}
set encryption {enable | disable}
end 
```

If HA heartbeat packets are not encrypted, the cluster password and changes to the cluster configuration could be exposed. An attacker may be able to sniff HA packets to get cluster information. Enabling HA 

heartbeat message authentication prevents an attacker from creating false HA heartbeat messages. False HA heartbeat messages could affect the stability of the cluster. 

HA authentication and encryption uses AES-128 for encryption and SHA1 for authentication. Heartbeat messages are encrypted and encapsulated in ESP packets for transfer in an IPsec tunnel between the cluster members. 

# Heartbeat bandwidth requirements

The majority of the traffic processed by the HA heartbeat interface is session synchronization traffic. Other heartbeat interface traffic required to synchronize IPsec states, IPsec keys, routing tables, configuration changes, and so on is usually negligible. 

The amount of traffic required for session synchronization depends on the connections per second (CPS) that the cluster is processing, since only new sessions (and session table updates) need to be synchronized. 

Another factor to consider is that if session pickup is enabled, the traffic on the heartbeat interface surges during a failover or when a unit joins or re-joins the cluster. When one of these events occurs, the entire session table needs to be synchronized. Lower throughput HA heartbeat interfaces may increase failover time if they cannot handle the higher demand during these events. 

The amount of heartbeat traffic can also be reduced by: 

l Turning off session pickup if it is not needed 

l Enabling session-pickup-delay to reduce the number of sessions that are synchronized 

l Using the session-sync-dev option to move session synchronization traffic off of the heartbeat link 

# Heartbeat packet EtherTypes

Normal 802.3 IP packets have an EtherType field value of 0x0800. EtherType values other than 0x0800 are understood as Layer 2 frames rather than IP packets. 

HA heartbeat packets use the following EtherTypes: 

<table><tr><td>Field value</td><td>Function</td><td>Description</td></tr><tr><td>0x8890</td><td>Heartbeat</td><td>Heartbeat packets are used by cluster units to find other cluster units, and to verify the status of other cluster units while the cluster is operating.
Use the ha-eth-type option to change the EtherType.</td></tr><tr><td>0x8891</td><td>Traffic redistribution from primary to subordinate</td><td>These are used when the HA primary needs to redistribute traffic packets and the corresponding session information to the subordinate units in A-A mode.
Use the hc-eth-type option to change the EtherType.</td></tr><tr><td>0x8892</td><td>Session synchronization</td><td>Session synchronization uses the heartbeat interfaces for communication, unless session synchronization devices are specified. See Session synchronization on page 3597 for more information.</td></tr><tr><td>0x8893</td><td>HA Telnet sessions (configuration synchronization)</td><td>The Telnet sessions are used to synchronize the cluster configurations, and to connect from one cluster unit's CLI to another when an administrator uses the execute ha manage command.
Use the 12ep-eth-type option to change the EtherType.</td></tr></table>

# Session synchronization

Since large amounts of session synchronization traffic can increase network congestion, it is recommended to keep this traffic off of the network and separate from the HA heartbeat interfaces by using dedicated connections for it. The interfaces are configured in the session-sync-dev setting. 

The session synchronization device interfaces must be connected together by directly using the appropriate cable or using switches. If one of the interfaces becomes disconnected, then the cluster uses the remaining interfaces for session synchronization. If all the session synchronization interfaces become disconnected, then session synchronization reverts to using the HA heartbeat link. 

All session synchronization traffic is between the primary unit and each subordinate unit. Session synchronization always uses UDP/708, but this will be encapsulated differently depending on the sessionsync-dev setting. If session-sync-dev is specified, the packets will use $0 \times 8 8 9 2$ and will exit over the mentioned port. If session-sync-dev is not specified, the packets will use $0 \times 8 8 9 3$ and will exit the heartbeat port. 

Session synchronization packets are typically processed by a single CPU core because all source and destination MAC addresses of the L2 frames are the same. Hashing based on the L2 addresses maps the processing of the frames to the same core. When large amounts of session synchronization traffic must be processed, enable the sync-packet-balance setting to distribute the processing to more cores. This effectively uses a larger set of MAC addresses for the hashing to map to multiple cores. 

# Troubleshooting heartbeat packets

Understanding the different types of heartbeat packets will ease troubleshooting. Heartbeat packets are recognized as Layer 2 frames. The switches and routers on the heartbeat network that connect to heartbeat interfaces must be configured to allow them to pass through. If Layer 2 frames are dropped by these network devices, then the heartbeat traffic will not be allowed between the cluster units. 

For example, some third-party network equipment may not allow EtherType 0x8893. The unit can still be found in the HA cluster, but you would be unable to run execute ha manage to manage the other unit. Use the following settings to change the EtherTypes of the HA heartbeat packets, if they require changing them for the traffic to be forwarded on the connected switch. 

config system ha set ha-eth-type <hex_value> 

```txt
set hc-eth-type <hex_value> set 12ep-eth-type <hex_value> end 
```

To change the EtherType values of the heartbeat and HA Telnet session packets: 

```txt
config system ha setha-eth-type8895 set12ep-eth-type889f end 
```

For troubleshooting issues with packets sent or received on the HA heartbeat ports, use the following diagnostic command to sniff the traffic by EtherType. 

```txt
diagnose sniffer packet any 'ether proto <EtherType_in_hex>' 6 0 1 
```

# To sniff the traffic on EtherType 0x8890:

```csv
# diagnose sniffer packet any 'ether proto 0x8890' 6 0 1
Using Original Sniffing Mode
interfaces=[any]
filters=[ether proto 0x8890]
2022-10-19 16:22:26.512813 port5 out Ether type 0x8890 printer hasn't been added to sniffer.
0x0000 0000 0000 0000 293b e61c 8890 5201 ....................);....R.
0x0010 020c 6e65 7700 0000 0000 0000 0000 0000 .....................
0x0020 0000 0000 0000 0000 0000 0000 0000 ..........................
0x0030 0000 0000 0700 0000 0000 0000 0000 8738 ....................8
0x0040 0100 706f 7274 3500 0000 0000 0000 0000 .....................
0x0050 0000 0300 843d 4647 564d 3034 544d 3232 .....................=FGVMO4TM22
0x0060 3030 3236 3338 0b00 0100 00cc c 1991.11.11.11.11.11.11.11.11.11.11.11.11.11.11.11.11.11.11.11.11.11.11.11.11.11.11.11.11.11.11.11.11.11.1
..port5..........
..=FGVMO4TM22
..=FGVMO4TM22
..=FGVMO4TM22
..=FGVMO4TM22
..=FGVMO4TM22
..=FGVMO4TM22
..=FGVMO4TM22
..=FGVMO4TM22
..=FGVMO4TM22
..=FGVMO4TM22
..=FGVMO4TM22 
```

<table><tr><td colspan="11">2022-10-19 16:22:26.545236 port5 in Ether type 0x8890 printer hasn&#x27;t been added to sniffer.</td></tr><tr><td>0x0000</td><td>ffff</td><td>ffff</td><td>ffff</td><td>000c</td><td>29ca</td><td>ba5d</td><td>8890</td><td>5201</td><td>[...]...R.</td><td></td></tr><tr><td>0x0010</td><td>020c</td><td>6e65</td><td>7700</td><td>0000</td><td>0000</td><td>0000</td><td>0000</td><td>0000</td><td>...new......</td><td></td></tr><tr><td>0x0020</td><td>0000</td><td>0000</td><td>0000</td><td>0000</td><td>0000</td><td>0000</td><td>0000</td><td>0000</td><td>[...]......</td><td></td></tr><tr><td>0x0030</td><td>0000</td><td>0000</td><td>0700</td><td>0000</td><td>0000</td><td>0000</td><td>0000</td><td>8738</td><td>[...]......8</td><td></td></tr><tr><td>0x0040</td><td>0100</td><td>706f</td><td>7274</td><td>3500</td><td>0000</td><td>0000</td><td>0000</td><td>0000</td><td>...port5......</td><td></td></tr><tr><td>0x0050</td><td>0000</td><td>0300</td><td>d221</td><td>4647</td><td>564d</td><td>3034</td><td>544d</td><td>3232</td><td>[...]!FGVM04TM22</td><td></td></tr><tr><td>0x0060</td><td>3030</td><td>3236</td><td>3339</td><td>0b00</td><td>0100</td><td>000c</td><td>0001</td><td>0080</td><td>002002......</td><td></td></tr><tr><td>0x0070</td><td>0d00</td><td>0100</td><td>000e</td><td>0004</td><td>0000</td><td>0000</td><td>000f</td><td>0004</td><td>[...]......</td><td></td></tr><tr><td>0x0080</td><td>0000</td><td>0000</td><td>0010</td><td>0004</td><td>0000</td><td>0000</td><td>0011</td><td>0004</td><td>[...]......</td><td></td></tr><tr><td>0x0090</td><td>0000</td><td>0000</td><td>0012</td><td>0004</td><td>0000</td><td>0000</td><td>0028</td><td>0000</td><td>[...]......(.)</td><td></td></tr><tr><td>0x00a0</td><td>002b</td><td>0002</td><td>000a</td><td>002c</td><td>0002</td><td>000a</td><td>0038</td><td>0008</td><td>[+]......,......8..</td><td></td></tr><tr><td>0x00b0</td><td>00e6</td><td>0400</td><td>0000</td><td>0000</td><td>0037</td><td>0004</td><td>0000</td><td>0000</td><td>[...]......7......</td><td></td></tr><tr><td>0x00c0</td><td>003c</td><td>0030</td><td>0029</td><td>6d7e</td><td>3407</td><td>2d31</td><td>c00f</td><td>42b3</td><td>[...]m~4,-1..B.</td><td></td></tr><tr><td>0x00d0</td><td>59b6</td><td>17cb</td><td>4be7</td><td>d043</td><td>a158</td><td>e74c</td><td>5841</td><td>c821</td><td>Y...K...C.X.LXA.!”</td><td></td></tr><tr><td>0x00e0</td><td>7843</td><td>b598</td><td>c95d</td><td>3DCF</td><td>81a9</td><td>bc8b</td><td>b304</td><td>53f3</td><td>[x]=[......S.</td><td></td></tr><tr><td>0x00f0</td><td>17b6</td><td>3cd5</td><td>a83d</td><td>000c</td><td>0007</td><td>0000</td><td>0002</td><td>0000</td><td>[...]&lt;=......</td><td></td></tr><tr><td>0x0100</td><td>0085</td><td>0400</td><td>0040</td><td>0004</td><td>0000</td><td>0000</td><td>003f</td><td>0024</td><td>[...]@......?.$</td><td></td></tr><tr><td>0x0110</td><td>0000</td><td>0000</td><td>0000</td><td>0000</td><td>0000</td><td>0000</td><td>0000</td><td>0000</td><td>[...]......</td><td></td></tr><tr><td>0x0120</td><td>0000</td><td>0000</td><td>0000</td><td>0000</td><td>0000</td><td>0000</td><td>0000</td><td>0000</td><td>[...]......</td><td></td></tr><tr><td>0x0130</td><td>0000</td><td>0000</td><td>0033</td><td>0004</td><td>0000</td><td>0000</td><td>002a</td><td>0073</td><td>[...]......*s</td><td></td></tr><tr><td>0x0140</td><td>000a</td><td>0078</td><td>9ced</td><td>cc21</td><td>1282</td><td>5014</td><td>40d1</td><td>3f43</td><td>[...]x...!...P.@?C</td><td></td></tr><tr><td>0x0150</td><td>7523</td><td>3651</td><td>414c</td><td>66b2</td><td>994c</td><td>1419</td><td>9bd9</td><td>ec7e</td><td>u#6QALf...L......~</td><td></td></tr><tr><td>0x0160</td><td>5c82</td><td>ab52</td><td>5e72</td><td>de0a</td><td>0ce7</td><td>c41b</td><td>ee74</td><td>996f</td><td>[...]R^r......t.o</td><td></td></tr><tr><td>0x0170</td><td>75f9</td><td>b15a</td><td>bf5f</td><td>4d35</td><td>7df3</td><td>36e7</td><td>53e4</td><td>5dce</td><td>u...Z._M5}.6.S.].</td><td></td></tr><tr><td>0x0180</td><td>7de4</td><td>7dce</td><td>e7c8</td><td>4dce</td><td>43e4</td><td>36e7</td><td>31f2</td><td>21e7</td><td>[...]...M.C.6.1!.</td><td></td></tr><tr><td>0x0190</td><td>6b59</td><td>7297</td><td>f33d</td><td>f231</td><td>e747</td><td>4cea</td><td>4dca</td><td>cfaa</td><td>kYr...=1.GL.M...</td><td></td></tr><tr><td>0x01a0</td><td>0000</td><td>0000</td><td>0000</td><td>0000</td><td>0000</td><td>0000</td><td>000fc</td><td>ad0f</td><td>[...]......</td><td></td></tr><tr><td>0x01b0</td><td>c16c</td><td>2917</td><td>0000</td><td>0000</td><td></td><td></td><td></td><td></td><td>[...]......</td><td></td></tr></table>

# Interface IP addresses

An FGCP cluster communicates heartbeat packets using Layer 2 frames over the physical heartbeat interface, but it also communicates other synchronization traffic, logs, and locally generated traffic from subordinate devices over Layer 3 IP packets. Additional virtual interfaces are created in the hidden vsys_ha VDOM, which need to be addressed with IPv4 addresses. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/63196aa6-1849-4496-8493-141572c2f4aa/a27cdd9ea83724f65d328550c7e9c871d9266ca7e1ac2709889fd4fafe708a11.jpg)


The FGCP uses link-local IPv4 addresses (see RFC 3927) in the 169.254.0.x range for the virtual HA heartbeat interface (port_ha) and for the inter-VDOM link interfaces between the vsys_ha and management VDOM. When members join an HA cluster, each member's heartbeat interface (port_ha) is assigned an IP 

address from the range of 169.254.0.1 to 169.254.0.63/26. HA inter-VDOM link interfaces (havdlink0 and havdlink1) are assigned IP address from the range of 169.254.0.65 to 169.254.0.66/26. 

The IP address that is assigned to a virtual heartbeat interface depends on the serial number priority of the member. Higher serial numbers have a higher priority, and therefore a lower serialno_prio number, for example: 

```python
# diagnose sys ha status
...
FGVM08TM20002002: Secondary, serialno_prio=0, usrpriority=128, hostname=FGVM08TM20002002
FGVM08TM19003001: Primary, serialno_prio=1, usrpriority=128, hostname=FGVM08TM19003001 
```

The member with serialno_prio ${ } = 0$ is assigned IP address 169.254.0.1, serialno_prio $^ { = 1 }$ is assigned 169.254.0.2, and so forth. 

# To view the HA heartbeat interface IP address of the primary unit:

```txt
get system ha status  
...  
vcluster 1: work 169.254.0.2  
... 
```

# To view all the assigned IP addresses of a device:

```txt
# diagnose ip address list  
IP=172.16.151.84->172.16.151.84/255.255.255.0 index=3 devname=port1  
IP=192.168.2.204->192.168.2.204/255.255.255.0 index=6 devname=port2  
IP=10.10.10.1->10.10.10.1/255.255.255.0 index=9 devname=port3  
IP=127.0.0.1->127.0.0.1/255.0.0.0 index=13 devname=root  
IP=127.0.0.1->127.0.0.1/255.0.0.0 index=16 devname=vsys_ta  
IP=169.254.0.2->169.254.0.2/255.255.255.192 index=17 devname=port_ta  
IP=127.0.0.1->127.0.0.1/255.0.0.0 index=18 devname=vsys_fgfm  
IP=169.254.0.65->169.254.0.65/255.255.255.192 index=19 devname=havdlink0  
IP=169.254.0.66->169.254.0.66/255.255.255.192 index=20 devname=havdlink1 
```

When generating traffic from a subordinate unit, traffic will be routed to the primary unit’s port_ha virtual heartbeat interface. From there, if traffic is destined to another network, the traffic is routed from the vsys_ ha VDOM to the management VDOM by the havdlink interfaces. 

Use the execute traceroute command on the subordinate unit to display HA heartbeat IP addresses and the HA inter-VDOM link IP addresses. 

# To trace the route to an IP address on a subordinate unit:

```txt
# execute ha manage 1
# execute traceroute 172.20.20.10
traceroute to 172.20.20.10 (172.20.20.10), 32 hops max, 72 byte packets
1 169.254.0.1 0 ms 0 ms 0 ms
2 169.254.0.66 0 ms 0 ms 0 ms
3 172.20.20.10 0 ms 0 ms 0 ms 
```