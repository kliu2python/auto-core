```txt
user="admin" ui="GUI(192.168.1.69)" method="GET" path="system.sandbox" action="connection" status="200" url="/api/v2/monitor/system/sandbox/connection?vdom=root" 
```

```txt
date=2022-02-02 time=15:52:06 eventtime=1643845926755869998 tz=-0800" logid="0116047301"
type="event" subtype="rest-api" level="information" vd="root" logdesc="REST API request success"
user="admin" ui="GUI(192.168.1.69)" method="GET" path="system.firmware" status="200"
url="/api/v2/monitor/system/firmware?vdom=root" 
```

# Event Logs $>$ IOC Detection

# Log configuration requirements

```txt
config log setting set local-out enable set local-out-ioc-detection enable end 
```

# Sample log

```html
date=2021-12-20 time=16:43:54 eventtime=1640047434839814226 tz=-0800" logid="0100020214"
type="event" subtype="system" level="warning" vd="root" logdesc="Locally generated traffic goes to IoC location" srcip=172.16.200.2 srcport=18047 dstip=223.205.1.54 dstport=514 session_id=23563
proto=6 
```

```txt
Corresponding Traffic Log #  
date=2021-12-20 time=16:45:18 eventtime=1640047518959313316 tz=-0800" logid="0001000014"  
type="traffic" subtype="local" level="notice" vd="root" srcip=172.16.200.2 srcport=18047  
srcintf="unknown-0" srcintfrole="undefined" dstip=223.205.1.54 dstport=514 dstintf="port2"  
dstintfrole="undefined" srccountry="Reserved" dstcountry="Thailand" sessionid=23632 proto=6  
action="timeout" policyid=0 service="tcp/514" trandisp="noop" app="tcp/514" duration=17  
sentbyte=240 rcvdkbyte=0 sentpkt=4 rcvdpkt=0 appeCat="unscanned" dsthwvendor="Fortinet"  
masterdstmac="e8:1c:ba:c2:86:63" dstmac="e8:1c:ba:c2:86:63" dstserver=0 
```

# Security Logs $>$ Antivirus

# Log configuration requirements

```txt
config antivirus profile  
edit "test-av"  
config http  
set av-scan block  
end  
set av-virus-log enable  
set av-block-log enable  
next  
end 
```

```tcl
config firewall policy  
edit 1  
set srcintf "port12"  
set dstintf "port11"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set av-profile "test-av"  
set logtraffic utm  
set nat enable  
next  
end 
```

# Sample log

```html
date=2019-05-13 time=11:45:03 logid="0211008192" type="utm" subtype="virus" eventtype="infected" level="warning" vd="vdom1" eventtime=1557773103767393505 msg="File is infected." action="blocked" service="HTTP" sessionid=359260 srcip=10.1.100.11 dstip=172.16.200.55 srcport=60446 dstport=80 srcintf="port12" srcintfrole="undefined" dstintf="port11" dstintfrole="undefined" policyid=4 proto=6 direction="incoming" filename="eicar.com" quarskip="File-was-not-quarantined." virus="EICAR_TEST_FILE" dtype="Virus" ref="http://www.fortinet.com/ve?vn=EICAR_TEST_FILE" virusid=2172 url="http://172.16.200.55/virus/eicar.com" profile="g-default" agent="curl/7.47.0" analyticscksum="275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f" analyticsssubmit="false" crscore=50 craction=2 crlevel="critical" 
```

```txt
Corresponding Traffic Log #  
date=2019-05-13 time=11:45:04 logid="0000000013" type="traffic" subtype="forward" level="notice"  
vd="vdom1" eventtime=1557773104815101919 srcip=10.1.100.11 srcport=60446 srcintf="port12"  
srcintfrole="undefined" dstip=172.16.200.55 dstport=80 dstintf="port11" dstintfrole="undefined"  
srcuuid="48420c8a-5c88-51e9-0424-a37f9e74621e" dstuuid="187d6f46-5c86-51e9-70a0-fadfc349c3e"  
poluuid="3888b41a-5c88-51e9-cb32-1c32c66b4edf" sessionid=359260 proto=6 action="close" policyid=4  
policytype="policy" service="HTTP" dstcountry="Reserved" srccountry="Reserved" trandisp="snat"  
transip=172.16.200.2 transport=60446 appid=15893 app="HTTP.BROWSER" appcat="Web.Customer"  
apprisk="medium" applist="g-default" duration=1 sentbyte=412 rcvbyte=2286 sentpkt=6 rcvpkt=6  
wanin=313 wanout=92 lanin=92 lanout=92 utmaction="block" countav=1 countapp=1 crscore=50  
craction=2 osname="Ubuntu" mastersrcmac="a2:e9:00:ec:40:01" srcmac="a2:e9:00:ec:40:01" srcserver=0  
utmref=65497-770 
```

# Security Logs $>$ Web Filter

# Log configuration requirements

```txt
config webfilter profile edit "test-webfilter" set web-content-log enable set web-filter-activex-log enable 
```

```txt
set web-filter-command-block-log enable  
set web-filter-cocoa-log enable  
set web-filter-applet-log enable  
set web-filter-jscript-log enable  
set web-filter-js-log enable  
set web-filter-vbs-log enable  
set web-filter-unknown-log enable  
set web-filter-referer-log enable  
set web-filter-cocoa-removal-log enable  
set web-uri-log enable  
set web-invalid-domain-log enable  
set web-ftgd-err-log enable  
set web-ftgd-quota-usage enable  
next  
end 
```

```txt
config firewall policy  
edit 1  
set name "v4-out"  
set srcintf "port12"  
set dstintf "port11"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set logtraffic utm  
set utm-status enable  
set webfilter-profile "test-webfilter"  
set nat enable  
next  
end 
```

# Sample log

```html
date=2019-05-13 time=16:29:45 logid="0316013056" type="utm" subtype="webfilter" eventtype="ftgd_blk" level="warning" vd="vdom1" eventtime=1557790184975119738 policyid=1 sessionid=381780 srcip=10.1.100.11 srcport=44258 srcintf="port12" srcintfrole="undefined" dstip=185.244.31.158 dstport=80 dstintf="port11" dstintfrole="undefined" proto=6 service="HTTP" hostname="morrishittu.ddns.net" profile="test-webfilter" action="blocked" requtype="direct" url="/sentbyte=84 rcvbyte=0 direction="outgoing" msg="URL belongs to a denied category in policy" method="domain" cat=26 catdesc="Malicious Websites" crscore=30 craction=4194304 crlevel="high" 
```

```txt
Corresponding traffic log #  
date=2019-05-13 time=16:29:50 logid="000000013" type="traffic" subtype="forward" level="notice"  
vd="vdom1" eventtime=1557790190452146185 srcip=10.1.100.11 srcport=44258 srcintf="port12"  
srcintfrole="undefined" dstip=185.244.31.158 dstport=80 dstintf="port11" dstintfrole="undefined"  
srcuuid="ae28f494-5735-51e9-f247-d1d2ce663f4b" dstuuid="ae28f494-5735-51e9-f247-d1d2ce663f4b"  
poluuid="ccb269e0-5735-51e9-a218-a397dd08b7eb" sessionid=381780 proto=6 action="close" policyid=1  
policytype="policy" service="HTTP" dstcountry="Germany" srccountry="Reserved" trandisp="snat"  
transip=172.16.200.2 transport=44258 duration=5 sentbyte=736 rcvbyte=3138 sentpkt=14 rcvpkt=5 
```

```html
appcat="unscanned" utmaction="block" countweb=1 crscore=30 craction=4194304 osname="Ubuntu" mastersrcmac="a2:e9:00:ec:40:01" srcmac="a2:e9:00:ec:40:01" srcserver=0 utmref=65497-796 
```

# Security Logs $>$ DNS Query


Log configuration requirements


```txt
config dnsfilter profile  
edit "dnsfilter_fgd"  
config ftgd-dns  
set options error-allow  
end  
set log-all-domain enable  
set block-botnet enable  
next  
end 
```

```tcl
config firewall policy  
edit 1  
set srcintf "port12"  
set dstintf "port11"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set dnsfilter-profile "dnsfilter_fgd"  
set logtraffic utm  
set nat enable  
next  
end 
```


Sample log


```html
date=2019-05-15 time=15:05:49 logid="1501054802" type="utm" subtype="dns" eventtype="dns-response" level="notice" vd="vdom1" eventtime=1557957949740931155 policyid=1 sessionid=6887 srcip=10.1.100.22 srcport=50002 srcintf="port12" srcintfrole="undefined" dstip=172.16.100.100 dstport=53 dstintf="port11" dstintfrole="undefined" proto=17 profile="dnsfilter_fgd" srcmac="a2:e9:00:ec:40:41" xid=57945 qname="changelogs.ubuntu.com" qtype="AAAA" qtypeval=28 qclass="IN" ipaddr="2001:67c:1560:8008::11" msg="Domain is monitored" action="pass" cat=52 catdesc="Information Technology" 
```

```html
date=2019-05-15 time=15:05:49 logid="1500054000" type="utm" subtype="dns" eventtype="dns-query" level="information" vd="vdom1" eventtime=1557957949653103543 policyid=1 sessionid=6887 srcip=10.1.100.22 srcport=50002 srcintf="port12" srcintfrole="undefined" dstip=172.16.100.100 dstport=53 dstintf="port11" dstintfrole="undefined" proto=17 profile="dnsfilter_fgd" srcmac="a2:e9:00:ec:40:41" xid=57945 qname="changelogs.ubuntu.com" qtype="AAAA" qtypeval=28 qclass="IN" 
```

```txt
Corresponding traffic log #  
date=2019-05-15 time=15:08:49 logid="000000013" type="traffic" subtype="forward" level="notice"  
vd="vdom1" eventtime=1557958129950003945 srcip=10.1.100.22 srcport=50002 srcinf="port12"  
srcintfrole="undefined" dstip=172.16.100.100 dstport=53 dstinf="port11" dstintfrole="undefined"  
srcuuid="ae28f494-5735-51e9-f247-d1d2ce663f4b" dstuuid="ae28f494-5735-51e9-f247-d1d2ce663f4b"  
poluuid="ccb269e0-5735-51e9-a218-a397dd08b7eb" sessionid=6887 proto=17 action="accept" policyid=1  
policytype="policy" service="DNS" dstcountry="Reserved" srccountry="Reserved" trandisp="snat"  
transip=172.16.200.2 transport=50002 duration=180 sentbyte=67 rcvbyte=207 sentpkt=1 rcvpkt=1  
appcat="unscanned" utmaction="allow" countdns=1 osname="Linux" mastersrcmac="a2:e9:00:ec:40:41"  
srcmac="a2:e9:00:ec:40:41" srcserver=0 utmref=65495-306 
```

# Security Logs $>$ Application Control

# Log configuration requirements

```txt
log enabled by default in application profile entry   
config application list edit "block-social.media" set other-application-log enable config entries edit 1 set category 25623 set log enable next end next   
end 
```

```txt
config firewall policy edit 1 set name "to_Internet" set srcintf "port10" set dstintf "port9" set srcaddr "all" set dstaddr "all" set action accept set schedule "always" set service "ALL" set utm-status enable set logtraffic utm set application-list "block-social.media" set ssl-ssh-profile "deep-inspection" set nat enable next end 
```

# Sample log

date=2019-05-15 time=18:03:36 logid="1059028704" type $=$ "utm" subtype="app-ctrl" eventtype="appctrl-all" level ${ } . = { }$ "information" vd $=$ "root" eventtime=1557968615 appid=40568 srcip=10.1.100.22 dstip=195.8.215.136 srcport=50798 dstport=443 srcintf="port10" srcintfrole $^ { 1 = }$ "lan" dstintf="port9" dstintfrole $=$ "wan" proto ${ } = 6$ service $=$ "HTTPS" direction="outgoing" policyid=1 sessionid=4414 applist $=$ "block-social.media" appcat $=$ "Web.Client" app $^ { 1 = }$ "HTTPS.BROWSER" action $=$ "pass" hostname $=$ "www.dailymotion.com" incidentserialno $=$ 1962906680 url $=$ "/" msg="Web.Client: HTTPS.BROWSER," apprisk $\circeq$ "medium" scertcname="*.dailymotion.com" scertissuer $=$ "DigiCert SHA2 High Assurance Server CA" 

date=2019-05-15 time=18:03:35 logid="1059028705" type $=$ "utm" subtype="app-ctrl" eventtype $=$ "appctrl-all" level ${ } . = { }$ "warning" vd $=$ "root" eventtime=1557968615 appid=16072 srcip=10.1.100.22 dstip=195.8.215.136 srcport=50798 dstport $= 4 4 3$ srcintf="port10" srcintfrole $=$ "lan" dstintf $=$ "port9" dstintfrole $=$ "wan" proto ${ } = 6$ service $=$ "HTTPS" direction="incoming" policyid=1 sessionid=4414 applist $\mathbf { \sigma } =$ "block-social.media" appcat $\mathbf { \sigma } =$ "Video/Audio" app $=$ "Dailymotion" action $=$ "block" hostname $=$ "www.dailymotion.com" incidentserialno=1962906682 url ${ } . = { }$ "/" msg $=$ "Video/Audio: Dailymotion," apprisk $=$ "elevated" 

date=2019-05-15 time=18:03:35 logid="1059028705" type $=$ "utm" subtype="app-ctrl" eventtype $=$ "appctrl-all" level $=$ "warning" vd="root" eventtime=1557968615 appid=16072 srcip=10.1.100.22 dstip=195.8.215.136 srcport=50798 dstport=443 srcintf="port10" srcintfrole $=$ "lan" dstintf="port9" dstintfrole $=$ "wan" proto ${ } = 6$ service="HTTPS" direction $\mid =$ "incoming" policyid=1 sessionid=4414 applist $=$ "block-social.media" appcat $=$ "Video/Audio" app $=$ "Dailymotion" action="block" hostname $=$ "www.dailymotion.com" incidentserialno=1962906681 url ${ } . = { }$ "/" msg="Video/Audio: Dailymotion," apprisk $=$ "elevated" 

# Corresponding Traffic Log # date=2019-05-15 time=18:03:41 logid $=$ "0000000013" type $^ { \ast = }$ "traffic" subtype $=$ "forward" level="notice" vd="root" eventtime=1557968619 srcip=10.1.100.22 srcport=50798 srcintf $\stackrel { \cdot } { = }$ "port10" srcintfrole $^ { \ast = }$ "lan" dstip=195.8.215.136 dstport ${ _ { \sum } } 4 4 3$ dstintf="port9" dstintfrole $=$ "wan" poluuid="d8ce7a90-7763-51e9-e2be-741294c96f31" sessionid=4414 proto ${ \ = } 6$ action="client-rst" policyid $^ { = 1 }$ policytype $=$ "policy" service $=$ "HTTPS" dstcountry="France" srccountry="Reserved" trandisp $=$ "snat" transip=172.16.200.10 transport=50798 appid=16072 app $^ { 1 = }$ "Dailymotion" appcat $=$ "Video/Audio" apprisk $=$ "elevated" applist $=$ "block-social.media" appact $=$ "drop-session" duration ${ = } 5$ sentbyte=1150 rcvdbyte=7039 sentpkt $^ { = 1 3 }$ utmaction $=$ "block" countapp $^ { = 3 }$ devtype $=$ "Unknown" devcategory="None" mastersrcmac $=$ "00:0c:29:51:38:5e" srcmac="00:0c:29:51:38:5e" srcserver ${ \boldsymbol { \mathsf { \Pi } } } = { \boldsymbol { \mathsf { 0 } } }$ utmref=0-330 

# Security Logs $>$ Intrusion Prevention

# Log configuration requirements

```txt
log enabled by default in ips sensor config ips sensor edit "block-critical-ips" config entries edit 1 set severity critical set status enable 
```

```txt
set action block set log enable next end next end config firewall policy edit 1 set name "to_Internet" set srcintf "port10" set dstintf "port9" set srcaddr "all" set dstaddr "all" set action accept set schedule "always" set service "ALL" set utm-status enable set logtraffic utm set ips-sensor "block-critical-ips" set nat enable next end 
```

# Sample log

```html
date=2019-05-15 time=17:56:41 logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="root" eventtime=1557968201 severity="critical" srcip=10.1.100.22 srccountry="Reserved" dstip=172.16.200.55 srcintf="port10" srcintfrole="lan" dstintf="port9" dstintfrole="wan" sessionid=4017 action="dropped" proto=6 service="HTTP" policyid=1 attack="AdobeFlash.newfunctionHandling.Code Execution" srcport=46810 dstport=80 hostname="172.16.200.55" url="/ips/sig1.pdf" direction="incoming" attackid=23305 profile="block-critical-ips" ref="http://www.fortinet.com/ids/VID23305" incidentserialno=582633933 msg="applications3: AdobeFlash.newfunctionHandling.Code Execution," crscore=50 caction=4096 crlevel="critical" 
```

```html
Corresponding Traffic Log # date=2019-05-15 time=17:58:10 logid="000000013" type="traffic" subtype="forward" level="notice" vd="root" eventtime=1557968289 srcip=10.1.100.22 srcport=46810 srcintf="port10" srcintfrole="lan" dstip=172.16.200.55 dstport=80 dstintf="port9" dstintfrole="wan" poluuid="d8ce7a90-7763-51e9-e2be-741294c96f31" sessionid=4017 proto=6 action="close" policyid=1 policytype="policy" service="HTTP" dstcountry="Reserved" srccountry="Reserved" trandisp="snat" transip=172.16.200.10 transport=46810 duration=89 sentbyte=565 rcvbyte=9112 sentpkt=9 rcvdpkt=8 appcat="unscanned" utmaction="block" countips=1 crscore=50 craction=4096 devtype="Unknown" devcategory="None" mastersrcmac="00:0c:29:51:38:5e" srcmac="00:0c:29:51:38:5e" srcserver=0 utmref=0-302 
```

# Security Logs $>$ Anomaly


Log configuration requirements


```txt
config firewalldDoS-policy edit1 setinterface"port12" setsrcaddr"all" setdstaddr"all" setservice"ALL" config anomaly edit"icmp_flood" setstatus enable set log enable set action block set threshold 50 next end next end 
```


Sample log


```html
date=2019-05-13 time=17:05:59 logid="0720018433" type="utm" subtype="anomaly" eventtype="anomaly" level="alert" vd="vdom1" eventtime=1557792359461869329 severity="critical" srcip=10.1.100.11 srccountry="Reserved" dstip=172.16.200.55 srcintf="port12" srcintfrole="undefined" sessionid=0 action="clear_session" proto=1 service="PING" count=1 attack="icmp_flood" icmpid="0x1474" icmptype="0x08" icmcode="0x00" attackid=16777316 policyid=1 policytype="DoS-policy" ref="http://www.fortinet.com/ids/VID16777316" msg="anomaly: icmp_flood, 51 > threshold 50" crscore=50 craction=4096 crlevel="critical" 
```

# Security Logs $>$ Data Loss Prevention


Log configuration requirements


```txt
config dlp profile edit "dlp-file-type-test" set comment '' set REPLACemsg-group'' config filter edit 1 set name'' set severity medium set type file set proto http-get http-post ftp set filter-by file-type set file-type 1 set archive enable set action block 
```

```txt
next end set dlp-log enable next end   
config firewall policy edit 1 set name "to_Internet" set srcintf "port10" set dstintf "port9" set srcaddr "all" set dstaddr "all" set action accept set schedule "always" set service "ALL" set utm-status enable set inspection-mode proxy set logtraffic utm set dlp-profile "dlp-file-type-test" set ssl-ssh-profile "deep-inspection" set nat enable next end 
```

# Sample log

```txt
date=2022-02-03 time=17:45:30 eventtime=1643938572487964255 tz=-0800" logid="0954024576" type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="root" filteridx=1 dlpextra="dlp-filesize11" FILTERtype="file-type" filtercat="file" severity="medium" policyid=1 policytype="policy" sessionid=156237 epoch=300501327 eventid=0 srcip=10.1.100.22 srcport=50354 srccountry="Reserved" srcintf="port10" srcintfrole="lan" dstip=52.216.177.83 dstport=443 dstcountry="United States" dstintf="port9" dstintfrole="wan" proto=6 service="HTTPS" filetype="pdf" direction="incoming" action="block" hostname="fortinetweb.s3.amazon.com"  
url="https://172.16.200.88/dlp/files/fortiauto.pdf" forwardedfor="192.168.0.99"  
agent="curl/7.56.0" httpmethod="GET" referrerurl="https://example.com/referer.html"  
filename="fortiauto.pdf" filesize=285442 profile="dlp-file-type-test" rawdata="x-forwarded-for=192.168.0.99|Response-Content-Type=application/pdf" 
```

```txt
Corresponding Traffic Log #  
date=2022-02-03 time=17:45:34 logid="0000000013" type="traffic" subtype="forward" level="notice"  
vd="root" eventtime=1557967534 srcip=10.1.100.22 srcport=50354 srcintf="port10" srcintfrole="lan"  
dstip=52.216.177.83 dstport=443 dstintf="port9" dstintfrole="wan" poluuid="d8ce7a90-7763-51e9-e2be-741294c96f31" sessionid=3423 proto=6 action="server-rst" policyid=1 policytype="policy"  
service="HTTPS" dstcountry="United States" srccountry="Reserved" trandisp="snat"  
transip=172.16.200.10 transport=50354 duration=5 sentbyte=2314 rcvdbyte=5266 sentpkt=33 rcvdpkt=12  
appcat="unscanned" wanin=43936 wanout=710 lanin=753 lanout=753 utmaction="block" countdlp=1  
crscore=5 craction=262144 crlevel="low" devtype="Unknown" devcategory="None"  
mastersrcmac="00:0c:29:51:38:5e" srcmac="00:0c:29:51:38:5e" srcserver=0 utmref=0-152 
```

# Security Logs $>$ SSH and Security Logs > SSL


Log configuration requirements


```txt
config ssh-filter profile edit "ssh-deepscan" set block shell set log shell set default-command-log disable next end 
```

```txt
config firewall policy edit 1 set srcintf"port21" set dstintf"port23" set srcaddr "all" set dstaddr "all" set action accept set schedule "always" set service "ALL" set utm-status enable set inspection-mode proxy set ssh-filter-profile "ssh-deepscan" set profile-protocol-options "protocol" set ssl-ssh-profile "ssl" set nat enable next end 
```


For SSL-Traffic-log, enable logtraffic all


```tcl
config firewall policy  
edit 1  
set srcintf "dmz"  
set dstintf "wan1"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set inspection-mode proxy  
set logtraffic all  
set ssl-ssh-profile "deep-inspection"  
set nat enable  
next  
end 
```

# For SSL-UTM-log

#EVENTTYPE="SSL-ANOMALIES" 

By default, ssl-anomaly-log is enabled. 

```batch
config firewallssl-ssh-profile edit"deep-inspection" setcomment"Read-only deep inspection profile." set server-cert-mode re-sign set caname"Fortinet_CA_SSL" set untrusted-caname"Fortinet_CA_untrusted" set ssl-anomaly-log enable set ssl-exemption-log disable set ssl-negotiation-log disable setrpc-over-https disable set mapi-over-https disable set use-ssl-server disable next end 
```

# EVENTTYPE $=$ "SSL-EXEMPT" 

Enable ssl-exemption-log to generate ssl-utm-exempt log. 

```txt
config firewall SSL-ssh-profile edit"deep-inspection" setcomment"Read-only deep inspection profile." set server-cert-mode re-sign set caname "Fortinet_CA_SSL" set untrusted-caname "Fortinet_CA_untrusted" setssl-anomaly-log enable setssl-exemption-log enable setssl-negotiation-log disable setrpc-over-https disable set mapi-over-https disable set use-ssl-server disable next end 
```

# EVENTTYPE $=$ "SSL-negotiation" 

Enable ssl-negotiation-log to log SSL negotiation. Enable ssl-server-cert-log to log server certificate information. Enable ssl-handshake-log to log TLS handshakes. 

```batch
config firewallssl-ssh-profile edit"deep-inspection" setcomment"Read-only deep inspection profile." set server-cert-mode re-sign set caname "Fortinet_CA_SSL" set untrusted-caname "Fortinet_CA_untrusted" set ssl-anomaly-log enable 
```

```txt
set ssl-exemption-log enable  
set ssl-negotiation-log enable  
set rpc-over-https disable  
set mapi-over-https disable  
set use-ssl-server disable  
set ssl-server-cert-log enable  
set ssl-handshake-log enable  
next  
end 
```

# Sample log for SSH

```html
date=2019-05-15 time=16:18:17 logid="1601061010" type="utm" subtype="ssh" eventtype="ssh-channel" level="warning" vd="vdom1" eventtime=1557962296 policyid=1 sessionid=344 profile="ssh-deepscan" srcip=10.1.100.11 srcport=43580 dstip=172.16.200.44 dstport=22 srcintf="port21" srcintfrole="undefined" dstintf="port23" dstintfrole="undefined" proto=6 action="blocked" direction="outgoing" login="root" channeltype="shell" 
```

```txt
Corresponding Traffic Log #  
date=2019-05-15 time=16:18:18 logid="0000000013" type="traffic" subtype="forward" level="notice"  
vd="vdom1" eventtime=1557962298 srcip=10.1.100.11 srcport=43580 srcintf="port21"  
srcintfrole="undefined" dstip=172.16.200.44 dstport=22 dstintf="port23" dstintfrole="undefined"  
poluuid="49871fae-7371-51e9-17b4-43c7ff119195" sessionid=344 proto=6 action="close" policyid=1  
policytype="policy" service="SSH" dstcountry="Reserved" srccountry="Reserved" trandisp="snat"  
transip=172.16.200.171 transport=43580 duration=8 sentbyte=3093 rcvbyte=2973 sentpkt=18  
rcvdpkt=16 appcat="unscanned" utmaction="block" countssh=1 utmref=65535-0 
```

# Sample log for SSL

# For SSL-Traffic-log

```html
date=2019-05-16 time=10:08:26 logid="000000013" type="traffic" subtype="forward" level="notice" vd="root" eventtime=1558026506763925658 srcip=10.1.100.66 srcport=38572 srcintf="dmz" srcintfrole="dmz" dstip=104.154.89.105 dstport=443 dstintf="wan1" dstintfrole="wan" poluuid="a17c0a38-75c6-51e9-4c0d-d547347b63e5" sessionid=100 proto=6 action="server-rst" policyid=1 policytype="policy" service="HTTPS" dstcountry="United States" srccountry="Reserved" trandisp="snat" transip=172.16.200.11 transport=38572 duration=5 sentbyte=930 rcvbyte=6832 sentpkt=11 rcvdpkt=19 appcat="unscanned" wanin=1779 wanout=350 lanin=754 lanout=754 utmaction="block" countssl=1 crscore=5 craction=262144 crlevel="low" utmref=65467-0 
```

# For SSL-UTM-log

```txt
EVENTTYPE="SSL-ANOMALIES" 
```

```txt
date=2019-03-28 time=10:44:53 logid="1700062002" type="utm" subtype="ssl" eventtype="ssl-anomalies" level="warning" vd="vdom1" eventtime=1553795092 policyid=1 sessionid=10796 service="HTTPS" srcip=10.1.100.66 srcport=43602 dstip=104.154.89.105 dstport=443 srcintf="port2" srcintfrole="undefined" dstintf="port3" dstintfrole="undefined" proto=6 action="blocked" msg="Server certificate blocked" reason="block-certInvalid" 
```

date=2019-03-28 time=10:51:17 logid="1700062002" type $=$ "utm" subtype="ssl" eventtype $^ { \ast = }$ "sslanomalies" level $\mathbf { \Psi } _ { \cdot } =$ "warning" vd $=$ "vdom1" eventtime=1553795476 policyid=1 sessionid=11110 service $=$ "HTTPS" srcip=10.1.100.66 srcport=49076 dstip=172.16.200.99 dstport $= 4 4 3$ srcintf $\dot { } = \mathbf { \nabla }$ "port2" srcintfrole $=$ "undefined" dstintf $\circeq$ "port3" dstintfrole $=$ "undefined" proto ${ \ = } 6$ action $\mid =$ "blocked" msg="Server certificate blocked" reason $| =$ "block-cert-untrusted" 

date=2019-03-28 time=10:55:43 logid="1700062002" type $=$ "utm" subtype="ssl" eventtype $^ { \ast = }$ "sslanomalies" level $\mathbf { \Psi } _ { \cdot } =$ "warning" vd $=$ "vdom1" eventtime $^ { 1 = }$ 1553795742 policyid=1 sessionid=11334 service $=$ "HTTPS" srcip=10.1.100.66 srcport=49082 dstip=172.16.200.99 dstport $= 4 4 3$ srcintf $\dot { } = \mathbf { \nabla }$ "port2" srcintfrole $=$ "undefined" dstintf="port3" dstintfrole $=$ "undefined" proto ${ } = 6$ action $=$ "blocked" msg="Server certificate blocked" reason $=$ "block-cert-req" 

date=2019-03-28 time=10:57:42 logid="1700062053" type $=$ "utm" subtype="ssl" eventtype $^ { \ast = }$ "sslanomalies" level $\mathbf { \Psi } _ { \cdot } =$ "warning" vd="vdom1" eventtime=1553795861 policyid=1 sessionid=11424 service $=$ "SMTPS" profile $=$ "block-unsupported-ssl" srcip=10.1.100.66 srcport=41296 dstip=172.16.200.99 dstport $\mathtt { \Gamma } = 8 6 8 \theta$ srcintf="port2" srcintfrole $^ { \ast = }$ "undefined" dstintf $=$ unknown-0 dstintfrole $=$ "undefined" proto ${ = } 6$ action $=$ "blocked" msg="Connection is blocked due to unsupported SSL traffic" reason="malformed input" 

date=2019-03-28 time=11:00:17 logid="1700062002" type $=$ "utm" subtype="ssl" eventtype $^ { \ast = }$ "sslanomalies" level $\mathbf { \Psi } _ { \cdot } =$ "warning" vd $=$ "vdom1" eventtime $^ { 1 = }$ 1553796016 policyid=1 sessionid=11554 service $=$ "HTTPS" srcip=10.1.100.66 srcport=49088 dstip=172.16.200.99 dstport $= 4 4 3$ srcintf $=$ "port2" srcintfrole $=$ "undefined" dstintf $\circeq$ "port3" dstintfrole $=$ "undefined" proto ${ \ = } 6$ action $\mid =$ "blocked" msg="Server certificate blocked" reason $| =$ "block-cert-sni-mismatch" 

# EVENTTYPE $=$ "SSL-EXEMPT" 

date=2019-03-28 time=11:09:14 logid="1701062003" type $=$ "utm" subtype $=$ "ssl" eventtype $^ { \ast = }$ "ssl-exempt" level $=$ "notice" vd="vdom1" eventtime=1553796553 policyid=1 sessioni $\mathsf { d } { = } \mathsf { 1 } 2 0 7 9$ service $=$ "HTTPS" srcip=10.1.100.66 srcport=49102 dstip=172.16.200.99 dstport ${ _ { = 4 4 3 } }$ srcintf="port2" srcintfrole $=$ "undefined" dstintf="port3" dstintfrole $=$ "undefined" proto ${ } = 6$ action $=$ "exempt" msg="SSL connection exempted" reason="exempt-addr" 

date=2019-03-28 time=11:10:55 logid="1701062003" type $=$ "utm" subtype $=$ "ssl" eventtype $^ { \ast = }$ "ssl-exempt" level $=$ "notice" vd $=$ "vdom1" eventtime=1553796654 policyi ${ \sf d } = 1$ sessioni ${ \sf d } { = } 1 2 1 7 1$ service $=$ "HTTPS" srcip=10.1.100.66 srcport=47390 dstip=50.18.221.132 dstport ${ _ { = 4 4 3 } }$ srcintf="port2" srcintfrole $=$ "undefined" dstintf="port3" dstintfrole="undefined" proto ${ } = 6$ action $=$ "exempt" msg="SSL connection exempted" reason="exempt-ftgd-cat" 

# EVENTYPE="SSL-NEGOTIATION" 

date=2020-02-07 time=11:10:58 logid="1702062101" type $=$ "utm" subtype="ssl" eventtype $^ { \ast = }$ "sslnegotiation" level $=$ "warning" vd="vdom1" eventtime=1581102658589415731 tz="-0800" action $=$ "blocked" policyid=1 sessionid=141224 service $^ { 1 = }$ "HTTPS" profile $=$ "deep-inspection-clone" srcip=10.1.100.66 srcport=33666 dstip=172.16.200.99 dstport $\mathtt { \Gamma } = 8 6 8 \theta$ srcintf $\stackrel { \cdot } { = }$ "port2" srcintfrole $=$ "undefined" dstintf $\stackrel { \cdot } { = }$ "port3" dstintfrole $=$ "undefined" proto ${ \boldsymbol { \mathbf { \mathit { \sigma } } } } = 6$ eventsubtype $^ { \ast = }$ "unexpected-protocol" msg="SSL connection is blocked." 

date=2021-06-17 time=16:55:26 eventtime=1623974126384215772 tz="-0700" logid $=$ "1702062103" type="utm" subtype $=$ "ssl" eventtype $=$ "ssl-negotiation" level $=$ "information" vd $=$ "vdom1" action="info" policyid=1 sessionid $\mathtt { = 6 3 6 1 }$ service="HTTPS" profile $=$ "deep-inspection-clone" srcip=10.1.100.11 

```txt
srcport=48892 dstip=18.140.21.233 dstport=443 srcinf="port2" srcinfrole="undefined"  
dstinf="port3" dstinfrole="undefined" srcuuid="8666f70e-cfb9-51eb-4991-9012417d69da"  
dstuuid="8666f70e-cfb9-51eb-4991-9012417d69da" proto=6 sni="www.fortinet.com"  
eventsubtype="server-cert-info" hostname="www.fortinet.com" notbefore="2021-03-13T00:00:00Z"  
notafter="2022-04-13T23:59:59Z" issuer="DigiCert TLS RSA SHA256 2020 CA1" cn=*.fortinet.com"  
sn=*.fortinet.com; www.fortinet.com; fortinet.com" sn="000aa00a00000a00000a00a00aa000a0"  
ski="df9152b605cc18b346efb34de6907275dbddb2b3c" certhash="1d55cd34a1ed5d3f69bd825a45e04fdb2efba937"  
keyalgo="rsa" keysize=2048 
```

```txt
date=2021-06-17 time=16:55:26 eventtime=1623974126411127210 tz=-0700" logid="1702062103"
type="utm" subtype="ssl" eventtype="ssl-negotiation" level="information" vd="vdom1" action="info"
policyid=1 sessionid=6361 service="HTTPS" profile="deep-inspectionClone" srcip=10.1.100.11
srcport=48892 dstip=18.140.21.233 dstport=443 srcinf="port2" srcinfrole="undefined"
dstintf="port3" dstintfrole="undefined" srcuuid="8666f70e-cfb9-51eb-4991-9012417d69da"
dstuuid="8666f70e-cfb9-51eb-4991-9012417d69da" proto=6 TLSver="tls1.3" sni="www.fortinet.com"
cipher="0x1302" authalgo="rsa" kxproto="ecdhe" kxcurve="secp256r1" eventssubtype="handshake-done"
hostname="www.fortinet.com" handshake="full" mitm="yes" 
```

# Troubleshooting

The following topics provide information about troubleshooting logging and reporting: 

l Log-related diagnostic commands on page 4514 

l Backing up log files or dumping log messages on page 4520 

l SNMP OID for logs that failed to send on page 4522 

# Log-related diagnostic commands

This topic contains examples of commonly used log-related diagnostic commands. Local logging is handled by the locallogd daemon, and remote logging is handled by the fgtlogd daemon. 

# Log search debugging

The diagnose debug application miglogd 0x1000 command is used is to show log filter strings used by the log search backend. It also shows which log files are searched. 

# To run log search debugging:

```txt
diagnose debug application miglogd 0x1000 Debug messages will be on for 28 minutes. # diagnose debug enable 
```

```python
# Files to be searched:  
file_no=65422, start line=0, end_line=805 
```

```txt
file_no=65423, start line=0, end_line=221  
session ID=2, total logs=1028  
back ground search. process ID=2913, session_id=2  
start line=1 view line=10 pre-fetch-pages=2  
back ground search. next log file roll number is: 65422  
ID=2, total=1028, checked=806, found=806  
on-demand back ground search exit. process ID=2913, session_id=2, status=process_on-demand_pending 
```

# Log filtering

The execute log filter command can be used to define and display specific log messages based on the parameters entered. 

# To display all login system event logs:

```txt
execute log filter device disk # execute log filter category event # execute log filter field action login # execute log display Files to be searched: file_no=65523, start line=0, end_line=237 file_no=65524, start line=0, end_line=429 file_no=65525, start line=0, end_line=411 file_no=65526, start line=0, end_line=381 file_no=65527, start line=0, end_line=395 file_no=65528, start line=0, end_line=458 file_no=65529, start line=0, end_line=604 file_no=65530, start line=0, end_line=389 file_no=65531, start line=0, end_line=384 session ID=1, total logs=3697 back ground search. process ID=26240, session_id=1 start line=1 view line=10 (action "login") ID=1, total=3697, checked=238, found=5 ID=1, total=3697, checked=668, found=13 ID=1, total=3697, checked=1080, found=23 ID=1, total=3697, checked=1462, found=23 ID=1, total=3697, checked=1858, found=23 ID=1, total=3697, checked=2317, found=54 ID=1, total=3697, checked=2922, found=106 ID=1, total=3697, checked=3312, found=111 ID=1, total=3697, checked=3697, found=114 
```

# Checking the FortiGate to FortiAnalyzer connection


To check the FortiGate to FortiAnalyzer connection status:


```ini
# diagnose test application fgtlogd 1
faz: global, enabled
server=172.16.200.251, realtime=3, ssl=1, state=connected
server_log_status=Log is allowed.,
src=, mgmt_name=FGh_Log_vdom1_172.16.200.251, reliable=0, sni_prefix_type=none,
required_entitlement=none, region=ca-west-1,
logsync-enabled:1, logsyncconn_id:65535, seq_no:0
status: ver=6, used_disk=0, total_disk=0, global=0, vfid=0 conn_verified=Y
SNs: last sn update:56 seconds ago.
Sn list:
(FAZ-VMTM2200****,age=56s)
queue: qlen=0.
filter: severity=6, sz Exclude_list=0
traffic virus webfilter ips emailfilter anomaly voip dlp app-ctrl waf dns ssh ssl file-
filter icap sctp-f
filter
subcategory:
traffic: forward local multicast sniffer ztna
virus:all subcategories are enabled.
webfilter:all subcategories are enabled.
ips:all subcategories are enabled.
emailfilter:all subcategories are enabled.
anomaly:all subcategories are enabled.
voip:all subcategories are enabled.
dlp:all subcategories are enabled.
app-ctrl:all subcategories are enabled.
waf:all subcategories are enabled.
dns:all subcategories are enabled.
ssh:all subcategories are enabled.
ssl:all subcategories are enabled.
file-filter:all subcategories are enabled.
icap:all subcategories are enabled.
sctp-filter:all subcategories are enabled.
server: global, id=0, ready=1, name=172.16.200.251 addr=172.16.200.251:514
oftp-state=connected 
```


To collect debug information when FortiAnalyzer is enabled:


```txt
# diagnose debug application fgtlogd 0x100  
# <2026> __fgtlog数据分析 featset()-1680: No featset data in login packet,init the device with default value  
<2026> __on_connect()-1620: oftp is ready.  
<2026> __on_connect()-1621: status connected for global-faz.  
<2026> __check_oftp_certificate()-206: checking sn:FAZVMSTM2200**** vs cert sn:FAZVMSTM2200****  
<2026> __check_oftp_certificate()-208: Verified the certificate of peer (10.100.88.2) to match
```

```python
sn=FAZVMSTM2200****  
<2026> _faz_post_connection()-249: Certificate verification:enabled, Faz verified:1  
<2026> _send_queue_item()-549: Disconnect global-faz until receiving disk usage response.  
<2026> _send_queue_item()-555: type=0, cat=0, logcount=0, len=0  
<2026> _on_pkt_recv()-1590: dev=global-faz type=252 pkt_len=1099  
<2026> _on_pkt_recv()-1590: opt=204, opt_len=91  
<2026> _on_pkt_recv()-1590: opt=252, opt_len=996  
<2026> _process_hainfo_response()-1206: hainfo opt code=204  
<2026> _faz_process_oftpResp_hainfo_json()-447: ha mode: standalone  
<2026> __is(sn Known()-315: MATCHED: idx:0 sn:FAZVMSTM2200****  
<2026> _faz_process_oftpResp_hainfo_json()-481: Received SN:FAZVMSTM2200**** should update:0  
<2026> _process_hainfo_response()-1206: hainfo opt code=252  
<2026> _faz_process_oftpResp_hainfo_struct()-553: ha nmember:1 nvcluster:0 mode:1  
<2026> __is(sn Known()-315: MATCHED: idx:0 sn:FAZVMSTM2200****  
<2026> _faz_process_oftpResp_hainfo_struct()-559: Received SN:FAZVMSTM2200**** should update:0  
<2026> _on_pkt_recv()-1590: dev=global-faz type=1 pkt_len=1356  
<2026> _on_pkt_recv()-1590: opt=12, opt_len=16  
<2026> _on_pkt_recv()-1590: opt=51, opt_len=9  
...  
<2026> _build_ACK()-867: global-faz ready to send data.  
<2026> _process_response()-1152: checking opt code=81  
<2026> _process_response()-1152: checking opt code=81  
<2026> _process_response()-1152: checking opt code=81  
...  
<2026> _send_queue_item()-555: type=1, cat=0, logcount=0, len=0  
<2026> _send_queue_item()-555: type=7, cat=0, logcount=0, len=58  
<2026> _send_queue_item()-555: type=3, cat=10, logcount=1, len=790  
<2026> _send_queue_item()-555: type=3, cat=10, logcount=1, len=807  
<2026> _on_pkt_recv()-1590: dev=global-faz type=60 pkt_len=474  
...  
<2026> _on_pkt_recv()-1590: opt=80, opt_len=16  
<2026> _on_pkt_recv()-1590: opt=7, opt_len=446  
<2026> _on_pkt_recv()-1590: dev=global-faz type=11 pkt_len=37  
...  
<2026> _send_queue_item()-555: type=3, cat=0, logcount=1, len=1037  
<2026> _send_queue_item()-555: type=3, cat=0, logcount=1, len=1033 
```


To check the FortiGate to FortiGate Cloud connection status:


```txt
diagnose test application fgtlogd 20   
Home log server: Address:173.243.132.57:514   
Alternative log server: Address:173.243.132.121:514   
FazCloud log server: Address: oftp status: connected   
Debug zone info: Server IP: 173.243.132.57 Server port: 514 Server status: up Server log status: enabled 
```

```txt
Log quota: 500000000MB  
Log used: 599MB  
Daily volume: 1000000MB  
FDS arch pause: 0  
fams archive pause: 0 
```

# locallogd diagnostics

To check real-time log statistics by log type since the locallogd daemon start: 

```ini
# diagnose test application localogd 3  
info for vdom: root  
memory  
traffic: logs=18289 len=15921725, Sun=0 Mon=18289 Tue=0 Wed=0 Thu=0 Fri=0 Sat=0  
event: logs=286 len=115729, Sun=0 Mon=286 Tue=0 Wed=0 Thu=0 Fri=0 Sat=0  
app-ctrl: logs=10018 len=7051278, Sun=0 Mon=10018 Tue=0 Wed=0 Thu=0 Fri=0 Sat=0  
disk  
traffic: logs=18289 len=15921725, Sun=0 Mon=18289 Tue=0 Wed=0 Thu=0 Fri=0 Sat=0 compressed=1620003  
event: logs=280 len=112390, Sun=0 Mon=280 Tue=0 Wed=0 Thu=0 Fri=0 Sat=0 compressed=13157  
app-ctrl: logs=10018 len=7051278, Sun=0 Mon=10018 Tue=0 Wed=0 Thu=0 Fri=0 Sat=0 compressed=836906 
```

# fgtlogd diagnostics

To check real-time log statistics by log type since the fgtlogd daemon start: 

```txt
# diagnose test application fgtlogd 3  
info for vdom: root  
faz  
traffic: logs=11763 len=6528820, Sun=2698 Mon=3738 Tue=0 Wed=0 Thu=0 Fri=2523 Sat=2804  
compressed=1851354  
event: logs=2190 len=891772, Sun=500 Mon=400 Tue=0 Wed=0 Thu=0 Fri=786 Sat=504 compressed=713129  
app-ctrl: logs=1 len=692, Sun=0 Mon=0 Tue=0 Wed=0 Thu=0 Fri=1 Sat=0 compressed=384  
faz-cloud  
traffic: logs=11763 len=6528820, Sun=2698 Mon=3738 Tue=0 Wed=0 Thu=0 Fri=2523 Sat=2804  
event: logs=2190 len=891772, Sun=500 Mon=400 Tue=0 Wed=0 Thu=0 Fri=786 Sat=504  
app-ctrl: logs=1 len=692, Sun=0 Mon=0 Tue=0 Wed=0 Thu=0 Fri=1 Sat=0 
```

To check the remote queue and see the maximum buffered memory size: 

```txt
# diagnose test application fgtlogd 41  
cache maximum: 19569745(18MB) objects: 0 used: 0(0MB) allocated: 0(0MB)  
VDOM:root  
Memory queue for: global-faz  
queue:  
    num:0 size:0(0MB) total size:0(0MB) max:19569745(18MB) logs:0  
Confirm queue for: global-faz 
```

```txt
queue: num:0 size:0(0MB) total size:0(0MB) max:19569745(18MB) logs:0  
Memory queue for: fds  
queue: num:0 size:0(0MB) total size:0(0MB) max:19569745(18MB) logs:0  
Confirm queue for: fds  
queue: num:0 size:0(0MB) total size:0(0MB) max:19569745(18MB) logs:0 
```

# miglogd diagnostics

The miglogd daemon includes a publisher/subscriber framework that separates functions into different daemons. The miglogd daemon is responsible for building and publishing logs, while device-related details are managed by subscriber daemons. 

To enable debugging the miglogd (log daemon) at the proper debug level: 

```txt
# diagnose debug application miglogd <integer>
# diagnose debug enable 
```

To display the status or statistics at the proper debug level: 

```txt
# diagnose test application miglogd <integer>
# diagnose debug enable 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/1fa199d388279f83bdac5d3af8ad5b75a72c7466ddaf46e8e312fa7f91562d07.jpg)


When using the preceding commands, press Enter after diagnose debug application miglogd or diagnose test application miglogd to view the list of available levels. 

To check log statistics to the local/remote log device since the miglogd daemon start: 

```txt
diagnose test application miglogd 6  
mem=4288, disk=4070, alert=0, alarm=0, sys=5513, faz=4307, webt=0, fds=0  
interface-missed=208 
```

To check the miglogd daemon number: 

diagnose test application miglogd 15   
Main miglogd: $\mathsf{ID} = \mathsf{0}$ , children $= 2$ active-children $= 2$ ID $= 1$ duration $= 70465$ - ID $= 2$ duration $= 70465$ 

To increase one miglogd child: 

```txt
diagnose test application miglogd 13  
# diagnose test application miglogd 15 
```

Main miglogd: $\text{ID} = 0$ , children=3, active-children=3  
ID=1, duration=70486.  
ID=2, duration=70486.  
ID=3, duration=1. 

# To decrease one miglogd child:

```python
# diagnose test application miglogd 14
# diagnose test application miglogd 15
Main miglogd: ID=0, children=2, active-children=2
    ID=1, duration=70604.
    ID=2, duration=70604. 
```

# Backing up log files or dumping log messages

When a log issue is caused by a particular log message, it is very help to get logs from that FortiGate. This topic provides steps for using execute log backup or dumping log messages to a USB drive. 

# Backing up full logs using execute log backup

This command backs up all disk log files and is only available on FortiGates with an SSD disk. Before running execute log backup, we recommend temporarily stopping miglogd and report 

# To stop and kill miglogd and reportd:

```txt
diagnose sys process daemon-auto_restart disable miglogd  
diagnose sys process daemon-auto_restart disable reportd 
```

Or 

1. Determine the process, or thread, ID (PID) of miglogd and reportd: 

```txt
diagnose sys top 10 99 
```

2. Kill each process: 

```txt
diagnose sys kill 9 <PID> 
```

# To store the log file on a USB drive:

1. Plug in a USB drive into the FortiGate. 

2. Run this command: 

```txt
execute log backup local /usb/log.tar 
```

# To restart miglogd and reportd:

```txt
diagnose sys process daemon-auto_restart enable miglogd  
diagnose sys process daemon-auto_restart enable reportd 
```

# Dumping log messages

# To dump log messages:

1. Enable log dumping for miglogd daemon: 

```txt
(global) # diagnose test application miglogd 26 1 miglogd(1) log dumping is enabled 
```

2. Display all miglogd dumping status: 

```txt
global) # diagnose test application miglogd 26 0 255  
miglogd(0) log dumping is disabled  
miglogd(1) log dumping is enabled  
miglogd(2) log dumping is disabled 
```

```txt
(global) # diagnose test application miglogd 26 2  
miglogd(2) log dumping is enabled  
(global) # diagnose test application miglogd 26 0  
miglogd(0) log dumping is enabled  
(global) # diagnose test application miglogd 26 0 255  
miglogd(0) log dumping is enabled  
miglogd(1) log dumping is enabled  
miglogd(2) log dumping is enabled 
```

3. Let the FortiGate run and collect log messages. 

4. List the log dump files: 

```txt
(global) # diagnose test application miglogd 33  
2019-04-17 15:50:02 20828 log-1-0.dat  
2019-04-17 15:48:31 4892 log-2-0.dat 
```

5. Back up log dump files to the USB drive: 

```txt
(global) # diagnose test application miglogd 34  
Dumping file miglog1_index0.dat copied to USB disk OK.  
Dumping file miglog2_index0.dat copied to USB disk OK. 
```

6. Disable log dumping for miglogd daemon: 

```python
(global) # diagnose test application miglogd 26 0 miglogd(0) log dumping is disabled 
```

```txt
(global) # diagnose test application miglogd 26 1  
miglogd(1) log dumping is disabled  
(global) # diagnose test application miglogd 26 2  
miglogd(2) log dumping is disabled  
(global) # diagnose test application miglogd 26 0 255  
miglogd(0) log dumping is disabled  
miglogd(1) log dumping is disabled  
miglogd(2) log dumping is disabled 
```

# SNMP OID for logs that failed to send

When a syslog server encounters low-performance conditions and slows down to respond, the buffered syslog messages in the kernel might overflow after a certain number of retransmissions, causing the overflowed messages to be lost. OIDs track the lost messages or failed logs. 

SNMP query OIDs include log statistics for global log devices: 

l FORTINET-FORTIGATE-MIB:fortinet.fnFortiGateMib.fgLog.fgLogDeviceNumber 1.3.6.1.4.1.12356.101.21.1.1 

l FORTINET-FORTIGATE-MIB:fortinet.fnFortiGateMib.fgLog.fgLogDevices.fgLogDeviceTable.fgLogDeviceEntry.fgLogDeviceEntr yIndex 1.3.6.1.4.1.12356.101.21.2.1.1.1 

l FORTINET-FORTIGATE-MIB:fortinet.fnFortiGateMib.fgLog.fgLogDevices.fgLogDeviceTable.fgLogDeviceEntry.fgLogDeviceEna bled 1.3.6.1.4.1.12356.101.21.2.1.1.2 

l FORTINET-FORTIGATE-MIB:fortinet.fnFortiGateMib.fgLog.fgLogDevices.fgLogDeviceTable.fgLogDeviceEntry.fgLogDeviceNam e 1.3.6.1.4.1.12356.101.21.2.1.1.3 

l FORTINET-FORTIGATE-MIB:fortinet.fnFortiGateMib.fgLog.fgLogDevices.fgLogDeviceTable.fgLogDeviceEntry.fgLogDeviceSent Count 1.3.6.1.4.1.12356.101.21.2.1.1.4 

l FORTINET-FORTIGATE-MIB:fortinet.fnFortiGateMib.fgLog.fgLogDevices.fgLogDeviceTable.fgLogDeviceEntry.fgLogDeviceRela yedCount 1.3.6.1.4.1.12356.101.21.2.1.1.5 

l FORTINET-FORTIGATE-MIB:fortinet.fnFortiGateMib.fgLog.fgLogDevices.fgLogDeviceTable.fgLogDeviceEntry.fgLogDeviceCac hedCount 1.3.6.1.4.1.12356.101.21.2.1.1.6 

l FORTINET-FORTIGATE-MIB:fortinet.fnFortiGateMib.fgLog.fgLogDevices.fgLogDeviceTable.fgLogDeviceEntry.fgLogDeviceFaile dCount 1.3.6.1.4.1.12356.101.21.2.1.1.7 

l FORTINET-FORTIGATE-MIB:fortinet.fnFortiGateMib.fgLog.fgLogDevices.fgLogDeviceTable.fgLogDeviceEntry.fgLogDeviceDro ppedCount 1.3.6.1.4.1.12356.101.21.2.1.1.8 

Where: 

l fgLogDeviceNumber is the number of devices in the table. 

l fgLogDeviceEnabled is either 1 or 0, indicating whether the device is enabled. 

l fgLogDeviceName is the name of the device. 

A FortiGate connected to a syslog server or FortiAnalyzer generates statistics that can be seen using the diagnose test application syslogd command: 

```python
(global) # diagnose test application syslogd 4  
syslog=437, nulldev=0, webtrends=0, localout_ioc=258, alarms=0  
global log dev statistics:  
syslog 0: sent=222, failed=0, cached=0, dropped=0  
syslog 1: sent=215, failed=0, cached=0, dropped=0  
syslog 2: sent=95, failed=0, cached=0, dropped=0 
```

The same statistics are also available in snmpwalk/snmpget on the OID 1.3.6.1.4.1.12356.101.21. 

```txt
snmpwalk -v2c -c REGR-SYS 172.16.200.1 1.3.6.1.4.1.12356.101.21  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.1.1.0 = INTEGER: 9  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.1.0 = INTEGER: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.1.1 = INTEGER: 1  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.1.2 = INTEGER: 2  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.1.3 = INTEGER: 3  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.1.4 = INTEGER: 4  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.1.5 = INTEGER: 5  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.1.6 = INTEGER: 6  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.1.7 = INTEGER: 7  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.1.8 = INTEGER: 8  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.0 = INTEGER: 1  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.1 = INTEGER: 1  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.2 = INTEGER: 1  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.3 = INTEGER: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.4 = INTEGER: 1  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.5 = INTEGER: 1  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.6 = INTEGER: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.7 = INTEGER: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.8 = INTEGER: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.0 = STRING:"syslog"  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.1 = STRING:"syslog2"  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.2 = STRING:"syslog3"  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.3 = STRING:"syslog4"  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.4 = STRING:"faz"  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.5 = STRING:"faz2"  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.6 = STRING:"faz3"  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.7 = STRING:"webtrends"  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.8 = STRING:"fds"  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2, 1, 1, 4, 0 = Counter32: 254  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21, 2, 1, 1, 4, 1 = Counter32: 220  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21, 2, 1, 1, 4, 2 = Counter32: 95  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21, 2, 1, 1, 4, 3 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21, 2, 1, 1, 4, 4 = Counter32: 282  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21, 2, 1, 1, 4, 5 = Counter32: 272  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21, 2, 1, 1, 4, 6 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21, 2, 1, 1, 4, 7 = Counter32: 0 
```

```txt
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.4.8 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.5.0 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.5.1 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.5.2 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.5.3 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.5.4 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.5.5 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.5.6 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.5.7 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.5.8 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.6.0 = Gauge32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.6.1 = Gauge32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.6.2 = Gauge32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.6.3 = Gauge32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.6.4 = Gauge32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.6.5 = Gauge32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.6.6 = Gauge32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.6.7 = Gauge32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.6.8 = Gauge32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.0 = Counter32: 139  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.1 = Counter32: 139  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.2 = Counter32: 73  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.3 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.4 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.5 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.6 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.7 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.8 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2,1,1,8,0 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21,2,1,1,8,1 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21,2,1,1,8,2 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21,2,1,1,8,3 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21,2,1,1,8,4 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21,2,1,1,8,5 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21,2,1,1,8,6 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21,2,1,1,8,7 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21,2,1,1,8,8 = Counter32: 0 
```


To get the type of logging device that is attached to the FortiGate:


```batch
root@PC05:/home/tester/autolib/trunk# snmpwalk -v2c -c REGR-SYS 172.16.200.1  
1.3.6.1.4.1.12356.101.21.2.1.1.3  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.0 = STRING: "syslog"  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.1 = STRING: "syslog2"  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.2 = STRING: "syslog3"  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.3 = STRING: "syslog4"  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.4 = STRING: "faz"  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.5 = STRING: "faz2"  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.6 = STRING: "faz3"  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.7 = STRING: "webtrends"  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.8 = STRING: "fds" 
```

# To get the present state of the logging device that is attached to the FortiGate:

```txt
root@PC05:/home/tester/autolib/trunk# snmpwalk -v2c -c REGR-SYS 172.16.200.1  
1.3.6.1.4.1.12356.101.21.2.1.1.2  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.0 = INTEGER: 1  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.1 = INTEGER: 1  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.2 = INTEGER: 1  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.3 = INTEGER: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.4 = INTEGER: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.5 = INTEGER: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.6 = INTEGER: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.7 = INTEGER: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.8 = INTEGER: 0 
```

# To get the failed log count value:

```batch
root@PC05:/home/tester/autolib/trunk# snmpwalk -v2c -c REGR-SYS 172.16.200.1  
1.3.6.1.4.1.12356.101.21.2.1.1.7  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.0 = Counter32: 139  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.1 = Counter32: 139  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.2 = Counter32: 73  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.3 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.4 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.5 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.6 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.7 = Counter32: 0  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.8 = Counter32: 0 
```

# WAN optimization

Many multi-location enterprise environments reduce costs and consolidate resources by centralizing applications or providing applications in the cloud. Applications that work fine on a local LAN, such as Windows File Sharing (CIFS), email exchange (MAPI), and many others, suffer from bandwidth limitations and latency issues when accessed over a WAN. This results in a loss of productivity and a perceived need for expensive network upgrades. WAN optimization reduces your network overhead and removes unnecessary traffic for a better overall performance experience and eliminates the need for costly WAN link upgrades between data centers and other expensive solutions for your network traffic growth. 

FortiOS WAN optimization provides an inexpensive and comprehensive solution that maximizes your WAN performance and provides intelligent bandwidth management and unmatched consolidated security performance. 

FortiOS includes license-free WAN optimization on most current FortiGate devices with internal storage that also support SSL offloading. 

This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 111 for more information. 

# Features

The following features are available through WAN optimization: 

# Protocol optimization

Protocol optimization is effective for applications designed for the LAN that do not function well on low bandwidth, high latency networks. See Protocol optimization on page 4535 for more information. 

# Byte caching

Byte caching improves caching by accelerating the transfer of similar, but not identical content. See Byte caching on page 4535 for more information. 

# Compression

The WAN optimization feature uses gzip compression to reduce the data transfer size. See Compression on page 4536 for more information. 

# SSL offloading

SSL is used by many organizations to keep WAN communications private. WAN optimization utilizes the SSL offloading capabilities of the FortiGate FortiASIC hardware to accelerate SSL traffic across the WAN. The FortiGate unit handles SSL encryption and decryption for corporate servers providing SSL encrypted connections over the WAN. See SSL Offloading on page 4530 for more information. 

# WAN optimization and HA

You can configure WAN optimization on a FortiGate HA cluster. See HA on page 4539 for more information. 

# Secure tunneling

FortiOS WAN optimization supports secure SSL-encrypted tunnels between FortiGate units on the WAN. See Secure tunneling on page 4532 for more information. 

# Prerequisites

FortiGate WAN optimization is proprietary to Fortinet Inc.. It will not work with other vendors’ WAN optimization or offloading features. 

Before you begin to configure WAN optimization, please go through the following steps: 

1. To use WAN optimization, your FortiGate unit must support it and not all FortiGate units do. In general, your FortiGate unit must include a hard disk to support these features. See Feature Platform Matrix. 

2. If the physical FortiGate has only one hard disk, make sure it is selected for WAN optimization. See Disk usage on page 4528 for more information. 

3. For FortiGate-VM, ensure you create two virtual disks besides the boot disk for WAN optimization to work. 

4. To be able to configure WAN optimization from the GUI you should begin by going to System $>$ Feature Visibility and turning on WAN Opt. & Cache. 

5. If you enable virtual domains (VDOMs) on the FortiGate unit, WAN optimization is available separately for each VDOM. 

At this stage, the following installation and configuration conditions are assumed: 

l For WAN optimization you have already successfully installed two or more FortiGate units at various locations across your WAN. 

l You have administrative access to the GUI or CLI. 

l The FortiGate units are integrated into your WAN or other networks. 

l The system time, DNS settings, administrator password, and network interfaces have been configured. 

l Firmware, FortiGuard Antivirus, and FortiGuard Antispam updates are completed. 

l Your Fortinet products have been registered. Register your Fortinet Inc. products at the Fortinet Technical Support website, https://support.fortinet.com. 

# Disk usage

Both logging and WAN optimization use hard disk space to save data. In FortiOS, you cannot use the same hard disk for both WAN optimization and logging. 

l If the FortiGate has one hard disk, then it can be used for either disk logging or WAN optimization, but not both. By default, the hard disk is used for disk logging. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/c636c50db1a4c98cf408f357dc7f0298e86f47710889d44249bfc51ad581868d.jpg)


Only physical FortiGate devices can switch between disk logging and WAN optimization in the case of a single hard disk. FortiGate-VM must have two virtual disks apart from the boot disk for WAN optimization to work. 

l If the FortiGate has two hard disks, then one disk is always used for disk logging and the other disk is always used for WAN optimization. 

On the FortiGate, go to System $>$ Settings $>$ Disk Settings to switch between Local Log and WAN Optimization. 

You can also change disk usage from the CLI using the following command: 

```typescript
config system storage edit <name> set usage {log | wanopt} set wanopt-mode {mix | wanopt | webcache} next end 
```

# Option

# Description

wanopt-mode 

WAN optimization mode: 

l mix: This is the default mode. 

l wanopt: Recommended if only the WANopt feature is enabled. 

l webcache: Recommended if only the webcache feature is enabled. 

If only one of the two features is being used, using the applicable recommended mode will give a higher cache capacity and improve performance. 

Enabling WAN optimization affects more than just disk logging. The following table shows other features affected by the FortiGate disk configuration. 

<table><tr><td>Feature</td><td>1 hard disk</td><td>2 hard disks</td></tr><tr><td>Logging</td><td>Not supported</td><td>Supported</td></tr><tr><td>Report/Historical FortiView</td><td>Not supported</td><td>Supported</td></tr><tr><td>Firewall Packet Capture (Policy Capture and Interface Capture)</td><td>Not supported</td><td>Supported</td></tr><tr><td>AV Quarantine</td><td>Not supported</td><td>Supported</td></tr><tr><td>IPS Packet Capture</td><td>Not supported</td><td>Supported</td></tr><tr><td>DLP Archive</td><td>Not supported</td><td>Supported</td></tr><tr><td>Sandbox DB &amp; Results</td><td colspan="2">FortiSandbox database and results are also stored on disk, but will not be affected by this feature.</td></tr><tr><td>Remote Logging</td><td colspan="2">Remote logging (including logging to FortiAnalyzer and Syslog servers) is not affected by this features.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/aa4a881a195233346456c03447d9999696b480508c6d255ea38c05777976aa3a.jpg)


Changing the disk setting formats the disk, erases current data stored on the disk, and disables either disk logging or WAN optimization. 

The following sections provide information about WAN optimization: 

l Overview on page 4529 

l Example topologies on page 4542 

l Configuration examples on page 4543 

# Overview

The following topics provide an overview on WAN optimization: 

l Peers and authentication groups on page 4531 

l Tunnels on page 4532 

l Transparent mode on page 4534 

l Protocol optimization on page 4535 

l Cache service and video caching on page 4536 

l Manual and active-passive on page 4537 

l Monitoring performance on page 4538 

l System and feature operation with WAN optimization on page 4539 

l Best practices on page 4541 

# Client/server architecture

Traffic across a WAN typically consists of clients on a client network communicating across a WAN with a remote server network. The clients do this by starting communication sessions from the client network 

across a WAN to the server network. When you have FortiGates on each end, you can optimize these sessions by adding a WAN optimization profile. 

To use WAN optimization, the FortiGate units can operate in either NAT or transparent mode. The clientside and server-side FortiGate units do not have to be operating in the same mode. The client-side FortiGate unit is located between the client network and the WAN. The server-side FortiGate unit is located between the server network and the WAN. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/c805087807e80d90e87afadd0008b922a11e2af17eba7196bdc7f0778c58609b.jpg)


WAN optimization profiles are only added to the client-side. The server-side FortiGate unit employs the WAN optimization settings set in the WAN optimization profile on the client-side FortiGate unit. 

# Profiles

Use WAN optimization profiles to apply WAN optimization techniques to traffic to be optimized. In a WAN optimization profile you can select the protocols to be optimized and for HTTP protocol. You can also enable SSL offloading (if supported), secure tunneling, byte caching, transparent mode, and optionally select an authentication group. You can edit the default WAN optimization profile or create new ones. See Configuration examples on page 4543 for sample configuration. 

<table><tr><td>Transparent mode</td><td>Servers receiving packets after WAN optimization see different source addresses depending on whether or not you select Transparent Mode. See Transparent mode on page 4534 for more information.</td></tr><tr><td>Authentication group</td><td>Select this option and select an authentication group so that the client and server-side FortiGate units must authenticate with each other before starting the WAN optimization tunnel. See Peers and authentication groups on page 4531 for more information.</td></tr><tr><td>Protocol</td><td>Select CIFS, FTP, HTTP, MAPI or TCP to apply protocol optimization for the selected protocols. See Protocol optimization on page 4535 for more information.</td></tr><tr><td>SSL Offloading</td><td>Select to apply SSL offloading for HTTPS traffic. You can use SSL offloading to offload SSL encryption and decryption from one or more HTTP servers to the FortiGate unit. If you enable this option, you must also use one of the following option to achieve SSL offloading: 
• Enable ssl profile with ssl deep-inspection in the WAN optimization firewall policy on the client-side and use the CLI command config firewall ssl-server to add an SSL server on the server-side for each HTTP server that you want to offload SSL encryption and decryption for. 
• Enable ssl profile with ssl deep-inspection in the WAN optimization firewall policy on client-side and WAN optimization proxy policy on server-side to accept SSL encrypted traffic.</td></tr><tr><td>SSL Secure Tunneling</td><td>The WAN optimization tunnel is encrypted using SSL encryption. You must also add an authentication group to the profile. See Secure tunneling on page 4532 for more information.</td></tr><tr><td>Byte Caching</td><td>Select to apply WAN optimization byte caching to the sessions accepted by this rule. See Byte caching on page 4535 for more information.</td></tr></table>

# Peers and authentication groups

The client-side and server-side FortiGate units are called WAN optimization peers. The client and server roles relate to how a session is started. Any FortiGate unit configured for WAN optimization can be a clientside and a server-side FortiGate unit at the same time, depending on the direction of the traffic. Client-side FortiGate units initiate WAN optimization sessions and server-side FortiGate units respond to the session requests. 

During this process, the WAN optimization peers identify and optionally authenticate each other. The authentication group is optional unless the tunnel is a secure tunnel. You need to add authentication groups to support secure tunneling between WAN optimization peers. 

# Peer requirements

WAN optimization requires the following configuration on each peer: 

l The peer must have a unique host ID. 

l Unless authentication groups are used, peers authenticate each other using host ID values. Do not leave the local host ID at its default value. 

l The peer must know the host IDs and IP addresses of all of the other peers that it can start WAN optimization tunnels with. This does not apply if you use authentication groups that accept all peers. 

l If a FortiGate unit or VDOM is operating in transparent mode, WAN optimization uses the management IP address as the peer IP address of the FortiGate unit instead of the address of an interface. 

l All peers must have the same local certificate installed on their FortiGate units if the units authenticate by local certificate. Furthermore, system time must be enabled to ensure that SSL/TLS certificate expiry can be validated. Similarly, if the units authenticate by pre-shared key (password), administrators must know the password. The type of authentication is selected in the authentication group. This applies only if you use authentication groups. 

# Tunnel requests for peer authentication

When a client-side FortiGate unit attempts to start a WAN optimization tunnel with a peer server-side FortiGate unit, the tunnel request includes the following information: 

l The client-side host ID. 

l The name of an authentication group, if included in the rule that initiates the tunnel. 

l The authentication method it specifies (pre-shared key or certificate), if an authentication group is used. 

l The type of tunnel (secure or not). 

If the tunnel request does not include an authentication group, authentication will be based on the clientside host ID in the tunnel request. 

If the tunnel request includes an authentication group, the authentication will be based on the settings of this group as follows: 

l The server-side FortiGate unit searches its own configuration for the name of the authentication group in the tunnel request. If no match is found, the authentication fails. 

l If a match is found, the server-side FortiGate unit compares the authentication method in the client and server authentication groups. If the methods do not match, the authentication fails. 

l If the authentication methods match, the server-side FortiGate unit tests the peer acceptance settings in its copy of the authentication group. 

l If the Accept peer(s) setting is Any , the authentication is successful. 

l If the Accept peer(s) setting is One, the server-side FortiGate unit compares the client-side host ID in the tunnel request with the peer name in the server-side authentication group. If the names match, authentication is successful. If a match is not found, authentication fails. 

l If the Accept peer(s) setting is Defined Peers Only, the server-side FortiGate unit compares the client-side host ID in the tunnel request with the server-side peer list. If a match is found, authentication is successful. If a match is not found, authentication fails. 

After a tunnel is established, multiple WAN optimization sessions can start and stop between peers without restarting the tunnel. 

# Tunnels

All optimized traffic passes between the FortiGate units over a WAN optimization tunnel. Traffic in the tunnel can be sent in plain text or encrypted. Both plain text and the encrypted tunnels use TCP destination port 7810. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/2970f09210015c4c579587d8bfd660a6e3d990a51efcab38bc0018d376e02f51.jpg)


# Secure tunneling

You can configure a WAN optimization profile to use SSL secure tunneling to encrypt the traffic in the WAN optimization tunnel using AES-128bit-CBC SSL. WAN optimization uses FortiASIC acceleration to accelerate SSL decryption and encryption of the secure tunnel. Secure tunneling can be enabled in both manual and active-passive WAN optimization configuration. See Manual and active-passive on page 4537 for more information. 

To use secure tunneling, you must add an authentication group and enable SSL Secure Tunneling in a WAN optimization profile. The Accept peers(s) setting of the authentication group does not affect secure tunneling. See Secure tunneling configuration example on page 4554 for sample configuration. 

# Tunnel sharing

Tunnel sharing means multiple WAN optimization sessions share the same tunnel. It can improve performance by reducing the number of WAN optimization tunnels between FortiGate units. Having fewer tunnels means less data to manage. Also, tunnel setup requires more than one exchange of information between the ends of the tunnel. Once the tunnel is set up, each new session that shares the tunnel avoids tunnel setup delays. 

Tunnel sharing also uses bandwidth more efficiently by reducing the chances that small packets will be sent down the tunnel. For example, suppose a FortiGate unit is processing five WAN optimization sessions and each session has 100 bytes to send. If these sessions use a shared tunnel, WAN optimization combines the packets from all five sessions into one 500-byte packet. If each session uses its own private tunnel, five 100-byte packets will be sent instead. Each packet also requires a TCP ACK reply. The combined packet in the shared tunnel requires one TCP ACK packet. The separate packets in the private tunnels require five. 

Tunnel sharing is not always recommended and may not always be the best practice. For instance, aggressive and non-aggressive protocols should not share the same tunnel. An aggressive protocol can be defined as a protocol that is able to get more bandwidth than a non-aggressive protocol, for example, HTTP and FTP. If aggressive and non-aggressive protocols share the same tunnel, the aggressive protocols may take all of the available bandwidth. As a result, the performance of less aggressive protocols could be reduced. 

To avoid this problem, rules for HTTP and FTP traffic should have their own tunnel. To do this, set tunnelsharing to private for WAN optimization rules that accept HTTP or FTP traffic. 

It is also useful to set tunnel-sharing to express-shared for applications, such as Telnet, that are very interactive but not aggressive. 

Set tunnel-sharing to shared for applications that are not aggressive and are not sensitive to latency or delays. 

# Example configuration

To configure tunnel sharing for HTTP traffic in a WAN optimization profile: 

```txt
config wanopt profile edit default config http set tunnel-sharing {express-shared | private | shared} end next end 
```

# Transparent mode

WAN optimization is transparent to users. This means that with WAN optimization in place, clients connect to servers in the same way as they would without WAN optimization. However, servers receiving packets after WAN optimization see different source addresses depending on whether or not transparent mode is selected for WAN optimization. If transparent mode is selected, WAN optimization keeps the original source address of the packets, so servers appear to receive traffic directly from clients. Routing on the server network should be configured to route the traffic back to the client network. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/b8b7907994fd9256b9d16eac88473e668615f9d2d8662134da76da1d013edbff.jpg)


Some protocols, for example CIFS, may not function as expected if transparent mode is not selected. In most cases, for CIFS WAN optimization you should select transparent mode and confirm the server network can route traffic as described to support transparent mode. 

If transparent mode is not selected, the source address of the packets received by servers is changed to the address of the server-side FortiGate unit interface that sends the packets to the servers. So servers appear to receive packets from the server-side FortiGate unit. Routing on the server network is simpler in this case because client addresses are not involved. All traffic appears to come from the server-side FortiGate unit and not from individual clients. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/7010f22bc1bd7fc737fa3129a4921c3c8271de29eed3bd111ea5be415a232639.jpg)


Do not confuse WAN optimization transparent mode with FortiGate transparent mode. WAN optimization transparent mode is similar to source NAT. FortiGate's transparent mode is a system setting that controls how the FortiGate unit (or a VDOM) processes traffic. 

# Configuring transparent mode

You can configure transparent mode by selecting Transparent in a WAN optimization profile. The profile is added to an active WAN optimization policy. 

When you configure a passive WAN optimization policy you can accept or override the active policy transparent setting. From the GUI you can do this by setting the Passive option as follows: 

l Default: Use the transparent setting in the WAN optimization profile added to the active policy (clientside configuration). 

l Transparent: Override the active policy transparent mode setting and impose transparent mode. Packets exiting the FortiGate keep their original source addresses. 

l Non-transparent: Override the active policy transparent mode setting and impose non-transparent mode. Packets exiting the FortiGate have their source address changed to the address of the serverside FortiGate unit interface that sends the packets to the servers. 

# To configure a passive wan optimization policy in the CLI:

```typescript
config firewall policy edit <policyID> set srcintf<Incominginterface> set wanopt-passive-opt {default | transparent | non-transparent} 
```

next end 

# Protocol optimization

Protocol optimization techniques optimize bandwidth use across the WAN. These techniques can improve the efficiency of communication across the WAN optimization tunnel by reducing the amount of traffic required by communication protocols. You can apply protocol optimization to CIFS, FTP, HTTP, MAPI, and general TCP sessions. You can apply general TCP optimization to MAPI sessions. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/fc4557f85305ce1550a9aaa5e771546cc5c4c8771f8fd03cdc6fdea84bfd8bef.jpg)


FortiGate supports WAN optimization for SMBv1, SMBv2, and SMBv3 (unencrypted only) protocols. 

For example, CIFS provides file access, record locking, read/write privileges, change notification, server name resolution, request batching, and server authentication. CIFS requires many background transactions to successfully transfer a single file. This is usually not a problem across a LAN. However, across a WAN, latency and bandwidth reduction can slow down CIFS performance. 

When you select the CIFS protocol in a WAN optimization profile, the FortiGate units at both ends of the WAN optimization tunnel use a number of techniques to reduce the number of background transactions that occur over the WAN for CIFS traffic. 

If a policy accepts a range of different types of traffic, you can set Protocol to TCP to apply general optimization techniques to TCP traffic. However, applying this TCP optimization is not as effective as applying more protocol-specific optimization to specific types of traffic. TCP protocol optimization uses techniques such as TCP SACK support, TCP window scaling and window size adjustment, and TCP connection pooling to remove TCP bottlenecks. 

# Byte caching

Byte caching breaks large units of application data (for example, a file being downloaded from a web page) into small chunks of data, labeling each chunk of data with a hash of the chunk and storing those chunks and their hashes in a database. The database is stored on a WAN optimization storage device. Then, instead of sending the actual data over the WAN tunnel, the FortiGate unit sends the hashes. The FortiGate unit at the other end of the tunnel receives the hashes and compares them with the hashes in its local byte caching database. If any hashes match, that data does not have to be transmitted over the WAN optimization tunnel. The data for any hashes that does not match is transferred over the tunnel and added to that byte caching database. Then the unit of application data (the file being downloaded) is reassembled and sent to its destination. 

The stored byte caches are not application specific. Byte caches from a file in an email can be used to optimize downloading that same file or a similar file from a web page. 

The result is less data transmitted over the WAN. Initially, byte caching may reduce performance until a large enough byte caching database is built up. 

To enable byte caching, select Byte Caching in a WAN optimization profile. 

Byte caching cannot determine whether or not a file is compressed (for example a zip file), and caches compressed and non-compressed versions of the same file separately. 

# Dynamic data chunking for byte caching

Dynamic data chunking can improve byte caching by improving detection of data chunks that are already cached in changed files or in data embedded in traffic using an unknown protocol. Dynamic data chunking can only be enabled from the CLI and is available for HTTP, CIFS and FTP. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/6e1b055ec4739fa771814bcc05e4825cb2853909827bebf12dd40a4d0de73ecd.jpg)


Dynamic data chunking is disabled by default and prefer-chunking is set to fix. 

# To enable dynamic data chunking for HTTP in the default WAN optimization profile:

```txt
config wanopt profile edit default config http set prefer-chunking dynamic end next   
end 
```

# Compression

The WAN optimization feature uses gzip compression to reduce the data transfer size. This compression operates independently of byte caching, meaning that even if byte caching is disabled, gzip compression can still be applied, depending on the nature of the traffic. 

l Compression is applied selectively. For example, gzip is not effective on already-compressed or random data (such as. SSL traffic, binary files, or already gzip-encoded HTTP content). 

l Byte caching is still required for optimal WANOpt results. gzip alone may not provide measurable gains, and its effectiveness depends on the compressibility of the data. 

l When byte caching is disabled, compression may still occur, but protocol-specific optimization techniques remain the primary means of improving performance for such traffic. 

# Cache service and video caching

Two features that can only be configured in the CLI include cache service and video caching. 

# Cache service

The config wanopt cache-service command is used to configure cache-service clusters between multiple FortiGates. The result is that the cache-service daemons of the different FortiGates can collaborate for serving web cache entries. 

See config wanopt cache-service in the CLI Reference guide for more configuration information. 

# Video caching

The config wanopt content-delivery-network-rule command configures web-caching, including the video-cache matching rules. 

See config wanopt content-delivery-network-rule in the CLI Reference guide for more configuration information. 

# Manual and active-passive

You can create manual (peer-to-peer) and active-passive WAN optimization configurations. 

There are a few key differences between manual and active-passive mode: 

l For manual mode, the tunnels are always up which makes it more resource extensive as compared to active-passive. 

l The performance of active-passive mode is lower than manual mode for the new connection. 

l The active-passive mode can be used to deploy tunnel dynamically using Authentication groups set to accept Any peers which eliminates the need of defining peers manually. This is not possible with manual mode. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/bc96a6d0a2c990792bf17dfe75b73984f8bcde0974cfa5d0e61ac72447aeefa4.jpg)


This setting is only recommended when you do not know the peer host IDs or IP addresses of the peers that will use this authentication group. This setting is most often used with FortiGate units that do not have static IP addresses, for example units that use DHCP. 

l For manual mode, traffic shaping cannot be applied to traffic on the server-side. See Traffic shaping on page 4541 for more information. 

# Manual (peer to peer) configurations

Manual configurations allow for WAN optimization between one client-side FortiGate unit and one serverside FortiGate unit. Manual WAN optimization requires a manual WAN optimization firewall policy on the client-side FortiGate unit and a WAN optimization proxy policy on the server-side FortiGate unit. 

In a manual mode configuration, the client-side peer can only connect to the named server side peer. When the client-side peer initiates a tunnel with the server-side peer, the packets that initiate the tunnel include extra information so that the server-side peer can determine that it is a peer-to-peer tunnel request. This extra information is required because the server-side peer does not require a WAN optimization firewall policy; however, you need to add the client peer host ID and IP address to the server-side FortiGate unit peer list. See Manual (peer-to-peer) WAN optimization configuration example on page 4545 for a sample configuration. 

# Active-passive configurations

Active-passive WAN optimization requires an active WAN optimization firewall policy on the client-side FortiGate unit and a passive WAN optimization firewall policy on the server-side FortiGate unit. The serverside FortiGate unit also requires a WAN optimization proxy policy. 

You can use the passive policy to control WAN optimization address translation by specifying transparent mode or non-transparent mode. You can also use the passive policy to apply security profiles, web caching, and other FortiGate features at the server-side FortiGate unit. For example, if a server-side FortiGate unit is protecting a web server, the passive policy could enable web caching. 

A single passive policy can accept tunnel requests from multiple FortiGate units as long as the server-side FortiGate unit includes their peer IDs and all of the client-side FortiGate units include the server-side peer ID. See Active-passive WAN optimization configuration example on page 4549 for a sample configuration. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/3b4d1fd55331bf36eecfd38ed402fb7dc55c3b5bbf92221105cb3bfae6d2bca3.jpg)


The WAN optimization proxy policy can only be added from the CLI and policies with proxy set to wanopt do not appear on the GUI. 

# Monitoring performance

Using WAN Opt. & Cache widgets, you can confirm that a FortiGate unit is optimizing traffic and view estimates of the amount of bandwidth saved. These include peers manually added to the configuration as well as discovered peers. 

To add WAN Opt. & Cache widgets go to Dashboard $>$ Status $>$ Add Widget $>$ WAN Opt. & Cache and add WAN Opt. Monitor and Peer Monitor. 

# Wan Opt. Monitor

The Wan Opt. Monitor shows how WAN optimization is reducing the amount of traffic on the WAN for each WAN optimization protocol by showing the amount of WAN and LAN traffic. If WAN optimization is being effective, the amount of WAN traffic should be lower than the amount of LAN traffic. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/8b4157c25942c72da52f00a6cb7f3293356df9f2255813ce0a45243503830304.jpg)


# Peer Monitor

The Peer Monitor lists all of the WAN optimization peers that a FortiGate unit can perform WAN optimization with. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/466474fc0d9ce553130e5c08531154f52902cb6b528960b7b042f92674066a09.jpg)


# System and feature operation with WAN optimization

This section contains the following information: 

l HA on page 4539 

l Memory usage on page 4539 

l Distributing WAN optimization processing on page 4540 

l Distributing WAN optimization to multiple CPU cores on page 4540 

l Identity policies and load balancing on page 4541 

l Traffic shaping on page 4541 

# HA

You can configure WAN optimization on a FortiGate HA cluster. The recommended best practice HA configuration for WAN optimization is active-passive mode. When the cluster is operating, all WAN optimization sessions are processed by the primary unit only. Even if the cluster is operating in activeactive mode, HA does not load-balance WAN optimization sessions. 

You can also form a WAN optimization tunnel between a cluster and a standalone FortiGate unit or between two clusters. 

In a cluster, only the primary unit stores the byte cache database. This database is not synchronized to the subordinate units. So, after a failover, the new primary unit must rebuild its byte cache. Rebuilding the byte cache can happen relatively quickly because the new primary unit gets byte cache data from the other FortiGate unit that it is participating with in WAN optimization tunnels. 

# Memory usage

To accelerate and optimize disk access and to provide better throughput and less latency, FortiOS WAN optimization uses provisioned memory to reduce disk I/O and increase disk I/O efficiency. In addition, WAN optimization requires a small amount of additional memory per session for comprehensive flow control logic and efficient traffic forwarding. 

When WAN optimization is enabled you will see a reduction in available memory. The reduction increases when more WAN optimization sessions are being processed. If you are thinking of enabling WAN optimization on an operating FortiGate unit, make sure its memory usage is not maxed out during high traffic periods. 

In addition to using the system dashboard to see the current memory usage you can use the get test wad 2 command to see how much memory is currently being used by WAN optimization. 

# Distributing WAN optimization processing

The wad-worker balancing algorithm supports a more balanced dispersal of traffic to the wad processes even if the bulk of the traffic is coming from a small set of sources or single source. 

By default, dispatching traffic to WAD workers is based on source affinity. This may negatively affect performance when users have another explicit proxy in front of the FortiGate. Source affinity causes the FortiGate to process the traffic as if it originated from the single (or small set of ) IP address of the outside proxy. This results in the use of one, or a small number, of WAD processes. 

By disabling wad-source-affinity the traffic is balanced over all of the WAD processes. The WAD dispatcher will not assign the traffic based on the source IP address, but will assign the traffic to available workers in a round-robin fashion. 

# To configure WAD source affinity:

```txt
config system global set wad-source-affinity {enable | disable} end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/ceed3bbf15e86890695c885fc1306150ee050947561d2b39a87fb61ce8389040.jpg)


Handling the traffic by different WAD workers results in losing cached related benefits of using source affinity, as there is the memory cache on the current wad worker and if a new connection is handled by another worker, the cache will not be hit. 

This is explained by the warning message that appears when it is disabled: 

WARNING: Disabling this option results in some features to be unsupported. IPbased user authentication, disclaimer messages, security profile override, authentication cookies, MAPI scanning, and some video caches such as YouTube are not supported. 

Do you want to continue? (y/n) 

# Distributing WAN optimization to multiple CPU cores

By default WAN optimization is handled by half of the CPU cores in a FortiGate unit. For example, if your FortiGate unit has 4 CPU cores, by default two will be used for WAN optimization. You can use the following command to change the number of CPU cores that are used. 

```txt
config system global set wad-worker-count <number> end 
```

The wad-worker-count can be between 1 and the total number of CPU cores in your FortiGate unit. Adding more cores may enhance WAN optimization but reduce the performance of other FortiGate systems. 

# Identity policies and load balancing

WAN optimization and firewall policies compatibility varies depending on the type of policy: 

l WAN optimization is not compatible with firewall load balancing. 

l WAN optimization is compatible with source and destination NAT options in firewall policies (including firewall virtual IPs). If a virtual IP is added to a policy, the traffic that exits the WAN optimization tunnel has its destination address changed to the virtual IPs mapped to IP address and port. 

l WAN optimization is compatible with user identity-based and device identity security policies. If a session is allowed after authentication or device identification the session can be optimized. 

# Traffic shaping

Traffic shaping works for WAN optimization traffic that is not in a WAN optimization tunnel. So traffic accepted by a WAN optimization policy on a client-side FortiGate unit can be shaped on ingress. However, when the traffic enters the WAN optimization tunnel, traffic shaping is not applied. 

In manual mode: 

l Traffic shaping works as expected on the client-side FortiGate unit. 

l Traffic shaping cannot be applied to traffic on the server-side FortiGate unit. 

In active-passive mode: 

l Traffic shaping works as expected on the client-side FortiGate unit. 

l If transparent mode is enabled in the WAN optimization profile, traffic shaping also works as expected on the server-side FortiGate unit. 

l If transparent mode is not enabled, traffic shaping works partially on the server-side FortiGate unit. 

# Best practices

WAN optimization and explicit proxy best practices include: 

l WAN optimization tunnel sharing is recommended for similar types of WAN optimization traffic. However, tunnel sharing for different types of traffic is not recommended. For example, aggressive and non-aggressive protocols should not share the same tunnel. 

l Active-passive HA is the recommended HA configuration for WAN optimization. 

l Configure WAN optimization authentication with specific peers. Accepting any peer is not recommended as this can be less secure. 

# Example topologies

All FortiGate WAN optimization topologies consist of two FortiGate units operating as WAN optimization peers intercepting and optimizing traffic crossing the WAN between the private networks. 

The following topics cover a few of the example topologies: 

l In-path WAN optimization topology on page 4542 

l Out-of-path WAN optimization topology on page 4542 

l Topology for multiple networks on page 4543 

# In-path WAN optimization topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/8d40f8ed7027b993ddca5b0fcee95fc03c2189d39daaebc02002d5a0e5bcb738.jpg)


FortiGate units can be deployed as typical security devices that protect private networks connected to the WAN and also perform WAN optimization. The WAN optimization configuration intercepts traffic to be optimized as it passes through the FortiGate unit and uses a WAN optimization tunnel with another FortiGate unit to optimize the traffic that crosses the WAN. 

You can add web caching to any WAN optimization topology when users on a private network communicate with web servers located across the WAN on another private network. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/10f6b4d421ae957ac01ebe1e09cb3736f1f9664bb914102e032664308c6685d6.jpg)


# Out-of-path WAN optimization topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/19949a4ca17d033b12a277c89099b3d04453618315e839542431c4f79a08b505.jpg)


In an out-of-path topology, one or both of the FortiGate units configured for WAN optimization are not directly in the main data path. Instead, the out-of-path FortiGate unit is connected to FortiGate units in the data path, and the device is configured to redirect sessions to be optimized to the out-of-path FortiGate 

unit. The FortiGate units in the data path use a method such as policy routing to redirect traffic to be optimized to the out-of-path FortiGate units. The out-of-path FortiGate units establish a WAN optimization tunnel between each other and optimize the redirected traffic. 

One of the benefits of out-of-path WAN optimization is that out-of-path FortiGate units only perform WAN optimization and do not have to process other traffic. An in-path FortiGate unit configured for WAN optimization also has to process other non-optimized traffic on the data path. 

# Topology for multiple networks

As shown below, you can create multiple WAN optimization configurations between many private networks. Whenever WAN optimization occurs, it is always between two FortiGate units, but you can configure any FortiGate unit to perform WAN optimization with any of the other FortiGate units that are part of your WAN. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/3c5e2008618898db869da77ffd358bea38dff3f19b3e7e8a8f0ea3e13638231d.jpg)


You can also configure WAN optimization between FortiGate units with different roles on the WAN. FortiGate units configured as security devices and for WAN optimization can perform WAN optimization as if they are single-purpose FortiGate units just configured for WAN optimization. The WAN optimization configuration is the same for FortiGate units deployed as security devices and for single-purpose WAN optimization FortiGate units. The only differences would result from the different network topologies. 

# Configuration examples

The following pages are used in the WAN optimization configuration examples demonstrated in the subsequent sections: 

l WAN Opt. & Cache $>$ Profiles: Configure the default WAN optimization profile to optimize HTTP traffic on client side. 

<table><tr><td colspan="6">+Create New Edit Clone Delete Search</td></tr><tr><td>Name $</td><td>Protocol/Port $</td><td>Transparent $</td><td>Authentication Group $</td><td>Comments $</td><td>Ref. $</td></tr><tr><td>default</td><td>HTTP</td><td>© Enabled</td><td></td><td>Default WANopt profile,</td><td>1</td></tr></table>

l WAN Opt. & Cache $>$ Peers: Change the Host ID and add Peer Host ID and IP address on both client and server side. 

<table><tr><td>+Create New Edit Delete Search</td><td>Q</td><td>Host ID: Client_Fgt Change</td></tr><tr><td>Peer Host ID ‡</td><td>IP ‡</td><td>Ref. ‡</td></tr><tr><td>Server_Fgt</td><td>192.168.30.12</td><td>1</td></tr></table>

l WAN Opt. & Cache $>$ Authentication Groups: Add an authentication group for the authentication purpose on both client and server side. (Optional) 

<table><tr><td colspan="4">+Create New Edit Delete Search</td></tr><tr><td>Name</td><td>Authentication Method</td><td>Peer(s)</td><td>Ref.</td></tr><tr><td>Auth-Secure-Tunnel</td><td>Pre-shared Key</td><td>any</td><td>0</td></tr></table>

l Policy & Objects $>$ Firewall Policy: Add a WAN optimization firewall policy on the client side or on both client and server side depending on the WAN optimization configuration. See the examples for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/7091e6ed7c79ec4abe7f004112abef4a1ba56141d719b947aa0fbb5146aee65a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/4d7270ee3407e9c67334f0707b1d5fd4e3526cfdad7ffdde21685a13b05de49c.jpg)


A WAN optimization firewall policy is a firewall policy running in Proxy-based inspection mode with WAN Optimization enabled. A WAN optimization firewall policy cannot be configured with inspection mode set to Flow-based. 

The following topics provide instructions on different WAN optimization configuration examples: 

l Manual (peer-to-peer) WAN optimization configuration example on page 4545 

l Active-passive WAN optimization configuration example on page 4549 

l Secure tunneling configuration example on page 4554 

l Testing and troubleshooting the configuration on page 4560 

# Manual (peer-to-peer) WAN optimization configuration example

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/af070fe74d32ad9815e4fd3509f2f1fa170b67331383d0e795b87563abd67ebc.jpg)


Please ensure that the Prerequisites on page 4527 are met before proceeding with the configuration example. 

See Manual (peer to peer) configurations on page 4537 for conceptual information. 

This example configuration includes a client-side FortiGate unit called Client-Fgt with a WAN IP address of 172.20.34.12. This unit is in front of a network with IP address 172.20.120.0. The server-side FortiGate unit is called Server-Fgt with a WAN IP address of 192.168.30.12. This unit is in front of a web server network with IP address 192.168.10.0. 

This example customizes the default WAN optimization profile on the client-side FortiGate unit and adds it to the WAN optimization firewall policy. You can also create a new WAN optimization profile. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/c752fb816d9e9c43d29a414ffcd14ab0b6f3be923e5e36fe5130fb929c129c33.jpg)


# General configuration steps

This section breaks down the configuration for this example into smaller procedures: 

1. Configure the client-side FortiGate unit: 

l Add peers. 

l Configure the default WAN optimization profile to optimize HTTP traffic. 

l Add a manual WAN optimization firewall policy. 

2. Configure the server-side FortiGate unit: 

l Add peers. 

l Add a WAN optimization proxy policy. 

# Configuring manual WAN optimization from the GUI

Use the following steps to configure the example configuration from the GUI: 

# To configure the client-side FortiGate unit:

1. Go to WAN Opt. & Cache $>$ Peers and change the Host ID of the client-side FortiGate unit: 

a. Click Change. The Host ID pane opens. 

b. Enter a new Host ID: 

Host ID 

Client-Fgt 

c. Click OK. 

2. Create the server-side FortiGate unit peer: 

a. Select Create New. The New WAN Optimization Peer opens. 

b. Configure the following settings: 

Peer Host ID 

Server-Fgt 

IP address 

192.168.30.12 

c. Click OK. 

3. Go to WAN Opt. & Cache $>$ Profiles and edit the default profile: 

a. Select the default profile and click Edit. 

b. Under Protocol Options, edit HTTP. 

c. Set Status to Enable and click Apply. 

d. Click OK. 

4. Go to Policy & Objects $>$ Firewall Policy to add a manual WAN optimization firewall policy to the clientside FortiGate unit that accepts traffic to be optimized: 

a. Click Create New. 

b. Enter a Name and configure the following settings: 

Incoming Interface port2 

Outgoing Interface port3 

Source all 

Destination all 

Schedule always 

Service ALL 

Action ACCEPT 

c. Set Inspection Mode to Proxy-based. 

d. Enable WAN Optimization and configure the following settings: 

WAN Optimization Manual 

Profiles default 

Peers Server-Fgt 

e. Click OK to save the policy. 

# To configure the server-side FortiGate unit:

1. Go to WAN Opt. & Cache $>$ Peers and change the Host ID of the server-side FortiGate unit: 

a. Click Change. The Host ID pane opens. 

b. Enter a new Host ID: 

Host ID 

Server-Fgt 

c. Click OK. 

2. Create the client-side FortiGate unit peer: 

a. Select Create New. The New WAN Optimization Peer opens. 

b. Configure the following settings: 

Peer Host ID 

Client-Fgt 

IP address 

172.20.34.12 

c. Click OK. 

3. Enter the following CLI command to add a WAN optimization proxy policy to accept WAN optimization tunnel connections: 

```txt
config firewall proxy-policy edit0 setproxy wanopt setdstintf port5 set srcaddr all set dstaddr all set action accept set schedule always set service ALL next   
end 
```

# Configuring basic WAN optimization from the CLI

Use the following steps to configure the example configuration from the CLI. 

# To configure the client-side FortiGate unit:

1. Change the Host ID of the client-side FortiGate: 

```txt
config wanopt settings set host-id Client-Fgt end 
```

2. Add the Host ID of the server-side FortiGate: 

```txt
config wanopt peeredit Server-Fgt set ip 192.168.30.12 
```

```txt
next end 
```

3. Edit the default WAN optimization profile and enable HTTP WAN optimization: 

```txt
config wanopt profile  
edit default  
config http  
set status enable  
end  
next  
end 
```

4. Add a WAN optimization firewall policy to accept the traffic to be optimized: 

```txt
config firewall policy  
edit0  
set srcintf port2  
set dstintf port3  
set srcaddr all  
set dstaddr all  
set action accept  
set service ALL  
set schedule always  
set inspection-mode proxy  
set wanopt enable  
set wanopt-profile default  
set wanopt-detection off  
set wanopt-peer Server-Fgt  
next  
end 
```

When you set the detection mode to off, the policy becomes a manual mode WAN optimization firewall, which is reflected on the GUI. 

# To configure the server-side FortiGate unit:

1. Change the Host ID of the server-side FortiGate: 

```txt
config wanopt settings set host-id Server-Fgt end 
```

2. Add the Host ID of the client-side FortiGate: 

```txt
config wanopt peer edit Client-Fgt set ip 172.20.34.12 next end 
```

3. Add a WAN optimization proxy policy: 

```txt
config firewall proxy-policy edit0 set proxy wanopt set dstintf port5 set srcaddr all set dstaddr all set action accept set schedule always set service ALL next   
end 
```

# Active-passive WAN optimization configuration example

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/e13b10f7a9879d5d1e0d6d931d7703c1eb86b4aab5454825b5ac7ac4b46f9b35.jpg)


Please ensure that the Prerequisites on page 4527 are met before proceeding with the configuration example. 

See Active-passive configurations on page 4538 for conceptual information. 

This example configuration includes a client-side FortiGate unit called Client-Fgt with a WAN IP address of 172.30.120.1. This unit is in front of a network with IP address 172.20.120.0. The server-side FortiGate unit is called Server-Fgt and has a WAN IP address of 192.168.20.1. This unit is in front of a web server network with IP address 192.168.10.0. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/568eacdf141a5365814a37c3b2cad076874813c00eaf690ef6b74cfdc8da56ac.jpg)


# General configuration steps

This section breaks down the configuration for this example into smaller procedures: 

1. Configure the client-side FortiGate unit: 

l Add peers. 

l Add a WAN optimization profile to optimize CIFS, FTP, and HTTP traffic. 

l Add an active WAN optimization firewall policy. 

2. Configure the server-side FortiGate unit: 

l Add peers. 

l Add a passive WAN optimization firewall policy. 

l Add a WAN optimization proxy policy. 

# Configuring active-passive WAN optimization from the GUI

Use the following steps to configure the example configuration from the GUI. 

# To configure the client-side FortiGate unit:

1. Go to WAN Opt. & Cache $>$ Peers and change the Host ID of the client-side FortiGate unit: 

a. Click Change. The Host ID pane opens. 

b. Enter a new Host ID: 

Host ID 

Client-Fgt 

c. Click OK. 

2. Create the server-side FortiGate unit peer: 

a. Select Create New. The New WAN Optimization Peer opens. 

b. Configure the following settings: 

Peer Host ID 

Server-Fgt 

IP address 

192.168.20.1 

c. Click OK. 

3. Go to WAN Opt & Cache $>$ Profiles to add a WAN optimization profile to optimize CIFS, HTTP, and FTP traffic: 

a. Select Create New. 

b. Enter the profile name: 

Name 

Custom-wan-opt-pro 

c. In the Protocol Options section: 

i. Edit CIFS. 

ii. Set Status to Enable. 

iii. Click Apply. 

iv. Repeat these steps to edit and enable FTP and HTTP. 

d. Click OK. 

4. Go to Policy & Objects $>$ Firewall Policy to add an active WAN optimization firewall policy: 

a. Click Create New. 

b. Enter a Name and configure the following settings: 

Incoming Interface port2 

Outgoing Interface port3 

Source all 

Destination all 

Schedule always 

Service HTTP 

<table><tr><td></td><td>FTP</td></tr><tr><td></td><td>SMB</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

c. Set Inspection Mode to Proxy-based. 

d. Enable WAN optimization and configure the following settings: 

<table><tr><td>WAN Optimization</td><td>Active</td></tr><tr><td>Profile</td><td>Custom-wan-opt-pro</td></tr></table>

e. Click OK. 

# To configure the server-side FortiGate unit:

1. Go to WAN Opt. & Cache $>$ Peers and change the Host ID of the server-side FortiGate unit: 

a. Click Change. The Host ID pane opens. 

b. Enter a new Host ID: 

<table><tr><td>Host ID</td><td>Server-Fgt</td></tr></table>

c. Click OK. 

2. Create the client-side FortiGate unit peer: 

a. Select Create New. The New WAN Optimization Peer opens. 

b. Configure the following settings: 

<table><tr><td>Peer Host ID</td><td>Client-Fgt</td></tr><tr><td>IP address</td><td>172.30.120.1</td></tr></table>

c. Click OK. 

3. Go to Policy & Objects $>$ Firewall Policy to add a passive WAN optimization firewall policy: 

a. Click Create New. 

b. Enter a Name and configure the following settings: 

<table><tr><td>Incoming Interface</td><td>port4</td></tr><tr><td>Outgoing Interface</td><td>port5</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

c. Set Inspection Mode to Proxy-based. 

d. Enable WAN Optimization and configure the following settings: 

WAN Optimization Passive 

Passive Option Default 

e. Click OK. 

4. Add a WAN optimization proxy policy from the CLI: 

```txt
config firewall proxy-policy edit0 set proxy wanopt set.dstf port5 set srcaddr all set dstaddr all set action accept set schedule always set service ALL next end 
```

# Configuring basic active-passive WAN optimization from the CLI

Use the following steps to configure the example configuration from the CLI. 

# To configure the client-side FortiGate unit:

1. Change the Host ID of the client-side FortiGate: 

```txt
config wanopt settings set host-id Client-Fgt end 
```

2. Add the Host ID of the server-side FortiGate: 

```txt
config wanopt peer edit Server-Fgt set ip 192.168.20.1 next end 
```

3. Add a WAN optimization profile to optimize CIFS, HTTP, and FTP traffic: 

```txt
config wanopt profile  
edit Custom-wan-opt-pro  
config cifs  
set status enable  
end  
config http  
set status enable  
end  
config ftp  
set status enable 
```

```txt
end next end 
```

4. Add an active WAN optimization firewall policy: 

```txt
config firewall policy edit0 set srcintf port2 set dstintf port3 set srcaddr all set dstaddr all set action accept set service HTTP FTP SMB set schedule always set inspection-mode proxy set wanopt enable set wanopt-detection active set wanopt-profile Custom-wan-opt-pro next end 
```

# To configure the server-side FortiGate unit:

1. Change the Host ID of the server-side FortiGate: 

```txt
config wanopt settings set host-id Server-Fgt end 
```

2. Add the Host ID of the client-side FortiGate: 

```txt
config wanopt peer  
edit Client-Fgt  
set ip 172.30.120.1  
next  
end 
```

3. Add a passive WAN optimization firewall policy: 

```tcl
config firewall policy  
edit0  
set srcintf port4  
set dstintf port5  
set srcaddr all  
set dstaddr all  
set action accept  
set service ALL  
set schedule always  
set inspection-mode proxy  
set wanopt enable  
set wanopt-detection passive 
```

```txt
set wanopt-passive-opt default next end 
```

4. Add a WAN optimization proxy policy: 

```txt
config firewall proxy-policy edit0 setproxy wanopt setdstintf port5 set srcaddr all set dstaddr all set action accept set schedule always set service ALL next   
end 
```

# Secure tunneling configuration example

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/fa9803961aa1f0090546cbe7edc673f6a214d4d21394baf3b49c9fe55473fa8e.jpg)


Please ensure that the Prerequisites on page 4527 are met before proceeding with the configuration example. 

See Secure tunneling on page 4532 for conceptual information. 

This example configuration includes a client-side FortiGate unit called Client-Fgt with a WAN IP address of 172.30.120.1. This unit is in front of a network with IP address 172.20.120.0. The server-side FortiGate unit is called Server-Fgt and has a WAN IP address of 192.168.20.1. This unit is in front of a web server network with IP address 192.168.10.0. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/03a30c1d15682345d2da972c400fc5de016bd89b12a2ae22e689a0f3ef3395a7.jpg)


# General configuration steps

This section breaks down the configuration for this example into smaller procedures: 

1. Configure the client-side FortiGate unit: 

l Add peers. 

l Add an authentication group. 

l Add an active WAN optimization firewall policy. 

2. Configure the server-side FortiGate unit: 

l Add peers. 

l Add the same authentication group. 

l Add a passive WAN optimization firewall policy. 

l Add a WAN optimization proxy policy. 

# Configuring WAN optimization with secure tunneling from the GUI

Use the following steps to configure the example configuration from the GUI. 

# To configure the client-side FortiGate unit:

1. Go to WAN Opt. & Cache $>$ Peers and change the Host ID of the client-side FortiGate unit: 

a. Click Change. The Host ID pane opens. 

b. Enter a new Host ID: 

Host ID 

Client-Fgt 

c. Click OK. 

2. Create the server-side FortiGate unit peer: 

a. Select Create New. The New WAN Optimization Peer opens. 

b. Configure the following settings: 

Peer Host ID 

Server-Fgt 

IP address 

192.168.20.1 

c. Click OK. 

3. Go to WAN Opt. & Cache $>$ Authentication Groups to add the authentication group to be used for secure tunneling: 

a. Click Create New and configure the following settings: 

Name 

Auth-Secure-Tunnel 

Authentication Method 

Pre-shared key 

Pre-shared key 

******** 

Accept peer(s) 

Defined Peers Only 

b. Click OK. 

4. Go to WAN Opt. & Cache $>$ Profiles to add a WAN optimization profile that enables secure tunneling and includes the authentication group: 

a. Click Create New. 

b. Enter a Name: 

Name 

Secure-wan-opt-pro 

c. Enable Authentication group: 

# Authentication group

Auth-Secure-Tunnel 

d. In the Protocol Options section, edit HTTP: 

i. Set Status to Enable. 

ii. Click Apply. 

iii. Set SSL Secure Tunneling to Enable. 

iv. Click Apply. 

e. Click OK. 

5. Go to Policy & Objects $>$ Firewall Policy to add an active WAN optimization firewall policy: 

a. Click Create New. 

b. Enter a Name and configure the following settings: 

Incoming Interface port2 

Outgoing Interface port3 

Source all 

Destination all 

Schedule always 

Service HTTP 

Action ACCEPT 

c. Set Inspection Mode to Proxy-based. 

d. Enable WAN Optimization and configure the following settings: 

WAN Optimization Active 

Profile Secure-wan-opt-pro 

e. Click OK. 

# To configure the server-side FortiGate unit:

1. Go to WAN Opt. & Cache $>$ Peers and change the Host ID of the server-side FortiGate unit: 

a. Click Change. The Host ID pane opens. 

b. Enter a new Host ID: 

Host ID Server-Fgt 

c. Click OK. 

2. Create the client-side FortiGate unit peer: 

a. Select Create New. The New WAN Optimization Peer opens. 

b. Configure the following settings: 

Peer Host ID Client-Fgt 

IP address 172.30.120.1 

c. Click OK. 

3. Go to WAN Opt. & Cache $>$ Authentication Groups to add the authentication group to be used for secure tunneling: 

a. Click Create New and configure the following settings: 

<table><tr><td>Name</td><td>Auth-Secure-Tunnel</td></tr><tr><td>Authentication Method</td><td>Pre-shared key</td></tr><tr><td>Pre-shared key</td><td>*****************</td></tr><tr><td>Accept peer(s)</td><td>Defined Peers Only</td></tr></table>

b. Click OK. 

4. Go to Policy & Objects $>$ Firewall Policy to add an passive WAN optimization firewall policy: 

a. Click Create New. 

b. Enter a Name and configure the following settings: 

<table><tr><td>Incoming Interface</td><td>port4</td></tr><tr><td>Outgoing Interface</td><td>port5</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

c. Set Inspection Mode to Proxy-based. 

d. Enable WAN Optimization and configure the following settings: 

<table><tr><td>WAN Optimization</td><td>Passive</td></tr><tr><td>Passive Option</td><td>Default</td></tr></table>

e. Click OK. 

5. Add a WAN optimization proxy policy from the CLI: 

```txt
config firewall proxy-policy edit0 set proxy wanopt set dstintf port5 set srcaddr all set dstaddr all set action accept set schedule always set service ALL next   
end 
```

# Configuring WAN optimization with secure tunneling from the CLI

Use the following steps to configure the example configuration from the CLI. 

# To configure the client-side FortiGate unit:

1. Change the Host ID of the client-side FortiGate: 

```txt
config wanopt settings set host-id Client-Fgt end 
```

2. Add the Host ID of the server-side FortiGate: 

```txt
config wanopt peer edit Server-Fgt set ip 192.168.20.1 next   
end 
```

3. Add a new authentication group to be used for secure tunneling: 

```txt
config wanopt auth-group  
edit Auth-Secure-Tunnel  
set auth-method psk  
set peer-accept defined  
set psk ******  
next  
end 
```

4. Add a WAN optimization profile that enabled secure tunneling and includes the authentication group, enables HTTP protocol optimization, and enables secure tunneling for HTTP traffic: 

```txt
config wanopt profile  
edit Secure-wan-opt-pro  
set auth-group Auth-Secure-Tunnel  
config http  
set status enable  
set secure-tunnel enable  
end  
next  
end 
```

5. Add an active WAN optimization firewall policy that enables secure tunneling: 

```txt
config firewall policy edit0 set srcintf port2 set dstintf port3 set srcaddr all set dstaddr all set action accept 
```

```txt
set service HTTP set schedule always set inspection-mode proxy set wanopt enable set wanopt-detection active set wanopt-profile Secure-wan-opt-pro next end 
```

# To configure the server-side FortiGate unit:

1. Change the Host ID of the server-side FortiGate: 

```txt
config wanopt settings set host-id Server-Fgt end 
```

2. Add the Host ID of the client-side FortiGate: 

```txt
config wanopt peer  
edit Client-Fgt  
set ip 172.30.120.1  
next  
end 
```

3. Add an authentication group to be used for secure tunneling: 

```tcl
config wanopt auth-group  
edit Auth-Secure-Tunnel  
set auth-method psk  
set peer-accept defined  
set psk *****  
next  
end 
```

4. Add a passive WAN optimization firewall policy: 

```tcl
config firewall policy  
edit0  
set srcintf port4  
set dstintf port5  
set srcaddr all  
set dstaddr all  
set action accept  
set service ALL  
set schedule always  
set inspection-mode proxy  
set wanopt enable  
set wanopt-detection passive  
set wanopt-passive-opt default  
next  
end 
```

5. Add a WAN optimization proxy policy: 

```txt
config firewall proxy-policy edit0 setproxy wanopt setdstintf port5 set srcaddr all set dstaddr all set action accept set schedule always set service ALL next   
end 
```

# Testing and troubleshooting the configuration

To test the configuration attempt, start a web browsing session between the client network and the web server network. For example, from a PC on the client network browse to the IP address of a web server on the web server network, for example http://192.168.10.13. Even though this address is not on the client network, you should be able to connect to this web server over the WAN optimization tunnel. 

If you can connect, the WAN Opt. Monitor widget should show the protocol that has been optimized (in this case HTTP) and the Peer Monitor widget displays the Peer information. To add the WAN Opt. Monitor and the Peer Monitor, go to Dashboard $>$ Status $>$ Add Widget $>$ WAN Opt. & Cache and add WAN Opt. Monitor and Peer Monitor. See Monitoring performance on page 4538 for more information. 

If you cannot connect, try the following to diagnose the problem: 

l Review your configuration and make sure all details such as address ranges, peer names, and IP addresses are correct. 

l Check routing on the FortiGate units and on the client and web server networks to make sure packets can be forwarded as required. The FortiGate units must be able to communicate with each other, routing on the client network must allow packets destined for the web server network to be received by the client-side FortiGate unit, and packets from the server-side FortiGate unit must be able to reach the web servers. See Routing concepts on page 522 for more information. 

You can use get and diagnose commands to display information about how WAN optimization is operating. 

# Example output

The command output for the client-side FortiGate unit shows 10 tunnels all created by the manual WAN optimization configuration: 

diagnose wad tunnel list   
Tunnel: id=100 type=manual   
vd=0 shared=no uses $=$ 0 state $= 2$ peer name $\equiv$ Server-Fgt id $= 100$ ip $= 192.168.30.12$ SSL-secured-tunnel $\equiv$ no auth-grp $=$ bytes_in $= 348$ bytes_out $= 384$ 

```txt
Tunnel: id=99 type=manual  
vd=0 shared=no uses=0 state=2  
peer name=Server-Fgt id=99 ip=192.168.30.12  
SSL-secured-tunnel=no auth-grp=  
bytes_in=348 bytes_out=384 
```

```txt
Tunnel: id=98 type=manual  
vd=0 shared=no uses=0 state=2  
peer name=Server-Fgt id=98 ip=192.168.30.12  
SSL-secured-tunnel=no auth-grp=  
bytes_in=348 bytes_out=384 
```

```perl
Tunnel: id=39 type=manual  
vd=0 shared=no uses=0 state=2  
peer name=Server-Fgt id=39 ip=192.168.30.12  
SSL-secured-tunnel=no auth-grp=  
bytes_in=1068 bytes_out=1104 
```

```txt
Tunnel: id=7 type=manual  
vd=0 shared=no uses=0 state=2  
peer name=Server-Fgt id=7 ip=192.168.30.12  
SSL-secured-tunnel=no auth-grp=  
bytes_in=1228 bytes_out=1264 
```

```txt
Tunnel: id=8 type=manual  
vd=0 shared=no uses=0 state=2  
peer name=Server-Fgt id=8 ip=192.168.30.12  
SSL-secured-tunnel=no auth-grp=  
bytes_in=1228 bytes_out=1264 
```

```txt
Tunnel: id=5 type=manual  
vd=0 shared=no uses=0 state=2  
peer name=Server-Fgt id=5 ip=192.168.30.12  
SSL-secured-tunnel=no auth-grp=  
bytes_in=1228 bytes_out=1264 
```

```txt
Tunnel: id=4 type=manual  
vd=0 shared=no uses=0 state=2  
peer name=Server-Fgt id=4 ip=192.168.30.12  
SSL-secured-tunnel=no auth-grp=  
bytes_in=1228 bytes_out=1264 
```

```txt
Tunnel: id=1 type=manual  
vd=0 shared=no uses=0 state=2  
peer name=Server-Fgt id=1 ip=192.168.30.12  
SSL-secured-tunnel=no auth-grp=  
bytes_in=1228 bytes_out=1264 
```

```txt
Tunnel: id=2 type=manual  
vd=0 shared=no uses=0 state=2  
peer name=Server-Fgt id=2 ip=192.168.30.12 
```

```txt
SSL-secured-tunnel=no auth-grp= bytes_in=1228 bytes_out=1264 Tunnels total=10 manual=10 auto=0 
```

The command output shows three tunnels all created by the active-passive WAN optimization configuration: 

```txt
Tunnel: id=22 type=auto  
    vd=0 shared=no uses=1 state=2  
    peer name=Server-Fgt id=42 ip=192.168.20.1 (best guess)  
    SSL-secured-tunnel=no auth-grp=  
        bytes_in=56693 bytes_out=10831  
Tunnel: id=24 type=auto  
    vd=0 shared=no uses=1 state=2  
    peer name=Server-Fgt id=44 ip=192.168.20.1 (best guess)  
    SSL-secured-tunnel=no auth-grp=  
        bytes_in=14833 bytes_out=3896  
Tunnel: id=26 type=auto  
    vd=0 shared=no uses=1 state=2  
    peer name=Server-Fgt id=46 ip=192.168.20.1 (best guess)  
    SSL-secured-tunnel=no auth-grp=  
        bytes_in=481 bytes_out=176  
Tunnels total=3 manual=0 auto=3 
```

The command output shows a tunnel created by active passive WAN optimization configuration with secure tunneling: 

diagnose wad tunnel list   
Tunnel: id=3 type $\equiv$ auto vd $=$ 0 shared $\equiv$ no uses $= 1$ state $= 2$ peer name $\equiv$ Server-Fgt id $= 49$ ip $= 192.168.20.1$ (best guess) SSL-secured-tunnel $\equiv$ yes auth-grp $\equiv$ Auth-Secure-Tunnel bytes_in $= 95810$ bytes_out $= 39597$ Tunnels total $= 1$ manual $= 0$ auto $= 1$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/fba8b11a958fa6c17f498057a77c9d45011b406474ff6c2dd890117a271aad52.jpg)


Unlike manual mode, for active-passive configurations, each session will negotiate an active-passive tunnel so an open session is required the display the corresponding output above. 

For example, continuous data transfer such as uploading or downloading will display tunnel output in the active-passive configuration, which is in contrast to manual mode where tunnels are always open and ready to use. 

# VM

This section contains topics on deploying FortiGate-VM: 

l Amazon Web Services on page 4563 

l Microsoft Azure on page 4563 

l Google Cloud Platform on page 4563 

l OCI on page 4564 

l AliCloud on page 4564 

l Private cloud on page 4564 

l VM license on page 4564 

l Permanent trial mode for FortiGate-VM on page 4573 

l PF and VF SR-IOV driver and virtual SPU support on page 4577 

l Using OCI IMDSv2 on page 4579 

l FIPS cipher mode for AWS, Azure, OCI, and GCP FortiGate-VMs on page 4582 

l Cloud-init on page 4584 

l TPM support for FortiGate-VM on page 4586 

# Amazon Web Services

See the FortiOS 7.6.6 AWS Administration Guide. 

# Microsoft Azure

See the FortiOS 7.6.6 Azure Administration Guide. 

For Azure vWAN deployments, see: 

l Azure vWAN NGFW Deployment Guide 

l Azure vWAN SD-WAN NGFW Deployment Guide 

# Google Cloud Platform

See the 7.6.6 FortiOS GCP Administration Guide. 

# OCI

See the 7.6.6 FortiOS OCI Administration Guide. 

# AliCloud

See the 7.6.6 FortiOS AliCloud Administration Guide. 

# Private cloud

See FortiGate Private Cloud in the document library. 

# VM license

You can access FortiGate VM License from Dashboard $>$ Status in the Virtual Machine widget. Click the device license and select FortiGate VM License. 

FortiGate VM License displays the following information: 

<table><tr><td>Field</td><td>Description</td></tr><tr><td>License status</td><td>Displays one of the following statuses: 
• Valid: VM can connect and validate the license against a FortiManager or FortiGuard server. All features are available. 
• Validation overdue: VM cannot connect and validate against a FortiManager or FortiGuard server. A check is made against how many days the warning status is continuous. If the number is less than 30 days, the status does not change. You may be seeing this status because the network environment does not allow the FortiGate-VM to connect to the FortiGuard server within 30 days. 
• 30 day Grace Period: license is expired but within the 30-day grace period. Check the expiration date for evaluation or term-based licenses. 
• Duplicate copy: license is a duplicate copy. FortiGuard returns code 401 and FortiOS sets the license status as an invalid copy. FortiGate firewall policy continues to work during this state. If the FortiGate keeps the duplicate copy status for more than 24 hours, the status changes to invalid.</td></tr><tr><td></td><td>As you cannot access Dashboard &gt; Status in the Virtual Machine widget when the license is in one of the following statuses, they do not display in the License status field:Invalid: VM cannot connect and validate against a FortiManager or FortiGuard server. A check is made against how many days the warning status is continuous. If the number is 30 days or more, the status changes to invalid. This status also occurs if the duplicate copy status persists for more than 24 hours. FortiOS restricts GUI access until a valid license is uploaded. Firewall policies do not work.FortiGuard downloads are unavailable. When the status is invalid, upon login, FortiOS redirects you to the VM license upload page.Reasons for having an invalid status include:The VM license is expired and has passed the grace period.Another VM has been already validated with FortiGuard using the same license. See Technical Note: VM License activation for details about duplicated VM instances.Pending: temporary state where the VM attempts to validate its license. The GUI displays a loading page with the message License is being validated by FortiGuard.</td></tr><tr><td>Allocated vCPUs</td><td>Number of allocated and total allowable vCPUs</td></tr><tr><td>Allocated RAM</td><td>Amount of allocated RAM. There are no RAM restrictions.</td></tr><tr><td>Expires on</td><td>Expiry date (value depends on the type of license)</td></tr></table>

This information is visible in the CLI by running get system status. See CLI troubleshooting. 

# Uploading a license file

After you submit an order for a FortiGate-VM, Fortinet sends a license registration code to the email address that you entered in the order form. Use this code on the FortiCloud portal to register the FortiGate-VM. 

Once the VM is registered, you can download the license file in .LIC format. On the FortiGate VM License page, click Upload. The system prompts you to reboot and validate the license with the FortiGuard server. Once validated, your FortiGate-VM is fully functional. 

The VM license window may also appear immediately after logging in if you are running a VM with an evaluation license that has expired. 

In cases where the GUI is inaccessible, you can upload the license using secure copy (SCP). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/fa5beb65c5353d4165dea13dbbee4df4410b510349dd718f0f466d6abd1d080d.jpg)


For information about injecting FortiFlex licenses, see Injecting the FortiFlex license. 

# To upload the license using SCP:

1. Enable SCP: 

```txt
config system global set admin-scp enable end 
```

2. Enable SSH in the administrative access for the interface where the transfer will take place: 

```txt
config system interface edit <interface> append allowaccess ssh next end 
```

3. On your computer, upload the VM license. This example is for Linux: 

```txt
scp <filename> <admin-user>@<FortiGate_IP>:vmlicense 
```

# License activation and validation

Once the license file is uploaded using the GUI or SCP, the FortiGate-VM initiates a validation process with the FortiGuard servers. For successful activation, the following requirements must be met: 

l Connectivity: The FortiGate-VM must have a valid route to the internet. 

l Upstream Firewall Rules: If the FortiGate-VM is behind another firewall, ensure that traffic is allowed to the following Fully Qualified Domain Names (FQDNs): 

<table><tr><td>Anycast FQDNs (Recommended)</td><td>Non-Anycast FQDNs (Legacy)</td></tr><tr><td>globalupdate.fortinet.net</td><td>update.fortiguard.net</td></tr><tr><td>usupdate.fortinet.net</td><td>usupdate.fortiguard.net</td></tr><tr><td>eupupdate.fortinet.net</td><td>eupdate.fortiguard.net</td></tr></table>

# Monitoring the activation process

You can monitor the license registration and communication with FortiGuard in real-time using the CLI. This is particularly useful for troubleshooting connectivity issues during initial setup. 

# To enable the debug output for the VM license validation process:

```txt
# diagnose debug application update -1
# diagnose debug enable 
```

# Validation with anycast enabled

When anycast is enabled (default), the FortiGate attempts to resolve and connect to the anycast update servers. 

```txt
# diagnose debug application update -1
# diagnose debug enable 
```

```python
do_setup[336]-Starting SETUP  
upd_fds_get_next_server[609]-no route, skip addr=[[2620:101:9000:140:173:243:140:6]],  
weight=245703642  
upd_comm_connect_fds[461]-Trying FDS 173.243.140.6:443  
[119] __ssl_certctx_load: Added cert FGVMMLTM22000354, root ca Fortinet_CA, idx 0 (default)  
[500] sslCTX_use_builtin/store: Loaded Fortinet Trusted Certs  
[520] sslCTX_use_builtinstore: Enable CRL checking.  
[527] sslCTX_use_builtinstore: Enable OCSP Stapling.  
[843] sslCTX_create_new: SSL CTX is created  
[870] ssl_new: SSL object is created  
[222] ssl_add_ftgd_hostname_check: Add hostname checking 'globalupdate.fortinet.net'  
...  
get_fcfg_response[298]-Unpacked obj: Protocol=3.0|Response=200|Firmware=FPT033-FW-6.10-0320|SerialNumber=FPT-FGT-DELL0003|Server=FDSG|Persistent=false|PEER_IP=207.102.138.19|Geolocation=BBY2-CA  
upd_vmcfg_set_status[271]-Saved status code 200  
...  
do_setup[346]-SETUP successful 
```

After the process completes, verify the final license status using the get system status command. See CLI troubleshooting on page 4569 for more information. 

# Validation with anycast disabled

If anycast is disabled, the FortiGate attempts to resolve and connect to the non-anycast update servers. 

```txt
diagnose debug application update -1 # diagnose debug enable 
```

```txt
do_setup[336]-Starting SETUP  
upd_fds_load_default_server[920]-Addr=[149.5.232.66], weight=1360977421  
upd_fds_load_default_server[920]-Addr=[12.34.97.16], weight=886148480  
upd_fds_load_default_server[920]-Addr=[173.243.138.71], weight=1974922674  
upd_fds_load_default_server[939]-Resolve and add fds update.fortiguard.net ip address OK.  
...  
[219] ssl_add_ftgd_hostname_check: Add hostname checking 'update.fortiguard.net'...  
...  
get_fcpr_response[298]-Unpacked obj: Protocol=3.0|Response=200|Firmware=FPT033-FW-6.10-0320|SerialNumber=FPT-FDS-DELL0301|Server=FDSG|Persistent=false|PEER_IP=207.102.138.19  
upd_vm_cfg_set_status[271]-Saved status code 200  
...  
do_setup[346]-SETUP successful 
```

After the process completes, verify the final license status using the get system status command. See CLI troubleshooting on page 4569 for more information. 

# VM license types

FortiGate-VM offers annual subscription licensing (S-series). SKUs are based on the number of vCPUs (1, 2, 4, 8, 16, 32, or unlimited). 

FortiGate-VM has a permanent trial license. See Permanent trial mode for FortiGate-VM on page 4573. 

The FortiFlex program allows qualified enterprise and MSSP customers to create as many VM entitlements as required. Resource consumption is based upon predefined points that are calculated on a daily basis. See Program guide. 

<table><tr><td>Feature</td><td>Trial</td><td>S-series</td><td>FortiFlex</td></tr><tr><td>Licensing and support</td><td>Hardware configuration restrictions apply. Support is not available.</td><td>Single annually contracted SKU that contains a VM base and a FortiCare/FortiGuard service bundle. Service bundles and a la carte services are available.</td><td>Annually contracted program to create multiple sets of a single entitlement per VM. Entitlements contain a VM base and FortiCare/FortiGuard bundle. Service bundles and a la carte services are available.</td></tr><tr><td>vCPU number upgrade or downgrade</td><td>Not supported.</td><td>Supported via co-term. You can also upgrade the service bundle. Contact a Fortinet sales representative to upgrade.</td><td>Natively supported via the scale up/down feature.</td></tr><tr><td>VDOM \( support^1 \)</td><td>VDOMs are supported, but restricted by the CPU allowance for the trial license. See the FortiGate-VM data sheet for default limits.</td><td>By default, all CPU levels do not support adding VDOMs, but you can add additional VDOMs via a subscription VDOM license. See the FortiGate-VM data sheet for default limits.</td><td>By default, all CPU levels do not support adding VDOMs, but you can add additional VDOMs via the scale up/down feature. See the FortiGate-VM data sheet for default limits.</td></tr></table>


1 FortiGate-VMs with one VDOM license (S-series, FortiFlex) have a maximum of two VDOMs: an administrative type root VDOM and a traffic type VDOM. To add a second VDOM, first change the root VDOM to administrative type and then add the traffic VDOM. 


# Applying a FortiFlex token

You can apply a FortiFlex token in the FortiGate VM License page for the following VM instance types: 

l Newly deployed or expired FortiGate-VM instances. After logging into the FortiOS GUI, a FortiFlex token option is available when the license popup appears. 

l Already licensed FortiGate-VM instances. You can go to this page from the Virtual Machine dashboard widget or from System $>$ FortiGuard. FortiFlex token option is available for migrating into FortiFlex. 

# Consuming a new vCPU

FortiGate-VM supports automatic vCPU hot-add/hot-remove to the limit of the license entitlement after activating an S-series license or a FortiFlex license. This enhancement removes the requirement of running the CLI command execute cpu add or performing a reboot when the FortiGate-VM has a lower number of vCPUs allocated than the licensed number of vCPUs. 

# CLI troubleshooting

In some cases, you can view more information from the CLI to diagnose issues with VM licensing. This is also useful when the GUI is inaccessible due to an invalid contract. 

Before you begin, ensure your FortiGate has the proper routes to connect to the internet. Run all following debug commands for a full picture of the issue. 


To view the license status, expiration date, and VM resources:


```txt
get system status   
Version: FortiGate-VM64-KVM v7.6.6,buildXXXX,200730 (GA)   
Serial-Number: FGVM08**********   
License Status: Valid   
License Expiration Date: 2026-12-10   
VM Resources: 1 CPU/8 allowed, 2010 MB RAM   
... 
```


To display license details:


```txt
diagnose debug vm-print-license   
SerialNumber: FGVM08******   
CreateDate: Tue Dec 10 00:57:32 2019   
License expires:Thu Dec 10 00:00:00 2026   
Expiry:366   
Key: yes   
Cert: yes   
Key2: yes 
```

Cert2: yes 

Model: 08 (11) 

CPU: 8 

MEM: 2147483647 

# To display license information from FortiGuard:

# diagnose hardware sysinfo vm full 

UUID: abbe**************************** 

valid: 1 

status: 1 

code: 200 

warn: 0 

copy: 0 

received: 4604955037 

warning: 4600905081 

recv: 202009152207 

dup: 

<table><tr><td>Field</td><td>Value</td><td>Description</td></tr><tr><td rowspan="2">valid</td><td>0</td><td>Invalid</td></tr><tr><td>1</td><td>Valid</td></tr><tr><td rowspan="7">status</td><td>0</td><td>Startup</td></tr><tr><td>1</td><td>Success</td></tr><tr><td>2</td><td>Warning</td></tr><tr><td>3</td><td>Error</td></tr><tr><td>4</td><td>Invalid copy</td></tr><tr><td>5</td><td>Evaluation license expired</td></tr><tr><td>6</td><td>Grace period. For FortiFlex, there is a two-hour grace period to begin passing traffic upon retrieving the license from FortiCloud.</td></tr><tr><td rowspan="10">code</td><td>2xx, 3xx</td><td>Success</td></tr><tr><td>200</td><td>Valid</td></tr><tr><td>202</td><td>Accepted (treated as correct response code)</td></tr><tr><td>4xx</td><td>Error</td></tr><tr><td>400</td><td>Expired</td></tr><tr><td>401</td><td>Duplicate</td></tr><tr><td>5xx, 500</td><td>Warning</td></tr><tr><td>502</td><td>Invalid. Cannot connect to FortiGuard distribution servers.</td></tr><tr><td>6xx</td><td>Evaluation license expired</td></tr><tr><td>Other codes</td><td>Error</td></tr></table>

The following are examples of common combinations: 

<table><tr><td colspan="2">Combination</td><td>Indicates...</td></tr><tr><td>valid:</td><td>1</td><td>License is valid and functioning normally.</td></tr><tr><td>status:</td><td>1</td><td></td></tr><tr><td>code:</td><td>200</td><td></td></tr><tr><td>valid:</td><td>1</td><td>License is valid but running on a duplicate instance.</td></tr><tr><td>status:</td><td>4</td><td></td></tr><tr><td>code:</td><td>401</td><td></td></tr><tr><td>valid:</td><td>0</td><td>System cannot connect to FortiGuard.</td></tr><tr><td>status:</td><td>2</td><td></td></tr><tr><td>code:</td><td>502</td><td></td></tr><tr><td>valid:</td><td>0</td><td>License is expired and invalid.</td></tr><tr><td>status:</td><td>3</td><td></td></tr><tr><td>code:</td><td>400</td><td></td></tr><tr><td>valid:</td><td>0</td><td>VM is unlicensed.</td></tr><tr><td>status:</td><td>3</td><td></td></tr><tr><td>code:</td><td>0</td><td></td></tr></table>

For FortiFlex licenses, the following command allows you to enter the license token and proxy information: 

```txt
execute vm-license <token> https://<username>:<password>@<proxy IP address>:<proxy port> 
```

FortiOS can receive the following error codes from the FortiCare server: 

```txt
1 - Runtime error (server unhandled error on FortiCare sever)  
57 - License Token is invalid  
58 - License Token is already used and cannot be used again to retrieve license key 
```

The FortiGate can generate the following error code: 

```txt
60 - Failed to request forticare license. Failed to download VM license. 
```

Contact Fortinet Support for assistance if your licensing issue persists. 

# Customizing the FortiFlex license token activation retry parameters

FortiOS supports the customization of the retries for FortiFlex license token activation. You can configure the token activation number of retries and the interval between each attempt using the following commands, respectively: 

```txt
execute vm-license-options count <integer>  
execute vm-license-options interval <interval length in seconds> 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/d39e7abf0dc259e7f014c0b4527179484deee3b6edf50e27cd54ffe67e164b5d.jpg)


If you set vm-license-options count to zero, the token activation retries indefinitely until success. 

# To define the FortiFlex token activation parameters:

1. Set the number of retries allowed: 

```txt
execute vm-license-options count 4 
```

2. Set the retry interval: 

```txt
execute vm-license-options interval 5 
```

3. Activate the license. FortiOS requests the FortiFlex license token four times, with an interval of five seconds in between, as set. 

l If FortiOS cannot verify the license within the set amount of retries, the download fails: 

```txt
execute vm license F4FC697D65428013FAKE This operation will reboot the system! Do you want to continue? (y/n)y Requesting FortiCare license token: *, proxy: (null) Requesting FortiCare license token: *, proxy: (null) Requesting FortiCare license token: *, proxy: (null) Requesting FortiCare license token: *, proxy: (null) Failed to download VM license. 
```

l If FortiOS can verify the license within the set number of retries, FortiOS successfully installs the VM license: 

```txt
execute vm-license 227602862F7E6E9XXXX  
This operation will reboot the system!  
Do you want to continue? (y/n)y  
Requesting FortiCare license token: ****, proxy: (null)  
VM license install succeeded. Rebooting firewall. 
```

FortiFlex token activation parameters can also be defined in an ISO file using the mime user-data. 

# To define the parameters in an ISO file:

1. Create a config drive ISO with a MIME file: 

```txt
Content-Type: text/plain; charset="us-ascii"  
MIME-Version: 1.0  
Content-Transfer-Encoding: 7bit  
Content-Disposition: attachment; filename="license.txt"  
"LICENSE-TOKEN: 334ADF7B49F2FEC1XXXX INTERVAL: 5 COUNT: 4 
```

See Cloud-init using config drive for more information. 

2. Attach the ISO config drive at boot time. See Cloud-init for more information. 

3. Boot up the VM and verify the token activation parameters: 

```markdown
# diagnose debug cloudinit show
>> Found config drive /dev/sr0
>> Successfully mount config drive
>> MIME parsed preconfig script
>> MIME parsed VM token
>> MIME parsed config script
>> Found metadata source: config drive
>> Run preconfig script
>> FortiGate-VM64 conf sys global
...
>> Trying to install vmlicense ...
>> License-token:334ADF7B49F2FEC1XXXX INTERVAL:5 COUNT:4
>> Run config script 
```

# Permanent trial mode for FortiGate-VM

FortiGate-VM has a permanent evaluation VM license. The evaluation VM license applies to all private cloud (VMware ESXi, KVM, and so on) and all bring your own license (BYOL) public cloud instances. 

When spinning up a new FortiGate-VM, you choose to log in to FortiCloud to activate the VM trial or upload a new license. 

Limitations of the evaluation VM license include the following: 

l Maximum of one free evaluation copy per FortiCloud account 

l Support for low encryption operation only, except for GUI management access and FortiManager communications 

l Maximum of 1 CPU and 2 GB of memory 

l Maximum of three interfaces, firewall policies, and routes 

l No FortiCare support 

l No FortiGuard support 

l Support for a maximum of two virtual domains (VDOM). When using multi-VDOM mode, the root VDOM must be an admin type and the other can be a traffic VDOM. See VDOM types on page 3543. 

# To obtain the permanent VM trial license from FortiCare using the CLI:

1. A newly deployed FortiGate-VM no longer has a valid evaluation license, even if the instance has only 1 CPU and 2 GB of memory. Run get sys stat. The following output is expected: 

```txt
Version: FortiGate-VM64 v7.6.6, buildXXXX, 220715 (interim)  
...  
Serial-Number: FGVMEVNXFLTGKOBC  
License Status: Invalid  
VM Resources: 1 CPU/1 allowed, 2007 MB RAM/2048 MB allowed 
```

2. Obtain the permanent VM trial license from FortiCare: 

```txt
execute vm-license-options account-id xxxx@fortinet.com 
```

```txt
execute vm-license-options account-passwordxxxxxxxxx 
```

execute vm-license   
This VM is using the evaluation license. This license does not expire. Limitations of the Evaluation VM license include: 1.Support for low encryption operation only 2.Maximum of 1 CPU and 2GiB of memory 3.Maximum of three interfaces, firewall policies,and routes each 4.No FortiCare Support   
This operation will reboot the system !   
Do you want to continue? $(y / n)y$ Connection to 10.6.30.74 closed. 

3. You can run the following commands to check that the permanent VM trial license is valid: 

l get system status. The following output is expected: 

```txt
Version: FortiGate-VM64 v7.6.6, buildXXXXX, 220715 (interim)  
...  
Serial-Number: FGVMEVNXFLTGKOBC  
License Status: Valid  
VM Resources: 1 CPU/1 allowed, 2007 MB RAM/2048 MB allowed 
```

l diagnose hardware sysinfo vm full. The following output is expected: 

```txt
UUID: 4213ddbcc94f2520b0d75eeafe1b319c7  
valid: 1 
```

```yaml
status: 1  
code: 0  
warn: 0  
copy: 0  
received: 4294939472  
warning: 4294939472  
recv: 202207162014  
dup: 
```

l diagnose debug vm-print-license. The following output is expected: 

```txt
SerialNumber: FGVMEVNXFLTGKOBC  
CreateDate: Sat Jul 16 20:11:15 2022  
UUID: 4213ddbc94f2520b0d75eeafe1b319c7  
Key: yes  
Cert: yes  
Key2: yes  
Cert2: yes  
Model: EVAL (1)  
CPU: 1  
MEM: 2048  
VDOM license:  
    permanent: 2  
    subscription: 0 
```

# To obtain the permanent VM trial license from FortiCare using the GUI:

1. When unlicensed, the FortiOS GUI allows you to download the permanent VM trial license from FortiCare with your FortiCare account credentials. In the FortiGate VM License page, for How will you license this VM?, select Evaluation License. 

FortiGate VM License 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/2ac37f1f289e1b1a22c4b69aabe69f580a0ac94931a76c65fd339fce86bcca6b.jpg)


Upload a new license orreconfigure the VM. 

How willyou license this VM?O Full License 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/d8c73041c7962b530404bfb5956c9599c84e1793aadfb049750dc1fd6988680e.jpg)


Evaluation License 

This license can only be used once per FortiCare account and has several restrictions: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/602403702223d2caefbe7c2a8c9ec27d1dbf8edb0d79b2d610905a0fc12475d1.jpg)


· Support for low encryption operation only 

· Maximum of 1 CPU and 2GiB of memory 

· Maximum of three interfaces, firewall policies,and routes each 

· No FortiCare Support 

Learn more about the Evaluation VM License 

Login to FortiCare to activate VM Trial 

Email 

Password 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/f23f083b90db9396caa49eaac697bd1963e5a66deeaab439929a07ee7ac57818.jpg)


@fortinet.com 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/fb0d9d818935c010bb17f7bd8a79b00cf2e6177f894a8463755a38f19cf9b999.jpg)


Are you a government user? 。 

OK 

Cancel 

2. In the Email field, enter your FortiCare account email address. 

3. In the Password field, enter your FortiCare account password. 

4. Click OK. When a permanent VM trial license is applied, the FortiOS, the GUI shows a summary of the license limitations and allows you to upload a paid VM license. 

FortiGate VM License 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/77a18e04de242cb48a3b5fe372837dfb1e8872a75cfb3807b8bc6772bacc5ace.jpg)


This VM is using the evaluation license. This license does not expire. Limitations of the Evaluation VM License include: 

· Support for low encryption operation only 

· Maximum of 1 CPU and 2GiB of memory 

· Maximum of three interfaces, firewall policies, and routes each 

· No FortiCare Support 

Learn more about the Evaluation VM License 

Allocated vCPUs 

100% 

1/1 

Allocated RAM 

98% 

2 GiB/2 GiB 

Upload License File 

Select file 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/c72700de5f5ae192408e542b517883f460d0da0a77e39c1e04d873aec88ebe6c.jpg)


Upload 

Cancel 

# To allow FortiManager to apply a license to an unlicensed FortiGate-VM instance:

1. Confirm that the FortiGate is unlicensed by running get system status in the FortiOS CLI. The following shows expected output for this command: 

```txt
Version: FortiGate-VM64-AZURE v7.6.6, buildXXXX, 220728 (interim)  
...  
Serial-Number: FGVMEVTN8UP4KIA6  
License Status: Invalid  
VM Resources: 1 CPU/1 allowed, 1945 MB RAM/2048 MB allowed 
```

2. In the FortiOS CLI, configure the FortiManager as central management: 

```txt
config system central-management
    set type fortimanager
    set fmg "<FortiManager IP address>";
end 
```

3. In FortiManager, configure the VM license as Installing VM licenses on managed devices describes. 

# PF and VF SR-IOV driver and virtual SPU support

Physical function (PF) and virtual function (VF) PCI Passthrough and SR-IOV drivers in FortiGate guest VM are supported. 

PF provides the ability for PCI Passthrough, but requires an entire Network Interface Card (NIC) for a VM. It can usually achieve greater performance than a Virtual Function (VF) based SR-IOV. PF is also expensive. While VF allows one NIC to be shared among multiple guests VMs, PF is allocated to one port on a VM. 

The supported driver versions are: 

<table><tr><td>Driver</td><td>Version</td><td>Hypervisor</td><td>PCI-Passthrough/SR-IOV</td><td>vSPU (In-guest DPDK)</td><td>Note</td></tr><tr><td>ixgbe</td><td>5.3.7</td><td rowspan="7">ESXi, KVM</td><td rowspan="7">Yes</td><td>Yes</td><td></td></tr><tr><td>Ixgbevf</td><td>4.3.5</td><td></td><td></td></tr><tr><td>i40e</td><td>2.12.6</td><td></td><td></td></tr><tr><td>i40evf</td><td>3.6.15</td><td></td><td>Available in FortiOS 6.4.0 and earlier versions.</td></tr><tr><td>lavf</td><td>4.5.3</td><td>Yes</td><td>Replaces i40evf in FortiOS 6.4.1 and later versions. Supports Intel E810-C 100G adapters.</td></tr><tr><td>MIx5</td><td>24.04-0.6.6</td><td></td><td>Supports Nvidia ConnectX-5 and ConnectX-6 100G adapters.</td></tr><tr><td>Bnxt_en</td><td>1.10.1-216.0.416.1</td><td></td><td>Available in FortiOS 6.4.3 and later versions. Supports Broadcom P2100G 100G adapters.</td></tr><tr><td>Vmxnet3</td><td>1.4.16.0-k-NAPI</td><td>ESXi</td><td></td><td></td><td>The combination of VMware ESXi and NSX-T does not support virtual SPU (vSPU).</td></tr><tr><td>ICE</td><td>1.9.11</td><td>ESXi, KVM</td><td>Yes</td><td>Yes</td><td>Added support to Intel 25GbE E-810 card and its variants (E810-XXVDA2 and E810-XXVDA4)</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/e86b6ae31811e3b5f73497b6b18830d89746dfdff9cabf79ad3ecac7188fdf8b.jpg)


Other hypervisors, such as Xen or Microsoft Hyper-V, may work with vSPU, although they are unverified. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/ccc22ca8098b9867cccb1b80957a2a8fd8a01dd34f359ab9cd7704e542e4995b.jpg)


All tools and software utilities for UEFI 1.X have been removed from 6.2.0 and later releases. Update to UEFI 2.x to use the UEFI tools or software utilities. 

You perform the configuration to use PF or VF on the hypervisor, and do not configure it on the FortiGate. 

# To check what driver is being used on the FortiGate:

```yaml
# diagnose hardware deviceinfo nic port2
Name: port2
Driver: i40e
Version: 2.4.10
Bus: 0000:03:00.0
Hwaddr: 3c:fd:fe:1e:98:02
Permanent Hwaddr:3c:fd:fe:1e:98:02
State: up
Link: up
Mtu: 1500
Supported: auto 1000full 10000full
Advertised: auto 1000full 10000full
Auto: disabled
Rx packets: 0
Rx bytes: 0
Rx compressed: 0 
```

# Using OCI IMDSv2

OCI IMDSv2 offers increased security for accessing instance metadata compared to IMDSv1. IMDSv2 is used in OCI SDN connectors and on instance deployments with bootstrap metadata. When upgrading from previous FortiOS builds with legacy IMDSv1 endpoints, the endpoints will be updated to IMDSv2, and the same calls can be made. 

The following use cases illustrate IMDSv2 support on the FortiGate-VM. 

# To configure the Oracle OCI instance to use IMDSv2:

1. In OCI, deploy an instance using IMDSv2 with bootstrap metadata. There are two methods to enable IMDSv2 : 

l Use the OCI command line to deploy an instance using user-data. This example uses a MIME file that contains the license and configuration, as well as a JSON file that specifies to disable V1 metadata. 

```batch
oci compute instance launch --availability-domain wwwl:US-ASHBURN-AD-1 --compartment-id ocid1.tenancy.oc1..aaaaaaaaaa3aaaaaaaaaaaaaa7xxxxxxxx54aaaaaa4xxxxxxxx55xxxa --display-name fos-byol-v6.4.6-b2290-emulated --image-id ocid1(image.oc1.iad.aaaaaaa6xxx43xxxxxxxxx7aaaaaaaaaaaaaa3xxxxxxxxxx -- subnet-id 
```

```batch
ocid1 subnet.oc1.iad.aaaaaaaxxxxxxxxxx2xxxxxxxxxxxxxxxxxxx5aaa4xxxxxxxxxxxxx42aaa --shape VM.Standard1.4 --assign-public-ip true --user-data-file /home/oci/userdata/mime.txt --ssh-authorized-keys-file /home/oci/userdata/myfirstkeypair.pub --instance-options file:///home/oci/scripts/metadatav2.json 
```

```txt
root@mail:/home/oci/scripts# cat metadatav2.json { "areLegacyImdsEndpointsDisabled": true } 
```

l While the instance is running, edit the instance metadata service version in the GUI ,and change the allowed IMDS version to VERSION 2 ONLY (see Getting Instance Metadata in the OCI documentation). 

Edit Instance Metadata Service Version 

Whenenabled.applications that relv on the instance metadata service(iMDS)must use the Enable this setting only if the image supports IMDSv2. 

ALLOWED IMDS VERSION 

VERSION2ONLY 

Save Changes Cancel 

2. The FortiGate will use the metadata v2 endpoints to get the metadata bootstrap information. In FortiOS, verify this by running the following after bootup: 

# diagnose debug cloudinit show 

# To configure an SDN connector with meta-IAM enabled and firewall addresses to obtain dynamic addresses:

1. Configure an IAM policy and dynamic group (see How Policies Work and Managing Dynamic Groups in the OCI documentation). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/b01299a5e08bc3074be1524ab6be98c2f318c34440bd1aee5bd011cfe72b8bd6.jpg)


thomasscriptpolicy 

Delete 

Policy Information 

Version Date:Keep version current 

Compartment:fortinetoraclecloud1(root) 

Description:policy forsdn-connector 

Created:Wed,Nov18.2020,00:45:21UTC 

Resources 

Statements 

Statements 

EditPolicy Statements 

Allowdynamic-groupthomasscriptgrouptomanage all-resourcesinTENANCY 

Showing 1Item 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/a369f9dc266bcaa2f707713b1fc3a07176d8f01e8a4261af0ca1219419873025.jpg)


2. In FortiOS, configure the OCI Fabric connector (see OCI SDN connector using certificates on page 4323 for detailed instructions): 

a. Create the SDN connector. 

b. Verify that the OCI connector comes up (Security Fabric $>$ External Connectors page indicates the status is up). 

c. Configure a dynamic firewall address with a filter. 

d. Verify the dynamic firewall address is resolved by the SDN connector. 

# To manually update the external IP:

```txt
execute update-eip  
instance: fos-byol-v6.4.6-b2290-emulated  
vnic0: fos-byol-v6.4.6-b2290-emulated  
10.0.0.58 (129.213.138.192)  
port1: 10.0.0.58, eip: 129.213.138.192  
EIP is updated successfully 
```

# To verify the OCI daemon debugs related to metadata:

```yaml
diagnose test application ocid 4  
instance: fos-byol-v6.4.6-b2290-emulated  
vnic0: fos-byol-v6.4.6-b2290-emulated  
10.0.0.58 
```

```markdown
# diagnose test application ocid 5  
Compartment Id:ocid1.tenancy.oc1..aaaaaaaaaa3aaaaaaaaaaata7xxxxxxxx54aaaaaa4xxxxxxxx55xxxxa  
Instance Id:ocid1.instance.oc1.iad.xxxxxxxxxxxxxx4aaaaa5aaaaaaa4xxxxxxxx2aaaaaaa  
Instance Name:fos-byol-v6.4.6-b2290-emulated  
OCI Regarxiehlion:us-ashburn-1 
```

```txt
diagnose test application ocid 6 Instance Principal Token has been refreshed 
```

# FIPS cipher mode for AWS, Azure, OCI, and GCP FortiGate-VMs

AWS, Azure, OCI, and GCP FortiGate-VMs support FIPS cipher mode. You must remove all VPN configurations before you can enable FIPS CC mode. 

FIPS cipher mode only allows a restricted set of ciphers for features that require encryption, such as SSH, IPsec and Agentless VPN, and HTTPS. You cannot use insecure protocols such as Telnet, TFTP, and HTTP to access the FortiGate-VM. 

You must perform a factory reset to disable fips-ciphers mode. 

# To enable fips-cipher mode:

config system fips-cc set status fips-ciphers end Warning: entering fips-ciphers mode. To exit this mode, factory reset is required. Do you want to continue? $(y / n)$ y 

FIPS-CC cipher mode is silently enabled when configured via cloud-init. 

The following behavior occurs when you enable FIPS cipher mode: 

l You can restore a license, image, configuration, and so on from an FTP server. 

l The following options are available: 

<table><tr><td>SSH algorithms</td><td>· aes128-gcm@openssh.com
· aes256-gcm@openssh.com
· hmac-sha2-256
· hmac-sha2-512</td></tr><tr><td>IKE/IPsec phase1 proposals</td><td>· aes128-sha256
· aes128-sha256
· aes128-sha384
· aes128-sha384
· aes128-sha512
· aes128-sha512
· aes128gcm-prfsha256
· aes128gcm-prfsha256
· aes128gcm-prfsha384
· aes128gcm-prfsha384
· aes128gcm-prfsha512
· aes128gcm-prfsha512
· aes256-sha256
· aes256-sha256</td></tr><tr><td></td><td>· aes256-sha384
· aes256-sha384
· aes256-sha512
· aes256-sha512
· aes256gcm-prfsha256
· aes256gcm-prfsha256
· aes256gcm-prfsha384
· aes256gcm-prfsha384
· aes256gcm-prfsha512
· aes256gcm-prfsha512</td></tr><tr><td>IKE/IPsec phase2 proposals</td><td>· aes128-sha256
· aes128-sha256
· aes128-sha384
· aes128-sha384
· aes128-sha512
· aes128-sha512
· aes128gcm
· aes128gcm
· aes256-sha256
· aes256-sha256
· aes256-sha384
· aes256-sha384
· aes256-sha512
· aes256-sha512
· aes256gcm
· aes256gcm</td></tr><tr><td>IKE/IPsec DH groups</td><td>· Default = 19, or any three from 14 - 21, 27 - 32</td></tr><tr><td>HTTPS for admin and Agentless VPN (with RSA server certificate) TLS suites</td><td>PFS:
· TLS_AES_256_GCM_SHA384
· ECDHE-RSA-AES256-GCM-SHA384
· DHE-RSA-AES256-GCM-SHA384
· TLS_AES_128_GCM_SHA256
· ECDHE-RSA-AES128-GCM-SHA256
· DHE-RSA-AES128-GCM-SHA256
Elliptic curves:
· prime256v1
· secp384r1
· secp521r1
DH group:
· RFC3526/Oakley group 14 (2048 bits)</td></tr></table>

HTTPS for admin and Agentless VPN (with ECC server certificate) TLS suites 

PFS: 

l TLS_AES_256_GCM_SHA384 

l ECDHE-ECDSA-AES256-GCM-SHA384 

l TLS_AES_128_GCM_SHA256 

l ECDHE-ECDSA-AES128-GCM-SHA256 

Elliptic curves: 

l prime256v1 

l secp384r1 

l secp521r1 

l The FortiCare license is validated. 

l FortiGuard databases and engines are updated. 

l The DH-RSA-AES128-GCM-SHA256 and DH-RSA-AES256-GCM-SHA384 ciphers are not supported. 

# Cloud-init

You can use cloud-init to preconfigure a FortiGate-VM instance before bootup using a text file. For example, you can include a license or configuration information in the cloud-init file, so that the license and configuration is already present on the FortiGate-VM after initialization. All FortiGate-VM public and private cloud platforms support cloud-init. You can provide the cloud-init file when initializing the FortiGate-VM through the GUI of your desired cloud platform. 

When providing FortiOS configuration in the cloud-init text file, you can include a full backed up FortiOS configuration or a partial configuration. For a partial configuration, provide the configuration in the form of CLI commands. The example in this topic includes a partial configuration that consists of the following CLI commands: 

```txt
config system global set hostname mimecheck set admintimeout 480 end 
```

```txt
config system admin  
edit admin  
set password 12345678  
next  
end 
```

The following shows the content of an example cloud-init MIME file that includes the FortiGate-VM license and some configuration. The example omits most of the license file content for security purposes: 

```txt
Content-Type: multipart/mixed; boundary \(= "\) \(= = = = = = = = = = = = = = = = = = = = = = = = = = = =   
MIME-Version:1.0   
-- \(= = = = = = = = = = = = = = = = = = = = = =\) 0740947994048919689 \(\equiv =\)   
Content-Type:text/plain; charset="us-ascii" 
```

```eml
MIME-Version: 1.0  
Content-Transfer-Encoding: 7bit  
Content-Disposition: attachment; filename="config"  
config system global  
set hostname mimecheck  
set adminttimeout 480  
end  
config system admin  
edit admin  
set password 12345678  
end  
--------=0740947994048919689==  
Content-Type: text/plain; charset="us-ascii"  
MIME-Version: 1.0  
Content-Transfer-Encoding: 7bit  
Content-Disposition: attachment; filename="license"  
--------BEGIN FGT VM LICENSE--------  
QAAAAM9mmdw0/C5oquSAhgYYurEyOAEtChjuEt8N1vQZszsj6FMpzv9FFL18DuV8  
C7JSP1JqFSjTEeSLa/crt084Df7gGQAAgZ3Rwxj0eKPEgl4i4cQKpcECVcXM4hcb  
uquoVJ7Nca1B4mZUE3v4Bu007fZZJCd02  
--------END FGT VM LICENSE--------  
--------=0740947994048919689=-- 
```

To debug the cloud-init configuration, use the diagnose debug cloud-init show command. The following shows example output for this command: 

```txt
>> Checking metadata source config drive  
>> Found config drive /dev/sr0  
>> Successfully mount config drive  
>> MIME parsed preconfig script  
>> Found metadata source: config drive  
>> Trying to install vmlicense ...  
>> Run config script  
>> FGVMULTM12345678 $  
>> FGVMULTM12345678 $ config system global  
>> FGVMULTM12345678 (global) $ set hostname vFGTvm00  
>> FGVMULTM12345678 (global) $ end  
>> vFGTvm00 $ config system admin  
>> vFGTvm00 (admin) $ edit admin  
>> vFGTvm00 (admin) $ set password 12345678  
>> vFGTvm00 (admin) $ end  
>> vFGTvm00 $  
>> vFGTvm00 $ config system interface  
>> vFGTvm00 (interface) $ edit port1  
>> vFGTvm00 (port1) $ set mode static  
>> vFGTvm00 (port1) $ set ip 10.6.30.169/24  
>> vFGTvm00 (port1) $ set allowaccess ping https ssh snmp http telnet fgfm radius-acct probe-response ftm 
```

```txt
>> vFGTvm00 (port1) $ next
>> vFGTvm00 (interface) $ edit port2
>> vFGTvm00 (port2) $ set mode static
>> vFGTvm00 (port2) $ set ip 10.1.100.169/24
>> vFGTvm00 (port2) $ set allowaccess ping https ssh snmp http telnet fgfm radius-acct probe-response ftm
>> vFGTvm00 (port2) $ next
>> vFGTvm00 (interface) $ edit port3
>> vFGTvm00 (port3) $ set mode static
>> vFGTvm00 (port3) $ set ip 172.16.200.169/24
>> vFGTvm00 (port3) $ set allowaccess ping https ssh snmp http telnet fgfm radius-acct probe-response ftm
>> vFGTvm00 (port3) $ next
>> vFGTvm00 (interface) $ end
>> vFGTvm00 $
>> vFGTvm00 $ config firewall policy
>> vFGTvm00 (policy) $ edit 0
>> vFGTvm00 (0) $ set srcintf "port2"
>> vFGTvm00 (0) $ set dstintf "port3"
>> vFGTvm00 (0) $ set srcaddr "all"
>> vFGTvm00 (0) $ set dstaddr "all"
>> vFGTvm00 (0) $ set action accept
>> vFGTvm00 (0) $ set schedule "always"
>> vFGTvm00 (0) $ set service "ALL"
>> vFGTvm00 (0) $ set nat enable
>> vFGTvm00 (0) $ next
>> vFGTvm00 (policy) $ end
>> vFGTvm00 $
>> vFGTvm00 $ config router static
>> vFGTvm00 (static) $ edit 1
>> vFGTvm00 (1) $ set gateway 172.16.200.254
>> vFGTvm00 (1) $ set device "port3"
>> vFGTvm00 (1) $ next
>> The destination is set to 0.0.0.0/0 which means all IP addresses.
>> vFGTvm00 (static) $ end
>> vFGTvm00 $
>> Finish running config script 
```

# TPM support for FortiGate-VM

Using the TPM module, the FortiGate can generate, store, and authenticate cryptographic keys. When TPM is enabled on a FortiGate,a master-encryption-password is automatically generated to encrypt sensitive data on the FortiGate such as IPsec VPN preshared keys (PSK), and other passwords and keys as this document lists. In turn, a TPM-generated primary key, which is stored on the TPM, encrypts this masterencryption-password. 

When the FortiGate backs up configurations to a configuration file, the master-encryption-password encrypts passwords and keys. The primary key also encrypts the master-encryption-password. Therefore, 

when restoring a config file, if the FortiGate unit does not have TPM enabled, or does not have the same master-encryption-key, you cannot upload the configuration file. 

This enhancement adds TPM support to FGT-VM64 platforms. Hypervisors with software TPM emulator packages installed can support the TPM feature in FortiOS. This feature supports KVM/QEMU. 

For information about TPM, see Trusted platform module support on page 3533. 

Passwords and keys that the masterencryptionkey can encrypt include: 

l Alert email user password 

l BGP and other routing-related configurations 

l External resource 

l FortiGuard proxy password 

l FortiToken/FortiToken Mobile seed 

l High availability password 

l Link Monitor server-side password 

l IPsec VPN PSK 

l Local certificate private key 

l SDN connector server-side password 

l Local, LDAP, RADIUS, FSSO, and other user category-related passwords 

l Modem/PPPoE 

l NST password 

l NTP Password 

l SNMP 

l Wireless security-related password 

You cannot restore a private key-encrypted configuration via the FortiOS GUI if private-data-encryption is disabled. The following shows the GUI in this scenario: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/adbe42331e7d41585479adfbee889758953e5d249bee8a71d7235c3f3449a499.jpg)


Also, if a configuration backup was taken while the private-data-encryption is enabled, then private-dataencryption is disabled and re-enabled again, the configuration backup will no longer be able to be restored. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/ed927f320bad169c82bd116408782e113422851dfcde2e9104bff20fbe8b5316.jpg)


# To check if your FortiGate has a TPM:

1. Verify that the required packages are installed on the Linux KVM host: 

```txt
packet@kvm-s01:~$ lsb_release -a
No LSB modules are available.
Distributor ID: Ubuntu
Description: Ubuntu 22.04.1 LTS
Release: 22.04
Codename: jammy
packet@kvm-s01:~$
packet@kvm-s01:~$ apt list swtpm swtpm-tools qemu libvirt0 virtinst
Listing... Done
libvirt0/jammy-updates,jammy-updates,now 8.0.0-1ubuntu7.1 amd64 [installed,automatic]
qemu/jammy-updates,jammy-updates,now 1:6.2+dfsg-2ubuntu6.3 amd64 [installed]
swtpm-tools/jammy,jammy,now 0.6.3-0ubuntu3 amd64 [installed]
swtpm/jammy,jammy,now 0.6.3-0ubuntu3 amd64 [installed]
virtinst/jammy,jammy,jammy,jammy,now 1:4.0.0-1 all [installed] 
```

2. Import a FGT_VM64_KVM VM to the host. You may want to change the following script to fit your setup: 

```batch
UUID="\\(uuid)"   
SKU="FGT_VM64_KVM"   
VER=7   
NUM=0418   
CPU=2   
RAM=2048   
CONTROLLER="type=id,index=0"   
BUS="ide"   
MODEL="virtio"   
RND_MAC({printf '90:6C:AC:%02X:%02X\n' \\((RANDOM%256))\\) ((RANDOM%256));}   
MACADDR \(=\) \\(RND_MAC)   
DOMAIN \)\equiv\( \\)SKU-v\\(VER-b\\)NUM   
qemu-image create -f qcow2 \$DOMAIN-log.qcow2 1024M   
qemu-image create -f qcow2 \$DOMAIN-wanopt.qcow2 1024M   
virt-install --connect qemu:///system \\ --name \$DOMAIN \\ --uuid \$UUID \\ --virt-type kvm \\ --arch=x86_64 \\ --hvm \\ --osinfo linux \\ --os-variant=generic \\ --graphics vnc,listen=0.0.0.0 --noautoconsole \\ --cpu host-passthrough \\ --vcpus \(=\) \\(CPU \\ --ram \$RAM \\ --sysinfo host \\ --controller \$CONTROLLER \\ --boot hd,menu=on \\ 
```

--disk fortios.qcow2,device $\equiv$ disk,bus $\equiv$ BUS,format $\equiv$ qcow2,cache $\equiv$ none,io=native   
--disk $DOMAIN-log.qcow2,device $\equiv$ disk,bus $\equiv$ BUS,format $\equiv$ qcow2,cache $\equiv$ none,io=native   
--disk $DOMAIN-wanopt.qcow2,device $\equiv$ disk,bus $\equiv$ BUS,format $\equiv$ qcow2,cache $\equiv$ none,io=native   
--features kvm Hidden $=$ on,smm $=$ on   
--tpm backend.type $\equiv$ emulator,frontend-version $= 2.0$ ,model $\equiv$ tsp-tis   
--network bridge $\equiv$ br1, model $\equiv$ MODEL, mac $\equiv$ MACADDR:01   
--network bridge $\equiv$ br2, model $\equiv$ MODEL, mac $\equiv$ MACADDR:02   
--network bridge $\equiv$ br3, model $\equiv$ MODEL, mac $\equiv$ MACADDR:03   
--network bridge $\equiv$ br4, model $\equiv$ MODEL, mac $\equiv$ MACADDR:04   
--import 


Key pairs are created on the host when the VM with TPM is imported:


```txt
packet@kvm-s01:~$ sudo ls -al /var/lib/swtpm-localca/  
total 56  
drwxr-x--- 2 swtpm root 4096 Sep 21 08:09 .  
drwxr-xr-x 49 root root 4096 Sep 19 12:42 ..  
-rwxr-xr-x 1 swtpm swtpm 0 Sep 21 08:09 .lock.swtpm-localca  
-rw-r--r-- 1 swtpm swtpm 5519 Sep 21 08:09 01.pem  
-rw-r--r-- 1 swtpm swtpm 1 Sep 21 08:19 certserial  
-rw-r--r-- 1 swtpm swtpm 48 Sep 21 08:09 index.txt  
-rw-r--r-- 1 swtpm swtpm 21 Sep 21 08:09 index.txt attr  
-rw-r--r-- 1 swtpm swtpm 0 Sep 21 08:09 index.txt old  
-rw-r--r-- 1 swtpm swtpm 5519 Sep 21 08:09 issuercert.pem  
-rw-r--r-- 1 swtpm swtpm 3 Sep 21 08:09 serial  
-rw-r--r-- 1 swtpm swtpm 3 Sep 21 08:09 serial(old  
-rw-r----- 1 swtpm swtpm 2459 Sep 21 08:09 signkey.pem  
-rw-r--r-- 1 swtpm swtpm 1468 Sep 21 08:09 swtpm-localca-rootca-cert.pem  
-rw-r----- 1 swtpm swtpm 2459 Sep 21 08:09 swtpm-localca-rootca-privkey.pem  
packet@kvm-s01:~$  
packet@kvm-s01:~$ sudo cat /var/log/swtpm/libvirt/qemu/FGT_VM64_KVM_v7.0.8_b0418-swtpm.log  
Starting vTPM manufacturing as swtpm:swtpm @ Wed 21 Sep 2023 08:09:30 AM PDT  
Successfully created RSA 2048 EK with handle 0x81010001. 
```

```txt
Invoking /usr/lib/x86_64-linux-gnu/swtpm/swtpm-localca --type ek --ek b0a85bad0cb79ef673f05f4d3fdb4f65da3171d86a392e60435c18a431a3062aafaadb22e2af06b2522cfcf959ca34ba38684859beb8064f2ba610735cb1dccee1388b9da840a4732d626358e383f0d089592d04dfc15b7e82285f1fa1b 4a73bd1bfdbfb0d75a02f94f069ae1546d2f28f984046f384f4b35ef1451a191628b2a1329f138dad4e4407d0d03b2f 71defc568642fe74d98f0e383e8ac1a5c94b4c30c1a0aaa0cfe96bc9316397582cbbb834557a2112aad32d3f1e825e 8dfbd569bb9b2492728c425609515568f17d42aaa8a5fdaf973a441aa8bf20762101a9e2507ee0b4e876280e36474 b4c10179df18fe066db708d0c11e741a8e722154c9 --dir /var/lib/libvirt/swtpm/eb3c65cc-d354-11ea-a7dc-08002799a4d5(tpm--logfile/var/log/swtpm/libvirt/qemu/FGT_VM64_KVM_v7.0.8_b0418-swtpm.log --vmid FGT_VM64_KVM_v7.0.8_b0418:eb3c65cc-d354-11ea-a7dc-08002799a4d5 --tpm-spec-family 2.0 --tpm-spec-level 0 --tpm-spec-revision 164 --tpm-manufacturer id:00001014 --tpm-model swtpm --tpm-version id:20191023 --tpm2 --configfile /etc/swtpm-localca.conf --optsfile /etc/swtpm-localca(options 
```

Creating root CA and a local CA's signing key and issuer cert. 

Successfully created EK certificate locally. 

```txt
Invoking /usr/lib/x86_64-linux-gnu/swtpm/swtpm-localca --type platform --ek b0a85bad0cb79ef673f05f4d3fdb4f65da3171d86a392e60435c18a431a3062aafaadb22e2af06b2522cff959ca33 4ba38684859beb8064f2ba610735cb1dccee1388b9da840a4732d626358e383f0d089592d04dfc15b7e82285f1fa1b 4a73bd1bfdbf0d75a02f94f069ae1546d2f28f984046f384f4b35ef1451a191628b2a1329f138dad4e4407d0d03b2f 
```

71defc568642fe74d98f0e383e8ac1a5c94b4c30c1a0aae0cfe96bc9316397582cbbb834557a2112aad32d3f1e825e 8dfbd569bb9b2492728c425609515568f17d42aee8a5fdaf973a441aaf8bf20762101a9e2507ee0b4e876280e36474 b4c10179df18fe066db708d0c11e741a8e722154c9 --dir /var/lib/libvirt/swtpm/eb3c65cc-d354-11eaa7dc-08002799a4d5/tpm2 --logfile /var/log/swtpm/libvirt/qemu/FGT_VM64_KVM_v7.0.8_b0418- swtpm.log --vmid FGT_VM64_KVM_v7.0.8_b0418:eb3c65cc-d354-11ea-a7dc-08002799a4d5 --tpm-specfamily 2.0 --tpm-spec-level 0 --tpm-spec-revision 164 --tpm-manufacturer id:00001014 --tpmmodel swtpm --tpm-version id:20191023 --tpm2 --configfile /etc/swtpm-localca.conf --optsfile /etc/swtpm-localca.options Successfully created platform certificate locally. Successfully created NVRAM area 0x1c00002 for RSA 2048 EK certificate. Successfully created NVRAM area 0x1c08000 for platform certificate. Successfully created ECC EK with handle 0x81010016. 

Invoking /usr/lib/x86_64-linux-gnu/swtpm/swtpm-localca --type ek --ek x=d28e9411dbe9aa0ada17c179c0854bebcf2d7ef2f94f42ef92f4e2deb28b568c9ecabd847fd36a974efceb7b0d54 893e,y=6b777ed060459c7907eb639665b3e64d9a93e692b7a4c0d20a18acafb6a2ae8e1284e948060266b96c1c23c c883e7634,id=secp384r1 --dir /var/lib/libvirt/swtpm/eb3c65cc-d354-11ea-a7dc-08002799a4d5/tpm2 --logfile /var/log/swtpm/libvirt/qemu/FGT_VM64_KVM_v7.0.8_b0418-swtpm.log --vmid FGT_VM64_KVM_ v7.0.8_b0418:eb3c65cc-d354-11ea-a7dc-08002799a4d5 --tpm-spec-family 2.0 --tpm-spec-level 0 -- tpm-spec-revision 164 --tpm-manufacturer id:00001014 --tpm-model swtpm --tpm-version id:20191023 --tpm2 --configfile /etc/swtpm-localca.conf --optsfile /etc/swtpm-localca.options Successfully created EK certificate locally. 

Successfully created NVRAM area 0x1c00016 for ECC EK certificate. Successfully activated PCR banks sha1,sha256 among sha1,sha256,sha384,sha512. Successfully authored TPM state. Ending vTPM manufacturing $\boldsymbol { \mathcal { Q } }$ Wed 21 Sep 2023 08:09:33 AM PDT Starting vTPM manufacturing as swtpm:swtpm $\boldsymbol { \ @ }$ Wed 21 Sep 2023 08:19:44 AM PDT Successfully created RSA 2048 EK with handle 0x81010001. 

Invoking /usr/lib/x86_64-linux-gnu/swtpm/swtpm-localca --type ek --ek b49eb6d250c2add268fe448098b458f57e3a47719c3fbcc49fb85ecddd937f2f662a238eee0b8814ea3c07a4beeeba d5a4ef30fd224e9051fad2ae29256ba7b85b03aef004ec05d2fd1e8139edcb3396b0b2b0a2adfb6b29fd975a9daf38 5aa3ffc0739fbc2d6b5850b9f424c787074ac56571fc15564b3dfbd847f2c79d310dfea27f2a694bb2c49d3bbb2e2d 2a61c29d4214140358dfe23b97562ea8c756da7942e8be3b260da9dfccb26383c4734c76d6e8e47e55055c1a697c13 79faf3b41400034b201115fb0913151f0a1d4b963208e5f758ad9c59ee1da145d2bc740069768545085d18a0010891 5214014b8b99fb47611f8b9260c70a4e2cef3ce1c7 --dir /var/lib/libvirt/swtpm/eb3c65cc-d354-11eaa7dc-08002799a4d5/tpm2 --logfile /var/log/swtpm/libvirt/qemu/FGT_VM64_KVM_v7.0.8_b0418- swtpm.log --vmid FGT_VM64_KVM_v7.0.8_b0418:eb3c65cc-d354-11ea-a7dc-08002799a4d5 --tpm-specfamily 2.0 --tpm-spec-level 0 --tpm-spec-revision 164 --tpm-manufacturer id:00001014 --tpmmodel swtpm --tpm-version id:20191023 --tpm2 --configfile /etc/swtpm-localca.conf --optsfile /etc/swtpm-localca.options 

Successfully created EK certificate locally. 

Invoking /usr/lib/x86_64-linux-gnu/swtpm/swtpm-localca --type platform --ek b49eb6d250c2add268fe448098b458f57e3a47719c3fbcc49fb85ecddd937f2f662a238eee0b8814ea3c07a4beeeba d5a4ef30fd224e9051fad2ae29256ba7b85b03aef004ec05d2fd1e8139edcb3396b0b2b0a2adfb6b29fd975a9daf38 5aa3ffc0739fbc2d6b5850b9f424c787074ac56571fc15564b3dfbd847f2c79d310dfea27f2a694bb2c49d3bbb2e2d 2a61c29d4214140358dfe23b97562ea8c756da7942e8be3b260da9dfccb26383c4734c76d6e8e47e55055c1a697c13 79faf3b41400034b201115fb0913151f0a1d4b963208e5f758ad9c59ee1da145d2bc740069768545085d18a0010891 5214014b8b99fb47611f8b9260c70a4e2cef3ce1c7 --dir /var/lib/libvirt/swtpm/eb3c65cc-d354-11eaa7dc-08002799a4d5/tpm2 --logfile /var/log/swtpm/libvirt/qemu/FGT_VM64_KVM_v7.0.8_b0418- swtpm.log --vmid FGT_VM64_KVM_v7.0.8_b0418:eb3c65cc-d354-11ea-a7dc-08002799a4d5 --tpm-specfamily 2.0 --tpm-spec-level 0 --tpm-spec-revision 164 --tpm-manufacturer id:00001014 --tpmmodel swtpm --tpm-version id:20191023 --tpm2 --configfile /etc/swtpm-localca.conf --optsfile 

```txt
/etc/swtpm-localca(options   
Successfully created platform certificate locally.   
Successfully created NVRAM area 0x1c00002 for RSA 2048 EK certificate.   
Successfully created NVRAM area 0x1c08000 for platform certificate.   
Successfully created ECC EK with handle 0x81010016. Invoking /usr/lib/x86_64-linux-gnu/swtpm/swtpm-localca --type ek --ek   
\(\mathbf{x} = 56a69f0827e7f4fc237dfb8202573f910140516cedd4d85f62b443b627d6eb3075993a5e757119ed56ab43daa76e   
5f23,y=c38364e2663bcb8cab92a658c2f4054826ca36d6cff99ea0a7a2ef9f600bf5902902482a67ad90101930ed7   
f17cc613d,id=secp384r1 --dir /var/lib/libvirt/swtpm/eb3c65cc-d354-11ea-a7dc-08002799a4d5(tpm2   
--logfile /var/log/swtpm/libvirt/qemu/FGT_VM64_KVM_v7.0.8_b0418-swtpm.log --vmid FGT_VM64_KVM_   
v7.0.8_b0418:eb3c65cc-d354-11ea-a7dc-08002799a4d5 --tpm-spec-family 2.0 --tpm-spec-level 0 --   
tpm-spec-revision 164 --tpm-manufacturer id:00001014 --tpm-model swtpm --tpm-version   
id:20191023 --tpm2 --configfile /etc/swtpm-localca.conf --optsfile /etc/swtpm-localcaoptions   
Successfully created EK certificate locally.   
Successfully created NVRAM area 0x1c00016 for ECC EK certificate.   
Successfully activated PCR banks sha1,sha256 among sha1,sha256,sha384,sha512.   
Successfully authored TPM state.   
Ending vTPM manufacturing @ Wed 21 Sep 2023 08:19:44 AM PDT 
```

3. Log in to FGT_VM64_KVM and check TPM status: 

```txt
FGT_VM64_KVM # diagnose hardware deviceinfo tpm   
TPM capability information of fixed properties:   
TPM_PT_FAMILY_INDICATOR: 2.0   
TPM_PT_LEVEL: 0   
TPM_PT_REVISION: 164   
TPM_PT_DAY_OF_YEAR: 75   
TPM_PT_YEAR: 2021   
TPM_PT_MANUFACTURER: IBM   
TPM_PT/vendor_STRING: SW TPM   
TPM_PT/vendor_STRING_1 in HEX: 0x53572020   
TPM_PT/vendor_STRING_2 in HEX: 0x2054504d   
TPM_PT Vendor_STRING_3 in HEX: 0x0000000   
TPM_PT Vendor_STRING_4 in HEX: 0x0000000   
TPM_PT Vendor_TPM_TYPE: 1   
TPM_PT_FIRMWARE_VERSION: 8217.4131.22.13878   
TPM_PT_FIRMWARE_VERSION in HEX: 0x2019102300163636   
TPM_PT MEMORY:   
Shared RAM: 0 CLEAR   
Shared NV: 1 SET   
Object Copied To Ram: 1 SET   
TPM_PT_PERMANENT:   
Owner Auth Set: 0 CLEAR   
Sendersement Auth Set: 0 CLEAR   
Lockout Auth Set: 0 CLEAR   
Disable Clear: 0 CLEAR 
```

```txt
In Lockout: 0 CLEAR TPM Generated EPS: 1 SET 
```

```txt
FGT_VM64_KVM # diagnose tpm get-property 
```

```txt
TPM capability information of fixed properties: 
```

```txt
TPM PT FAMILY INDICATOR: 2.0 
```

```txt
TPM PT_LEVEL: 0 
```

```txt
TPM PT REVISION: 164 
```

```javascript
TPM_PT_DAY_OF_YEAR: 75 
```

```txt
TPM PT YEAR: 2021 
```

```txt
TPM_PT_MANUFACTURER: IBM 
```

```txt
TPM_PT_VENDOR_STRING: SW TPM 
```

```txt
TPM_PT_VENDOR_STRING_1 in HEX: 0x53572020 
```

```txt
TPM_PT_VENDOR_STRING_2 in HEX: 0x2054504d 
```

```python
TPM_PT_VENDOR_STRING_3 in HEX: 0x00000000 
```

```txt
TPM PT VENDOR STRING 4 in HEX: 0x00000000 
```

```txt
TPM_PT_VENDOR_TPM_TYPE: 1 
```

```txt
TPM_PT_FIRMWARE_VERSION: 8217.4131.22.13878 
```

```txt
TPM_PT_FIRMWARE_VERSION in HEX: 0x2019102300163636 
```

```txt
TPM_PT_MEMORY: 
```

```txt
Shared RAM: 0 CLEAR  
Shared NV: 1 SET  
Object Copied To Ram: 1 SET 
```

```txt
TPM_PT_PERMANENT: 
```

```txt
Owner Auth Set: 0 CLEAR  
Sendorsement Auth Set: 0 CLEAR  
Lockout Auth Set: 0 CLEAR  
Disable Clear: 0 CLEAR  
In Lockout: 0 CLEAR  
TPM Generated EPS: 1 SET 
```

```txt
FGT_VM64_KVM # diagnose tpm get-var-property 
```

```txt
TPM capability information of variable properties: 
```

```txt
TPM_PT_STARTUP_CLEAR: 
```

```txt
Ph Enable: 1 SET  
Sh Enable: 1 SET  
Eh Enable: 1 SET  
Orderly: 0 CLE 
```

```txt
FGT_VM64_KVM # diagnose tpm read-clock 
```

```txt
Clock info: 
```

```txt
Time since the last TPM_Init:  
2375158 ms = 0 y, 0 d, 0 h, 39 min, 35 s, 158 ms  
Time during which the TPM has been powered:  
2375319 ms = 0 y, 0 d, 0 h, 39 min, 35 s, 319 ms  
TPM Reset since the last TPM2_Clear: 5  
Number of times that TPM2_Shutdown: 0  
Safe: 1 = Yes 
```

```txt
FGT_VM64_KVM # diagnose tspm shutdown-prepare Shutdown works as expected. 
```

```txt
FGT_VM64_KVM # diagnose tspm selftest Successfully tested. Works as expected. 
```

```txt
FGT_VM64_KVM # diagnose tsp generate-random-number  
Random value:  
0x00000000: 0x73 0xF1 0x9F 0x31 
```

```asm
FGT_VM64_KVM # diagnose tspm SHA-1 1234567890abcdef1234567890abcdef 1234567890abcdef1234567890abcdef TPM2HASH of '1234567890abcdef1234567890abcdef' with SHA-1:   
0x00000000: 62 0A 31 15 69 9A 42 2B   
0x00000008: D8 74 DE 31 D3 E6 91 1C   
0x00000010: 58 3A 76 75 
```

```csv
FGT_VM64_KVM # diagnose tspm SHA-256 1234567890abcdef1234567890abcdef 1234567890abcdef1234567890abcdef   
TPM2HASH of '1234567890abcdef1234567890abcdef' with SHA-256:   
0x00000000: C5 12 D9 2E 35 45 B2 F1   
0x00000008: 22 2E 4B 4C 6A F6 D3 30   
0x0000010: EC 30 02 A0 4B CA A4 1D   
0x0000018: F9 CC 2C 49 62 84 96 D6 
```

4. Enable TPM and input the master encryption password. This is an example. Using 0123456789abcdef0123456789abcdef as your private key is not recommended: 

```txt
FGT_VM64_KVM # execute private-encryption-key sample  
Private encryption is not enabled.  
Command fail. Return code 7 
```

```txt
FGT_VM64_KVM # config system global  
FGT_VM64_KVM (global) # set private-data-encryption enable  
FGT_VM64_KVM (global) # end  
This operation will generate a random private data encryption key!  
Previous config files encrypted with the system default key cannot be restored after this operation!  
Do you want to continue? (y/n)y  
Private data encryption key generation succeeded! 
```

The following shows an example of a successful activation: 

```txt
FGT_VM64_KVM # execute private-encryption-key sample B64TEXT: u7o0x1iBjPFu4XLZVq5/RpOzrDJ9htRo6Jjhfts4BaI= B64HMAC: FHmUhzSyT0IEfyoRnfdTFbY210o= 
```

Note the B64TEXT and B64HMAC sample keys. Run the following to verify the feature: 

```txt
FGT_VM64_KVM # execute private-encryption-key verify u7o0x1iBjPFu4XLZVq5/RpoZrDJ9htRo6Jjhfts4BaI= FHmUhzSyT0IEfyoRnfdTFbY2l0o= Verification passed. 
```

5. Back up the config: 

```txt
FGT_VM64_KVM # execute backup config tftp FGVM02TM12345678.conf 172.18.70.161  
Please wait...  
Connect to tftp server 172.18.70.161 ...  
#  
Send config file to tftp server OK. 
```

6. Verify that the backup config has private-encryption-key: 

```shell
packet@1804:/mnt/incoming$ less FGVM02TM12345678.conf
#config-version=FGVMK6-7.0.8-FW-build0418-220920:opmode=0:vdom=0:user=admin
#conf_file_ver=2079893748141389
#buildno=0418
#global_vdom=1
#private-encryption-key=oY5GhQK3w0Ddn0EX+8hp6UYpjB4=
config system global
set admin-server-cert "Fortinet_Factory"
set alias "FortiGate-VM64-KVM"
set hostname "FGT_VM64_KVM"
set private-data-encryption enable
settimezone 04
end 
```

# Hyperscale firewall

Hyperscale hardware and facilities can scale a distributed computing environment up to thousands of servers. It is about achieving massive scale in computing, typically for big data or cloud computing. 

A hyperscale firewall secures hyperscale data centers and 5G networks. 

See the Hyperscale Firewall Guide. For information about the difference between hyperscale and standard FortiOS CGNAT, see Hyperscale and standard FortiOS CGNAT feature comparison. 

# Troubleshooting

This section is intended for administrators with super_admin permissions who require assistance with basic and advanced troubleshooting. Administrators with other types of permissions may not be able to perform all of the tasks in this section. 

This section contains the following troubleshooting topics: 

l Troubleshooting methodologies on page 4597 

l Connectivity Fault Management on page 4600 

l Troubleshooting scenarios on page 4603 

l System date and time settings on page 4605 

l Checking the hardware connections on page 4606 

l Checking FortiOS network settings on page 4607 

l Checking CPU and memory resources on page 4609 

l FortiGuard server settings on page 4663 

l Troubleshooting high CPU usage on page 4612 

l Checking the modem status on page 4616 

l Running ping and traceroute on page 4617 

l Checking the logs on page 4622 

l Verifying routing table contents in NAT mode on page 4623 

l Verifying the correct route is being used on page 4623 

l Verifying the correct firewall policy is being used on page 4624 

l Checking the bridging information in transparent mode on page 4624 

l Checking wireless information on page 4626 

l Performing a sniffer trace or packet capture on page 4627 

l Debugging the packet flow on page 4629 

l Testing a proxy operation on page 4634 

l Displaying detail Hardware NIC information on page 4634 

l Performing a traffic trace on page 4640 

l Using a session table on page 4640 

l Finding object dependencies on page 4648 

l Diagnosing NPU-based interfaces on page 4649 

l Identifying the XAUI link used for a specific traffic stream on page 4651 

l Running the TAC report on page 4652 

l Using the process monitor on page 4652 

l Computing file hashes on page 4654 

l Other commands on page 4657 

l FortiGuard troubleshooting on page 4661 

l View open and in use ports on page 4666 

l IPS and AV engine version on page 4667 

l print tablesize on page 4668 

l CLI troubleshooting cheat sheet on page 4669 

l CLI error codes on page 4669 

l Additional resources on page 4669 

# Troubleshooting methodologies

The sections in this topic provide an overview of how to prepare to troubleshoot problems in FortiGate. They include verifiying your user permissions, establishing a baseline, defining the problem, and creating a plan. 

# Verify user permissions

Before you begin troubleshooting, verify the following: 

l You have administrator privileges for the FortiGate. 

l The FortiGate is integrated into your network. 

l The operation mode is configured. 

l The system time, DNS settings, administrator password, and network interfaces are configured. 

l Firmware, FortiGuard AntiVirus, FortiGuard Application Control, and FortiGuard IPS are up to date. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/53a3371766d5fbf9e14da012b36c17e862b4d858a14a319dff23759a4d42526a.jpg)


If you are using a FortiGate that has virtual domains (VDOMs) enabled, you can often troubleshoot within your own VDOM. However, you should inform the super_admin for the FortiGate that you will be performing troubleshooting tasks. 

You may also need access to other networking equipment, such as switches, routers, and servers to carry out tests. If you do not have access to this equipment, contact your network administrator for assistance. 

# Establish a baseline

FortiGate operates at all layers of the OSI model. For this reason, troubleshooting can be complex. Establishing baseline parameters for your system before a problem occurs helps to reduce the complexity when you need to troubleshoot. 

A best practice is to establish and record the normal operating status. Regular operation data shows trends, and allows you to see where changes occur when problems arise. You can gather this data by using logs and SNMP tools to monitor the system performance or by regularly running information gathering commands and saving the output. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/018c49d39a05c817d0faecefbcad6404d26241da8d6514600b01ca5dad1eaabe.jpg)


You should back up your FortiOS configuration on a regular basis even when you are not troubleshooting. You can restore the backed up configuration as needed to save time recreating it from the factory default settings. 

Use the following CLI commands to obtain normal operating data for a FortiGate: 

<table><tr><td>get system status</td><td>Displays firmware versions and FortiGuard engine versions, and other system information.</td></tr><tr><td>get system performance status</td><td>Displays CPU and memory states, average network usage, average sessions and session setup rate, viruses caught, IPS attacks blocked, and uptime.</td></tr><tr><td>get hardware memory</td><td>Displays information about memory.</td></tr><tr><td>get system session status</td><td>Displays total number of sessions.</td></tr><tr><td>get router info routing-table all</td><td>Displays all the routes in the routing table, including their type, source, and other useful data.</td></tr><tr><td>get ips session</td><td>Displays memory used and maximum amount available to IPS as well as counts</td></tr><tr><td>get webfilter ftgd-statistics</td><td>Displays a list of FortiGuard related counts of status, errors, and other data.</td></tr><tr><td>diagnose sys session list</td><td>Displays the list of current detailed sessions.</td></tr><tr><td>show sys dns</td><td>Displays the configured DNS servers.</td></tr><tr><td>diagnose sys ntp status</td><td>Displays information about NTP servers.</td></tr></table>

You can run any commands that apply to your system for information gathering. For example, if you have active VPN connections, use the get vpn series of commands to get more information about them. 

Use execute tac report to get an extensive snapshot of your system. This command runs many diagnostic commands for specific configurations. It also records the current state of each feature regardless of the features deployed on your FortiGate. If you need to troubleshoot later, you can run the same command again and compare the differences to identify any suspicious output. 

# Define the problem

The following questions are intended to compare the current behavior of the FortiGate with normal operations to help you define the problem. Be specific with your answers. After you define the problem, search for a solution in the troubleshooting scenarios section, and then create a plan to resolve it. 

<table><tr><td>What is the problem?</td><td>The problem being observed may not be the actual problem. You should determine where the problem lies before starting to troubleshoot the FortiGate.</td></tr><tr><td>Was the device working before?</td><td>If the device never worked, it might be defective. For more information, see Troubleshooting your installation on page 49.</td></tr><tr><td>Can the problem be reproduced?</td><td>If the problem is intermittent, it may be dependent on system load. Intermittent problems are challenging to troubleshoot because they are difficult to reproduce.</td></tr><tr><td>What has changed?</td><td>Use the FortiGate event log to identify possible configuration changes.</td></tr><tr><td></td><td>There may be changes in the operating environment. For example, there might be a gradual increase in load as more sites are forwarded through the firewall.If something has changed, roll back the change and assess the impact.</td></tr><tr><td>What is the scope of the problem?</td><td>After you isolate the problem, determine what applications, users, devices, and operating systems the problem affects.The following questions are intended to narrow the scope of the problem and identify what to check during troubleshooting. The more factors you can eliminate, the less you need to check. For this reason, be as specific and accurate as possible when gathering information.What is not working?Is more than one thing not working?Is it partly working? If so, what parts are working?Is it a connectivity issue for the entire device, or is there an application that isn't reaching the Internet?Where did the problem occur?When did the problem occur and to which users or groups of users?What components are involved?What applications are affected?Can you use a packet sniffer to trace the problem?Can you use system debugging or look in the session table to trace the problem?Do any of the log files indicate a failure has occurred?</td></tr></table>

# Create a troubleshooting plan

After you define the problem and its scope, develop a troubleshooting plan. 

<table><tr><td>Create checklist</td><td>Make a list all the possible causes of the problem and how you can test for each cause.
Create a checklist to keep track of what has been tried and what is left to test. Checklists are useful when more than one person is performing troubleshooting tasks.</td></tr><tr><td>Obtain the required equipment</td><td>Testing your solution may require additional networking equipment, computers, or other devices.
Network administrators usually have additional networking equipment available to loan you, or a lab where you can bring the FortiGate unit to test.
If you do not have access to equipment, check for shareware applications that can perform the same tasks. Often, there are software solutions you can use when hardware is too expensive.</td></tr><tr><td>Consult Fortinetroubleshooting resources</td><td>After the checklist is created, refer to the troubleshooting scenariossections to assist with implementing your plan. See Troubleshootingscenarios on page 4603.</td></tr><tr><td rowspan="2">Gather information fortechnical support</td><td>If you still require technical assistance after the plan is implemented, beprepared to provide Fortinet technical support with followinginformation:· Firmware build version (use the get system status command)· Network topology diagram· Recent configuration file· Recent debug log (optional)· Summary of troubleshooting steps you have taken and the results.</td></tr><tr><td>Do not provide the output from the execute tac reportunless the support team requests it. The output fromthis command is very large and is not required in manycases.</td></tr><tr><td>Contact technical support</td><td>Before contacting technical support, ensure you have login access(preferably with full read/write privileges) to all networking devices thatcould be relevant to troubleshooting.If you are using VMs, be prepared to have someone who can log in to thevirtual hosting platform in case it is necessary to check and possiblymodify resource allocation.For information about contacting technical support, go to FortiCareSupport Service page.</td></tr></table>

# Connectivity Fault Management

Some FortiGate hardware models support Connectivity Fault Management (CFM) technology. With CFM, administrators can easily diagnose and resolve issues in Ethernet networks. CFM provides tools for monitoring, testing, and verifying the connectivity and performance of network segments. 

The following platforms support CFM: 

<table><tr><td>FortiGate</td><td>FG-40F, FG-40F-3G4G, FG-60E, FG-60F, FG-61E, FG-61F, FG-80E, FG-80E-POE, FG-80F-POE, FG-81E, FG-81E-POE, FG-81F, FG-90E-POE, FG-100F, FG-101F, FG-200E, FG-200F, FG-1100E</td></tr><tr><td>FortiWiFi</td><td>FWF-40F, FWF-60E, FWF-60F, FWF-61E, FWF-61F</td></tr></table>

Use the config ethernet-oam cfm command to configure the CFM protocol. 

```txt
config ethernet-oam cfm edit <domain-id> set domain-name <string> set domain-level <integer> 
```

```tcl
config service  
edit <service-id>  
set service-name <string>  
set interface "<string>"  
set mepid <integer>  
set message-interval <integer>  
set cos <integer>  
set sender-id {none | Hostname}  
next  
end  
next  
end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>&lt;domain-id&gt;</td><td>Specify the domain ID for the Ethernet layer operation, administration, and management (OAM) protocol. A unique domain ID is used to communicate with other peers under the same domain ID and domain level.</td></tr><tr><td>domain-level &lt;integer&gt;</td><td>Specify the OAM maintenance level (0 to 7, with 0 being the smallest and 7 being the largest). A unique domain level is used to communicate with other devices under the same domain ID and domain level.</td></tr><tr><td>domain-name &lt;string&gt;</td><td>Specify the OAM domain name or maintenance domain identifier (MDID). Other peer devices recognize the domain name. All devices in the same domain with the same service level can communicate with each other.</td></tr></table>

A domain can provide multiple services. Each service uses a special service ID. The following items describe a service: 

<table><tr><td>Command</td><td>Description</td></tr><tr><td>&lt;service-id&gt;</td><td>Specify the ID for the service.</td></tr><tr><td>service-name &lt;string&gt;</td><td>Specify the name of the service.</td></tr><tr><td>interface &lt;string&gt;</td><td>Specify the name of the VLAN interface where the service is enabled.
The service is associated with a particular VLAN network port and can't be accessed by other network ports.</td></tr><tr><td>mepid &lt;integer&gt;</td><td>Specify the unique ID of the maintenance association endpoints (MEP) (1 - 8191). The service is associated with a unique MEP ID and can't respond to other service requests of a different MEP ID.</td></tr><tr><td>message interval &lt;integer&gt;</td><td>Specify the continuity-check message frequency interval in milliseconds.
Determines how long to send a continuity-check message to determine whether the service is alive.</td></tr><tr><td>cos &lt;integer&gt;</td><td>Specify the class of service (COS) bit for continuity-check messages (0 to 7). CoS is an optional, special bit in the packet of continuity-check messages.</td></tr><tr><td>sender-id {none | hostname}</td><td>Specify the type, length, value (TLV) sender ID:</td></tr><tr><td></td><td>none: indicates no sender ID.</td></tr><tr><td></td><td>hostname: uses the Fortinet production name of the device as the sender ID, for example, FortiGate-80F.</td></tr><tr><td></td><td>The sender ID is an optional column that includes a hostname in the packet of continuity-check messages.</td></tr></table>

The following diagnose commands can be used with this feature: 

<table><tr><td>Command</td><td>Description</td></tr><tr><td>diagnose ethernet-oam 
cfmpeer</td><td>Locate peers configured with config ethernet-oam cfm that are using the CFM Continuity Check Protocol (CCP) protocol to connect to the CCP daemon (CCD).</td></tr><tr><td>diagnose debug application 
cfmd {enable | disable}</td><td>Enable or disable debugging messages of the CFM protocol. 
• enable: enable debugging messages for the CFM protocol. Messages appear on the console. 
• disable: disable debugging messages.</td></tr></table>

The following execute commands can be used with this feature: 

<table><tr><td>Command</td><td>Description</td></tr><tr><td>execute ethernet ping</td><td>Check if an interface has a peer with mac address and level available under CFM support.</td></tr><tr><td>execute ethernet traceroute</td><td>Check the Ethernet traceroute with the peer FortiGate. The traceroute is instructed to achieve a peer through an interface with mac_address and level available under CFM support.</td></tr></table>

# Example

In this example, an interface (vlan101) connects FortiGate 81F to FortiGate 101F. CFM is configured for the interface (vlan101) on the FortiGate 81F. All steps are performed on the FortiGate 101F. 

Because this feature is based on IEEE 802.1Q, an IP address is not needed to connect the interface. 

# To configure and use CFM :

1. Configure CFM for the interface named vlan101: 

```tcl
config ethernet-oam cfm  
edit 1  
set domain-name cfm-test  
set domain-level 1  
config service  
edit 1  
set service-name vlan-101 
```

```txt
set interface "vlan101" set mepid 101 set message-interval 10000 set cos 7 set sender-id Hostname next end next end 
```

2. On the FortiGate 101F, show the peers connecting to the device: 

```txt
# diagnose ethernet-oam cfmpeer wait for the responses from CCD daemons ...   
\(= = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = =   
= = = = = = = - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -   
= 1 MAC \(=\) e0:23:ff:9b:07:0a, state \(=\) UP, mdlevel \(= 1\) ,domain_name \(=\) cfm-test,service_name \(=\) vlan-101, mpid \(= 81\) TLV_port_status \(=\) PsUP, TLV-interface_status \(=\) isUp   
\(= \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \cdot\) END 
```

3. On FortiGate 101F, check whether the interface has a peer under CFM support: 

```txt
execute ethernet ping vlan101 1 5 e0:23:ff:9b:07:0a  
Sending CFM LBM to e0:23:ff:9b:07:0a  
64 bytes from e0:23:ff:9b:07:0a, sequence 422603820, 1 ms  
64 bytes from e0:23:ff:9b:07:0a, sequence 422603821, 1 ms  
64 bytes from e0:23:ff:9b:07:0a, sequence 422603822, 1 ms  
64 bytes from e0:23:ff:9b:07:0a, sequence 422603823, 1 ms  
64 bytes from e0:23:ff:9b:07:0a, sequence 422603824, 1 ms 
```

4. Execute the Ethernet traceroute: 

execute ethernet traceroute vlan101 1 e0:23:ff:9b:07:0a   
Sending CFM LTM probe to e0:23:ff:9b:07:0a   
ethtrace_main: flags $= 0$ ,usefdbonly $= 0$ ttl 1:LTM with id 984984516   
cfm_MATCHltr - 384   
cfm_MATCHltr - 404 reply from e0:23:ff:9b:07:0a, id $\equiv$ 984984516,ttl $\equiv 0$ RlyHit 

# Troubleshooting scenarios

The following table is intended to help you diagnose common problems and provides links to the corresponding troubleshooting topics: 

<table><tr><td>Problem</td><td>Probable cause</td><td>Recommended action</td></tr><tr><td>Hardware connections</td><td>·Are all of the cables and interfaces connected properly?
·Is the LED for the interface green?</td><td>Checking the hardware connections on page 4606</td></tr><tr><td>FortiOS network settings</td><td>·If you are having problems connecting to the management interface, is your protocol enabled on the interface for administrative access?
·Does the interface have an IP address?</td><td>Checking FortiOS network settings on page 4607</td></tr><tr><td>CPU and memory resources</td><td>·Is the CPU running at almost 100 percent usage?
·Is your FortiGate running low on memory?</td><td>Checking CPU and memory resources on page 4609</td></tr><tr><td>Modem status</td><td>·Is the modem connected?
·Are there PPP issues?</td><td>Checking the modem status on page 4616</td></tr><tr><td>Ping and traceroute</td><td>Is the FortiGate experiencing complete packet loss?</td><td>Running ping and traceroute on page 4617</td></tr><tr><td>Logs</td><td>Do you need to identify a problem?</td><td>Checking the logs on page 4622</td></tr><tr><td>Contents of the routing table (in NAT mode)</td><td>·Are there routes in the routing table for default and static routes?
·Do all connected subnets have a route in the routing table?
·Does a route have a higher priority than it should?</td><td>Verifying routing table contents in NAT mode on page 4623</td></tr><tr><td>Traffic routes</td><td>Is the traffic routed correctly?</td><td>Verifying the correct route is being used on page 4623</td></tr><tr><td>Firewall policies</td><td>Is the correct firewall policy applied to the expected traffic?</td><td>Verifying the correct firewall policy is being used on page 4624</td></tr><tr><td>Bridging information in transparent mode</td><td>Are you having problems in transparent mode?</td><td>Checking the bridging information in transparent mode on page 4624</td></tr><tr><td>Firewall session list</td><td>Are there active firewall sessions?</td><td>Using a session table on page 4640</td></tr><tr><td>Wireless Network</td><td>Is the wireless network working properly?</td><td>Checking wireless information on page 4626</td></tr><tr><td>FortiGuard connectivity</td><td>Is the FortiGate communicating properly with FortiGuard?</td><td>Verifying connectivity to FortiGuard on page 4661</td></tr><tr><td>Sniffer trace</td><td>·Is traffic entering the FortiGate? Does the traffic arrive on the expected interface?·Is the ARP resolution correct for the next-hop destination?·Is the traffic exiting the FortiGate to the destination as expected?·Is the FortiGate sending traffic back to the originator?</td><td>Performing a sniffer trace or packet capture on page 4627</td></tr><tr><td>Packet flow</td><td>Is traffic entering or leaving the FortiGate as expected?</td><td>Debugging the packet flow on page 4629</td></tr><tr><td>FortiGate is frozen or halted</td><td>The FortiGate may have experienced a kernel issue.</td><td>On supported models, use the NMI button to troubleshoot kernel issues.</td></tr></table>

# System date and time settings

The system date and time are important for FortiGuard services, logging events, sending alerts, and certificates that have a time requirement to check for validity. 

The wrong time makes the log entries confusing and difficult to use. If all devices have the same time, it helps to correlate log entries from different devices. 

When possible, use Network Time Protocol (NTP) to set the date and time. This is an automatic method that does not require manual intervention. However, you must ensure that the port is allowed through the firewalls on your network. FortiToken synchronization requires NTP in many situations. 

For information about setting the system date and time, see Setting the system time on page 3515. 

# To view and configure the date and time in the GUI:

1. Go to Dashboard $>$ Status. The date and time are displayed in the System Information widget, next to System Time. 

2. Go to System $>$ Settings. 

3. In the System Time section, select NTP, and then configure the Time Zone, and Set Time settings as required. 

# To view the date and time in the CLI:

# execute date current date is: 2024-07-23 

# execute time current time is: 14:17:00 last ntp sync:Tue Jul 23 13:25:21 2024 

# To configure the date and time in the CLI:

Use the set timezone ? command to display a list of timezones and the integers that represent them. 

```txt
config system global settimezone <integer>   
end   
config system ntp set type custom config ntpserver edit 1 set server "ntp1.fortinet.net" next edit 2 set server "ntp2.fortinet.net" next end set ntpsync enable set syncinterval 60   
end 
```

# Checking the hardware connections

If traffic is not flowing from the FortiGate, there may be a problem with the hardware connection. 

# To check hardware connections:

1. Ensure the network cables are plugged into the interfaces. 

2. Verify the LED connection lights for the network cables indicate there is a connection. The lights are typically green when there is a connection. 

3. Change the cable when: 

l The cable or its connector are damaged. 

l You are unsure of the type or quality of the cable, such as straight through or crossover. 

l You see exposed wires at the connector. 

4. Connect the FortiGate to different hardware. 

5. Go to Network $>$ Interfaces to ensure the link status for the interface is set to Up. 

The link status is based on the physical connection and cannot be set in FortiOS. 

# To enable an interface in the GUI:

You should still perform basic software connectivity tests to ensure complete connectivity even if there was a problem with the hardware connection. The interface might also be disabled, or its Status might be set to Down. See Interfaces on page 199. 

1. Go to Network $>$ Interfaces. 

2. Select an interface, such as Port1, and click Edit. 

3. In the Miscellaneous area, next to Status, click Enabled. 

4. Click OK. 

# To enable an interface in the CLI:

```txt
config system interface edit port1 set status up next end 
```

# Checking FortiOS network settings

Check the FortiOS network settings if you have problems connecting to the management interface. FortiOS network settings include, interface settings, DNS Settings, and DHCP settings. 

# Interface settings

If you can access the FortiGate with the management cable only, you can view the interface settings in the GUI. 

# To view the interface settings in the GUI:

1. Go to Network $>$ Interfaces. 

2. Select an interface and click Edit. 

3. Check the following interfaces to ensure they are not blocking traffic. 

<table><tr><td>Setting</td><td>Description</td></tr><tr><td>Link Status</td><td>The status is Up when a valid cable is plugged in. The status is Down when an invalid cable is plugged in.The Link Status is shown physically by the connection LED for the interface. If the LED is green, the connection is good. If Link Status is Down, the interface does not work.Link status also appears in the Network &gt; Interfaces page by default.</td></tr><tr><td>Addressing mode</td><td>Do not use DHCP if you do not have a DHCP server. You will not be able to log into an interface in DHCP mode as it will not have an IP address.</td></tr><tr><td>IP/Network Mask</td><td>An interface requires an IP address to connect to other devices. Ensure there is a valid IP address in this field. The one exception is when DHCP is enabled for this interface to get its IP address from an external DHCP server.</td></tr><tr><td>IPv6 address</td><td>The same protocol must be used by both ends to complete the connection. Ensure this interface and the remote connection are both using IPv4 or both are using IPv6 addresses.</td></tr><tr><td>Administrative access</td><td>If no protocols are selected, you will have to use the local management cable to connect to the unit. If you are using IPv6, configure the IPv6 administrative access protocols.</td></tr><tr><td>Status</td><td>Ensure the status is set to Up or the interface will not work.</td></tr></table>

# To display the internal interface settings in the CLI:

```txt
FGT# show system interface <interface_name> 
```

# To view the list of possible interface settings:

```txt
config system interface edit <interface_name> get end 
```

# DNS settings

# To view DNS settings in the GUI:

Go to Network > DNS. 

You can trace many networking problems back to DNS issues. Check the following items: 

1. Are there values for both the Primary DNS server and Secondary DNS server fields. 

2. Is the Local Domain Name correct? 

3. Are you using IPv6 addressing? If so, are the IPv6 DNS settings correct? 

4. Are you using Dynamic DNS (DDNS)? If so, is it using the correct server, credentials, and interface? 

5. Can you contact both DNS servers to verify the servers are operational? 

6. If an interface addressing mode is set to DHCP and is set to override the internal DNS, is that interface receiving a valid DNS entry from the DHCP server? Is it a reasonable address and can it be contacted to verify it is operational? 

7. Are there any DENY security policies that need to allow DNS? 

8. Can any internal device perform a successful traceroute to a location using the FQDN? 

# DHCP server settings

DHCP servers are common on internal and wireless networks. The DHCP server will cause problems if it is not configured correctly. 

# To view DHCP server settings in the GUI:

1. Go to Network $>$ Interfaces. 

2. Select an interface, and click Edit. 

# Check the following items:

1. Is the DHCP server enabled? 

2. Is the DHCP server entry set to Relay? If so, verify there is another DHCP server to which requests can be relayed. Otherwise, set it to Server. 

3. Does the DHCP server use a valid IP address range? Are other devices using the addresses? If one or more devices are using IP addresses in this range, you can use the IP reservation feature to ensure the DHCP server does not use these addresses. See DHCP servers and relays on page 497 

4. Is there a gateway entry? If not, add a gateway entry to ensure that the server's clients have a default route. 

5. Is the system DNS setting being used? A best practice is to avoid confusion by using the system DNS whenever possible. However, you can specify up to three custom DNS servers, and you should use all three entries for redundancy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/8629826767e6747c62d314dbe0ad08295f7ea48de52441b48b912b7aa937bf90.jpg)


There are some situations, such as a new wireless interface, or during the initial FortiGate configuration, where interfaces override the system DNS entries. When this happens, it often shows up as intermittent Internet connectivity. To fix the problem, go to Network > DNS, and enable Use FortiGuard Servers. 

# Checking CPU and memory resources

Check the CPU and memory resources when the FortiGate is not working, the network is slow, or there is a reduced firewall session setup rate. All processes share the system resources in FortiOS, including CPU and memory. 

# To view system resources in the GUI:

Go to Dashboard $>$ Status. 

The resource information is located in the CPU and Memory widgets. For information, see Dashboards and Monitors on page 127. 

# To view system resources in the CLI:

get system performance status 

# Sample output:

```txt
# get system performance status  
CPU states: 0% user 0% system 0% nice 100% idle 0% iowait 0% IRQ 0% softirq  
CPU0 states: 0% user 0% system 0% nice 100% idle 0% iowait 0% IRQ 0% softirq  
CPU1 states: 0% user 0% system 0% nice 100% idle 0% iowait 0% IRQ 0% softirq  
CPU2 states: 0% user 0% system 0% nice 100% idle 0% iowait 0% IRQ 0% softirq  
CPU3 states: 0% user 0% system 0% nice 100% idle 0% iowait 0% IRQ 0% softirq  
Memory: 4050332k total, 527148k used (13%), 3381312k free (83%), 141872k freeable (3%)  
Average network usage: 41 / 28 kbps in 1 minute, 54 / 44 kbps in 10 minutes, 42 / 34 kbps in 30 minutes 
```

Average sessions: 33 sessions in 1 minute, 48 sessions in 10 minutes, 38 sessions in 30 minutes Average session setup rate: 0 sessions per second in last 1 minute, 0 sessions per second in last 10 minutes, 0 sessions per second in last 30 minutes Virus caught: 0 total in 1 minute IPS attacks blocked: 0 total in 1 minute Uptime: 0 days, 22 hours, 59 minutes 

The first line of the output shows the CPU usage by category: 

CPU states: 0% user $6 \%$ system 0% nice $100 \%$ idle $6 \%$ iowait 0% irq 0% softirq 

The second section of the output shows the memory usage: 

Memory: 4050332k total, 527148k used (13%), 3381312k free (83%), 141872k freeable (3%) 

Memory usage should not exceed $90 \%$ . Using too much memory prevents some processes from functioning properly. For example, if the system is running low on memory, antivirus scanning enters into failopen mode where it drops connections or bypasses the antivirus system. 

Other lines of output, such as average network usage, average session setup rate, viruses caught, and IPS attacks blocked, help determine why system resource usage is high. 

For example: 

l A high average network usage may indicate high traffic processing on the FortiGate, 

l A very low or zero, average session setup rate may indicate the proxy is overloaded and unable to do its job. 

# Troubleshooting CPU and network resources

# FortiGate has stopped working

If the FortiGate has stopped working, the first line of the output will look similar to this: 

CPU states: $6 \%$ user $6 \%$ system $6 \%$ nice 100% idle 

# Network is slow

If your network is running slow, the first line of the output will look similar to this: 

CPU states: $1 \%$ user $98 \%$ system $6 \%$ nice $1 \%$ idle 

This example shows that all of the CPU is being used by system processes, and the FortiGate is overloaded. When overloading occurs, it is possible a process such as scanunitid is using all the resources to scan traffic. In this case you need to reduce the amount of traffic being scanned by blocking unwanted protocols, configuring more security policies to limit scanning to certain protocols, or similar actions. 

It is also possible a hacker has accessed your network and is overloading it with malicious activity, such as running a spam server or using zombie PCs to attack other networks on the Internet. 

You can use the following command to investigate the problem with the CPU: 

get system performance top 

This command shows all of the top processes that are running on the FortiGate and their CPU usage. The process names are on the left. If a process is using most of the CPU cycles, investigate it to determine whether the activity is normal. 

# Reduced firewall session setup rate

A reduced firewall session setup rate can be caused by a lack of system resources on the FortiGate, or reaching the session count limit for a VDOM. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/481d6f55047e41cb111dec03a58ec85dee5bff711db0f7151534a74623ca5d20.jpg)


As a best practice, administrators should record the session setup rate during normal operation to establish a baseline to help define a problem when your are troubleshooting. 

The session setup rate appears in the average sessions section of the output. 

A reduced firewall session setup rate will look similar to this: 

Average sessions: 80 sessions in 1 minute, 30 sessions in 10 minutes, 42 sessions in 30 minutes 

Average session setup rate: 3 sessions per second in last 1 minute, 0 sessions per second in last 10 minutes, 0 sessions per second in last 30 minutes 

In the example above, there were 80 sessions in 1 minute, or an average of 3 sessions per second. 

The values for 10 minutes and 30 minutes allow you to take a longer average for a more reliable value if your FortiGate is working at maximum capacity. The smallest FortiGate can have 1,000 sessions established per second across the unit. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/b0a0a38c0615296912c018a9cf6467c02e3135bea565b2f32943ef44e807f83e.jpg)


The session setup rate is a global command. If you have multiple VDOMs configured with many sessions in each VDOM, the session setup rate per VDOM will be slower than if there are no VDOMs configured. 

# High memory usage

As with any system, a FortiGate has limited hardware resources, such as memory, and all processes running on the FortiGate share the memory. Each process uses more or less memory, depending on its workload. For example, a process usually uses more memory in high traffic situations. If some processes use all of the available memory, other processes will not be able to run. 

When high memory usage occurs, the services may freeze up, connections may be lost, or new connections may be refused. 

If you see high memory usage in the Memory widget, the FotiGate may be handling high traffic volumes. Alternatively, the FortiGate may have problems with connection pool limits that are affecting a single proxy. If the FortiGate receives large volumes of traffic on a specific proxy, the unit may exceed the connection pool limit. If the number of free connections within a proxy connection pool reaches zero, issues may occur. 

# To view current memory usage information in the CLI:

diagnose hardware sysinfo memory 

# Sample output:

<table><tr><td colspan="4">total: used: free: shared: buffers: cached: shm:</td></tr><tr><td>Mem: 2074185728</td><td>756936704</td><td>1317249024</td><td>0 20701184 194555904 161046528</td></tr><tr><td>Swap:</td><td>0</td><td>0</td><td>0</td></tr><tr><td>MemTotal:</td><td>2025572 kB</td><td></td><td></td></tr><tr><td>MemFree:</td><td>1286376 kB</td><td></td><td></td></tr><tr><td>MemShared:</td><td>0 kB</td><td></td><td></td></tr><tr><td>Buffers:</td><td>20216 kB</td><td></td><td></td></tr><tr><td>Cached:</td><td>189996 kB</td><td></td><td></td></tr><tr><td>SwapCached:</td><td>0 kB</td><td></td><td></td></tr><tr><td>Active:</td><td>56644 kB</td><td></td><td></td></tr><tr><td>Inactive:</td><td>153648 kB</td><td></td><td></td></tr><tr><td>HighTotal:</td><td>0 kB</td><td></td><td></td></tr><tr><td>HighFree:</td><td>0 kB</td><td></td><td></td></tr><tr><td>LowTotal:</td><td>2025572 kB</td><td></td><td></td></tr><tr><td>LowFree:</td><td>1286376 kB</td><td></td><td></td></tr><tr><td>SwapTotal:</td><td>0 kB</td><td></td><td></td></tr><tr><td>SwapFree:</td><td>0 kB</td><td></td><td></td></tr></table>

# Troubleshooting high CPU usage

Connection-related problems may occur when FortiGate's CPU resources are over extended. This occurs when you deploy too many FortiOS features at the same time. 

# Examples of CPU intensive features:

l VPN high-level encryption 

l Intensive scanning of all traffic 

l Logging all traffic and packets 

l Dashboard widgets that frequently perform data updates 

For information on customizing the CPU use threshold, see Execute a CLI script based on memory and CPU thresholds on page 4237. 

# Determining the current level of CPU usage

You can view CPU usage levels in the GUI or CLI. For precise usage values for both overall usage and specific processes, use the CLI. 

# To view CPU usage in the GUI:

Go to Dashboard $>$ Status. Real-time CPU usage information is located in the CPU widget. 

# To view CPU usage in the CLI:

l Show top processes information: 

diagnose sys top 

l Show top threads information: 

diagnose sys top-all 

# Sample output:

```txt
Run Time: 86 days, 0 hours and 10 minutes  
0U, ON, OS, 100I, 0WA, 0HI, 0SI, 0ST; 3040T, 2437F  
bcm.user 93 S < 3.1 0.4  
httpsd 18922 S 1.5 0.5  
httpsd 19150 S 0.3 0.5  
newcli 20195 R 0.1 0.1  
cmdbsvr 115 S 0.0 0.8  
pyfcgid 20107 S 0.0 0.6  
forticron 146 S 0.0 0.5  
httpsd 139 S 0.0 0.5  
cw_acd 166 S 0.0 0.5  
miglogd 136 S 0.0 0.5  
pyfcgid 20110 S 0.0 0.4  
pyfcgid 20111 S 0.0 0.4  
pyfcgid 20109 S 0.0 0.4  
httpsd 20192 S 0.0 0.4  
miglogd 174 S 0.0 0.4  
miglogd 175 S 0.0 0.4  
fgfld 165 S 0.0 0.3  
newcli 20191 S 0.0 0.3  
initXXXXXXXXX 1 S 0.0 0.3  
httpsd 184 s 0.0 0.3 
```

The following table explains the codes in the second line of the output: 

<table><tr><td>Code</td><td>Description</td></tr><tr><td>U</td><td>Percentage of user space applications that are currently using the CPU</td></tr><tr><td>N</td><td>Percentage of time that the CPU spent on low priority processes since the last shutdown</td></tr><tr><td>S</td><td>Percentage of system processes (or kernel processes) that are using the CPU</td></tr><tr><td>I</td><td>Percentage of idle CPU resources</td></tr><tr><td>WA</td><td>Percentage of time that the CPU spent waiting on IO peripherals since the last shutdown</td></tr><tr><td>HI</td><td>Percentage of time that the CPU spent handling hardware interrupt routines since the last shutdown</td></tr><tr><td>SI</td><td>Percentage of time that the CPU spent handling software interrupt routines since the last shutdown</td></tr><tr><td>ST</td><td>Steal time: Percentage of time a virtual CPU waits for the physical CPU when the hypervisor is servicing another virtual processor</td></tr><tr><td>T</td><td>Total FortiOS system memory in MB</td></tr><tr><td>F</td><td>Free memory in MB</td></tr></table>

Each additional line of the command output displays information specific to processes or threads that are running on the FortiGate unit. For example, the sixth line of the output is: newcli 20195 R 0.1 0.1 

The following table describes the data in the sixth line of the output: 

<table><tr><td>Item</td><td>Description</td></tr><tr><td>newcli</td><td>The process (or thread) name.Duplicate process or thread names indicate that separate instances of that process or thread are running.</td></tr><tr><td>20195</td><td>The process or thread ID, which can be any number.</td></tr><tr><td>R</td><td>Current state of the process or thread. The process or thread state can be: 
• R - running
• S - sleep
• Z - zombie
• D- disk sleep</td></tr><tr><td>0.1</td><td>The percentage of CPU capacity that the process or thread is using.CPU usage can range from 0.0 for a process or thread that is sleeping to higher values for a process or thread that&#x27;s taking a lot of CPU time.</td></tr><tr><td>0.1</td><td>The amount of memory that the process or thread is using.Memory usage can range from 0.1 to 5.5 and higher.</td></tr></table>

You can use the following single-key commands when running diagnose sys top or diagnose sys top-all: 

l q to quit and return to the normal CLI prompt. 

l p to sort the processes by the amount of CPU that the processes are using. 

l m to sort the processes by the amount of memory that the processes are using. 

The output only displays the top processes or threads that are running. For example, if 20 are listed, they are the top 20 currently running, sorted by either CPU or memory usage. You can configure the number of processes or threads displayed, using the following CLI commands: 

```txt
diagnose sys top <integerSeconds> <integer_maximumlines> 
```

```txt
diagnose sys top-all <integerSeconds> <integer_maximumlines> 
```

Where: 

l <integer_seconds> is the delay in seconds (default is 5) 

l <integer_maximum_lines> is the maximum number of lines (or processes) to list (default is 20) 

# Determining which features are using the most CPU resources

You can use the CLI to view the top few processes that are currently running and using the most CPU resources. 

To view processes using the most CPU resources: 

get system performance top 

The entries at the top are using the most CPU resources. The second column from the right shows CPU usage by percentage. Note which processes are using the most resources and try to reduce their CPU load. 

Processes you will see include: 

l ipsengine: the IPS engine that scans traffic for intrusions 

l scanunitd: antivirus scanner 

l httpsd: secure HTTP 

l iked: internet key exchange (IKE) in use with IPsec VPN tunnels 

l newcli: active whenever you're accessing the CLI 

l sshd: there are active secure socket connections 

l cmdbsrv: the command database server application 

Go to the features that are at the top of the list and look for evidence of CPU overuse. Generally, the monitor for a feature is a good place to start. 

# Checking for unnecessary CPU “wasters”

These are some best practices that will reduce your CPU usage, even if the FortiGate is not experiencing high CPU usage. Note that if the following information instructs you to turn off a feature that you require, disregard that part of the instructions. 

l Use hardware acceleration wherever possible to offload tasks from the CPU. Offloading tasks, such as encryption, frees up the CPU for other tasks. 

l Schedule antivirus, IPS, and firmware updates during off-peak hours. These updates do not usually consume CPU resources but they can disrupt normal operation. 

l Check the log levels and which events are being logged. This is the severity of the messages that are recorded. Consider going up one level to reduce the amount of logging. Also, if there are events you do not need to monitor, remove them from the list. 

l Log to FortiCloud instead of logging to memory or disk. Logging to memory quickly uses up resources and logging to local disk impacts overall performance and reduces the lifetime of the unit. Fortinet recommends logging to FortiCloud to avoid using too much CPU. 

l If the disk is almost full, transfer the logs or data off the disk to free up space. When a disk is almost full it consumes a lot of resources to find free space and organize the files. 

l If packet logging is enabled on the FortiGate, consider disabling it. When packet logging is enabled, it records every packet that comes through that policy. 

l Halt all sniffers and traces. 

l Ensure the FortiGate isn't scanning traffic twice. Traffic does not need to be rescanned if it enters the FortiGate on one interface, goes out another, and then comes back in again. Doing so is a waste of resources. However, ensure that traffic truly is being scanned once. 

l Reduce the session timers to close unused sessions faster. Enter the following CLI commands, which reduce the default values. Note that, by default, the system adds 10 seconds to tcp-timewait. 

```txt
config system global set tcp-halfclose-timer 30 set tcp-halfopen-timer 30 set tcp-timewait-timer 0 
```

```txt
set udp-idle-timer 60 end 
```

l Go to System $>$ Feature Visibility, and enable only features that you need. 

# SNMP monitoring

When CPU usage is under control, use SNMP to monitor CPU usage. Alternatively, use logging to record CPU and memory usage every 5 minutes. 

Once the system is back to normal, you should set up a warning system that sends alerts when CPU resources are used excessively. A common method to do this is using SNMP. SNMP monitors many values in FortiOS and allows you to set high water marks that generate events. You can run an application on your computer to watch for and record these events. 

# To enable SNMP:

1. Go to System $>$ SNMP. 

2. Configure an SNMP community. 

See SNMP on page 3786. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/285968ece4c53581f96347a0c6928af98ccea71e7e730845e1d5f6c0ba11645e.jpg)


You can use the System Resources widget to record CPU usage if SNMP is too complicated. However, the widget only records problems as they happen and will not send you alerts for problems. 

# Checking the modem status

You can use the CLI to troubleshoot a modem that is not working properly, or troubleshoot a FortiGate that does not detect the modem. 

# To diagnose modem issues in the CLI:

```typescript
diagnose sys modem {cmd | com | detect | history | external-modem | query| reset} 
```

You should always run the following command after you connect a USB modem to FortiGate: 

```txt
diagnose sys modem detect 
```

Use the following command to view the modem's configuration, vendor and custom product identification number: 

```txt
get system modem 
```

Use the following commands to resolve connectivity issues: 

l diagnose debug enable: Activates the debug on the console 

l diagnose debug application modemd: Dumps communication between the modem and the unit. 

l diagnose debug application ppp: Dumps the PPP negotiating messages. 

l execute modem dial: Displays modem debug output. 

The modem diagnose output should not contain errors when initializing. You should also verify the number used to dial into your ISP. 

# Running ping and traceroute

Ping and traceroute are useful tools in network troubleshooting. Alone, either tool can determine network connectivity between two points. However, ping can be used to generate simple network traffic that you can view using diagnose commands in FortiGate. This combination can be very powerful when you are trying to locate network problems. 

Ping and traceroute can also tell you if your computer or network device has access to a domain name server (DNS). Both tools can use IP addresses or device domain names to determine why particular services, such as email or web browsing, may not work properly. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/f0d7062043f8c50e0bc1270b597adf3174d4704eb864ac46f4640c5010602f90.jpg)


If ping does not work, it may be disabled on at least one of the interface settings and security policies for that interface. 

Both ping and traceroute require particular ports to be open on firewalls to function. Since you typically use these tools to troubleshoot, you can allow them in the security policies and on interfaces only when you need them. Otherwise, keep the ports disabled for added security. 

# Ping

The ping command sends a very small packet to a destination, and waits for a response. The response has a timer that expires when the destination is unreachable. 

Ping is part of layer 3 on the OSI Networking Model. Ping sends Internet Control Message Protocol (ICMP) “echo request” packets to the destination, and listens for “echo response” packets in reply. However, many public networks block ICMP packets because ping can be used in a denial of service (DoS) attack (such as Ping of Death or a smurf attack), or by an attacker to find active locations on the network. By default, FortiGate units have ping enabled while broadcast-forward is disabled on the external interface. 

# What ping can tell you

Beyond the basic connectivity information, ping can tell you the amount of packet loss (if any), how long it takes the packet to make the round trip, and the variation in that time from packet to packet. 

If packet loss is detected, you should investigate the following: 

l Possible ECMP, split horizon, or network loops. 

l Cabling, to ensure there are no loose connections. 

l Verify which security policy was used. To do this: Go to Policy & Objects $>$ Firewall Policy and view the packet count column. 

If there is total packet loss, you should investigate the following: 

1. Ensure cabling is correct, and all equipment between the two locations is accounted for. 

2. Ensure all IP addresses and routing information along the route is configured as expected. 

3. Ensure all firewalls, including FortiGate security policies allow PING to pass through. 

# FortiGate ping options

Use the following CLI to view all the FortiGate ping options: 

<table><tr><td colspan="2">execute ping-options ?</td></tr><tr><td>adaptive-ping</td><td>Adaptive ping &lt;enable|disable&gt;.</td></tr><tr><td>data-size</td><td>Integer value to specify datagram size in bytes.</td></tr><tr><td>df-bit</td><td>Set DF bit in IP header &lt;yes | no&gt;.</td></tr><tr><td>interface</td><td>Auto | &lt;outgoing interface&gt;.</td></tr><tr><td>interval</td><td>Integer value to specify seconds between two pings.</td></tr><tr><td>pattern</td><td>Hex format of pattern, e.g. 00ffaaabb.</td></tr><tr><td>repeat-count</td><td>Integer value to specify how many times to repeat PING.</td></tr><tr><td>reset</td><td>Reset settings.</td></tr><tr><td>source</td><td>Auto | &lt;source interface IP&gt;.</td></tr><tr><td>timeout</td><td>Integer value to specify timeout in seconds.</td></tr><tr><td>tos</td><td>IP type-of-service option.</td></tr><tr><td>ttl</td><td>Integer value to specify time-to-live.</td></tr><tr><td>use-sdwan</td><td>Use SD-WAN rules to get output interface &lt;yes | no&gt;.</td></tr><tr><td>validate-reply</td><td>Validate reply data &lt;yes | no&gt;.</td></tr><tr><td>view-settings</td><td>View the current settings for PING option.</td></tr><tr><td></td><td></td></tr><tr><td>adaptive-ping {enable | disable}</td><td>Enable or disable adaptive ping. FortiGate sends the next packet after the last response is received.</td></tr><tr><td>data-size &lt;integer&gt;</td><td>Specify the size of data in bytes. The size excludes ICMP header information. The data size allows you to control the ICMP datagram size to test the effects of different packet sizes on the connection. Enter an integer value from &lt;0&gt; to &lt;65507&gt;.</td></tr><tr><td>df-bit {yes | no}</td><td>Don't fragment bit. Prevent or allow the ICMP packet to fragment: 
• yes: Prevent the ICMP packet from being fragmented. 
• no: Allow the ICMP packet to be fragmented.</td></tr><tr><td>interface {auto | &lt;outgoing interface&gt;}</td><td>Specify the outgoing interface: 
• auto: Automatically select the interface based on the destination and routing table. 
• &lt;outgoing interface&gt;: Manually specify the interface to be used for ping. When source is specified, the IP address will be used as the ping source IP.</td></tr><tr><td>interval &lt;integer&gt;</td><td>Specify the time between pings in seconds. 
Enter an integer value from &lt;1&gt; to &lt;2147483647&gt;.</td></tr><tr><td>pattern &lt;string&gt;</td><td>Specify a pattern in hex format, for example, 00ffaaabb, to be used in the data section of the ICMP packet.</td></tr><tr><td>repeat-count &lt;integer&gt;</td><td>Specify how many times to repeat the ping attempt. 
Enter an integer value from &lt;1&gt; to &lt;2147483647&gt;.</td></tr><tr><td>reset</td><td>Reset ping options to default values.</td></tr><tr><td>source {auto | &lt;source 
interface IP&gt;}</td><td>Specify the source IP address to use for sending out ping: 
• auto: Selects the primary IP address of the source interface. 
• &lt;source interface ip&gt;: Specify a source IP address for the 
interface used.</td></tr><tr><td>timeout &lt;integer&gt;</td><td>Specify in seconds how long to wait until the ping times out. 
Enter an integer value from &lt;0&gt; to &lt;2147483647&gt;.</td></tr><tr><td>tos</td><td>Set the type of service (ToS) field in the packet header to indicate the 
desired quality of service: 
• default: Defaults to 0. 
• lowcost: Minimize the cost. 
• lowdelay: Minimize the delay. 
• reliability: Maximize reliability. 
• throughput: Maximize throughput.</td></tr><tr><td>ttl &lt;integer&gt;</td><td>Specify the time to live. Time to live is the number of hops the ping 
packet should be allowed to make before being discarded or returned. 
Enter an integer value from &lt;1&gt; to &lt;1255&gt;.</td></tr><tr><td>use-sdwan {yes | no}</td><td>Specify whether to use SD-WAN rules and policy routes. 
• yes: The ping follows SD-WAN rules and policy routes. Usually used 
with other options, such as source, to match a specific SD-WAN rule 
that is based on a specific source address. 
• no: Do not follow SD-WAN rules and policy routes.</td></tr><tr><td>validate-reply {yes | no}</td><td>Specify whether to validate reply data: 
• yes: Validate reply data. 
• no: Do not validate reply data.</td></tr><tr><td>view-settings</td><td>Display the current ping option settings.</td></tr></table>

# How to use ping

Ping syntax is the same for nearly every type of system on a network. 

# To ping from a FortiGate unit:

1. Go to Dashboad, and connect to the CLI through either telnet or the CLI widget. 

2. Enter execute ping 10.11.101.101 to send 5 ping packets to the destination IP address. 

To modify ping options, first apply your changes using the command execute ping-options <option> <setting>. 

# execute ping 10.11.101.101 

PING 10.11.101.101 (10.11.101.101): 56 data bytes 

64 bytes from 10.11.101.101: icmp_seq ${ } = 0$ ttl $^ { = 2 5 5 }$ time $= 0 . 3$ ms 

64 bytes from 10.11.101.101: icmp_seq $^ { = 1 }$ ttl $. = 2 5 5$ time $= 0 . 2$ ms 

64 bytes from 10.11.101.101: icmp_seq $^ { = 2 }$ tt $\mathtt { L } = 2 5 5$ time $= 0 . 2$ ms 

64 bytes from 10.11.101.101: icmp_seq $^ { = 3 }$ ttl $_ { . = 2 5 5 }$ time $= 0 . 2$ ms 

64 bytes from 10.11.101.101: icmp_seq $^ { = 4 }$ tt $\mathtt { . 2 5 5 }$ time $= 0 . 2$ ms 

--- 10.11.101.101 ping statistics ---  
5 packets transmitted, 5 packets received, $0\%$ packet loss  
round-trip min/avg/max = 0.2/0.2/0.3 ms 

3. Enter the domain name to test name resolution. 

```txt
execute ping google.com  
PING google.com (142.250.179.78): 56 data bytes 
```

# To ping from a Microsoft Windows PC:

1. Open a command window. 

2. Enter ping 10.11.101.100 to ping the default internal interface of the FortiGate with four packets. Other options include: 

l -t to send packets until you press Ctrl+C 

l -a to resolve addresses to domain names where possible 

l -n X to send X ping packets and stop 

C:\>ping 10.11.101.101 

```txt
Pinging 10.11.101.101 with 32 bytes of data: Reply from 10.11.101.101: bytes=32 time=10ms TTL=255 Reply from 10.11.101.101: bytes=32 time<1ms TTL=255 Reply from 10.11.101.101: bytes=32 time=1ms TTL=255 Reply from 10.11.101.101: bytes=32 time=1ms TTL=255 
```

```txt
Ping statistics for 10.11.101.101:  
Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),  
Approximate round trip times in milli-seconds:  
Minimum = 0ms, Maximum = 10ms, Average = 3ms 
```

# To ping from a Linux PC:

1. Go to a shell prompt. 

2. Enter “ping 10.11.101.101”. 

# Traceroute

Where ping will only tell you if it reached its destination and returned successfully, traceroute shows each step of the journey to its destination and how long each step takes. If ping finds an outage between two points, you can use traceroute to locate exactly where the problem is. 

Traceroute works by sending ICMP packets to test each hop along the route. It sends three packets, and then increases the time to live (TTL) setting by one each time. This effectively allows the packets to go one hop farther along the route. This is why most traceroute commands display their maximum hop count before they start tracing the route, which is the maximum number of steps it takes before it declares the destination unreachable. Also, the TTL setting may result in steps along the route timing out due to slow responses. There are many possible reasons for this to occur. 

By default, traceroute uses UDP datagrams with destination ports numbered from 33434 to 33534. The traceroute utility may also offer the option to select use of ICMP echo request (type 8) instead, which the 

Windows tracert utility uses. If you must, allow both protocols inbound through the FortiGate security policies (UDP with ports from 33434 to 33534 and ICMP type 8). 

# To track traceroute packets in the GUI:

Go to Policy & Objects $>$ Firewall Policy and view the packet count column. 

This allows you to verify the connection and confirm which security policy the traceroute packets are using. 

# What traceroute can tell you

Both ping and traceroute verify connectivity between two points. However, only traceroute shows you each step in the connection path. Also, ping and traceroute use different protocols and ports, so one may succeed where the other fails. 

You can verify your DNS connection using traceroute. If you enter an FQDN instead of an IP address for the traceroute, DNS tries to resolve that domain name. If the name isn't resolved, you have DNS issues. 

# Using traceroute

The traceroute command varies slightly between operating systems. In Microsoft Windows, the command name is shortened to “tracert”. Also, your output lists different domain names and IP addresses along your route. 

# To use traceroute on a Microsoft Windows PC:

1. Open a command window. 

2. Enter tracert fortinet.com to trace the route from the PC to the Fortinet web site. 

C:\>tracert fortinet.com   
Tracing route to fortinet.com [208.70.202.225]   
over a maximum of 30 hops:   
1 $<  1$ ms $<  1$ ms $<  1$ ms 172.20.120.2   
266ms24ms31ms209-87-254-xxx.storm.ca[209.87.254.221]   
352ms22ms18mscore-2-g0-0-1104.storm.ca[209.87.239.129]   
443ms36ms27mscore-3-g0-0-1185.storm.ca[209.87.239.222]   
546ms21ms16mste3-x.1156.mpd01.cogentco.com[38.104.158.69]   
625ms45ms53mste8-7.mpd01.cogentco.com[154.54.27.249]   
789ms70ms36mste3-x.mpd01.cogentco.com[154.54.6.206]   
855ms77ms58mssl-st30-chi-.sprintlink.net[144.232.9.69]   
953ms58ms46mssl-0-3-3-x.sprintlink.net[144.232.19.181]   
1082ms90ms75mssl-x-12-0-1.sprintlink.net[144.232.20.61]   
11122ms123ms132mssl-0-x-0-3.sprintlink.net[144.232.18.150]   
12129ms119ms139msl44.232.20.7   
13172ms164ms243mssl-321313-0.sprintlink.net[144.223.243.58]   
1499ms94ms93ms203.78.181.18   
15108ms102ms89ms203.78.176.2   
1698ms95ms97ms208.70.202.225 

The first column on the left is the hop count, which cannot exceed 30 hops. When that number is reached, the traceroute ends. 

The second, third, and fourth columns display how much time each of the three packets takes to reach this stage of the route. These values are in milliseconds and normally vary quite a bit. Typically a value of <1ms indicates a local connection. 

The fifth column (farthest to the right) shows the domain name of the device and its IP address, or possibly only the IP address. 

# To perform a traceroute on a Linux PC:

1. Go to a command line prompt. 

2. Enter “traceroute fortinet.com”. 

The Linux traceroute output is very similar to the Windows tracert output. 

# To trace a route from a FortiGate to a destination IP address in the CLI:

# execute traceroute www.fortinet.com 

traceroute to www.fortinet.com (66.171.121.34), 32 hops max, 84 byte packets 1 172.20.120.2 0.637 ms 0.653 ms 0.279 ms 2 209.87.254.221 <static-209-87-254-221.storm.ca> 2.448 ms 2.519 ms 2.458 ms 3 209.87.239.129 <core-2-g0-2.storm.ca> 2.917 ms 2.828 ms 9.324 ms 4 209.87.239.199 <core-3-bdi1739.storm.ca> 13.248 ms 12.401 ms 13.009 ms 5 216.66.41.113 <v502.core1.tor1.he.net> 17.181 ms 12.422 ms 12.268 ms 6 184.105.80.9 <100ge1-2.core1.nyc4.he.net> 21.355 ms 21.518 ms 21.597 ms 7 198.32.118.41 <ny-paix-gni.twgate.net> 83.297 ms 84.416 ms 83.782 ms 8 203.160.228.217 <217-228-160-203.TWGATE-IP.twgate.net> 82.579 ms 82.187 ms 82.066 ms 9 203.160.228.229 <229-228-160-203.TWGATE-IP.twgate.net> 82.055 ms 82.455 ms 81.808 ms 10 203.78.181.2 82.262 ms 81.572 ms 82.015 ms 11 203.78.186.70 83.283 ms 83.243 ms 83.293 ms 12 66.171.127.177 84.030 ms 84.229 ms 83.550 ms 13 66.171.121.34 <www.fortinet.com> 84.023 ms 83.903 ms 84.032 ms 14 66.171.121.34 <www.fortinet.com> 83.874 ms 84.084 ms 83.810 ms 

# Checking the logs

A log message records the traffic passing through FortiGate to your network and the action FortiGate takes when it scans the traffic. You should log as much information as possible when you first configure FortiOS. If FortiGate logs are too large, you can turn off or scale back the logging for features that are not in use. 

It is difficult to troubleshoot logs without a baseline. Before you can determine if the logs indicate a problem, you need to know what logs result from normal operation. 

# When troubleshooting with log files

l Compare current logs to a recorded baseline of normal operation. 

l If you need to, increase the level of logging (such as from Warning to Information) to obtain more information. 

When increasing logging levels, ensure that you configure email alerts and select both disk usage and log quota. This ensures that you will be notified if the increase in logging causes problems. 

# To configure the log settings in the GUI:

Go to Log & Report $>$ Log Settings. 

Determine the activities that generate the most log entries: 

l Check all logs to ensure important information is not overlooked. 

l Filter or order log entries based on different fields, such as level, service, or IP address, to look for patterns that may indicate a specific problem, such as frequent blocked connections on a specific port for all IP addresses. 

Logs can help identify and locate any problems, but they do not solve them. The purpose of logs is to speed up your problem solving and save you time and effort. 

For more information about logging and log reports, see Log and Report on page 4419. 

# Verifying routing table contents in NAT mode

Verify the contents of the routing table when a FortiGate has limited or no connectivity. 

The routing table stores the routes currently in use for both static and dynamic protocols. Storing a route in the routing table saves time and resources performing a lookup. To ensure the most recently used routes remain in the table, old routes are bumped to make room for new ones. You cannot perform this task when FortiGate is in transparent mode. 

If FortiGate is running in NAT mode, verify that all desired routes are in the routing table, including local subnets, default routes, specific static routes, and dynamic routing protocols. 

# To view the routing table in the CLI:

```txt
get router info routing-table all 
```

# Sample output:

```csv
FGT# get router info routing-table all   
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP O-OSPF,IA-OSPF inter area N1-OSPF NSSA external type 1,N2-OSPF NSSA external type 2 E1-OSPF external type 1,E2-OSPF external type 2 i-IS-IS,L1-IS-IS level-1,L2-IS-IS level-2,ia-IS-IS inter area \* - candidate default   
S\* 0.0.0.0/0 [10/0] via 172.20.120.2, wan1   
C 10.31.101.0/24 is directly connected, internal   
C 172.20.120.0/24 is directly connected, wan1 
```

# Verifying the correct route is being used

Run a trace route from a machine in the local area network (LAN) to ensure traffic is flowing as expected through the correct route when there is more than one default route. 

In the following example output: 

l The first hop contains the IP address 10.10.1.99, which is the internal interface of the FortiGate. 

l The second hop contains the IP address 172.20.120.2, to which the wan1 interface of the FortiGate is connected. 

This means the route through the wan1 interface is being used for this traffic. 

```txt
C:\>tracert www.fortinet.com  
Tracing route to www.fortinet.com [66.171.121.34]  
over a maximum of 30 hops:  
1 <1 ms <1 ms <1 ms 10.10.1.99  
2 1 ms <1 ms <1 ms 172.20.120.2  
3 3 ms 3 ms 3 ms static-209-87-254-221.storm.ca [209.87.254.221]  
4 3 ms 3 ms 3 ms core-2-g0-2.storm.ca [209.87.239.129]  
5 13 ms 13 ms 13 ms core-3-bdi1739.storm.ca [209.87.239.199]  
6 12 ms 19 ms 11 ms v502.core1.tor1.he.net [216.66.41.113]  
7 22 ms 22 ms 21 ms 100ge1-2.core1.nyc4.he.net [184.105.80.9]  
8 84 ms 84 ms 84 ms ny-paix-gni.twgate.net [198.32.118.41]  
9 82 ms 84 ms 82 ms 217-228-160-203.TWGATE-IP.twgate.net [203.160.228.217]  
10 82 ms 81 ms 82 ms 229-228-160-203.TWGATE-IP.twgate.net [203.160.228.229]  
11 82 ms 82 ms 82 ms 203.78.181.2  
12 84 ms 83 ms 83 ms 203.78.186.70  
13 84 ms * 85 ms 66.171.127.177  
14 84 ms 84 ms 84 ms fortinet.com [66.171.121.34]  
15 84 ms 84 ms 83 ms fortinet.com [66.171.121.34] 
```

You can also see the route taken for each session by debugging the packet flow in the CLI. For more information, see Debugging the packet flow on page 4629. 

# Verifying the correct firewall policy is being used

If you have more than one firewall policy, you can check which policy is being used in the Policy & Objects module in the GUI. 

# To verify the firewall policy in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Look in the Count column to see which policy is being used. The count must show traffic increasing. 

Debugging the packet flow in the CLI shows the policy ID that's allowing the traffic. For information, see Debugging the packet flow on page 4629. 

# Checking the bridging information in transparent mode

Checking the bridging information is useful when you are experiencing connectivity problems. When FortiGate is set to transparent mode, it acts like a bridge and sends all incoming traffic out on the other interfaces. Each bridge is a link between interfaces. 

When traffic is flowing between the interfaces, you can see the bridges listed in the CLI. If no bridges are listed, this is the likely cause of the connectivity issue. When investigating bridging information, check for the MAC address of the interface or device in question. 

# How to check the bridging information

To view the list of bridge instances in the CLI: 

diagnose netlink brctl list 

# Sample output:

```txt
diagnose netlink brctl1 list   
list bridge information   
1.root.b fdb: size=256 used=6 num=7 depth=2 simple=no Total 1 bridges 
```

# How to display forwarding domain information

You can use forwarding domains, or collision domains, in routing to limit where packets are forwarded on the network. Layer 2 broadcasts are limited to the same group. By default, all interfaces are in group 0. For example, if the FortiGate has 12 interfaces, only two may be in the same forwarding domain, which limits packets that are broadcast to those two interfaces. This reduces traffic on the rest of the network. 

Collision domains prevent the forwarding of ARP packets to all VLANs on an interface. Without collision domains, duplicate MAC addresses on VLANs may cause ARP packets to be duplicated. Duplicate ARP packets can cause some switches to reset. It's important to know what interfaces are part of which forwarding domains because this determines which interfaces can communicate with each other. 

# To manually configure forwarding domains in transparent mode in the CLI:

```txt
config system interface edit <interface_name> set forward-domain <integer> next end 
```

# To display the forward domains information in the CLI:

diagnose netlink brctl domain <name> <id> 

Where <name> is the name of the forwarding domain to display and <id> is the domain ID. 

# Sample output:

```txt
diagnose netlink brctl domain ione 101 show bridge root.b ione forward domain. 
```

```txt
id=101 dev=trunk_1 6 
```

To list the existing bridge MAC table in the CLI: 

```txt
diagnose netlink brctl name host <name> 
```

Sample output: 

```txt
show bridge control interface root.b host.  
fdb: size=256, used=6, num=7, depth=2, simple=no  
Bridge root.b host table 
```

<table><tr><td>port no</td><td>device</td><td>devname</td><td>mac addr</td><td>ttl</td><td>attributes</td></tr><tr><td>2</td><td>7</td><td>wan2</td><td>02:09:0f:78:69:00</td><td>0</td><td>Local Static</td></tr><tr><td>5</td><td>6</td><td>vlan_1</td><td>02:09:0f:78:69:01</td><td>0</td><td>Local Static</td></tr><tr><td>3</td><td>8</td><td>dmz</td><td>02:09:0f:78:69:01</td><td>0</td><td>Local Static</td></tr><tr><td>4</td><td>9</td><td>internal</td><td>02:09:0f:78:69:02</td><td>0</td><td>Local Static</td></tr><tr><td>3</td><td>8</td><td>dmz</td><td>00:80:c8:39:87:5a</td><td>194</td><td></td></tr><tr><td>4</td><td>9</td><td>internal</td><td>02:09:0f:78:67:68</td><td>8</td><td></td></tr><tr><td>1</td><td>3</td><td>wan1</td><td>00:09:0f:78:69:fe</td><td>0</td><td>Local Static</td></tr></table>

To list the existing bridge port list in the CLI: 

```txt
diagnose netlink brctl name port <name> 
```

Sample output: 

```fortran
show bridge root.b data port.  
trunk_1 peer_dev=0  
internal peer_dev=0  
dmz peer_dev=0  
wan2 peer_dev=0  
wan1 peer_dev=0 
```

# Checking wireless information

Check wireless connections, stations, and interfaces when the problem is not caused by a physical interface. 

# Troubleshooting station connection issues

To check if a station entry is created on access control in the CLI: 

```txt
FG600B3909600253 # diagnose wireless-controller wlac -d sta  
*vf=0 wtp=70 rId=2 wlan=open ip=0.0.0.0 mac=00:09:0f:db:c4:03 rssi=0 idle=148 bw=0 use=2  
    vf=0 wtp=70 rId=2 wlan=open ip=172.30.32.122 mac=00:25:9c:e0:47:88 rssi=-40 idle=0 bw=9 use=2 
```

# Enabling diagnostics for a specific station

This example uses the station MAC address to find where it is failing: 

```txt
FG600B3909600253 # diagnose wireless-controller wlac sta_filter 00:25:9c:e0:47:88 1  
Set filter sta 00:25:9c:e0:47:88 level 1  
FG600B3909600253 # 71419.245 <ih> IEEE 802.11 mgmt::disassoc <= 00:25:9c:e0:47:88 vap open rId 1  
wId 0 00:09:0f:db:c4:03  
71419.246 <dc> STA del 00:25:9c:e0:47:88 vap open rId 1 wId 0  
71419.246 <cc> STA_CFG_REQ(34) sta 00:25:9c:e0:47:88 del => ws (0-192.168.35.1:5246) rId 1 wId 0  
71419.246 <cc> STA del 00:25:9c:e0:47:88 vap open ws (0-192.168.35.1:5246) rId 1 wId 0  
00:09:0f:db:c4:03 sec open reason I2C_sta_DEL  
71419.247 <cc> STA_CFG_RESP(34) 00:25:9c:e0:47:88 <= ws (0-192.168.35.1:5246) rc 0 (Success). 
```

# Performing a sniffer trace or packet capture

When you troubleshoot networks and routing in particular, it helps to look inside the headers of packets to determine if they are traveling the route that you expect them to take. Packet sniffing is also known as network tap, packet capture, or logic analyzing. 

System event logs are generated when a packet capture is started or stopped in the GUI, and when a sniffer operation is started or stopped in the CLI. 

For more information on controlling GUI packet captures in the CLI, see Using the packet capture tool on page 942. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/b6a6012bb407398523a47de9db5a0e23a7a6fccd710313b04d1066442cabdb5d.jpg)


For FortiGates with NP2, NP4, or NP6 interfaces that are offloading traffic, disable offloading on these interfaces before you perform a trace or it will change the sniffer trace. 

# Sniffing packets

# To perform a sniffer trace in the CLI:

Before you start sniffing packets, you should prepare to capture the output to a file. A large amount of data may scroll by and you will not be able to see it without saving it first. One method is to use a terminal program like PuTTY to connect to the FortiGate CLI. Once the packet sniffing count is reached, you can end the session and analyze the output in the file. 

The general form of the internal FortiOS packet sniffer command is: 

<table><tr><td colspan="2"># diagnose sniffer packet &lt;interface_name&gt; &lt;&#x27;filter&#x27;&gt; &lt;verbose&gt; &lt;count&gt; &lt;tsformat&gt;</td></tr><tr><td colspan="2">To stop the sniffer, type CTRL+C.</td></tr><tr><td>&lt;interface_name&gt;</td><td>The name of the interface to sniff, such as port1 or internal. This can also be any to sniff all interfaces.</td></tr><tr><td>&lt;&#x27;filter&#x27;&gt;</td><td>What to look for in the information the sniffer reads. none indicates no filtering, and all packets are displayed as the other arguments indicate. The filter must be inside single quotes (&#x27;).</td></tr><tr><td>&lt;verbose&gt;</td><td>The level of morbidity as one of:
· 1 - print header of packets
· 2 - print header and data from IP of packets
· 3 - print header and data from Ethernet of packets
· 4 - print header of packets with interface name
· 5 - print header and data from IP of packets with interface name
· 6 - print header and data from Ethernet of packets with interface name</td></tr><tr><td>&lt;count&gt;</td><td>The number of packets the sniffer reads before stopping. If you don&#x27;t put a number here, the sniffer will run until you stop it with &lt;CTRL+C&gt;.</td></tr><tr><td>&lt;tsformat&gt;</td><td>The timestamp format.
· a: absolute UTC time, yyyy-mm-dd hh:mm:ss.ms
· 1: absolute LOCAL time, yyyy-mm-dd hh:mm:ss.ms
· otherwise: relative to the start of sniffing, ss.ms</td></tr></table>

# Simple sniffing example:

# diagnose sniffer packet port1 none 1 3. 

This displays the next three packets on the port1 interface using no filtering, and verbose level 1. At this verbosity level, you can see the source IP and port, the destination IP and port, action (such as ack), and sequence numbers. 

In the output below, port 443 indicates these are HTTPS packets and that 172.20.120.17 is both sending and receiving traffic. 

```txt
Head_Office_620b # diagnose sniffer packet port1 none 1 3  
interfaces=[port1]  
filters=[none]  
0.545306 172.20.120.17.52989 -> 172.20.120.141.443: psh 3177924955 ack 1854307757  
0.545963 172.20.120.141.443 -> 172.20.120.17.52989: psh 1854307757 ack 3177925808  
0.562409 172.20.120.17.52988 -> 172.20.120.141.443: psh 4225311614 ack 3314279933 
```

# Using packet capture in a firewall policy

FortiGate can capture packets matching a firewall policy. You can enable capture-packet in the firewall policy. 

To use packet capture, the FortiGate must have a disk and logging must be enabled in the firewall policy. 

For information about using the packet capture tool in the GUI, see Using the packet capture tool on page 942. 

# To enable packet capture in a policy in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Enter a name for the policy and configure the required settings. 

3. Enable Log Allowed Traffic and select Security Events or All Sessions. 

4. Enable Capture Packets. 

5. Click OK. 

# To enable packet capture in a policy in the CLI:

```html
config firewall policy edit <id> set action accept set logtraffic{all|utm} set capture-packet enable next end 
```

# To view the packet capture:

1. Go to Log & Report $>$ Forward Traffic and select the log that matches the firewall policy. 

2. Select Details $>$ Archived Data and click on the download button. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/133a919de39f001b05de193cad1abc2a04106dcbe772b52c9b194fef27d01dea.jpg)


3. Open the downloaded PCAP file in a packet analyzer tool, such as Wireshark. 

# Debugging the packet flow

Debug the packet flow when network traffic is not entering and leaving the FortiGate as expected. When debugging the packet flow in the CLI, each command configures a part of the debug action. The final command starts the debug. 

For information about using the debug flow tool in the GUI, see Using the debug flow tool on page 949. 

# To trace the packet flow in the CLI:

# diagnose debug flow trace start 

# To follow packet flow by setting a flow filter:

# diagnose debug flow {filter | filter6} <option> 

l Enter filter if your network uses IPv4. 

l Enter filter6 if your network uses IPv6. 

Replace <option> with one of the following variables: 

<table><tr><td>Variable</td><td>Description</td></tr><tr><td>addr</td><td>IPv4 or IPv6 address</td></tr><tr><td>clear</td><td>clear filter</td></tr><tr><td>daddr</td><td>destination IPv4 or IPv6 address</td></tr><tr><td>dport</td><td>destination port</td></tr><tr><td>negate</td><td>inverse IPv4 or IPv6 filter</td></tr><tr><td>port</td><td>port</td></tr><tr><td>proto</td><td>protocol number</td></tr><tr><td>saddr</td><td>source address</td></tr><tr><td>sport</td><td>source port</td></tr><tr><td>vd</td><td>index of virtual domain; -1 matches all</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/ee939b0e7bbacef24ae33f42df149947e5eee333984ac5a7abcae29968e8524b.jpg)


If FortiGate is connected to FortiAnalyzer or FortiCloud, the diagnose debug flow output will be recorded as event log messages and then sent to the devices. Do not run this command longer than necessary, as it generates a significant amount of data. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/50b80be4be56239f15810b07213eeb9bcb6a74742c716827e135dd90d35de9f8.jpg)


Flow monitoring does not work for traffic offloaded to NP6 or NP7 processors. To use the diagnose debug flow commands with sessions offloaded to NP6 or NP7 processors you can test the traffic flow using ICMP (ICMP traffic is not offloaded) or you can disable NP6 or NP7 offloading. 

You can use the following command to temporarily disable NP6 offloading of all traffic: 

diagnose npu {np6 | np6xlite | np6lite} fastpath disable 

You must disable NP7 offloading in the firewall policy that accepts the traffic that you are tracing, see Tracing packet flow on FortiGates with NP7 processors. 

You can also use the NP7 packet sniffer to sniff NP7 offloaded traffic without disabling NP7 offloading, see NP7 packet sniffer. 

# To start flow monitoring with a specific number of packets:

# diagnose debug flow trace start <N> 

# To stop flow tracing at any time:

# diagnose debug flow trace stop 

The following example shows the flow trace for a device with an IP address of 203.160.224.97: 

# diagnose debug enable 

# diagnose debug flow filter addr 203.160.224.97 

# diagnose debug flow show function-name enable 

# diagnose debug flow trace start 100 

# Sample output: HTTP

To observe the debug flow trace, connect to the website at the following address: 

https://www.fortinet.com 

Comment: SYN packet received: 

$\therefore d = 2 0 0 8 5$ trace_ $\therefore d = 2 \theta 9$ func $\ l =$ resolve_ip_tuple_fast 

line $\scriptstyle = 2 7 6 0$ msg="vd-root received a packet(proto=6, 

192.168.3.221:1487->203.160.224.97:80) from port5." 

SYN sent and a new session is allocated: 

$\therefore d = 2 0 0 8 5$ trace_ $\therefore d = 2 \theta 9$ func $\ l =$ resolve_ip_tuple line=2799 

msg="allocate a new session-00000e90" 

Lookup for next-hop gateway address: 

$\therefore d = 2 0 0 8 5$ trace_ $\therefore d = 2 \theta 9$ func=vf_ip4_route_input line=1543 

msg="find a route: gw-192.168.11.254 via port6" 

Source NAT, lookup next available port: 

```txt
id=20085 trace_id=209 func=get_new_addr line=1219  
msg="find SNAT: IP-192.168.11.59, port-31925"  
direction" 
```

Matched security policy. Check to see which policy this session matches: 

```txt
id=20085 trace_id=209 func=fw_forward_handler line=317  
msg="Allowed by Policy-3: SNAT" 
```

Apply source NAT: 

```txt
id=20085 trace_id=209 func=fw_forward_handler line=317  
msg="Allowed by Policy-3: SNAT" 
```

SYN ACK received: 

```txt
id=20085 trace_id=210 func=resolve_ip_tuple_fast line=2700  
msg="vd-root received a packet.proto=6, 203.160.224.97:80->192.168.11.59:31925) from port6." 
```

Found existing session ID. Identified as the reply direction: 

```txt
id=20085 trace_id=210 func=resolve_ip_tuple_fast line=2727 msg="Find an existing session, id-00000e90, reply direction" 
```

Apply destination NAT to inverse source NAT action: 

```txt
id=20085 trace_id=210 func\_ip_session_run_tuple line=1516 msg="DNAT 192.168.11.59:31925->192.168.3.221:1487" 
```

Lookup for next-hop gateway address for reply traffic: 

```python
id=20085 trace_id=210 func=vf_ip4-route_input line=1543  
msg="find a route: gw-192.168.3.221 via port5" 
```

ACK received: 

```txt
id=20085 trace_id=211 func=resolve_ip_tuple_fast line=2700  
msg="vd-root received a packet.proto=6,  
192.168.3.221:1487->203.160.224.97:80) from port5." 
```

Match existing session in the original direction: 

```txt
id=20085 trace_id=211 func=resolve_ip_tuple_fast line=2727  
msg="Find an existing session, id-00000e90, original direction" 
```

Apply source NAT: 

```txt
id=20085 trace_id=211 func=__ip_session_run_tuple
line=1502 msg="SNAT 192.168.3.221->192.168.11.59:31925" 
```

Receive data from client: 

```python
id=20085 trace_id=212 func=resolve_ip_tuple_fast line=2700 msg="vd-root received a packet.proto=6, 192.168.3.221:1487->203.160.224.97:80) from port5." 
```

Match existing session in the original direction: 

```python
id=20085 trace_id=212 func=resolve_ip_tuple_fast line=2727 msg="Find an existing session, id-00000e90, original direction" 
```

Apply source NAT: 

```txt
id=20085 trace_id=212 func\_ip_session_run_tuple  
line=1502 msg="SNAT 192.168.3.221->192.168.11.59:31925" 
```

Receive data from server: 

```txt
id=20085 trace_id=213 func=resolve_ip_tuple_fast line=2700 msg="vd-root received a packet.proto=6, 203.160.224.97:80->192.168.11.59:31925) from port6." 
```

Match existing session in reply direction: 

```txt
id=20085 trace_id=213 func=resolve_ip_tuple_fast line=2727 msg="Find an existing session, id-00000e90, reply direction" 
```

Apply destination NAT to inverse source NAT action: 

```txt
id=20085 trace_id=213 func=__ip_session_run_tuple  
line=1516 msg="DNAT 192.168.11.59:31925-  
>192.168.3.221:1487" 
```

# Sample output: IPsec (policy-based)

```txt
id=20085 trace_id=1 msg="vd-root received a packet(prot=1, 10.72.55.240:1->10.71.55.10:8) from internal."  
id=20085 trace_id=1 msg="allocate a new session-00001cd3"  
id=20085 trace_id=1 msg="find a route: gw-66.236.56.230 via wan1"  
id=20085 trace_id=1 msg="Allowed by Policy-2: encrypt"  
id=20085 trace_id=1 msg="enter IPsec tunnel-RemotePhase1"  
id=20085 trace_id=1 msg="encrypted, and send to 15.215.225.22 with source 66.236.56.226"  
id=20085 trace_id=1 msg="send to 66.236.56.230 via intf-wan1"  
id=20085 trace_id=2 msg="vd-root received a packet (proto=1, 10.72.55.240:1-1071.55.10:8) from internal."  
id=20085 trace_id=2 msg="Find an existing session, id-00001cd3, original direction"  
id=20085 trace_id=2 msg="enter IPsec ="encrypted, and send to 15.215.225.22 with source 66.236.56.226" tunnel-RemotePhase1"  
id=20085 trace_id=2 msgid=20085 trace_id=2 msg="send to 66.236.56.230 via intf-wan1" 
```

# Testing a proxy operation

To monitor proxy operations in the CLI: 

```txt
diagnose test application <application> <option> 
```

To display a list of available application values: 

```txt
diagnose test application ? 
```

To display a list of available option values: 

```txt
diagnose test application <application> ? 
```

The <option> value will depend on the application value used in the command. 

For example, if the application is http, the CLI command that displays the <option> values is: 

```txt
diagnose test application http ? 
```

# Displaying detail Hardware NIC information

Monitoring the hardware NIC is important because interface errors indicate data link or physical layer issues which may impact the performance of the FortiGate. 

To monitor hardware network operations in the CLI: 

```txt
diagnose hardware deviceinfo nic <interface> 
```

or 

```txt
diagnose netlink interface list <interface> 
```

# Sample output:

The following is sample output when the <interface> is set to port1: 

```txt
diagnose netlink interface list port1 
```

```txt
if=port1 family=00 type=1 index=3 mtu=1500 link=0 master=0  
flags=up broadcast run multicast  
Qdisc=mq hw_addr=00:0c:29:fc:18:54 broadcast_addr=ff:ff:ff:ff:ff  
stat: rxp=61149 txp=81109 rxb=5839308 txb=52396373 rxe=0 txe=0 rxd=0 txd=0 mc=95 collision=0 @ time=1678486883  
re: rxl=0 rxo=0 rxc=0 rxf=0 rxfi=0 rxm=0 
```

```txt
te: txa=0 txc=0 txfi=0 txh=0 txw=0 misc rxc=0 txc=0 
```

# Field descriptions

The diagnose hardware deviceinfo nic and diagnose netlink interface list commands display lists of error names and values that are related to hardware. 

The following table describes possible hardware errors: 

<table><tr><td>Field</td><td>Description</td></tr><tr><td>Rx packets (rxp)</td><td>Number of received packets.</td></tr><tr><td>Tx packets (txp)</td><td>Number of transmitted packets.</td></tr><tr><td>Rx bytes (rxb)</td><td>Number of received bytes.</td></tr><tr><td>Tx bytes (txb)</td><td>Number of transmitted bytes.</td></tr><tr><td>RxErrors (rxe) = rxerror count</td><td>Bad frame was marked as error by PHY.</td></tr><tr><td>TxErrors (txe) = TxAbortedErrors</td><td>ECOL (Excessive Collisions Count); only valid in half-duplex mode.</td></tr><tr><td>RxCRCErrors +RxLengthErrors -RxAlignErrors</td><td>This error is only valid in 10/100M mode.</td></tr><tr><td>RxDropped (rxd) orRxNoBuffer_Count</td><td>Running out of buffer space.</td></tr><tr><td>TxDropped (txd)</td><td>Number of dropped packet.</td></tr><tr><td>Multicast (mc)</td><td>Number of multicast packets received.</td></tr><tr><td>Collisions</td><td>Total number of collisions experienced by the transmitter; valid in half-duplex mode.</td></tr><tr><td>RxLengthErrors (rxl)</td><td>Number of packets dropped due to invalid length.</td></tr><tr><td>RxOverErrors (rxo)</td><td>Receive FIFO overflow event counter.</td></tr><tr><td>RxCRCErrors (rxc)</td><td>Number of received packets with Frame CRC error.</td></tr><tr><td>RxFrameErrors (rxf)</td><td>Same as Rx_AlignErrors. This error is only valid in 10/100M mode.</td></tr><tr><td>RxFIFOErrors (rxfi)</td><td>Same as Rx_MissedErrors - a missed packet count</td></tr><tr><td>Rx_MissedErrors (rxm)</td><td>Equals Rx_FIFOErrors + CEXTERR (Carrier Extension Error Count). Only valid in 1000M mode, which is marked by PHY.</td></tr><tr><td>Tx_AbortedErrors (txa)</td><td>See TxErrors.</td></tr><tr><td>Tx_CarrierErrors (txc)</td><td>The PHY should assert the internal carrier sense signal during every transmission. Failure to do so may indicate that the link has failed or the PHY has an incorrect link configuration. This register only increments if transmits are enabled. This register isn't valid in internal SerDes 1 mode (TBI mode for the 82544GC/El) and is valid only when the Ethernet controller is operating at full duplex.</td></tr><tr><td>Tx_FIFOErrors (txfi)</td><td>Number of Frame transmission error due to underflow.</td></tr><tr><td>Tx_Heartbeat Errors (txh)</td><td>Number of heartbeat error.</td></tr><tr><td>Tx Window Errors (txw)</td><td>Late Collisions (LATECOL) CountLate collisions are collisions that occur after 64-byte time into the transmission of the packet while working in 10 to 100 Mb/s data rate and 512-byte time into the transmission of the packet while working in the 1,000 Mb/s data rate. This register only increments if transmits are enabled and the device is in half-duplex mode.</td></tr><tr><td>Rx compressed (misc rxc)</td><td>Number of received compressed packets.</td></tr><tr><td>Tx compressed (misc txc)</td><td>Number of transmitted compressed packets.</td></tr><tr><td>Tx_Single_Collision_Frames</td><td>Counts the number of times that a successfully transmitted packet encountered a single collision.The value increments only if transmits are enabled and the Ethernet controller is in half-duplex mode.</td></tr><tr><td>Tx_Multiple_Collision_Frames</td><td>A Multiple Collision Count which indicates the number of times that a transmit encountered more than one collision, but less than 16. The value increments only if transmits are enabled and the Ethernet controller is in half-duplex mode.</td></tr><tr><td>Tx_Deferred</td><td>Counts defer events.A deferred event occurs when the transmitter cannot immediately send a packet due to:· The medium being busy because another device is transmitting.· The IPG timer has not expired.· Half-duplex deferral events are occurring.· XOFF frames are being received .· The link is not up.This register only increments if transmits are enabled. This counter does not increment for streaming transmits that are deferred due to TX IPG.</td></tr><tr><td>Rx_Frame_Too_ 
Longs</td><td>The Rx frame is oversized.</td></tr><tr><td>Rx_Frame_Too_ 
Shorts</td><td>The Rx frame is too short.</td></tr><tr><td>Rx_AlignErrors</td><td>This error is only valid in 10/100M mode.</td></tr><tr><td>Symbol Error 
Count</td><td>Counts the number of symbol errors (SYMERRS) between reads. 
The count increases for every bad symbol that's received, whether or not a packet 
is currently being received and whether or not the link is up. This register 
increments only in internal SerDes mode.</td></tr></table>

# Specialized NIC interface diagnostics

Commands are available for displaying Forward Error Correction (FEC) status, RX/TX bits per second (bps), packets per second (pps), and host-level RX drop statistics in NIC interface diagnostics. This provides enhanced visibility to assist with debugging and performance analysis. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/c18ed1c455a5be8a249c75354e919039c2ee7048c7e1d1596f06b05ea3200ef4.jpg)


This feature is currently only supported on FortiGate model 1801F and interfaces that support FEC CL91. 

The diagnose hardware deviceinfo nic-details port<number> command was added to display the current FEC status. The following example demonstrates reviewing the FEC status for port 37. 

```txt
# diagnose hardware deviceinfo nic-details port37  
System time: Thu Jun 12 17:25:22 2025  
fec.stats_acc changes last change  
corr codewds :0 0 never  
uncorr codewds :0 0 never  
lane 0 :0 0 never  
lane 1 :0 0 never  
lane 2 :0 0 never  
lane 3 :0 0 never  
FEC BER: 0.000000  
FEC symbol err rate: 0.000000 
```

The diagnose hardware deviceinfo nic port<number> command was updated to add additional counters for a debug-related analysis. The htx_drop, RX pps, Rx bps, Tx pps, and Tx bps counters have been added. The htx_drop counter indicates if there is an FCS, oversized, or jabber error. 

The following example demonstrates reviewing the hardware NIC information for port17. 

```txt
diagnose hardware deviceinfo nic port17 Description :FortiASIC NP7 Adapter Driver Name :FortiASIC Unified NPU Driver pid :17 oid :145 
```

```txt
vid :18  
macid :16  
eif_id :127  
promiscous :1  
local_port :0  
vlan_wa_done :0  
mtu :9216  
netdev oid :145  
dev-flags :1903  
dev-promis :1  
Current_HWaddr e0:23:ff:50:31:6a  
Permanent_HWaddr e0:23:ff:50:31:6a  
=== Default Link Settings ===  
auto-nego :Disable  
s_speed :1000  
s_duplex :Full  
=== Current Link Settings ===  
auto-nego :Enable  
s_status :Up  
s_speed :1000  
s_duplex :Full  
FEC :OFF (0x2)  
FEC_cap :None (0x0)  
SerDes_if :SGMII  
SerDes_if_cap :SGMII (0x4)  
SerDes_dflt :2  
pm_modesetting :0  
pm_mode :0x0  
pm_mode_dflt :0  
pm_port :No  
medium_mode :0  
=== Link Status ===  
Admin :Up  
link_status :Up  
Speed :1000  
Duplex :Full  
=== Netdev Status ===  
dev_runngYes  
dev_carrierOn  
=== Host Counters ===  
hrxPkts :233  
hrx_bytes :26831  
htxPkts :1940  
htx_bytes :210405  
htx_drop :0  
htx_e_busy :0  
htx_e_noheadroom :0  
htx_e_oid :0  
htx_e_adapter :0  
htx_e_pad :0  
htx_e_frag :0  
htx_e_other :0 
```

```txt
=== Netdev Counters */
Rx Pkts :233
Rx Bytes :31025
Tx Pkts :1939
Tx Bytes :218713
Rx pps :1
Rx bps :1483
Tx pps :1
Tx bps :1313
=== Switch Poll Counters */
sw_txPkts :1939
sw_tx_bytes :218713
sw_tx_gcPkts :0
sw_tx_mcPkts :0
sw_rxPkts :233
sw_rx_bytes :31025
sw_rx_gc_bytes :27
sw_rx_mc_bytes :159
=== Switch Error Counters */
rx_err :0
rx_crc_err :0
rx_len_err :0
rx_carrier_err :0
rx_over_err :0
rx_under_err :0
rx_dropPkts :0
tx cjssion_err:0
tx_dropPkts :0
=== Queue Counters */
uc_QUE0Pkts :0
uc_QUE1Pkts :0
uc_QUE2Pkts :0
uc_QUE3Pkts :0
uc_QUE4Pkts :0
uc_QUE5Pkts :0
uc_QUE6Pkts :0
uc_QUE7Pkts :0
uc_drop_QUE0Pkts:0
uc_drop_QUE1Pkts:0
uc_drop_QUE2Pkts:0
uc_drop_QUE3Pkts:0
uc_drop_QUE4Pkts:0
uc_drop_QUE5Pkts:0
uc_drop_QUE6Pkts:0
uc_drop_QUE7Pkts:0
=== Transceiver Info */
tx_disable :N/A
rx_LOs :N/A
tx_fault :N/A
present :N/A
last_spd :0 
```

# Performing a traffic trace

Traffic tracing allows you to follow a specific packet stream. This is useful when you want to confirm that packets are using the route you expect them to take on your network. 

# To view traffic sessions:

Use this command to view the characteristics of a traffic session though specific security policies. 

```txt
diagnose sys session 
```

# To trace per-packet operations for flow tracing:

```txt
diagnose debug flow 
```

# To trace per-Ethernet frame:

```txt
diagnose sniffer packet 
```

# To trace a route from a FortiGate to a destination IP address:

```txt
execute traceroute www.fortinet.com  
traceroute to www.fortinet.com (66.171.121.34), 32 hops max, 84 byte packets  
1 172.20.120.2 0.637 ms 0.653 ms 0.279 ms  
2 209.87.254.221 <static-209-87-254-221.storm.ca> 2.448 ms 2.519 ms 2.458 ms  
3 209.87.239.129 <core-2-g0-2.storm.ca> 2.917 ms 2.828 ms 9.324 ms  
4 209.87.239.199 <core-3-bdi1739.storm.ca> 13.248 ms 12.401 ms 13.009 ms  
5 216.66.41.113 <v502.core1.tor1.he.net> 17.181 ms 12.422 ms 12.268 ms  
6 184.105.80.9 <100ge1-2.core1.nyc4.he.net> 21.355 ms 21.518 ms 21.597 ms  
7 198.32.118.41 <ny-paix-gni.twgate.net> 83.297 ms 84.416 ms 83.782 ms  
8 203.160.228.217 <217-228-160-203.TWGATE-IP.twgate.net> 82.579 ms 82.187 ms 82.066 ms  
9 203.160.228.229 <229-228-160-203.TWGATE-IP.twgate.net> 82.055 ms 82.455 ms 81.808 ms  
10 203.78.181.2 82.262 ms 81.572 ms 82.015 ms  
11 203.78.186.70 83.283 ms 83.243 ms 83.293 ms  
12 66.171.127.177 84.030 ms 84.229 ms 83.550 ms  
13 66.171.121.34 <www.fortinet.com> 84.023 ms 83.903 ms 84.032 ms  
14 66.171.121.34 <www.fortinet.com> 83.874 ms 84.084 ms 83.810 ms 
```

# Using a session table

A session is a communication channel between two devices or applications across the network. Sessions allow FortiOS to inspect and act on a sequential group of packets in a session all at once instead of inspecting each packet individually. Each session has an entry in the session table that includes important information about the session. 

You can view FortiGate session tables from the FortiGate GUI or CLI. The most useful troubleshooting data comes from the CLI. The session table in the GUI also provides useful summary information, particularly the current policy number that the session is using. 

# When to use a session table

Session tables are useful when verifying open connections. For example, if you have a web browser open to browse the Fortinet website, you would expect a session entry from your computer on port 443 to the IP address for the Fortinet website. 

You can also use a session table to investigate why there are too many sessions for FortiOS to process. 

To view session information in the GUI, go to Dashboard $>$ FortiView Sessions. This view requires that a logging device is configured, and traffic log is enabled on a policy. 

# Finding the security policy for a specific connection

Every application or device that connects to another application or device must open a communication channel to exchange information. A stateful firewall tracks these sessions to ensure only packets exchanged in accordance to the session state are allowed to pass through the firewall. This includes verifying there is a policy match for such traffic, where features such as NATing, UTM scanning, and traffic shaping can be applied. Each session will have an entry in the session table. 

If a secure web browser session is not working properly, you can check the session table to ensure the session is still active and going to the proper address. The session table can also tell you the security policy number it matches, so you can check what is happening in that policy. 

# 1. Get the connection information.

To identify the session you want, you may need: 

l The source IP address 

l The destination IP address 

l The port number used by the protocol. Common ports are: 

l Port 443 (HTTPS for SSL encrypted web browsing) 

l Port 22 (SSH for Secure Shell) 

l Port 25 (SMTP for Mail Transfer) 

# 2. Find the session and policy ID

Go to Dashboard $>$ FortiView Sessions. You can filter on each column header or you can type in a search by filterable columns. 

For example, to filter on source, destination and port number, either go to each column header and select your value, or go to the search bar and select the column name and value one by one. 

Additionally, you can select more columns to display by mousing over the column header, and clicking on the gear icon that displays. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/a5bf014aafd1544a52681d39f9bd59e14c3538fbe94cb3727d174682176b987d.jpg)


This menu allows you to add or remove columns, as well as export the entire displayed sessions table to either a CSV or JSON file for further analysis. 

Select Policy to add Policy to the view and click Apply. You can now identify the policy ID based on your search criteria. 

# CLI

Alternatively, instead of using the GUI you can also view the sessions from the CLI. The CLI has many filtering options and it displays granular information about each session. 

# To view session data in the CLI:

diagnose sys session list 

# To filter session data:

diagnose sys session filter <option> 

The values for <option> include the following: 

<table><tr><td>Value</td><td>Definition</td></tr><tr><td>clear</td><td>Clear session filter</td></tr><tr><td>dintf</td><td>Destination interface</td></tr><tr><td>dport</td><td>Destination port</td></tr><tr><td>dst</td><td>Destination IP address</td></tr><tr><td>duration</td><td>Duration of the session</td></tr><tr><td>expire</td><td>Expire</td></tr><tr><td>ext-src</td><td>Add a source address to the extended match list.</td></tr><tr><td>ext-dst</td><td>Add a destination address to the extended match list.</td></tr><tr><td>ext-src-negate</td><td>Add a source address to the negated extended match list.</td></tr><tr><td>ext-dst-negate</td><td>Add a destination address to the negated extended match list.</td></tr><tr><td>negate</td><td>Inverse filter</td></tr><tr><td>nport</td><td>NAT'd source port</td></tr><tr><td>nsrc</td><td>NAT'd source ip address</td></tr><tr><td>policy</td><td>Policy ID</td></tr><tr><td>proto</td><td>Protocol number</td></tr><tr><td>proto-state</td><td>Protocol state</td></tr><tr><td>session-state1</td><td>Session state1</td></tr><tr><td>session-state2</td><td>Session state2</td></tr><tr><td>sintf</td><td>Source interface</td></tr><tr><td>sport</td><td>Source port</td></tr><tr><td>src</td><td>Source IP address</td></tr><tr><td>vd</td><td>Index of virtual domain, -1 matches all</td></tr><tr><td>vd-name</td><td>Name of virtual domain. -1 or any matches all.</td></tr></table>

# An example of a TCP session:

```ini
# diagnose sys session list  
session info: proto=6 proto_state=11 duration=59 expire=3586 timeout=3600 refresh_dir=both  
flags=00000000 socktype=0 socketport=443 avidx=9 use=5  
origin-shaper=low-priority prio=4 guarantee 0Bps max 131072000Bps traffic 1826Bps drops 0B  
reply-shaper=low-priority prio=4 guarantee 0Bps max 131072000Bps traffic 1826Bps drops 0B  
per_ip_shaper=  
class_id=0 shaping_policy_id=2 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255  
state=redir local may_dirty os rs url_cat_valid  
statistic(bytes/packets/allow_err): org=10941/16/1 reply=3633/11/1 tuples=3  
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0  
origin->sink: org pre->post, reply pre->post dev=6->3/3->6 gwy=172.19.50.1/0.0.0.0  
hook=post dir=org act=snat 192.168.2.210:49397->54.177.212.176:443(172.19.50.87:49397)  
hook=pre dir-reply act=dnat 54.177.212.176:443->172.19.50.87:49397(192.168.2.210:49397)  
hook=post dir-reply act=noop 54.177.212.176:443->192.168.2.210:49397(0.0.0.0:0)  
pos/(before,after) 0/(0,0), 0/(0,0)  
misc=0 policy_id=9 pol_uuid_idx=15905 auth_info=0 chk_client_info=0 vd=0  
serial=000016a0 tos=40/40 app_list=0 app=0 url_cat=142 
```

```shell
rpdb_link_id=00000000 ngfwid=n/a  
npu_state=0x000100  
no_ofld_reason: redirect-to-av 
```

In the above example, a TCP/443 session is opened between the source (192.168.2.210) and the destination fortinet.com (54.177.212.176). To further understand the information, we will examine some fields in the output. 

# Session info:

```html
session info: proto=6 proto_state=11 duration=59 expire=3586 timeout=3600 refresh_dir=both flags=00000000 socktype=0 sockport=443 av_idx=9 use=5 
```

<table><tr><td>Session info field</td><td>Description</td></tr><tr><td>proto</td><td>The protocol number. Common protocols used are: 
ICMP (proto 1) 
TCP (proto 6) 
UDP (proto 17)</td></tr><tr><td>proto_state</td><td>The state of the connection with respect to their protocol.</td></tr><tr><td>duration</td><td>Duration of the session (value in seconds).</td></tr><tr><td>expire</td><td>A countdown from the &#x27;timeout&#x27; since the last packet passing via session (value in seconds).</td></tr><tr><td>timeout</td><td>An indicator of how long the session can stay open in the current state (value in seconds).</td></tr></table>

# Session state:

```txt
state=redis local may_dirty os rs url_cat_valid 
```

<table><tr><td>State</td><td>Explanation[KL1]</td></tr><tr><td>may-dirty</td><td>Session details are allowed to be altered.</td></tr><tr><td>dirty</td><td>The session has been altered (requires may-dirty).</td></tr><tr><td>npu</td><td>The session goes through an acceleration ship.</td></tr><tr><td>npd</td><td>The session is denied for hardware acceleration.</td></tr><tr><td>npr</td><td>The session is eligible for hardware acceleration (more information with npu info: offload=x/y).</td></tr><tr><td>rem</td><td>The session is allowed to be reset in case of a memory shortage.</td></tr><tr><td>eph</td><td>The session is ephemeral.</td></tr><tr><td>oe</td><td>The session is part of the IPsec tunnel (from the originator).</td></tr><tr><td>re</td><td>The session is part of the IPsec tunnel (from the responder).</td></tr><tr><td>local</td><td>The session is attached to the local FortiGate IP stack.</td></tr><tr><td>br</td><td>The session is bridged (VDOM is in transparent mode).</td></tr><tr><td>redis</td><td>The session is redirected to an internal FortiGate proxy.</td></tr><tr><td>wccp</td><td>The session is intercepted by wccp process.</td></tr><tr><td>nlb</td><td>The session is from a load-balanced rip.</td></tr><tr><td>log</td><td>The session is being logged.</td></tr><tr><td>log-start</td><td>The session is being logged when it starts as well (generate two logs for one session, start and end).</td></tr><tr><td>os</td><td>The session is shaped in the origin direction.</td></tr><tr><td>rs</td><td>The session is shaped by the reply direction.</td></tr><tr><td>ndr</td><td>The session is inspected by IPS signature.</td></tr><tr><td>nds</td><td>The session is inspected by IPS anomaly.</td></tr><tr><td>auth</td><td>The session is subject to authentication.</td></tr><tr><td>authed</td><td>The session was successfully authenticated.</td></tr><tr><td>block</td><td>The session was re-evaluated to block (policy changed).</td></tr><tr><td>ext</td><td>(Deprecated) The session is handled by a session helper.</td></tr><tr><td>app_ntf</td><td>Session matched a policy entry that contains set block-notification enable.</td></tr><tr><td>F00</td><td>After enabling traffic log in policy, the session will have this flag.</td></tr><tr><td>pol_sniff</td><td>After enabling packet capture in policy, session will have this flag.</td></tr><tr><td>rst tcp</td><td>Flag visible when firewall policy has timeout-send-rst enabled.</td></tr><tr><td>syncd</td><td>The session has been synchronized to HA peers, as seen on session-pickup enabled master.</td></tr><tr><td>syn Ses</td><td>The session has been synchronized from master to this peer, as seen on session-pickup enabled backup or HA-peer device.</td></tr><tr><td>need sync</td><td>With 30 second HA sync delay. The session will be syncsed when reaching 30 seconds of lifetime.</td></tr><tr><td>complex</td><td>The session is handled by a session helper.</td></tr><tr><td>app_valid</td><td>The relevant rule has app control profile applied and FortiGate IPS engine was able to identify the application. (The session will have a field such as app= indicating the application.)</td></tr><tr><td>url_cat_valid</td><td>The relevant rule has web filter profile applied and FortiGate was able to identify the web category. (The session will have a field such as url_cat= indicating the category.)</td></tr></table>

# Traffic directions:

```txt
origin->sink: org pre->post, reply pre->post dev=6->3/3->6 gwy=172.19.50.1/0.0.0.0
hook=post dir=org act=snat 192.168.2.210:49397->54.177.212.176:443(172.19.50.87:49397)
hook=pre dir-reply act=dnat 54.177.212.176:443->172.19.50.87:49397(192.168.2.210:49397)
hook=post dir-reply act=noop 54.177.212.176:443->192.168.2.210:49397(0.0.0.0:0) 
```

$\mathsf { d e v } { = } 6 { - } > 3 / 3 { \ - } { > } 6$ indicates the ingress and egress interfaces in both directions. The device and interface index can be obtained from: 

```txt
diagnose netlink interface list 
```

In this case: 

```txt
# diagnose netlink interface list | grep "index=6 "
if=port2 family=00 type=1 index=6 mtu=1500 link=0 master=0
# diagnose netlink interface list | grep "index=3 "
if=port1 family=00 type=1 index=3 mtu=1500 link=0 master=0 
```

gwy=172.19.50.1/0.0.0.0 indicates the gateway used in the original direction. 

The next two lines display the source and destination, and NAT'd address in each direction: 

```xml
<source_IP>：<source_port>-><destination_IP>:<destination_port>(<NAT_IP>：<NAT_port>) 
```

# Miscellaneous:

misc $= 0$ policy_id $= 9$ pol_uuididx $= 15905$ auth_info $\equiv 0$ chk_client_info $\equiv 0$ vd $= 0$ serial $= 000016a0$ tos $= 40 / 40$ app_list $= 0$ app $= 0$ url_cat $= 142$ rpdb_link_id $= 00000000$ ngfwid $\equiv n / a$ npu_state $= 0\times 000100$ no_ofld_reason:mdir-to-av 

<table><tr><td>Misc fields</td><td>Description</td></tr><tr><td>policy_id</td><td>Policy ID matching this session</td></tr><tr><td>pol uuuididx</td><td>Policy index</td></tr><tr><td>auth_info</td><td>Indicates if the session holds any authentication data (1) or not (0).</td></tr><tr><td>vd</td><td>VDOM index. In the case where multiple VRFs are configured, VRF IDs can be obtained from the VD value:vd=0:20</td></tr><tr><td>reflect info</td><td>If this exists, it indicates an auxiliary or reflect session that created for the existing session.</td></tr><tr><td>npu_state</td><td>Provides the offloading details for the session, with the flag field which indicates whether this session is handling regular traffic (f1ag=0x81) or IPsec traffic (f1ag=0x82).</td></tr><tr><td>no_ofld_reason</td><td>The reason this session is not offloaded to NPU. For example, redirect-to-av means the session requires AV inspection</td></tr></table>

# Protocol states

Each protocol has its unique state which the firewall learns by examining the protocol headers. It is important for the firewall to keep the protocol state in order to anticipate the next packet it receives and to reject any unsolicited packets. 

# ICMP (proto 1)

There are no states for ICMP. It always shows proto_state $\scriptstyle : = { \boldsymbol { \theta } } { \boldsymbol { \theta } }$ 

# TCP (proto 6)

The proto_state is a 2-digit number because the FortiGate is a keeps track of both directions of the session. The state values are: 

<table><tr><td>State</td><td>Value</td></tr><tr><td>NONE</td><td>0</td></tr><tr><td>ESTABLISHED</td><td>1</td></tr><tr><td>SYN_SENT</td><td>2</td></tr><tr><td>SYN &amp; SYN/ACK</td><td>3</td></tr><tr><td>FIN_WAIT</td><td>4</td></tr><tr><td>TIME_WAIT</td><td>5</td></tr><tr><td>CLOSE</td><td>6</td></tr><tr><td>CLOSE_WAIT</td><td>7</td></tr><tr><td>LAST_ACK</td><td>8</td></tr><tr><td>LISTEN</td><td>9</td></tr></table>

# UDP (proto 17)

Even though UDP is a stateless protocol, FortiGate keeps track of the following states: 

<table><tr><td>State</td><td>Value</td></tr><tr><td>UDP Reply not seen</td><td>0</td></tr><tr><td>UDP Reply seen</td><td>1</td></tr></table>

# Examples

To examine the firewall session list in the CLI: 

You can use a filter to limit the sessions displayed by source, destination address, port, or NAT'd address. To use more than one filter, enter a separate line for each value. 

The following example filters the session list based on a source address of 10.11.101.112: 

FGT# diagnose sys session filter src 10.11.101.112 

FGT# diagnose sys session list 

The following example filters the session list based on a destination address of 172.20.120.222. 

FGT# diagnose sys session filter dst 172.20.120.222 

FGT# diagnose sys session list 

To clear all sessions corresponding to a filter: 

FGT# diagnose sys session filter dst 172.20.120.222 

FGT# diagnose sys session clear 

# Checking source NAT information

Checking source NAT is important when you are troubleshooting from the remote end of the connection outside the firewall. 

# To check the source NAT information in the CLI:

When you display the session list in the CLI, you can match the NAT'd source address (nsrc) and port (nport). This is useful when multiple internal IP addresses are NAT'd to a common external-facing source IP address. 

FGT# diagnose sys session filter nsrc 172.20.120.122 

FGT# diagnose sys session filter nport 8888 

FGT# diagnose sys session list 

# Finding object dependencies

You may be prevented from deleting a configuration object when other configuration objects depend on it. You can use the GUI or CLI to identify objects which depend on, or make reference to the configuration you are trying to delete. Additionally, if you have a virtual interface with dependent objects, you will need to find and remove those dependencies before deleting the interface. 

# To remove interface object dependencies in the GUI:

1. Go to Network $>$ Interfaces. The Ref. column displays the number of objects that reference this interface. 

2. Select the number in the Ref . column for the interface. A window listing the dependencies appears. 

3. Use these detailed entries to locate and remove object references to this interface. The trash can icon is enabled after all the object dependencies are removed. 

4. Remove the interface by selecting the check box for the interface, and select Delete. 

# To find object dependencies in the CLI:

When running multiple VDOMs, use the following command in the global configuration only. 

diagnose sys cmdb refcnt show <path.object.mkey> 

The command searches for the named object in both the most recently used global and VDOM configurations. 

# Examples

To verify which objects a security policy with an ID of 1 refers to: 

```txt
diagnose sys cmdb refcnt show firewall.policy.policyid 1 
```

To check what is referred to by interface port1: 

```txt
diagnose sys cmdb refcnt show system.interface.name port1 
```

To show all dependencies for an interface: 

```txt
diagnose sys cmdb refcnt show system.interface.name <interface name> 
```

# Sample output:

In this example , the interface has dependent objects, including four address objects, one VIP, and three security policies. 

```ruby
entry used by table firewall.address:name '10.98.23.23_host'
entry used by table firewall.address:name 'NAS'
entry used by table firewall.address:name 'all'
entry used by table firewall.address:name 'fortinet.com'
entry used by table firewall.vip:name 'TORRENT_10.0.0.70:6883'
entry used by table firewall.policy:policyid '21'
entry used by table firewall.policy:policyid '14'
entry used by table firewall.policy:policyid '19' 
```

# Diagnosing NPU-based interfaces

You can use the commands in this section to diagnose sessions offloaded to network processors (also called NPUs or NPs) in your FortiGate. Most FortiGates contain one or more of the following NPUs: 

l NP7 or NP7Lite 

l NP6, NP6XLite or NP6Lite 

You can find your FortiGate unit in the Hardware Acceleration Guide to determine its NPU configuration. 

Normally you can use the diagnose debug flow command to view sessions. However, this command only displays sessions processed by the CPU (also called software sessions). To view sessions offloaded to NPUs (also called hardware sessions), you must use the commands and techniques described in this section. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/a2bda8799187a9ec7b38b352a3b28df2722acdb3da7b7785a4a27e59c96c3624.jpg)


Alternatively, you can disable NPU offloading and then use the diagnose debug flow command. You should only disable the NPU functionality for troubleshooting purposes. 

# Diagnosing NP7 or NP7Lite sessions

Use the following command to list the NP7 processors in your FortiGate unit and the interfaces that they connect to: 

```txt
diagnose npu np7 port-list 
```

Use the following command to list the NP7Lite processors in your FortiGate unit and the interfaces that they connect to: 

```txt
diagnose npu np7lite port-list 
```

# To use the NP7 packet sniffer

On FortiGates with NP7 and NP7Lite processors, you can use the following command to view sessions: 

```txt
diagnose npu sniffer {start | stop | filter} 
```

Here is a basic example to sniff offloaded TCP packets received by the port23 interface. In the following example: 

l The first line clears the filter. 

l The second line sets the sniffer to look for packets on port23. 

l The third line looks for packets exiting the interface. 

l The fourth line looks for TCP packets. 

l The fifth line starts the sniffer. 

l The sixth line starts displaying the packets on the CLI. 

```txt
diagnose npu sniffer filter  
diagnose npu sniffer filter intf port23  
diagnose npu sniffer filter dir 1  
diagnose npu sniffer filter protocol 6  
diagnose npu sniffer start  
diagnose sniffer packet npudbg 
```

For more information, see NP7 packet sniffer or Tracing packet flow on FortiGates with NP7 processors. 

See this Fortinet Community article for an NP7 packet sniffer example: Troubleshooting Tip: Collecting NP7 packet capture without disabling offload. 

# Diagnosing NP6, NP6XLite or NP6Lite sessions

Use either of the following commands to list the NP6 processors in your FortiGate unit and the interfaces that they connect to: 

```txt
get hardware npu np6 port-list  
diagnose npu np6 port-list 
```

Use the following command to list the NP6XLite processors in your FortiGate unit: 

```txt
get hardware npu np6lite port-list 
```

Use either of the following commands to list the NP6Lite processors in your FortiGate unit: 

```txt
get hardware npu np6lite port-list  
diagnose npu np6lite port-list 
```

The output of all of these commands includes the device ID or dev_id of each NP processor. Only FortiGates with NP6 processors have multiple dev_ids. On FortiGates with one NP6, NP6Xlite, or NP6Lite processor, dev_id is always 0. 

To diagnose NP6, NP6XLite, or  NP6 sessions, disable NPU offloading. 

```txt
diagnose npu <processor> fastpath disable <dev_id> 
```

Then use the diagnose debug flow command to view sessions. 

# Identifying the XAUI link used for a specific traffic stream

The diagnose npu np6 xaui-hash command takes a 6-tuple input of the traffic stream to identify the NP6 XAUI link that the traffic passes through. 

This command is only available on the 38xxD, 39xxD, 34xxE, 36xxE, and 5001E series devices. 

# Syntax

diagnose npu np6 xaui-hash <interface> <proto> <src_ip> <dst_ip> <src_port> <dst_port> 

<table><tr><td>Variable</td><td>Description</td></tr><tr><td>&lt;interface&gt;</td><td>The network interface that the packets are coming from.</td></tr><tr><td>&lt;proto&gt;</td><td>The proto number, 6 for TCP or 17 for UDP.</td></tr><tr><td>&lt;src_ip&gt;</td><td>The source IP address.</td></tr><tr><td>&lt;dst_ip&gt;</td><td>The destination IP address.</td></tr><tr><td>&lt;src_port&gt;</td><td>The source port.</td></tr><tr><td>&lt;dst_port&gt;</td><td>The destination port.</td></tr></table>

# Examples

```txt
diagnose npu np6 xaui hash port1 6 1.1.1.1 2.2.2.1 4567 80 NP6_ID: 0, XAUI_LINK: 2 
```

```txt
diagnose npu np6 xaui hash port1 6 1.1.1.1 2.2.2.1 4567 200 NP6_ID: 6, XAUI_LINK: 2 
```

```txt
diagnose npu np6 xauri hash port1 6 1.1.1.1 2.2.2.1 4567 20 NP6_ID: 1, XAUILINK: 2 
```

```txt
diagnose npu np6 xauri hash port1 6 1.1.1.1 2.2.2.1 4567 23 NP6_ID: 1, XAUILINK: 1 
```

The NP6_ID is the NP index of the model that is being used. It can be found with the diagnose npu np6 port-list command. 

# Running the TAC report

The Technical Assistance Center (TAC) report runs an exhaustive series of diagnostic commands. Some of the commands are only needed if you are using features, such as HA, VPN tunnels, or a modem. Fortinet support my ask you to use the report output to provide information about the current state of your FortiGate. 

Due the amount of output generated, the report may take a few minutes to run. If you are logging CLI output to a file, you can run this command to familiarize yourself with the diagnostic commands. 

To run the TAC report in the CLI: 

```txt
execute tac report 
```

# Using the process monitor

The Process Monitor displays running processes with their CPU and memory usage levels. Administrators can sort, filter, and terminate processes within the Process Monitor pane. 

# To access the process monitor:

1. Go to Dashboard $>$ Status: 

l Left-click in the CPU or Memory widget and select Process Monitor. 

l Click the user name in the upper right-hand corner of the screen, then go to System $>$ Process Monitor. 

The Process Monitor appears, which includes a line graph, donut chart, and process list. 

2. Click the $^ +$ beside the search bar to view which columns can be filtered. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/b05647f48794aa59d91c1d3d4715cb729b6af4c3871b073e9f84ceb96836013a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/5d7c1ddb03864f924146ae67fb5e1364d70a675916202d44dd109f827fcbf0f5.jpg)


# To kill a process within the process monitor:

1. Select a process. 

2. Click the Kill Process dropdown. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/9a1fc4f9cdad412794878518336673f2dcf90d1691294a6ce1be2c2a3bb44231.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/5ceb1ba73d6b987d74bdef3072313074b4e26308145387e7bec5900f04d40fca.jpg)


3. Select one of the following options: 

l Kill: the standard kill option that produces one line in the crash log (diagnose debug crashlog read). 

l Force Kill: the equivalent to diagnose sys kill 9 <pid>. This can be viewed in the crash log. 

l Kill & Trace: the equivalent to diagnose sys kill 11 <pid>. This generates a longer crash log and backtrace. A crash log is displayed afterwards. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/9bcb37f853b0e63ccfb409b90e97b85303ff51587ed082fbbc8edde571ff929d.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/be4386b136020ef9762d3f7d5f6d7a5161d37c91514c39380f59c65c674da084.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/571c9ad9-0287-4e8f-9781-8922e17613c4/8fa6d842c1575c4dbd2916b54eae02a477802b7e9e0dfa00d82dbea1fda4ecac.jpg)


# Computing file hashes

The following command computes the SHA256 file hashes for all of the files in a directory or directories: 

# diagnose sys filesystem hash <paths> -d [depth] 

<paths> Add up to 25 paths to show only the hash for the files at those paths. -d [depth] Specify the maximum depth of the traversal. 

This command can be used for troubleshooting and debugging the system. The file hashes of system files can be compared against known good system files to help identify any compromises made on the system files. 

# To hash all filesystems:

# diagnose sys filesystem hash Hash contents: /bin 5132b40a66fd4cf062adb42e2af43cb9aea0672cf885f12978e8de2f3137834b /bin/syslogd -> /bin/init 5132b40a66fd4cf062adb42e2af43cb9aea0672cf885f12978e8de2f3137834b /bin/acd -> /bin/init 5132b40a66fd4cf062adb42e2af43cb9aea0672cf885f12978e8de2f3137834b /bin/httpsnifferd -> /bin/init 5132b40a66fd4cf062adb42e2af43cb9aea0672cf885f12978e8de2f3137834b /bin/merged_daemons -> /bin/init ... 

```txt
/bin/init  
6e2e07782dc17b8693268989f8ba1a8858a73d5291fb521e315011731cefe412  
5132b40a66fd4cf062adb42e2af43cb9aea0672cf885f12978e8de2f3137834b  
/bin/init  
5132b40a66fd4cf062adb42e2af43cb9aea0672cf885f12978e8de2f3137834b  
/bin/init  
...  
Hash contents: /lib  
3dae8f9c15da465ffda24cebc1328725e98ee7c94a20e54af6ead7eaada45d9d  
e50c6b5cad36b200d4903e4d7d5eac1f5c618d27fd6961011e28a892ed8866  
b021ad6fb16ce1e881ca586036687c1b2ae9555805817ef394284528d9e71612  
... 
```

# To hash specific filesystem, add the name of the filesystem:

```txt
# diagnose sys filesystem hash /sbin  
Hash contents: /sbin  
c1f81e67a53bcf70720748fe31c2380e95b4c3dfdb96957fd116fcf702bd797b /sbin/init  
Filesystem hash complete. Hashed 1 files. 
```

# To hash multiple filesystems, add the names of the filesystems:

Up to 25 file systems can be added. 

```txt
diagnose sys filesystem hash /sbin /bin   
Hash contents:/sbin   
c1f81e67a53bcf70720748fe31c2380e95b4c3dfdb96957fd116fcf702bd797b /sbin/init   
Hash contents:/bin   
5132b40a66fd4cf062adb42e2af43cb9aea0672cf885f12978e8de2f3137834b /bin/syslogd-> /bin/init   
5132b40a66fd4cf062adb42e2af43cb9aea0672cf885f12978e8de2f3137834b /bin/acid-> /bin/init   
5132b40a66fd4cf062adb42e2af43cb9aea0672cf885f12978e8de2f3137834b /bin/httpsnifferd->   
/bin/init   
5132b40a66fd4cf062adb42e2af43cb9aea0672cf885f12978e8de2f3137834b /bin/merged_demons->   
/bin/init 
```

# To specify the maximum depth of the traversal:

```txt
# diagnose sys filesystem hash /data2 -d 1  
Hash contents: /data2  
a0166e804dc3d9a68fcc8015cb2d214ec40f0609e8e2aeecc0eb2e5bdffc45524  
7270b43899e0f72c7b9c94e66d64fd0e19881d91f74bd5ae6556eba045222e84  
8092e73c6a68f3cb02c86155bf3e55b2c1ab793efcdd538beb5aa998d4b6b82  
2e29084d86f3925a0fb6bf96c4d83a6d3025fdd9cf8059ebcfc307153b9fd63b  
48ac27b0b5b10b3b0f3ab2f847406d524709c32117f6b721bb10448742bd5eb6  
2e29084d86f3925a0fb6bf96c4d83a6d3025fdd9cf8059ebcfc307153b9fd63b  
601316a029b28757c44515e37f48de2985d9fe8ef5c318e5f67e51369cba09f0  
7270b43899e0f72c7b9c94e66d64fd0e19881d91f74bd5ae6556eba045222e84  
896b71b3d9b209d339213f9d4af4088d3addd891cd292e93b5168eddb36b599a  
0af98283f9cbc7dde4974197f1c7f1b1013ec741c8cc6c1425119fb88f9a351b  
res 
```

```txt
627d2aed79770f698dbfc2bc0889f8285d1ea596c2dace8e6d3e7f00e040d990 96a296d224f285c67bee93c30f8a309157f0daa35dc5b87e410b78630a09cfc7 ceab5e70a5368aa834842973241e1ae6ca49ff5c88afb6199e5d87e1749caeb1 7eb70257593da06f682a3ddda54a9d260d4fc514f645237f5ca74b08f8da61a6 5840dfcf66d296be775e4e4d08bcdd014d1c91bd45e070587907d9eedab53e3de c64fb8a291c7fc6d655474d00e2c42e7bb2b466de4489d33301f3ba82f64794 c66a6ccc586ce29d38854a6afee49c0464fdc0064b59c4a104544325fd1ff03f Filesystem hash complete. Hashed 17 files. 
```

```txt
/data2/madb.dat  
/data2/signature_result  
/data2/revision_info_db  
/data2/alci.dat  
/data2/uwdb  
/data2/ffdmb pkg.tgz.x  
/data2/afdb 
```

```txt
# diagnose sys filesystem hash /data2 -d 2   
Hash contents:/data2   
a0166e804dc3d9a68fcc8015cb2d214ec40f0609e8e2aeecc0eb2e5bdffc45524 /data2/newalert msg   
7270b43899e0f72c7b9c94e66d64fd0e19881d91f74bd5ae6556eba045222e84 /data2/vir   
8092e73c6a68f3cb02c86155bf3e55b2c1ab793eaefcdc538beb5aa998d4b6b82 /data2/vir.x   
2e29084d86f3925a0fb6bf96c4d83a6d3025fdd9cf8059ebcfc307153b9fd63b /data2/virext   
48ac27b0b5b10b3b0f3ab2f847406d524709c32117f6b721bb10448742bd5eb6 /data2/virext.x   
2e29084d86f3925a0fb6bf96c4d83a6d3025fdd9cf8059ebcfc307153b9fd63b /data2/virexdb   
601316a029b28757c44515e37f48de2985d9fe8ef5c318e5f67e51369cba09f0 /data2/virexdb.x   
7270b43899e0f72c7b9c94e66d64fd0e19881d91f74bd5ae6556eba045222e84 /data2/virfldb   
896b71b3d9b209d339213f9d4af4088d3add891cd292e93b5168eddb36b599a /data2/virfldb.x   
0af98283f9cbc7df4974197f1c7f1b1013ec741c8cc6c1425119fb88f9a351b /data2/ffdmb_map_default_   
res   
627d2aed79770f698dbfc2bc0889f8285d1ea596c2dace8e6d3e7f00e040d990 /data2/madb.dat   
96a296d224f285c67bee93c30f8a309157f0daa35dc5b87e410b78630a09cfc7 /data2/signature_result   
5ce22b4398f63fea2b47b7c1f00813a29851714993aaae1269d3e95cbf43f4252 /data2/geodb/geoip.1   
81ad258e278019cdb34fd07ba33966a6ff04e3fa352dddfe9ff362ac26d3cc88   
/data2/config/cfg000000001   
e0067eb3d67b21cf39f27cb3558c5fbdafbc2c17c2afc29ab776b08e9c777a13   
/data2/config/cfg000000002   
e77ad7c6b5d620d49f0f11933bef633335621de848a4229c3724152fff9aa4fa   
/data2/config/cfg000000003   
228a7ed52779ba23f41a2423bfa7dbe858f24433f1702161f27678df4894f358   
/data2/config/cfg00000004   
fe9e7afe7a6ccb739cb45c8d8f3b985377242ab61cc8199fa33dd475db4942oF   
/data2/config/cfg00000005   
b632b77348a54a2479453ab0f2c9f8e3c1e910badc8fbfb3fb841acf8eb4e35e   
/data2/config/cfg00000006   
baeccb81d75f1f31503d42d3526f8831044144051f562486a89f1c5e4dd46d9c   
/data2/config/cfg00000007   
ceab5e7oA5368aa8A34842973241e1ae6ca49ff5c88afb6199e5d87e1749caeb1 /data2/revision_info_db   
7eb7OZSs7SgAo6F6BzAaDdaS4aNDeZoDAcFScSlaFSeSAsAraSsAraSsAraSsAraSsAraSsAraSsAraSsAraSsAraSsAraSsAraSsAraSsAraSsAraSsAraSsAraSsAraSsAraSsAraSsAraSsAraSsAraSsAraSsAraSsAraSsAraS 
```

# An error message is shown if an incorrect value is entered:

```markdown
# diagnose sys filesystem hash /test-path
ERROR: Could not fetch info for path /test-path (No such file or directory)
Filesystem hash complete. Hashed 0 files. 
```

```txt
diagnose sys filesystem hash /bin -d 0  
ERROR: depth must be greater than zero. (0)  
Command fail. Return code -651 
```

# Other commands

You may be asked to provide the following information when you contact Fortinet support. 

l ARP table on page 4657 

l IP address on page 4660 

# ARP table

The ARP table is used to determine the destination MAC addresses of the network nodes, as well as the VLANs and ports that the nodes are reached from. 

# To view the ARP table:


# get system arp


```txt
Address Age(min) Hardware Addr Interface 10.10.1.3 1 50:b7:c3:75:ea:dd internal7 192.168.0.190 0 28:f1:0e:03:2a:97 wan1 192.168.0.97 0 f4:f2:6d:37:b0:99 wan1 
```

# To view the ARP cache in the system:


# diagnose ip arp list


```ini
index=14 ifname=internal7 10.10.1.3 50:b7:c3:75:ea:dd state=0000004 use=2494 confirm=1995  
update=374 ref=3  
index=5 ifname=wan1 192.168.0.190 28:f1:0e:03:2a:97 state=0000002 use=88 confirm=86 update=977639  
ref=2  
index=22 ifname=internal 192.168.1.111 00:0c:29:c6:79:3d state=0000004 use=3724 confirm=9724  
update=3724 ref=0  
index=5 ifname=wan1 224.0.1.140 01:00:5e:00:01:8c state=0000040 use=924202 confirm=930202  
update=924202 ref=1  
index=5 ifname=wan1 192.168.0.97 f4:f2:6d:37:b0:99 state=0000002 use=78 confirm=486 update=614  
ref=26  
index=14 ifname=internal7 10.10.1.11 state=0000020 use=172 confirm=1037790 update=78 ref=2 
```

# To view a summary of the ARP table:

# diagnose sys device list root   
list virtual firewalll root info: ip4 route_cache: table_size=65536 max_depth=2 used=31 total=34 arp: table_size=16 max_depth=2 used=5 total=6 proxy_arp: table_size=256 max_depth=0 used=0 total=0 arp6: table_size=32 max_depth=1 used=3 total=3 proxy_arp6: table_size=256 max_depth=0 used=0 total=0 local table version $=$ 0000000 main table version $\coloneqq$ 0000002b vf=root dev=root vrf $=$ 0 vf=root dev $\coloneqq$ ssl.root vrf $=$ 0 ... vf=root dev $\coloneqq$ internal5 vrf $=$ 0 ses $=$ 0/0 ses6 $=$ 0/0 rt $=$ 0/0 rt6 $=$ 0/0 

# ARP request, cache, and reachable time

When FortiGate tries to communication with a new destination it must resolve the destination's MAC address. The resolution depends on the IP address of the destination: 

l Directly connected destination: ARP request is sent for the destination IP address. 

l Non-directly connected destination: ARP request is sent for the gateway IP address of the exit interface. 

After the ARP request is sent and an ARP reply is received, the corresponding ARP entry is added to the ARP cache, allowing FortiOS to use the cached entries for subsequent traffic and reducing the sending of frequent ARP request. 

Entries in the ARP cache are valid for a duration equal to the actual ARP reachable time. The actual ARP reachable time is a random number between $50 \%$ and $150 \%$ of the base reachable time. The default base reachable time is 30 seconds, so the actual ARP reachable time is from 15 to 45 seconds. The actual ARP reachable time is recalculated and updated every five minutes. The frequency of ARP requests to populate the ARP cache and unicast ARP probes to refresh the ARP cache entries depend on the base ARP reachable time. 

Each ARP entry in the ARP cache includes its state and the number of objects that are currently using it. For example: 

```txt
index=5 ifname=wan1 224.0.1.140 01:00:5e:00:01:8c state=00000040 use=924202 confirm=930202  
update=924202 ref=1 
```

Based on the state assigned to the ARP entry, the ARP cache determines the validity of the entry. There are multiple possible states for an ARP entry, and the state-transition mechanism can be complex. Common states include the following: 

<table><tr><td>State</td><td>Meaning</td><td>Description</td></tr><tr><td>000000002 or 0x02</td><td>REACHABLE</td><td>An ARP response was received</td></tr><tr><td>000000004 or 0x04</td><td>STALE</td><td>No ARP response within the expected time</td></tr><tr><td>000000008 or 0x08</td><td>DELAY</td><td>A transition state between STALE and REACHABLE before Probes are sent out</td></tr><tr><td>000000020 or 0x20</td><td>FAILED</td><td>Did not manage to resolve within the maximum configured number of probes</td></tr><tr><td>000000040 or 0x40</td><td>NOARP</td><td>Device does not support ARP, e.g. IPsec interface</td></tr><tr><td>000000080 or 0x80</td><td>PERMANENT</td><td>A statically defined ARP entry</td></tr></table>

Multiple factors affect the state-transition mechanism and whether an entry is used by other subsystems. ARP creation, ARP request/reply, neighbor lookup, routing, and others can cause an ARP entry to be in use or referenced. Regular and successful unicast ARP probes initiated by FortiGate help maintain an ARP entry in Reachable state. By default, FortiGate disables regular unicast ARP probes for the sessions that are offloaded to the network processor (NP). 


To set the ARP reachable time on an interface:


```txt
config system interface edit port1 set reachable-time <integer> next end   
reachable-time The reachable time (30000 to 3600000, default = 30000). 
```

# ARP cache purging

An ARP cache entry that is in the STALE (0x04) or FAILED (0x20) states with no references to it (ref=0) is eligible to be removed from the ARP cache using the garbage collection mechanism. The garbage collection mechanism runs every 30 seconds, and checks and removes ARP entries that have been stale, failed, or unreferenced longer than 60 seconds. Garbage collection is also triggered when the number of ARP entries exceeds the configured threshold. If the threshold is exceeded, no entries can be added to the ARP table. 


To set the maximum number of ARP entries threshold:


```txt
config system global set arp-max-entry <integer> end   
arp-max-entry The maximum number of dynamically learned MAC addresses that can be added to the ARP table (131072 to 2147483647, default = 131072). 
```

# ARP/ICMP6 probing for offloaded sessions

By default, FortiOS does not regularly send ARP probes for sessions offloaded to the NP. This can cause issues in environments where a session is established and offloaded to the NP, but no traffic flows through the FortiGate for an extended period of time, causing ARP entries on the FortiGate to expire and the MAC 

address table of upstream or downstream devices, such as switches, to age out. When this happens, an ARP broadcast request is triggered for any subsequent traffic passing through the session that generates a broadcast ARP request within the upstream or downstream switch network. To mitigate this, enable sending regular ARP probes for offloaded sessions. 

To enable sending ARP/ICMP6 probing packets to update neighbors for offloaded sessions: 

```txt
config system global set npu-neighbor-update enable end 
```

The npu-neighbor-update option is disabled by default. 

# Manually adding and removing ARP cache entries

# To add static ARP entries:

```tcl
config system arp-table  
edit 1  
set interface "internal"  
set ip 192.168.50.8  
set mac bc:14:01:e9:77:02  
next  
end 
```

# To delete a single ARP entry from the ARP table:

```xml
diagnose ip arp delete <interface name> <IP address> 
```

# To clear all of the entries in the ARP table:

```txt
execute clear system arp table 
```

# IP address

You may want to verify the IP addresses assigned to the FortiGate interfaces are what you expect them to be. 

# To verify IP addresses:

```txt
diagnose ip address list 
```

The output lists the: 

l IP address and mask (if available) 

l index of the interface (a type of ID number) 

l devname (the interface name) 

While physical interface names are set, virtual interface names can vary. A good way to use this command is to list all of the virtual interface names. For vsys_ha and vsys_fgfm, the IP addresses are the local host, which are virtual interfaces that are used internally. 

# Sample output:

```markdown
# diagnose ip address list  
IP=10.31.101.100->10.31.101.100/255.255.255.0 index=3 devname=internal  
IP=172.20.120.122->172.20.120.122/255.255.255.0 index=5 devname=wan1  
IP=127.0.0.1->127.0.0.1/255.0.0.0 index=8 devname=root  
IP=127.0.0.1->127.0.0.1/255.0.0.0 index=11 devname=vsys_ta  
IP=127.0.0.1->127.0.0.1/255.0.0.0 index=13 devname=vsys_fgfm 
```

# FortiGuard troubleshooting

The FortiGuard service provides updates to AntiVirus (AV), Antispam (AS), Intrusion Protection Services (IPS), Webfiltering (WF), and more. The FortiGuard Distribution System (FDS) consists of a number of servers across the world that provide updates to your FortiGate unit. Problems can occur with the connection to FDS and its configuration on your local FortiGate unit. 

Some of the more common troubleshooting methods are listed here, including: 

l Verifying connectivity to FortiGuard on page 4661 

l Troubleshooting process for FortiGuard updates on page 4662 

l FortiGuard server settings on page 4663 

l FortiGuard web filter error logs on page 4665 

# Verifying connectivity to FortiGuard

You can verify FortiGuard connectivity in the GUI and CLI. 

# To verify FortiGuard connectivity in the GUI:

1. Got to Dashboard $>$ Status. 

2. Check the Licenses widget. When FortiGate is connected to FortiGuard, licensed services are in green icons. 

# To verify FortiGuard connectivity in the CLI:

execute ping service.fortiguard.net 

execute ping update.fortiguard.net 

# Sample output:

```python
FG100D# execute ping service.fortiguard.net  
PING guard.fortinet.net (208.91.112.196): 56 data bytes  
64 bytes from 208.91.112.196: icmp_seq=0 ttl=51 time=61.0 ms  
64 bytes from 208.91.112.196: icmp_seq=1 ttl=51 time=60.0 ms  
64 bytes from 208.91.112.196: icmp_seq=2 ttl=51 time=59.6 ms  
64 bytes from 208.91.112.196: icmp_seq=3 ttl=51 time=58.9 ms  
64 bytes from 208.91.112.196: icmp_seq=4 ttl=51 time=59.2 ms 
```

--- guard.fortinet.net ping statistics ---  
5 packets transmitted, 5 packets received, $0\%$ packet loss  
round-trip min/avg/max = 58.9/59.7/61.0 ms 

```txt
FG100D# execute ping update.fortiguard.net  
PING fds1.fortinet.com (208.91.112.68): 56 data bytes  
64 bytes from 208.91.112.68: icmp_seq=0 ttl=53 time=62.0 ms  
64 bytes from 208.91.112.68: icmp_seq=1 ttl=53 time=61.8 ms  
64 bytes from 208.91.112.68: icmp_seq=2 ttl=53 time=61.3 ms  
64 bytes from 208.91.112.68: icmp_seq=3 ttl=53 time=61.9 ms  
64 bytes from 208.91.112.68: icmp_seq=4 ttl=53 time=61.8 ms 
```

# Troubleshooting process for FortiGuard updates

The following process shows the logical steps you should take when troubleshooting problems with FortiGuard updates: 

1. Does the device have a valid license that includes these services? 

Each device requires a valid FortiGuard license to access updates for some or all of these services. You can verify the status of the support contract for your devices at the Fortinet Support website. 

2. If the device is part of a high availability (HA) cluster, do all members of the cluster have the same level of support? 

You can verify the status of the support contract for all of the devices in your HA cluster at the Fortinet Support website. 

3. Are services enabled on the device? 

To see the FortiGuard information and status for a device in the GUI, go to System $>$ FortiGuard. Use this page to verify the status of each component, and enable each service. 

4. Can the device communicate with FortiGuard servers? 

Go to System $>$ FortiGuard in the GUI, and try to update AntiVirus and IPS, or test the availability of Web Filtering and AS default and alternate ports. 

5. Is there proper routing to reach the FortiGuard servers? 

Ensure there is a static or dynamic route that allows your FortiGate to reach the FortiGuard servers. Usually a generic default route to the internet is enough, but you may need to verify this if your network is complex. 

6. Are there issues with DNS? 

An easy way to test this is to attempt a traceroute from behind the FortiGate to an external network using the Fully Qualified Domain Name (FQDN) for a location. If the traceroute FQDN name doesn't resolve, you have general DNS problems. 

# 7. Is there anything upstream that might be blocking FortiGuard traffic, either on the network or ISP side?

Many firewalls block all ports, by default, and ISPs often block ports that are low. There may be a firewall between the FortiGate and the FortiGuard servers that's blocking the traffic. By default, FortiGuard uses port 53. If that port is blocked you need to either open a hole for it or change the port it is using. 

# 8. Is there an issue with source ports?

It is possible that ports that FortiGate uses to contact FortiGuard are being changed before they reach FortiGuard or on the return trip before they reach FortiGate. A possible solution for this is to use a fixed-port at NAT'd firewalls to ensure the port remains the same. You can use packet sniffing to find more information about what's happening with ports. 

# 9. Are there security policies that include antivirus?

If none of the security policies include antivirus, the antivirus database will not be updated. If antivirus is included, only the database type that's used will be updated. 

# FortiGuard server settings

Your local FortiGate connects to remote FortiGuard servers to get updates to FortiGuard information, such as new viruses that may have been found or other new threats. 

The default setting to reach FortiGuard is anycast. However, FortiGate can be configured to use unicast server. See FortiGuard on page 3816 for more information. 

This section provides methods to display FortiGuard server information on your FortiGate, and how to use that information and update it to fix potential problems. 

# Displaying the server list

To get a list of FDS servers FortiGate uses to send web filtering requests: 

get webfilter status 

or 

diagnose debug rating 

Rating requests are only sent to the server at the top of the list in normal operation. Each server is probed for Round Trip Time (RTT) every two minutes. Rating may not be enabled on your FortiGate. 

Optionally, you can add a refresh rate to the end of the command to determine how often the server list is refreshed. 

# Sample output:

```txt
Locale : English  
Service : Web-filter  
Status : Enable  
License : Contract  
Service : Antispam  
Status : Disable 
```

```txt
Service : Virus Outbreak Prevention
Status : Disable
Num. of servers : 2
Protocol : https
Port : 443
Anycast : Disable
Default servers : Included
--- Server List (Wed Nov 16 14:42:08 2022) --- 
IP Weight RTT Flags TZ FortiGuard-requests Curr 
Lost Total Lost Updated Time 
140.174.22.68 30 866 -5 13 
0 0 Wed Nov 16 14:41:35 2022 
12.34.97.18 30 878 DI -5 12 
0 0 Wed Nov 16 14:41:35 2022 
```

# Output details

The server list includes the IP addresses of alternate servers if the first entry cannot be reached. In this example, the IP addresses are not public addresses. 

The following flags in get webfilter status indicate the server status: 

```txt
Flag Description   
D The server was found through the DNS lookup of the hostname. If the hostname returns more than one IP address, all of them are flagged with D and are used first for INIT requests before falling back to the other servers.   
I The server to which the last INIT request was sent   
F The server hasn't responded to requests and is considered to have failed   
T The server is currently being timed   
S Rating requests can be sent to the server. The flag is set for a server only in two cases: The server exists in the servers list received from the FortiManager or any other INIT server. The server list received from the FortiManager is empty so the FortiManager is the only server that the FortiGate knows and it should be used as the rating server. 
```

Please note that the example output displays Anycast as Disable because the CLI commands above work with the FortiGuard unicast server case and not with the FortiGuard anycast servers case. 

Also, in the example output above, the server 12.34.97.18 was found through a DNS lookup (D flag) and was sent the last INIT request (I flag). 

# Sorting the server list

The server list is sorted first by weight. The server with the smallest RTT appears at the top of the list, regardless of weight. When a packet is lost (there has been no response in 2 seconds), it is re-sent to the next server in the list. Therefore, the top position in the list is selected based on RTT, while the other positions are based on weight. 

# Calculating weight

The weight for each server increases with failed packets and decreases with successful packets. To lower the possibility of using a remote server, the weight isn't allowed to dip below a base weight. The base weight is calculated as the difference in hours between the FortiGate and the server multiplied by 10. The farther away the server is, the higher its base weight is and the lower it appears in the list. 

# FortiGuard web filter error logs

When troubleshooting issues related to web filter rating errors, it is helpful to review the following logs. These logs can be found in the FortiOS GUI under Log & Report $>$ Security Events $>$ Web Filter. 

<table><tr><td>Shortened log</td><td>Message</td><td>Error</td><td>Reason</td></tr><tr><td>logid="0318012800" 
type="utm" 
subtype="webfilter" 
eventtype="ftgd_err" 
level="error"...msg="A rating 
error occurs" error="rating 
timeout"</td><td>A rating error 
occurs</td><td>rating timeout</td><td>Occurs if urlfilter sends a 
request to FortiGuard but 
does not receive a response 
before the packet 
retransmission interval.</td></tr><tr><td>logid="0318012801" 
type="utm" 
subtype="webfilter" 
eventtype="ftgd_err" 
level="warning"...msg="A 
rating error occurs" 
error="bad network 
connection"</td><td>A rating error 
occurs</td><td>bad network 
connection</td><td>Occurs if urlfilter sends a 
request to FortiGuard but 
does not receive a response 
before the packet re-
transmission interval. The 
number of lost packets for a 
given FortiGuard server 
exceeds a threshold</td></tr><tr><td>logid="0318012800" 
type="utm" 
subtype="webfilter" 
eventtype="ftgd_err" 
level="error"...msg="A rating 
error occurs" error="no 
correct FortiGuard 
information"</td><td>A rating error 
occurs</td><td>no correct 
FortiGuard 
information</td><td>Occurs when urlfilter tried to 
send a request but was not 
able to reach any of the 
FortiGuard servers in its 
server list. This may be 
because the list is empty, or 
urlfilter has already tried all 
servers but did not get any 
response.</td></tr><tr><td>logid="0318012800" 
type="utm" 
subtype="webfilter" 
eventtype="ftgd_err" 
level="error" ... msg="A rating 
error occurs" 
error="unknown"</td><td>A rating error 
occurs</td><td>unknown</td><td>Occurs when the wad 
daemon does not specify a 
reason in the log or there is 
an internal urlfilter daemon 
issue.</td></tr><tr><td>logid="0318012800" 
type="utm" 
subtype="webfilter" 
eventtype="ftgd_err" 
level="error" ... msg="A rating 
error occurs" error="invalid 
license"</td><td>A rating error 
occurs</td><td>invalid license</td><td>Occurs when urlfilter daemon 
receives "invalid license" 
error response from 
Fortiguard server side when it 
is doing rating request.</td></tr><tr><td>logid="0318012800" 
type="utm" 
subtype="webfilter" 
eventtype="ftgd_err" 
level="error" ... msg="A rating 
error occurs" error="no rating 
service is enabled"</td><td>A rating error 
occurs</td><td>no rating service is 
enabled</td><td>Occurs when urlfilter service 
is not found or enabled.</td></tr></table>

Further actions may also be helpful in monitoring and troubleshooting the underlying web filtering issue: 

l Set up Event Handlers in FortiAnalyzer to send alerts upon the appearance of the above logs. See the FortiAnalyzer Event Handler for more information. 

l Check the FortiGuard Anycast Query status page for any current outages. An outage in the Web Filter Query will display under the line FGT Anycast Web Filter Query Outage. 

# View open and in use ports

Traffic destined for the FortiGate itself, and not being passed through or dropped, is called local-in traffic. It can be from a variety of services, such as HTTPS for administrative access, or BGP for inter-router communication. 

Local-in traffic is controlled by local-in policies. To enable viewing local-in policies in the GUI, go to System > Feature Visibility and enable Local In Policy. 

The Policy & Objects $>$ Local In Policy page shows a read-only list of the local policies, populated with default values, and values that are automatically enabled when the related service is enabled, for example, enabling BGP opens TCP port 179. For more information, see Local-in policy on page 1729. 

# To view ports that are being listened on, and active connections and the services or processes using them:

```txt
# diagnose sys tcpsock | grep 0.0.0.0
0.0.0.0:10400->0.0.0.0:0->state=listen err=0 socktype=4 rma=0 wma=0 fma=0 tma=0 inode=10621
process=142/athd
...
0.0.0.0:53->0.0.0.0:0->state=listen err=0 socktype=1 rma=0 wma=0 fma=0 tma=0 inode=8067
process=177/dnsproxy
0.0.0.0:22->0.0.0.0:0->state=listen err=0 socktype=1 rma=0 wma=0 fma=0 tma=0 inode=13390
process=225/sshd
0.0.0.0:541->0.0.0.0:0->state=listen err=0 socktype=1 rma=0 wma=0 fma=0 tma=0 inode=13155
process=215/fgfld
...
0.0.0.0:9980->0.0.0.0:0->state=listen err=0 socktype=1 rma=0 wma=0 fma=0 tma=0 inode=5063
process=129/htdocs
0.0.0.0:179->0.0.0.0:0->state=listen err=0 socktype=1 rma=0 wma=0 fma=0 tma=0 inode=10583
process=148/bgpd
... 
```

For more information on incoming and outgoing ports, see the FortiOS Ports guide. 

# IPS and AV engine version

The IPS engine is an important module that processes traffic in policies configured with flow-based inspection, next generation firewall policies, as well as any policies that have IPS and application control defined. Just like its counterpart, the WAD daemon in proxy-based inspection, the IPS engine can invoke other daemons to perform additional processing such as certificate inspection, authentication, and other functions. 

For each FortiOS release, an IPS engine is built into the firmware. You can find information about the IPS engine in its corresponding Release Notes. 

When a FortiGate is configured for automatic FortiGuard updates and has policies configured to use the IPS engine, it downloads new releases of the IPS engine that are available through the FortiGuard Distribution Network. The IPS Engine package released to FortiGuard is unavailable for manual download. 

The FortiGate supports manual upgrade/downgrade of the IPS engine in special cases, such as for troubleshooting or resolving a temporary issue that Technical Support deems necessary. In these cases, Technical Support distributes the IPS engine package. 

Likewise, the AV engine is also built into the FortiOS firmware and available as an automatic update through FortiGuard. You can find information about the AV engine in its corresponding Release Notes. 

Finally, for compatibility information between IPS and AV engines with FortiOS, see IPS Engine and AV Engine Support for FortiOS and FortiAPS 

# print tablesize

You can use the print tablesize command to view a list of the maximum values for your device. The four columns of values provide the following information, respectively: 

1. Maximum number of variables allowed for this object type 

2. Maximum number of objects of this type allowed per virtual domain (VDOM) 

3. System global limit for maximum number of objects of this type 

4. Current total number of objects of this type existing in FortiOS 

A value of 0 indicates that there is no maximum value limit. 

To check the maximum number of variables that you can append to all log messages: 

```txt
print tablesize   
...   
log.setting:custom-log-fields:5000   
... 
```

This means that you can add up to five variables: 

```ruby
config log setting
set custom-log-fields <field_1> <field_2> <field_3> <field_4> <field_5>
end 
```

# To check the external resource table size limit for your device:

In this example, the device has a global limit of 512, a per-VDOM limit of 256, and there are currently no external resources existing in FortiOS. the available memory on the device limits the total number of feeds. 

```txt
print tablesize   
...   
system external -resource: 0 256 512 0   
... 
```

To check the current total number of objects of this type existing in FortiOS: 

```txt
print tablesize system.vdom: 0 0 10 3 systemdatasource: 0 0 0 3 system.timezone: 0 0 0 597 system.accprofile: 0 0 10 5 system.np6xlite: 0 256 512 1 system.vdom-link: 0 0 0 3 
```

# CLI troubleshooting cheat sheet

See CLI troubleshooting cheat sheet. 

# CLI error codes

CLI error codes are shown in the command line if the command execution fails. The message includes a summary, followed by Command fail. Return code -X, where -X is the error code. For example: 

```txt
set test Command parse error before 'test' Command fail. Return code -61 
```

The following table lists common error codes and their descriptions. 

<table><tr><td>Return Code</td><td>Description</td></tr><tr><td>1</td><td>Generic CLI syntax error</td></tr><tr><td>-1</td><td>Invalid length of value.</td></tr><tr><td>-4</td><td>Maximum number of entries has been reached.</td></tr><tr><td>-5</td><td>A duplicate entry already exists.</td></tr><tr><td>-8</td><td>Invalid IP Address.</td></tr><tr><td>-37</td><td>Permission denied.</td></tr><tr><td>-56</td><td>Empty values are not allowed.</td></tr><tr><td>-61</td><td>Input not as expected.</td></tr><tr><td>-160</td><td>CFG_ERGENERIC (common generic configuration error)</td></tr><tr><td>-553</td><td>Name conflicts with an interface, VDOM, switch-interface, zone, or interface name used for hardware switch interfaces.</td></tr><tr><td>-651</td><td>Input value is invalid.</td></tr></table>

# Additional resources

To learn more about FortiGate and FortiOS, and for information about technical issues, refer to the following resources. 

# Fortinet Document Library

Installation Guides, Administration Guides, Quick Start Guides, and other technical documents are available online at the Fortinet Document Library. 

# Release notes

Issues that arise after the technical documentation has been published are often listed in the release notes. The release notes are available in the Fortinet Document Library. 

# Fortinet Video Library

The Fortinet Video Library hosts a collection of videos that provide valuable information about Fortinet products. 

# Fortinet Community

The Fortinet Community provides a place to collaborate, share insights and experiences, and get answers to questions. It incorporates the Fortinet Knowledge Base and technical discussion forums. You can access the Fortinet Community at https://community.fortinet.com. 

# Knowledge Base

The Fortinet Knowledge Base provides access to a variety of articles, white papers, and other documentation that provides technical insight into a range of Fortinet products. You can access the Knowledge Base at https://community.fortinet.com/t5/Knowledge-Base/ct-p/knowledgebase. 

# Fortinet technical discussion forums

The online technical forum allows administrators to contribute to discussions about issues related to their Fortinet products. Searching the forum can help an administrator identify if an issue has been experienced by another user. You can access the support forum at https://community.fortinet.com/t5/Fortinet-Forum/bd-p/fortinet-discussion. 

# Fortinet Training Institute

The Fortinet Training Institute hosts a collection of tutorials and training materials that you can use to increase your knowledge of Fortinet products. You can access these training resources at https://www.fortinet.com/training.html. 

# Fortinet Support

You defined your problem, researched a solution, put together a plan to find the solution, and executed that plan. At this point, if the problem has not been solved, contact Fortinet Support for assistance. 