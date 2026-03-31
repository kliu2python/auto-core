1 logs returned. 

1: date=2022-03-23 time=16:19:37 eventtime=1648077577156255080 tz="-0700" logid="0210008232" type $^ { \ast = }$ "utm" subtype $^ { \prime = }$ "virus" eventtype="fortisandbox" level $=$ "warning" vd="vdom1" policyid $^ { = 1 }$ poluuid="9170ca3e-aade-51ec-772b-1d31f135fe26" policytype $=$ "policy" msg="Blocked by FortiSandbox." action $=$ "blocked" service="HTTP" sessioni $\mathsf { d } { = } 1 6 5 4 5$ srcip=10.1.100.181 dstip=172.16.200.184 srcport=37046 dstport $\mathtt { \_ 8 6 }$ srccountry $\mathbf { \sigma } =$ "Reserved" dstcountry $=$ "Reserved" srcintf="port1" srcintfrole $=$ "undefined" dstintf="port9" dstintfrole $^ { \ast = }$ "undefined" srcuuid $=$ "5b426c60-aade-51ec-f020-b3d334ba18d3" dstuuid="5b426c60- aade-51ec-f020-b3d334ba18d3" proto ${ } = 6$ direction $=$ "incoming" filename="skip_vm.vXE" quarskip $^ { 1 = }$ "File-was-not-quarantined" virus $=$ "Trojan" viruscat $=$ "Unknown" dtype $=$ "fortisandbox" ref="http://www.fortinet.com/ve?vn $\mid =$ Trojan" virusid=0 url $=$ "http://172.16.200.184/sandbox/inline/skip_vm.vXE" profile $=$ "Inline_scan_demo" agent="curl/7.68.0" httpmethod="GET" analyticssubmit $=$ "false" fsaaction="deny" fsaseverity="high-risk" fsaverdict $\mathbf { \lambda } =$ "block" fsafileid ${ } = 0$ fsafiletype $^ { \ast = }$ "exe" crscore=50 craction $\scriptstyle = 2$ crlevel="critical 

# FortiGuard AI-based Inline Malware Prevention Service

Inline scanning is supported when the FortiGate is licensed with the FortiGuard AI-based Inline Malware Prevention Service (IL MPS). It works similar to inline scanning for the FortiSandbox appliance, where the file that is being processed is first checked locally by the FortiGate. If it requires further analysis, the file is sent to the IL MPS for inspection. The file is submitted along with the following, additional information: 

l Device configuration (VDOM, service) 

l Username 

l Device identifiers 

l IP address 

l Suspicious URL 

l Suspicious files 

The file and the above additional information remain in the FortiSandbox where they are evaluated by its multi-layered process leveraging its contained AI model. The information is not shared outside the FortiSandbox service with other large learning models. After the rating of either suspicious or clean is sent back to the FortiGate, the cloud-based service keeps the file, collected information, and derived information based on the retention period of 3 days and 60 days for files rated as Clean and Suspicious, respectively. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/31fd8adcb52d5789b7e0190357c510c5f319a0916d60009897263c2b3408d4c1.jpg)


Inline scanning is supported for FortiSandbox appliances, FortiNDR, and IL MPS. On a FortiGate, only a single inline scanning type can be configured at one time. 

# To configure IL MPS scanning in the GUI:

1. Enable the FortiGate Cloud feature visibility: 

a. Go to System $>$ Feature Visibility. 

b. In the Additional Features section, enable FortiGate Cloud Sandbox. 

c. Click Apply. 

2. Configure the Sandbox Fabric connector: 

a. Go to Security Fabric $>$ Fabric Connectors and double-click the Sandbox card. 

b. In the Settings tab, set the Type to FortiGate Cloud. 

c. Select a Region. 

d. Enable Inline scan. 

e. Click OK. 

3. Configure the antivirus profile: 

a. Go to Security Profiles $>$ AntiVirus and click Create New. 

b. Set the Feature set to Proxy-based. 

c. Enable the protocols to inspect. 

d. Enable Send files to FortiSandbox for inspection. 

e. Set the Scan strategy to Inline, and set the Action to Block. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/21b93e23d6c4b0da34f2896fda299dd91318ebb154a17f7dc6ad1de60d8179a6.jpg)


f. Click OK. 

# To configure IL MPS scanning in the CLI:

1. Disable FortiSandbox appliance and FortiSandbox Cloud: 

```txt
config system fortisandbox  
set status disable  
end 
```

2. Configure FortiGate Cloud Sandbox: 

```txt
execute forticloud-sandbox region   
0 Global   
1 Europe   
2 Japan   
3 US   
Please select cloud sandbox region[0-3]:0 Cloud sandbox region is selected: Global 
```

3. Enable inline scanning for FortiGate Cloud: 

```txt
config system fortiguard set sandbox-region "Global" set sandbox inline-scan enable end 
```

4. Configure the antivirus profile: 

```tcl
config antivirus profile
edit "av"
set feature-set proxy
set fortisandbox-mode inline
config http
    set fortisandbox block
end
config ftp
    set fortisandbox block
end
config imap
    set fortisandbox block
end
config pop3
    set fortisandbox block
end
config smtp
    set fortisandbox block
end
config mapi
    set fortisandbox block
end
config cifs
    set fortisandbox block
end
config ssh
    set fortisandbox block
end
set scan-mode default
next 
```

# To verify that infected files are blocked inline:

1. On a client, open a web browser and download an infected file using HTTP. 

2. The file is held while being scanned by FortiGate Cloud Sandbox. Once FortiGate Cloud Sandbox determines that file's risk level is not tolerated, the FortiGate drops the connection and displays a replacement message that the file cannot be downloaded. 

3. Verify the antivirus log: 

```txt
execute log display  
1 logs found.  
1 logs returned. 
```

```txt
1: date=2022-07-12 time=16:31:26 eventtime=1657668686245018328 tz=-0700" logid="0210008232"
type="utm" subtype="virus" eventtype="fortisandbox" level="warning" vd="vdom1" policyid=1
poluuid="54c06312-01fd-51ed-0db5-10c9586a0c2e" policytype="policy" msg="Blocked by
FortiSandbox."
action="blocked" service="HTTP" sessionid=19934 srcip=10.1.100.191
dstip=172.16.200.194 srcport=51688 dstport=80 srccountry="Reserved" dstcountry="Reserved"
srcintf="port1" srcintfrole="undefined" dstintf="port9" dstintfrole="undefined"
srcuuid="1cb467b6-01fd-51ed-8abf-72abd959c0d0" dstuuid="1cb467b6-01fd-51ed-8abf-72abd959c0d0"
proto=6 direction="incoming" filename="skip_vm.vXE" quarskip="Quarantine-disabled"
virus="Unknown" viruscat="Trojan" dtype="fortisandbox"
ref="http://www.fortinet.com/ve?vn=Unknown" virusid=0
url="http://172.16.200.194/sandbox/inline/skip_vm.vXE" profile="av" agent="curl/7.68.0"
httpmethod="GET" analyticssubmit="false" fsaaction="deny" fsaverdict="block"
fsaseverity="high-risk" fsaffileid=0 fsafsubtype="exe" crscore=50 craction=2 crlevel="critical" 
```

# To verify that infected files are monitored:

1. Edit the antivirus profile to monitor files over HTTP: 

```txt
config antivirus profile  
edit "av"  
set feature-set proxy  
set fortisandbox-mode inline  
config http  
set fortisandbox monitor  
end  
next  
end 
```

2. On a client, open a web browser and download an infected file using HTTP. 

3. Verify the antivirus log: 

```txt
execute log display  
1 logs found.  
1 logs returned. 
```

```txt
1: date=2022-07-12 time=16:34:25 eventtime=1657668865371976563 tz=-0700" logid="0210008233" type="utm" subtype="virus" eventtype="fortisandbox" level="notice" vd="vdom1" policyid=1 poluuid="54c06312-01fd-51ed-0db5-10c9586a0c2e" policytype="policy" msg="Detected by FortiSandbox." action="monitored" service="HTTP" sessionid=20002 srcip=10.1.100.191 dstip=172.16.200.194 srcport=51724 dstport=80 srccountry="Reserved" dstcountry="Reserved" srcintf="port1" srcintfrole="undefined" dstintf="port9" dstintfrole="undefined" srcuuid="1cb467b6-01fd-51ed-8abf-72abd959c0d0" dstuuid="1cb467b6-01fd-51ed-8abf-72abd959c0d0" proto=6 direction="incoming" filename="skip_vm.vXE" quarskip="Quarantine-disabled" virus="Unknown" visucat="Trojan" dtype="fortisandbox" ref="http://www.fortinet.com/ve?vn=Unknown" visuid=0 url="http://172.16.200.194/sandbox/inline/skip_vm.vXE" profile="av" agent="curl/7.68.0" httpmethod="GET" analyticssubmit="false" fsaaction="deny" fsaverdict="block" fsaseverity="high-risk" fsaffileid=0 fsafsubtype="exe" crscore=50 craction=2 crlevel="critical" 
```

# To verify that infected files are blocked inline if a scan timeout occurs:

1. Edit the antivirus profile to block files over HTTP and when there is a scan timeout: 

```txt
config antivirus profile  
edit "av"  
set feature-set proxy  
set fortisandbox-mode inline  
config http  
set fortisandbox block  
end  
set fortisandbox-timeout-action block  
next  
end 
```

2. On a client, open a web browser and download a large ZIP file (clean file). 

3. When the scan timeout occurs, a replacement message appears that The file "zipfile.zip" is still being scanned and will be released once complete. Please try the transfer again in a few minutes. 

4. Verify the antivirus log: 

```txt
execute log display  
1 logs found.  
1 logs returned. 
```

```html
1: date=2022-07-12 time=16:44:51 eventtime=1657669491697816069 tz=-0700" logid="0210008236" type="utm" subtype="virus" eventtype="fortisandbox" level="warning" vd="vdom1" policyid=1 poluuid="54c06312-01fd-51ed-0db5-10c9586a0c2e" policytype="policy" msg="FortiSandbox scan timeout." action="blocked" service="HTTP" sessionid=20258 srcip=10.1.100.191 dstip=172.16.200.194 srcport=51830 dstport=80 srccountry="Reserved" dstcountry="Reserved" srcintf="port1" srcintfrole="undefined" dstintf="port9" dstintfrole="undefined" srcuuid="1cb467b6-01fd-51ed-8abf-72abd959c0d0" dstuuid="1cb467b6-01fd-51ed-8abf-72abd959c0d0" proto=6 direction="incoming" filename="zipfile.zip" quarskip="Quarantine-disabled" url="http://172.16.200.194/sandbox/zipfile.zip" profile="av" agent="curl/7.68.0" httpmethod="GET" analyticssubmit="false" fsaaction="timeout" fsaffileid=0 crscore=50 craction=2 crlevel="critical" 
```

5. After a few minutes, download the ZIP file again. 

6. When the scan is complete on the FortiSandbox side, the file is downloaded and no log is generated because the scan deemed that the file is clean. 

# FortiSandbox scanning error and timeout actions

In this example, the HTTP protocol settings for av-scan and fortisandbox in the AV profile are both set to block. All files traversing HTTP in this configuration are scanned by the AV engine first, and then by FortiSandbox inline scanning for further file analysis. Based on the FortiSandbox results, FortiOS will take the appropriate action. 

Files can be blocked if they contain a scan error or timeout. The scan timeout is configured in FortiSandbox and set to 50 seconds. If the file scan takes longer than 50 seconds, FortiSandbox returns a timeout to the FortiGate, and file is dropped with the current configuration. If a user tries to download the same file again, the cached result is provided by FortiSandbox to the FortiGate based on the previous file scan. 

This example assumes FortiSandbox inline scanning has been configured globally. The FortiGate will block the file if there is an inline scanning error or timeout. 

To configure the antivirus profile to block files if there is an inline scanning error or timeout: 

```tcl
config antivirus profile
edit "av"
set feature-set proxy
set fortisandbox-mode inline
config http
set av-scan block
set fortisandbox block
end
set fortisandbox-error-action block
set fortisandbox-timeout-action block
next
end 
```

If the administrator decides to take more risk and scan all files traversing HTTP, but log or ignore an inline scanning error or timeout, the profile is modified as follows: 

```tcl
config antivirus profile
edit "av"
set fortisandbox-error-action {log-only | ignore}
set fortisandbox-timeout-action {log-only | ignore}
next
end 
```

The AV engine is still used first, followed by FortiSandbox inline scanning. The FortiGate will log or ignore the file if there is an inline scanning error or timeout, and the file is allowed to pass through. 

# Verifying flow-mode FortiSandbox inline scanning for HTTP actions

In the following example, FortiSandbox inline scanning in flow mode is set to block HTTP actions. Downloading a malicious file sample on HTTP is blocked. 

# To block HTTP actions through FortiSandbox inline scanning in flow mode:

1. Configure FortiSandbox inline scanning in flow mode: 

```txt
config antivirus profile  
edit "fsa_inline_flow"  
set fortisandbox-mode inline  
config http  
set fortisandbox block  
end  
next  
end 
```

2. Attempt to download a malicious file sample on HTTP. The action is blocked. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/a1689ac491d39e1a82593efa9e76c8c135428b03a143b6f6a00bc04e13b353ca.jpg)


# 3. View the logs in the GUI:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/d79946485b9ccdefc49175b46974a8df203c55d1d2d1930f1686a9d50a7d4bf4.jpg)


# 4. View the logs in the CLI:

# execute log display 

```txt
1:date=2025-06-09 time=14:24:09 eventtime=1749504249131410853 tz=-0700" logid="0209008220" type="utm" subtype="virus" eventtype="inline-block" level="warning" vd="vdom1" policyid=1 poluuid="be22d3b8-4191-51f0-ec7e-5aadbe2a9737" policytype="policy" msg="Blocked by Inline Block." action="blocked" service="HTTP" sessionid=93035 srcip=10.1.100.252 dstip=172.16.200.194 srcport=56671 dstport=80 srccountry="Reserved" dstcountry="Reserved" srcintf="port1" srcintfrole="undefined" dstintf="port9" dstintfrole="undefined" srcuuid="79ed46d8-4191-51f0-3dd9-dc7cd3922e47" dstuuid="79ed46d8-4191-51f0-3dd9-dc7cd3922e47" proto=6 direction="incoming" filename="skip_vm.vXE" filetype="exe" quarskip="Quarantine-disabled" virus="W32/Generic.AP.41250" visrcat="Unknown" dtype="cached" itype="inline-block" ref="https://fortiguard.com/search?q=W32%2FGeneric.AP.41250" url="http://172.16.200.194/sandbox/inline/skip_vm.vXE" profile="fsa在线流" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:135.0) Gecko/20100101 Firefox/135.0" httpmethod="GET" analyticssubmit="false" icbaction="deny" icbverdict="block"
```

```txt
icbseverity="malicious"  
icbfileid="ab5d58debc11e8c78dac5097267d472927f1d185cb21ffbedd00db9d6049c8d3" icbfiletype="exe"  
crscore=50 craction=2 crlevel="critical" 
```

# Verifying flow-mode FortiSandbox inline scanning for FTP actions

In the following example, FortiSandbox inline scanning in flow mode is set to monitor FTP actions. Uploading a malicious file sample on FTP is monitored. 

# To monitor FTP actions through FortiSandbox inline scanning in flow mode:

1. Configure FortiSandbox inline scanning in flow mode: 

```txt
config antivirus profile  
edit "fsa_flow在线"  
set fortisandbox-mode inline  
config ftp  
set fortisandbox monitor  
end  
next  
end
```

2. Attempt to upload a malicious file sample on FTP. The action is monitored. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/899694e781bdafd1d1ef0a316b3c99a013e0ced56e2abb7342092b9461bd4645.jpg)


3. View the logs: 

# execute log display 

```batch
1: date=2025-06-12 time=16:19:56 eventtime=1749770396462744989 tz=-0700" logid="0209008221" type="utm" subtype="virus" eventtype="inline-block" level="notice" vd="vdom1" policyid=1 poluuid="f820fc12-f07d-51ef-10a7-9ce92adafc22" policytype="policy" msg="Detected by Inline Block." action="monitored" service="FTP" sessionid=1305 srcip=172.16.200.194 dstip=10.1.100.252 srcport=20 dstport=65463 srccountry="Reserved" dstcountry="Reserved" psrcport=65453 pdstport=21 srcintf="port3" srcintfrole="lan" dstintf="port2" dstintfrole="lan" srcuuid="eb7a7402-4489-51ef-4afd-ca286e50ca04" dstuuid="eb7a7402-4489-51ef-4afd-ca286e50ca04" proto=6 direction="incoming" filename="skip_vm.vXE" filetype="exe" quarskip="Quarantine-disabled" virus="W32/Generic.AP.41250" viruscat="NotApplicable" dtype="fortisandbox" itype="inline-block" ref="https://fortiguard.com/search?q=W32%2FGeneric.AP.41250" profile="fsa_flowINLINE" analyticsssubmit="false" icbaction="deny" icbverdict="block" icbseverity="malicious" 
```

```txt
icbfileid="ab5d58debc11e8c78dac5097267d472927f1d185cb21ffbbedd00db9d6049c8d3" icbfiletype="exe" crscore=50 craction=2 crlevel="critical" 
```

# Verifying flow-mode FortiSandbox inline scanning for POP3 actions

In the following example, FortiSandbox inline scanning in flow mode is set to block POP3 actions. Downloading a malicious file sample on POP3 is blocked. 

# To block POP3 actions through FortiSandbox inline scanning in flow mode:

1. Configure FortiSandbox inline scanning in flow mode: 

```txt
config antivirus profile  
edit "fsa_inline_flow"  
set fortisandbox-mode inline  
config pop3  
set fortisandbox block  
end  
next  
end 
```

2. A malicious file is emailed to the client on POP3. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/a9d71d61a894f07ada9b8cd8f5927c68314a18108f6c323b0b3a64b93cfec22a.jpg)


Test Inline block Flow mode POP3l 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/2eb43950643da66512553a62b1d539ed9215df8762a4e6d66afb478d07b5a062.jpg)


The email is blocked. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/7f0d08c0e0377f6f4c555f4d95a8270da7821890e46c32769a6d453611d34d7d.jpg)


# 3. View the logs:


# execute log display


```batch
1: date=2025-06-12 time=17:02:06 eventtime=1749772926320332178 tz=-0700" logid="0209008220"
type="utm" subtype="virus" eventtype="inline-block" level="warning" vd="vdom1" policyid=1
poluuid="f820fc12-f07d-51ef-10a7-9ce92adafc22" policytype="policy" msg="Blocked by Inline
Block." action="blocked" service="POP3S" sessionid=3036 srcip=10.1.100.252
dstip=172.16.200.194 srcport=49642 dstport=110 srccountry="Reserved" dstcountry="Reserved"
srcintf="port2" srcintfrole="lan" dstintf="port3" dstintfrole="lan" srcuuid="eb7a7402-4489-
51ef-4afd-ca286e50ca04" dstuuid="eb7a7402-4489-51ef-4afd-ca286e50ca04" proto=6
direction="incoming" filename="skip_vm.vXE" filetype="exe" quarskip="Quarantine-disabled"
virus="W32/Generic.AP.41250" virucat="Unknown" dtype="fortisandbox" itype="inline-block"
ref="https://fortiguard.com/search?q=W32%2FGeneric.AP.41250" profile="fsa_inline_flow"
from="pc4user1@qq.fortinet.com" to="pc4user2@qq.fortinet.com" messageid="_a9de312a-91a8-3340-
0f2e-4b19f0238e50@qq.fortinet.com>" analyticsssubmit="false" icbaction="deny"
icbverdict="block" icbseverity="malicious"
icbfileid="ab5d58debc11e8c78dac5097267d472927f1d185cb21ffbedd00db9d6049c8d3" icbfiletype="exe"
crscore=50 craction=2 crlevel="critical" 
```

# Using FortiNDR inline scanning with antivirus

FortiNDR can be used with antivirus profiles in proxy inspection mode (flow mode is currently not supported). FortiNDR inspects high-risk files and issues a verdict to the firewall based on how close the file features match those of malware. When enabled, FortiNDR can log, block, ignore, or monitor (allow) the file based on the verdict. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/515be30a46a20117d42177ba95cfaa8eee6f34e2bfaef88a8d95a86b7bc1b2fc.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/8eeff386f34ff030da38f0957c8b00fedf2b63e64200d7e12a49f07ec99385ff.jpg)


A licensed FortiNDR appliance is required to use this feature. Check the FortiNDR release notes for support information. 

# To configure FortiNDR inline inspection with an AV profile:

1. Configure FortiNDR to join a Security Fabric in FortiOS (see Configuring FortiNDR on page 4060). 

2. On the FortiOS, enable inline inspection: 

```txt
config system fortindr set status enable end 
```

3. Configure an antivirus profile to use inline inspection and block detected infections: 

```txt
config antivirus profile edit "av" set feature-set proxy config http set fortindr block end config ftp set fortindr block end config imap set fortindr block end config pop3 set fortindr block end config smtp set fortindr block end config mapi set fortindr block end config nntp set fortindr block end config cifs set fortindr block end config ssh set fortindr block end next end 
```

4. Add the antivirus profile to a firewall policy. When potential infections are blocked by FortiNDR inline inspection, a replacement message appears (see Replacement messages on page 3809 for more information). An infection blocked over HTTP looks similar to the following: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/0fc28b32907837a88d33f08f09324ad9f0f693863d7576ee1f5560c7d1224ac6.jpg)


# High Security Alert

infected with the virus "MSIL/Kryptik.KVHItr" 

http://www.fortinet.com/ve? vn=MSIL%2FKryptik.KVH%21tr 

# Sample log

```html
date=2021-04-29 time=15:12:07 eventtime=1619734327633022960 tz=-0700" logid="0209008221" type="utm" subtype="virus" eventtype="fortindr" level="notice" vd="vdom1" policyid=1 msg="Detected by FortiNDR." action="monitored" service="HTTP" sessionid=13312 srcip=10.1.100.221 dstip=172.16.200.224 srcport=50792 dstport=80 srcinf="wan2" srcinfrole="wan" dstinf="wan1" dstinfrole="wan" proto=6 direction="incoming" filename="detected_samples.zip" quarskip="File-was-not-quarantined" virus="MSIL/Kryptik.KVH!tr" dtype="fortindr" ref="http://www.fortinet.com/ve?vn=MSIL%2FKryptik.KVH%21tr" virusid=0 url="http://172.16.200.224/avengine.ai/detected_samples.zip" profile="av" agent="curl/7.68.0" analyticssubmit="false" crscore=50 craction=2 crlevel="critical" 
```

# FortiNDR inline inspection with other AV inspection methods

The following inspection logic applies when FortiNDR inline inspection is enabled simultaneously with other AV inspection methods. The AV engine inspection and its verdict always takes precedence because of performance. The actual behavior depends on which inspected protocol is used. 

# HTTP, FTP, SSH, and CIFS protocols:

1. AV engine scan; AV database and FortiSandbox database (if applicable). 

a. FortiNDR inline inspection occurs simultaneously. 

2. AV engine machine learning detection for WinPE PUPs (potentially unwanted programs). 

a. FortiNDR inline inspection occurs simultaneously. 

3. Outbreak prevention and external hash list resources. 

a. FortiNDR inline inspection occurs simultaneously. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/12df3ce89b8ee6fc2b93498369772281ec3f82c56954277c563ec54b43b29af9.jpg)


If any AV inspection method returns an infected verdict, the FortiNDR inspection is aborted. 

# POP3, IMAP, SMTP, NNTP, and MAPI protocols:

1. AV engine scan; AV database and FortiSandbox database (if applicable). 

2. AV engine machine learning detection for WinPE PUPs (potentially unwanted programs). 

a. FortiNDR inline inspection occurs simultaneously. 

3. Outbreak prevention and external hash list resources. 

a. FortiNDR inline inspection occurs simultaneously. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/366b9e02c5ed71d3bbd3f164e0c9415624b9a4e62cc93ff68682585b2b252c2c.jpg)


In an AV profile, use set fortindr-error-action {log-only | block | ignore} to configure the action to take if FortiNDR encounters an error. 

# Accepted file types

The following file types are sent to FortiNDR for inline inspection: 

<table><tr><td>7Z</td><td>HTML</td><td>RTF</td></tr><tr><td>ARJ</td><td>JS</td><td>TAR</td></tr><tr><td>BZIP</td><td>LZH</td><td>VBA</td></tr><tr><td>BZIP2</td><td>LZW</td><td>VBS</td></tr><tr><td>CAB</td><td rowspan="2">MS Office documents (XML and non-XML)</td><td>WinPE (EXE)</td></tr><tr><td>ELF</td><td>XZ</td></tr><tr><td>GZIP</td><td>PDF</td><td>ZIP</td></tr><tr><td></td><td>RAR</td><td></td></tr></table>

# Malware external feed from EMS

A FortiGate can pull malware external feeds from FortiClient EMS, which in turn receives malware hashes detected by FortiClients. The malware hash can be used in an antivirus profile when AV scanning is enabled with block or monitor actions. This feature is supported in proxy and flow mode. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/fb49059a182f43ace0464164943877d4756636b015e26bb12c2d7aed23f7f1fd.jpg)


If an external malware blocklist and the FortiGuard outbreak prevention database are also enabled in the antivirus profile, the checking order is: AV local database, EMS external feed, external malware blocklist, FortiGuard outbreak prevention database. If the EMS external feed and external malware blocklist contain the same hash value, then the EMS infection will be reported if both of them are blocked. 

# To configure an EMS external feed in an antivirus profile in the GUI:

1. Enable the EMS external feed: 

a. Go to Security Fabric $>$ Fabric Connectors and double-click the FortiClient EMS card. 

b. Enable EMS external feed for an EMS server. 

c. Configure the other settings if needed (see Configuring FortiClient EMS on page 3995 for more details). 

d. Click OK. 

# 2. Create the antivirus profile:

a. Go to Security Profiles $>$ AntiVirus and click Create New. 

b. In the Virus Outbreak Prevention section, enable Use EMS external feed. 

c. Configure the other settings as needed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/c71f2485a83e8bdfeb1e8b612ab3271e4bd534e39a738af49968372ed6b1a315.jpg)


# d. Click OK.

# To configure an EMS external feed in an antivirus profile in the CLI:

# 1. Enable the EMS external feed:

```txt
config endpoint-control fctems edit 2 set status enable set name "WIN10-EMS" set server "192.168.20.10" set https-port 443 set source-ip 0.0.0.0 set pull-sysinfo enable set pull-vulnerabilities enable set pull-tags enable set pull-malware-has enable unset capabilities set call-timeout 30 set websocket-override disable next end 
```

# 2. Create the antivirus profile:

```txt
config antivirus profile
edit "av"
    config http
        set av-scan block
    end
    config ftp
        set av-scan block
    end
    config imap
        set av-scan block
    end
    config pop3
        set av-scan block
    end
    config smtp
        set av-scan block
    end
    config cifs
        set av-scan block
    end
    set external-blocklist-enable-all enable
    set ems-threat-feed enable
next
end 
```

# Sample log

```txt
execute log filter category utm-virus # execute log display 
```

```txt
1: date=2021-03-19 time=16:06:46 eventtime=1616195207055607417 tz=-0700" logid="0208008217"
type="utm" subtype="virus" eventtype="ems-threat-feed" level="notice" vd="vd1" policyid=1
msg="Detected by EMS threat feed." action="monitored" service="HTTPS" sessionid=1005
srcip=10.1.100.24 dstip=172.16.200.214 srcport=54674 dstport=443 srcinf="port2"
srcintfrole="undefined" dstintf="port1" dstintfrole="undefined" proto=6 direction="incoming"
filename="creditcardSSN.pdf" quarskip="Quarantine-disabled" virus="Email scan" dtype="File Hash"
filehash="22466078c2d52dfd5ebbbd6c4207ddec6ac61aa82f960dc54cfbc83b8eb42ed1" filehashsrc="test"
url="https://172.16.200.214/Hash/creditcardSSN.pdf" profile="av" agent="curl/7.68.0"
analyticssubmit="false" crscore=10 craction=2 crlevel="medium" 
```

```txt
2: date=2021-03-19 time=16:06:13 eventtime=1616195173832494609 tz=-0700" logid="0208008216"
type="utm" subtype="virus" eventtype="ems-threat-feed" level="warning" vd="vd1" policyid=1
msg="Blocked by EMS threat feed."
action="blocked" service="HTTPS" sessionid=898 srcip=10.1.100.24
dstip=172.16.200.214 srcport=54672 dstport=443 srcintf="port2" srcintfrole="undefined"
dstintf="port1" dstintfrole="undefined" proto=6 direction="incoming" filename="BouncingButton.pdf"
quarskip="Quarantine-disabled" virus="Email scan" dtype="File Hash"
filehash="a601431acd5004c37bf8fd02fccfdacbb54b27c8648d1d41ad14fa3eaf8651d3" filehashsrc="test"
url="https://172.16.200.214/Hash/BouncingButton.pdf" profile="av" agent="curl/7.68.0"
analyticssubmit="false" crscore=10 craction=2 crlevel="medium" 
```

# CIFS support

Antivirus scanning on Common Internet File System (CIFS) traffic is supported in flow-based and proxybased inspection. The file filter profile handles the configuration of file filtering on CIFS. The antivirus profile handles the antivirus configuration for CIFS scanning. 

File filtering for CIFS is performed by inspecting the first 4 KB of the file to identify the file's magic number. If a match occurs, CIFS file filtering prevents the CIFS command that contains that file from running. The file filter functions differently for un-encrypted and encrypted CIFS traffic: 

l For un-encrypted CIFS traffic, the standalone file filter works in flow and proxy mode. 

l For encrypted CIFS traffic, the CIFS profile must be enabled in the firewall policy because the SMB server’s credential settings are still be configured in CIFS profile. Using the standalone file filter only works in proxy mode. 

For a CIFS profile to be available for assignment in a policy, the policy must use proxy inspection mode. See Proxy mode inspection on page 2037 for details. Note that in proxy inspection mode, special condition archive files (encrypted, corrupted, mailbomb, and so on) marked by the antivirus engine are blocked automatically. 

Messages that are compressed with LZNT1, LZ77, and LZ77+Huffman algorithms can be scanned in proxy mode. 

# To configure file-type filtering and antivirus scanning on CIFS traffic:

1. Configure a CIFS domain controller on page 2116 

2. Configure a CIFS profile on page 2117 

3. Configure an antivirus profile on page 2119 

# Configure a CIFS domain controller

The domain controller must be configured when CIFS traffic is encrypted. The configuration tells the FortiGate the network location of the domain controller and the superuser credentials. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/ab16817be786b0c8b84a7582038071db8f320f5a12be9215a104340a59a25e09.jpg)


For FortiGate to retrieve the domain information, the user needs to grant Replicating Directory Changes permissions in the Domain Controller (DC). See How to grant the "Replicating Directory Changes" permission for the Microsoft Metadirectory Services ADMA service account for more information. 

# To configure the CIFS domain controller:

```tcl
config user domain-controller  
edit "SERVER_NAME"  
set hostname "host"  
set domain-name "EXAMPLE.COM"  
set username "admin-super"  
set password ***  
set ip 172.16.201.40  
next  
end 
```

# Configure a CIFS profile

To create a CIFS profile, configure the server credential type and create a file filter profile. 

# Set the CIFS server credential type

The CIFS server credential type can be none, credential-replication, or credential-keytab. 

# none

The CIFS profile assumes the CIFS traffic is unencrypted. This is the default value. 

```txt
config firewallprofile-protocol-optionsedit"cifs"config cifsset server-credential-type noneendnextend 
```

# credential-replication

To decrypt CIFS traffic, FortiOS obtains the session key from the domain controller by logging in to the superuser account. The domain controller must be configured. 

```txt
config firewallprofile-protocol-optionsedit"cifs"config cifsset server-credential-type credential-replication setdomain-controller "SERVER_NAME"end next   
end 
```

# Variable

# Description

domain-controller <string> 

The previously configured domain to decrypt CIFS traffic for. 

# credential-keytab

To decrypt CIFS traffic, FortiOS uses a series of keytab values. This method is used when the SMB connection is authenticated by Kerberos. Keytab entries must be configured, and are stored in FortiOS in plaintext. 

```txt
config firewallprofile-protocol-options edit"cifs" config cifs set server-credential-type credential-keytab config server-keytab edit "keytab1" set keytab 
```

```txt
"BQIAAABFAAEAC0VYQU1QTEUuQ09NAAdleGFtCgX1AAAAAVUmAlwBABAILdV5P6NXT8RrTvapcMJQxDYCjRQiD0BzxhwS9h0V gyM" next end end next end 
```

# Variable

# Description

keytab <keytab> 

Base64 encoded keytab file containing the credentials of the server. 

# Configure CIFS file filtering

Multiple rules can be added to a file filter profile. See File filter on page 2346. 

# To configure a file filter for CIFS traffic:

```tcl
config file-filter profile  
edit "cifs"  
set comment "block zip files on unencrypted cifs traffic"  
set feature-set flow  
set replacemsg-group ''  
set log enable  
config rules  
edit "rule1"  
set protocol cifs  
set action block  
set direction any  
set password-protected any  
set file-type zip  
next  
end  
next 
```

<table><tr><td>Variable</td><td>Description</td></tr><tr><td>comment &lt;string&gt;</td><td>A brief comment describing the entry.</td></tr><tr><td>feature-set {flow | proxy}</td><td>Flow or proxy mode feature set (default = flow).</td></tr><tr><td>replacemsg-group &lt;string&gt;</td><td>Replacement message group.</td></tr><tr><td>log {enable | disable}</td><td>Enable/disable file filter logging (default = enable).</td></tr><tr><td>scan-archive-contents [enable | disable]</td><td>Enable/disable scanning of archive contents (default = enable).</td></tr><tr><td>protocol {http ftp smtp imap pop3 mapi cifs ssh}</td><td>Filter based on the specified protocol(s).</td></tr><tr><td>action {log-only | block}</td><td>The action to take for matched files:</td></tr><tr><td></td><td>· log-only: Allow the content and write a log message (default). 
· block: Block the content and write a log message.</td></tr><tr><td>direction {incoming | outgoing | any}</td><td>Match files transmitted in the session's originating (incoming) and/or reply (outgoing) direction (default = any).</td></tr><tr><td>password-protected [yes | any]</td><td>Match only password-protected files (yes) or any file (default = any).</td></tr><tr><td>file-type &lt;file_type&gt;</td><td>The file types to be matched. See Supported file types on page 2353 for details.</td></tr></table>

# Configure an antivirus profile

The antivirus profile handles the antivirus configuration for CIFS scanning. 

# To configure an antivirus profile:

```txt
config antivirus profile edit "av"   
... config cifs set av-scan {disable | block | monitor} set outbreak-prevention {disable | block | monitor} set external-blocklist {disable | block | monitor} set quarantine {enable | disable} set archive-block {encrypted corrupted partiallycorrupted multipart nested mailbomb fileslimit timeout unhandled} set archive-log {encrypted corrupted partiallycorrupted multipart nested mailbomb fileslimit timeout unhandled} set emulator {enable | disable} end next end 
```

<table><tr><td>Variable</td><td>Description</td></tr><tr><td>av-scan</td><td>Enable antivirus scan service: 
• disable: Disable (default). 
• block: Block the virus infected files. 
• monitor: Log the virus infected files.</td></tr><tr><td>outbreak-prevention {disable | block | monitor}</td><td>Enable the virus outbreak prevention service: 
• disable: Disable (default). 
• block: Block the matched files. 
• monitor: Log the matched files.</td></tr><tr><td>external-blocklist {disable | block | monitor}</td><td>Enable the external blocklist: 
• disable: Disable (default).</td></tr><tr><td></td><td>• block: Block the matched files.
• monitor: Log the matched files.</td></tr><tr><td>quarantine {enable | disable}</td><td>Enable/disable quarantine for infected files (default = disable).</td></tr><tr><td>archive-block {encrypted corrupted partiallycorrupted multipart nested mailbomb fileslimit timeout unhandled}</td><td>Select the archive types to block:
• encrypted: Block encrypted archives.
• corrupted: Block corrupted archives.
• partiallycorrupted: Block partially corrupted archives.
• multipart: Block multipart archives.
• nested: Block nested archives.
• mailbomb: Block mail bomb archives.
• fileslimit: Block exceeded archive files limit.
• timeout: Block scan timeout.
• unhandled: Block archives that FortiOS cannot open.</td></tr><tr><td>archive-log {encrypted corrupted partiallycorrupted multipart nested mailbomb fileslimit timeout unhandled}</td><td>Select the archive types to log:
• encrypted: Log encrypted archives.
• corrupted: Log corrupted archives.
• partiallycorrupted: Log partially corrupted archives.
• multipart: Log multipart archives.
• nested: Log nested archives.
• mailbomb: Log mail bomb archives.
• fileslimit: Log exceeded archive files limit.
• timeout: Log scan timeout.
• unhandled: Log archives that FortiOS cannot open.</td></tr><tr><td>emulator {enable | disable}</td><td>Enable/disable the virus emulator (default = enable).</td></tr></table>

# Log samples

File-type detection events generated by CIFS profiles are logged in the utm-file-filter log category. Antivirus detection over the CIFS protocol generates logs in the utm-virus category. See the FortiOS Log Message Reference for more information. 

# Logs generated by CIFS profile file filter:

```txt
date=2024-01-02 time=10:47:30 eventtime=1704221249421998774 tz=-0800" logid="1900064001"
type="utm" subtype="file-filter" eventtype="file-filter" level="notice" vd="root" policyid=1
poluuid="f4fe48a4-938c-51ee-8856-3e84e3b24af4" policytype="policy" sessionid=3985
srcip=13.13.13.13 srcport=49481 country="United States" srcintf="port2" srcintfrole="undefined"
srcuuid="d2f06fda-15e7-51ee-0d22-faaf5170dad2" dstip=104.21.235.207 dstport=443 dstcountry="United
States" dstintf="port1" dstintfrole="undefined" dstuuid="d2f06fda-15e7-51ee-0d22-faaf5170dad2"
proto=6 service="HTTPS" profile="default" direction="incoming" action="log-only"
url="https://png2.cleanpng.com/dy/transparent.png" hostname="png2.cleanpng.com" agent="Mozilla/5.0"
(Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 
```

```html
Safari/537.36" httpmethod="GET" referrerurl="https://www.cleanpng.com/"ulousname="2"  
filename="transparent.png" filesize=803672 filetype="png" msg="File was detected by file filter." 
```

```txt
date=2024-01-02 time=10:52:01 eventtime=1704221520563734347 tz=-0800" logid="1900064000"  
type="utm" subtype="file-filter" eventtype="file-filter" level="warning" vd="root" policyid=1  
poluuid=f4fe48a4-938c-51ee-8856-3e84e3b24af4" policytype="policy" sessionid=4371  
srcip=13.13.13.13 srcport=49639 srccountry="United States" srcinf="port2" srcinfrole="undefined"  
srcuuid="d2f06fda-15e7-51ee-0d22-faaf5170dad2" dstip=104.21.235.207 dstport=443 dstcountry="United States" dstintf="port1" dstintfrole="undefined" dstuuid="d2f06fda-15e7-51ee-0d22-faaf5170dad2"  
proto=6 service="HTTPS" profile="default" direction="incoming" action="blocked"  
url="https://png2.cleanpng.com/dy/realistic.png" hostname="png2.cleanpng.com" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36" httpmethod="GET" referralurl="https://www.cleanpng.com/" rulername="2"  
filename="realistic.png" filesize=3371220 filetype="png" msg="File was blocked by file filter." 
```

# Logs generated by AV profile for infections detected over CIFS:

```html
date=2019-04-09 time=15:19:02 logid="0204008202" type="utm" subtype="virus" eventtype="outbreak-prevention" level="warning" vd="vdom1" eventtime=1554848342519005401 msg="Blocked by Virus Outbreak Prevention service." action="blocked" service="SMB" sessionid=177 srcip=10.1.100.11 dstip=172.16.200.44 srcport=37444 dstport=445 srcintf="wan2" srcintfrole="wan" dstintf="wan1" dstintfrole="wan" policyid=1 proto=6 direction="incoming" filename="outbreak\zhvo_test.com" quarskip="File-was-not-quarantined." virus="503e99fe40ee120c45bc9a30835e7256fff3e46a" dtype="File Hash" filehash="503e99fe40ee120c45bc9a30835e7256fff3e46a" filehashsrc="fortiguard" profile="av" analyticssubmit="false" crscore=50 craction=2 crlevel="critical" 
```

```txt
date=2019-04-09 time=15:18:59 logid="0211008192" type="utm" subtype="virus" eventtype="infected" level="warning" vd="vdom1" eventtime=1554848339909808987 msg="File is infected." action="blocked" service="SMB" sessionid=174 srcip=10.1.100.11 dstip=172.16.200.44 srcport=37442 dstport=445 srcintf="wan2" srcintfrole="wan" dstintf="wan1" dstintfrole="wan" policyid=1 proto=6 direction="incoming" filename="sample\eicar.com" quarskip="File-was-not-quarantined." virus="EICAR_TEST_FILE" dtype="Virus" ref="http://www.fortinet.com/ve?vn=EICAR_TEST_FILE" virusid=2172 profile="av" analyticscksum="275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f" analyticsssubmit="false" crscore=50 craction=2 crlevel="critical" 
```

# Configuration examples

This section includes the following examples: 

l Content disarm and reconstruction on page 2122 

l FortiGuard outbreak prevention on page 2123 

l External malware block list on page 2133 

l Exempt list for files based on individual hash on page 2136 

l Downloading quarantined files in archive format on page 2137 

# Content disarm and reconstruction

In this example, a Microsoft Office document, such as a Microsoft OneNote file, with an embedded hyperlink (that redirects to an external website) is sent to the receiver. When the user receives the file, the hyperlink in the document is deactivated. See Content disarm and reconstruction on page 2068 for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/e41895dbbff063b65f9eaf50796515d7f054b0b3115b13a75b4eb58ad8261374.jpg)


# To configure CDR:

1. Go to Security Profiles $>$ AntiVirus. 

2. Edit an antivirus profile, or create a new one. 

3. Set Feature set to Proxy-based. 

4. Under Inspected Protocols, enable one or more protocols to inspect. 

5. Enable AntiVirus scan. 

6. Under APT Protection Options, enable Content Disarm and Reconstruction. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/d7a2edaaaec7d227775014f91d170b6c01e3fcc8df624a75a2ddb9b879e3ad3a.jpg)


7. Enable Retain original file after CDR, and select a quarantine location from the available options: 

Quarantine locally 

Saves the original document file to disk (if possible) or a connected FortiAnalyzer based on the FortiGate log settings (config log fortianalyzer setting). 

Send to FortiSandbox 

Saves the original document file to a connected FortiSandbox. 

When Retain original file after CDR is disabled, the original document file is discarded. 

8. Click OK. 

9. Go to Log & Report $>$ Security Events to view CDR events in Antivirus logs. 

In the following example, an AntiVirus log file includes a CDR event for an embedded hyperlink in an RTF file. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/31d83b69ecb56218eb9a4290cd425fc52f5a7a9a9bab3dba76852aabb081a41b.jpg)


# To edit the CDR detection parameters:

By default, stripping of all active Microsoft Office and PDF content types are enabled. In this example, stripping macros in Microsoft Office documents will be disabled. 

```tcl
config antivirus profile  
edit av  
    config content-disarm  
    set office-macro disable  
    set detect-only {enable | disable}  
    set cover-page {enable | disable}  
    end  
    next  
end 
```

Where: 

detect-only 

Only detect disarmable files, do not alter content. Disabled by default. 

cover-page 

Attach a cover page to the file's content when the file has been processed by CDR. Enabled by default. 

# FortiGuard outbreak prevention

This example demonstrates how to enable FortiGuard Virus Outbreak Protection Service (VOS). See Virus outbreak prevention on page 2068 for more information. 

# To verify FortiGuard antivirus license information:

1. Go to System $>$ FortiGuard. 

2. In the Subscriptions $>$ Licensed tab, expand the Advanced Malware Protection entitlement section and locate the Virus outbreak prevention with file checksum query entry. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/86441ba8dab3d0ea48b6b139f2c493be7e371dd2ddcc65baca79efbc23bd4a4d.jpg)


3. See the instructions in the video How to Purchase or Renew FortiGuard Services, if required. 

# To enable FortiGuard outbreak prevention:

1. Go to Security Profiles $>$ AntiVirus. 

2. Edit an antivirus profile, or create a new one. 

3. Under Virus Outbreak Prevention, enable Use FortiGuard outbreak prevention database and select Block or Monitor. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/e1a26f297a8cc23cf9a3faefb29628b4df054abe62765d25f6352697e6bec3ac.jpg)


4. Click OK. 

# To verify FortiGuard antivirus license information:

```markdown
# diagnose debug rating Locale : english Service : Web-filter Status : Enable License : Contract Service : Antispam Status : Disable Service : Virus Outbreak Prevention Status : Enable License : Contract --- Server List (Tue Feb 19 16:36:15 2019) --- IP Weight RTT Flags TZ Packets Curr Lost Total Lost 
```

Updated Time 

192.168.100.185 

16:35:55 2019 

-218 

2 DI 

-8 

113 

0 Tue Feb 19 

# To enable all scanunit debug categories:

# diagnose sys scanunit debug all 

Set meta-category: all(0xffffffff) 

Enabled categories(0xffffffff): daemon job quarantine analytics outbreak-prevention dlp antispam file-filter 

# diagnose debug enable 

# su 4739 open 

su 4739 req vfid 1 id 1 ep 0 new request, size 313, policy id 1, policy type 0 

su 4739 req vfid 1 id 1 ep 0 received; ack 1, data type: 0 

su 4739 job 1 request info: 

su 4739 job 1 client 10.1.100.11:39412 server 172.16.200.44:80 

su 4739 job 1 object_name 'zhvo_test.com' 

su 4739 file-typing NOT WANTED options 0x0 file_filter no 

su 4739 enable databases 0b (core mmdb extended) 

su 4739 job 1 begin http scan 

su 4739 scan file 'zhvo_test.com' bytes 68 

su 4739 job 1 outbreak-prevention scan, level 0, filename 'zhvo_test.com' 

su 4739 scan result 0 

su 4739 job 1 end http scan 

su 4739 job 1 inc pending tasks (1) 

su 4739 not wanted for analytics: analytics submission is disabled (m 0 r 0) 

su 4739 job 1 suspend 

su 4739 outbreak-prevention recv error 

su 4739 ftgd avquery id 0 status 1 

su 4739 job 1 outbreak-prevention infected entryid=0 

su 4739 report AVQUERY infection priority 1 

su 4739 insert infection AVQUERY SUCCEEDED loc (nil) off 0 sz 0 at index 0 total infections 1 error 0 

su 4739 job 1 dec pending tasks 0 

su 4739 job 1 send result 

su 4739 job 1 close 

su 4739 outbreak-prevention recv error 

FortiGuard provides several sample files to test the AV configuration on the FortiGate, which are available to download from https://www.fortiguard.com/sample-files. Test the Virus Outbreak Prevention feature by downloading VO Sample file. See Example 3: VO sample file on page 2080. 

# Zero-day malware stream scanning

Zero-day malware stream scanning enables real-time delivery of malware IOCs (Indicators of Compromise) to FortiGate devices using the fortimq daemon and notifications. 

FortiGate automatically maintains an up-to-date malware hash database, removing outdated entries and optimizing performance without manual intervention. 

A FortiSandbox Advanced (FSAC) or FortiSandbox Advanced Plus (FSAP) license is required for FortiGate to receive malware hash updates. 

This topic includes the following information: 

l Enabling fortimq daemon and notifications on page 2126 

l How FortiGate receives malware-hash updates on page 2126 

l Example 1: blocking malicious files on HTTP protocol on page 2128 

l Example 2: monitoring malicious files on MAPI protocol on page 2130 

l Troubleshooting commands on page 2132 

# Enabling fortimq daemon and notifications

The fortimq deamon can be enabled in the CLI and requires the following configuration: 

l FortiGuard Anycast must be enabled. 

l Cloud communications must be enabled. 

l Notifications must be enabled. 

# To enable fortimq daemon in the CLI:

1. Enable fortimq daemon: 

```txt
config system fortiguard set fortiguard-anycast enable end   
config system global set cloud-communication enable   
end 
```

2. Enable notifications: 

```txt
config system fortiguard set subscribe-update notification enable end 
```

3. Confirm FortiGate is connected to fortimq daemon and able to receive messages: 

```txt
diagnose test application fortimq 1   
connection status: connected acct:901713 fqdn:globalfortimq.fortinet.net port:5671 next-channel:2 msg count:46266 attempts:0 
```

# How FortiGate receives malware-hash updates

In this example, FGT_A is configured to use post-transfer scanning to FortiGate Cloud Sandbox to monitor for malware. FGT_B is configured to use zero-day malware stream scanning and receive messages through fortimq daemon. 

This example uses a sample malicious file with the hash value 71e4d6a0cc41d47e49ac0eeb45a26b2afefdd920538078eeda89b0c8f01bf622. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/20f89bdc480b18303d16b37769713ea13f5c4e9b3659d82d90a40d4b9b52673d.jpg)


The user on Client1, downloads a malicious file, and FGT_A submits the file to FortiGate Cloud Sandbox for analysis. FortiGate Cloud Sandbox determines the file is malicious, and sends the verdict to FGT_A. FGT_B also receives the malware-hash update from fortimg daemon. Following is a summary of this process: 

1. FGT_A generates a log for the submission to FortiGate Cloud Sandbox: 

```html
1: date=2025-03-25 time=14:06:39 eventtime=1742936798824763123 tz=-0700" logid="0201009233" type="utm" subtype="virus" eventtype="analytics" level="information" vd="vdom1" policyid=1 poluuid="f820fc12-f07d-51ef-10a7-9ce92adafc22" policytype="policy" msg="File submitted to Sandbox." action="analytics" service="HTTP" sessionid=2176 srcip=10.1.100.201 dstip=192.241.205.137 srcport=33454 dstport=80 srccountry="Reserved" dstcountry="United States" srcintf="port2" srcintfrole="lan" dstintf="port3" dstintfrole="lan" srcuuid="eb7a7402-4489-51ef-4afd-ca286e50ca04" dstuuid="eb7a7402-4489-51ef-4afd-ca286e50ca04" proto=6 direction="incoming" filename="fsa_downloader_1bf622.exe" filetype="exe" url="http://rb3.fmpt.io/downloader/0.21385215657678536" profile="fgt_a_analytics_submit" agent="Wget/1.20.3 (linux-gnu)" httpmethod="GET" analyticscksum="71e4d6a0cc41d47e49ac0eeb45a26b2afefdd920538078eeda89b0c8f01bf622" analyticsssubmit="true" 
```

2. FGT_A receives the verdict from FortiGate Cloud Sandbox: 

```txt
1: date=2025-03-25 time=14:12:13 eventtime=1742937133549596694 tz=-0700" logid="0201009238"
type="utm" subtype="virus" eventtype="analytics" level="notice" vd="vdom1" srcip=10.1.100.201
dstip=192.241.205.137 srcport=33454 dstport=80 action="monitored" service="HTTP"
filename="fsa_downloader_1bf622.exe" fsaverdict="high risk"
analyticscksum="71e4d6a0cc41d47e49ac0eeb45a26b2afefdd920538078eeda89b0c8f01bf622"
dtype="fortisandbox" 
```

3. FGT_B receives the malware-hash update from fortimq daemon within one minute and adds the new value to the scanunit file-has list. 

```txt
# diagnose sys scanunit file hash query sha256  
71e4d6a0cc41d47e49ac0eeb45a26b2afefdd920538078eea89b0c8f01bf622  
0-day malware-stream '71e4d6a0cc41d47e49ac0eeb45a26b2afefdd920538078eea89b0c8f01bf622'  
description 'FSA/RISK_HIGH|FSA3KET320000157|7609597837562012709' 
```

# Example 1: blocking malicious files on HTTP protocol

In this example, zero-day malware stream scanning is enabled on FGT_B and set to block and log malicious files on the HTTP protocol. The configuration includes: 

l Enabling fortimq daemon and notifications. See Enabling fortimq daemon and notifications on page 2126. 

l Configuring an AntiVirus profile to use zero-day malware stream scanning to block malicious files 

# To configure an AntiVirus profile in the GUI:

1. Go to Security Profiles $>$ AntiVirus, and click Create New. 

2. Set the following options: 

l Enter a name, such as block_0_day. 

l Enable AntiVirus scan and select Monitor. 

l Set Feature set to Proxy-based. 

l Enable HTTP. 

l Enable Use 0-day malware stream scanning and select Block. 

l Set the other options as desired. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/6c9aa004f97f3f5c7ba70205af278f20e8c56753e78780995c40933fe3e5b96e.jpg)


3. Click OK to save the profile. 

# To configure an AntiVirus profile in the CLI:

```txt
config antivirus profile edit "block_0_day" set feature-set proxy config http set av-scan monitor set malware-stream block end next   
end 
```

When the user on Client2 attempts to download a malicious file, FGT_B blocks the file and displays the HTTP block replacement message: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/afd497b4d1227575b26b8867e1a160f5ef6674e54e4bbc8ec8a4d0e7ea0041a7.jpg)


# High Security Alert

FGT_B adds the block action to the security event logs: 

l In the GUI, go to Log & Report $>$ Security Events: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/54cc8fbd633ee25f1314c5afc5a42a53bfb8f13bfff7020866220b170d3d596a.jpg)


l In the CLI: 

```html
1: date=2025-03-25 time=14:14:40 eventtime=1742937280529792875 tz=-0700" logid="0210008244" type="utm" subtype="virus" eventtype="0-day-malware-stream" level="warning" vd="vdom1" policyid=1 poluuid="fdd6254c-09a5-51f0-537c-7cbbf7b452fa" policytype="policy" msg="Blocked by 0-day malware stream." action="blocked" service="HTTP" sessionid=5921 srcip=10.1.100.252 dstip=192.241.205.137 srcport=50448 dstport=80 srccountry="Reserved" dstcountry="United States" srcintf="port1" srcintfrole="undefined" dstintf="port9" dstintfrole="undefined" srcuuid="b97d1360-09a5-51f0-7394-2ac219c6ac54" dstuuid="b97d1360-09a5-51f0-7394-2ac219c6ac54" proto=6 direction="incoming" filename="fsa_downloader_1bf622.exe" quarskip="Quarantine-disabled" virus="FSA/RISK_HIGH|FSA3KET320000157|7609597837562012709" viruscat="File Hash" dtype="0-day-malware-stream" itype="0-day-malware-stream" filehash="71e4d6a0cc41d47e49ac0eeb45a26b2afefdd920538078eeda89b0c8f01bf622" url="http://rb3.fmqt.io/downloader/0.21385215657678536" profile="block_0_day" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36 Edg/134.0.0.0" httpmethod="GET" analyticsssubmit="false 
```

# Example 2: monitoring malicious files on MAPI protocol

In this example, zero-day malware stream scanning is enabled on FGT_B and set to monitor and log malicious files on the MAPI protocol. The configuration includes: 

l Enabling fortimq daemon and notifications. See Enabling fortimq daemon and notifications on page 2126. 

l Configuring an AntiVirus profile to use zero-day malware stream scanning and monitor malicious files 

# To configure an AntiVirus profile in the GUI:

1. Go to Security Profiles $>$ AntiVirus, and click Create New. 

2. Set the following options: 

l Enter a name, such as monitor_0_day. 

l Enable AntiVirus scan and select Monitor. 

l Set Feature set to Proxy-based. 

l Enable MAPI. 

l Enable Use 0-day malware stream scanning and select Monitor. 

l Set the other options as desired. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/91cadb28dc6f62034b412b83d045aad9566674b77f830a4b4c6fec95328ae300.jpg)


3. Click OK to save the profile. 


To configure FGT_B in the CLI:


```txt
config antivirus profile  
edit "monitor_0_day"  
set feature-set proxy  
config mapi  
set av-scan monitor  
set malware-stream monitor  
end  
next  
end 
```

When the user on Client2 receives an email through MAPI protocol, FGT_B adds the monitored action to the security event logs: 

l In the GUI, go to Log & Report $>$ Security Events: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/73044f374d2f548b9f262756c625820b7efdcb979a283fe6117a599c3e77994a.jpg)


l In the CLI: 

```txt
1: date=2025-03-25 time=14:53:50 eventtime=1742939630098052082 tz=-0700" logid="0210008245" type="utm" subtype="virus" eventtype="0-day-malware-stream" level="notice" vd="vdom1" policyid=1 poluuid="fdd6254c-09a5-51f0-537c-7cbbf7b452fa" policytype="policy" msg="Detected by 0-day malware stream." action="monitored" service="MAPI" sessionid=6797 srcip=10.1.100.252 dstip=172.16.200.200 srcport=50616 dstport=443 srccountry="Reserved" dstcountry="Reserved" srcintf="port1" srcintfrole="undefined" dstintf="port9" dstintfrole="undefined" srcuuid="b97d1360-09a5-51f0-7394-2ac219c6ac54" dstuuid="b97d1360-09a5-51f0-7394-2ac219c6ac54" proto=6 direction="incoming" filename="malware_STREAM_sample" quarskip="Quarantine-disabled" virus="FSA/RISK_HIGH|FSA3KET320000157|7609597837562012709" viruscat="File Hash" dtype="0-day-malware-stream" itype="0-day-malware-stream" filehash="71e4d6a0cc41d47e49ac0eeb45a26b2afefdd920538078eeda89b0c8f01bf622" profile="block_0_day" from="\\"av_user2@ftntqa.com\" <av_user2@ftntqa.com>" to="\\"Antivirus User1\" <av_user1@ftntqa.com\" sender="\\"av_user2@ftntqa.com\" <av_user2@ftntqa.com\" recipient="\\"Antivirus User1\" <av_user1@ftntqa.com\" subject="test Tue, 25 Mar 2025 21:53:44 +0000" attachment="yes" analyticssubmit="false" 
```

# Troubleshooting commands

The following diagnose commands can be used for troubleshooting: 

```twig
diagnose test application fortimq <level> 
```

<table><tr><td>Level</td><td>Description</td></tr><tr><td>1</td><td>fortimq status</td></tr><tr><td>2</td><td>dump ipc links</td></tr><tr><td>3</td><td>dump bindings</td></tr><tr><td>4</td><td>dump queue info</td></tr><tr><td>5</td><td>dump dns info</td></tr><tr><td>6</td><td>dump state info</td></tr><tr><td>7</td><td>dump timer info</td></tr><tr><td>8</td><td>dump unbound payloads</td></tr><tr><td>9</td><td>dump amqp client errors</td></tr><tr><td>99</td><td>restart fortimq daemon</td></tr></table>

# External malware block list

This example demonstrates creating and implementing an external malware block list. See External malware block list on page 2068 for more information. 

# To create the external block list:

1. Create the malware hash list. 

The malware hash list follows a strict format in order for its contents to be valid. Malware hash signature entries must be separated into each line. A valid signature needs to follow this format: 

```txt
MD5 Entry with hash description  
aa67243f746e5d76f68ec809355ec234 md5_sample1  
# SHA1 Entry with hash description  
a57983cb39e25ab80d7d3dc05695dd0ee0e49766 sha1_sample2  
# SHA256 Entry with hash description  
ae9bc0b4c5639d977d720e4271da06b50f7c60d1e2070e9c75cc59ab30e49379 sha256_sample1  
# Entry without hash description  
0289b0d967cb7b1fb1451339c7b9818a621903090e0020366ab415c549212521  
# Invalid entries  
7688499dc71b932feb126347289c0b8a_md5_sample2  
7614e98badca10b5e2d08f8664c519b7a906fdb5180ea5d04a82fce9796a4b87sha256_sample3 
```

2. Configure the external malware block list source: 

a. Go to Security Fabric $>$ External Connectors and click Create New. 

b. Click Malware Hash. 

c. Configure the settings as needed. The URI must point to the malware hash list on the remote server. 

d. Click OK. 

3. To view entries inside the malware block list on the External Connectors page, hover over the malware hash card and click View Entries. 

# To configure antivirus to use an external block list in the GUI:

1. Go to Security Profiles $>$ AntiVirus and edit the antivirus profile. 

2. In the Virus Outbreak Prevention section, enable Use external malware block list and click Specify. 

3. Click the $^ +$ in the field and select an external feed. 

4. Optionally, enable Quarantine. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/de586703497d6d3dc2fddb778d283f202347676366ff2bbe70eadf269051e47b.jpg)


5. Configure the other settings as needed. 

6. Click OK. 

# To configure antivirus to use an external block list in the CLI:

```txt
config antivirus profile
edit "Demo"
set feature-set proxy
set mobile-malware-db enable
config http
    set av-scan disable
    set outbreak-prevention block
    set external-blocklist block
    set quarantine enable
    set emulator enable
    set content-disarm disable
end
config ftp
    set av-scan disable
    set outbreak-prevention block
    set external-blocklist block
    set quarantine enable
    set emulator enable
end
config imap
    set av-scan monitor 
```

```tcl
set outbreak-prevention block  
set external-blocklist block  
set quarantine enable  
set emulator enable  
set executables default  
set content-disarm disable  
end  
config pop3  
set av-scan monitor  
set outbreak-prevention block  
set external-blocklist block  
set quarantine enable  
set emulator enable  
set executables default  
set content-disarm disable  
end  
config smtp  
set av-scan monitor  
set outbreak-prevention block  
set external-blocklist block  
set quarantine enable  
set emulator enable  
set executables default  
set content-disarm disable  
end  
config mapi  
set av-scan monitor  
set outbreak-prevention block  
set external-blocklist block  
set quarantine enable  
set emulator enable  
set executables default  
end  
config nntp  
set av-scan disable  
set outbreak-prevention disable  
set external-blocklist disable  
set quarantine disable  
set emulator enable  
end  
config cifs  
set av-scan monitor  
set outbreak-prevention block  
set external-blocklist block  
set quarantine enable  
set emulator enable  
end  
config ssh  
set av-scan disable  
set outbreak-prevention disable  
set external-blocklist disable  
set quarantine disable 
```

```txt
set emulator enable end set outbreak-prevention-archive-scan enable set external-blocklist-enable-all disable set external-blocklist "malhash1" set av-virus-log enable set av-block-log enable set extended-log disable set scan-mode default next end 
```

The quarantine setting is configured in each protocol (set quarantine). The malware external feed is also specified (set external-blocklist-enable-all disable) to the external connector, malhash1 (set external-blocklist "malhash1"). 

# To verify the scanunit daemon updated itself with the external hashes:

```ruby
# diagnose sys scanunit malware-list list md5 'aa67243f746e5d76f68ec809355ec234' profile 'malhash1' description 'md5_sample1' sha1 'a57983cb39e25ab80d7d3dc05695dd0ee0e49766' profile 'malhash1' description 'sha1_sample2' sha256 '0289b0d967cb7b1fb1451339c7b9818a621903090e0020366ab415c549212521' profile 'malhash1' description '' sha256 'ae9bc0b4c5639d977d720e4271da06b50f7c60d1e2070e9c75cc59ab30e49379' profile 'malhash1' description 'sha256_sample1' 
```

# Exempt list for files based on individual hash

The antivirus exempt list allows users to exempt known safe files that happen to be incorrectly classified as malicious by the AV signature and AV engine scan. Users can specify file hashes in MD5, SHA1, or SHA256 for matching, which are applied at a per-VDOM level. When matched, the FortiGate ignores the AV scan verdict so that the corresponding UTM behavior defined in the AV profile is not performed. 

```txt
config antivirus exempt-list edit <name> set hash-type {md5 | sha1 | sha256} set hash <string> set status {enable | disable} next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/373d0a01353a841077784fe3ca30a4a802627a15250527b057f7de0f6fe5cc25.jpg)


The exempt list does not apply to results from outbreak prevention, machine learning, FortiNDR, or FortiSandbox inline scans. 

In this example, an antivirus exempt list is configured for the EICAR anti-malware test file. Although the antivirus profile is configured to block HTTP, the client is able to download the file. 

# To configure an antivirus exempt list:

1. Configure the antivirus profile: 

```txt
config antivirus profile  
edit "av"  
set feature-set proxy  
config http  
set av-scan block  
end  
next  
end 
```

2. Configure the antivirus exempt list: 

```txt
config antivirus exempt-list edit "test-cache" set comment "eicar.com" set hash-type md5 set hash "44d88612fea8a8f36de82e1278abb02f" set status enable next end 
```

3. Get a client to access https://www.eicar.com/ and download the anti-malware test file. 

The FortiGate exempts the AV scan verdict and bypasses the file. The client can download the file and no replacement message is displayed. 

# Downloading quarantined files in archive format

The FortiGate can download quarantined files in an archive format (.TGZ) instead of the original raw file. This allows for a more detailed analysis of the quarantined files and reduces the risk of malware infection. 

The FortiGate must have a disk logging capacity or be connected to FortiAnalyzer for logging. 

# To download a quarantined archive file:

1. Ensure that quarantining files is enabled in the AV profile: 

a. Go to Security Profiles $>$ AntiVirus and edit the AV profile. 

b. In the APT Protection Options section, verify that Quarantine is enabled. At least one protocol must be enabled in the AV profile for inspection, and AntiVirus scan must be enabled for the Quarantine option to work. 

2. Go to Log & Report $>$ Security Events and select the AntiVirus card. 

3. Select a log entry and click Details. The Log Details pane opens. 

4. Select the Archived Data tab and click the download icon (in the AntiVirus title bar). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/5a5ad8b3bb066b2a3ad8a464c2b39e338b6406ff2166bb2258023d8e3dd18e70.jpg)


# Web filter

Web filtering feature offers a flexible and effective solution to control and manage internet usage within your organization, tailored to your specific requirements and objectives. It’s a powerful tool for enhancing productivity and maintaining a secure digital environment. This feature has the ability to restrict users from accessing certain websites or Uniform Resource Locators (URLs) by inhibiting the users’ browsers from loading the pages linked to these particular sites onto their devices. 

Web filtering serves as the primary shield against attacks originating from the web. The FortiGuard URL Filtering Service provides comprehensive threat protection to address threats including ransomware, credential-theft, phishing, and other web-borne attacks. It uses AI-driven behavior analysis and correlation to block unknown malicious URLs almost immediately, with near-zero false negatives. The FortiGate’s WAD daemon sends the URLs to FortiGuard in real-time for category determination. 

This section includes information about web filter techniques and configurations: 

l Web filter introduction on page 2138 

l Advanced CLI configuration on page 2169 

l Configuration examples on page 2189 

# Web filter introduction

Web filtering restricts or controls user access to web resources and can be applied to firewall policies using either policy-based or profile-based NGFW mode. 

In FortiOS, there are three main components of web filtering: 

l Web content filter: blocks web pages containing words or patterns that you specify. 

l URL filter: uses URLs and URL patterns to block or exempt web pages from specific sources, or block malicious URLs discovered by FortiSandbox. 

l FortiGuard Web Filtering service: provides many additional categories you can use to filter web traffic. 

These components interact with each other to provide maximum control over what users on your network can view and protect your network from many internet content threats. 

Web filters are applied in the following order: 

1. URL filter 

2. FortiGuard Web Filtering 

3. Web content filter 

4. Web script filter 

5. Antivirus scanning 

FortiOS includes three preloaded web filter profiles: 

l default 

l monitor-all (monitors and logs all URLs visited, flow-based) 

l wifi-default (default configuration for offloading WiFi traffic) 

You can customize these profiles, or you can create your own to manage network user access. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/6e4901681e99d17a69fcb53af3cb341e64b949c709c3699ca957cd1261dc5bcd.jpg)


Some features of this functionality require a subscription to FortiGuard Web Filtering. 

# Web filter techniques

Web filtering is a crucial aspect of cybersecurity, helping organizations protect their digital systems from threats and ensure safe internet usage. A range of techniques and tools are employed to ensure a secure, reliable, and safe digital environment for organizations. 

The following table describes some of the industry standard techniques that are used for Web filtering and if they can be configured in the GUI or CLI. 

<table><tr><td>Technique</td><td>Description</td><td>GUI</td><td>CLI</td></tr><tr><td>URL filtering</td><td>Blocks access to websites based on their URLs. See for more information.</td><td>✓</td><td>✓</td></tr><tr><td>Category-based filtering</td><td>The FortiGuard URL Filtering Service provides comprehensive threat protection to address threats including ransomware, credential-theft, phishing, and other web-borne attacks. See FortiGuard filter on page 2142 for more information.</td><td>✓</td><td>✓</td></tr><tr><td>Image and video filtering</td><td>Remove explicit results, such as sexual content or graphic violence, that a user may encounter when conducting a search through a search engine. See Search engines on page 2153 for more information.</td><td>✓</td><td>✓</td></tr><tr><td>Content filtering</td><td>Block access based on specific keywords or patterns present on a web page. See Web content filter on page 2163 for more information.</td><td>✓</td><td>✓</td></tr><tr><td>Credential phishing</td><td>Scans for corporate credentials submissions to external websites</td><td></td><td>✓</td></tr><tr><td>preventing</td><td>and cross-references those entries with legitimate corporate credentials. See Credential phishing prevention on page 2170 for more information.</td><td></td><td></td></tr><tr><td>Blocklists and allowlists</td><td>Curate lists of prohibited and permitted websites. See FortiGuard category external feed on page 4378 for more information.</td><td>✓</td><td>✓</td></tr><tr><td>Web filter plugin</td><td>Extension that you can install on your web browser to enforce Web Filter rules. See Web browser plugin for HTTPS web filtering in the FortiClient Administration Guide for more information.</td><td>✓</td><td>✓</td></tr><tr><td>Endpoint filtering</td><td>Control and regulate access to websites at the level of individual devices in a network. See Web &amp; Video Filter in the FortiClient Administration Guide for more information.</td><td>✓</td><td>✓</td></tr><tr><td>Websense web filtering service</td><td>Send traffic to the third-party web filtering service for rating and approval checking. See Websense Integrated Services Protocol on page 2178 for more information.</td><td></td><td>✓</td></tr></table>

See Configuring a web filter profile on page 2140 for more information. 

# Configuring a web filter profile

Web filtering restricts or controls user access to web resources and can be applied to firewall policies using either policy-based or profile-based NGFW mode. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/d545cd4cf69597d21bd13054d180a944d618383f4fef1dcb5b89ab2c909ebcd9.jpg)


The feature set setting (proxy or flow) in the web filter profile must match the inspection mode setting (proxy or flow) in the associated firewall policy. For example, a flow-based web filter profile must be used with a flow-based firewall policy. 

An SSL inspection profile (such as the certificate-inspection profile) and a web filter profile must both be selected in the associated firewall policy. See SSL & SSH Inspection on page 2516. 

Some web filter profile options can only be configured in the CLI. See Advanced CLI configuration on page 2169 and the FortiOS CLI Reference for more information. 

# To configure a web filter profile:

1. Go to Security Profiles $>$ Web Filter and click Create New. 

2. Configure the following settings: 

<table><tr><td>Name</td><td>Enter a unique name for the profile.</td></tr><tr><td>Comments</td><td>(Optional) Enter a comment.</td></tr><tr><td>Feature set</td><td>Select the feature set for the profile. The feature set mode must match the inspection mode used in the associated firewall policy.
• Flow-based</td></tr><tr><td></td><td>• Proxy-based
Additional options are available in proxy-based mode and are identified in the GUI with a P icon. See Inspection mode feature comparison on page 2038.
If the Feature set option is not visible, enter the following in the CLI: config system settings
set gui-proxy-inspection enable
end</td></tr><tr><td>FortiGuard Category Based Filter</td><td>Enable to use the category-based filters from FortiGuard. A default action is assigned to each category, and you can change the action. See FortiGuard filter on page 2142.</td></tr><tr><td>Category Usage Quota</td><td>This option is available in proxy-based mode and can be applied to categories set to Monitor, Warning, and Authenticate. See Category usage quota on page 2150.</td></tr><tr><td>Allow users to override blocked categories</td><td>Enable to allow certain users or user groups to override websites blocked by web filtering profiles for a specified length of time. See Web profile override on page 2570.</td></tr><tr><td>Groups that can override</td><td>Select one or more user groups that can override blocked websites. The user group must be specified as the Source in the firewall policies using this profile.</td></tr><tr><td>Profile Name</td><td>Select what web filter profiles can be overridden.</td></tr><tr><td>Switch applies to</td><td>Specify whether the override applies to a User, User Group, or IP address. Alternately select Ask to prompt the user to log in to access the web page.</td></tr><tr><td>Switch duration</td><td>Select Predefined to specify how many days, hours, and minutes to allow the override. Select Ask to prompt the user to specify how long to allow the override.</td></tr><tr><td colspan="2">Search Engines</td></tr><tr><td>Enforce 'Safe Search' on Google, Yahoo!, Bing, Yandex</td><td>Enable to prevent explicit websites and images from appearing in search results. See Safe search on page 2153.</td></tr><tr><td>Restrict YouTube Access</td><td>Enable to filter out potentially mature videos. See Restrict Google account usage to specific domains on page 2168.</td></tr><tr><td>Log all search keywords</td><td>This option is available in proxy-based mode. Enable to log all search phrases. See Log all search keywords on page 2155.</td></tr><tr><td colspan="2">Static URL Filter</td></tr><tr><td>Block invalid URLs</td><td>Enable to block websites when their SSL certificate CN field lacks a valid domain name. See Block invalid URLs on page 2156.</td></tr><tr><td>URL Filter</td><td>Enable to specify URL patterns and an action for FortiGate to take</td></tr><tr><td></td><td>when matching URL patterns are found in traffic. See URL filter on page 2156.</td></tr><tr><td>Block malicious URLs discovered by FortiSandbox</td><td>Enable to block malicious URLs found by FortiSandbox. Requires FortiGate to be connected to a registered FortiSandbox. See Block malicious URLs discovered by FortiSandbox on page 2162.</td></tr><tr><td>Content Filter</td><td>Enable to specify word or patterns to be used to identify and control access to web pages. See Web content filter on page 2163.</td></tr><tr><td colspan="2">Rating Options</td></tr><tr><td>Allow websites when a rating error occurs</td><td>Enable to allow access to websites that return a rating error from the FortiGuard Web Filter service. See Allow websites when a rating error occurs on page 2166.</td></tr><tr><td>Rate URLs by domain and IP address</td><td>Enable for FortiGate to always send both the URL domain name and the TCP/IP packet's IP address (except for private IP addresses) to FortiGuard for rating. See Rate URLs by domain and IP address on page 2167.</td></tr><tr><td colspan="2">Proxy Options</td></tr><tr><td>Restrict Google account usage to specific domains</td><td>This option is available in proxy-based mode. Enable to block access to certain Google accounts and services. See Restrict Google account usage to specific domains on page 2168.</td></tr><tr><td>HTTP POST Action</td><td>Enable to specify how to handle HTTP POST traffic. See HTTP POST action on page 2168.</td></tr><tr><td>Remove Java Applets</td><td>This option is available in proxy-based mode. Enable to remove Java applets from web traffic. See Remove Java applets, ActiveX, and cookies on page 2169.</td></tr><tr><td>Remove ActiveX</td><td>This option is available in proxy-based mode. Enable to remove ActiveX from web traffic. See Remove Java applets, ActiveX, and cookies on page 2169.</td></tr><tr><td>Remove Cookies</td><td>Enable to remove cookies from web traffic. See Remove Java applets, ActiveX, and cookies on page 2169.</td></tr></table>

# 3. Click OK.

# FortiGuard filter

The FortiGuard filter enhances the web filter features by sorting billions of web pages into a wide range of categories that users can allow or block. 

The FortiGuard Web Filtering service includes over 45 million individual website ratings that apply to more than two billion pages. When the FortiGuard filter is enabled in a web filter profile and applied to firewall policies, if a request for a web page appears in traffic controlled by one of the firewall policies, the URL is sent to the nearest FortiGuard server. The URL category or rating is returned. If the category is blocked, the FortiGate shows a replacement message in place of the requested page. If the category is not blocked, the page request is sent to the requested URL as normal. 

To use this service, you must have a valid FortiGuard license. 

The following actions are available: 

<table><tr><td>FortiGuard web filter action</td><td>Description</td></tr><tr><td>Allow</td><td>Permit access to the sites in the category.</td></tr><tr><td>Monitor</td><td>Permit and log access to sites in the category. User quotas can be enabled for this option (see Category usage quota on page 2150).</td></tr><tr><td>Block</td><td>Prevent access to the sites in the category. Users trying to access a blocked site see a replacement message indicating the site is blocked.</td></tr><tr><td>Warning</td><td>Display a message to the user allowing them to continue if they choose.</td></tr><tr><td>Authentication</td><td>Require the user to authenticate with the FortiGate before allowing access to the category or category group.</td></tr><tr><td>Disable</td><td>Remove the category from the from the web filter profile. This option is only available for local or remote categories from the right-click menu.</td></tr></table>

# FortiGuard web filter categories

FortiGuard has many web filter categories, including two local categories and a special remote category. Refer to the following table for more information: 

<table><tr><td>FortiGuard web filter category</td><td>Where to find more information</td></tr><tr><td>All URL categories</td><td>See Web Filter Categories.</td></tr><tr><td>Local categories</td><td>See Web rating override on page 2559.</td></tr><tr><td>Remote category</td><td>See External feeds on page 4364.</td></tr></table>

The priority of categories is local category $>$ external category $>$ FortiGuard built-in category. If a URL is configured as a local category, it only follows the behavior of the local category and not the external or FortiGuard built-in category. 

# Blocking a web category

The following example shows how to block a website based on its category. The Information Technology category (category 52) will be blocked. 

# To block a category in the GUI:

1. Go to Security Profiles $>$ Web Filter and click Create New, or edit an existing profile. 

2. In the FortiGuard category based filter section, select Information Technology, then click Block. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/84aaab8ba0666de7f3e4c9f35de07b47cb52fad6e15e7878b0b56e5de87884c3.jpg)


3. Configure the remaining settings as needed. 

4. Click OK. 

# To block a category in the CLI:

```txt
config webfilter profile  
edit "webfilter"  
config ftgd-wf  
unset options  
config filters  
edit 1  
set category 52  
set action block  
next  
end  
end  
next 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/9382d63cf595395a570e6802e2a9c3806461642f02e93d073d6dc010c25a414b.jpg)


You can use the get webfilter categories command to determine the web filtering category that corresponds to a given category ID. 

# To verify that the category is blocked:

1. Go to a website that belongs to the blocked category, such as www.fortinet.com. The page should be blocked and display a replacement message. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/33cf473df96dd93cb47267bb9466047e59127e7af8a12546fcefbea4e4ade73b.jpg)



FortiGuard Intrusion Prevention - Access Blocked


Web Page Blocked 

You have tried to access a web page that is in violation of your Internet usage policy. 

https://www.fortinet.com/ 

To have the rating of this web page re-evaluated please click here 

# To view the log of a blocked website in the GUI:

1. Go to Log & Report $>$ Security Events. 

2. Click the Web Filter card name. 

3. Select an entry with blocked in the Action column and click Details. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/95e6df2453ef5d7be330dd24fea5864cb7e7a91f3153b6b08764f222d5cb2a8e.jpg)


4. 

# To view the log of a blocked website in the CLI:

# execute log filter category utm-webfilter 

# execute log display 

4: date=2023-08-08 time=13:25:31 eventtime=1691526331836645153 tz="-0700" logid $=$ "0316013056" type="utm" subtype $=$ "webfilter" eventtype="ftgd_blk" level $=$ "warning" vd="root" policyid=1 poluuid="4a4b9d00-e471-51ed-71ec-c1a3bc8f773c" policytype $=$ "policy" sessionid=254529 srcip $^ { = 1 }$ .1.1.2 srcport=60836 srccountry $\mathbf { \bar { \mathbf { \Lambda } } } =$ "Australia" srcintf="internal7" srcintfrole $=$ "lan" srcuuid $=$ "45eec070-e471- 51ed-4b1c-930f37c5d882" dstip=44.240.173.227 dstport $= 4 4 3$ dstcountry="United States" dstintf="wan1" dstintfrole $=$ "wan" dstuuid="45eec070-e471-51ed-4b1c-930f37c5d882" proto ${ } = 6$ service $=$ "HTTPS" hostname $=$ "www.fortinet.com" profile $=$ "default" action="blocked" reqtype $=$ "direct" 

url="https://www.fortinet.com/" sentbyte $^ { 1 = 5 1 7 }$ rcvdbyte ${ } = 0$ direction $=$ "outgoing" msg="URL belongs to a denied category in policy" ratemethod $=$ "domain" cat $= 5 2$ catdesc="Information Technology" 

# Allowing users to override blocked categories

There is an option to allow users with valid credentials to override blocked categories. 

# To allow users to override blocked categories in the GUI:

1. Go to Security Profiles $>$ Web Filter and click Create New, or edit an existing profile. 

2. Enable Allow users to override blocked categories. 

3. Enter information in the following fields: 

<table><tr><td>Groups that can override</td><td>Add the user group that will be allowed to override.</td></tr><tr><td>Profile Name</td><td>Add the web filter profile the overridden group will use. This cannot be the same profile as its own.</td></tr><tr><td>Switch applies to</td><td>Select User, User Groups, IP, or Ask.</td></tr><tr><td>Switch Duration</td><td>Select either Predefined to specify a duration, or Ask for user input.</td></tr></table>

4. Configure the other settings as needed. 

<table><tr><td colspan="6">Edit Web Filter Profile</td></tr><tr><td colspan="6">Allow users to override blocked categories</td></tr><tr><td colspan="6">Groups that can override radius_group +</td></tr><tr><td>Profile Name</td><td>web</td><td colspan="4">webfilter +</td></tr><tr><td>Switch applies to</td><td>User</td><td>User Groups</td><td>IP</td><td>Ask</td><td></td></tr><tr><td colspan="6">The original user or group must be specified as the &#x27;Source&#x27; in firewall policies using this profile</td></tr><tr><td rowspan="2">Switch Duration</td><td>Predefined</td><td>Ask</td><td></td><td></td><td></td></tr><tr><td>0</td><td>day(s)</td><td>0</td><td>hour(s)</td><td>15 minute(s)</td></tr><tr><td colspan="6">OK Cancel</td></tr></table>

5. Click OK. 

# To allow users to override blocked categories in the CLI:

```txt
config webfilter profile edit "webfilter" set ovrd-perm bannedword-override urlfilter-override fortiguard-wf-override contenttypecheck-override config override set ovrd-user-group "radius_group" set profile "webfilter" end config ftgd-wf unset options end next   
end 
```

# Issuing a warning on a web category

The following example shows how to issue a warning when a user visits a website in a specific category (Information Technology, category 52). 

# To configure a warning for a category in the GUI:

1. Go to Security Profiles $>$ Web Filter and click Create New, or edit an existing profile. 

2. In the FortiGuard category based filter section, select Information Technology, then click Warning. 

3. Set the Warning Interval, then click OK. 

The warning interval is the amount of time until the warning appears again after the user proceeds past it. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/380b617d9f11b7cf08ceb53718a962fcd43be29f514afdfc9e051e99c2ce2366.jpg)


4. Configure the remaining settings as needed. 

5. Click OK. 


To configure a warning for a category in the CLI:


```tcl
config webfilter profile  
edit "webfilter"  
config ftgd-wf  
unset options  
config filters  
edit 1  
set category 52  
set action warning  
next  
end  
end  
next 
```

# To verify that the warning works:

1. Go to a website that belongs to the category, such as www.fortinet.com. 

2. On the warning page, click Proceed or Go Back. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/d74dc18c7dee2a99afd4619af835f3078f26275d2d874ea0e85fd84a37b69b2a.jpg)



FortiGuard Intrusion Prevention - Access Blocked


Web Page Blocked 

Internet usage policy. 

https://www.fortinet.com/ 

To have the rating of this web page re-evaluated please click here 

Proceed 

Go Back 

# Authenticating a web category

The following example shows how to authenticate a website based on its category (Information Technology, category 52). 

# To authenticate a category in the GUI:

1. Go to Security Profiles $>$ Web Filter and edit or create a new web filter profile. 

2. In the FortiGuard category based filter section, select Information Technology, then click Authenticate. 

3. Set the Warning Interval and select one or more user groups, then click OK. 

4. Configure the remaining settings as needed. 

5. Click OK. 

# To authenticate a category in the CLI:

```txt
config webfilter profile  
edit "webfilter"  
config ftgd-wf  
unset options  
config filters  
edit 1  
set category 52  
set action authenticate  
set auth-usr-grp "local_group"  
next  
end  
end  
next 
```

# To verify that you have configured authentication:

1. Go to a website that belongs to the category, such as www.fortinet.com. 

2. On the warning page, click Proceed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/d2247a0f9eaaf16347529c55b2f712eac719fb261bb628c1e3f6ef1bb9996762.jpg)


# FortiGuard Intrusion Prevention

# - Access Blocked

Web Page Blocked 

Internet usage policy. 

https://www.fortinet.com/ 

To have the rating of this web page re-evaluated please click here 

Proceed 

Go Back 

3. Enter the username and password for the configured user group, then click Continue. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/f07fa5297165586c3e1b0832b764152ed7159007c3adf45dc630315d1af7028b.jpg)


# FortiGuard Intrusion Prevention

# - Access Blocked

Web Filter Block Override 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/8f9f705753efd917f32378d206f88bb123081f31226799b5aa1e7979173696aa.jpg)


Continue 

# Customizing the replacement message page

When the category action is Block, Warning, or Authenticate, you can customize the replacement message page that a user sees. 

# To customize the replacement message page:

1. Go to Security Profiles $>$ Web Filter and edit or create a new web filter profile. 

2. In the FortiGuard category based filter section, right-click on a category and select Customize. 

3. Select a Replacement Message Group. See Replacement message groups on page 3812 for details. 

4. Optionally, click Edit FortiGuard Block Page or Edit FortiGuard Warning Page to make modifications. 

5. Click Save. 

6. Configure the remaining settings as needed. 

7. Click OK. 

# Customizing the CA certificate

When accessing a HTTPS webpage, in order to intercept the connection and perform an override, warning, or authentication, the connection must be proxied and the warning and/or authentication page must be signed with FortiGate’s CA certificate. The client accessing the page must trust the CA in order to avoid certificate errors while browsing. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/a53cfbbbc501abfacdbd5856103d20276aa202c349b8abbe7c9f709f3da80461.jpg)


When applying the web filter profile to a firewall policy, an SSL inspection profile must also be selected. 

# To apply a custom certificate to the SSL inspection profile in the GUI:

1. Go to Security Profiles $>$ SSL/SSH Inspection and click Create New, or edit an existing profile. 

2. Under SSL Inspection Options, set CA certificate to the desired custom CA certificate. 

3. Click OK. 

4. On the client endpoints, ensure this custom CA is trusted. 

# To apply a custom certificate to the SSL inspection profile in the CLI:

config firewallssl-ssh-profileedit<name>set caname <custom_CA_certificat $\gimel$ nextend 

# Category usage quota

In addition to using category and classification blocks and overrides to limit user access to URLs, you can set a daily quota by category, category group, or classification. Quotas allow access for a specified length of time or a specific bandwidth, and are calculated separately for each user. Quotas are reset daily at midnight. 

Quotas can be set for the Monitor, Warning, or Authenticate actions. Once the quota is reached, the traffic is blocked and the replacement message page displays. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/4eb497b2c178eb635008f0bd0b21c34c944f0ee473df2f41dfc5453e611d7639.jpg)


Quotas are only available in proxy-based inspection mode. 

# Configuring a quota

The following example shows how to set a time quota for the education category (category 30). 

# To configure a quota in the GUI:

1. Go to Security Profiles $>$ Web Filter and click Create New, or edit an existing profile. 

2. For Feature set, select Proxy-based. 

3. In the FortiGuard category based filter section, scroll to the General Interest - Personal and click the $^ +$ t o expand the section. 

4. Select Education, then click Monitor. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/4adb73d229ac73a7c9712d3ae285642b4970d067c634b98493c28abf8cb2bb0e.jpg)


5. In the Category Usage Quota section, click Create New. 

The New/Edit Quota pane opens. 

6. In the Category field, select Education. 

7. For the Quota Type, select Time and set the Total quota to 5 minutes. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/060901dc5837342dc468170c34bc9b8113fb7fe6c37ed4cbcf40fb01e10696a5.jpg)


8. Click OK. The entry appears in the table. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/edffd20ec3b6dadbd31438e629724308696163a5702b69874b7e800b561d8310.jpg)


9. Configure the other settings as needed. 

10. Click OK. 

# To configure a quota in the CLI:

```tcl
config webfilter profile  
edit "webfilter"  
config ftgd-wf  
unset options  
config filters  
edit 1  
set category 30  
next  
end  
config quota  
edit 1  
set category 30  
set type time  
set duration 5m  
next  
end  
end  
next 
```

# To verify the quota usage:

1. Go to a website that belongs to the education category, such https://www.harvard.edu/. You can view websites in that category at the moment. 

2. In FortiOS, go to Dashboard $>$ FortiGuard Quota Monitor to check the used and remaining time. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/bd458bff4a3900e86c116702b6ca4136bd5147e732ea4c791498d7f674268aa6.jpg)


3. When the quota reaches its limit, traffic is blocked and the replacement page displays. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/99f5c890f15b9883d440441939e7fe06a8bc042d9e3d87437098031371aee40e.jpg)


# FortiGuard Intrusion Prevention

# - Access Blocked

Web Page Blocked 

To have the rating of this web page re-evaluated please click here 

# Search engines

This topic gives examples of the following advanced filter features: 

l Safe search on page 2153 

l Restrict YouTube and Vimeo access on page 2154 

l Log all search keywords on page 2155 

# Safe search

This setting applies to popular search sites and prevents explicit websites and images from appearing in search results. 

The supported search sites are: 

l Google 

l Yahoo 

l Bing 

l Yandex 

# To enable safe search in the GUI:

1. Go to Security Profiles $>$ Web Filter and click Create New, or edit an existing profile. 

2. In the Search Engines section, enable Enforce 'Safe Search' on Google, Yahoo!, Bing, Yandex. 

Search Engines 

Enforce 'Safe Search' on Google, Yahoo!, Bing,Yandex O 

Restrict YouTube Access 

3. Click OK. 

# To enable safe search in the CLI:

```ruby
config webfilter profile edit "webfilter" config web set safe-search url header end next   
end 
```

# Restrict YouTube and Vimeo access

The Restrict YouTube access setting in the video filter profile adds the HTTP header YouTube-Restrict: Strict or YouTube-Restrict: Moderate into the HTTP request when enabled. When YouTube reads this header, it applies the appropriate content restriction based on the selected mode. YouTube Restricted Mode is an optional setting that filters out potentially mature videos while leaving a large number of videos still available (see Restrict YouTube content available to users and Manage your organization's YouTube settings for more information). Google defines the restricted YouTube access modes as follows: 

l Strict Restricted YouTube access: this setting is the most restrictive. Strict Restricted Mode does not block all videos, but works as a filter to screen out many videos based on an automated system, while leaving some videos still available for viewing. 

l Moderate Restricted YouTube access: this setting is similar to Strict Restricted Mode but makes a much larger collection of videos available. 

# To restrict YouTube access in the GUI:

1. Go to Security Profiles $>$ Web Filter and click Create New, or edit an existing profile. 

2. In the Search Engines section, enable Enforce 'Safe Search' on Google, Yahoo!, Bing, Yandex to display the Restrict YouTube Access option. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/f2b101f561142b42abccd1209c4003f4e9cb7cfa360ac0897a60f785a3d6e4db.jpg)


Search Engines 

Enforce 'Safe Search'on Google,Yahoo!, Bing, Yandex O 

When safe-search is set to header in the CLI, the Restrict YouTube Access option is visible in the GUI. 

3. Enable Restrict YouTube Access and select either Strict or Moderate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/c6ca66915787b767b5056d3ca70e550274626b18e7f7dd28662c2acc5005a8f6.jpg)


Search Engines 

Enforce 'Safe Search'on Google,Yahoo!, Bing,Yandex 

Restrict YouTube Access 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/311ff967053156027972c0b929c8c1696be42ef949860ba85d94e819ee4dc349.jpg)


StrictModerate 

4. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/c2e9579c690150e8e19e7a5020ec67a8739dec5cb72704aec4972a98e811863a.jpg)


It is recommended to set safe-search to url and header because some search engines, such as Google, use the URL, and other search engines, such as Bing, use the header. 

When you enable Enforce 'Safe Search' on Google, Yahoo!, Bing, Yandex in the GUI, safe-search is set to url header in the CLI. 

# To restrict YouTube access in the CLI:

```ruby
config webfilter profile edit <name> config web set safe-search url header set youtube-restrict {none | strict | moderate} end next   
end 
```

The file filter profile includes a setting to restrict Vimeo access, which can only be configured in the CLI. 

# To restrict Vimeo access:

```txt
config webfilter profile  
edit <name>  
    config web  
    set safe-search url header  
    set mimeo-restrict {7 | 134}  
    end  
    next  
end 
```

```txt
vimeo-restrict{7|134} Set the Vimeo restriction: 7:do not show mature content 134:do not show unrated and mature content 
```

# Log all search keywords

Use this setting to log all search phrases. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/14a04da8ff6d7deb9a75a63154ad5237e271cf1dc55394bff2a0077564402866.jpg)


This filter is only available in proxy-based inspection mode. 

# To enable logging search keywords in the GUI:

1. Go to Security Profiles $>$ Web Filter and click Create New, or edit an existing profile. 

2. In the Search Engines section, enable Log all search keywords. 

3. Click OK. 

# To enable logging search keywords in the CLI:

```txt
config webfilter profile edit "webfilter" config web set log-search enable 
```

```txt
end next end 
```

# Static URL filter

This topic gives examples of the following advanced filter features: 

l Block invalid URLs on page 2156 

l URL filter on page 2156 

l Disabling simple type URL filter from blocking subdomains on page 2162 

l Block malicious URLs discovered by FortiSandbox on page 2162 

l Web content filter on page 2163 

# Block invalid URLs

Use this setting to block websites when their SSL certificate CN field does not contain a valid domain name. 

This option also blocks URLs that contains spaces. If there is a space in the URL, it must be written as $\% 20$ in the URL path. 

# To block invalid URLs in the GUI:

1. Go to Security Profiles $>$ Web Filter and click Create New, or edit an existing profile. 

2. In the Static URL Filter section, enable Block invalid URLs . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/e85408df87d1fbdcac8c56dd9df40944389f8926a2dd97178e4aec1180cee2c7.jpg)


3. Click OK. 

# To block invalid URLs in the CLI:

```txt
config webfilter profile edit "webfilter" set options block invalid-url next end 
```

# URL filter

The URL filter uses specific URLs with patterns containing text and regular expressions so the FortiGate can process the traffic based on the filter action (exempt, block, allow, monitor) and web pages that match the criteria. Once a URL filter is configured, it can be applied to a firewall policy. 

The following filter types are available: 

<table><tr><td>URL filter type</td><td>Description</td></tr><tr><td>Simple</td><td>The FortiGate tries to strictly match the full context. For example, if you enter www.facebook.com in the URL field, it only matches traffic with www.facebook.com. It won&#x27;t match facebook.com or message.facebook.com. One exception is subdomains. For example, if you specify slack.com in the URL field, this will match hooks Slack.com as well. When the FortiGate finds a match, it performs the selected URL action.</td></tr><tr><td>Regular expression/ wildcard</td><td>The FortiGate tries to match the pattern based on the rules of regular expressions or wildcards. For example, if you enter *fa* in the URL field, it matches all the content that has fa such as www.facebook.com, message.facebook.com, fast.com, and so on. When the FortiGate finds a match, it performs the selected URL action.</td></tr></table>

For more information, see the URL Filter expressions technical tip in the Knowledge Base. 

The following actions are available: 

<table><tr><td>URL filter action</td><td>Description</td></tr><tr><td>Exempt</td><td>The traffic is allowed to bypass the remaining FortiGuard web filters, web content filters, web script filters, antivirus scanning, and DLP proxy operations.</td></tr><tr><td>Block</td><td>The FortiGate denies or blocks attempts to access any URL that matches the URL pattern. A replacement message is displayed.</td></tr><tr><td>Allow</td><td>The traffic is passed to the remaining FortiGuard web filters, web content filters, web script filters, antivirus proxy operations, and DLP proxy operations. If the URL does not appear in the URL list, the traffic is permitted.</td></tr><tr><td>Monitor</td><td>The traffic is processed the same way as the Allow action. For the Monitor action, a log message is generated each time a matching traffic pattern is established.</td></tr></table>

The exempt URL filter action can be configured to bypass all or certain scanning and filtering operations. This setting can only be configured in the CLI. 

If the action is set to exempt, use set exempt to select the scanning and filtering operations that exempt URLs skip. 

```txt
config webfilter urlfilter edit <id> config entries edit <id> set action exempt set exempt {av web-content activex-java-cookie dlp fortiguard range-block pass antiphish all} next end next end 
```

<table><tr><td>Option</td><td>Description</td></tr><tr><td>av</td><td>Antivirus scanning</td></tr><tr><td>web-content</td><td>Web filter content matching</td></tr><tr><td>activex-java-cookie</td><td>ActiveX, Java, and cookie filtering</td></tr><tr><td>dlp</td><td>DLP scanning</td></tr><tr><td>fortiguard</td><td>FortiGuard web filtering</td></tr><tr><td>range-block</td><td>Range block feature</td></tr><tr><td>pass</td><td>Pass single connection from all</td></tr><tr><td>antiphish</td><td>Antiphish credential checking</td></tr><tr><td>all</td><td>Exempt from all scanning and filtering operations listed above</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/6dcf27d3ccf1462f6a85d213079f52ab7ea1d245d88ffe4735bad84cc897ac0b.jpg)


These exempt options are not visible in the GUI. Setting the URL filter Action to Exempt will exempt URLs from all security profiles. 

In the following example, a URL filter will be created to block the facebook.com URL using a wildcard. 

# To create a URL filter for Facebook in the GUI:

1. Go to Security Profiles $>$ Web Filter and click Create New, or edit an existing profile. 

2. In the Static URL Filter section, enable URL Filter. 

3. Click Create New. The New URL Filter pane opens. 

4. For URL, enter *facebook.com, for Type, select Wildcard, and for Action, select Block. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/fb7e6d1a31f9d868bfb359531f71448564590d87403594e9b7762cda15fc1673.jpg)


5. Click OK. The entry appears in the table. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/84bc4338cad498544f6b81a38dae55a961e238cc197a29510da29a6ad2454a1d.jpg)


6. Configure the other settings as needed. 

7. Click OK. 

# To apply the web filter profile to a firewall policy in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Edit a policy, or create a new one. 

3. In the Security Profiles section, enable Web Filter and select the profile that you created. 

4. Set SSL Inspection to certificate-inspection. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/185126dd2b91a4bdb7459001c86c2dd81e6a02be52b63ef264e830eaaf9b7627.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/5415d094b3f06f92f4109bab4ec7300174e0dd7d4710733b2219b14af15a8cfd.jpg)


The no-inspection profile does not perform SSL inspection, so it should not be selected with other UTM profiles. 

5. Configure the other settings as needed. 

6. Click OK. 

# To create a URL filter for Facebook in the CLI:

```txt
config webfilter urlfilter edit 1 set name "webfilter" config entries edit 1 
```

```txt
seturl"*facebook.com" settype wildcard setaction block next end next end 
```


To apply the URL filter to a web filter profile in the CLI:


```txt
config webfilter profile  
edit "webfilter"  
config web  
set urlfilter-table 1  
end  
config ftgd-wf  
...  
end  
next  
end 
```


To apply the web filter profile to a firewall policy in the CLI:


```tcl
config firewall policy  
edit 1  
set name"WF"  
set srcintf"wan2"  
set dstintf"wan1"  
set srcaddr"all"  
set dstaddr"all"  
set action accept  
set schedule"always"  
set service"ALL"  
set utm-status enable  
set inspection-mode proxy  
set logtraffic all  
set webfilter-profile "webfilter"  
set ssl-ssh-profile "certificate-inspection"  
set nat enable  
next  
end 
```

Verify the URL filter results by going to a blocked website. For example, when you go to the Facebook website, the replacement message appears: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/dddec2aa82f10dc915f6b14e1f6741a60e11f7b5614d984ac57c290e4a119dd3.jpg)


# FortiGuard Intrusion Prevention

# - Access Blocked

Web Page Blocked 

The page you have requested has been blocked because the URL is banned. 

https://www.facebook.com/ 

URL Source Local URLfilter Block 

# To customize the URL web page blocked message:

1. Go to System $>$ Replacement Messages. 

2. In the HTTP section, select URL Block Page and click Edit. 

3. Edit the HTML to customize the message. See Replacement messages on page 3809 for more information. 

# To check web filter logs in the GUI:

1. Go to Log & Report $>$ Security Events. 

2. Click the Web Filter card name. 

3. If there are a lot of log entries, click Add Filter and select Event Type $>$ urlfilter to display logs generated by the URL filter. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/3820bccac8b0f30f6eb7b4143fd557a14b4d9fde4dffba1c30e4e802c6aee574.jpg)


# To check web filter logs in the CLI:

```txt
execute log filter category utm-webfilter # execute log display 2: date=2023-08-10 time=15:02:25 eventtime=1691704944982929658 tz=-0700" logid="0315012544" type="utm" subtype="webfilter" eventtype="urlfilter" level="warning" vd="root" urlfilteridx=1 urlfilterlist="webfilter" policyid=1 poluuid="4a4b9d00-e471-51ed-71ec-c1a3bc8f773c" policytype="policy" sessionid=4198 srcip=1.1.1.2 srcport=55044 srccountry="Australia" srcintf="internal7" srcintfrole="lan" srcuuid="45eec070-e471-51ed-4b1c-930f37c5d882" dstip=157.240.3.35 dstport=443 dstcountry="United States" dstintf="wan1" dstintfrole="wan" dstuuid="45eec070-e471-51ed-4b1c-930f37c5d882" proto=6 service="HTTPS" hostname="www.facebook.com" profile="webfilter" action="blocked" reqty="direct" url="https://www.facebook.com/" sentbyte=812 rcvdbyte=0 direction="outgoing" urlsource="Local URLfilter Block" msg="URL was blocked because it is in the URL filter list" crscore=30 craction=8 crlevel="high" 
```

# Disabling simple type URL filter from blocking subdomains

By default, a URL filter of type Simple will block subdomains. For example, specifying slack.com will match hooks.slack.com as well as help.slack.com. 

# To disable the inclusion of subdomains:

```txt
config webfilter urlfilter edit <id> set include-subdomains {enable | disable} next end 
```

The set include-subdomain option only applies to Simple type entries. 

# Block malicious URLs discovered by FortiSandbox

This setting blocks malicious URLs that FortiSandbox finds. Your FortiGate must be connected to a registered FortiSandbox. 

For information on configuring FortiSandbox, see Using FortiSandbox post-transfer scanning with antivirus on page 2093 and Using FortiSandbox inline scanning with antivirus on page 2095. 

# To block malicious URLs discovered by FortiSandbox in the GUI:

1. Go to Security Profiles $>$ Web Filter and click Create New, or edit an existing profile. 

2. In the Static URL Filter section, enable Block malicious URLs discovered by FortiSandbox. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/067881a55cee26d829ad95378e4168b98205bf9133599e9976d6f11718d3c882.jpg)


# 3. Click OK.

# To block malicious URLs discovered by FortiSandbox in the CLI:

```txt
config webfilter profile  
edit "webfilter"  
config web  
set blocklist enable  
end  
next  
end 
```

# Web content filter

You can control access to web content by blocking webpages containing specific words or patterns. This helps to prevent access to pages with questionable material. You can specify words, phrases, patterns, wildcards, and regular expressions to match content on webpages. You can use multiple web content filter lists and select the best one for each web filter profile. 

The maximum number of web content patterns in a list depends on the model of the device. To find the maximum number of web content patterns allowed for a device, go to the Maximum Values Table (https://docs.fortinet.com/max-value-table). Select the software version and models, and click Go. Maximum values are displayed. In the Search box, enter webfilter.content:entries to find the maximum number. 

When configuring a web content filter list, the following patterns are available: 

<table><tr><td>Web content pattern type</td><td>Description</td></tr><tr><td>Wildcard</td><td>Use this setting to block or exempt one word or text strings of up to 80 characters. You can also use wildcard symbols such as ? or * to represent one or more characters. For example, a wildcard expression forti*.com matches fortinet.com and fortiguard.com. The * represents any character appearing any number of times.</td></tr><tr><td>Regular expression</td><td>Use this setting to block or exempt patterns of regular expressions that use some of the same symbols as wildcard expressions, but for different purposes. In regular expressions, * represents the character before the symbol. For example, forti*.com matches fortiii.com but not fortinet.com or fortiice.com. In this case, the symbol * represents i appearing any number of times.</td></tr></table>

The web content filter scans the content of every webpage that is accepted by a firewall policy. The system administrator can specify banned words and phrases and attach a numerical value (or score) to the importance of those words and phrases. When the web content filter scan detects banned content, it adds the scores of banned words and phrases found on that page. If the sum is higher than a threshold set in the web filter profile, the FortiGate blocks the page. 

The default score for web content filter is 10 and the default threshold is 10. This means that by default, a webpage is blocked by a single match. These settings can only be configured in the CLI. 

Banned words or phrases are evaluated according to the following rules: 

l The score for each word or phrase is counted only once, even if that word or phrase appears many times in the webpage. 

l The score for any word in a phrase without quotation marks is counted. 

l The score for a phrase in quotation marks is counted only if it appears exactly as written. 

The following table is an example of how rules are applied to the webpage contents . For example, a webpage contains only this sentence: 

The score for each word or phrase is counted only once, even if that word or phrase appears many times in the webpage. 

<table><tr><td>Banned pattern</td><td>Assigned score</td><td>Score added to the sum for the entire page</td><td>Threshold score</td><td>Comment</td></tr><tr><td>word</td><td>20</td><td>20</td><td>20</td><td>Appears twice but is only counted once. The webpage is blocked.</td></tr><tr><td>word phrase</td><td>20</td><td>40</td><td>20</td><td>Each word appears twice but is only counted once, giving a total score of 40. The webpage is blocked.</td></tr><tr><td>word sentence</td><td>20</td><td>20</td><td>20</td><td>word appears twice and sentence does not appear, but since any word in a phrase without quotation marks is counted, the score for this pattern is 20. The webpage is blocked.</td></tr><tr><td>&quot;word sentence&quot;</td><td>20</td><td>0</td><td>20</td><td>This phrase does not appear exactly as written. The webpage is allowed.</td></tr><tr><td>&quot;word or phrase&quot;</td><td>20</td><td>20</td><td>20</td><td>This phrase appears twice but is only counted once. The webpage is blocked.</td></tr></table>

# To configure a web content filter in the GUI:

1. Go to Security Profiles $>$ Web Filter and click Create New, or edit an existing profile. 

2. In the Static URL Filter section, enable Content Filter. 

3. In the table, click Create New. The New Web Content Filter pane opens. 

4. Configure the following settings: 

<table><tr><td>Pattern Type</td><td>Regular Expression</td></tr><tr><td>Pattern</td><td>fortinet</td></tr><tr><td>Language</td><td>Western</td></tr><tr><td>Action</td><td>Block</td></tr><tr><td>Status</td><td>Enable</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/08f83ed7a627d2fbaa36095686921e67fc2cc6c8ece3f6b836b3dafc8550d835.jpg)


5. Click OK. The entry appears in the table. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/d711fd4e914ebab7db852758af4bb033104eeceba1cd1203c986bd7269f93782.jpg)


6. Configure the other settings as needed. 

7. Click OK. 

# To configure a web content filter in the CLI:

1. Create the content (banned word) table: 

```tcl
config webfilter content  
edit 1  
set name "webfilter"  
config entries  
edit "fortinet"  
set pattern-type regex  
set status enable  
set lang western  
set score 10  
set action block  
next  
end  
next 
```

2. Apply the content table to the web filter profile: 

```txt
config webfilter profile edit "webfilter" config web 
```

```txt
set bword-threshold 10  
set bword-table 1  
end  
config ftgd-wf  
unset options  
end  
next  
end 
```

# To verify the content filter:

1. Go to a website with the word fortinet, such as www.fortinet.com. 

The website is blocked and a replacement page displays: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/7344b7f8468f1d0127ba332b3753731d58e1107e8af4bdc0e44fa8a095320634.jpg)


# Attention

# Rating options

This topic gives examples of the following advanced filter features: 

l Allow websites when a rating error occurs on page 2166 

l Rate URLs by domain and IP address on page 2167 

# Allow websites when a rating error occurs

If you do not have a FortiGuard license, but you have enabled services that need a FortiGuard license (such as FortiGuard filter), then you will get a rating error message. 

Use this setting to allow access to websites that return a rating error from the FortiGuard Web Filter service. 

# To allow websites with rating errors in the GUI:

1. Go to Security Profiles $>$ Web Filter and click Create New, or edit an existing profile. 

2. In the Rating Options section, enable Allow websites when a rating error occurs. 

3. Click OK. 

# To allow websites with rating errors in the CLI:

```txt
config webfilter profile edit "webfilter" config ftgd-wf set options error-allow end next end 
```

# Rate URLs by domain and IP address

If you enable this setting, in addition to only sending domain information to FortiGuard for rating, the FortiGate always sends both the URL domain name and the TCP/IP packet's IP address (except for private IP addresses) to FortiGuard for the rating. 

The FortiGuard server might return a different category of IP address and URL domain. If they are different, the FortiGate uses the rating weight of the IP address or domain name to determine the rating result and decision. This rating weight is hard-coded in FortiOS. 

For example, if we use a spoof IP of Google as www.irs.gov, the FortiGate will send both the IP address and domain name to FortiGuard to get the rating. We get two different ratings: one is the search engine and portals that belong to the Google IP, the second is the government and legal organizations that belongs to www.irs.gov. Because the search engine and portals rating has a higher weight than government and legal organizations, the traffic is rated as search engine and portals. 

# To rate URLs by domain and IP address in the GUI:

1. Go to Security Profiles $>$ Web Filter and click Create New, or edit an existing profile. 

2. In the Rating Options section, enable Rate URLs by domain and IP address. 

3. Click OK. 

# To rate URLs by domain and IP address in the CLI:

```txt
config webfilter profile  
edit "webfilter"  
config ftgd-wf  
set options rate-server-ip  
end  
next  
end 
```

# Proxy options

This topic gives examples of the following advanced filter features: 

l Restrict Google account usage to specific domains on page 2168 

l HTTP POST action on page 2168 

l Remove Java applets, ActiveX, and cookies on page 2169 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/3ed58a412c1d73e6723e77979cd9e95fc6afe1651820d5802910108fc40490b1.jpg)


These advanced filters are only available in proxy-based inspection mode. 

# Restrict Google account usage to specific domains

Use this setting to block access to certain Google accounts and services, while allowing access to accounts with domains in the exception list. 

# To enable Google account restriction:

1. Go to Security Profiles $>$ Web Filter and click Create New, or edit an existing profile. 

2. In the Proxy Options section, enable Restrict Google account usage to specific domains. 

3. Click the $^ +$ and enter the domains that Google can access, such as www.fortinet.com. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/e3aa81ddfb9a84059b82e5af8e1fbfdbc78ad8444c306ccac2640ec88e914721.jpg)


# 4. Click OK.

When you try to use Google services like Gmail, only traffic from the domain of www.fortinet.com can go through. Traffic from other domains is blocked. 

# HTTP POST action

Use this setting to select the action to take with HTTP POST traffic. HTTP POST is the command used by the browser when you send information, such as a completed form or a file you are uploading to a web server. The action options are allow or block. The default is allow. 

# To configure HTTP POST in the GUI:

1. Go to Security Profiles $>$ Web Filter and click Create New, or edit an existing profile. 

2. In the Proxy Options section, for HTTP POST Action, select Allow or Block. 

3. Click OK. 

# To configure HTTP POST in the CLI:

```txt
config webfilter profile edit "webfilter" set post-action {normal | block} config ftgd-wf unset options 
```

```txt
end next end 
```

# Remove Java applets, ActiveX, and cookies

Web filter profiles have settings to filter Java applets, ActiveX, and cookies from web traffic. Note that if these filters are enabled, websites using Java applets, ActiveX, and cookies might not function properly. 

# To enable these filters in the GUI:

1. Go to Security Profiles $>$ Web Filter and click Create New, or edit an existing profile. and go to the Proxy Options section. 

2. In the Proxy Options section, enabled the filters you want to use: Remove Java Applets, Remove ActiveX, or Remove Cookies. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/26da464b0325ab992f0456067512f8bb035af28e22bfd40ea3a4e780c0e0bbe1.jpg)


# To enable these filters in the CLI:

```ruby
config webfilter profile edit "webfilter" set options {activexfilter cookiefilter javafilter} config ftgd-wf unset options end next   
end 
```

# Advanced CLI configuration

This section includes the following: 

l Credential phishing prevention on page 2170 

l Additional antiphishing settings on page 2172 

l Web filter statistics on page 2176 

l URL certificate blocklist on page 2177 

l Websense Integrated Services Protocol on page 2178 

l Inspecting HTTP3 traffic on page 2179 

l Warning prompt per domain on page 2180 

l Using URL risk-scores in determining policy action on page 2181 

# Credential phishing prevention

When credential phishing prevention is enabled, the FortiGate scans for corporate credentials submitted to external websites and compares them to sensitive credentials stored in the corporate domain controller. Based on the configured antiphishing rules in proxy mode web filter profiles, the FortiGate will block the URL or alert the user if the credentials match ones that are stored on the corporate domain controller. 

l The corporate domain controller must be configured in the domain controller. 

l For FortiGate to retrieve the domain information, the user needs to grant Replicating Directory Changes permissions in the Domain Controller (DC). See How to grant the "Replicating Directory Changes" permission for the Microsoft Metadirectory Services ADMA service account for more information. 

l Credentials can be matched based on sAMAccountName, user principal name (UPN), or down-level logon name. 

l The antiphishing profile defines the corporate domain controller, antiphishing check option, default action if no rules match, antiphishing status, and so on. 

l Inspection entries in the profile define what action occurs when the submission request matches the specified FortiGuard categories. 

l The profile scans for predefined and custom username and password fields in the HTTP request, such as username, auth, and password. You can evaluate custom fields by configuring custom patterns. 

l The URL filter defines individual URLs that the antiphish action (block or log) is applied to when the URL submission request matches. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/014807ede64c807bad29fa74411586c7ff63b91717850984d7c3f1a16ae59e04.jpg)


Web-based URL filter actions and FortiGuard category-based filtering have higher priority than antiphishing URL filter actions and FortiGuard filtering: 

l If a request is blocked by the web-based URL filter or FortiGuard filter, there is no further antiphishing scanning. Antiphishing scanning only happens after the web-based URL filtes and FortiGuard filters allow the traffic. 

l If a submission matches an entry in the URL filter table that has an antiphishing action, the defined action is taken. No further FortiGuard category-based rules are applied. 

l Like firewall rules, the URL filter table and Fortiguard category-based antiphishing rules use a top-down priority. The rule that matches first is the one that is used. 

In this example, URLs that match FortiGuard category 37 (social networking) will be blocked and other categories will be logged. 

# To configure credential phishing prevention:

1. Configure the corporate domain controller: 

```txt
config user domain-controller  
edit "win2016"  
set hostname "win2016"  
set domain-name "corpserver.local"  
set username "Administrator"  
set password ***  
set ip <server_ip> 
```

```txt
next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/f2834034466271901fe83a8af399ed39a97096b555520489686559c115793d13.jpg)


The hostname and the domain-name are case sensitive. 

2. Configure the antiphishing profile, which includes the FortiGuard category rule: 

```tcl
config webfilter profile  
edit <profile-name>  
set feature-set proxy  
...  
config web  
...  
end  
config antiphish  
set status enable  
set domain-controller "win2016"  
set default-action block  
set check-uri enable  
set check-basic-auth enable  
set max-body-len 65536  
config inspection-entries  
edit "inspect-37"  
set fortiguard-category 37  
set action block  
next  
edit "inspect-others"  
set fortiguard-category all  
set action log  
next  
end  
config custom-patterns  
edit "customer-name"  
set category username  
next  
edit "customer-passwd"  
set category password  
next  
end  
end  
...  
set web-antiphishing-log enable  
next 
```

l check-uri enables support for scanning HTTP GET URI parameters. 

l check-basic-auth enables support for scanning the HTTP basic authentication field. 

3. Configure the URL filter to scan specific URLs. 

The antiphish action is added to the URL filter table entry, and the URL filter is applied to the web filter profile: 

```txt
config webfilter urlfilter  
edit 1  
set name "antiphish-table"  
config entries  
edit 1  
set url "www.example.com"  
set type simple  
set antiphish-action block  
set status enable  
set referrer-host ''  
next  
end  
next  
end  
config webfilter profile  
edit "<profile-name>"  
config web  
set urlfilter-table 1  
end  
...  
next  
end 
```

4. Optionally, define custom patterns to scan fields other than the built-in username and password keywords: 

```txt
config webfilter profile edit "<profile-name>" config custom-patterns edit "customer-name" set category username next edit "customer-passwd" set category password next end end next 
```

# Additional antiphishing settings

The following settings are available for antiphishing: 

Enable DNS service lookup in the domain controller so that the domain controller IP does not need to be configured. The DNS server will resolve the domain controller IP. 

l Specify a source IP or port for the fetching domain controller. 

l Use an LDAP server as a credential source (only the OpenLDAP server is supported). 

l Block or log valid usernames regardless of password match. 

l Use literal custom patterns type for username and password. 

l Active Directory Lightweight Directory Services (AD LDS) support 

# Configuration examples

# To enable DNS service lookup:

```txt
config user domain-controller  
edit "win2016"  
set ad-mode ds  
set dns-srv-lookup enable  
set hostname "win2016"  
set username "replicate"  
set password ***  
set domain-name "SMB2016.LAB"  
next  
end 
```

# To specify the source IP and port for the fetching domain controller:

```txt
config user domain-controller  
edit "win2016"  
set ad-mode ds  
set hostname "win2016"  
set username "replicate"  
set password *****  
set ip-address 172.18.52.188  
set source-ip-address 172.16.100.1  
set source-port 2000  
set domain-name "SMB2016.LAB"  
next  
end 
```

# To use an LDAP server as a credential store:

# 1. Configure the LDAP server:

```txt
config user ldap
edit "openldap"
set server "172.18.60.214"
set cnid "cn"
set dn "dc=qafssso,dc=com"
set type regular
set username "cn=Manager,dc=qafssso,dc=com"
set password*****
set antiphish enable
set password-attr "userPassword" 
```

```txt
next end 
```

2. Configure the web filter profile: 

```txt
config webfilter profile
edit "webfilter"
set feature-set proxy
config ftgd-wf
unset options
config filters
edit 1
set action block
next
end
end
config antiphish
set status enable
config inspection-entries
edit "cat34"
set fortiguard-category 34
set action block
next
end
set authentication ldap
set ldap "openldap"
end
set log-allurl enable
next
end 
```

To configure username-only credential matching: 

```txt
config webfilter profile  
edit "webfilter"  
set feature-set proxy  
config ftgd-wf  
unset options  
...  
end  
config antiphish  
set status enable  
set check-username-only enable  
config inspection-entries  
edit "cat34"  
set fortiguard-category 34  
set action block  
next  
end  
set domain-controller "win2016"  
end  
set log-all-uri enable 
```

```txt
next end 
```


To configure different custom pattern types for usernames and passwords:


```tcl
config webfilter profile
edit "webfilter"
set feature-set proxy
config ftgd-wf
unset options
...
end
config antiphish
set status enable
config inspection-entries
edit "cat34"
set fortiguard-category 34
set action block
next
end
config custom-patterns
edit "qwer"
set type literal
next
edit "[0-6]Dat*
next
edit "dauw9"
set category password
set type literal
next
edit "[0-5]foo[1-4]"
set category password
next
end
set domain-controller "win2016"
end
set log-all-uri enable
next 
```

In this example, the qwer and dauw9 entries use the literal type, while [0-6]Dat* and [0-5]foo[1-4] use the default regex type. 


To configure Active Directory in LDS mode:


```txt
config user domain-controller  
edit "win2016adlds"  
set hostname "win2016adlds"  
set username "foo"  
set password ***  
set ip-address 192.168.10.9 
```

```txt
set domain-name "adlds.local"  
set ad-modelds  
set adlds-dn "CN=adlds1part1,DC=ADLDS,DC=COM"  
set adlds-ip-address 192.168.10.9  
set adlds-port 3890  
next  
end 
```

# Web filter statistics

FortiOS provides diagnostics commands to view web filter statistics reports, which are either proxy-based or flow-based. The commands are available in both VDOM and global command lines. 

# Proxy-based web filter statistics report

Use the diagnose wad filter vd {<VDOM> | global} command to filter for per-VDOM or global statistics reports. 

In the following example, there are two VDOMs (root and vdom1) using proxy-based policies that have web filter profiles enabled. 


To view per-VDOM statistics reports:


```txt
(global) # diagnose wad filter vd root Drop_unknown_session is enabled. 
```

(global) # diagnose wad stats filter list   
filtering of vdom root   
dlp $= 0$ content-type $= 0$ urls: examined $= 6$ allowed $= 3$ blocked $= 0$ logged $= 0$ overridden $= 0$ 

```python
(global) # diagnose wad filter vd vdom1  
(global) # diagnose wad stats filter list filtering of vdom vdom1  
dlp = 0  
content-type = 0  
urls:  
    examined = 13  
    allowed = 2  
    blocked = 9  
    logged = 8  
    overridden = 0 
```

```txt
(global) # diagnose wad filter vd ALL  
(global) # diagnose wad stats filter list  
filtering of all accessible vdoms  
dlp = 0  
content-type = 0  
urls:  
    examined = 19  
    allowed = 5  
    blocked = 9  
    logged = 8  
    overridden = 0 
```

# Flow-based web filter statistics report

Use the diagnose webfilter stats list {<VDOM> | global} command to check the flow-based web filter statistics. 

In the following example, the VDOM is using flow-based policies that have web filter profiles enabled. 

# To view web filter statistics:

```txt
diagnose webfilter stats list root   
Proxy/flow URL filter stats:   
request: 9474   
blocked: 8606   
allowed: 868   
overridden:0   
logged: 8606   
pending: 0 
```

# URL certificate blocklist

As increasing numbers of malware have started to use SSL to attempt to bypass IPS, maintaining a fingerprint-based certificate blocklist is useful to block botnet communication that relies on SSL. 

This feature adds a dynamic package that is distributed by FortiGuard and is part of the Web Filtering service. It is enabled by default for SSL/SSH profiles, and can be configured using the following CLI commands: 

```txt
config vdom  
edit <vdom>  
    config firewall SSL-ssh-profile  
    edit "certificate-inspection"  
    set block-blocklisted-certificates enable  
    next  
    edit "deep-inspection"  
    set block-blocklisted-certificates enable  
    next  
end 
```

```txt
next end 
```

# Websense Integrated Services Protocol

Websense Integrated Services Protocol (WISP) is supported on the FortGate, which allows the firewall to send traffic to the third-party web filtering service for rating and approval checking. 

When WISP is enabled, the FortiGate maintains a pool of TCP connections to the WISP server. The TCP connections are used to forward HTTP request information and log information to the WISP server and receive policy decisions. 

When a WISP server is used in a web filter profile, in flow or proxy mode, the following web filter scanning priority sequence is used: 

1. Local URL filter 

2. Websense web filtering service 

3. FortiGuard web filtering service 

The following example uses a WISP server configured in a flow mode web filter profile. 

# To use a WISP server in flow mode:

1. Configure the WISP servers: 

```txt
config web-proxy wisp  
edit "wisp1"  
set server-ip 10.2.3.4  
next  
edit "wisp2"  
set server-ip 10.2.3.5  
next  
edit "wisp3"  
set server-ip 192.168.1.2  
next  
edit "wisp4"  
set server-ip 192.168.3.4  
next  
end 
```

2. Configure the web filter profile: 

```tcl
config webfilter profile  
edit "webfilter_flowbase"  
set feature-set flow  
config ftgd-wf  
unset options  
config filters  
edit 64  
set category 64  
set action block 
```

```txt
next end end set wisp enable set wisp-servers "wisp1" "wisp2" set wisp-algorithm {primary-secondary | round-robin | auto-learning} set log-all-uri enable next end 
```

# Inspecting HTTP3 traffic

HTTP/3 traffic can be inspected on the FortiGate in flow mode inspection. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/8d2f7c3d36f2beadf1adb230b3e748da8753fc8ee13afb84bce3f5eed88a3855.jpg)


When using Chrome, the browser may switch the HTTP/3 connection to HTTP/2 when deep inspection is applied, due to its sensitivity to delays caused by deep inspection. 

# Example

In this example, a web filter profile is created to block the words Welcome to aioquic, which appear in a website that uses HTTP/3. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/f2497f7b18899f3bca7ff00747f15d7617a689a17bf8ff66bebaca500ab90713.jpg)


# Welcome to aioquic

This is a test page for aioquic, a QUIC and HTTP/3 implementation written in Python. 

# Available endpoints

·GET/returns the homepage 

·GET/NNNNN returs NNNNN bytes of plain text 

· POST/echo retums the request data 

·CONNECT /ws runs a WebSocket echo service. You must set the :protoco/ pseudo-

header to "websocket". 

· CONNECT /wt runs a WebTransport echo service. You must set the :protocol 

pseudo-header to "webtransport". 

·There is also an httpbin instance 

# To block content in HTTP/3 traffic:

1. Configure the web filter banned word table: 

```tcl
config webfilter content  
edit 1  
set name "aioquic"  
config entries  
edit "Welcome to aioquic"  
set status enable  
next  
end  
next 
```

2. Apply the banned word table in the web filter profile: 

```txt
config webfilter profile  
edit "flow-webfilter"  
config web  
set bword-table 1  
end  
config ftgd-wf  
unset options  
end  
next  
end 
```

3. Configure the firewall policy: 

```txt
config firewall policy  
edit1 setutm-status enable  
setssl-ssh-profile"deep-inspection"  
setwebfilter-profile"flow-webfilter"  
setlogtraffic all  
set nat enable  
next  
end 
```

4. Access the website using a supported HTTP/3 client, such as Chrome or Firefox. The website is blocked by the FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/3deda3ca0a2fcf70d15ea77f5222fd0f5a8ac850cea55a334a3e62fb05a69e49.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/50747527fb856cec4c00e5025a4b7bd25439da088da54bbfcf61340ab07a499d.jpg)


# This site can't be reached

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/a22c88f3b2e849ed16d7a95d859bbb3c3f895ee42a7fea29db90a8f8629cf6a4.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/437ee9ef25ffb320e68b3dc611eae465df2ee6f8955d92471434c81bdf45c445.jpg)


# Warning prompt per domain

When you are configuring web filter profiles and setting the action to warn for a web filter category, the default action is to allow access to that category for the configured time. See Web profile override on page 2570. 

Alternatively, the CLI may be used to set the presentation of a warning prompt for individual domains within a given category. By requiring users to acknowledge the desire to proceed on each domain within a category, subsequent visits to domains in the same category within the warn-duration provide the same experience as the initial domain. They are not transparently allowed and maintain a consistent experience for the category. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/826004a43cc0a4415bae6e5b9a1d5bf60351dfb79ff2f8b7c89f44c58b779a25.jpg)


This feature requires deep inspection. Using certificate inspection is not supported and will provide inconsistent results and logs. 


To configure a warning prompt:


```tcl
config webfilter profile  
edit <web_filter_name>  
config ftgd-wf  
config filters  
edit <filter_id>  
set category <category_id>  
set action warning  
set warning-prompt per-domain  
next  
end  
end  
next 
```

# Using URL risk-scores in determining policy action

Risk level ratings can be added to the FortiGuard URL rating service. A FortiGate can query the rating service to retrieve the risk score for a URL. This risk score rates the likelihood that a website has malicious intent. It combines the results of machine learning models and human analysis together to predict how likely a given URL is malicious. 

The risk score returned from FortiGuard is a value from 0-100, where: 

<table><tr><td>Risk Score</td><td>Risk Level</td><td>Description</td></tr><tr><td>91-100</td><td>High</td><td>Strong confidence of malicious intent.</td></tr><tr><td>71-90</td><td>Suspicious</td><td>Medium confidence of malicious intent.</td></tr><tr><td>51-70</td><td>Moderate</td><td>Generally benign with a potential risk of attack.</td></tr><tr><td>21-50</td><td>Low</td><td>Low predictive risk of attack.</td></tr><tr><td>1-20</td><td>Trustworthy</td><td>Very low predictive risk of attack.</td></tr><tr><td>0</td><td>Unrated</td><td>The URL does not exist in FortiGuard DB or the risk score of the URL is unknown.</td></tr></table>

The FortiGate can utilize this risk score and risk level in two different ways. 

1. In a web filter profile, a risk level can be associated with the action Block or Monitor. When traffic hits a policy with the web filter profile applied, the URL will be used to query the FortiGuard URL rating service. If the risk score matches a level defined in the profile, the action is taken on that website. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/bcc56ffe59f3aa1ddc3cfe8fa62219373b5bdd4535af70f7c44716b1e1cea791.jpg)


The firewall policy must use proxy-based inspection. Either certificate or deep inspection will work with this feature. 

2. In an explicit or transparent web proxy, a proxy-policy can be configured with a risk level. The risk level becomes a matching criteria for the policy. 

Furthermore, the risk score range associated with each predefined level above cannot be modified on the FortiGate. However, new risk levels can be created with a custom range. These risk levels can be used within a web filter profile or within a proxy-policy. 

# Tie-breaker

In a web filter profile, when both risk level and web filter category are used, the action for the matched risk level will be ranked against the action for the matched web category. 

Actions have the following weight order: 

1. Block 

2. Warning (Authenticate) 

3. Monitor 

4. Allow 

When the action resulting from the risk level query and web filter category query return different actions, the action higher in the weight order will be performed. For example, a block and a warning action will result in the page being blocked. 

When the actions returned are the same, then that action will be applied, and the replacement message and UTM log will indicate the decision was made by web filter category check. 

Finally, if multiple risk levels are matched within a web filter profile, the action that has the higher weight will be applied. 

# Risk score override

A risk score can be overridden by a local risk-score override value. This override applies to a single URL specified in the object name. 

# CLI Syntax

The follow CLI syntax are included for introducing URL risk-scores to determine policy action: 

l Risk level configuration in a web filter profile: 

```txt
config webfilter profile  
edit <name>  
set feature-set proxy  
config ftgd-wf  
unset options  
config risk  
edit <id>  
set risk-level <pre-defined or custom level> 
```

```txt
set action {block | monitor} set log {enable | disable} next end end next end 
```

l Built-in read-only web filter local FortiGuard risk-level definition: 

```tcl
config webfilter ftgd-risk-level  
edit "high"  
set high 100  
set low 91  
next  
edit "suspicious"  
set high 90  
set low 71  
next  
edit "moderate"  
set high 70  
set low 51  
next  
edit "low"  
set high 50  
set low 21  
next  
edit "trustworthy"  
set high 20  
set low 1  
next  
edit "unrated"  
set high 0  
set low 0  
next  
end 
```

l Custom user-defined web filter local FortiGuard risk-level: 

```txt
config webfilter ftgd-risk-level edit <name> set high <score> set low <score> next end 
```

l Web filter local FortiGuard risk-score override: 

```twig
config webfilter ftgd-local-risk edit <url> set status {enable | disable} set comment <string> 
```

```txt
set risk-score <score> next end 
```

l Applying risk-level to proxy-policy match: 

```ruby
config firewall proxy-policy edit <id> seturl-riskpre-defined or custom level> next   
end 
```

# Examples

The following examples demonstrate applying risk levels in different scenarios. 

Two demo URLs are used for the examples: 

<table><tr><td>Demo URL</td><td>Risk score</td><td>Default risk level</td></tr><tr><td>www.example.com</td><td>58</td><td>Moderate</td></tr><tr><td>www(httpbin.org</td><td>46</td><td>Low</td></tr></table>

In the web filter examples, the profile is applied to a firewall policy that utilizes proxy-based inspection and deep inspection. 

# Example 1: Applying the action block to the moderate risk level

# To apply the action block to the moderate risk level:

```tcl
config webfilter profile  
edit "webfilter"  
set feature-set proxy  
config ftgd-wf  
unset options  
config risk  
edit 1  
set risk-level "moderate"  
set action block  
next  
end  
end  
next  
end  
config firewall policy  
edit 1  
set name"WF"  
set srcintf "port2"  
set dstintf "port1"  
set action accept  
set srcaddr "all" 
```

```txt
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set inspection-mode proxy  
set profile-protocol-options "protocol"  
set ssl-ssh-profile "protocols"  
set webfilter-profile "webfilter"  
set logtraffic all  
set nat enable  
next  
end 
```

When a client accesses www.example.com, the URL is blocked. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/af6d2bcd34567e9e5d19758cf5637f48ffc8e11b00e78e2f42e54ee5e185b076.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/db2b644001d69c1b14660be36069714d374aa515845636d8d4c2fefc4a06ff53.jpg)



FortiGuard Intrusion Prevention - Access Blocked


# Web Page Blocked

To have the rating of this web page re-evaluated please click here 

The following UTM log can be observed from CLI: 

```txt
execute log filter category utm-webfilter # execute log display 1: date=2024-11-20 time=09:45:19 eventtime=1732124719100876715 tz=-0800" logid="0316013058" type="utm" subtype="webfilter" eventtype="ftgd_blk" level="warning" vd="vdom1" policyid=1 poluuid="717176ae-97e7-51ef-2203-1f0b21e90462" policytype="policy" sessionid=6273 srcip=10.1.100.123 srcport=61545 srccountry="Reserved" srcinf="port2" srcinfrole="undefined" srcuuid="8770b128-97cd-51ef-63d8-082966d66657" dstip=93.184.215.14 dstport=443 dstcountry="Belgium" dstinf="port1" dstinfrole="undefined" dstuuid="8770b128-97cd-51ef-63d8-082966d66657" proto=6 httpmethod="GET" service="HTTPS" hostname="www.example.com" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KH" profile="webfilter" action="blocked" requtype="direct" url="https://www.example.com/" sentbyte=4559 rcvbyte=6070 direction="outgoing" msg="URL belongs to a denied risk-level in policy" ratemethod="domain" cat=255 urlrisk=58 
```

# Example 2: Overriding the URL's FortiGuard risk score with local risk score

# To override the URL's FortiGuard risk score with local risk score:

```txt
config webfilter ftgd-local-risk edit "www.example.com" set risk-score 30 next   
end   
config webfilter profile edit "webfilter" set feature-set proxy config ftgd-wf unset options config risk edit 1 set risk-level "moderate" set action block next edit 2 set risk-level "low" next end end set log-allurl enable next 
```

The low risk-level is added to the web filter profile, with the action monitor. 

When a client accesses www.example.com, the URL is allowed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/7771cdf15b3bd5d08685d343143da2e40872bacb31b1bb20533e881dfba5d1a6.jpg)


The following UTM log can be observed from CLI: 

```txt
1: date=2024-11-20 time=11:25:55 eventtime=1732130754321650374 tz=-0800" logid="0317013313"
type="utm" subtype="webfilter" eventtype="ftgd.allow" level="notice" vd="vdom1" policyid=1
poluuid="717176ae-97e7-51ef-2203-1f0b21e90462" policytype="policy" sessionid=7648
srcip=10.1.100.123 srcport=61943 srccountry="Reserved" srcinf="port2" srcinfrole="undefined"
srcuuid="8770b128-97cd-51ef-63d8-082966d66657" dstip=93.184.215.14 dstport=443
dstcountry="Belgium" dstintf="port1" dstintfrole="undefined" dstuuid="8770b128-97cd-51ef-63d8-
082966d66657" proto=6 httpmethod="GET" service="HTTPS" hostname="www.example.com"
agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KH" profile="webfilter" 
```

```html
action="passthrough" reqtype="direct" url="https://www.example.com/" sentbyte=3118 rcvbyte=4927  
direction="outgoing" msg="URL belongs to an allowed risk-level in policy" ratemethod="domain"  
cat=255 urlrisk=30 
```

# Example 3: Applying a user-defined risk level to the web filter profile

# To apply a user-defined risk level to the web filter profile:

```tcl
config webfilter ftgd-risk-level
edit "medium-safety"
set high 60
set low 30
next
end
config webfilter profile
edit "webfilter"
set feature-set proxy
config ftgd-wf
unset options
config risk
edit 1
set risk-level "medium-safety"
set action block
next
end
end
set log-all-uri enable
next 
```

When a client accesses www.example.com, the URL is blocked. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/82546ec0055b2ea4ed41171bb5c14abdd7e299ac48a2862385da748e7fbb173c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/862353ee9212a3ab3c02b9921fcaefdc4091d1946ea7c7b316e3a94efeea7ff8.jpg)


# FortiGuard Intrusion Prevention - Access Blocked

Web Page Blocked 

The following UTM log can be observed from CLI: 

```html
1: date=2024-11-20 time=11:58:46 eventtime=1732132726031604734 tz=-0800" logid="0316013058"
type="utm" subtype="webfilter" eventtype="ftgd_blk" level="warning" vd="vdom1" policyid=1
poluuid="717176ae-97e7-51ef-2203-1f0b21e90462" policytype="policy" sessionid=8028
srcip=10.1.100.123 srcport=62051 srccountry="Reserved" srcinf="port2" srcintfrole="undefined"
srcuuid="8770b128-97cd-51ef-63d8-082966d66657" dstip=93.184.215.14 dstport=443
dstcountry="Belgium" dstinf="port1" dstintfrole="undefined" dstuuid="8770b128-97cd-51ef-63d8-
082966d66657" proto=6 httpmethod="GET" service="HTTPS" hostname="www.example.com"
agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KH" profile="webfilter"
action="blocked" reqty="direct" url="https://www.example.com/" sentbyte=2962 rcvbyte=4927
direction="outgoing" msg="URL belongs to a denied risk-level in policy" ratemethod="domain"
cat=255 urlrisk=58 
```

# Example 4: Matching an explicit web proxy policy by the URL’s risk level

A proxy-policy is configured to allow URLs that have low risk level. 

# To match an explicit web proxy policy by the URL’s risk level:

```txt
config firewall proxy-policy edit 1 set name "Test" set proxy explicit-web set dstintf "port1" set srcaddr "all" set dstaddr "all" set url-risk "low" set service "webproxy" set action accept set schedule "always" set logtraffic all set ssl-ssh-profile "protocols" set log-http-transaction enable next end 
```

When a client accesses www.httpbin.org, the URL is allowed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/da985e1136c161d9320f2389c9d11f4144c0aaf1594f2167ff0bd2e7a74330ef.jpg)


Traffic log indicates the traffic matched proxy-policy 1: 

```html
execute log filter category traffic # execute log display 2: date=2024-11-20 time=14:14:43 eventtime=1732140883609560183 tz=-0800" logid="0006000026" type="traffic" subtype="http-transaction" level="notice" vd="vdom1" srcip=10.1.100.123 srcport=64445 dstip=52.20.148.183 dstport=443 sessionid=1798921931 transid=150995356 action="accept" policyid=1 policytype="proxy-policy" poluid="7b6afd8e-a78b-51ef-0ae5-5ddb0defd25" url="https://www.httpbin.org/" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36" appcat="unscanned" duration=1 reqlength=474 reslength=9751 rcvbyte=15379 sentbyte=2809 scheme="https" hostname="www.httpbin.org" resype=normal" httpmethod="GET" statuscode="200" reqty=1732140882 resptime=1732140883 respfinishtime=1732140883 
```

When a client accesses www.example.com, no proxy policy is matched. The URL is blocked. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/0b697fb3eb7f19c18ccc833ca773c0bc4cdfeaddf4fc70fba2694db98727d3e1.jpg)


Traffic log indicates the traffic is denied: 

```txt
2: date=2024-11-20 time=14:19:17 eventtime=1732141157742504064 tz=-0800" logid="000000013"
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.123 srcport=64593
srcintf="port2" srcintfrole="undefined" dstip=93.184.215.14 dstport=443 dstintf="port1"
dstintfrole="undefined" srccountry="Reserved" dstcountry="Belgium" sessionid=1798922057 proto=6
action="deny" policyid=0 policytype="proxy-policy" service="HTTPS" trandisp="noop"
url="https://www.example.com/" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36" appcat="unscanned" duration=0 sentbyte=222
rcvdkbyte=0 sentpkt=0 rcvdpkt=0 crscore=30 csection=131072 crlevel="high" msg="Traffic denied
because of explicit proxy policy" 
```

# Configuration examples

This section includes the following configuration examples: 

l Configuring web filter profiles with Hebrew domain names on page 2189 

l Configuring web filter profiles to block cryptocurrency on page 2195 

l Configuring web filter to exempt URLs from other security profiles on page 2197 

# Configuring web filter profiles with Hebrew domain names

The domain name URLs in web filter profiles can be configured with non-ASCII characters, such as in Hebrew. Any configured domain name in non-ASCII characters is encoded into Punycode format, then the 

domain name in Punycode format is used to match the domain name in the HTTP request for URL filtering purposes. 

In the following example, a Hebrew URL ( ישראל . האינטרנט - איגוד ( is blocked in by a static URL filter. The URL translates to: 

l xn----zhcbgfhe2aacg8fb5i.xn--4dbrk0ce in Punycode 

l en.isoc.org.il in English 

# To configure the web filter profile in the GUI:

1. Go to Security Profiles $>$ Web Filter and click Create New. 

2. Enter a profile Name. 

3. In the Static URL Filter section, enable URL Filter and click Create New. 

4. Enter the Hebrew URL and set the Action to Block. The URL can be entered in Hebrew. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/aea71730f6111bde4271daa8b60ed9881f85e442fa45ef0b8c7980a7dc4fbb01.jpg)


5. Click OK to save the filter. The URL appears in Hebrew in the URL filter table. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/4dacaa0c9e87d3613dbf948edc43fcbfdacd81ffcec261b562c6ea87065ab458.jpg)


6. Click OK to save the web filter profile. 

7. Edit the web filter profile. The URL in the table has been converted by the FortiGate into Punycode. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/e9d69ce1b823e3a690b8e89d9e7a08469f69081e549c1e8a895a8574c7c6b55e.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/37785a817a9d15ebb4ba2c03525699f2b7f037b60b4c44a952d8cd1606631383.jpg)


In the CLI, Punycode must be used to configure the Hebrew URL. 

# To configure the web filter profile in the CLI:

```txt
config webfilter urlfilter
edit 1
set name "Auto-webfilterurlfilter_0 Wedo5f1c"
config entries
edit 1
set url "xn----zhcbgfhe2aacg8fb5i.xn--4drbk0ce"
set action block
next
end
next 
```

# To verify the configuration:

1. From a client, access the Hebrew URL over HTTPS. The website is blocked by the FortiGate. 

2. The content of the replacement message displayed in the browser depends on the inspection mode. 

l In flow mode (current configuration), the URL is displayed in Hebrew. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/b91ef09bdf19fcb0103fb5d434aaaeb0d173f64cb879df71ba96a7eddbbb1265.jpg)


# FortiGuard Intrusion Prevention

# - Access Blocked

Web Page Blocked 

The page you have requested has been blocked because the URL is banned. 

URL Source Local URLfilter Block 

l In proxy mode, the URL is displayed in Punycode. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/cca1f1dc449d9e9df3b8fc7841556624ffc7811ff2c615b4b70eca6ae4e05b78.jpg)


# FortiGuard Intrusion Prevention

# - Access Blocked

Web Page Blocked 

The page you have requested has been blocked because the URL is banned. 

http://xn---zhcbgfhe2aacg8fb5i.xn--4dbrk0ce/ 

URL Source Local URLfilter Block 

# To verify the logs:

1. Go to Log & Report $>$ Security Events and select the Web Filter card. 

2. Select a log and click Details. The format of the Hostname and URL fields depends on the inspection mode. 

l In flow mode, the Hostname is displayed in Punycode with Hebrew in parentheses. The URL is displayed Punycode. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/e642e63ab6b91171a5203a319011b587854a0eb0bd3ef142d0f861d18f8ab44b.jpg)


When the log file is downloaded, the hostname in the raw file cannot be displayed. Paste the log into a text editor (such as Word or Notepad) to view the URL in Hebrew. 

# execute log display 

2 logs found. 

2 logs returned. 

1: date=2023-03-20 time=09:43:57 eventtime=1679330638045179264 tz="-0700" logid="0315012544" type $^ { \ast = }$ "utm" subtype $=$ "webfilter" eventtype $=$ "urlfilter" level $\mathbf { \Psi } _ { \cdot } =$ "warning" vd="vdom1" urlfilteridx ${ \tt = } 1 \theta$ urlfilterlist $=$ "Hebrew-url" policyid $^ { = 1 }$ poluuid="d0c84854-c736- 51ed-d761-71527ca0b446" policytype $=$ "policy" sessionid=6987 srcip=10.1.100.125 srcport=54542 srccountry="Reserved" srcintf="port2" srcintfrole="undefined" srcuuid $=$ "4074dca4-c736-51ed-0e0e-7a6b5ec6b7b9" dstip=172.67.148.48 dstport $= 4 4 3$ dstcountry $^ { \prime } =$ "United States" dstintf="port1" dstintfrole $=$ "undefined" dstuuid $=$ "4074dca4-c736- 51ed-0e0e-7a6b5ec6b7b9" proto=6 httpmethod="GET" service $=$ "HTTPS" hostname="- איגוד ישראל . האינטרנט " agent $=$ "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36" profile $=$ "webfilter_flowbase" action="blocked" reqtype="referral" url $=$ "https:// ישראל . האינטרנט - איגוד /favicon.ico" referralurl $=$ "https://xn----zhcbgfhe2aacg8fb5i.xn--4dbrk0ce/" sentbyte $\scriptstyle \mathtt { \Gamma } = 4 9 6$ rcvdbyte ${ } = 0$ direction="outgoing" urlsource="Local URLfilter Block" msg $=$ "URL was blocked because it is in the URL filter list" crscore $= 3 0$ craction $^ { = 8 }$ crlevel $\mathbf { \Psi } _ { \cdot } =$ "high" 

2: date $=$ 2023-03-20 time=09:43:57 eventtime=1679330637755477060 tz="-0700" logid="0315012544" type $=$ "utm" subtype $^ { \prime = }$ "webfilter" eventtype $=$ "urlfilter" level $\mathbf { \Psi } _ { \cdot } =$ "warning" vd="vdom1" urlfilteridx ${ \tt = } 1 \theta$ urlfilterlist $=$ "Hebrew-url" policyid $^ { = 1 }$ poluuid="d0c84854-c736- 51ed-d761-71527ca0b446" policytype $=$ "policy" sessionid=6982 srcip=10.1.100.125 srcport=54540 srccountry="Reserved" srcintf="port2" srcintfrole="undefined" srcuuid $=$ "4074dca4-c736-51ed-0e0e-7a6b5ec6b7b9" dstip=172.67.148.48 dstport=443 dstcountry="United States" dstintf="port1" dstintfrole $^ { \ast = }$ "undefined" dstuuid $=$ "4074dca4-c736- 51ed-0e0e-7a6b5ec6b7b9" proto $^ { 1 = 6 }$ httpmethod $=$ "GET" service $=$ "HTTPS" hostname="- איגוד ישראל . האינטרנט " agent $=$ "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36" profile $=$ "webfilter_flowbase" action="blocked" reqtype $=$ "direct" url ${ } . = { }$ "https:// ישראל . האינטרנט - איגוד / " sentbyte $= 5 4 6$ rcvdbyte=0 direction $=$ "outgoing" urlsource="Local URLfilter Block" msg="URL was blocked because it is in the URL filter list" crscore $= 3 0$ craction $^ { = 8 }$ crlevel $=$ "high" 

l In proxy mode, the Hostname is displayed in Hebrew with Punycode in parentheses. The URL is displayed Punycode. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/8e432f1f28b56d09c5b87ba0db3520dada67890cbda7c3032c3ca0b8aaf06c96.jpg)


When the log file is downloaded, the hostname in the raw file is displayed in Punycode. 

# execute log display 

2 logs found. 

2 logs returned. 

```txt
1: date=2023-03-20 time=09:38:44 eventtime=1679330324572766407 tz=-0700"  
logid="0315012544" type="utm" subtype="webfilter" eventtype="urlfilter" level="warning"  
vd="vdom1" urlfilteridx=1 urlfilterlist="Hebrew-uri" policyid=1 poluuid="d0c84854-c736-51ed-d761-71527ca0b446" policytype="policy" sessionid=6782 srcip=10.1.100.125  
srcport=50527 srccountry="Reserved" srcintf="port2" srcintfrole="undefined"  
srcuuid="4074dca4-c736-51ed-0e0e-7a6b5ec6b7b9" dstip=104.21.55.132 dstport=443  
dstcountry="United States" dstintf="port1" dstintfrole="undefined" dstuuid="4074dca4-c736-51ed-0e0e-7a6b5ec6b7b9" proto=6 httpmethod="GET" service="HTTPS" hostname="xn----zhcbgfhe2aacg8fb5i.xn--4drbrk0ce" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64)  
AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36" profile="webfilter"  
action="blocked" reqtype="referral" url="https://xn----zhcbgfhe2aacg8fb5i.xn--4drbrk0ce/favicon.ico" referralurl="https://xn----zhcbgfhe2aacg8fb5i.xn--4drbrk0ce/"  
sentbyte=1402 rcvdbyte=5473 direction="outgoing" urlsource="Local URLfilter Block"  
msg="URL was blocked because it is in the URL filter list" crscore=30 craction=8  
crlevel="high" 
```

```html
2: date=2023-03-20 time=09:38:44 eventtime=1679330324438504542 tz=-0700"  
logid="0315012544" type="utm" subtype="webfilter" eventtype="urlfilter" level="warning"  
vd="vdom1" urlfilteridx=1 urlfilterlist="Hebrew-uri" policyid=1 poluuid="d0c84854-c736-51ed-d761-71527ca0b446" policytype="policy" sessionid=6782 srcip=10.1.100.125  
srcport=50527 srccountry="Reserved" srcintf="port2" srcintfrole="undefined"  
srcuuid="4074dca4-c736-51ed-0e0e-7a6b5ec6b7b9" dstip=104.21.55.132 dstport=443  
dstcountry="United States" dstintf="port1" dstintfrole="undefined" dstuuid="4074dca4-c736-51ed-0e0e-7a6b5ec6b7b9" proto=6 httpmethod="GET" service="HTTPS" hostname="xn----zhcbgfhe2aacg8fb5i.xn--4drbrk0ce" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64)  
AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36" profile="webfilter"  
action="blocked" reqtype="direct" url="https://xn---zhcbgfhe2aacg8fb5i.xn--4drbrk0ce/" 
```

sentbyte=1171 rcvdbyte ${ \ o }   { \begin{array} { r l } {  { \begin{array} { r l } {  { \begin{array} { r l } {  { \begin{array} { r l } } { \end{array} } }  } }  } }  } = 4 9 3 0 \end{array} \end{array} \end{array}$ direction $\mid =$ "outgoing" urlsource $^ { \ast = }$ "Local URLfilter Block" msg="URL was blocked because it is in the URL filter list" crscore $= 3 0$ craction=8 crlevel="high" 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/45d6ebb7d1989713080e22d1e2706dac0d5515c79425b67903d5d48c74fa8051.jpg)


If a FortiGuard category-based filter is configured in a web filter profile, the same behavior for replacement messages and logs applies based on the inspection mode. 

# Configuring web filter profiles to block cryptocurrency

The following FortiGuard web filter category is available: 

l Cryptocurrency (category 101): sites that specialize in digital or virtual currencies that are secured by cryptography and operate on decentralized networks. 

See also Protecting GenAI access using web filter on page 2050. 

# To configure a web filter profile to block the cryptocurrency categories in the GUI:

1. Go to Security Profiles $>$ Web Filter and click Create New. 

2. Enter a name for the web filter profile. 

3. In the category table, locate the General Interest - Business section. Select the Cryptocurrency category, and set the Action to Block. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/85e27812ff55e36c534f9ddba851ba2c5790e604dec77c40675c235eeb9a86d4.jpg)


4. Configure the remaining settings as needed. 

5. Click OK. 

# To configure a web filter profile to block the cryptocurrency category in the CLI:

```tcl
config webfilter profile  
edit "webfilter"  
set feature-set proxy  
config ftgd-wf  
unset options  
config filters  
edit 101  
set category 101  
set action block  
next  
edit 52  
set category 52  
next  
end  
end  
set log-allurl enable  
next 
```

# To verify that the categories are blocked:

1. Apply the web filter profile in a firewall policy. 

2. On a device that is connected through the FortiGate and uses the policy, visit the following test URL for the category: 

a. https://wfurltest.fortiguard.com/wftest/101.html 

The browser displays a replacement message that the URL is blocked based on the FortiGuard category. 

l Cryptocurrency: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/c07cb136acce642bc321dc34dae0fa597b820b95d25db8b29c48d7d335b6ec95.jpg)


# To verify the web filter logs:

1. In the GUI, go to Log & Report $>$ Security Events and click Web Filter. 

2. In the CLI, enter the following: 

```txt
execute log filter category utm-webfilter # execute log display 1: date=2023-07-12 time=10:39:18 eventtime=1689183557968026063 tz=-0700" logid="0316013056" type="utm" subtype="webfilter" eventtype="ftgd_blk" level="warning" vd="vdom1" policyid=1 poluuid="996b0a68-2055-51ee-b841-2b3f373c9b37" policytype="policy" sessionid=3258 srcip=10.1.100.31 srcport=35116 srccountry="Reserved" srcinf="port2" srcinfrole="undefined" srcuuid="124f368a-2055-51ee-c7d6-857ab36dd6cb" dstip=154.52.5.202 dstport=443 dstcountry="United States" dstinf="port1" dstinfrole="undefined" dstuuid="124f368a-2055-51ee-c7d6-857ab36dd6cb" proto=6 httpmethod="GET" service="HTTPS" hostname="wfurltest.fortiguard.com" agent="curl/7.68.0" profile="webfilter" action="blocked" reqtype="direct" url="https://wfurltest.fortiguard.com/wftest/101.html" sentbyte=849 rcvbyte=3633 direction="outgoing" msg="URL belongs to a denied category in policy" ratemethod="domain" cat=101 catdesc="Cryptocurrency" 
```

# Configuring web filter to exempt URLs from other security profiles

When configuring other security profiles, specific URLs sometimes need to be exempt from the defined rules. 

For example, a rule might exist to block all executable files, but an executable file needs to be downloadable from a specific website. In this case, a web filter static URL filter can be used to exempt the specific URL from further processing by the other security profiles. 

Static URL filters can be applied to other security profiles as follows: 

<table><tr><td>Security profile</td><td>Proxy support</td><td>Flow support</td></tr><tr><td>File filter</td><td>Yes</td><td>No</td></tr><tr><td>Antivirus</td><td>Yes</td><td>Yes</td></tr><tr><td>Data loss prevention</td><td>Yes</td><td>Yes</td></tr><tr><td>Video filter</td><td>No</td><td>(Proxy only security profile)</td></tr></table>

# Example

In this example, a file filter has been configured to block downloads of .exe files and is applied to a firewall policy that has deep inspection enabled. 

The file filter has the following settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>Block_EXE</td></tr><tr><td>Feature set</td><td>Proxy-based</td></tr><tr><td>Rule</td><td>exe_block</td></tr><tr><td>Traffic</td><td>Both</td></tr><tr><td>Match Files</td><td>Any</td></tr><tr><td>Action</td><td>Block</td></tr><tr><td>File Types</td><td>exe</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/d2a1713307b19b8e737e57f3c42da75abc39162805aafa21119cc63ad410bfae.jpg)


See File filter on page 2346 for more information about configuring file filters. 

# To configure the web filter exemption in the GUI:

1. Go to Security Profiles $>$ Web Filter and click Create New. 

2. Enter a profile Name. 

3. In the Static URL Filter section, enable URL Filter and click Create New in the table. 

4. Enter the URL you need to make an exception for. In this example the Wildcard type is used. 

5. Set Action to Exempt and Status to Enable. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/81fde7781408e5fde7b3d638af7e53869af15cb30e4e91f5f8e143f437655a2e.jpg)


6. Click OK. 

7. Click OK to save the web filter profile. 

8. Enable the web filter profile in the firewall policy that includes the file filter that you need to add the exemption to. See Firewall policy on page 1686 for more information. 

# To configure the web filter exemption in the CLI:

1. Configure the URL filter: 

```tcl
config webfilter urlfilter  
edit 99  
set name "exempt_URL"  
config entries  
edit 1  
set url "*fortinet.com"  
set type wildcard  
next  
end  
next 
```

2. Configure the web filter profile to use the URL filter: 

```txt
config webfilter profile  
edit "exemptexe"  
config web  
set urlfilter-table 99  
end  
next  
end 
```

3. Apply the web filter in the firewall policy: 

```txt
config firewall policy edit1 set webfilter-profile"exempt_exe" next   
end 
```

# Video filter

The video filter profile can be used to filter YouTube videos based on several criteria, including: FortiGuard categories, video titles, video descriptions, and channel IDs. These criteria provide a more granular override of a single channel, user, or video. The video filter profile is currently supported in proxy-based policies and requires SSL deep inspection. The FortiGuard Video filtering service is based on a valid FortiGuard web filter license. 

This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 111 for more information. 

# Configuring a video filter profile

In the GUI (Security Profiles $>$ Video Filter $>$ Video Filter Profile), four types of filters can be created on the New Video Filter Profile page: Category, Title, Description, and Channel. 

When adding a Category type filter, the various FortiGuard categories, including Any, can be set to allow, monitor, or block videos in those categories. See Filtering based on FortiGuard categories on page 2201 for a detailed example and explanation of how the WAD daemon inspects videos. 

The Title and Description type filters can be used to filter video based on keywords. See Configuring a video filter keyword list on page 2211 for more information. When a video’s title or description matches a defined keyword, the video filter will take the corresponding action of allow, monitor, or block. See Filtering based on title on page 2208 and Filtering based on description on page 2209 for detailed examples. 

The Channel type filter can be used to filter all or specific YouTube channels. When a video matches a YouTube channel, the video filter will take the corresponding action of allow, monitor, or block. See Filtering based on YouTube channel on page 2206 for a detailed example. 

Users can prioritize configured filters within the video filter profiles based on their sequence order. To change the sequence order, drag the selected filter to the desired position. An implicit rule within the video filter profile is set to Allow. If a video does not match any of the other filters, it will be subject to this implicit rule and allowed to pass through. 

# To configure a video filter profile:

```txt
config videoofilter profile edit <name> config filters edit <id> set type {category* | channel | title | description} 
```

```txt
set log {enable* | disable} set action {allow | block | monitor*} next end next end 
```

The default values are marked with an asterisk (*). 

# YouTube API key

The YouTube API key is required when filtering by a: 

l YouTube video title 

l YouTube video description 

l YouTube channel in conjunction with filtering based on FortiGuard categories 

# To configure the YouTube API key in the GUI:

1. Go to Security Profiles $>$ Video Filter and select the Video Filter Settings tab. 

2. Click the $^ +$ to add an API key. 

3. Click OK. 

# To configure the YouTube API key in the CLI:

```txt
config videofilter youtube-key edit <id> set key <string> next end 
```

# Filtering based on FortiGuard categories

Video filtering is only proxy-based and uses the WAD daemon to inspect the video in four phases: 

1. When the WAD receives a video query from a client, it extracts the video ID (vid) and tries to check the category and channel from the local cache. 

2. If there is no match from the local cache, it connects to the FortiGuard video rating server to query the video category. 

3. If the FortiGuard rating fails, it uses the videofilter.youtube-key to communicate with the Google API server to get its category and channel ID. This is the API query setting and it requires the user’s own YouTube API key string. This configuration is optional. 

4. If all steps fail to match the video, the WAD calls on the IPS engine to match the video ID and channel ID from the application signature database. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/f401f36d09c9e893ed57e9a1f2ab9562185d709252ebe99eba9722f46dca5c0d.jpg)


The FortiGuard anycast service must be enabled to use this feature. 

In this example, a new video filter profile is created to block the Knowledge category. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/19c531e8df3b7a35d1486155cec4e212b460b0319162051848461f9edafa94c6.jpg)


# To configure a video filter based on FortiGuard categories in the GUI:

1. Create the video filter profile: 

a. Go to Security Profiles $>$ Video Filter, select the Video Filter Profile tab, and click Create new. 

b. Enter a name (category_filter). 

c. Create the filter: 

i. In the Filters table, click Create new. 

ii. Set the Type to the Category. 

iii. Set the Action to Block. 

iv. Set the Category to Knowledge. 

v. Click OK to save the filter. 

d. Click OK to save the video filter profile. 

2. Create the firewall policy: 

a. Enter the following: 

<table><tr><td>Incoming Interface</td><td>port2</td></tr><tr><td>Outgoing Interface</td><td>port1</td></tr><tr><td>Source</td><td>All</td></tr><tr><td>Destination</td><td>All</td></tr><tr><td>Service</td><td>All</td></tr><tr><td>Inspection Mode</td><td>Proxy-based</td></tr><tr><td>NAT</td><td>Enable</td></tr><tr><td>Video Filter</td><td>Enable and select category_filter</td></tr><tr><td>Application Control</td><td>Enable and select default</td></tr><tr><td>SSL Inspection</td><td>deep-inspection</td></tr><tr><td>Log Allowed Traffic</td><td>All Sessions</td></tr></table>

b. Configure the other settings as needed and click OK. 

# To configure a video filter based on FortiGuard categories in the CLI:

# 1. Create the video filter profile:

```txt
config videofilter profile  
edit "category_filter"  
config filters  
edit 1  
set type category  
set category "4"  
set action block  
set log enable  
next  
end  
next 
```

# 2. Create the firewall policy:

```txt
config firewall policy  
edit 10  
set name "client_yt_v4"  
set srcintf "port2"  
set dstintf "port1"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set inspection-mode proxy  
set ssl-ssh-profile "deep-inspection"  
set application-list "default"  
set videofilter-profile "category_filter"  
set logtraffic all  
set nat enable  
next  
end 
```

# Verifying that the video is blocked

When a user browses to YouTube and selects a video based in the Knowledge category, a replacement message will appear (see Example 3: blocking the video based on FortiGuard category on YouTube for an example replacement message). On the FortiGate, verify the forward traffic and web filter logs. 

# Sample forward traffic log:

```html
2: date=2023-12-05 time=09:05:32 eventtime=1701796727673178582 tz=-0800" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="root" srcip=10.1.100.11 srcport=50568
srcintf="port2" srcintfrole="undefined" dstip=142.251.179.93 dstport=443 dstintf="port1"
dstintfrole="undefined" srccountry="United States" dstcountry="United States" sessionid=480384 
```

```html
proto=6 action="client-rst" policyid=1 policytype="policy" poluuid="f4fe48a4-938c-51ee-8856-3e84e3b24af4" policymname="client_yt_v4" service="HTTPS" trandisp="snat" transip=172.16.200.1 transport=50568 appcat="unknown" applist="default" duration=821 sentbyte=303404 rcvddbyte=3601568 sentpkt=1824 rcvdpkt=2688 wanin=3493278 wanout=201892 lanin=126344 lanout=3493868 utmaction="block" countweb=2 countapp=3 sentdelta=0 rcvddelta=0 utmref=65514-4674 
```

# Sample web filter log:

```txt
1: date=2023-12-05 time=09:05:37 eventtime=1701795937361806440 tz=-0800" logid="0347013664"
type="utm" subtype="webfilter" eventtype="videofilter-category" level="warning" vd="root"
msg="Video category is blocked."
sessionid=480384 srcip=10.1.100.11 dstip=142.251.179.93 srcport=50568 dstport=443 srcintf="port2"
srcintfrole="undefined" dstintf="port1" dstintfrole="undefined" proto=6 httpmethod="POST"
service="HTTPS" action="blocked" videoinforesource="FortiGuard" profile="category_filter"
videooid="hG-rVFM62J4" videocategoryid=4 videocategoryname="Knowledge" hostname="www.youtube.com"
agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KH"
referralsurl="https://www.youtube.com/results?search_query=udemy"
url="https://www.youtube.com/youtu/y1 player?key=AIzaSyAO_FJ2S1qU8Q4STEHLGCilw_Y9_11qcw8&prettyPrint=false" 
```

# Troubleshooting and debugging

# To verify if the FortiGuard video filtering license is valid:

```txt
get system fortiguard  
fortiguard-anycast : enable  
fortiguard-anycast-source: fortinet  
protocol : https  
port : 443  
...  
webfilter-license : Contract  
webfilter-expiration: Mon Oct 28 2024  
... 
```

# To verify the WAD worker is running:

# diagnose test app wad 1000   
Process [0]: WAD manager type $=$ manager(0) pid $= 232$ diagnosis $\equiv$ yes.   
Process [1]: type $=$ worker(2) index $= 0$ pid $= 294$ state $=$ running diagnosis $\equiv$ no debug $\equiv$ enable valgrind $\equiv$ supported/disabled   
...   
Process [6]: type $=$ YouTube-filter-cache-service(9) index $= 0$ pid $= 290$ state $\equiv$ running diagnosis $\equiv$ no debug $\equiv$ enable valgrind $\equiv$ unsupported/disabled 

# To display and debug video filter cache:

```txt
diagnose test app wad ? 321: Display Video Filter Cache stats. 322: Reset Video Filter Cache stats. 323: Flush Video Filter Cache entries. 324: Display Video Filter module stats. 325: Request category list from Youtube API. 326: Display FTGD agent module stats. 327: Reset FTGD agent module stats. 328: Toggle Video Filter Cache Check. 329: Toggle Video Filter FTGD Query. 330: Toggle Video Filter API Check. 
```

# To enable real-time WAD debugs:

```txt
diagnose wad debug enable level verbose  
# diagnose wad debug enable category video  
# diagnose debug enable 
```

# Sample output

[p:274][s:8754][r:186] wad_http_req_exec视频_filter_check(167): hreq=0x7f1184f288e0, check video filter check videofilter   
[p:274][s:8754][r:186] wad_vf_req_submit(1869): node $= 0$ x7f1186694640,ctx $= 0$ x7f118502d1f8,youtube_ channel_filter_id $\coloneqq 0$ [p:274][s:8754][r:186] wad_vf_MATCH_pattern_cb(1551):ctx $= 0$ x7f118502d1f8 matched type video   
[p:274][s:8754][r:186] wad_vf.extract(video_id(297): str='v=EAyo3_zJj5c', start='v=', end='&'   
[p:274][s:8754][r:186] wad_vf.extract(video_id(297): str='v=EAyo3_zJj5c', start='v=', end='   
[p:274][s:8754][r:186] wad_vf.extract(video_id(322): video-id: start $\equiv$ 2, end $\equiv$ 13   
[p:274][s:8754][r:186] wad_vfSync_task_trigger_async_task(1602): extracted vid $=$ EAyo3_zJj5c   
ctx $= 0$ x7f118502d1f8   
[p:274][s:8754][r:186] wad_vfSync_task_trigger_async_task(1622): video filter ctx $= 0$ x7f118502d1f8   
creates new task $\coloneqq 0$ x7f118657e7a0   
[p:274][s:8754][r:186] wad_vfc_clientLOOKUP(159): oid $\coloneqq$ 15194313278609724406   
[p:274][s:8754][r:186] wad_vfc_core LOOKUP(277): youtube-filter-cache core(0x7f11864d2078) found the item!   
[p:274][s:8754][r:186] wad_vfc_clientLOOKUP(174): local lookup: ret $\equiv$ 0 result $\equiv$ hit, hit_cnt $\equiv$ 51   
local hit item, item's value: oid $\coloneqq$ 15194313278609724406 vid="EAyo3_zJj5c" category $=$ "4" title="Youtube Data API V3 Video Search Example" channel $=$ "UCR6d0EiC3G4WA8-Rqji6a8g" desc(first 100 characters) $=$ "Youtube Data API V3 Video Search Example   
Welcome Folks My name is Kiki and Welcome to Coding Shik....."   
[p:274][s:8754][r:186] wad_vf_taskproc_cacheResp(1048):vf filter cache hit, item $\equiv$ 0x7f116dacc060   
[p:274][s:8754][r:186] wad_vfasync_task_run(1491): end of async task ret $\equiv$ 0   
[p:274][s:8754][r:186] wad_vfAsync_task Procasync_result(1686):task $\equiv$ 0x7f118657e7a0

```txt
item=0x7f116dacc060  
[p:274][s:8754][r:186] wad_vf_SYNC_task_processasync_result(1721): ctx(0x7f118502d1f8) channel  
UCR6d0Eic3G4WA8-Rqji6a8g not match  
[p:274][s:8754][r:186] wad_vf_SYNC_task_processasync_result(1733): ctx(0x7f118502d1f8) category  
result is block  
[p:274][s:8754][r:186] wad_vfc_client_add(230): oid=15194313278609724406 
```

# Filtering based on YouTube channel

Video filtering can be configured to filter any or specific YouTube channels. When a video matches a YouTube channel, the video will take the corresponding action of allow, monitor, or block. Video filtering is only supported in proxy-based inspection mode, and deep inspection must be enabled in the firewall policy. 

The YouTube API key must be configured when using this feature in conjunction with filtering based on FortiGuard categories. See YouTube API key for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/30f39e5ac5a6c846a80eecec6a2a52179a12fbb8d330007231236ba62cc66728.jpg)


Videos are filtered based on their sequence order, which could allow for specific categorization. A category can be blocked, but certain channels within that category can be allowed. If no match is found, then the video will be subjected to an implicit rule and allowed to pass through See Basic configuration for an example. 

# Identifying the YouTube channel ID

The following table lists how to identify the YouTube channel ID based on different YouTube video URLs formats: 

<table><tr><td>Video URL</td><td>Channel ID</td></tr><tr><td>www.youtube.com/channel/&lt;channel-id&gt;</td><td>&lt;channel-id&gt; indicates the ID for the channel.</td></tr><tr><td rowspan="3">www.youtube.com/user/&lt;user-id&gt;</td><td>Open the page source and locate:</td></tr><tr><td>&lt;meta itemprop=&quot;channelId&quot; content=&quot;&lt;channel-id&gt;&quot;&gt;</td></tr><tr><td>&lt;channel-id&gt; indicates the channel ID for the user page.</td></tr><tr><td rowspan="3">www.youtube.com/watch?v=&lt;string&gt;</td><td>Open the page source and locate:</td></tr><tr><td>&lt;meta itemprop=&quot;channelId&quot; content=&quot;&lt;channel-id&gt;&quot;&gt;</td></tr><tr><td>&lt;channel-id&gt; indicates the channel ID for the video.</td></tr></table>

# Basic configuration

In this example, the Knowledge category in the video filter is configured to be blocked. The YouTube channel filter list is configured with the action set to monitor, which effectively creates an allowlist. The 

Fortinet YouTube channel ID UCJHo4AuVomwMRzgkA5DQEOA is allowed. This example uses the category_ filter video filter profile and client_yt_v4 firewall policy configured in Filtering based on FortiGuard categories on page 2201. 

# To configure a video filter based on a YouTube channel in the GUI:

1. Go to Security Profiles $>$ Video Filter, select the Video Filter Profile tab, and edit channel_filter. 

2. In the Filters table, click Create new. 

3. Set the Type to the Channel. 

4. Set the Action to Monitor. 

5. Set the Channel to Specify and enter the Channel ID, UCJHo4AuVomwMRzgkA5DQEOA. 

6. Click OK to save the filter. 

7. Click OK to save the video filter profile. 

# To configure a video filter based on a YouTube channel in the CLI:

```txt
config videofilter profile  
edit "category_filter"  
config filters  
edit 2  
set type channel  
set channel "UCJHo4AuVomwMRzgkA5DQEOA"  
set action monitor  
set log enable  
next  
end  
next 
```

# Verifying the configuration

Perform a search from a client for a video on YouTube that falls under the Knowledge category, such as any video from the Udemy channel. The result is a blocked video. However, searching for a video from the Fortinet YouTube channel results in an accessible video. 

# Sample logs:

```txt
1: date=2023-12-13 time=09:33:20 eventtime=1702488800873289004 tz=-0800" logid="0347013664"
type="utm" subtype="webfilter" eventtype="videofilter-category" level="warning" vd="root"
msg="Video category is blocked."
sessionid=33099 srcip=13.13.13.13 dstip=108.177.98.136 srcport=58844 dstport=443 srcintf="port2"
srcintfrole="undefined" dstintf="port1" dstintfrole="undefined" proto=6 httpmethod="POST"
service="HTTPS" action="blocked" videoinforesource="FortiGuard" profile="category_filter"
videoid="hG-rVFM62J4" videocategoryid=4 videocategoryname="Knowledge" hostname="www.youtube.com"
agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KH"
referralurl="https://www.youtube.com/results?search_query=udemy"
url="https://www.youtube.com/youtu/v1/play?key=AIzaSyAO_FJ2S1qU8Q4STEHLGCilw_Y9_11qcW8&prettyPrint=false" 
```

```txt
2: date=2023-12-13 time=09:30:29 eventtime=1702488629127408526 tz=-0800" logid="0348013681"
type="utm" subtype="webfilter" eventtype="videofilter-channel" level="notice" vd="root" msg="Video
channel is monitored." policyid=1 poluuid="f4fe48a4-938c-51ee-8856-3e84e3b24af4" sessionid=32740
srcip=13.13.13.13 dstip=142.251.211.238 srcport=58685 dstport=443 srcintf="port2"
srcintfrole="undefined" dstintf="port1" dstintfrole="undefined" proto=6 httpmethod="POST"
service="HTTPS" action="passthrough" videoinforesource="API" profile="category_filter"
videoid="PZzW7rYMUJw" videochannelid="UCJHo4AuVomwMRzgkA5DQEOA" hostname="www.youtube.com"
agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KH"
referralurl="https://www.youtube.com/watch?v=PZzW7rYMUJw"
url="https://www.youtube.com/youtu.bei/v1/player?key=AIzaSyAO_FJ2S1qU8Q4STEHLGCilw_Y9_
11qcW8&prettyPrint=false" 
```

# Filtering based on title

Video filtering can be configured to filter using keyword-based filters for video titles. When a video’s title matches the configured keyword, the video filter will take the corresponding action of allow, monitor, or block. Video filtering is only supported in proxy-based inspection mode, and deep inspection must be enabled in the firewall policy. 

The YouTube API key must be configured to use this feature. Otherwise, the title filter will not retrieve the video information and bypass the traffic. See YouTube API key for more information. 

# Basic configuration

In this example, videos are blocked that contain the keyword, game. For information about configuring video filter keyword lists, see Example configuration. 

# To configure the video filter profile in the GUI:

1. Configure the video filter profile: 

a. Go to Security Profiles $>$ Video Filter, select the Video Filter Profile tab, and click Create new. 

b. Enter a name (title-filter-profile). 

c. In the Filters table, click Create new. 

d. Configure the filter with the following settings: 

i. Set the Type to Title. 

ii. Set the Action to Block. 

iii. Set the Keyword to test-keyword-match-or. 

iv. Click OK. 

e. Click OK to save the video filter profile. 

2. Apply the video filter in a firewall policy. 

# To configure the video filter profile in the CLI:

1. Configure the video filter profile: 

```txt
config videofilter profile  
edit "title-filter-profile"  
config filters  
edit 1  
set type title  
set keyword 1  
set action block  
set log enable  
next  
end  
next 
```

2. Apply the video filter in a firewall policy. 

# Verifying the configuration

From a client, search for a video in YouTube named "How To Use Python Steam API || Steam game API python". The video is blocked. 

# Sample log:

```txt
6: date=2023-11-24 time=09:51:30 eventtime=1700848289598975941 tz=-0800" logid="0350013712"
type="utm" subtype="webfilter" eventtype="unknown" level="warning" vd="vdom1" msg="Video title is blocked."
policyid=1 poluuid="19841eb8-841c-51ee-7047-6a6860eb3522" sessionid=384813810
srcip=10.1.100.141 dstip=142.251.33.110 srcport=21473 dstport=443 srcinf=port2"
srcinfrole="undefined" dstinf="port1" dstinfrole="undefined" proto=6 httpmethod="GET"
service="HTTPS" action="blocked" videoinfosource="API" profile="title-filter-profile"
videoid="LaRHkSVvDjI" videotitle="How To Use Python Steam API || Steam game API python"
hostname="www.youtube.com" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KH" url="https://www.youtube.com/watch?v=LaRHkSVvDjI" 
```

# Filtering based on description

Video filtering can be configured to filter using keyword-based filters for video descriptions. When a video’s description matches the configured keyword, the video filter will take the corresponding action of allow, monitor, or block. The description filter supports the first 100 characters of the video description. Video filtering is only supported in proxy-based inspection mode, and deep inspection must be enabled in the firewall policy. 

The YouTube API key must be configured to use this feature. Otherwise, the description filter will not retrieve the video information and bypass the traffic. See YouTube API key for more information. 

# Basic configuration

In this example, videos are blocked where the description contains the keyword, API. For information about configuring video filter keyword lists, see Example configuration. 

# To configure the video filter profile in the GUI:

1. Configure the video filter profile: 

a. Go to Security Profiles $>$ Video Filter, select the Video Filter Profile tab, and click Create new. 

b. Enter a name (test-description-filter). 

c. In the Filters table, click Create new. 

d. Configure the filter with the following settings: 

i. Set the Type to Description. 

ii. Set the Action to Block. 

iii. Set the Keyword to test-keyword-match-all. 

iv. Click OK. 

e. Click OK to save the video filter profile. 

2. Apply the video filter in a firewall policy. 

# To configure the video filter profile in the CLI:

1. Configure the video filter profile: 

```txt
config videofilter profile  
edit "test-description-filter"  
config filters  
edit 1  
set type description  
set keyword 2  
set action block  
set log enable  
next  
end  
next 
```

2. Apply the video filter in a firewall policy. 

# Verifying the configuration

From a client, search for a video in YouTube named "Postman Tutorial #7 - HTTP Methods GET and POST in Postman". The description contains the text, "POSTMAN TUTORIAL - Complete API Testing and API Test Automation Course using Postman Tool...", so the video is blocked. 

# Sample log:

```html
4: date=2023-11-24 time=16:08:51 eventtime=1700870931146681788 tz=-0800" logid="0351013728"
type="utm" subtype="webfilter" eventtype="unknown" level="warning" vd="vdom1" msg="Video 
```

```html
description is blocked." policyid=1 poluuid="090ca600-83e4-51ee-158a-a920cff8f892" sessionid=100211 srcip=10.1.100.141 dstip=142.250.69.206 srcport=24948 dstport=443 srcintf="port2" srcintfrole="undefined" dstintf="port1" dstintfrole="undefined" proto=6 httpmethod="GET" service="HTTPS" action="blocked" videoinfoSource="API" profile="test-description-filter" videoid="pUGmhtqVJRk" videodesc="Get all my courses for USD 5.99/Month - https://bit.ly/all-c..." hostname="www.youtube.com" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KH" url="https://www.youtube.com/watch?v=pUGmhtqVJRk" 
```

# Configuring a video filter keyword list

Users have the ability to filter videos based on the video titles and descriptions by defining a video filter keyword. Multiple keywords can be defined using a wildcard or regular expression, and can be used with AND/OR logic options. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/d5d9e2fb2c3db22288a3e4b7b1fac5931e024a02b2dd09c93210ac6dfa1f7cb7.jpg)


Unicode emoji character code is currently not supported. 

# Configure the video filter keyword list in the GUI:

1. Go to Security Profiles $>$ Video Filter, select the Video Filter Keyword tab, and click Create new. 

2. Configure the following: 

<table><tr><td>Name</td><td>Enter a name.</td></tr><tr><td>Match operator</td><td>Select the match operator.
• Any: match any keyword (OR logic)
• All: match all keywords (AND logic)</td></tr></table>

3. Create the keywords: 

a. In the Keywords table, click Create new. 

b. Configure the following: 

<table><tr><td>Pattern</td><td>Enter a regular expression or wildcard pattern string.</td></tr><tr><td>Pattern type</td><td>Select the pattern type.
• Wildcard: suitable for basic search
• Regular Expression: suitable for advanced search</td></tr><tr><td>Status</td><td>Set the status.
• Enable: consider this keyword
• Disable: ignore this keyword</td></tr></table>

c. Click OK. 

4. Click OK to save the keyword list. 

# Configure the video filter keyword list in the CLI:

```txt
config videoofilter keyword edit <id> set name <string> set match {or | and} config word edit <name> set pattern-type {wildcard | regex} set status {enable | disable} next end next end 
```

# Example configuration

In this example, two keywords, API and game, are created with the wildcard and regular expression types, respectively. The match operator is set to Any. 

# Configure the video filter keyword list in the GUI:

1. Go to Security Profiles $>$ Video Filter, select the Video Filter Keyword tab, and click Create new. 

2. Enter a name (test-keyword-match-or) and set Match operator to Any. 

3. In the Keywords table, click Create new. 

4. Configure the API keyword with the following settings: 

a. In the Pattern field, enter API. 

b. Set the Pattern type to Wildcard. 

c. Click OK. 

5. Click Create new. 

6. Configure the game keyword with the following settings: 

a. In the Pattern field, enter Game. 

b. Set the Pattern type to Regular Expression. 

c. Click OK. 

7. Click OK to save the keyword list. 

# Configure the video filter keyword list in the CLI:

```tcl
config videofilter keyword  
edit 1  
set name "test-keyword-match-or"  
set match or  
config word  
edit "API"  
set pattern-type wildcard  
set status enable  
next 
```

```txt
edit "Game" set pattern-type regex set status enable next end next end 
```

# Replacement messages displayed in blocked videos

When a user visits a video directly by a URL, a full page replacement message is displayed. When a user loads a video from the YouTube website (homepage or recommended videos), the page loads and the replacement message is displayed in the video frame. For more information about configuring video filters, see Filtering based on FortiGuard categories on page 2201 and Filtering based on YouTube channel on page 2206. 

# Example 1: blocking the video based on the URL

In this example, the user entered the URL of a blocked channel ID in their browser. The replacement message is displayed in the browser (full page). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/1381cd29082e9ebb302b8f6b8b1991fbbcedba5278cf801045850b8bb66dc25f.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/525864c70d83266b3606bdc4b41507298a044106d6e9345d64fef734886b4fcd.jpg)


# Example 2: blocking the video based on channel ID on YouTube

In this example, the user visited a blocked channel ID on the YouTube website. The replacement message is displayed in the video frame. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/f46f469a0f69e6c9586aec20867329854f3027db7fb5eb97c93fafcf8177a507.jpg)


# Example 3: blocking the video based on FortiGuard category on YouTube

In this example, the user visited a video on the YouTube website that belongs to a blocked FortiGuard category. The replacement message is displayed in the video frame. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/76843d250c5394b7565426fdda06c3807771e4ceff3a95250d3fea38a957ddd6.jpg)


# DNS filter

You can apply DNS category filtering to control user access to web resources. You can customize the default profile, or create your own to manage network user access and apply it to a firewall policy, or you can add it to a DNS server on a FortiGate interface. For more information about configuring DNS, see DNS on page 316. 

When both a DNS and a web filter are configured on a firewall policy, the DNS filter takes precedence. If certificate inspection is also used, the web filter replacement message might be shown instead of the SDNS block page. If both filters are set to block, SSL inspection is set to certificate inspection, and the destination web traffic is HTTPS, then the client receives a redirect to the SDNS server, which is then blocked by the web filter because the redirect URL cannot pass the certificate inspection. 

DNS filtering has the following features: 

l FortiGuard Filtering: filters the DNS request based on the FortiGuard domain rating. 

l Botnet C&C domain blocking: blocks the DNS request for the known botnet C&C domains. 

l External dynamic category domain filtering: allows you to define your own domain category. 

l DNS safe search: enforces Google, Bing, and YouTube safe addresses for parental controls. 

l Local domain filter: allows you to define your own domain list to block or allow. 

l External IP block list: allows you to define an IP block list to block resolved IPs that match this list. 

l DNS translation: maps the resolved result to another IP that you define. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/24d42cdd4cb73a9db6aad28470d7fb1b368fa465ca498c210d035d677a3a455c.jpg)


Some DNS filter features require a subscription to FortiGuard Web Filtering. 

DNS filtering connects to the FortiGuard secure DNS server over anycast by default. For more information about this configuration, see DNS over TLS and HTTPS on page 350. 

The IPS engine handles the DNS filter in flow mode policies and queries the FortiGuard web filter server for FortiGuard categories. In proxy mode, the DNS proxy daemon handles the DNS filter and queries the FortiGuard SDNS server for FortiGuard categories. When a DNS filter profile is enabled in config system dns-server, the DNS proxy daemon handles the traffic. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/e10b91ec4598813adde978eff49fae99b7b3283523e3cd4c2261443c7d3fe479.jpg)


A DNS filter profile can be applied in a policy to scan DNS traffic traversing the FortiGate (see Configuring a DNS filter profile on page 2216), or applied on the DNS server interface (see Applying DNS filter to FortiGate DNS server on page 2240). 

# DNS filter behavior in proxy mode

In cases where the DNS proxy daemon handles the DNS filter (described in the preceding section) and if DNS caching is enabled (this is the default setting), then the FortiGate will respond to subsequent DNS queries using the result in the DNS cache and will not forward these queries to a real DNS server. 

There are two options to disable this behavior: 

l Disable DNS caching globally. 

l Remove the DNS filter profile from the proxy mode firewall policy or from the DNS server configured on a FortiGate interface. 

# To disable DNS caching globally:

```txt
config system dns set dns-cache-limit 0 end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/a682b7361806032dd67ffe5ecea8bf3bdd0fd84e4a6fe3176bfbd8dead36487f.jpg)


There will be a performance impact to DNS queries since each query will not be cached, and will be forwarded to a real DNS server. 

# FortiGuard DNS rating service

DNS over TLS connections to the FortiGuard secure DNS server is supported. The CLI options are only available when fortiguard-anycast is enabled. DNS filtering connects to the FortiGuard secure DNS server over anycast by default. 

# To configure DoT to the secure DNS server in the CLI:

```txt
config system fortiguard set fortiguard-anycast enable set fortiguard-anycast-source fortinet set anycast-sdns-server-ip 0.0.0.0 set anycast-sdns-server-port 853   
end 
```

The following topics provide information about DNS filters: 

l Configuring a DNS filter profile on page 2216 

l FortiGuard category-based DNS domain filtering on page 2221 

l Botnet C&C domain blocking on page 2225 

l DNS safe search on page 2229 

l Local domain filter on page 2231 

l DNS translation on page 2235 

l Applying DNS filter to FortiGate DNS server on page 2240 

l DNS inspection with DoT and DoH on page 2241 

l DNS over QUIC and DNS over HTTP3 for transparent and local-in DNS modes on page 2245 

l Troubleshooting for DNS filter on page 2250 

# Configuring a DNS filter profile

A DNS filter profile contains settings that enable or disable various forms of DNS filtering, including: 

l FortiGuard filtering 

l Botnet C&C domain blocking 

l DNS safe search 

l External dynamic category domain filtering 

l Local domain filter 

l External IP block list 

l DNS translation 

Once a DNS filter is configured, it can be applied to a firewall policy, or on a FortiGate DNS server if one is configured. In the following basic example, a DNS filter is created and applied to a firewall policy to scan DNS queries that pass through the FortiGate. 

# To configure a DNS filter profile in the GUI:

1. Go to Security Profiles $>$ DNS Filter and click Create New, or edit an existing profile. 

2. Configure the settings as needed. 

<table><tr><td>Name</td><td>Enter a unique name for the profile.</td></tr><tr><td>Comments</td><td>Enter a comment (optional).</td></tr><tr><td>Redirect botnet C&amp;C requests to Block Portal</td><td>Enable to block botnet website access at the DNS name resolution stage. See Botnet C&amp;C domain blocking on page 2225 for more details.</td></tr><tr><td>Enforce 'Safe Search' on Google, Bing, YouTube</td><td>Enable to avoid explicit and inappropriate results in the Google, Bing, and YouTube search engines. See DNS safe search on page 2229 for more details.</td></tr><tr><td>Restrict YouTube Access</td><td>When Enforce 'Safe Search' on Google, Bing, YouTube is enabled, select either Strict or Moderate to restrict YouTube access by responding to DNS resolutions with CNAME restrict.youtube.com and restrictmoderate.youtube.com respectively.</td></tr><tr><td>FortiGuard Category Based Filter</td><td>Enable to use the FortiGuard domain rating database to inspect DNS traffic. A FortiGuard Web Filter license is required to use this option.Expand the category groups in the table to view and edit the FortiGuard category settings to Allow, Monitor, or Redirect to Block Portal. See FortiGuard category-based DNS domain filtering on page 2221 for more details.</td></tr><tr><td>Static Domain Filter</td><td>This section includes options related to the static domain filter.</td></tr><tr><td>Domain Filter</td><td>Enable to define local static domain filters to allow or block specific domains. The local domain filter has a higher priority than the FortiGuard category-based domain filter.Click Create New in the table to add a domain filter and configure the following settings.Domain: enter a domain.Type: select Simple, Reg. Expression, or Wildcard.Action: select Redirect to Block Portal, Allow, or Monitor.Status: select Enable or Disable.See Local domain filter on page 2231 for more details.</td></tr><tr><td>External IP Block Lists</td><td>Enable to add one or more external IP block lists. See IP address external feed on page 4381 for more details.</td></tr><tr><td>DNS Translation</td><td>Enable to translate a DNS resolved IP address to another IP address specified on a per-policy basis.Click Create New in the table to add a DNS translation and configure the following settings.Type: select IPv4 or IPv6 Original Destination: enter the address of a host or subnet that you want translated. When a resolved address in a DNS response</td></tr><tr><td></td><td>matches this destination, the FortiGate will replace the address with the address in Translated Destination.
• Translated Destination: enter the address of a host or subnet that you want the resolved address to be translated to.
• Network Mask: enter the netmask for the original and translated destination. If a single host is used for the original and translated destination, set the netmask to 255.255.255.255.
• Status: select Enable or Disable.
Enabling DNS translation will override matching DNS responses with translated IPs. See DNS translation on page 2235 for more details.</td></tr><tr><td>Options</td><td>This section includes other options related to the DNS filter.</td></tr><tr><td>Redirect Portal IP</td><td>Set the IP address of the SDNS redirect portal. Select Use FortiGuard Default, or Specify and enter the IP address.
When FortiGuard Category Based Filter categories are set to Redirect to Block Portal, the DNS response will use this IP address in its response to the client. If the client is accessing the domain on a web browser, they will be redirected to the block portal page on this address.</td></tr><tr><td>Allow DNS requests when a rating error occurs</td><td>Enable to allow all domains when FortiGuard DNS servers fail, or they are unreachable from the FortiGate. When this happens, a log message is recorded in the DNS logs by default.</td></tr><tr><td>Log all DNS queries and responses</td><td>Enable to log all domains visited (detailed DNS logging).</td></tr><tr><td>Strip Encrypted Client Hello service parameters</td><td>Enable removal of the ECH service parameter from supporting DNS RRs.
ECH information is stripped from DoH responses, forcing the browser to not use ECH for TLS connections.</td></tr></table>

# 3. Click OK.

# To apply a DNS filter profile to a policy in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New, or edit an existing policy. 

2. In the Security Profiles section, enable DNS Filter and select the DNS filter. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/006658335649e0a36a5e769d21f8a62c4486edab722bf804156f35b8b46b7d70.jpg)


3. Configure the other settings as needed. 

4. Click OK. 

# Redirecting to default Block Portal

By default, FortiGate redirects traffic to the FortiGuard SDNS block portal at 208.91.112.55, which is owned and hosted by Fortinet. When opening a blocked destination in the browser, two behaviors may occur: 

l When opening a HTTP page, the blocked page is hosted on HTTP/80 and displays without errors. 

l When opening a HTTPS page, the blocked page is hosted on HTTPS/443 and results in a warning. The warning is expected because the blocked page is redirected to the blocked portal on 208.91.112.55, but the page is served in HTTPS using the domain of the destination that the user is trying to reach. Therefore, a Fortinet CA must resign the SSL certificate in order to display the block page content. The Fortinet CA cannot be trusted natively because it is not a publicly trusted CA. As such, when you review the CA issuer, you find that the Common Name of the CA specifically indicates Fortinet Untrusted CA. 

# Certificate

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/1caa92ada28259bb95daa0db17fc448929f95bbbab70a55f6d2d661873fb37e9.jpg)


# CLI-only settings

The following DNS filter profile settings can only be configured in the CLI: 

```txt
config dnsfilter profile edit <name> set block-action {block | redirect | block-servfail} set sdns-ftgd-err-log {enable | disable} next end 
```

```txt
block-action {block | redirect | block-servfail} Set the action to take for blocked domains: - block: return NXDOMAIN for blocked domains. - redirect: redirect blocked domains to SDNS portal (default). - block-servfail: return SERVFAIL for blocked domains. When a FortiGuard or local domain filter category is set to Redirect to Block Portal in the GUI, the action is set to block in the CLI. By default, the block-action applied to a DNS profile is set to redirect.   
sdns-ftgd-err-log {enable | disable} Enable/disable FortiGuard SDNS rating error logging (default = enable). 
```

# To configure a DNS filter profile in the CLI:

```tcl
config dnsfilter profile  
edit "demo"  
set comment ''  
config domain-filter  
unset domain-filter-table  
end  
config ftgd-dns  
set options error-allow  
config filters  
edit 2  
set category 2  
set action monitor  
next  
edit 7  
set category 7  
set action block  
next  
...  
edit 22  
set category 0  
set action monitor  
next  
end  
end  
set log-all-domain enable  
set sdns-ftgd-err-log enable 
```

```tcl
set sdns-domain-log enable  
set block-action redirect  
set block-botnet enable  
set safe-search enable  
set redirect-portal 93.184.216.34  
set youtube-restrict strict  
set strip-ech enable  
next  
end 
```


To apply a DNS filter profile to a policy in the CLI:


```txt
config firewall policy edit 1 set name"Demo" set srcintf "port10" set dstintf "port9" set srcaddr "all" set dstaddr "all" set action accept set schedule "always" set service "ALL" set utm-status enable set inspection-mode proxy set logtraffic all set fsso disable set dnsfilter-profile "demo" set profile-protocol-options "default" set ssl-ssh-profile "deep-inspection" set nat enable next end 
```

# FortiGuard category-based DNS domain filtering

You can use the FortiGuard category-based DNS domain filter to inspect DNS traffic. This makes use of FortiGuard's continuously updated domain rating database for more reliable protection. 

A DNS filter profile can be applied in a policy to scan DNS traffic traversing the FortiGate (see Configuring a DNS filter profile on page 2216), or applied on the DNS server interface (see Applying DNS filter to FortiGate DNS server on page 2240). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/15d7f055e9d3b0628cd1c87947cf79d141a5a97ccf5fe676b78f3d429d22b744.jpg)


The FortiGate must have a FortiGuard Web Filter license to use the FortiGuard category-based filter. 

# To configure FortiGuard category-based DNS domain filtering in the GUI:

1. Go to Security Profiles $>$ DNS Filter and click Create New, or edit an existing profile. 

2. Enable FortiGuard Category Based Filter. 

3. Select the category and then select Allow, Monitor, or Redirect to Block Portal for that category. 

4. In the Options section, select a setting for Redirect Portal IP. Select either Use FortiGuard Default (208.91.112.55) or click Specify and enter another portal IP. The FortiGate will use the portal IP to replace the resolved IP in the DNS response packet. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/3545c765accd906de818df4ab3bdc449a65be9445bfaa0d02b6bed7139658fc0.jpg)


# 5. Click OK.

# To configure FortiGuard category-based DNS domain filtering in the CLI:

```txt
config dnsfilter profile  
edit "demo"  
set comment ''  
config domain-filter  
unset domain-filter-table  
end  
config ftgd-dns  
set options error-allow  
config filters  
edit 2  
set category 2  
set action monitor  
next  
edit 7  
set category 7  
set action monitor  
next  
...  
edit 22 
```

```txt
set category 0 set action monitor next end end set log-all-domain enable set sdns-ftgd-err-log enable set sdns-domain-log enable set block-action{redirect|block} set block-botnet enable set safe-search enable set redirect-portal93.184.216.34 set youtube-restrict strict next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/c25e8981ed13f751ca111ee2a0b7d5655f592b68798115aeaf52d98aec977106.jpg)


You can use the get webfilter categories command to determine the web filtering category that corresponds to a given category ID. 

# Verifying the logs

From your internal network PC, use a command line tool, such as dig or nslookup, to do a DNS query for some domains. For example: 

```asm
#dig www.example.com
;; ->HEADER<-opcode: QUERY; status: NOERROR; id: 61252
;; Flags: qr rd ra; QUERY: 1; ANSWER: 1; AUTHORITY: 13; ADDITIONAL: 11
};
QUESTION SECTION:
;; www.example.com. IN A
;; ANSWER SECTION:
www.example.com. 17164 IN A 93.184.216.34
;; AUTHORITY SECTION:
com. 20027 IN NS h.gtld-servers.net.
com. 20027 IN NS i.gtld-servers.net.
com. 20027 IN NS f.gtld-servers.net.
com. 20027 IN NS d.gtld-servers.net.
com. 20027 IN NS j.gtld-servers.net.
com. 20027 IN NS l.gtld-servers.net.
com. 20027 IN NS e.gtld-servers.net.
com. 20027 IN NS a.gtld-servers.net.
com. 20027 IN NS k.gtld-servers.net.
com. 20027 IN NS g.gtld-servers.net.
com. 20027 IN NS m.gtld-servers.net.
com. 20027 IN NS c.gtld-servers.net.
com. 20027 IN NS b.gtld-servers.net. 
```

```txt
;; ADDITIONAL SECTION: 
```

```txt
a.gtld-servers.net. 21999 IN A 192.5.6.30  
a.gtld-servers.net. 21999 IN AAAA 2001:503:a83e::2:30  
b.gtld-servers.net. 21997 IN A 192.33.14.30  
b.gtld-servers.net. 21997 IN AAAA 2001:503:231d::2:30  
c.gtld-servers.net. 21987 IN A 192.26.92.30  
c.gtld-servers.net. 20929 IN AAAA 2001:503:83eb::30  
d.gtld-servers.net. 3340 IN A 192.31.80.30  
d.gtld-servers.net. 3340 IN AAAA 2001:500:856e::30  
e.gtld-servers.net. 19334 IN A 192.12.94.30  
e.gtld-servers.net. 19334 IN AAAA 2001:502:1ca1::30  
f.gtld-servers.net. 3340 IN A 192.35.51.30 
```

```txt
;Received 509 B   
;Time 2019-04-05 09:39:33 PDT   
;From 172.16.95.16@53(UDP) in 3.8 ms 
```

# To check the DNS filter log in the GUI:

1. Go to Log & Report $>$ Security Events. 

2. Click the DNS Query card name. There are logs for the DNS traffic that just passed through the FortiGate with the FortiGuard rating for the domain name. 

<table><tr><td>Date/Time</td><td>Sub Type</td><td>Source</td><td>Domain Name</td><td>Query Type</td><td>Policy</td><td>Message</td><td>Domain Filter List</td><td>Category</td><td>Category Description</td><td>Domain Filter Index</td><td>#</td></tr><tr><td>2019/04/05 09:39:34</td><td>dns</td><td>10.1.100.18</td><td>www.example.com</td><td>A</td><td>1</td><td>Domain is monitored</td><td></td><td>52</td><td>Information Technology</td><td></td><td>1</td></tr><tr><td>2019/04/05 09:39:34</td><td>dns</td><td>10.1.100.18</td><td>www.example.com</td><td>A</td><td>1</td><td></td><td></td><td></td><td></td><td></td><td>2</td></tr></table>

# To check the DNS filter log in the CLI:

# execute log filter category utm-dns 

# execute log display 

2 logs found. 

2 logs returned. 

```html
1: date=2019-04-05 time=09:39:34 logid="1501054802" type="utm" subtype="dns" eventtype="dns-response" level="notice" vd="vdom1" eventtime=1554482373 policyid=1 sessionid=50868 srcip=10.1.100.18 srcport=34308 srcintf="port10" srcintfrole="undefined" dstip=172.16.95.16 dstport=53 dstintf="port9" dstintfrole="undefined" proto=17 profile="demo" xid=17647 qname="www.example.com" qtype="A" qtypeof=1 qclass="IN" ipaddr="93.184.216.34" msg="Domain is monitored" action="pass" cat=52 catdesc="Information Technology" 
```

```html
2: date=2019-04-05 time=09:39:34 logid="1500054000" type="utm" subtype="dns" eventtype="dns-query" level="information" vd="vdom1" eventtime=1554482373 policyid=1 sessionid=50868 srcip=10.1.100.18 srcport=34308 srcintf="port10" srcintfrole="undefined" dstip=172.16.95.16 dstport=53 dstintf="port9" dstintfrole="undefined" proto=17 profile="demo" xid=17647 qname="www.example.com" qtype="A" qtypeof=1 qclass="IN" 
```

# Botnet C&C domain blocking

FortiGuard Service continually updates the botnet C&C domain list. The botnet C&C domain blocking feature can block the botnet website access at the DNS name resolving stage. This provides additional protection for your network. 

A DNS filter profile can be applied in a policy to scan DNS traffic traversing the FortiGate (see Configuring a DNS filter profile on page 2216), or applied on the DNS server interface (see Applying DNS filter to FortiGate DNS server on page 2240). 

# To configure botnet C&C domain blocking in the GUI:

1. Go to Security Profiles $>$ DNS Filter and click Create New, or edit an existing profile. 

2. Enable Redirect botnet C&C requests to Block Portal. 

3. Optionally, click the botnet package link. The Botnet C&C Domain Definitions pane opens, which displays the latest list. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/e8fdc9ede8ae3d6f74d6f0bc1a5d72beff289a25d831f4581ed2ad57114bcd06.jpg)


4. Configure the other settings as needed. 

5. Click OK. 

# To configure botnet C&C domain blocking in the CLI:

```txt
config dnsfilter profile  
edit "demo"  
set comment ''  
config domain-filter  
unset domain-filter-table  
end  
config ftgd-dns  
set options error-allow 
```

```txt
config filters end end set log-all-domain enable set sdns-ftgd-err-log enable set sdns-domain-log enable set block-action block set block-botnet enable set safe-search enable set redirect-portal 208.91.112.55 set youtube-restrict strict next end 
```

# Verifying the logs

Select a botnet domain from that list. From your internal network PC, use a command line tool, such as dig or nslookup, to send a DNS query to traverse the FortiGate. For example: 

```txt
#dig canind.co
; ->HEADER<-- opcode: QUERY; status: NOERROR; id: 997
; Flags: qr rd; QUERY: 1; ANSWER: 1; AUTHORITY: 0; ADDITIONAL: 0
; QUESTION SECTION:
; canind.co. IN A
; ANSWER SECTION:
canind.co. 60 IN A 208.91.112.55
; Received 43 B
; Time 2019-04-05 09:55:21 PDT
; From 172.16.95.16@53(UDP) in 0.3 ms 
```

The botnet domain query was blocked and redirected to the portal IP (208.91.112.55) . 

# To check the DNS filter log in the GUI:

1. Go to Log & Report $>$ Security Events. 

2. Click the DNS Query card name to view the DNS query blocked as a botnet domain. 

<table><tr><td>Date/Time</td><td>Sub Type</td><td>Source</td><td>Domain Name</td><td>Query Type</td><td>Policy</td><td>Message</td><td>Domain Filter List</td><td>Category</td><td>Category Description</td></tr><tr><td>2019/04/04 16:43:59</td><td>dns</td><td>10.1.100.18</td><td>canind.co</td><td>A</td><td>1</td><td>Domain was blocked by dns botnet C&amp;C</td><td></td><td></td><td></td></tr><tr><td>2019/04/04 16:43:59</td><td>dns</td><td>10.1.100.18</td><td>canind.co</td><td>A</td><td>1</td><td></td><td></td><td></td><td></td></tr></table>

# To check the DNS filter log in the CLI:

```txt
(vdom1) # execute log filter category utm-dns 
```

(vdom1) # execute log display 

2 logs found. 

2 logs returned. 

```txt
1: date=2019-04-04 time=16:43:59 logid="1501054601" type="utm" subtype="dns" eventtype="dns-response" level="warning" vd="vdom1" eventtime=1554421439 policyid=1 sessionid=14135
srcip=10.1.100.18 srcport=57447 srcintf="port10" srcintfrole="undefined" dstip=172.16.95.16
dstport=53 dstintf="port9" dstintfrole="undefined" proto=17 profile="demo" xid=24339
qname="canind.co" qtype="A" qtypeval=1 qclass="IN" msg="Domain was blocked by dns botnet C&C"
action="redirect" botnetdomain="canind.co"
2: date=2019-04-04 time=16:43:59 logid="1500054000" type="utm" subtype="dns" eventtype="dns-query"
level="information" vd="vdom1" eventtime=1554421439 policyid=1 sessionid=14135 srcip=10.1.100.18
srcport=57447 srcintf="port10" srcintfrole="undefined" dstip=172.16.95.16 dstport=53
dstintf="port9" dstintfrole="undefined" proto=17 profile="demo" xid=24339 qname="canind.co"
qtype="A" qtypeval=1 qclass="IN" 
```

# Botnet C&C IPDB blocking

FortiOS also maintains a botnet C&C IP address database (IPDB). If a DNS query response IP address (resolved IP address) matches an entry inside the botnet IPDB, this DNS query is blocked by the DNS filter botnet C&C. 

# To view the botnet IPDB list in the CLI:

```python
(global) # diagnose sys botnet list 9000 10  
9000. proto=TCP ip=103.228.28.166, port=80, rule_id=7630075, name_id=3, hits=0  
9001. proto=TCP ip=5.9.32.166, port=481, rule_id=4146631, name_id=7, hits=0  
9002. proto=TCP ip=91.89.44.166, port=80, rule_id=48, name_id=96, hits=0  
9003. proto=TCP ip=46.211.46.166, port=80, rule_id=48, name_id=96, hits=0  
9004. proto=TCP ip=77.52.52.166, port=80, rule_id=48, name_id=96, hits=0  
9005. proto=TCP ip=98.25.53.166, port=80, rule_id=48, name_id=96, hits=0  
9006. proto=TCP ip=70.120.67.166, port=80, rule_id=48, name_id=96, hits=0  
9007. proto=TCP ip=85.253.77.166, port=80, rule_id=48, name_id=96, hits=0  
9008. proto=TCP ip=193.106.81.166, port=80, rule_id=48, name_id=96, hits=0  
9009. proto=TCP ip=58.13.84.166, port=80, rule_id=48, name_id=96, hits=0 
```

Select an IP address from the IPDB list and use a reverse lookup service to find its corresponding domain name. From your internal network PC, use a command line tool, such as dig or nslookup, to query this domain and verify that it is blocked by the DNS filter botnet C&C. For example: 

```txt
dig cpe-98-25-53-166.sc.res.rr.com  
;; ->HEADER<<- opcode: QUERY; status: NOERROR; id: 35135  
;; Flags: qr rd; QUERY: 1; ANSWER: 1; AUTHORITY: 0; ADDITIONAL: 0  
;; QUESTION SECTION:  
;; cpe-98-25-53-166.sc.res.rr.com. IN A  
;; ANSWER SECTION:  
cpe-98-25-53-166.sc.res.rr.com. 60 IN A 208.91.112.55  
;; Received 64 B 
```

```txt
;; Time 2019-04-05 11:06:47 PDT  
;; From 172.16.95.16@53(UDP) in 0.6 ms 
```

Since the resolved IP address matches the botnet IPDB, the query was blocked and redirected to the portal IP (208.91.112.55) . 

# To check the DNS filter log in the GUI:

1. Go to Log & Report $>$ DNS Query to view the DNS query blocked by botnet C&C IPDB. 

<table><tr><td>Date/Time</td><td>Sub Type</td><td>Source</td><td>Domain Name</td><td>Query Type</td><td>Policy</td><td>Message</td><td>Domain Filter List</td><td>Category</td><td>Category Description</td></tr><tr><td>2019/04/05 11:06:48</td><td>dns</td><td>10.1.100.18</td><td>cpe-98-25-53-166.sc.res.rr.com</td><td>A</td><td>1</td><td>Domain was blocked by dns botnet C&amp;C</td><td></td><td></td><td></td></tr><tr><td>2019/04/05 11:06:48</td><td>dns</td><td>10.1.100.18</td><td>cpe-98-25-53-166.sc.res.rr.com</td><td>A</td><td>1</td><td></td><td></td><td></td><td></td></tr></table>

# To check the DNS filter log in the CLI:

(global) # execute log filter category utm-dns 

(global) # execute log display 

2 logs found. 

2 logs returned. 

1: date=2019-04-05 time=11:06:48 logid="1501054600" type="utm" subtype $=$ "dns" eventtype $=$ "dnsresponse" level ${ } . = { }$ "warning" vd $=$ "vdom1" eventtime=1554487606 policyid $^ { = 1 }$ sessionid=55232 srcip=10.1.100.18 srcport=60510 srcintf="port10" srcintfrole $^ { \ast = }$ "undefined" dstip=172.16.95.16 dstport $\mathtt { \Gamma } = 5 3$ dstintf="port9" dstintfrole $=$ "undefined" proto $^ { 1 = 1 7 }$ profile $=$ "demo" xi ${ \mathsf { d } } { = } 1 6 2 6 5$ qname $=$ "cpe-98-25-53-166.sc.res.rr.com" qtype $^ { \ast = }$ "A" qtypeval $^ { = 1 }$ qclass $=$ "IN" ipaddr $=$ "93.184.216.34" msg="Domain was blocked by dns botnet C&C" action $=$ "redirect" botnetip=98.25.53.166 

2: date $=$ 2019-04-05 time $^ { 1 = }$ 11:06:48 logid $=$ "1500054000" type $^ { \ast = }$ "utm" subtype $^ { 1 = }$ "dns" eventtype $=$ "dns-query" level $=$ "information" vd $=$ "vdom1" eventtime=1554487606 policyid $^ { = 1 }$ sessionid=55232 srcip=10.1.100.18 srcport=60510 srcintf="port10" srcintfrole $=$ "undefined" dstip=172.16.95.16 dstport $= 5 3$ dstintf $\stackrel { \cdot } { = }$ "port9" dstintfrole $=$ "undefined" proto $^ { = 1 7 }$ profile="demo" xid=16265 qname $=$ "cpe-98-25-53- 166.sc.res.rr.com" qtype $^ { \ast = }$ "A" qtypeval $^ { = 1 }$ qclass="IN" 

# To check botnet activity:

1. Go to Dashboard $>$ Status and locate the Botnet Activity widget. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/f72b69604859f849f83b84fd62be2034e5bf098fa9b1c5bd400526a6eb9b3517.jpg)


2. If you do not see the widget, click Add Widget, and add the Botnet Activity widget. 

# DNS safe search

The DNS safe search option helps avoid explicit and inappropriate results in the Google, Bing, DuckDuckGo, Qwant, and YouTube search engines. The FortiGate responds with content filtered by the search engine. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/eb81aefa0c083d70588626db785d72ef854f0dadc50251fe89daefc5424a60b9.jpg)


For individual search engine safe search specifications, refer to the documentation for Google, Bing, DuckDuckGo, Qwant, and YouTube. 

A DNS filter profile can be applied in a policy to scan DNS traffic traversing the FortiGate (see Configuring a DNS filter profile on page 2216), or applied on the DNS server interface (see Applying DNS filter to FortiGate DNS server on page 2240). 

# To configure safe search in the GUI:

1. Go to Security Profiles $>$ DNS Filter and click Create New, or edit an existing profile. 

2. Enable Enforce 'Safe search' on Google, Bing, YouTube (this setting also applies safe search on DuckDuckGo and Qwant). 

3. For Restrict YouTube Access, click Strict or Moderate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/43c2257d16acaac8aaf1bd7c64a9fbdb2e7e1936b610e3a92ee2d6b7a1456e0c.jpg)


4. Configure the other settings as needed. 

5. Click OK. 

# To configure safe search in the CLI:

```txt
config dnsfilter profile  
edit "demo"  
config ftgd-dns  
set options error-allow  
config filters  
edit 2  
set category 2  
next  
end  
set log-all-domain enable  
set block-botnet enable  
set safe-search enable  
set youtube-restrict strict  
next  
end 
```

# Verifying the logs

From your internal network PC, use a command line tool, such as dig or nslookup, and perform a DNS query on www.bing.com. For example: 

```txt
#dig www.bing.com  
;; ->>HEADER<<- opcode: QUERY; status: NOERROR; id: 46568  
;; Flags: qr rd ra; QUERY: 1; ANSWER: 2; AUTHORITY: 0; ADDITIONAL:  
;; QUESTION SECTION:  
;; www.bing.com. IN A  
;; ANSWER SECTION:  
www.bing.com. 103 IN CNAME strict.bing.com  
strict.bing.com. 103 IN A 204.79.197.220  
;; Received 67 B  
;; Time 2019-04-05 14:34:52 PDT  
;; From 172.16.95.16@53(UDP) in 196.0 ms 
```

The DNS query for www.bing.com returns with a CNAME strict.bing.com, and an A record for the CNAME. The user's web browser then connects to this address with the same search engine UI, but any explicit content search is filtered out. 

# To check the DNS filter log in the GUI:

1. Go to Log & Report $>$ Security Events. 

2. Click the DNS Query card name. 

<table><tr><td>Date/Time</td><td>Sub Type</td><td>Source</td><td>Domain Name</td><td>Query Type</td><td>Policy</td><td>Message</td><td>Domain Filter List</td><td>Category</td><td>Category Description</td></tr><tr><td>2019/04/05 14:34:53</td><td>dns</td><td>10.1.100.18</td><td>www.bing.com</td><td>A</td><td>1</td><td>DNS Safe Search enforced</td><td></td><td>41</td><td>Search Engines and Portals</td></tr><tr><td>2019/04/05 14:34:53</td><td>dns</td><td>10.1.100.18</td><td>www.bing.com</td><td>A</td><td>1</td><td></td><td></td><td></td><td></td></tr></table>

The DNS filter log in FortiOS shows a message of DNS Safe Search enforced. 

# To check the DNS filter log in the CLI:

# execute log filter category utm-dns 

# execute log display 

2 logs found. 

2 logs returned. 

1: date=2019-04-05 time=14:34:53 logid $=$ "1501054804" type $^ { \ast = }$ "utm" subtype $=$ "dns" eventtype $^ { 1 = }$ "dnsresponse" level ${ } . = { }$ "notice" vd $=$ "vdom1" eventtime=1554500093 policyid $^ { = 1 }$ sessionid=65955 srcip=10.1.100.18 srcport=36575 srcintf="port10" srcintfrole $=$ "undefined" dstip=172.16.95.16 dstport $\mathtt { \Gamma } = 5 3$ dstintf="port9" dstintfrole $=$ "undefined" proto $^ { 1 = 1 7 }$ profile $=$ "demo" xid=59573 qname $^ { \ast = }$ "www.bing.com" qtype $=$ "A" qtypeval $^ { = 1 }$ qclass="IN" ipaddr $: =$ "204.79.197.220" msg $\mathop {    }$ "DNS Safe Search enforced" action="pass" sscname $=$ "strict.bing.com" cat $= 4 1$ catdesc $=$ "Search Engines and Portals" 

2: date $=$ 2019-04-05 time=14:34:53 logid $=$ "1500054000" type $^ { \ast = }$ "utm" subtype $=$ "dns" eventtype $=$ "dns-query" level $=$ "information" vd $=$ "vdom1" eventtime $^ { \ast = }$ 1554500092 policyid $^ { = 1 }$ sessionid=65955 srcip=10.1.100.18 srcport=36575 srcintf="port10" srcintfrole="undefined" dstip=172.16.95.16 dstport $= 5 3$ 

dstintf="port9" dstintfrole $=$ "undefined" proto $^ { 1 = 1 7 }$ profile $^ { \ast = }$ "demo" xid=59573 qname $^ { 1 = }$ "www.bing.com" qtype $^ { \ast = }$ "A" qtypeval $^ { = 1 }$ qclass="IN" 

# Local domain filter

In addition to the FortiGuard category-based domain filter, you can define a local static domain filter to allow or block specific domains. 

In a DNS filter profile, the local domain filter has a higher priority than FortiGuard category-based domain filter. DNS queries are scanned and matched first with the local domain filter. 

l If the local domain filter list has no match, then the FortiGuard category-based domain filter is used. If a DNS query domain name rating belongs to the block category, the query is blocked and redirected. If the FortiGuard category-based filter has no match, then the original resolved IP address is returned to the client DNS resolver. 

l If the local domain filter action is set to block and an entry matches, then that DNS query is blocked and redirected. 

l If the local domain filter action is set to allow and an entry matches, it will skip the FortiGuard categorybased domain filter and directly return to the client DNS resolver. 

l If the local domain filter action is set to monitor and an entry matches, it will skip the FortiGuard category-based domain filter, directly return to the client DNS resolver, and log the resolution. 

A DNS filter profile can be applied in a policy to scan DNS traffic traversing the FortiGate (see Configuring a DNS filter profile on page 2216), or applied on the DNS server interface (see Applying DNS filter to FortiGate DNS server on page 2240). 

In this example, a DNS filter profile is configured and applied to a firewall policy running proxy-based inspection mode. 

# To configure the local domain filter in the GUI:

1. Go to Security Profiles $>$ DNS Filter and click Create New, or edit an existing profile. 

2. Set Name to demo. 

3. In the Static Domain Filter section, enable Domain Filter. 

4. Click Create New. The Create Domain Filter pane opens. 

5. Enter a domain, and select a Type and Action. This example has three filters: 

<table><tr><td>Domain</td><td>Type</td><td>Action</td></tr><tr><td>www.fortinet.com</td><td>Simple</td><td>Allow</td></tr><tr><td>*.example.com</td><td>Wildcard</td><td>Redirect to Block Portal</td></tr><tr><td>google</td><td>Reg. Expression</td><td>Monitor</td></tr></table>

6. Click OK. The entry appears in the table. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/bfa8722c9719ae541afb74b9e80d4544a6124152834708a550080a55e490f856.jpg)


7. In the FortiGuard Category Based Filter table, set General Interest - Business $>$ Search Engines and Portals to Redirect to Block Portal. 

8. Configure the remaining settings as required. 

9. Click OK. 

# To apply the DNS filter to a policy-mode policy in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New, or edit an existing policy. 

2. Configure the Incoming Interface, Outgoing Interface, Source, Destination, and Service as required. 

3. Set Inspection Mode to Proxy-based. 

4. Enable DNS Filter and select the demo filter. 

5. Set SSL Inspection to certificate-inspection. 

6. Configure the remaining settings as required. 

7. Click OK. 

# To configure the local domain filter in the CLI:

```txt
config dnsfilter domain-filter  
edit 1  
set name "demo"  
set comment ''  
config entries  
edit 1  
set domain "www.fortinet.com"  
set type simple  
set action allow  
set status enable  
next  
edit 2  
set domain "*example.com"  
set type wildcard  
set action block  
set status enable  
next  
edit 3  
set domain "google"  
set type regex  
set action monitor 
```

```txt
set status enable next end config domain-filter set domain-filter-table 1 end config ftgd-dns config filters edit 23 set category 41 set action block next end end next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/80efbb6f2bed8ec10b5988a6b2612d9f772c4cc19d5ff05b6ef62760a2135591.jpg)


Wildcard entries are converted to regular expressions by FortiOS. As a result, wildcards will match any suffix, as long as there is a word boundary following the search term. 

For example: 

```txt
config entries
edit 1
set domain "*.host"
set type wildcard
next
end
will match wp36.host and wp36.host.pressdns.com, but not
wp36.host123.pressdns.com.
To avoid this, use an explicit regular expression search string:
config entries
edit 1
set domain "^.*\.\.host\$"
set type regexp
next
end 
```


To apply the DNS filter to a proxy-mode policy in the CLI:


```tcl
config firewall policy  
edit 1  
set name "port3-port1"  
set srcintf "port3"  
set dstintf "port1"  
set action accept  
set srcaddr "all" 
```

```txt
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set inspection-mode proxy  
set ssl-ssh-profile "certificate-inspection"  
set dnsfilter-profile "demo"  
set logtraffic all  
set nat enable  
next  
end 
```

# Testing and Verification

On a client computer, perform DNS lookup on the three domains: 

<table><tr><td>Domain</td><td>DNS query result</td><td>Log</td></tr><tr><td>www.fortinet.com</td><td>Allowed. Resolved to correct IP.</td><td>None</td></tr><tr><td>www.example.com</td><td>Blocked. Redirected to IP of block page.</td><td>Deny log</td></tr><tr><td>www.google.com</td><td>Allowed. Resolved to correct IP.</td><td>Allow log</td></tr></table>

# To check the DNS filter log in the GUI:

1. Go to Log & Report $>$ Security Events. 

2. Click the DNS Query card name to show the logs. 

# To check the DNS filter log in the CLI:

```txt
execute log display  
71 logs found.  
10 logs returned. 
```

```html
1: date=2022-08-17 time=18:16:50 eventtime=1660785410733825945 tz=-0700" logid="1501054401"
type="utm" subtype="dns" eventtype="dns-response" level="information" vd="root" policyid=3
poluuid="6b80057c-1e76-51ed-c629-5fe117f24362" policytype="policy" sessionid=820031
srcip=192.168.0.10 srcport=52674 srccountry="Reserved" srcinf="port3" srcintfrole="lan"
dstip=8.8.8.8 dstport=53 dstcountry="United States" dstinf="port1" dstintfrole="wan" proto=17
profile="demo" xid=4352 qname="www.google.com" qtype="AAAA" qtypeval=28 qclass="IN"
ipaddr="2607:f8b0:400a:803::2004" msg="Domain was allowed because it is in the domain-filter list"
action="pass" domainfilteridx=1 domainfilterlist="demo" 
```

```txt
2: date=2022-08-17 time=18:16:50 eventtime=1660785410718697625 tz=-0700" logid="1501054401"
type="utm" subtype="dns" eventtype="dns-response" level="information" vd="root" policyid=3
poluuid="6b80057c-1e76-51ed-c629-5fe117f24362" policytype="policy" sessionid=820030
srcip=192.168.0.10 srcport=52673 srccountry="Reserved" srcintf="port3" srcintfrole="lan"
dstip=8.8.8.8 dstport=53 dstcountry="United States" dstintf="port1" dstintfrole="wan" proto=17
profile="demo" xid=4096 qname="www.google.com" qtype="A" qtypeval=1 qclass="IN" 
```

ipaddr="172.217.14.228" msg="Domain was allowed because it is in the domain-filter list" action $=$ "pass" domainfilteridx $^ { \cdot = 1 }$ domainfilterlist $=$ "demo" 

3: date=2022-08-17 time=18:16:40 eventtime=1660785401007448812 tz="-0700" logid $=$ "1501054400" type $=$ "utm" subtype $\mid =$ "dns" eventtype="dns-response" level="warning" vd="root" policyid $^ { = 3 }$ poluuid $=$ "6b80057c-1e76-51ed-c629-5fe117f24362" policytype $=$ "policy" sessionid=820019 srcip=192.168.0.10 srcport=59950 srccountry="Reserved" srcintf $\stackrel { \cdot } { = }$ "port3" srcintfrole $=$ "lan" dstip=8.8.8.8 dstport $= 5 3$ dstcountry="United States" dstintf="port1" dstintfrole $=$ "wan" proto=17 profile $=$ "demo" xi $\begin{array} { r l } { \mathrm { ~ } } & { { } | = 3 8 4 0 } \end{array}$ qname="www.example.com" qtype $=$ "AAAA" qtypeval $= 2 8$ qclass $=$ "IN" ipaddr="2620:101:9000:53::55" msg="Domain was blocked because it is in the domain-filter list" action $=$ "redirect" domainfilteridx $^ { \cdot = 1 }$ domainfilterlist $=$ "demo" 

4: date=2022-08-17 time=18:16:40 eventtime=1660785401006872790 tz="-0700" logid $=$ "1501054400" type $=$ "utm" subtype $\mid =$ "dns" eventtype="dns-response" level $\mathbf { \Psi } _ { \cdot } =$ "warning" vd="root" policyid $^ { = 3 }$ poluuid $=$ "6b80057c-1e76-51ed-c629-5fe117f24362" policytype $=$ "policy" sessionid=820018 srcip=192.168.0.10 srcport=59949 srccountry="Reserved" srcintf $\stackrel { \cdot } { = }$ "port3" srcintfrole $=$ "lan" dstip=8.8.8.8 dstport $= 5 3$ dstcountry="United States" dstintf="port1" dstintfrole $=$ "wan" proto=17 profile $=$ "demo" xi $1 = 3 5 8 4$ qname="www.example.com" qtype $=$ "A" qtypeval $^ { = 1 }$ qclass $=$ "IN" ipaddr="208.91.112.55" msg $\mathop {    }$ "Domain was blocked because it is in the domain-filter list" action $=$ "redirect" domainfilteridx $^ { \cdot = 1 }$ domainfilterlist="demo" 

# DNS translation

DNS translation is a technique that allows the translation of a DNS-resolved IP address to another specified IP address on a per-policy basis. 

One of its use cases is as an alternative to hairpin NAT. By utilizing DNS translation, internal clients can access internal servers using external DNS names. This is achieved by translating DNS responses to internal IP addresses, which can streamline configurations and mitigate some of the complexities associated with Hairpin NAT. However, hairpin NAT can offer faster performance in certain scenarios by eliminating the need for DNS queries, thereby providing direct routing and potentially reducing overhead. The performance difference may not always be significant and largely depends on the specific network setup. For more information, see Hairpin NAT on page 1821. 

How DNS translation works: 

1. DNS Query Interception: When an internal client queries the DNS for the external IP address of an internal server the DNS server intercepts this request. 

2. DNS Response Modification: Instead of returning the external IP address, the DNS server responds with the internal IP address of the server. 

3. Direct Communication: The internal client then communicates directly with the internal server using its internal IP address, bypassing the need for NAT hairpinning. 

DNS translation supports Service (SRV) records over the DNS filter profile for IPv4 and IPv6 and for flow and proxy inspection modes. The translation detects and logs DNS QTYP $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ SRV. You can view the records in the GUI by going to Log & Report $>$ Security Events and filtering by Query $T y p e = S R V$ . 

A DNS filter profile can be applied in a policy to scan DNS traffic traversing the FortiGate (see Configuring a DNS filter profile on page 2216), or applied on the DNS server interface (see Applying DNS filter to FortiGate DNS server on page 2240). 

# Example

This configuration allows both internal and remote employees to use the same domain name to access the server, such as www.pochiya.com. DNS translation ensures consistency, avoiding confusion and complications in network configurations. This setup is particularly useful for companies that save bookmarks to internal web servers using public domain names in users’ profiles, ensuring access whether connected to the internal LAN or the internet. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/b2abb56e33e8dac59e2cc757fd81279c5cda28d183cea18da18972f26ad64588.jpg)


In this scenario, the user can access saved bookmarks containing public domain names from both their office computer on the internal network and their personal computer over the internet. 

Before continuing, make sure that the port1 and wan interfaces have been configured with valid IP addresses and some publicly accessible domain names are saved as bookmarks in the user profile. 

It is assumed that you have administrative access, the FortiGate is incorporated into your network, and the external IP address is the same as the FortiGate wan interface. 

The configuration has three steps: 

1. Create and attach DNS translation object: Map the external IP address to the internal IP address and attach the DNS translation object to a DNS filter profile, allowing internal clients to receive the internal IP address when querying the external DNS name. 

2. Apply the DNS filter profile to a policy: DNS traffic is filtered through the DNS translation profile, allowing internal users to access the internal server using the external DNS name. 

3. Verify the result: Confirm that the employee can access the internal web server using the external DNS name. 

# To create and attach a DNS translation object in the GUI:

1. Go to Security Profiles $>$ DNS Filter and click Create New. 

2. Set the Name of the filter, such as Reflective DNS. 

3. Under Static Domain Filter, enable DNS Translation. 

4. In the DNS Translation table, click Create New and configure the new translation: 

<table><tr><td>Original Destination</td><td>13.13.13.13</td></tr><tr><td>Translated Destination</td><td>172.16.200.55</td></tr><tr><td>Network Mask</td><td>255.255.255.255</td></tr><tr><td>Status</td><td>Enable</td></tr></table>

5. Click OK. 

6. Enable Log all DNS queries and responses. 

7. Click OK. 

# To configure a firewall policy for DNS translation in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy, and click Create New. 

2. Configure the following: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>lan-wan</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>Type</td><td>Standard</td></tr><tr><td>Incoming interface</td><td>port1</td></tr><tr><td>Outgoing interface</td><td>wan</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>NAT</td><td>Enabled</td></tr><tr><td>IP pool configuration</td><td>Use Outgoing Interface Address</td></tr><tr><td>DNS Filter</td><td>Enable and select Reflective DNS</td></tr><tr><td>Log allowed traffic</td><td>All sessions</td></tr></table>

# 3. Click OK.

# To configure DNS translation in the CLI:

1. Create and attach a DNS translation object : 

```txt
config dnsfilter profile edit "Reflective DNS" set log-all-domain enable config dns-translation edit 1 set src 13.13.13.13 set dst 172.16.200.55 set netmask 255.255.255.255 next end next end 
```

2. Configure a firewall policy for DNS translation: 

```txt
config firewall policy edit1 setname"lan-wan" 
```

```txt
set srcintf "port1"  
set dstintf "wan"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set dnsfilter-profile "Reflective DNS"  
set logtraffic all  
set nat enable  
next  
end 
```

# To verify the results:

1. Access the internal machine and use the saved bookmarks that contain the public domain name of the internal web server to access it. This should be successful, and the web server should load correctly. On the FortiGate, this can be verified using the logs and session list 

2. On the FortiGate, go to Log & Report $>$ Security Events, expand the DNS Query widget, and double click the desired log entry to view its details, or use the CLI to view the logs: 

```txt
execute log filter category 15  
#execute log display  
1: date =2024-12-13 time=07:39:37 eventtime=1734032377518565638 tz="+1200" logid="1501054802"  
type="utm" subtype="dns" eventtype="dns-response" level="notice" vd="root" policyid=1  
poluuid="62063350-b324-51ef-75c1-7c13a319762c" policytype="policy" sessionid=5147  
srcip=172.16.200.13 srcport=60866 srccountry="Reserved" srcinf="port1"  
srcintfrole="undefined" dstip=13.13.13.2 dstport=53 dstcountry="United States" dstinf="wan"  
dstintfrole="undefined" proto=17 profile="Reflective DNS" xid=64 qname="www.pochiya.com"  
qtype="A" dtype=1 qclass="IN" ipaddr="172.16.200.55" msg="Domain is monitored"  
action="pass" cat==49 catdesc="Business" translationid=1  
2: date=2024-12-13 time=07:39:37 eventtime=1734032377517238918 tz="+1200" logid="1500054000"  
type="utm" subtype="dns" eventtype="dns-query" level="information" vdl="root" policyid=1  
poluuid="62063350-b324-51ef-75c1-7c13a319762c" policytype="policy" sessionid=5147  
srcip=172.16.200.13 srcport=60866 srccountry="Reserved" srcinf="port1"  
srcintf role="undefined" dstip=13.13.13.2 dstport=53 dstcountry="United States" dstinf="wan"  
dstintfrole="undefined" proto=17 profile="Reflective DNS" xid=64 qname="www.pochiya.com"  
qtype="A" dtype=1 qclass="IN" 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/a209a50c35a7cf50a67b40b1305e079098cc2108e10115a178b7f08fb18cb51c.jpg)


If the logs are missing, go to Log & Report $>$ Forward Traffic and increase the time frame to ensure that all pertinent log entries are available. 

# DNS translation network mask

The following is an example of DNS translation that uses a network mask other than /32 (255.255.255.255): 

# To configure DNS translation in the CLI:

```txt
config dns-translation  
edit 1  
set src 93.184.216.34  
set dst 1.2.3.4  
set netmask 255.255.224.0  
next  
end 
```

# To check DNS translation using a command line tool after DNS translation:

```txt
#dig www.example.com   
;->>HEADER<<- opcode:QUERY;status:NOERROR;id:6736   
;Flags:qr rd ra;QUERY:1;ANSWER:1;AUTHORITY:2;ADDITIONAL:0   
;QUESTION SECTION:   
;www.example.com. IN A   
; ANSWER SECTION:   
www.example.com. 29322 IN A 1.2.24.34   
;AUTHORITY SECTION:   
example.com. 13954 IN NS a.iana-servers.net.   
example.com. 13954 IN NS b.iana-servers.net.   
;Received 97 B   
;Time 2019-04-08 12:04:30 PDT   
;From 172.16.95.16@53(UDP) in 2.0 ms 
```

The binary arithmetic to convert 93.184.216.34 to 1.2.3.4 with the subnet mask is as follows: 

1. AND src(Original IP) with negative netmask (93.184.216.34 & ~255.255.224.0): 

```html
0101101.10111000.11011000.00100010 93.184.216.34  
00000000.00000000.00011111.11111111 ~255.255.224.0  
00000000.00000000.00011000.00100010 0.0.24.34 
```

2. AND dst(Translated IP) with netmask: 

```txt
0000001.00000010.00000011.00000100 1.2.3.4  
11111111.11111111.11100000.00000000 255.255.224.0  
&  
0000001.00000010.00000000.00000000 1.2.0.0 
```

3. Final step 2 bitwise-OR 3: 

```txt
00000000.00000000.00011000.00100010 0.0.24.34  
00000001.00000010.00000000.00000000 1.2.0.0  
-  
-  
-  
-  
-  
-  
-  
-  
-  
-  
-  
-  
-  
-  
-  
- 
```

# Applying DNS filter to FortiGate DNS server

You can configure a FortiGate as a DNS server in your network. When you enable DNS service on a specific interface, the FortiGate will listen for DNS service on that interface. 

Depending on the configuration, DNS service works in three modes: Recursive, Non-Recursive, or Forward to System DNS (server). For details on how to configure the FortiGate as a DNS server and configure the DNS database, see FortiGate DNS server on page 323. 

You can apply a DNS filter profile to Recursive and Forward to System DNS mode. This is the same as the FortiGate working as a transparent DNS proxy for DNS relay traffic. 

# To configure DNS service in the GUI:

1. Go to Network $>$ DNS Servers (if this option is not available, go to System $>$ Feature Visibility and enable DNS Database). 

2. In the DNS Service on Interface section, click Create New and select an Interface from the dropdown. 

3. For Mode, select Forward to System DNS. 

4. Enable DNS Filter and select a profile from the dropdown. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/fd2e6654b641e02657e3a2b8a7ef15244da601f426e11298587b35ee6a310e9a.jpg)


5. Click OK. 

# To configure DNS service in the CLI:

```txt
config system dns-server  
edit "port10"  
set mode forward-only  
set dnsfilter-profile "demo"  
next  
end 
```

# To check DNS service with a DNS filter profile using a command line tool:

In this example, port10 is enabled as a DNS service with the DNS filter profile demo. The IP address of port10 is 10.1.100.5 , and the DNS filter profile is configured to block category 52 (information technology). From your internal network PC, use a command line tool, such as dig or nslookup, to perform a DNS query. For example: 

```txt
dig @10.1.100.5 www.fortinet.com  
;; ->HEADER<<- opcode: QUERY; status: NOERROR; id: 52809  
;; Flags: qr rd; QUERY: 1; ANSWER: 1; AUTHORITY: 0; ADDITIONAL: 0  
;; QUESTION SECTION: 
```

```txt
; www.fortinet.com. IN A   
; ANSWER SECTION:   
www.fortinet.com. 60 IN A 208.91.112.55   
; Received 50 B   
; Time 2019-04-08 14:36:34 PDT   
; From 10.1.100.5@53(UDP) in 13.6 ms 
```

The relay DNS traffic was filtered based on the DNS filter profile configuration. It was blocked and redirected to the portal IP (208.91.112.55). 

# DNS inspection with DoT and DoH

DNS over TLS (DoT) and DNS over HTTPS (DoH) are supported in DNS inspection. Prior to 7.6.0, DoT and DoH inspection can only be processed in proxy mode. Starting in 7.6.0, both proxy and flow inspection modes are able to handle DoT and DoH. 

In the following examples, the FortiGate inspects DNS queries made over DoT and DoH to a Cloudflare DNS server. The DNS filter profile blocks the education category. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/960f2b481d0f3b70de1450b78fb620c8dd5007e9566f040daffd2dbfdbebd108.jpg)


# To configure DNS inspection of DoT and DoH queries in the GUI:

1. Configure the SSL-SSH profile: 

a. Go to Security Profiles $>$ SSL/SSH Inspection and click Create New. 

b. Set Inspection method to Full SSL Inspection. DoT and DoH can only be inspected using doing deep inspection. 

c. In the Protocol Port Mapping section, enable DNS over TLS. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/42e89b635910c0b6c1e41bba28c52087c0f2783f90828504ffb31aeb97ee9270.jpg)


d. Configure the other settings as needed. 

e. Click OK. 

2. Configure the DNS filter profile: 

a. Go to Security Profiles $>$ DNS Filter and click Create New. 

b. Enable Redirect botnet C&C requests to Block Portal. 

c. Enable FortiGuard Category Based Filter and set the Action for the Education category to Redirect to Block Portal. 

d. Configure the other settings as needed. 

e. Click OK. 

3. Configure the firewall policy: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

b. Enable DNS Filter and select the profile you created. 

c. For SSL Inspection, select the profile you created. 

d. Configure the other settings as needed. 

e. Click OK. 

# To configure DNS inspection of DoT and DoH queries in the CLI:

1. Configure the SSL-SSH profile: 

```txt
config firewallssl-ssh-profile edit"ssl" config dot setstatusdeep-inspection set client-certificate bypass set unsupported-ssl-cipher allow 
```

```txt
set unsupported-ssl-negotiation allow  
set expired-server-cert block  
set revoked-server-cert block  
set untrusted-server-cert allow  
set cert-validation-timeout allow  
set cert-validation-failure block  
end  
next  
end 
```

2. Configure the DNS filter profile: 

```tcl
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
set block-botnet enable  
next 
```

3. Configure the firewall policy: 

```tcl
config firewall policy  
edit 1  
set srcintf "port1"  
set dstintf "port3"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set inspection-mode proxy  
set profile-protocol-options "protocol"  
set ssl-ssl-profile "ssl"  
set webfilter-profile "webfilter"  
set dnsfilter-profile "dnsfilter"  
set nat enable  
next  
end 
```

# Testing the connection

# To query DNS over TLS:

1. Send a DNS query over TLS to the Cloudflare server 1.1.1.1 (this example uses kdig on an Ubuntu client). The www.ubc.ca domain belongs to the education category: 

```eml
~$ kdig -d @1.1.1.1 +tls-ca +tls-host=cloudflare-dns.com www.ubc.ca
;; DEBUG: Querying for owner(www.ubc.ca), class(1), type(1), server(1.1.1.1), port(853), protocol(TCP)
;; DEBUG: TLS, imported 128 system certificates
;; DEBUG: TLS, received certificate hierarchy:
;; DEBUG: #1, C=US,ST=California,L=San Francisco,O=Cloudflare\, Inc.,CN=cloudflare-dns.com
;; DEBUG: SHA-256 PIN: elpYCnCs9ZtkQBI4+cb2QtZcy015UI9jMkSvbTsTad0=
;; DEBUG: #2, C=US,ST=California,L=Sunnyvale,O=Fortinet,OU=Certificate
Authority,CN=FG3H1E5818903681,EMAIL=support@fortinet.com
;; DEBUG: SHA-256 PIN: s48VtdODlNZfAG2g/92hMLhitU51qsP9pkHAUTJ+f4=
;; DEBUG: TLS, skipping certificate PIN check
;; DEBUG: TLS, The certificate is trusted.
;; TLS session (TLS1.3)-(ECDHE-SECP256R1)-(ECDSA-SECP256R1-SHA256)-(AES-256-GCM)
;; ->HEADER<- opcode: QUERY; status: NOERROR; id: 56850
;; Flags: qr rd; QUERY: 1; ANSWER: 1; AUTHORITY: 0; ADDITIONAL: 0
;; QUESTION SECTION:
;; www.ubc.ca. IN A
;; ANSWER SECTION:
www.ubc.ca. 60 IN A 208.91.112.55
;; Received 44 B
;; Time 2021-03-12 06:53:37 UTC
;; From 1.1.1.1@853(TCP) in 6.0 ms 
```

In this query, the FortiGate inspects the DNS query to the Cloudflare DNS server. It replaces the result with the IP of the FortiGuard block page, which successfully blocks the query. 

# To query DNS over HTTPS:

1. In your browser, enable DNS over HTTPS. 

2. Go to www.ubc.ca. The website is redirected to the block page. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/438c2f05022e004e8d80bbfcf4fde09fdf5da3ba3a970a932d8c9190986e466b.jpg)


# Web PageBlocked!

You have tried toaccess a web page which belongs toacategory that is blocked. 

# DNS over QUIC and DNS over HTTP3 for transparent and local-in DNS modes

DNS over QUIC (DoQ) and DNS over HTTP3 (DoH3) are supported in proxy mode inspection for transparent and local-in explicit modes. With DoQ and DoH3, connections can be established faster than with DNS over TLS (DoT) or DNS over HTTPS (DoH). The FortiGate can also handle the QUIC/TLS handshake and perform deep inspection for HTTP3 and QUIC traffic. This allows for faster and more secure DNS resolution, with improved privacy and reduced latency. 

In transparent mode, the FortiGate is acting as a proxy, forwarding DNS queries, and not as a DNS server. In local-in DNS mode, the FortiGate acts as the DNS server and a DNS filter profile is applied in the system DNS server. 

The firewall policy must be in proxy mode. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/714bff780b8a368799fd62e9c072486d69c55456c0cb36a4b2d86e2cb6573fdf.jpg)


DoQ transparent and local-in query can be achieved using tools or applications in Linux, such as the q tiny command line DNS client from Natesales. 

DoH3 transparent and local-in query can be achieved in Linux using q or Curl. In Windows, change the client network DNS server to the FortiGate and treat the FortiGate as an HTTP3 DNS server listening for DoH3 connections. 

# To enable QUIC in SSL/SSH inspection profiles in the GUI:

1. Go to Security Profiles $>$ SSL/SSH Inspection and click Create New. 

2. Under Protocol Port Mapping, set HTTP/3 and DNS over QUIC to Inspect. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/725877ef8302ff12dfb50ce540b3a7f6d295c09fd5815918f4f85ac635deb86e.jpg)


3. Configure the remaining settings as required. 

4. Click OK. 

# To configure DoQ in transparent mode in the CLI:

1. Enable QUIC in the ssl-ssh-profile: 

```ruby
config firewallssl-ssh-profile edit"protocols" config dot setstatusdeep-inspection setquicinspect end next   
end 
```

2. Configure a DNS filter profile: 

```tcl
config dnsfilter profile  
edit "dnsfilter_fgd"  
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

3. Apply the profiles to a proxy firewall policy: 

```txt
config firewall policy  
edit 1  
set name "dnsfilter"  
set srcintf "port2"  
set dstintf "port1"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set inspection-mode proxy  
set profile-protocol-options "protocol"  
set ssl-ssh-profile "protocols"  
set dnsfilter-profile "dnsfilter_fgd"  
set logtraffic all  
set nat enable  
next  
end 
```

4. Test the configuration: 

On the client, use q to query a FortiGuard category30 domain with the Adguard DNS server over QUIC. 

The default redirect block IP address should be returned: 

```batch
pc03:\~q www.sfu.ca @quic://dns.adguard.com --tls-no-verify   
2023/08/18 18:53:44 failed to sufficiently increase receive buffer size (was: 208 kiB, wanted:   
2048 kiB, got: 416 kiB). See https://github.com/quic-go/quic-go/wiki/UDP-Receive-Buffer-Size   
for details.   
www.sfu.ca. 1m0s A 208.91.112.55   
www.sfu.ca. 1m0s AAAA 2620:101:9000:53::55 
```

# To enable DNS over HTTP3 or DNS over QUIC on the DNS server in the GUI:

1. Go to Network $>$ DNS Servers. 

If this option is not available, go to System $>$ Feature Visibility and enable DNS Database. 

2. In the DNS Service on Interface section, edit an existing interface, or create a new one. 

3. Set the Mode option as desired. 

4. Enable DNS Filter and select a profile. 

5. Enable DNS over HTTP3 or DNS over QUIC. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/78857009b3797ce66e5409e45283bc6be0de6430984c6343b31ba8a661157ae9.jpg)


6. Click OK. 

# To configure DoQ in local-in mode in the CLI:

1. In the FortiGate DNS server configuration, enable DoQ for a port with the previously configured DNS filter profile applied: 

```txt
config system dns-server  
edit "port2"  
set dnsfilter-profile "dnsfilter_fgd"  
set doq enable  
next  
end 
```

2. Test the configuration: 

On the client, use q to query a FortiGuard category30 domain with the FortiGate interface over QUIC. The default redirect block IP address should be returned: 

```txt
pc03:\~q www.mcgill.ca @quic://10.1.100.150 --tls-no-verify   
2023/08/18 20:05:53 failed to sufficiently increase receive buffer size (was: 208 kiB, wanted:   
2048 kiB, got: 416 kiB). See https://github.com/quic-go/quic-go/wiki/UDP-Receive-Buffer-Size   
for details.   
www.mcgill.ca. 1m0s A 208.91.112.55   
www.mcgill.ca. 1m0s AAAA 2620:101:9000:53::55 
```

# To configure DoH3 in transparent mode in the CLI:

1. Enable QUIC in the ssl-ssh-profile: 

```txt
config firewallssl-ssh-profile edit"protocols" confighttps setports4438443 setstatusdeep-inspection setquicinspect end next   
end 
```

2. Configure a DNS filter profile: 

```tcl
config dnsfilter profile  
edit "dnsfilter_fgd"  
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

3. Apply the profiles to a proxy firewall policy: 

```txt
config firewall policy edit 1 set name "dnsfilter" set srcintf "port2" set dstintf "port1" set action accept set srcaddr "all" set dstaddr "all" set schedule "always" set service "ALL" set utm-status enable set inspection-mode proxy set profile-protocol-options "protocol" set ssl-ssh-profile "protocols" set dnsfilter-profile "dnsfilter_fgd" set logtraffic all set nat enable next end 
```

4. Test the configuration: 

On the client with HTTP3 support, use q or Curl to query a FortiGuard category30 domain with the Adguard DNS server or Cloudflare DNS server over QUIC. The default redirect block IP address should be returned: 

```eml
pc03:\~q www.mcgill.ca --http3 @https://dns.adguard.com --tls-no-verify   
2023/08/18 21:04:02 failed to sufficiently increase receive buffer size (was: 208 kiB, wanted:   
2048 kiB, got: 416 kiB). See https://github.com/quic-go/quic-go/wiki/UDP-Receive-Buffer-Size   
for details.   
www.mcgill.ca. 1m0s A 208.91.112.55   
www.mcgill.ca. 1m0s AAAA 2620:101:9000:53::55 
```

pc03:~# curl -H 'accept: application/dns-message' -v -k --http3 'https://1.1.1.1dns- query?dns=q80BAAABAAAAAAAA3d3dwN1YmMCY2EAAAEEAAQ' | hexdump   
\* Trying 1.1.1.1:443...   
\* Connect socket 5 over QUIC to 1.1.1.1:443   
\* Sent QUIC client Initial, ALPN: h3,h3-29,h3-28,h3-27 % Total $\%$ Received $\%$ Xferd Average Speed Time Time Current Dload Upload Total Spent Left Speed 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 (1.1.1.1) port 443 (#0)   
\* h3 [:method: GET]   
\* h3 [:path:/dns-query?dns=q80BAAABAAAAAAAAA3d3dwN1YmMCY2EAAAEEAAQ]   
\* h3 [:scheme: https]   
\* h3 [:authority: 1.1.1.1]   
\* h3 [user-agent: curl/7.80.0-DEV]   
\* h3 [accept: application/dns-message]   
\* Using HTTP/3 Stream ID: O (easy handle Ox558fdd1c2220)   
\* GET /dns-query?dns=q80BAAABAAAAAAAAA3d3dwN1YmMCY2EAAAEEAAQ HTTP/3   
\* Host: 1.1.1.1   
\* user-agent: curl/7.80.0-DEV   
\* accept: application/dns-message   
>   
< HTTP/3 200   
< content-type: application/dns-message   
< content-length: 44   
<   
{ [44 bytes data]   
100 44 100 44 0 0 1305 0 1375   
\* Connection #o to host 1.1.1.1 left intact   
000000 cdab 0081 0100 0100 0000 0000 7703 7777   
0000010 7503636263020061O1OooCooO1Ooo   
000002O O1OO OOOO 3cOO O4OO5bdO377O   
OOOOO2c 

# To configure DoH3 in local-in mode in the CLI:

1. In the FortiGate DNS server configuration, enable DoH3 for a port with the previously configured DNS filter profile applied: 

```batch
config system dns-server  
edit "port2"  
set dnsfilter-profile "dnsfilter_fgd" 
```

```txt
set doh3 enable next end 
```

2. Test the configuration: 

On the client with HTTP3 support, use q or Curl to query a FortiGuard category30 domain with the FortiGate interface over HTTP3. The default redirect block IP address should be returned: 

```txt
pc03:\~q www.mcgill.ca --http3 @https://10.1.100.150 --tls-no-verify   
2023/08/18 20:37:55 failed to sufficiently increase receive buffer size (was: 208 kiB, wanted:   
2048 kiB, got: 416 kiB). See https://github.com/quic-go/quic-go/wiki/UDP-Receive-Buffer-Size   
for details.   
www.mcgill.ca. 1m0s A 208.91.112.55   
www.mcgill.ca. 1m0s AAAA 2620:101:9000:53::55 
```

```txt
pc03:~# curl -H 'accept: application/dns-message' -v -k --http3 'https://10.1.100.150dns-query?dns=q80BAAABAAAAAAAA3d3dwN1YmMCY2EAAAEEAAQ' | hexdump
* Trying 10.1.100.150:443...
* Connect socket 5 over QUIC to 10.1.100.150:443
* Sent QUIC client Initial, ALPN: h3,h3-29,h3-28,h3-27
% Total % Received % Xferd Average Speed Time Time Current
Dload Upload Total Spent Left Speed
0 0 0 0 0 0 0 0 ---- ---- ---- ---- ---- 0* Connected to
10.1.100.150 (10.1.100.150) port 443 (#0)
* h3 [:method: GET]
* h3 [:path:/dns-query?dns=q80BAAABAAAAAAAA3d3dwN1YmMCY2EAAAEEAAQ]
* h3 [:scheme: https]
* h3 [:authority: 10.1.100.150]
* h3 [user-agent: curl/7.80.0-DEV]
* h3 [accept: application/dns-message]
* Using HTTP/3 Stream ID: 0 (easy handle 0x55ced8274250)
> GET /dns-query?dns=q80BAAABAAAAAAAA3d3dwN1YmMCY2EAAAEEAAQ HTTP/3
> Host: 10.1.100.150
> user-agent: curl/7.80.0-DEV
> accept: application/dns-message
>
< HTTP/3 200
< content-type: application/dns-message
< content-length: 44
{
[44 bytes data]
100 44 100 44 0 0 1893 0 ---- ---- ---- ---- 2000
* Connection #0 to host 10.1.100.150 left intact
000000 cdab 0081 0100 0100 0000 0000 7703 7777
0000010 7503 6362 6302 0061 0100 0100 0cc0 0100
0000020 0100 0000 3c00 0400 5bd0 3770
000002c 
```

# Troubleshooting for DNS filter

If you have trouble with the DNS filter profile in your policy, start with the following troubleshooting steps: 

l Check the connection between the FortiGate and FortiGuard DNS rating server (SDNS server). 

l Check that the FortiGate has a valid FortiGuard web filter license. 

l Check the FortiGate DNS filter configuration. 

# Checking the connection between the FortiGate and FortiGuard SDNS server

You need to ensure the FortiGate can connect to the FortiGuard SDNS server. By default, the FortiGate uses DNS over TLS (DoT, TCP port 853) to connect to the SDNS server. See DNS over TLS and HTTPS on page 350 for more information. 

# To check the connection between the FortiGate and SDNS server:

1. Verify the FortiGuard SDNS server information: 

```txt
# diagnose test application dnsproxy 3
...
SDNS servers:
173.243.140.53:853 vrf=0 tz=-480 encrypt=dot req=0 to=0 res=0 rt=34 ready=1 timer=0 probe=0
failure=0 last_FAILED=0 
```

The SDNS server IP address might be different depending on location (in this example, it is 173.243.140.53:853). 

2. In the management VDOM, check the communication between the FortiGate and the SDNS server: 

```batch
execute ping 173.243.140.53 
```

3. If FortiGuard is not reachable using anycast, configure the default FortiGuard SDNS (unicast) server (208.91.112.220): 

```txt
config system fortiguard set fortiguard-anycast disable set sdns-server-ip "208.91.112.220" end 
```

4. Verify the list of SDNS servers again: 

```python
diagnose test application dnsproxy 3  
FGD_DNS_SERVICE licenses:  
server=208.91.112.220:53, expiry=2023-10-28, expired=0, type=2  
server=83.231.212.53:53, expiry=2023-10-28, expired=0, type=2 
```

The default FortiGuard SDNS server should work in most cases; however, you can switch to another server to see if it improves latency. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/f89f788841fa085150b81bbdc4b3d104257c0a4778a8281e51bf797281984d58.jpg)


By default, DNS filtering connects to the FortiGuard secure DNS server over anycast and uses DoT (TCP port 853) when the default settings of fortiguard-anycast enable and fortiguard-anycast-source fortinet are configured. Disabling fortiguard-anycast will force the FortiGate to use cleartext (UDP port 53) instead of DoT (TCP port 853) in addition to disabling FortiGuard secure DNS over anycast. 

# Checking the FortiGuard DNS rating service license

The FortiGuard DNS rating service shares the license with the FortiGuard web filter, so you must have a valid web filter license for the DNS rating service to work. While the license is shared, the DNS rating service uses a separate connection mechanism from the web filter rating. 

# To check the DNS rating service license in the CLI:

1. View the DNS settings: 

```txt
# diagnose test application dnsproxy 3 
```

2. Find the FGD_DNS_SERVICE_LICENSE line and check that the license has not expired: 

```txt
FGD_DNS_SERVICE licenses:  
server=173.243.140.53:853, expiry=2023-10-28, expired=0, type=2 
```

3. Find the SDNS servers line to view the functioning servers: 

```txt
SDNS servers:  
173.243.140.53:853 vrf=0 tz=-480 encrypt=dot req=0 to=0 res=0 rt=34 ready=1 timer=0 probe=0  
failure=0 last_failed=0 
```

# Checking the FortiGate DNS filter profile configuration

# To check the DNS filter profile configuration:

1. In FortiOS, create a local domain filter and set the Action to Redirect to Block Portal (see Local domain filter on page 2231). 

2. Apply this DNS filter profile to the policy. 

3. From the client PC, perform a DNS query on this domain. If you get the profile's redirected portal address, this means that the DNS filter profile works as expected. 

# Additional troubleshooting

Use diagnose test application dnsproxy <test level> to troubleshoot further DNS proxy information, where: 

<table><tr><td>Test level</td><td>Action</td></tr><tr><td>1</td><td>Clear DNS cache</td></tr><tr><td>2</td><td>Show statistics</td></tr><tr><td>3</td><td>Dump DNS setting</td></tr><tr><td>4</td><td>Reload FQDN</td></tr><tr><td>5</td><td>Requery FQDN</td></tr><tr><td>6</td><td>Dump FQDN</td></tr><tr><td>7</td><td>Dump DNS cache</td></tr><tr><td>8</td><td>Dump DNS database</td></tr><tr><td>9</td><td>Reload DNS database</td></tr><tr><td>10</td><td>Dump secure DNS policy/profile</td></tr><tr><td>11</td><td>Dump botnet domain</td></tr><tr><td>12</td><td>Reload secure DNS setting</td></tr><tr><td>13</td><td>Show hostname cache</td></tr><tr><td>14</td><td>Clear hostname cache</td></tr><tr><td>15</td><td>Show SDNS rating cache</td></tr><tr><td>16</td><td>Clear SDNS rating cache</td></tr><tr><td>17</td><td>Show DNS debug bit mask</td></tr><tr><td>18</td><td>Show DNS debug object members</td></tr><tr><td>99</td><td>Restart the dnsproxy worker</td></tr></table>

# To debug DNS proxy details:

```txt
# diagnose debug application dnsproxy -1
# diagnose debug {enable | disable} 
```

# Telemetry profile

This topic applies only to a FortiGate acting as a FortiTelemetry Controller with FortiTelemetry enabled on the System $>$ Feature Visibility page. For a summary of FortiTelemetry-related tasks that you can do in FortiOS, see FortiTelemetry on page 123. See also FortiTelemetry Administration Guide. 

Telemetry profiles are used by FortiTelemetry agent(s). Telemetry profiles instruct FortiTelemetry agent(s) what predefined applications to monitor. 

A telemetry profile must be configured in a firewall policy to create a telemetry policy. See Telemetry policy on page 1753 for more information. 

# To view Telemetry profiles:

1. Go to Security Profiles $>$ Telemetry Profile. The list of telemetry profiles is displayed, including a default telemetry profile. 

2. Select a profile to access additional buttons, such as Edit, Clone, Delete, and More. 

3. Select the default profile, and click Edit. The Telemetry Profile pane opens. 

The default profile monitors the following predefined applications: Google docs, Microsoft 365, and Salesforce. No SLA targets are defined. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/db8b7a568484b8dce475a572e9ffc91ccdc098134f7a7e461a176fb6dd58baaf.jpg)


4. Select an application, and click Edit. The Profile Application pane opens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/f281a93677668c8b6bdcda400d610083570230f252828eff31027a1a0d31325f.jpg)


5. Enable SLA Targets to view what data will be collected. Although you can enable and set SLA targets, the functionality does not work yet 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/1de117b6bb88387f0428affb7e41ed1709eb889e86db75e9f388bbba1a18319d.jpg)


6. Click OK to save profile application settings. 

7. Click OK to save telemetry profile settings. 

# Predefined applications

FortiOS 7.6.6 includes the following SaaS applications that FortiTelemetry agents can monitor: 

l Adobe 

l Google Maps 

l Slack 

l Atlassian Cloud 

l Go To Meeting 

l Twilio 

l Dropbox 

l Microsoft 365 

l Webex 

l Elastic Search 

l Microsoft SharePoint 

l Yahoo 

l Google Docs 

l Microsoft Teams 

l Zendesk 

l Google Drive 

l Sales Force 

l Zoom 

On the FortiTelemetry Controller, use the config telemetry-controller application predefine command to view the list. 

# Creating telemetry profiles

This topic applies only to a FortiGate acting as a FortiTelemetry Controller with FortiTelemetry enabled on the System $>$ Feature Visibility page. For a summary of FortiTelemetry-related tasks that you can do in FortiOS, see FortiTelemetry on page 123. See also FortiTelemetry Administration Guide. 

FortiOS includes a default telemetry security profile. You can edit or clone the profile, or you can create a new profile. 

Although you can enable SLA targets, the functionality does not work yet. 

# To edit the default telemetry profile in the GUI:

1. Go to Security Profiles $>$ Telemetry Profile. 

2. Select the default profile, and click Edit. The profile opens for editing. 

3. Enter your changes, and click OK to save the changes. 

# To clone a telemetry profile in the GUI:

1. Go to Security Profiles $>$ Telemetry Profile. 

2. Select a profile, and click Clone. The profile opens for editing. 

3. Set Name to a unique name. 

4. Enter your changes, and click OK to save the new profile. 

# To create a telemetry profile in the GUI:

1. Go to Security Profiles $>$ Telemetry Profile, and click Create New. 

2. Enter a name and optional comment for the profile. 

3. In the Monitored Applications section, add to the profile the applications to monitor: 

a. Click Create New. 

b. Choose the Monitor status for the application: 

l Choose Enabled to monitor the application. 

l Choose Disabled to disable monitoring of the application. 

c. From the Applications dropdown, select a predefined application to monitor. See Predefined applications on page 2255 for more information. 

d. Set the monitoring Interval in milliseconds. 

e. Enable SLA Targets to view what data will be collected. Although you can enable and set SLA targets, the functionality does not work yet. 

<table><tr><td colspan="2">Application level metrics:</td></tr><tr><td>Experience score</td><td>Overall application experience score threshold between 0 and 10. 
Experience scores are categorized as follows: 
• Good: 8 to 10 
• OK: 5 to 8 
• Poor: 3 to 5 
• Broken: 0 to 3</td></tr><tr><td>Failure rate</td><td>Failure rate threshold for monitoring HTTP requests as a percentage (%).</td></tr><tr><td>Time to first byte</td><td>Time to first byte threshold monitor requests in milliseconds (ms).</td></tr><tr><td>Application total download time</td><td>Application total download time threshold for monitoring HTTP requests in milliseconds (ms).</td></tr><tr><td>Application throughput</td><td>The throughput threshold for monitoring HTTP requests in megabytes (MBps).</td></tr><tr><td colspan="2">Network level metrics:</td></tr><tr><td>Latency</td><td>Average latency threshold for network probes in milliseconds (ms).</td></tr><tr><td>Jitter</td><td>Jitter threshold for network probes in milliseconds (ms).</td></tr><tr><td>Packet loss</td><td>Packet-loss threshold for network probes as a percentage.</td></tr><tr><td>TCP round trip time</td><td>TCP round trip time threshold for monitoring HTTP requests in milliseconds (ms).</td></tr><tr><td>95% DNS resolving time</td><td>DNS resolving time threshold for monitoring HTTP requests in milliseconds.</td></tr><tr><td>95% TLS handshake time</td><td>TLS time threshold in milliseconds.</td></tr></table>

f. Click OK to save the monitored application. 

g. Repeat the steps to include additional applications as needed in the profile. 

4. Click OK to save the telemetry profile. 

# Application control

FortiGates can recognize network traffic generated by a large number of applications. Application control sensors specify what action to take with the application traffic. Application control uses IPS protocol decoders that can analyze network traffic to detect application traffic, even if the traffic uses non-standard ports or protocols. Application control supports traffic detection using the HTTP protocol (versions 1.0, 1.1, and 2.0). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/bcbcce2814f8e6f8c0060235eb37f49d892c39460090093f3b5598220ca5be6f.jpg)


FortiOS includes three preloaded application sensors: 

l default (monitors all applications) 

l wifi-default (default configuration for offloading WiFi traffic) 

l block-high-risk 

You can customize these sensors, or you can create your own to log and manage the applications on your network. 

Once configured, you can add the application sensor to a firewall policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/94f196dded90232bc94b4f6272bf890fdb2de4c8b72dce35f8a27d19618e785c.jpg)


This functionality requires a subscription to FortiGuard Application Control. 

The following topics provide information about application control: 

l Configuring an application sensor on page 2258 

l Application matching signature priority on page 2259 

l Basic category filters and overrides on page 2261 

l Excluding signatures in application control profiles on page 2266 

l Port enforcement check on page 2268 

l Protocol enforcement on page 2269 

l SSL-based application detection over decrypted traffic in a sandwich topology on page 2271 

l Matching multiple parameters on application control signatures on page 2272 

l Application signature dissector for DNP3 on page 2275 

l Application control on page 2257 

# Configuring an application sensor

FortiGates can recognize network traffic generated by a large number of applications using application control, which relies on IPS protocol decoders. Application sensors control what action is taken with application traffic. 

# To configure an application sensor:

1. Go to Security Profiles $>$ Application Control and click Create New. 

2. Configure the following settings: 

<table><tr><td>Name</td><td>Enter a unique name for the sensor.</td></tr><tr><td>Comments</td><td>Enter a comment (optional).</td></tr><tr><td>Categories</td><td>Configure the action to take on groups of signatures based on their category type. Applications belonging to the category trigger the configured action: monitor, allow, block, or quarantine.See Basic category filters and overrides on page 2261 for more information.</td></tr><tr><td>Network Protocol Enforcement</td><td>Enable/disable the enforcement of protocols over selected ports.See Protocol enforcement on page 2269 for more information.</td></tr><tr><td>Application and Filter Overrides</td><td>Configure multiple applications signatures with a dedicated action for a single sensor. Filters can be added based on the application category, behavior, popularity, protocol, risk, technology, or vendor subtype.For more information, seeConfiguring application and filter overrides on page 2263Matching multiple parameters on application control signatures on page 2272Blocking applications with custom signatures on page 2550</td></tr><tr><td>Block applications detected on non-default ports</td><td>When enabled:For monitor and allow actions, applications will be blocked if detected on non-default ports (as defined in FortiGuard application signatures).</td></tr><tr><td></td><td>·Block actions still block traffic for the application regardless of the port. See Port enforcement check on page 2268 for more information.</td></tr><tr><td>Allow and Log DNS Traffic</td><td>The intended behavior is to allow and log DNS traffic. However, to fully enable logging, configure the following: 
1. Within the application sensor profile, create a new Application and Filter Overrides entry. 
2. Set the Action to Monitor. 
3. Search for the DNS application, select it, and click Add Selected. 
4. Click OK to save the override, then click OK to save the application sensor profile.</td></tr><tr><td>Replacement Messages for HTTP-based Applications</td><td>Enable/disable replacement messages for blocked applications. See Replacement messages on page 3809 for information about replacement messages.</td></tr></table>

3. Click OK. 

# Application matching signature priority

Many applications will match more than one application control signature. When attempting to match a signature to the application traffic, FortiGate evaluates several factors and selects a signature based on the following tie breakers: 

1. Segments are considered in sequential order. The order of the applications within the segment does not matter. 

Segments are groupings of applications and protocols that are all evaluated at the same time for the best match. The default segment is defined by the Category section. Additional segments may be defined using the Application and Filter Overrides section. In the CLI these segments are called entries. 

2. Custom signatures take precedence over FortiGuard signatures. 

3. The signature with the most pre/post-match signature actions is preferred. 

For example,one signature could have a lot of the --deep_ctrl option (used for pattern matching) and each one would increment the post-match counter. Similarly, options like --quiet are considered a prematch action that would suppress logging of the match. See Creating IPS and application control signatures for more attributes. 

4. The application weight. 

For predefined signatures, the weight is defined by FortiGuard signature analysts and is not configurable. Generally, more specific application signatures will have a higher weight than more broad protocol signatures. Not all application signature types (such as protocols) have the same weight. 

5. Signature visibility options. Non-hidden signatures are preferred. 

A signature could have hidden visibility if it is a beta or test signature that is still under false-positive detection evaluation, marked --quiet, or a built-in protocol dissector/peer-to-peer rule. 

6. Pattern counts. 

A comparison between signature --pattern and --pcre count. The signature with more of them is preferred. 

7. ID comparison. 

A comparison between signature IDs. Select the one with a larger, and therefore most likely newer, ID. 

Application weight is used the most often to decide the match. To see the weight of applications and protocols, use the get application name status command. 

The following examples use grep to find specific applications by name. The -A flag is used to include a specific number of lines after the match is found. 

```txt
get application name status | grep -A10 "app-name: \"Facebook\"" app-name: "Facebook" id: 15832 category: "Social.Media" cat-id: 23 popularity: 5.low risk: 3.low weight: 10 shaping: 0 protocol: 1.TCP, 9.HTML, 2.UDP, 26 SSL vendor: 3.Meta technology: 1.Browser-Based 
```

```txt
get application name status | grep -A10 "app-name: \"SSL\""  
app-name: "SSL"  
id: 15895  
category: "Network Service"  
cat-id: 15  
popularity: 5.low  
risk: 2.high  
weight: 1  
shaping: 0  
protocol: 1.TCP, 26 SSL  
vendor: 0. Other  
technology: 0.Network-Protocol 
```

# Finding the applications belonging to an application category

When you have an application category and you want to find the matching applications, use the following command to list the applications filtered by the category name: 

```txt
get application name status | grep 'category: "Email"' -B2  
app-name: "1und1.Mail"  
id: 29025  
category: "Email"  
--  
app-name: "126.Mail"  
id: 16554  
category: "Email"  
--  
app-name: "AIM.Webmail"  
id: 15819  
category: "Email" 
```

```txt
-- 
```

If you only have the application category ID, you can use the following command to list the applications: 

```txt
get application name status | grep 'cat-id: 21' -B3  
app-name: "lund1.Mail"  
id: 29025  
category: "Email"  
cat-id: 21  
--  
app-name: "126.Mail"  
id: 16554  
category: "Email"  
cat-id: 21  
--  
app-name: "AIM.Webmail"  
id: 15819  
category: "Email"  
cat-id: 21  
--  
... 
```

# Basic category filters and overrides

When creating an application sensor, you can define the applications that you want to control. You can add applications and filters using categories, application overrides, and/or filter overrides with designated actions (monitor, allow, block, or quarantine). 

<table><tr><td>Action</td><td>Description</td></tr><tr><td>Monitor</td><td>Passes the traffic and generates a log message.</td></tr><tr><td>Allow</td><td>Passes the traffic but does not generate a log message.</td></tr><tr><td>Block</td><td>drops the detected traffic and generates a log message.</td></tr><tr><td>Quarantine</td><td>Blocks the traffic from an attacker IP address until the expiration time is reached and generates a log message.</td></tr></table>

For more information about application control logs, see Security Events log page on page 4427. 

# To configure category filters in the GUI:

1. Go to Security Profiles $>$ Application Control and click Create New, or edit an existing sensor. 

2. Under Categories, click the icon next to the category name to set the action or view the application signatures. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/7686e3d05031087b201a44f6e316a57ecf2bdc15b3806645c9d9a85d0564e7c6.jpg)


3. If you select the Quarantine action, the Quarantine Duration pane will open. Enter the duration values and click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/a57547da76f299b54cff8f255f71c0acd344ba9956525074f6769f2f71c2661a.jpg)


4. Click OK. 

# To configure category filters in the CLI:

```tcl
config application list  
edit <name>  
config entries  
edit <id>  
set category <id>  
set action {pass | block | reset}  
set quarantine {none | attacker}  
set quarantine-expiry <#########h##m>  
set log {enable | disable}  
next  
end  
next 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>category &lt;id&gt;</td><td>Set the category by category ID. 
To view the category list by ID, enter set category ? 
• all (All) 
• 2 (P2P) 
• 3 (VoIP) 
• 5 (Video/Audio) 
• 6 (Proxy)</td></tr><tr><td></td><td>·7 (Remote.Access)
·8 (Game)
·12 (General.Interest)
·15 (Network Service)
·17 (Update)
·21 (Email)
·22 (Storage.Backup)
·23 (SocialMedia)
·25 (Web(Client)
·26 (Industrial)
·28 (Collaboration)
·29 (Business)
·30 (Cloud.IT)
·31 (Mobile)
·32 (Unknown Applications)
·36 (GenAI)
Application categories may differ between different versions and models.</td></tr><tr><td>action {pass | block | reset}</td><td>Pass/block traffic or reset the connection for traffic from this application (default = block).</td></tr><tr><td>quarantine {none | attacker}</td><td>Set the quarantine method:
·none: Quarantine is disabled.
·attacker: Block all traffic sent from attacker's IP address. The attacker's IP address is also added to the banned user list. The target's address is not affected.</td></tr><tr><td>quarantine-expiry
&lt;#########d##h##m&gt;</td><td>Duration of quarantine, in minutes (1 - 364d23h59, default = 5). Requires quarantine set to attacker.</td></tr><tr><td>log {enable | disable}</td><td>Enable/disable logging for this application list (default = enable).</td></tr></table>

# Configuring application and filter overrides

Multiple application signatures can be added for one sensor with a designated action. Filters can be added based on behavior, application category, popularity, protocol, risk, technology, or vendor subtypes. 

# To configure overrides in the GUI:

1. Go to Security Profiles $>$ Application Control and click Create New, or edit an existing sensor. 

2. Add an application: 

a. In the Application and Filter Overrides table, click Create New. 

b. For Type, select Application. 

c. Select an Action from the dropdown. 

d. In the Search box, enter an application name and press Enter, or click the plus icon and configure a search filter. 

e. In the search results, select the required applications (you can select multiple applications). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/990e2a01b25c3c4605d757bb8203475c40cdebf7116da6c546ec84f6002bdd7d.jpg)


f. Click OK. 

3. Add a filter: 

a. In the Application and Filter Overrides table, click Create New. 

b. For Type, select Filter. 

c. Select an Action from the dropdown. If the action is set to Quarantine, set the duration of the quarantine. 

d. In the Filter field, click the $^ +$ . The Select Entries pane opens, and you can search based on filter subtypes. This example uses Browser-Based (under Technology) and Game (under Category). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/f77ac6bb58f93f3841ca19424abb66b86f3fc02c46d0ca99085e4d66e41b2d59.jpg)


e. Click OK. 

4. Click OK. 


To configure overrides in the CLI:


```tcl
config application list  
edit <name>  
config entries  
edit <id>  
set protocols <integer>  
set risk <integer>  
set vendor <id>  
set technology <id>  
set behavior <id>  
set popularity <integer>  
set action {pass | block | reset}  
set quarantine {none | attacker}  
set log {enable | disable}  
next  
end  
next 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>protocols &lt;integer&gt;</td><td>Application protocol filter (0 - 54, or all).</td></tr><tr><td>risk &lt;integer&gt;</td><td>Risk or impact of allowing traffic from this application to occur (1 - 5; low (1), elevated (2), medium (3), high (4), and critical (5)).</td></tr><tr><td>vendor &lt;id&gt;</td><td>Application vendor filter (0 - 25, or all).</td></tr><tr><td>technology &lt;id&gt;</td><td>Application technology filter: 
• all 
• 0 (network-protocol) 
• 1 (browser-based) 
• 2 (client-server) 
• 4 (peer-to-peer)</td></tr><tr><td>behavior &lt;id&gt;</td><td>Application behavior filter: 
• all 
• 2 (botnet) 
• 3 (evasive) 
• 5 (excessive bandwidth) 
• 6 (tunneling) 
• 9 (cloud)</td></tr><tr><td>popularity &lt;integer&gt;</td><td>Application popularity filter (1 - 5, from least to most popular).</td></tr><tr><td>action {pass | block | reset}</td><td>Pass/block traffic or reset the connection for traffic from this application (default = block).</td></tr><tr><td>quarantine {none | attacker}</td><td>Set the quarantine method: 
• none: Quarantine is disabled. 
• attacker: Block all traffic sent from attacker's IP address. The attacker's IP address is also added to the banned user list. The target's address is not affected.</td></tr><tr><td>log {enable | disable}</td><td>Enable/disable logging for this application list (default = enable).</td></tr></table>

For more information, see the FortiOS CLI reference. 

# Excluding signatures in application control profiles

In an application control list, the exclusion option allows users to specify a list of applications they wish to exclude from an entry filtered by category, technology, or others. By excluding the signature, the application is no longer processed on the entry in which it is excluded, but may match subsequent entries that exist. 

# To configure signature exclusion:

```txt
config application list
edit <name>
    config entries
    edit <id>
        set category <id>
    set exclusion <application id> 
```

```txt
set action{pass|block|reset} next end next end 
```

# Sample configurations

In the following example, category 23 (social media) is blocked in the entries, and signature 34527 (Instagram) is excluded from this entry. Traffic to Instagram will pass because the signature is removed from entry 1 and the action of other-application-action is set to pass. 

# To configure signature exclusion:

```tcl
config application list  
edit "test"  
set other-application-action pass  
set unknown-application-action pass  
set other-application-log enable  
set unknown-application-log enable  
config entries  
edit 1  
set category 23  
set exclusion 34527  
set action block  
next  
end  
next 
```

In the following example, entry 1 is configured so that category 23 (social media) is set to pass and signature 34527 (Instagram) is excluded. In entry 2, application 34527 (Instagram) is blocked, so the traffic to Instagram will be blocked, even though it is excluded in entry 1. Traffic to other signatures in category 23, such as Facebook, will still pass. 

# To configure signature exclusion:

```tcl
config application list  
edit "test"  
set other-application-action pass  
set unknown-application-action pass  
set other-application-log enable  
set unknown-application-log enable  
config entries  
edit 1  
set category 23  
set exclusion 34527  
set action pass  
next 
```

```txt
edit 2 set application 34527 set action block next end next end 
```

In the following example, an explicit proxy is behind the FortiGate with an excluded signature for 107347980 (Proxy.HTTP) and category 6 (proxy) is set to block. The client will allow normal proxy traffic to pass, but it will discard all proxy application traffic (such as KProxy, Tor, and so on). 

# To configure signature exclusion:

```txt
config application list edit "test" set other-application-action pass set unknown-application-action pass set other-application-log enable set unknown-application-log enable config entries edit 1 set category 6 set exclusion 107347980 set action block next end next 
```

# Port enforcement check

Most networking applications run on specific ports. For example, SSH runs on port 22, and Facebook runs on ports 80 and 443. 

If the default network service is enabled in the application control profile, the IPS engine performs a check at the application profile level, and any detected application signatures running on the non-standard TCP/IP port are blocked. This means that each allowed application runs on its default port. 

Default ports for network services are defined by FortiGuard. See Application Control Service. 

In the following example, an application sensor is configured to enforce FTP on port 21. 

# To configure port enforcement check in the GUI:

1. Go to Security Profiles $>$ Application Control. 

2. Create a new application sensor or edit an existing one. 

3. In Options, enable Block applications detected on non-default ports. 

# Options

Block applications detected on non-default ports 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/97bf5782127f8eafd025bab0066c7b3335486e151cb2302bd4097f82685999df.jpg)


Allow and Log DNS Traffic 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/133bf2c901e795dcd4b89c849b637dc47ab7d81fa9d68bb66c604ee5eb21aaec.jpg)


Replacement Messages for HTTP-based Applications 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/be7d28ace267788d5a7ba617415adb839a85bced0e9b25f02db62f65c06a2e99.jpg)


4. In Application and Filter Overrides, you can configure actions for individual applications, overriding the action configured for their category. 

a. Click Create New. 

b. Select the desired action from the dropdown list in the upper left corner. For example, select Allow. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/0d998c145921a1722f04272c9c26e76a29dac6dfefa57f35dd50b2849171885f.jpg)


When an application is configured with an action of Monitor or Allow, when its traffic is detected on non-standard ports (as defined in FortiGuard application signatures) then the application will be blocked. An application configured with an action of Block will have its traffic blocked regardless of the port its traffic is detected on. 

c. Select the desired applications. For example, select FTP. 

d. Click OK. The entries are displayed in a table. 

5. Click OK. 

# To configure port enforcement check in the CLI:

```tcl
config application list  
edit <name>  
set enforce-default-app-port enable  
config entries  
edit 1  
set application 15896  
set action pass  
next  
end  
next 
```

With the above GUI or CLI configuration, FTP traffic (application 15896 in the CLI) with the standard port (port 21) is allowed, while a non-standard port (port 2121) is blocked. 

# Protocol enforcement

Protocol enforcement allows you to enforce known protocols (such as FTP, HTTP, and HTTPS) on known ports (such as 21, 80, and 443). If the port of incoming traffic does not match the allowed protocols, or is not allowlisted, then the Intrusion Prevention System (IPS) engine applies the configured violation action, such as blocking or monitoring the traffic. 

You can use this feature in the following scenarios: 

l When an IPS protocol decoder identifies a network traffic service, it checks whether the service port aligns with the enforced protocols. If the decoder finds a match, that is, the traffic is allowlisted, then the traffic proceeds without restriction. If there is no match, the traffic is classified as a violation and the specified action, monitoring or blocking, is applied. 

l When there is no confirmed service for the network traffic, the traffic is classified as a violation if IPS protocol decoders rule out all of the services enforced under its server port. 

In an applicable profile, a default network service list can be created to associate well known ports with accepted services. Default ports for network services are defined by FortiGuard. See Application Control Service. 

In the following example, an application sensor is configured to enforce HTTP on port 80 (block), and DNS on port 53 (monitor). 

# To configure protocol enforcement in the GUI:

1. Go to Security Profiles $>$ Application Control. 

2. Create a new application sensor or edit an existing one. 

3. Enable Network Protocol Enforcement. 

Enforcement entries can be created, edited, or deleted to configure network services on certain ports and determine the violation action. 

4. In the Network Protocol Enforcement table, click Create New. 

5. Configure the entry for HTTP: 

a. For Port, enter 80. 

b. For Enforced protocols, select HTTP. 

c. For Violation action, select Block. 

d. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/30105c8ce76caa0de8d50f89aed83235e08b582fd01a8579554326b62267d59e.jpg)


6. Configure the entry for DNS: 

a. Click Create New, then for Port, enter 53. 

b. For Enforced protocols, select DNS. 

c. For Violation action, select Monitor. 

d. Click OK. 

The entries are displayed in the table. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/69aec69880c76df25649b2a2b034d135560baa1fb3167648e2fd044dca4795d4.jpg)


# 7. Click OK.


To configure protocol enforcement in the CLI:


```tcl
config application list  
edit "protocol-GUI"  
set other-application-log enable  
set control-default-network-services enable  
config default-network-services  
edit 1  
set port 80  
set services http  
set violation-action block  
next  
edit 2  
set port 53  
set services dns  
set violation-action monitor  
next  
end  
next 
```

# SSL-based application detection over decrypted traffic in a sandwich topology

When a FortiGate is sandwiched between SSL encryption and decryption devices, the FortiGate can process the decrypted traffic that passes between those devices. This feature adds support for decrypted traffic in application control. In some predefined signatures, the signature is pre-marked with the require_ ssl_di tag. The force-inclusion-ssl-di-sigs option under application list allows users to control the inspection of dissected traffic. When this option is enabled, the IPS engine forces the pre-marked SSL-

based signatures to be applied to the decrypted traffic of the respective applications. In the following topology, SSL Proxy 1 handles the client connection and SSL Proxy 2 handles the server connection, leaving the content unencrypted as traffic passes through the FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/e18c7dd2cfb113c0f5c2e338909112a3103662cb185cc3e774490ac8287f843c.jpg)


# To configure SSL-based application detection over decrypted traffic:

```txt
config application list edit "test" set force-inclusion-ssl-di-sigs {enable | disable} next end 
```

# Example pre-marked SSL-based signature:

F-SBID( --vuln_id 15722; --attack_id 42985; --name "Facebook_Chat"; --group im; --protocol tcp; --default_ action pass; --revision 4446; --app_cat 23; --vendor 3; --technology 1; --behavior 9; --pop 4; --risk 2; -- language "Multiple"; --weight 20; --depend-on 15832; --depend-on 38468; --require_ssl_di "Yes"; --casi 1; -- casi 8; --parent 15832; --app_port "TCP/443"; --severity info; --status hidden; --service http; --flow from_ client; --pattern "/pull?"; --context uri; --no_case; --pattern ".facebook.com"; --context host; --no_case; --tag set,Tag.Facebook.Pull; --tag quiet; --scan-range 10m,all; --date 20190301; ) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/cc8408e26753b93e52a5a4f11bbbb24643812b80385548cb7133cefca06f9aef.jpg)


All signatures that include the require_ssl_di tag are predefined and cannot be customized. 

# Matching multiple parameters on application control signatures

Application control signatures that support parameters (such as SCADA protocols) can have multiple parameters grouped together and matched at the same time. Multiple application parameter groups can be added to an override. Traffic will be flagged if it matches at least one parameter group. 

This example uses the Modbus_Func05.Write.Single.Coil.Validation signature. This is an OT signature, so ensure that no signatures are excluded: 

```txt
configipsglobal setexclude-signaturesnone end 
```

# To configure an application sensor with multiple parameters in the GUI:

1. Go to Security Profiles $>$ Application Control and click Create New, or edit an existing sensor. 

2. In the Application and Filter Overrides table, click Create New. 

3. Search for Modbus_Func05.Write.Single.Coil.Validation and press Enter. A gear icon beside the signature name indicates it has configurable application parameters. 

4. In the search results, select Modbus_Func05.Write.Single.Coil.Validation and click Add Selected. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/ba888bc0484d3bf6f09b4102951fceb652b11010ad292e124512dec2440b834f.jpg)


5. Click the Selected tab. In the Application Parameters section, click Create New. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/163e01dd4027ced965d6bee36229a56a81e714a419dd1535d9b1dfeb30021ed0.jpg)


# 6. Edit the parameter values as needed.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/e7f481139a58673aecff54367a09a28c75bba78d6cb11bc91e27c97272211d2b.jpg)


7. Click OK. 

8. Add more signatures if needed. 

9. Click OK. 

# To configure an application sensor with multiple parameters in the CLI:

```txt
config application list edit "test" set other-application-log enable config entries edit 1 set application 48885 config parameters edit 1 config members edit 1 set name "UnitID" set value "0:255" next edit 2 set name "Address" set value "0:65535" next edit 3 set name "Value" set value "0,65280" next end next end 
```

```txt
next edit 2 set category 26 next end next end 
```

# Application signature dissector for DNP3

The DNP3 application signature dissector supports detecting DNP3 traffic that is encapsulated by the RealPort protocol (Net.CX). DNP3 is used in industrial solutions over serial ports, USB ports, printers, and so on. RealPort encapsulation allows transportation of the underlying protocols over TCP/IP. The FortiGate OT signatures must be enabled to use RealPort.DNP3 signatures: 

```txt
configipsglobal setexclude-signaturesnone end 
```

IPS engine version 7.0015 and later supports RealPort.DNP3 dissectors. 

# Sample logs

```html
119: date=2021-03-09 time=18:56:35 eventtime=1615344995698958507 tz=-0800" logid="1059028704" type="utm" subtype="app-ctrl" eventtype="signature" level="information" vd="vd1" appid=49890 srcip=10.1.100.191 dstip=172.16.200.159 srcport=43946 dstport=771 srcintf="port10" srcintfrole="undefined" dstintf="port9" dstintfrole="undefined" proto=6 service="RLDNP3" direction="incoming" policyid=1 sessionid=1204 applist="test" action="pass" appcat="Operational.Technology" app="RealPort.DNP3" incidentserialno=88083610 msg="Operational.Technology: RealPort.DNP3," apprisk="elevated" 
```

```txt
1: date=2021-03-09 time=18:56:08 eventtime=1615344968811546102 tz=-0800" logid="1059028704"
type="utm" subtype="app-ctrl" eventtype="signature" level="information" vd="vd1" appid=49899
srcip=10.1.100.191 dstip=172.16.200.159 srcport=43946 dstport=771 srcinf="port10"
srcintfrole="undefined" dstintf="port9" dstintfrole="undefined" proto=6 service="RLDNP3"
direction="outgoing" policyid=1 sessionid=1204 applist="test" action="pass"
appcat="Operational.Technology" app="RealPort.DNP3_Confirm" incidentserialno=88083404
msg="Operational.Technology: RealPort.DNP3_Confirm," clouduser="34 -> 34" filename="Null"
apprisk="elevated" cloudaction="others" 
```

# Domain fronting protection

FortiOS can protect against domain fronting in both explicit proxy and proxy-based firewall policies. In both cases, FortiGate checks whether the domain of the request matches the host domain in the HTTP header, and then allows, blocks, or monitors the traffic. This feature enhances security by preventing unauthorized access that could result from domain mismatches. 

```javascript
config firewallprofile-protocol-optionsedit protocolconfig httpsetdomain-fronting{allow|monitor|block|strict}nextendend 
```

# Command

# Description

```txt
domain-fronting {allow | block | monitor} 
```

Configure HTTP domain fronting (default $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ block). 

l allow: allow domain fronting. 

l monitor: allow and log domain fronting. 

l block: block and log domain fronting. 

l strict: block and log domain fronting. Will block potential matching IP and domain. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/4c93e05b6fa06b11f722676a51394e4b4b17bf6b26e5740e92c812518981e05a.jpg)


Domain fronting protection supports HTTP/1.1 but not HTTP/2. 

# Example

In this example, the server name indication (SNI) in the request is httpbin.org, and the host header in the request is google.com. 

When FortiGate has an explicit proxy policy configured with set domain-fronting block, traffic is blocked and logged when the request domain does not match the HTTP header domain. 

l Example traffic log: 

```html
1: date=2024-06-11 time=10:38:23 eventtime=1718127503650731465 tz=-0700" logid="000000013" type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.77 srcport=41548 srcintf="port2" srcintfrole="undefined" dstip=3.211.196.247 dstport=443 dstintf="port3" dstintfrole="undefined" srccountry="Reserved" dstcountry="United States" sessionid=1542161161 proto=6 action="deny" policyid=1 policytype="proxy-policy" poluid="01352fb2-1370-51ef-8ac3-c46f77827b80" service="HTTPS" trandisp="noop" duration=0 sentbyte=0 rcvbyte=0 sentpkt=0 rcvdpkt=0 appcat="unscanned" utmaction="block" countweb=1 msg="Traffic denied because of domain fronting" utmref=65498-0 
```

l Example Web filter UTM log: 

```html
1: date=2024-06-11 time=10:38:23 eventtime=1718127503650663438 tz=-0700" logid="0320013318"
type="utm" subtype="webfilter" eventtype="domain-fronting" level="notice" vd="vdom1"
policyid=1 poluuid="01352fb2-1370-51ef-8ac3-c46f77827b80" policytype="proxy-policy"
sessionid=1542161161 transid=1 srcip=10.1.100.77 srcport=41548 srccountry="Reserved"
srcintf="port2" srcintfrole="undefined" dstip=3.211.196.247 dstport=443 dstcountry="United
States" dstintf="port3" dstintfrole="undefined" proto=6 httpmethod="GET" service="HTTPS"
hostname="google.com" agent="curl/7.83.1" profile="protocol" action="blocked" requtype="direct" 
```

url="https://google.com/" sentbyte $\mathtt { \Gamma } = 8 6 \theta$ rcvdbyte $\mathord { \ b = } 5 4 7 6$ direction $\mid =$ "outgoing" msg="Domain fronting detected" rawdata $=$ "HTTP Host <google.com> does not match SNI <httpbin.org>" 

When FortiGate has a transparent proxy policy configured with set domain-fronting monitor, traffic is passed and logged when the request domain does not match the HTTP header domain. 

l Example traffic log: 

1: date=2024-06-11 time=11:14:22 eventtime=1718129661884640964 tz="-0700" logid="0000000010" type="traffic" subtype $=$ "forward" level $\mathbf { \Psi } _ { \cdot } =$ "notice" vd="vdom1" srcip=10.1.100.77 srcport=44250 srcintf="port2" srcintfrole $=$ "undefined" dstcountry $=$ "United States" srccountry $=$ "Reserved" dstip=3.211.196.247 dstport=443 dstintf $=$ "port3" dstintfrole="undefined" sessionid=2024 service="web" proxyapptype $=$ "web-proxy" proto=6 action="accept" policyid $\Rightarrow 2$ policytype $^ { 1 = }$ "proxypolicy" poluuid="05d56dfc-1370-51ef-5315-e0ee922dd3b5" trandisp $^ { 1 = }$ "snat" transip=172.16.200.2 transport=44250 duration ${ } = 0$ wanin=15331 rcvdbyte=15331 wanout=578 lanin=777 sentbyte=777 lanout=12868 appcat $\mathbf { \sigma } =$ "unscanned" utmaction="allow" countweb $^ { 1 = 1 }$ utmref=65496-0 

l Example Web filter UTM log: 

1: date=2024-06-11 time=11:14:22 eventtime=1718129661808321505 tz="-0700" logid="0320013318" type $=$ "utm" subtype $=$ "webfilter" eventtype $^ { 1 = }$ "domain-fronting" level $=$ "notice" vd $=$ "vdom1" policyid $= 2 2$ poluuid="05d56dfc-1370-51ef-5315-e0ee922dd3b5" policytype $=$ "proxy-policy" sessionid $= 2 0 2 4$ transid $^ { = 1 }$ srcip=10.1.100.77 srcport=44250 srccountry="Reserved" srcintf="port2" srcintfrole="undefined" srcuuid="e3659a44-136f-51ef-2b98-b3a63e02baed" dstip $^ { = 3 }$ .211.196.247 dstport ${ _ { = 4 4 3 } }$ dstcountry $=$ "United States" dstintf="port3" dstintfrole $=$ "undefined" dstuuid="e3659a44-136f-51ef-2b98-b3a63e02baed" proto ${ \boldsymbol { \mathbf { \mathit { \sigma } } } } _ { = 6 }$ httpmethod $=$ "GET" service $^ { \ast = }$ "HTTPS" hostname="google.com" agent $\mathbf { \sigma } =$ "curl/7.83.1" profile $=$ "protocol" action="passthrough" reqtype $=$ "direct" url $=$ "https://google.com/" sentbyte $\scriptscriptstyle { = } 7 4 6$ rcvdbyte $= 5 4 7 6$ direction $=$ "outgoing" msg="Domain fronting detected" rawdata="HTTP Host <google.com> does not match SNI <httpbin.org>" 

# Inline CASB

The inline CASB security profile enables the FortiGate to perform granular control over SaaS applications directly on firewall policies. The supported controls include: 

<table><tr><td>Control</td><td>Description</td></tr><tr><td>Privilege control</td><td>Specify the action to apply to user activities per application such as upload, download, share, delete, log in, and so on. 
See Privilege control on page 2279 for an example.</td></tr><tr><td>Safe search</td><td>On SaaS applications that support searching, enable and select the level of safe search. 
See Safe search on page 2282 for an example.</td></tr><tr><td>Tenant control</td><td>Allow only users belonging to specific domains to access the SaaS application. 
See Tenant control on page 2284 for an example.</td></tr><tr><td>Advanced tenant control</td><td>Allows for much more granular manipulation of HTTP requests, including custom headers and dynamic attribute mapping. 
See Advanced tenant control on page 2287 for an example.</td></tr><tr><td>UTM bypass</td><td>For each user activity, bypass further UTM scanning any of the following security profiles: 
• Antivirus 
• DLP 
• File filter 
• Video filter 
• Web filter 
See UTM bypass on page 2290 for an example.</td></tr></table>

Administrators can customize their own SaaS applications, matching conditions, and custom controls and actions. 

A firewall policy must use proxy-based inspection with a deep inspection SSL profile to apply the inline CASB profile and scan the traffic payload. 

Inline CASB can be applied to a firewall policy or a proxy policy. 

This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 111 for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/cf0fef39e5ddd2294451acc7713ef68b7436536dfab487fad0a509094f26eff1.jpg)


The Inline-CASB Application Definitions entitlement is licensed under the basic firmware and updates contract. To view the entitlement information, go to System > FortiGuard and expand the Firmware, VM, and base subscriptions section in the Subscriptions $>$ Licensed tab. 

# To enable inline CASB security profiles in the GUI:

1. Go to System $>$ Feature Visibility. 

2. Enable Inline-CASB in the Security Features section. 

3. Click Apply. 

See Inline CASB examples on page 2278 for sample configurations. 

# Inline CASB examples

The following examples are included: 

l Privilege control on page 2279 

l Safe search on page 2282 

l Tenant control on page 2284 

l Advanced tenant control on page 2287 

l UTM bypass on page 2290 

l Customized SaaS application and user activity on page 2293 

l Support control factors in exchanged JSON data for custom SaaS applications on page 2298 

# Privilege control

In this example, logging in to Microsoft Outlook is blocked by the privilege control settings in the inline CASB profile. 

# To configure an inline CASB profile with privilege control in the GUI:

1. Configure the inline CASB profile: 

a. Go to Security Profiles $>$ Inline-CASB and click Create new. 

b. Enter a Name, such as outlook_test. 

c. In the SaaS Applications table, click Create new. The Create SaaS Application Rules pane opens. 

d. Set the Application to microsoft-outlook, then click Next. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/a3f5fcac00c9ed1bfd7ff3db0924c9c6807d897964d1800ea89c6f089c59621d.jpg)


e. Enable Logging. 

f. In the Privilege Control table, select login and from the Set Action dropdown, select Block. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/997a0b2a6596efadbf0d8dee8af4478b7fe87b1d444ad504eaa0c0dc461433a8.jpg)


g. Click OK. 

2. Configure the firewall policy: 

a. Go to Policy & Objects $>$ Firewall Policy. Edit an existing policy, or create a new one. 

b. Set the Inspection Mode to Proxy-based. 

c. In the Security Profiles section, enable Inline-CASB and select the outlook_test profile. 

d. Set the SSL Inspection profile to one that uses deep inspection. 

e. Configure the other settings as needed. 

f. Click OK. 

# To configure an inline CASB profile with privilege control in the CLI:

1. Configure the inline CASB profile: 

```ruby
config casb profile
edit "outlook_test"
config saas-application
edit "microsoft-outlook"
config access-rule
edit "microsoft-outlook-login"
set action block
next
end
next
end 
```

2. Configure the firewall policy: 

```txt
config firewall policy  
edit 6  
set name "casb_test"  
set srcintf "port1"  
set dstintf "port3"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set inspection-mode proxy  
set ssl-ssl-profile "ssl"  
set casb-profile "outlook_test"  
set nat enable  
next  
end 
```

# To test the configuration:

1. Open a browser and attempt to access the Outlook login page. 

2. The traffic is blocked by the firewall policy. The browser displays a replacement message: Blocked by Inline CASB Control. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/b3df8b032330d30ba9d0f750a69bda1c45a719d63fa16f4829d0d99b0453e43a.jpg)


# Sample log:

```html
1: date=2023-08-18 time=16:59:32 eventtime=1692403171962221884 tz=-0700" logid="2500010000" type="utm" subtype="casb" eventtype="casb" level="warning" vd="vdom1" msg="CASB access was blocked because it contained banned activity." policyid=6 sessionid=63635 srcip=10.1.100.195 dstip=20.190.190.130 srcport=61013 dstport=443 srcintf="port1" srcintfrole="undefined" dstintf="port3" dstintfrole="undefined" proto=6 action="block" profile="outlook_test" saasapp="microsoft-outlook" useractivity="microsoft-outlook-login" activitycategory="activity-control" 
```

# Safe search

In this example, safe search is configured for Google in the inline CASB profile. 

# To configure an inline CASB profile with safe search in the GUI:

1. Configure the inline CASB profile: 

a. Go to Security Profiles $>$ Inline-CASB and click Create new. 

b. Enter a Name, such as google_test. 

c. In the SaaS Applications table, click Create new. The Create SaaS Application Rules pane opens. 

d. Set the Application to google, then click Next. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/5bc3c2bd557609759ee4e562bcb7d332dea3cb8b0c5381a72d2639da0aa5a38a.jpg)


e. Enable Safe search. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/c484f373acef489f000860f5168a7338231be7c2bd0c7427a4022aebbd081565.jpg)


f. Click OK. 

2. Configure the firewall policy: 

a. Go to Policy & Objects $>$ Firewall Policy. Edit an existing policy, or create a new one. 

b. Set the Inspection Mode to Proxy-based. 

c. In the Security Profiles section, enable Inline-CASB and select the google_test profile. 

d. Set the SSL Inspection profile to one that uses deep inspection. 

e. Configure the other settings as needed. 

f. Click OK. 

# To configure an inline CASB profile with safe search in the CLI:

1. Configure the inline CASB profile: 

```txt
config casb profile edit "google_test" config saas-application edit "google" set safe-search enable set safe-search-control "strict" next end next 
```

2. Configure the firewall policy: 

```tcl
config firewall policy  
edit 7  
set name "casb_test gmail"  
set srcintf "port1"  
set dstintf "port3"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set inspection-mode proxy  
set ssl-ssl-profile "ssl"  
set casb-profile "google_test"  
set nat enable  
next  
end 
```

# To test the configuration:

1. Open a browser and attempt to search in Google for content that is considered mature or explicit. 

2. The sensitive content is filtered out in the search results. 

# Sample log:

1: date=2023-08-18 time=17:01:36 eventtime=1692403295962385271 tz="-0700" logid="2500010002" type $=$ "utm" subtype $=$ "casb" eventtype $=$ "casb" level $=$ "information" vd $=$ "vdom1" msg="CASB access was monitored because it contained activity." policyid=7 sessionid=63774 srcip=10.1.100.195 dstip=142.250.217.98 srcport $= 6 1 0 6 5$ dstport $= 4 4 3$ srcintf="port1" srcintfrole $=$ "undefined" dstintf="port3" dstintfrole $=$ "undefined" proto ${ \boldsymbol { \mathbf { \mathit { \sigma } } } } = 6$ action $\mid =$ "monitor" profile $=$ "google_test" saasapp $=$ "google" useractivity="google-safe-search" activitycategory="safe-search-control" 

# Tenant control

In this example, tenant control is configured for Microsoft in the inline CASB profile for the fortinet-us.com domain. 

# To configure an inline CASB profile with tenant control in the GUI:

1. Configure the inline CASB profile: 

a. Go to Security Profiles $>$ Inline-CASB and click Create new. 

b. Enter a Name, such as microsoft_test. 

c. In the SaaS Applications table, click Create new. The Create SaaS Application Rules pane opens. 

d. Set the Application to microsoft, then click Next. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/3012dbff6a77ef0fe8e6b2522d481375690077a6b76da16ca72cd954899d808e.jpg)


e. Enable Tenant control. Click the $^ +$ and enter fortinet-us.com. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/ee7e1ab0158210576d287f159f260f5a75e1545b769f0ddb52841c95f9b5f6f7.jpg)


# f. Click OK.

2. Configure the firewall policy: 

a. Go to Policy & Objects $>$ Firewall Policy. Edit an existing policy, or create a new one. 

b. Set the Inspection Mode to Proxy-based. 

c. In the Security Profiles section, enable Inline-CASB and select the microsoft_test profile. 

d. Set the SSL Inspection profile to one that uses deep inspection. 

e. Configure the other settings as needed. 

f. Click OK. 

# To configure an inline CASB profile with tenant control in the CLI:

1. Configure the inline CASB profile: 

```txt
config casb profile  
edit "microsoft_test"  
config saas-application  
edit "microsoft"  
set tenant-control enable  
set tenant-control-tenants "fortinet-us.com"  
next  
end  
next 
```

# 2. Configure the firewall policy:

```ruby
config firewall policy  
edit8 set name "casb_test_microsoft" set srcintf "port1" set dstintf "port3" set action accept set srcaddr "all" set dstaddr "all" set schedule "always" set service "ALL" set utm-status enable set inspection-mode proxy set ssl-ssl-profile "ssl" set casb-profile "microsoft_test" set nat enable next end 
```

# To test the configuration:

1. Open a browser and attempt to log in to Microsoft Office 365 with a fortinet-us.com account. 

2. Since the domain is valid, the user can log in successfully. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/6492af3b1eafa0eb4e43fcd82bd3b5c0cadcf4f12383b22af628e6ef387407ca.jpg)


3. Attempt to log in to Microsoft Office 365 with another account with a different domain. 

4. The domain is invalid. The user is unable to log in, and an error message appears: Your network administrator has blocked access. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/ce33fc02f1c1ac4f72832e88cd3b4b50fd26cb46d4c17280d2a39a6394074738.jpg)


# Sample log:

1: date=2023-08-18 time=17:09:25 eventtime $=$ 1692403765238967943 tz="-0700" logid="2500010002" type $=$ "utm" subtype $=$ "casb" eventtype $^ { 1 = }$ "casb" level="information" vd="vdom1" msg="CASB access was monitored because it contained activity." policyid=8 sessionid=65108 srcip=10.1.100.195 dstip=20.189.173.15 srcport=61912 dstport $= 4 4 3$ srcintf="port1" srcintfrole="undefined" dstintf $\stackrel { \cdot } { = }$ "port3" dstintfrole $=$ "undefined" proto ${ \boldsymbol { \mathbf { \mathit { \sigma } } } } = 6$ action $\mid =$ "monitor" profile="microsoft_test" saasapp $=$ "microsoft" useractivity="ms-tenant-control" activitycategory="tenant-control" 

# Advanced tenant control

Advanced tenant control allows administrators to go beyond simple tenant restriction by performing granular manipulation of HTTP headers—including adding, modifying, or deleting request headers. By defining custom SaaS applications and user activities, administrators can inject specific metadata (such as business unit, location, or tenant IDs) into the traffic flow for better visibility or compliance at the destination SaaS application. 

# To configure a customized inline CASB profile with advanced tenant control:

1. Configure the CASB SaaS application: 

```txt
config casb saas-application edit "httpbin" set domains "httpbin.org" config input-attributes edit "business_name" next edit "city" next 
```

```txt
edit "province" next end next end 
```

2. Configure the CASB user activity: 

```txt
config casb user-activity  
edit "httpbin-tenant"  
set application "httpbin"  
set category advanced-tenant-control  
config control-options  
edit "tenant-control"  
config operations  
edit "add_header1"  
set action new-on-not-found  
set header-name "X-Business-Name"  
set value-from-input enable  
set value-name-from-input "business_name"  
next  
edit "add_header2"  
set action new-on-not-found  
set header-name "X-City"  
set value-from-input enable  
set value-name-from-input "city"  
next  
edit "add_header3"  
set action new-on-not-found  
set header-name "X-Province"  
set value-from-input enable  
set value-name-from-input "province"  
next  
end  
next  
end 
```

3. Configure the inline CASB profile: 

```tcl
config casb profile
edit "advanced_casb"
config saas-application
edit "httpbin"
set tenant-control enable
config advanced-tenant-control
edit "httpbin-tenant"
config attribute
edit "business_name"
set input "Pochiya Limited"
next 
```

```txt
edit "city" set input "Coquitlam" next edit "province" set input "BC" next end next end next next end next next 
```

4. Configure the firewall policy: 

```tcl
config firewall policy  
edit 1  
set utm-status enable  
set inspection-mode proxy  
set ssl-ssh-profile "deep-inspection"  
set casb-profile "advanced_casb"  
set schedule "always"  
set service "HTTPS"  
set action accept  
next  
end 
```

# Verification

To verify that the headers are being injected correctly, perform a request from a client behind the FortiGate to the configured domain using curl: 

```txt
# curl -k https://httpbin.org/headers
{
    "headers": {
        "Accept": "*/*",
        "Host": "httpbin.org",
        "User-Agent": "curl/7.68.0",
        "X-Business-Name": "Pochiya Limited",
        "X-City": "Coquitlam",
        "X-Province": "BC"
    }
} 
```

The successful verification of the custom headers (X-Business-Name, X-City, and X-Province) confirms that the FortiGate is successfully intercepting the HTTPS traffic, identifying the SaaS application context, and performing real-time header manipulation. 

# UTM bypass

In this example, UTM bypass is configured for Dropbox file downloading in the inline CASB profile. 

# To configure an inline CASB profile with UTM bypass in the GUI:

1. Configure the inline CASB profile: 

a. Go to Security Profiles $>$ Inline-CASB and click Create new. 

b. Enter a Name, such as dropbox_test. 

c. In the SaaS Applications table, click Create new. The Create SaaS Application Rules pane opens. 

d. Set the Application to dropbox, then click Next. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/0b8c039eef814745026a84adaff1e73f4affc45e78560340b85fe39c9656a198.jpg)


e. Enable Logging. 

f. In the Privilege Control table, select download-file and from the Set Action dropdown, select Bypass. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/e1a9d761a3543eeeb3619b3c38722f7dff5c0812a903606f7c34966ea84a54e3.jpg)


The Bypass UTM Profile(s) pane opens. 

g. Click the $^ +$ and set Profile(s) to File Filter. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/53b14b989b2acd4048f66de132e9fe7e7512615c165126acdd62244b44856a40.jpg)


h. Click OK to save the bypass UTM profile. 

i. Click OK to save the inline CASB profile 

2. Configure the firewall policy: 

a. Go to Policy & Objects $>$ Firewall Policy. Edit an existing policy, or create a new one. 

b. Set the Inspection Mode to Proxy-based. 

c. In the Security Profiles section, enable Inline-CASB and select the dropbox_test profile. 

d. Set the SSL Inspection profile to one that uses deep inspection. 

e. Configure the other settings as needed. 

f. Click OK. 

# To configure an inline CASB profile with UTM bypass in the CLI:

1. Configure the inline CASB profile: 

```txt
config casb profile
edit "dropbox_test"
config saas-application
edit "dropbox"
config access-rule
edit "dropbox-download-file"
set bypass file-filter
set action bypass
next 
```

```txt
end next end next end end 
```

2. Configure the firewall policy: 

```txt
config firewall policy  
edit9 set name "casb_test_dropbox" set srcintf "port1" set dstintf "port3" set action accept set srcaddr "all" set dstaddr "all" set schedule "always" set service "ALL" set utm-status enable set inspection-mode proxy set ssl-ssl-profile "ssl" set casb-profile "dropbox_test" set nat enable next end 
```

# To test the configuration:

1. Open a browser and log in to Dropbox. 

2. Attempt to download a file, such as a PDF. The download is successful. 

# Sample log:

```txt
1: date=2023-08-18 time=17:15:29 eventtime=1692404129378193492 tz=-0700" logid="2500010001"
type="utm" subtype="casb" eventtype="casb" level="information" vd="vdom1" msg="CASB access was allowed although it contained activity."
policyid=9 sessionid=65452 srcip=10.1.100.195
dstip=162.125.1.15 srcport=62110 dstport=443 srcintf="port1" srcintfrole="undefined"
dstintf="port3" dstintfrole="undefined" proto=6 action="bypass" profile="dropbox_test"
saasapp="dropbox" useractivity="dropbox-download-file" activitycategory="activity-control" 
```

# Customized SaaS application and user activity

In this example, a custom SaaS application is created (pc4) with a custom user action. When a user accesses pc4.qa.fortinet.com/virus, they are redirected to pc4.qa.fortinet.com/testweb/testweb.htm. 

# To configure a customized inline CASB profile in the GUI:

# 1. Configure the inline CASB profile:

a. Go to Security Profiles $>$ Inline-CASB and click Create new. 

b. Enter a Name, such as custom_test. 

c. In the SaaS Applications table, click Create new. The Create SaaS Application Rules pane opens. 

d. In the Application dropdown, click the $^ +$ to create a custom entry. The Create Inline-CASB SaaS Application pane opens. 

e. Enter the Name (pc4) and Domains (pc4.qa.fortinet.com), then click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/7c79b4a4d087bda5ee359c5b5780d4c9a726a57b3b8d38d9c9b3f23b52f755eb.jpg)


f. Select pc4 and click Next. 

g. Configure the custom control and action: 

i. In the Custom Controls table, Create new. The Create Custom Control pane opens. 

ii. Enter a Name, such as pc4-virus_test_replace. 

iii. Set Apply when HTTP packet matches to All of the following. 

iv. Enable URL path and enter /virus. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/a6b9d3e7938d2267b90a2147d6d846119c2d36555b9b8f729927ff0b79fc55d9.jpg)


v. In the Application-Defined Controls table, Create new. The Create Custom Control Action pane opens. 

vi. Enter a Name, such as virus_replace_operation. 

vii. Set the Control Type to Edit URL path. 

viii. Set the Action to Replace path with value. 

ix. Set the Path to /virus. 

x. Set the Value to /testweb/testweb.html. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/4f9ec2ccdadbd320d5b7382033ac941d25c78404af572c8102df4af8442ca624.jpg)


xi. Click OK to save the custom action. 

xii. Click OK to save the custom control. 

h. Click OK to save the application rule. 

i. Click OK to save the inline CASB profile. 

2. Configure the firewall policy: 

a. Go to Policy & Objects $>$ Firewall Policy. Edit an existing policy, or create a new one. 

b. Set the Inspection Mode to Proxy-based. 

c. In the Security Profiles section, enable Inline-CASB and select the custom_test profile. 

d. Set the SSL Inspection profile to one that uses deep inspection. 

e. Configure the other settings as needed. 

f. Click OK. 

# To configure a customized inline CASB profile in the CLI:

1. Configure the CASB SaaS application: 

```txt
config casb saas-application edit "pc4" set domains "pc4.qa.fortinet.com" next end 
```

2. Configure the CASB user activity: 

```txt
config casb user-activity
edit "pc4-virus_test_replace"
set application "pc4"
set category other
config match
edit 1
    config rules
    edit 1
    set type path
    set match-value "/virus"
    next
    end
    next
    end
    config control-options
    edit "virus_replace_operation"
    config operations
    edit "virus_replace_operation"
    set target path
    set action replace
    set search-key "/virus"
    set values "/testweb/testweb.html"
    next
    end
    next
    end
    next 
```

3. Configure the inline CASB profile: 

```tcl
config casb profile
edit "custom_test"
config saas-application
edit "pc4"
config custom-control
edit "pc4-virus_test_replace"
config option
edit "virus_replace_operation"
next
end
next
end
next 
```

4. Configure the firewall policy: 

```txt
config firewall policyedit10 
```

```tcl
set name "casb_test(custom"   
set srcintf "port1"   
set dstintf "port3"   
set action accept   
set srcaddr "all"   
set dstaddr "all"   
set schedule "always"   
set service "ALL"   
set utm-status enable   
set inspection-mode proxy   
set ssl-ssl-profile "ssl"   
set casb-profile "custom_test"   
set nat enable   
next   
end 
```

# To test the configuration:

1. Open a browser and go to pc4.qa.fortinet.com/virus. 

2. Access is redirected to pc4.qa.fortinet.com/testweb/testweb.htm. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/4d44373bdbf164efb77a5325d2dfbcb694a26e36cc432c6682f9baf158000120.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/26d15e0e14d2fab7d48237db61ce3c780dfabf12241a42dbcc23026dd7041aef.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/972cdac73ae659c7b9331eae6f0ca421263a7a57c28c7afd84d16dec2d7d6f86.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/7b88465b37aa5cd26ba04b48d373a229da2cfab09ea418ad7b92afbd70593769.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/82343be6c5f1d899eba8b9e930aa468927d531c37f5ec813aef3a6f47de74c38.jpg)


this is a new test web 

# Sample log:

```html
1: date=2023-08-21 time=08:31:06 eventtime=1692631866382806917 tz=-0700" logid="2500010001"
type="utm" subtype="casb" eventtype="casb" level="information" vd="vdom1" msg="CASB access was allowed although it contained activity."
policyid=10 sessionid=3139 srcip=10.1.100.195
dstip=172.16.200.44 srcport=56774 dstport=80 srcintf="port1" srcintfrole="undefined"
dstintf="port3" dstintfrole="undefined" proto=6
url="http://pc4.qa.fortinet.com/testweb/testweb.html" action="bypass" profile="custom_test"
saasapp="pc4" useractivity="pc4-virus_test_replace" activitycategory="other" 
```

# Support control factors in exchanged JSON data for custom SaaS applications

The inline CASB security profile supports control factors, such as tenant information in JSON data exchanged between a web browser and a custom SaaS application. For example, for some custom SaaS applications, the URL does not change to reflect the type or identity of the user or organization when logged in as such tenant information is exchanged using JSON data instead of through changes in the URL. JSON data can be extracted using JQ filters (see https://jqlang.org/manual/v1.5/#basic-filters). 

In this example, the administrator wants to distinguish between two types of users in different categories, and assign different actions accordingly. The following two SaaS application requests will be made: 

```shell
curl -k https://httpbin.org/headers -H "Partners-Data: {'company': 'contractorsA'}"  
curl -k https://httpbin.org/headers -H "Partners-Data: {'company': 'contractorsB'}" 
```

Sending the CURL request for contractorsA as: 

```txt
GET /headers HTTP/2.0   
Host: httpbin.org   
user-agent: curl/7.68.0   
accept: \*/\*   
partners-data:{'company': 'contractorsA'} 
```

Traffic is classified based on the tenant information company in the HTTP request header Partners-Data. Traffic from contractorsA is authorized and monitored, and traffic from contractorsB is blocked. 

This information is transported in a JSON structure within the request, so the JQ tenant extraction feature is used. 

# To configure a CASB SaaS application in the GUI:

1. Go to Security Profiles $>$ Inline-CASB and select the SaaS Application tab. 

2. Click Create New. 

3. Enter a Name, such as httpbin. 

4. Enter the Domains, such as httpbin.org. 

5. In Tenant Controls, select the Output controls tab and then click Create New. 

6. Enter the Attribute, such as company, then click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/1ec7d4e7c4ad528b814d2137063cbe5f49d437e3633a4bbf23d6ec48ff125aca.jpg)


7. Click OK. 

# To configure a CASB profile in the GUI:

1. Go to Security Profiles $>$ Inline-CASB and, on the Profile tab, click Create New. 

2. Enter a Name, such as casbProfile. 

3. In the SaaS applications table, click Create New. 

4. Select the httpbin custom application (custom applications are at the bottom of the list), then click Next. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/1d47f32d3d66599e723a32041900e4a531358eeea2c8b2bf6f2b59e178bc100b.jpg)


5. In the Custom controls table, click Create New. 

6. Enter a Name, such as partners. 

7. Enable URL path and set it to /headers. This how the user activity (UA) will be identified. The administrator needs to find a way to recognize this traffic, which can be done using the path, a special header/value pair, or the URL domain name. 

8. Enable Apply this control to specific tenants. 

9. Set Apply when HTTP packet matches to Header, because in this case the JSON is in the HTTP header. 

10. Set Header value to Partners-Data. 

11. Set jq filter to .[].company. This is the tenant extraction field; it tells the FortiGate to extract the company field from the JSON structure that is in the HTTP request header. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/aeb964de1721f84e0b749f1a9b5cbb17632a4867d85c2240a0284146436e92fc.jpg)


12. In the Apply action by attribute match table click Create New. 

13. Configure the tenant information for contractorsA: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/3575e86bdd857ed04459694be0446d9d759defd6cc4edc4a088a570f374172dc.jpg)


<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>contractorsA</td></tr><tr><td>Attribute</td><td>company</td></tr><tr><td>Match pattern</td><td>substring</td></tr><tr><td>Value</td><td>contractorsA</td></tr></table>

14. Click OK, then click Create New again to configure the tenant information for contractorsB: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>contractorsB</td></tr><tr><td>Attribute</td><td>company</td></tr><tr><td>Match pattern</td><td>substring</td></tr><tr><td>Value</td><td>contractorsB</td></tr></table>

15. Click OK. 

16. In the Apply action by attribute match table, select contractorsB and click Set Action $>$ Block. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/0ecf969ea89665902fab47b5c84d0077ec56428cdf95dbac129215523789328f.jpg)


17. Click OK to save the custom control. 

18. Click OK to save the SaaS application rules. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/7b3af8cfa05b54d3f6d8d1396b403ef58b3a698c4a134564725957f99f1de7a8.jpg)


19. Click OK to save the CASB profile. 


To configure a CASB SaaS application in the CLI:


```txt
config casb saas-application edit "httpbin" set domains "httpbin.org" config output-attributes edit "company" next end next end 
```

# To configure a CASB profile in the CLI:


1. Configure CASB user activity:


```batch
config casb user-activity edit "httpbin-partners" set application "httpbin" set category other config match edit 1 config rules edit 1 set type path set match-value "/headers" next end config tenant-extraction set status enable set jq ".\"req-headers\.”.[].company" 
```

```txt
config filters edit 1 set header-name "Partners-Data" next end end next end end next next 
```

2. Configure CASB attribute match rules: 

```txt
config casb attribute-match edit "httpbin-contractorsA" set application "httpbin" config match edit 1 config rule edit 1 set attribute "company" set match-pattern substr set match-value "contractorsA" next end next end next edit "httpbin-contractorsB" set application "httpbin" config match edit 1 config rule edit 1 set attribute "company" set match-pattern substr set match-value "contractorsB" next end next end next 
```

3. Configure a CASB profile: 

```shell
config casb profile
edit "casbProfile"
config saas-application
edit "httpbin"
config custom-control
edit "httpbin-partners" 
```

```txt
config attribute-filter edit 1 set attribute-match "httpbin-contractorsA" set action monitor next edit 2 set attribute-match "httpbin-contractorsB" set action block next end next end next next end next next 
```

# To test the profile:

1. Make the following two SaaS application requests: 

```shell
curl -k https://httpbin.org/headers -H "Partners-Data: {'company': 'contractorsA'}"  
curl -k https://httpbin.org/headers -H "Partners-Data: {'company': 'contractorsB'}" 
```

2. Check the logs to see that the SaaS application request for contractorsA is passed and a log is generated: 

```txt
1: date=2025-03-22 time=00:25:19 eventtime=1742628319441656177 tz=-0700" logid="2500010002"
type="utm" subtype="casb" eventtype="casb" level="information" vd="vdom1" policyid=1
poluuid="e0a45778-05e0-51f0-d77d-e4e8a02811e2" policytype="policy" sessionid=7535
srcip=10.1.100.13 dstip=54.236.151.211 srcport=46476 dstport=443 srcintf="lan"
srcintfrole="undefined" srcuuid="bcbee936-05e0-51f0-5712-f0e95616dde0" dstintf="mgmt"
dstintfrole="lan" dstuuid="bcbee936-05e0-51f0-5712-f0e95616dde0" proto=6
url="https://httpbin.org/headers" action="monitor" profile="casbProfile" saasapp="httpbin"
activity="httpbin-partners" subaction="monitor" tenantmatch="matched"
activitycategory="other" msg="CASB access was monitored because it contained activity." 
```

3. In the GUI, go to Log & Report $>$ Security Events and view the Inline-CASB event logs. 

4. Confirm that the SaaS application request for contractorsB is blocked, as its sub-action is set to block. 

```txt
Summary Logs 2025-04-02 18:27:51->2025-04-02 19:27:36 Search Date/Time URL Level Action User Activity Sub Action 2025/04/02 19:27:27 https://httpbin.org/headers Warning monitor httpbin-partners block 2025/04/02 19:27:20 https://httpbin.org/headers Information monitor httpbin-partners monitor 
```

# Intrusion prevention

Intrusion Prevention System (IPS) detects network attacks and prevents threats from compromising the network, including protected devices. IPS can be in the form of a standalone appliance, or part of the feature set of a Next Generation Firewall (NGFW), such as FortiGate. IPS utilizes signatures, protocol decoders, heuristics (or behavioral monitoring), threat intelligence (such as FortiGuard Labs), and advanced threat detection in order to prevent exploitation of known and unknown zero-day threats. FortiGate IPS is even capable of performing deep packet inspection to scan encrypted payloads in order to detect and prevent threats from attackers. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/0e14e59d8109f248e97f07a36ff9c2692cbe2e2d94dc898a7a507d1942eab39e.jpg)


When implementing IPS profiles, Fortinet recommends tuning the sensor to reflect the environment that it is protecting. This involves selecting only signatures that match the services and devices that it is meant to protect, and adjusting thresholds for selected anomalies to suit your environment. 

Networks and devices are often exploited through vulnerabilities. Software vulnerabilities are one such example where a bug or inherent weakness in the code provides attackers an opportunity to gain access to the software. More severe vulnerabilities allow unauthorized access, data loss, and execution of malicious code. Exploitation of these vulnerabilities can cause damage to the machine and infect others. While the best solution is to patch vulnerabilities as soon as patches are available, IPS signatures offer a solution to detect and block exploitation of many vulnerabilities before they enter the network. 

# IPS signatures

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/d398e13dd32e7bce54279859a69716e0ed8e93236b27dcf43d5aa843f189af68.jpg)


In order to download updated IPS definitions, at least 1 policy with a security profile that has IPS scanning must be enabled. 

Fortinet’s solution combines industry-leading threat intelligence from FortiGuard Labs with the FortiGate NGFW to identify the latest threats and prevent them from entering your network. IPS signatures are one such method for delivering the latest protection. FortiGuard Labs uses AI and Machine Learning (ML) to analyze billions of events every day. The FortiGuard Labs research team also proactively performs threat research to discover new vulnerabilities and exploitation, and produces signatures to identify such threats. These IPS signatures are delivered to each FortiGate daily, so that the IPS engine is armed with the latest databases to match the latest threats. 

# IPS sensors

A FortiGate IPS sensor is a collection of IPS signatures and filters that define the scope of what the IPS engine will scan when the IPS sensor is applied. An IPS sensor can have multiple sets of signatures and/or filters. A set of IPS signatures consists of manually selected signatures, while a set of IPS filters consists of filters based on signature attributes like target, severity, protocol, OS, and application. Each signature has predefined attributes and an action, such as block, allow, monitor (pass), quarantine, and reset. It is also possible to create custom IPS signatures to apply to an IPS sensor. 

From the Security Profiles $>$ Intrusion Prevention pane, you can create new IPS sensors and view a list of predefined sensors. 

FortiOS includes the following predefined IPS sensors with associated predefined signatures: 

<table><tr><td>Predefined IPS sensors</td><td>Description</td></tr><tr><td>all_default</td><td>Filters all predefined signatures, and sets action to the signature&#x27;s default action.</td></tr><tr><td>all_default_pass</td><td>Filters all predefined signatures, and sets action to pass/monitor.</td></tr><tr><td>default</td><td>Filters all predefined signatures with severity of Critical/High/Medium. Sets action to signature&#x27;s default action.</td></tr><tr><td>high_security</td><td>Filters all predefined signatures with severity of Critical/High/Medium, and sets action to Block. For Low severity signatures, sets action to signature&#x27;s default action.</td></tr><tr><td>protect_client</td><td>Protects against client-side vulnerabilities by filtering on Target=Client. Sets action to signature&#x27;s default action.</td></tr><tr><td>protect_email_server</td><td>Protects against email server-side vulnerabilities by filtering on Target=Server and Protocol=IMAP, POP3 or SMTP. Sets action to signature&#x27;s default action.</td></tr><tr><td>protect_http_server</td><td>Protects against HTTP server-side vulnerabilities by filtering on Target=Server and Protocol=HTTP. Sets action to signature&#x27;s default action.</td></tr><tr><td>wifi-default</td><td>Filters all predefined signatures with severity of Critical/High/Medium. Sets action to signature&#x27;s default action. Used in profile for offloading WiFi traffic.</td></tr></table>

# New signatures

When new vulnerabilities are discovered and the FortiGuard team creates signatures to match them, the priority is to match the malicious traffic and release the signature as quickly as possible. As a result, the signatures are more broad at the start and become refined over time, incidentally causing some false positives. For this reason, the signatures are often released with an action of pass. 

You must decide on the tradeoff between protection and usability with potential false positives. The high_ security IPS sensor (or any custom sensor which overwrites the default action of Medium/High/Critical) should be used when false positives are acceptable to provide a higher level of security. 

# DDoS attacks

Besides protecting against threats and exploitation of vulnerabilities, the IPS engine is also responsible for mitigating Denial of Service (DoS) attacks where attackers attempt to bring a service down by flooding the target with traffic from distributed systems. Using anomaly-based defense, FortiGate can detect a variety of L3 and L4 anomalies and take action against these attacks. This can be configured under IPv4 and IPv6 DoS Policies, which is discussed in detail under DoS policy on page 1745. 

This section contains the following topics: 

l Signature-based defense on page 2307 

l Configuring an IPS sensor on page 2310 

l IPS configuration options on page 2313 

l IPS signature filter options on page 2326 

l SCTP filtering capabilities on page 2319 

l Diameter protocol inspection on page 2322 

This section also provides the following examples about IPS sensors: 

l IPS with botnet C&C IP blocking on page 2330 

l IPS signatures for the operational technology security service on page 2334 

l IPS sensor for IEC 61850 MMS protocol on page 2335 

l IPS Modbus TCP decoder on page 2337 

l AI and ML-based IPS detection on page 2339 

l Support Ethernet layer protocols in the IPS engine on page 2342 

# Signature-based defense

Signature-based defense is used against known attacks or vulnerability exploits. These often involve an attacker attempting to gain access to your network. The attacker must communicate with the host in an attempt to gain access, and this communication includes commands or sequences of commands and variables. The IPS signatures include these command sequences, allowing the FortiGate unit to detect and stop the attack. 

This section describes the following components used in signature-based defense: 

l IPS signatures on page 2307 

l Protocol decoders on page 2308 

l IPS engine on page 2308 

l IPS sensors on page 2308 

l IPS filters on page 2309 

l Custom and predefined signature entries on page 2310 

l Policies on page 2310 

# IPS signatures

IPS signatures are the basis of signature-based intrusion prevention. Every attack can be reduced to a particular string of commands or a sequence of commands and variables. Signatures include this information, and FortiGate uses the information to detect and stop attacks. 

Signatures also include characteristics about the attack they describe. These characteristics include the network protocol associated with the attack, the vulnerable operating system, and the vulnerable application. 

To view the complete list of signatures, go to Security Profiles $>$ IPS Signatures. The list of signatures includes predefined and custom signatures. You can hover over the name of the IPS signature to display a pop-up window that includes an ID number. You can click the ID number to display the FortiGuard page. 

# Protocol decoders

Before examining network traffic for attacks, the IPS engine uses protocol decoders to identify each protocol appearing in the traffic. Attacks are protocol-specific, so your FortiGate unit conserves resources by looking for attacks only in the protocols used to transmit them. For example, the FortiGate unit will only examine HTTP traffic for the presence of a signature describing an HTTP attack. 

# IPS engine

Once the protocol decoders separate the network traffic by protocol, the IPS engine examines the network traffic for the attack signatures by using IPS sensors. 

# IPS sensors

The IPS engine does not examine network traffic for all signatures. The IPS engine examines network traffic for signatures specified in IPS sensors. You must first create an IPS sensor, and then you can specify what signatures the IPS sensor will use. You can add individual signatures to IPS sensors, or you can add filters to IPS sensors, and the filters automatically include the applicable signatures. 

To view IPS sensors, go to Security Profiles $>$ Intrusion Prevention. To create a new sensor, click Create New. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/b60f97967aafcc3f205e68b1064c365abb004992201a1bdd776a29ed6b6933ee.jpg)


An IPS sensor is composed of IPS signatures and filters. Under IPS Signatures and Filters, click Create New to create a set of IPS signatures or a set of IPS filters. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/32546e0473be67a7947a3a55f08387cdb2a890496e057f9ad762e72fd9b26a82.jpg)


You can create IPS sensors for specific types of traffic, and then select the IPS sensors in firewall policies designed to handle the same type of traffic. For example, you can specify all of the web-server related signatures in an IPS sensor, and select the IPS sensor in a firewall policy that controls all traffic to and from a web server that is protected by the FortiGate unit. 

The FortiGuard Service periodically adds new predefined signatures to counter new threats. New predefined signatures are automatically included in IPS sensors that are configured to use filters when the new signatures match existing filter specifications. For example, if you have an IPS sensor with a filter that includes all signatures for the Windows operating system, your filter will automatically incorporate new Windows signatures that the FortiGuard Service adds to the database. 

IPS signature and filter entries are checked from top down. When a signature is found in a set of signatures or filters, the action defined for the signature is taken. 

# IPS filters

IPS sensors can contain one or more IPS filters. A filter is a collection of signature attributes that you specify. The signatures that have all of the attributes specified in a filter are included in the IPS filter. 

Following are the attribute groups: 

l Target 

l Severity 

l Protocol 

l OS 

l Application 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/76a0a037d3f2ec46dc3317d8ba834b83d7d91281ec4c3c4b13a11330ce10a7a1.jpg)


Starting in FortiOS 6.4.2, you can also filter by CVE ID or CVE pattern by using the CLI. See FortiOS 6.4 New Features $>$ IPS signature filter options. 

When selecting multiple attributes within the same group, the selections are combined by using a logical OR. When selecting multiple attributes between attribute groups, each attribute group is combined by using a logical AND. 

Once you select filters in the GUI, the filtered list of IPS signatures are displayed. Adjust your filters accordingly to construct a suitable list for your needs. 

For example, if your FortiGate unit protects a Linux server running the Apache web server software, you could create a new filter to protect it. By setting OS filter attribute to Linux, and the filter attribute Application to Apache, the filter will include only the signatures that apply to both Linux and Apache. If you wanted to scan for all the Linux signatures and all the Apache signatures, you would create two filters, one for each. 

To view the filters in an IPS sensor, go to Security Profiles $>$ Intrusion Prevention, select the IPS sensor, and click Edit. 

# Custom and predefined signature entries

Signature entries allow you to add individual, custom or predefined IPS signatures to an IPS sensor. If you need only one signature, or you want to manually select multiple signatures that don’t fall into the criteria for an IPS filter, adding a signature entry to an IPS sensor is the easiest way. Signature entries are also the only way to include custom signatures in an IPS sensor. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/7d95af637eb16554633c5da0c3e811fd54fa7832c859bc60f9e87727fb0fe9dd.jpg)


To select an individual signature, click a signature, and select Add Selected. The signature moves to the Selected list. 

To select multiple signatures, use the Search bar to perform a keyword search, and then click Add All Results to move all entries to the Selected list. 

# Overriding the default action

Each IPS signature comes with a default action such as Block and Pass. In some scenarios, you may want to override this action. You can override a set of IPS filter or signatures. By default, a set of IPS filter or signatures has an action of Default, which applies a signature’s default action when the signature is matched. By changing the action, you can override the setting for all signatures within the filter or signature set. 

# Policies

You must select an IPS sensor in a security policy or an interface policy to apply the IPS sensor to traffic. An IPS sensor that it not selected in a policy is not applied to network traffic. 

# Configuring an IPS sensor

You can configure IPS sensors to be used in policies in the GUI. 

# To configure an IPS sensor:

1. Go to Security Profiles $>$ Intrusion Prevention. 

2. Click Create New. 

# 3. Configure the following settings:

<table><tr><td>Name</td><td>Enter a unique name for the sensor.</td></tr><tr><td>Comments</td><td>Enter a comment (optional).</td></tr><tr><td>Block malicious URLs</td><td>Enable to block malicious URLs based on a local malicious URL database on the FortiGate to assist in the detection of drive-by exploits. See Malicious URL database for drive-by exploits detection on page 2314.</td></tr><tr><td>IPS Signature and Filters</td><td>Select a signature or filter to assign to the sensor. See Configuring signatures and filters on page 2311.</td></tr><tr><td>Botnet C&amp;C</td><td></td></tr><tr><td>Scan Outgoing Connections to Botnet Sites</td><td>Define the botnet scanning across traffic that matches the policy: 
• Disable: Do not scan connections to botnet servers. 
• Block: Block connections to botnet servers. 
• Monitor: Log connections to botnet servers. 
See IPS with botnet C&amp;C IP blocking on page 2330.</td></tr></table>

# 4. Click OK.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/4474bbcd3415389d7a82189b03fe2ca215ef5e03de5e51f398db6cc65d6378ee.jpg)


For information on configuring IPS sensors in the CLI, see IPS configuration options on page 2313. 

# Configuring signatures and filters

Signatures and filters can be configured and added to IPS sensors. A filter is a collection of signature attributes. Any signatures that meet all of the attributes specified in a filter are automatically included in the IPS sensor. See IPS signature filter options on page 2326. 

# To configure a Signature entry of type Filter:

1. Go to Security Profiles $>$ Intrusion Prevention. 

2. Click Create New. 

3. Configure the IPS sensor settings. 

4. In IPS Signatures and Filters, click Create New. The Add Signatures pane is displayed. 

5. Configure the settings as follows: 

<table><tr><td>Type</td><td>Select Filter.</td></tr><tr><td>Action</td><td>Click the dropdown menu and select the action when a signature is triggered: 
• Allow: Allow traffic to continue to its destination. 
• Monitor: Allow traffic to continue to its destination and log the</td></tr><tr><td></td><td>activity. 
• Block: Drop traffic that matches the signature. 
• Reset: Reset the session whenever the signature is triggered. 
• Default: Use the default action of the signature. Search for the signature in the IPS Signature pane to view the default Action. 
• Quarantine: Block the matching traffic. Enable packet logging. 
Quarantine the attacker.</td></tr><tr><td>Packet logging</td><td>Enable packet logging to save a copy of the packets when they match the signature. Packet copies can be analyzed later. 
Packet logging is not supported on all FortiGate devices. FortiAnalyzer logging or a hard disk are required to support this feature; see the Feature Platform Matrix.</td></tr><tr><td>Status</td><td>Define the signature status: 
• Enable: Enable the signature. 
• Disable: Disable the signature. 
• Default: Use the default status of the signature. Search for the signature in the IPS Signature pane to view the default Status.</td></tr><tr><td>Filter</td><td>Select the + to open the Select Entries field and select filter entries. There are different entry categories: 
• Target: Refers to the type of device targeted by the attack. 
• Severity: Refers to the level of the threat posed by the attack. 
• Protocol: Refers to the protocol that is the vector for the attack. 
• OS: Refers to the Operating System affected by the attack. 
• Application: Refers to the application affected by the attack.</td></tr></table>

6. Select one or more signatures from the IPS Signatures pane. 

7. Click OK. The signature is added to the IPS sensor. 

8. Click OK. 

Individual signatures, custom or predefined IPS signatures can be selected for an IPS sensor. If you need only one signature, or you want to manually select multiple signatures that don’t fall into the criteria for an IPS filter, adding a signature entry to an IPS sensor is the easiest way. 

# To configure a Signature entry of type Signature:

1. Go to Security Profiles $>$ Intrusion Prevention. 

2. Click Create New. 

3. Configure the IPS sensor settings. 

4. In IPS Signatures and Filters, click Create New. The Add Signatures pane is displayed. 

5. Configure the settings as follows: 

<table><tr><td>Type</td><td>Select Signature.</td></tr><tr><td>Action</td><td>Click the dropdown menu and select the action when a signature is triggered: 
• Allow: Allow traffic to continue to its destination.</td></tr><tr><td></td><td>Monitor: Allow traffic to continue to its destination and log the activity.
Block: Drop traffic that matches the signature.
Reset: Reset the session whenever the signature is triggered.
Default: Use the default action of the signature. Search for the signature in the IPS Signature pane to view the default Action.
Quarantine: Block the matching traffic. Enable packet logging.
Quarantine the attacker.</td></tr><tr><td>Packet Logging</td><td>Enable packet logging to save a copy of the packets when they match the signature. Packet copies can be analyzed later.
Packet logging is not supported on all FortiGate devices.
FortiAnalyzer logging or a hard disk are required to support this feature; see the Feature Platform Matrix.</td></tr><tr><td>Status</td><td>Define the signature status:
• Enable: Enable the signature.
• Disable: Disable the signature.
• Default: Use the default status of the signature. Search for the signature in the IPS Signature pane to view the default Status.</td></tr><tr><td colspan="2">Rate-based settings</td></tr><tr><td>Default</td><td>Use the default rate-based settings.</td></tr><tr><td>Specify</td><td>Specify the rate-based settings:
• Threshold: Enter the threshold. See IPS signature rate count threshold on page 2314.
• Duration (seconds): Enter the duration in seconds.
• Track By: Select the tracking method as Any, Source IP, or Destination IP.</td></tr><tr><td>Exempt IPs</td><td>Add IP addresses that are exempt from the signature rules.
Click Edit IP Exemptions and click Create New. Edit the Source IP/Netmask and the Destination IP/Netmask to define the IP address for exemption. Click OK to add it to Exempt IPs.</td></tr></table>

6. Select one or more signatures from the IPS Signatures pane. 

7. Click OK. The signature is added to the IPS sensor. 

8. Click OK. 

# IPS configuration options

Besides configuring an IPS filter or selecting IPS signatures for an IPS sensor, you can configure additional IPS options for each sensor or globally for all sensors. This topic introduces the following available configuration options: 

l Malicious URL database for drive-by exploits detection on page 2314 

l IPS signature rate count threshold on page 2314 

l Botnet C&C on page 2315 

l Hardware acceleration for flow-based security profiles (NTurbo and IPSA) on page 2316 

l Extended IPS database on page 2316 

l IPS engine-count on page 2317 

l OT threat definitions on page 2317 

l Fail-open on page 2318 

l IPS buffer size on page 2318 

l Session count accuracy on page 2319 

l Protocol decoders on page 2319 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/439e26d01173be84c76703451398dca06421b6ac37f2d1eae450d7113d8f40b6.jpg)


To configure IPS sensors, signatures, and filters in the GUI, see Configuring an IPS sensor on page 2310. 

# Malicious URL database for drive-by exploits detection

This feature uses a local malicious URL database on the FortiGate to assist in detection of drive-by exploits, such as adware that allows automatic downloading of a malicious file when a page loads without the user's detection. The database contains all malicious URLs active in the last one month, and all drive-by exploit URLs active in the last three months. The number of URLs controlled are in the one million range. 

This feature can be enabled from an IPS sensor in the GUI by going to Security Profiles $>$ Intrusion Prevention and editing or creating an IPS Sensor, then enabling Block malicious URLs. See Configuring an IPS sensor on page 2310. 

# To enable the blocking of malicious URLs in the CLI:

```ruby
configips sensor edit <profile> set block-malicious-uril {enable | disable} next   
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/6e249b16ef046dee16408afe9a9b9d926c676a29124fb0730fbc2d0f06ec9a7f.jpg)


Blocking malicious URLs is not supported on some FortiGate models, such as FortiGate 51E, 50E, or 30E. 

# IPS signature rate count threshold

You can use the IPS signature rate-based settings to specify a rate count threshold that must be met before the signature is triggered. A rate count threshold provides a more controlled recording of attack activity. For example, if multiple login attempts produce a failed result over a short period of time, then an alert would be sent and traffic might be blocked, which is a more manageable response than sending an alert every time a login fails. 

This can be configured from the GUI by going to Security Profiles $>$ Intrusion Prevention. Create or edit an IPS sensor. Within the sensor, edit the IPS signatures and filters. Only IPS signatures have the rate-based settings option. IPS filters do not. See Configuring an IPS sensor on page 2310. 

Some settings are only available in the CLI. 

# To configure the IPS signature rate-based settings in the CLI:

```txt
configips sensor edit<sensor> configentries edit<filterIDnumber> set rule <ids> set rate-count <integer> set rate-duration <integer> set rate-mode{continuous|periodical} set rate-track {none|src-ip|dest-ip|dhcp-client-mac|dns-domain} next end next end 
```

```txt
rule <ids> The predefined or custom IPS signatures to add to the sensor.   
rate-count <integer> The count of the rate (0 - 65535, default = 0). The rate-count must be configured before the other rate settings can be set.   
rate-duration <integer> Duration of the rate, in seconds (0 - 65535, default = 60)   
rate-mode {continuous | periodical} How the count threshold is met. continuous: If the action is set to block, the action is engaged as soon as the rate-count is reached. For example, if the count is 10, the traffic would be blocked as soon as the signature is triggered 10 times. This is the default. periodical: The FortiGate allows up to the value of the rate-count incidents where the signature is triggered during the rate-duration. For example, if the rate count is 100 and the duration is 60, the signature would need to be triggered 100 times in 60 seconds for the action to be engaged.   
rate-track {none | src-ip | dest-ip | dhcp-client- mac | dns-domain} Track one of the protocol fields within the packet (default = none). 
```

# Botnet C&C

See IPS with botnet C&C IP blocking on page 2330 for information on configuring settings in the CLI. 

# Hardware acceleration for flow-based security profiles (NTurbo and IPSA)

Some FortiGate models support a feature call NTurbo that can offload flow-based firewall sessions to network processors. See also NTurbo offloads flow-based processing in the Hardware Acceleration Guide. For IPSA enhanced pattern matching, see IPSA offloads flow-based advanced pattern matching in the Hardware Acceleration Guide. 

Some FortiGate models also support offloading enhanced pattern matching for flow-based security profiles to CP8 or CP9 content processors. 

# To configure NTurbo and IPSA:

```tcl
config ips global
    set np-accel-mode {none | basic}
    set cp-accel-mode {none | basic | advanced}
end 
```

If the np-accel-mode option is available, your FortiGate supports NTurbo. The none option disables NTurbo, and basic (the default) enables NTurbo. 

If the cp-accel-mode option is available, your FortiGate supports IPSA. The none option disables IPSA, and basic enables basic IPSA, and advanced enables enhanced IPSA, which can offload more types of pattern matching than basic IPSA. The advanced option is only available on FortiGate models with two or more CP8 processors, or one or more CP9 processors. 

Starting in 7.6.5, memory usage for FortiGate models with 2 GB or 4 GB of RAM is optimized by: 

l Reducing the memory reserved for Network Processors (NPs) 

l Setting NTurbo max frame size to 1500. Interfaces with higher MTU will not offload to NTurbo. 

# Extended IPS database

Some models have access to an extended IPS Database. Because the extended database may affect FortiGate performance, the extended database package may be disabled by default on some models, such as entry-level models. 

You can only enable the extended IPS database by using the CLI. 

# To enable the extended IPS database:

```txt
configipsglobal setdatabaseextended end 
```

FortiGate models with the CP9 SPU receive the IPS full extended database, and the other physical FortiGate models receive a slim version of the extended database. The slim-extended DB is a smaller version of the full extended DB that contains top active IPS signatures. It is designed for customers who prefer performance. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/181122e7a60f364e8fabf78b510e5f0f19ecd66f6afe96ea91c4ab8e18389a9e.jpg)


Customers with non-CP9 SPU models need to upgrade to a CP9 SPU model (physical FortiGate) in order to get full IPS signature coverage. All FortiGate models 200 (E and F) and higher have a CP9 SPU. 

See Determining the content processor in your FortiGate unit in the FortiOS Hardware Acceleration Guide to check if your device has a CP9 SPU. 

FortiGate VMs with eight or more vCPUs can be configured to have a minimum of eight cores to be eligible to run the full extended database. Any FortiGate VM with less than eight cores will receive a slim version of the extended database. 

# IPS engine-count

FortiGate units with multiple processors can run one or more IPS engine concurrently. The engine-count CLI command allows you to specify how many IPS engines to use at the same time. 

# To specify the number of concurrent IPS engines running:

```txt
configipsglobal set engine-count <int> end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/5842898f00ffd1efe93587276c422b4517abdcda6bef5eb0c7325f8195d22192.jpg)


The recommended and default setting is 0, which allows the FortiGate unit to determine the optimum number of IPS engines. 

# OT threat definitions

Operational Technology (OT) threat definitions are defined to protect Industrial Control Systems (ICS), Operational Technology (OT) and SCADA systems, which are critical infrastructure used by manufacturing industries. An OT Security Service license is required to use this signature database. These signatures are excluded by default, but can be configured in the CLI. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/602bd6023e9b96f33c94e5bf140e620b042b5e7e795b44849f1d5bcc2681d910.jpg)


Enabling the OT threat definitions may impact IPS performance, since this increases the number of signatures to scan. To optimize IPS performance, enable only IPS signature packages that are needed. 

# To configure OT signatures:

```javascript
configipsglobal setexclude-signatures{none|ot} end 
```

# Fail-open

A fail-open scenario is triggered when IPS raw socket buffer is full. Therefore IPS engine has no space in memory to create more sessions and needs to decide whether to drop the sessions or bypass the sessions without inspection. 

# To enable fail-open mode:

```txt
configipsglobal setfail-open{enable|disable} end 
```

The default setting is disable, so sessions are dropped by IPS engine when the system enters fail-open mode. 

When enabled, the IPS engine fails open, and it affects all protocols inspected by FortiOS IPS protocol decoders, including but not limited to HTTP, HTTPS, FTP, SMTP, POP3, IMAP, and so on. When the IPS engine fails open, traffic continues to flow without IPS scanning. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/38daf695c54ccd0e44d2c2bb0d66a78e6386330eecc2cfcc1a2950a13ff36313.jpg)


Sessions offloaded to Nturbo do not support fail-open. When Nturbo data path is overloaded, traffic is dropped regardless of fail-open setting. 

# IPS buffer size

If system enters fail-open mode frequently, it is possible to increase the IPS socket buffer size to allow more data buffering, which reduces the chances of overloading the IPS engine. You can set the size of the IPS buffer. 

# To set the socket buffer size:

```txt
configipsglobal setsocket-size <int> end 
```

The default socket size and maximum configurable value varies by model. In short, socket-size determines how much data the kernel passes to the IPS engine each time the engine samples packets. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/fd78e028badaacf35d887d347678ad0f362b3cf746afceed8cd9c00eac4d9b7c.jpg)


Take caution when modifying the default value. If the socket-size is too large, the higher memory used by the IPS engine may cause the system to enter conserve mode more frequently. If set too low, the system may enter IPS fail-open mode too frequently. 

# Session count accuracy

The IPS engine can track the number of open session in two ways. An accurate count uses more resources than a less accurate heuristic count. 

# To configure the IPS open session count mode:

```ruby
config ips global
set session-limit-mode {accurate | heuristic}
end 
```

The default is heuristic. 

# Protocol decoders

The FortiGate Intrusion Prevention system uses protocol decoders to identify the abnormal traffic patterns that do not meet the protocol requirements and standards. For example, the HTTP decoder monitors traffic to identify any HTTP packets that do not meet the HTTP protocol standards. 

To change the ports a decoder examines, you must use the CLI. 

# To configure protocol decoder ports:

```ruby
configips decoder dns Decoder config parameter"port_list" setvalue "100,200,300" end   
end 
```

In this example, the ports examined by the DNS decoder were changed from the default 53 to 100, 200, and 300. 

You cannot assign specific ports to decoders that are set to auto by default. These decoders can detect their traffic on any port. Specifying individual ports is not necessary. 

# SCTP filtering capabilities

A Stream Control Transmission Protocol (SCTP) dissector and Payload Protocol Identifier (PPID) filter can be used to either terminate the SCTP session, or replace the offending data chunk with zeros to keep the client and server sequence numbers synchronized. The SCTP filter action can also pass the data chunk. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/cd198c9769ff7c4105da3a132c0ca814ad8f61fccac896d0e51a69195668666b.jpg)


# To configure and test an SCTP filter:

1. Configure an SCTP filter profile that uses the reset action: 

```tcl
config scp-filter profile
edit "scp"
set comment "Demo profile"
config ppid-filters
edit 1
set ppid 112233
set action reset
set comment "test chunk"
next
end
next 
```

2. Use the SCTP filter profile in a firewall policy: 

```txt
config firewall policy  
edit 1  
set name "1"  
set srcintf "port38"  
set dstintf "port37"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set ssl-ssh-profile "new-deep-inspection"  
set scp-filter-profile "scp"  
set logtraffic all  
next  
end 
```

3. On the SCTP client, confirm that the connection works and send a data chunk with PPID 112233. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/7cccc65e9eed26bec361df34c70355a9386e6d086e2ecb90ce049ac062c76e97.jpg)


4. The IPS engine detects the data chunk. The PPID matches the PPID filter, and the filter action is reset, so the data chunk is not received on the server, and the session is terminated. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/419e43d0d384ba86c9f2e7f73f52caf63ff5864095c01ff61a1c9e2e734dc9d2.jpg)


5. Change the filter action to replace: 

```txt
config sctp-filter profile edit "sctp" config ppid-filters edit 1 set action replace next end next end 
```

6. Resend the data chunk. 

7. The IPS engine detects the data chunk. The PPID matches the PPID filter, and the filter action is replace, so the data chunk is replaced with zeros. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/838783cab989d7a0d8b9bc0c0ae44aa7a0efebbaaaa7041178ac654373ccf32c.jpg)


# Diameter protocol inspection

Diameter protocol inspection is supported on the FortiGate, which offers the following capabilities. 

l Diameter-based packet forwarding and routing: the FortiGate can forward and route Diameter packets that match a firewall policy with an enabled and assigned diameter-filter profile. These diameter packets traverse over SCTP or TCP on the reserved port 3868. 

l Packet sanity checking: this feature checks if the packet passing through the FortiGate conforms to the Diameter protocol standards as defined in RFC 3588. 

l This includes checking the release version field, error command flags, message length, reserved command flag bits, command code, and tracking the request and answer of the Diameter-based packets. 

l Logging: for network auditing purposes, the traffic for both dropped and forwarded Diameter-based packets of the supported commands can be logged. By default, these are disabled. 

Diameter protocol is particularly important on interfaces that are used to exchange information with roaming partners, through the Internetwork Packet Exchange (IPX) network. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/019e79d5c0da0cac4faf06f34aff97fe5bbbfae5321f28de4fe224aa771f16b2.jpg)


This feature requires a valid IPS license. 

```txt
config diameter-filter profile edit <name> set monitor-all-messages {enable | disable} set log-packet {enable | disable} set track-requests-answers {enable | disable} set missing-request-action {allow | block | reset | monitor} set protocol-versionInvalid {allow | block | reset | monitor} set message-length invalid {allow | block | reset | monitor} set request-error-flag-set {allow | block | reset | monitor} set cmd-flags-reserve-set {allow | block | reset | monitor} set command-code-invalid {allow | block | reset | monitor} set command-code-range <min-max> next end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>monitor-all-messages {enable | disable}</td><td>Enable/disable logging for all User-Name and Result-Code AVP messages.</td></tr><tr><td>log-packet {enable | disable}</td><td>Enable/disable packet log for triggered Diameter settings.</td></tr><tr><td>track-requests-answers {enable | disable}</td><td>Enable/disable validation that each answer has a corresponding request.</td></tr><tr><td>missing-request-action {allow | block | reset | monitor}</td><td>Set the action to be taken for answers without a corresponding request.
• allow: allow or pass matching traffic.
• block: block or drop matching traffic.</td></tr><tr><td></td><td>reset: reset sessions for matching traffic. monitor: allow and log matching traffic.</td></tr><tr><td>protocol-versionInvalid {allow | block | reset | monitor}</td><td>Set the action to be taken for an invalid protocol version. allow: allow or pass matching traffic. block: block or drop matching traffic. reset: reset sessions for matching traffic. monitor: allow and log matching traffic.</td></tr><tr><td>message-length-valid {allow | block | reset | monitor}</td><td>Set the action to be taken for an invalid message length. allow: allow or pass matching traffic. block: block or drop matching traffic. reset: reset sessions for matching traffic. monitor: allow and log matching traffic.</td></tr><tr><td>request-error-flag-set {allow | block | reset | monitor}</td><td>Set the action to be taken for request messages with an error flag set. allow: allow or pass matching traffic. block: block or drop matching traffic. reset: reset sessions for matching traffic. monitor: allow and log matching traffic.</td></tr><tr><td>cmd-flags-reserve-set {allow | block | reset | monitor}</td><td>Set the action to be taken for messages with a command flag reserve bits set. allow: allow or pass matching traffic. block: block or drop matching traffic. reset: reset sessions for matching traffic. monitor: allow and log matching traffic.</td></tr><tr><td>command-code-invalid {allow | block | reset | monitor}</td><td>Set the action to be taken for messages with an invalid command code. allow: allow or pass matching traffic. block: block or drop matching traffic. reset: reset sessions for matching traffic. monitor: allow and log matching traffic.</td></tr><tr><td>command-code-range &lt;min-max&gt;</td><td>Set the valid range for command codes (min = 0, max = 16777215, default = 256-16777213).</td></tr></table>

# To configure Diameter protocol inspection:

1. Configure the Diameter filter profile: 

```tcl
config diameter-filter profile  
edit "diameter_profile"  
set monitor-all-messages disable  
set log-packet enable  
set track-requests-answers enable  
set missing-request-action block 
```

```txt
set protocol-version-invalid block  
set message-length-invalid block  
set request-error-flag-set block  
set cmd-flags-reserve-set block  
set command-code-invalid block  
set command-code-range 256-1677213  
next  
end 
```

2. Apply the Diameter filter to a firewall policy: 

```tcl
config firewall policy  
edit 1  
set srcintf "port1"  
set dstintf "port3"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set srcaddr6 "all"  
set dstaddr6 "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set ssl-ssh-profile "deep-inspection"  
set diameter-filter-profile "diameter_profile"  
set logtraffic all  
set auto-asic-offload disable  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/bf2d680a22e2712b77d6fbb2f61bf98fdb25deb970b342b5174e3c093d3c7770.jpg)


NTurbo does not fully support SCTP, so if the configuration includes Diameterover-SCTP, the auto-asic-offload setting should be disabled in the firewall policy. Otherwise, IPS does not get the full session packets. 

# Sample logs

# No matching request:

```txt
1: date=2023-11-09 time=11:04:32 eventtime=1699556673071701052 logid="0419016386" type="utm"
subtype="ips" eventtype="signature" level="alert" vd="vdom1" severity="info" srcip=10.1.100.32
srccountry="Reserved" dstip=172.16.200.33 dstcountry="Reserved" srcintf="port1"
srcintfrole="undefined" dstintf="port3" dstintfrole="undefined" sessionid=163572 action="dropped"
proto=132 service="sctp/3868" policyid=1 poluuid="c17362a6-7a84-51ee-0025-80ce4c60ec49"
policytype="policy" attack="Diameter.Response.Message.No.Matching.Request.Find"
direction="outgoing" attackid=52234 ref="http://www.fortinet.com/ids/VID52234"
incidentserialno=60817776 msg="diameter Decoder:
Diameter.Response.Message.No.Matching.Request.Found, command_code=317" 
```

# Invalid protocol version:

1: date=2023-11-08 time=20:20:54 eventtime=1699503655386037801 logid="0419016386" type="utm" subtype $=$ "ips" eventtype $=$ "signature" level $=$ "alert" vd="vdom1" severity $\mathbf { \equiv } =$ "info" srcip=10.1.100.32 srccountry="Reserved" dstip=172.16.200.33 dstcountry="Reserved" srcintf="port1" srcintfrole $=$ "undefined" dstintf="port3" dstintfrole $=$ "undefined" sessionid=117419 action $=$ "dropped" proto $^ { \cdot = 1 3 2 }$ service="sctp/3868" policyid=1 poluuid="c17362a6-7a84-51ee-0025-80ce4c60ec49" policytype="policy" attack $\equiv$ "Diameter.Invalid.Version" direction="outgoing" attackid=52229 ref $\stackrel { \cdot } { = }$ "http://www.fortinet.com/ids/VID52229" incidentserialno=60817657 msg="diameter_decoder: Diameter.Invalid.Version, protocol_version=2" 

# Incorrect message length:

1: date=2023-11-08 time=19:18:10 eventtime=1699499890820325221 logid="0419016386" type="utm" subtype $=$ "ips" eventtype="signature" level $=$ "alert" vd="vdom1" severity="info" srcip=10.1.100.32 srccountry="Reserved" dstip=172.16.200.33 dstcountry $^ { \prime } =$ "Reserved" srcintf="port1" srcintfrole $=$ "undefined" dstintf="port3" dstintfrole $=$ "undefined" sessionid=113487 action $=$ "dropped" proto $^ { \cdot = 1 3 2 }$ service="sctp/3868" policyid=1 poluuid="c17362a6-7a84-51ee-0025-80ce4c60ec49" policytype $=$ "policy" attack $\equiv$ "Diameter.Incorrect.Message.Length" direction="outgoing" attackid=52230 ref="http://www.fortinet.com/ids/VID52230" incidentserialno=60817601 msg="diameter_decoder: Diameter.Incorrect.Message.Length, message_length=174, packet_length=164" 

# Request error flag:

1: date=2023-11-08 time=19:27:29 eventtime=1699500449951027175 logid="0419016386" type $=$ "utm" subtype $=$ "ips" eventtype $=$ "signature" level $=$ "alert" vd="vdom1" severity="info" srcip=10.1.100.32 srccountry="Reserved" dstip=172.16.200.33 dstcountry="Reserved" srcintf $=$ "port1" srcintfrole $=$ "undefined" dstintf="port3" dstintfrole $=$ "undefined" sessionid=114134 action="dropped" proto $^ { \cdot = 1 3 2 }$ service="sctp/3868" policyid=1 poluuid="c17362a6-7a84-51ee-0025-80ce4c60ec49" policytype="policy" attack $\equiv$ "Diameter.Request.Message.Error.Flag.Set" direction="outgoing" attackid=52231 ref="http://www.fortinet.com/ids/VID52231" incidentserialno=60817619 msg="diameter_ decoder: Diameter.Request.Message.Error.Flag.Set, command_flags=A0" 

# Incorrect reserved bits:

1: date=2023-11-08 time=19:31:10 eventtime=1699500670891359990 logid="0419016386" type="utm" subtype $=$ "ips" eventtype $^ { 1 = }$ "signature" level $=$ "alert" vd="vdom1" severity="info" srcip=10.1.100.32 srccountry="Reserved" dstip=172.16.200.33 dstcountry="Reserved" srcintf="port1" srcintfrole $=$ "undefined" dstintf="po/cdoc/ImplementationDoc5906/FGT_FileFilter_7-4_2512_ 202311090951_correct config.confrt3" dstintfrole="undefined" sessionid=114400 action="dropped" proto $^ { \cdot = 1 3 2 }$ service $=$ "sctp/3868" policyi $\mathtt { d } = \mathtt { 1 }$ poluuid="c17362a6-7a84-51ee-0025-80ce4c60ec49" policytype="policy" attack $\equiv$ "Diameter.Incorrect.Reserved.Bits" direction="outgoing" attackid=52232 ref="http://www.fortinet.com/ids/VID52232" incidentserialno=60817626 msg="diameter_decoder: Diameter.Incorrect.Reserved.Bits, command_flags=82" 

# Out-of-range command code:

2: date=2023-11-08 time=16:59:41 eventtime=1699491581561225681 logid="0419016386" type $=$ "utm" subtype $=$ "ips" eventtype $=$ "signature" level $=$ "alert" vd="vdom1" severity="info" srcip=10.1.100.32 

```html
srccountry="Reserved" dstip=172.16.200.33 dstcountry="Reserved" srcintf="port1" srcintfrole="undefined" dstintf="port3" dstintfrole="undefined" sessionid=106658 action="dropped" proto=132 service="sctp/3868" policyid=1 poluuid="c17362a6-7a84-51ee-0025-80ce4c60ec49" policytype="policy" attack="Diameter.Message.Command.Overlong" direction="outgoing" attackid=52233 ref="http://www.fortinet.com/ids/VID52233" incidentserialno=60817600 msg="diameter Decoder: Diameter.Message.Command.Overlong, command_code=255, range_min=256, range_max=1677213" 
```

# IPS signature filter options

IPS signature filter options include hold time, CVE pattern, and IPS sensor attributes. 

# Hold time

The hold time option allows you to set the amount of time that signatures are held after a FortiGuard IPS signature update per VDOM. During the holding period, the signature's mode is monitor. The new signatures are enabled after the hold time to avoid false positives. 

The hold time can be from 0 days and 0 hours (default) up to 21 days, in the format ##d##h. 


To configure the amount of time to hold and monitor IPS signatures:


```txt
config system ips set signature-hold-time 3d12h set override-signature-hold-by-id enable end 
```

When a signature that is on hold is matched, the log will include the message signature is on hold: 

```txt
date=2010-07-06 time=00:00:57 logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="vd1" eventtime=1278399657778481842 tz=-0700" severity="info" srcip=10.1.100.22 srccountry="Reserved" dstip=172.16.200.55 srcintf="port13" srcintfrole="undefined" dstintf="port14" dstintfrole="undefined" sessionid=3620 action="detected" proto=6 service="HTTP" policyid=1 attack="Eicar.Virus.Test.File" srcport=52170 dstport=80 hostname="172.16.200.55" url="/virus/eicar" direction="incoming" attackid=29844 profile="test" ref="http://www.fortinet.com/ids/VID29844" incidentserialno=25165825 msg="file_transfer: Eicar.Virus.Test.File, (signature is on hold)" 
```


To view signatures being held by rule ID 29844 on the VDOM:


```txt
diagnose ips signature on-hold vd1 29844  
Rule: 29844, attack_id: 58886, last updated: 20170411  
Rule: 29844, attack_id: 59517, last updated: 20170411  
Rule: 29844, attack_id: 60105, last updated: 20170411 
```

# To view all help signatures on the VDOM:

# diagnose ips signature on-hold vd1 

Rule: 17541, attack_id: 20899, last updated: 20140423 

Rule: 17557, attack_id: 20934, last updated: 20140423 

Rule: 17559, attack_id: 20932, last updated: 20140423 

Rule: 17560, attack_id: 20933, last updated: 20140423 

Rule: 17562, attack_id: 20928, last updated: 20170908 

Rule: 17677, attack_id: 21187, last updated: 20171106 

Rule: 17713, attack_id: 43756, last updated: 20140424 

Rule: 17759, attack_id: 21298, last updated: 20140423 

... 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/fdb8e66d66951ed6bcf6fac80df6b6e9981661105493398ee78e52731b218b5d.jpg)


When diagnosing IPS signatures in the CLI, the Rule field corresponds to the attackid log field, the ID in the FortiGate GUI, as well as the IPS entry ID in the FortiGuard IPS encyclopedia. 

# Viewing on hold information in the GUI

On hold signatures are grayed out in the GUI with an hourglass icon beside the signature name. A tooltip displays the on hold expiry time and other details. 

On the Security Profiles $>$ IPS Signatures page, for example, the 

Adobe.Reader.Annots.api.setProps.Use.After.Free signature is on hold. Hover over the grayed-out entry to view the tooltip, which includes the action and hold time expiry. On this page, all on hold signatures are displayed as on hold regardless of whether override-signature-hold-by-id is enabled. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/4213260bac604983ed0fa6db0f0cf7d9de9c7f3f15138ad980c38544c6618f3b.jpg)


The same tooltip is available on the Edit IPS Sensor (Security Profiles $>$ Intrusion Prevention) page when creating or editing the IPS signatures. In the Add Signatures pane when the Type is Signature, signatures on hold are only displayed as on hold if override-signature-hold-by-id is enabled. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/ed411243899862a180a184fd579e2a7f48c8ef4158a02b723b8df738efe470b7.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/bd22dc8a10122d50026d5825803feda2b20d3f396cb32ad80751b533d3f0ab0c.jpg)


You can still use on hold signatures in an IPS sensor profile; however, the profile will not block matching traffic. It will monitor it instead (logging in effect) until the on hold time expires. 

# CVE pattern

The CVE pattern option allows you to filter IPS signatures based on CVE IDs or with a CVE wildcard, ensuring that any signatures tagged with that CVE are automatically included. 


To configure CVE patterns for CVE-2010-0177 and all CVE-2017 CVEs:


```txt
config ips sensor  
edit "CVE"  
set comment "CVE"  
config entries  
edit 1  
set CVE "CVE-2010-0177"  
set status enable  
set log-packet enable  
set action block  
next  
edit 2  
set CVE "CVE-2017"  
set action reset  
next  
end  
next 
```

For example, the CVE of the IPS signature Mozilla.Firefox.PluginArray.NsMimeType.Code.Execution is CVE-2010-0177. This matches the CVE filter in the IPS sensor, so traffic is blocked and logged: 

```html
date=2020-07-13 time=15:44:56 logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="vd1" eventtime=1594593896666145871 tz=-0700" severity="critical" srcip=10.1.100.22 srccountry="Reserved" dstip=172.16.200.55 srcintf="port2" srcintfrole="undefined" dstintf="port1" dstintfrole="undefined" sessionid=1638 action="dropped" proto=6 service="HTTPS" policyid=1 attack="Mozilla.Firefox.CriteriaNsMimeType.Code Execution" srcport=58298 dstport=443 hostname="172.16.200.55" url="/Mozilla" direction="incoming" attackid=20853 profile="sensor-1" ref="http://www.fortinet.com/ids/VID20853" incidentserialno=124780667 msg="web_client: Mozilla.Firefox.CriteriaNsMimeType.Code Execution," crscore=50 caction=4096 crlevel="critical" 
```

# IPS sensor attributes

When configuring IPS sensor profiles, IPS signatures can be filtered based on the attributes: default status, default action, vulnerability type, and the last update date. When monitoring the specific, filtered signatures, logs are not generated for other, irrelevant signatures. 

This avoids generating a lot of false positives due to many signatures having the pass action, which is never logged. 


To configure filters in an IPS sensor profile:


```txt
config ips sensor edit "test_default" config entries edit 1 set default-action pass set default-status enable set vuln-type 12 set last-modified before 2020/02/02 next end next end 
```

```txt
default-action {pass | block | all} Filter by signatures' default actions (default = all).  
default-status {enable | disable | all} Filter by signatures' default statuses (default = all).  
vuln-type <integer> ... <integer> Filter by signatures' vulnerability types.  
last-modified {before | after | between} Filter by signatures' last modified date (default = before 00/00/00). The date format is yyyyMMdd. The year range is 2001 - 2050. 
```

When the IPS profile is used in a firewall profile and then the EICAR virus test file signature is triggered, the signature matches the values set in the filter and logs are generated: 

```html
1:date=2022-02-15 time=14:07:03 eventtime=1644962823303491048 tz=-0800" logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="vd1" severity="info" srcip=10.1.100.11 srccountry="Reserved" dstip=172.16.200.55 dstcountry="Reserved" srcintf="port38" srcintfrole="undefined" dstintf="port37" dstintfrole="undefined" sessionid=1171 action="detected" proto=6 service="HTTP" policyid=1 poluuid="623d2d28-8ea7-51ec-00ef-7549685a77c2" policytype="policy" attack="Eicar.Virus.Test.File" srcport=47230 dstport=80 hostname="172.16.200.55" url="/virus/eicar" direction="incoming" attackid=29844 profile="test_default" ref="http://www.fortinet.com/ids/VID29844" incidentserialno=103809025 msg="file_transfer: Eicar.Virus.Test.File" 
```

```batch
get ips rule status | grep Eicar.Virus.Test.File -A 18   
rule-name:"Eicar.Virus.Test.File"   
rule-id:29844   
rev:10.111   
date:1491926400   
action:pass   
status:enable   
log: disable   
log-packet: disable   
severity:0.info 
```

```txt
service: TCP, HTTP, FTP, SMTP, POP3, IMAP, NNTP  
location: server, client  
os: All  
application: Other  
rate-count: 0  
rate-duration: 0  
rate-track: none  
rate-mode: continuous  
vuln_type: Anomaly 
```

# IPS with botnet C&C IP blocking

The Botnet C&C section consolidates multiple botnet options in the IPS profile. This allows you to enable botnet blocking across all traffic that matches the policy by configuring one setting in the GUI, or by the scan-botnet-connections option in the CLI. 

# To configure botnet C&C IP blocking in the GUI:

1. Go to Security Profiles $>$ Intrusion Prevention, and click Create New to create a new IPS sensor, or double-click an existing IPS sensor to open it for editing. 

2. Navigate to the Botnet C&C section. 

3. For Scan Outgoing Connections to Botnet Sites, select Block or Monitor. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/130290e50671b7b2a35511796c58760e7d48f8a1731d0cbf687776e2cb4be1ef.jpg)


4. Configure the other settings as needed. 

5. Click OK to save the IPS sensor. 

6. Add the IPS sensor to a firewall policy. 

The IPS engine will scan outgoing connections to botnet sites. If you access a botnet IP address, an IPS log is generated for this attack. 

7. Go to Log & Report $>$ Security Events and click the Intrusion Prevention card to view the log. 

# To configure botnet C&C IP blocking in the CLI:

```txt
configips sensor edit"Demo" set scan-botnet-connections{disable|block|monitor} next   
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/3384ad8c4e93bb3b6c17c42828b7c137539514876cf7d1d2d7aa475fa26cc832.jpg)


The scan-botnet-connections option is no longer available in the following CLI commands: 

l config firewall policy 

l config firewall interface-policy 

l config firewall proxy-policy 

l config firewall sniffer 

# Sample log

```txt
execute log filter category 4  
# execute log display  
1 logs found.  
1 logs returned. 
```

```html
1: date=2022-04-28 time=16:18:34 eventtime=1651187914585406621 tz=-0700" logid="0422016400" type="utm" subtype="ips" eventtype="botnet" level="warning" vd="vd1" msg="Botnet C&C Communication." severity="critical" srcip=10.1.100.11 srccountry="Reserved" dstip=2.58.149.169 srcintf="port13" srcintfrole="undefined" dstintf="port14" dstintfrole="undefined" sessionid=894198 action="dropped" srcport=41798 dstport=80 proto=6 service="HTTP" policyid=1 profile="sensor-1" direction="outgoing" attack="Loki" attackid=7630239 ref="http://www.fortinet.com/be?bid=7630239" crscore=50 craction=4 crlevel="critical" 
```

# Botnet IPs and domains lists

# To view botnet IPs and domains lists:

1. Go to System $>$ FortiGuard. 

2. Go to the Subscriptions $>$ Licensed tab. 

3. Expand Advanced Malware Protection to view Botnet domain definitions information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/f958e7ce9835f9722edc7160f5cd6cf855255c2c5f71fdccab9471a5a36f6e55.jpg)


4. Click the action. 

# Botnet C&C domain blocking

# To block connections to botnet domains:

1. Go to Security Profiles $>$ DNS Filter, and click Create New, or double-click an existing filter to open it for editing. 

2. Enable Redirect botnet C&C requests to Block Portal. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/1751df50de9bd048e9032e1e1f8a58df64677e446e3e35768cd5361fa3681e6c.jpg)


3. Configure the other settings as needed. 

4. Click OK. 

5. Add the filter profile to a firewall policy. 

# Botnet C&C URL blocking

# To block malicious URLs:

1. Go to Security Profiles $>$ Intrusion Prevention, and click Create New, or double-click an existing filter to open it for editing. 

2. Enable Block malicious URLs. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/c527782132b75a92d79455c10704994effa6803735a1b1103489fb0c7cb3309e.jpg)


3. Configure the other settings as needed. 

4. Click OK. 

5. Add the sensor to a firewall policy. 

# Botnet C&C signature blocking

# To add IPS signatures to a sensor:

1. Go to Security Profiles $>$ Intrusion Prevention, and click Create New, or double-click an existing sensor to open it for editing. 

2. In the IPS Signatures and Filters section, click Create New. A list of available signatures appears. 

3. For Type, select Signature. Select the signatures you want to include from the list. 

4. Configure the other settings as needed. 

5. Click Add Selected. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/881cd842767e4debeb91c087419dd0629c148a03f3844fce4a15fe59132ee386.jpg)


6. Click OK to add the IPS signatures to the IPS sensor. 

7. Click OK to save the IPS sensor. 

8. Add the sensor to a firewall policy to detect or block attacks that match the IPS signatures. 

# IPS signatures for the operational technology security service

The FortiGuard Operational Technology (OT) includes both application control and intrusion prevention signatures for industrial applications and protocols. The OT attack definitions are only updated if the FortiGate has a valid OT Security Services license and an IPS security profile is used in a policy. 

By default, OT signatures are excluded from the signature lists in the GUI. 

# To verify that the FortiGate has a valid OT Security Service license:

1. Go to System $>$ FortiGuard $>$ Subscriptions tab. 

2. In the Licensed content, check the license status of Operational Technology (OT) Security Service. 

3. Expand the Operational Technology (OT) Security Service entry to see the current versions. 

# To force the industrial DB attack definitions to update:

1. Optionally, create an IPS profile: 

a. Go to Security Profiles $>$ Intrusion Prevention and click Create New. 

b. Enter a name for the profile. 

c. In the IPS Signatures and Filters table click Create New. 

d. Click OK. 

e. Click OK. 

See Intrusion prevention on page 2305 for more information. 

2. Use the IPS profile in a policy: 

a. Go to Policy & Objects $>$ Firewall Policy. 

b. Edit an existing policy, or click Create New to create a new policy. 

c. Under Security Profiles, enable IPS and select an IPS profile. 

d. Configure the remaining settings as needed, then click OK. 

3. Go to System $>$ FortiGuard and either click Update Licenses & Definitions Now, or wait for the next automatic update. The update could take a few minutes. 

4. Refresh the page, then check the Operational Technology (OT) Security Service versions to confirm that they have been updated. 

# To make OT IPS and application control signatures available in the GUI:

```txt
configipsglobal setexclude-signaturesnone end 
```

# To view the signatures in the GUI:

1. Go to Security Profiles $>$ Application Signatures and to find signatures that identify OT protocols. 

2. Go to Security Profiles $>$ IPS Signatures to find signatures that detect networks attacks that target OT assets. 

# To see the entire list of OT IPS Rules and OT Application Control rules, go to the following links:

l https://www.fortiguard.com/encyclopedia?type $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ otips 

l https://www.fortiguard.com/encyclopedia?type $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ otapp 

# To see the list of Industrial Application Control signatures, go to the following link:

l https://www.fortiguard.com/appcontrol?category $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ Industrial 

# IPS sensor for IEC 61850 MMS protocol

IEC 61850 is a SCADA protocol whose services are mapped to a number of protocols, including MMS services. MMS/ICCP detection is supported in IPS. The purpose of the MMS dissectors is to identify every IEC 61850 service to distinguish different MMS/ICCP messages. IPS engine 6.0.12 and later support MMS dissectors. 

The following scenarios are also supported: 

l Multiple MMS PDUs are transferred in one TCP payload, and the IPS engine identifies individuals. 

l An MMS message is split over multiple TCP segments, where MMS runs over COTP segments. 

l ICCP/TASE.2 that also uses MMS transport (ISO transport over TCP for ICCP) is detected. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/c0272eff34339c09af02e4d5717f1eda6006589f28804bb84a1fe631365f0f11.jpg)


OT signatures must be enabled in the global IPS settings to receive MMS/ICCP signatures. By default, OT signatures are excluded. 

```javascript
configipsglobal setexclude-signatures{none|ot} end 
```

Below are some OT signatures for MMS/ICCP messages that can be detected by the IPS engine. This is not an exhaustive list. 

l MMS_GetNameList.Request 

l MMS_GetNamedVariableListAttributes.Request 

l MMS_GetVariableAccessAttributes.Request 

l MMS_Identify.Request 

l MMS_Initiate.Request 

l MMS_Read.Request 

l MMS_Reset.Request 

l ICCP_Transfer.Reporting 

l ICCP_Create.Dataset 

l ICCP_Abort 

l ICCP_Start.Transfer.DSTransferSet 

l ICCP_Get.Dataset.Element.Values 

l ICCP_Get.Next.DSTransfer.Set.Value 

l ICCP_Delete.Dataset 

l ICCP_Start.Transfer.IMTransferSet 

# Diagnose command

The COTP dissector adds support for identifying every MMS PDU, and let the IPS engine separate them, like the Modbus and IEC-104 services for example. 

```yaml
# diagnose ips debug enable all
# diagnose debug enable
[284@78]ips_17_dsst Processor: serial=8142 create: cotp
[284@78]ips_17_dsst Processor: serial=8142 create: iec104
[284@78]ips_17_dsst Processor: serial=8142 create: modbus 
```

# Log samples

MMS dissectors can be triggered, and MMS/ICCP signatures can be monitored and logged. 

# Log samples:

```html
date=2020-03-26 time=15:51:10 logid="1059028704" type="utm" subtype="app-ctrl"  
eventtype="signature" level="information" vd="vd1" eventtime=1585263070836106492 tz=-0700"  
appid=43699 srcip=10.1.100.242 dstip=172.16.200.106 srcport=50963 dstport=102 srcintf="port13"  
srcintfrole="undefined" dstintf="port14" dstintfrole="undefined" proto=6 service="tcp/26112"  
direction="outgoing" policyid=1 sessionid=2711 applist="test" action="pass"  
appcat="Operational.Technology" app="MMS_Read.Request" incidentserialno=376610508  
msg="Operational.Technology: MMS_Read.Request," apprisk="elevated" 
```

```html
date=2020-03-26 time=16:15:45 logid="1059028704" type="utm" subtype="app-ctrl"  
eventtype="signature" level="information" vd="vd1" eventtime=1585091746264983273 tz=-0700"  
appid=44684 srcip=10.1.100.242 dstip=172.16.200.106 srcport=41665 dstport=102 srcintf="port13"  
srcintfrole="undefined" dstintf="port14" dstintfrole="undefined" proto=6 service="tcp/26112"  
direction="incoming" policyid=1 sessionid=194463 applist="test" action="pass"  
appcat="Operational.Technology" app="ICCP_Transfer.Reporting" incidentserialno=762763993  
msg="Operational.Technology: ICCP_Transfer.Reporting," apprisk="elevated" 
```

# IPS Modbus TCP decoder

Modbus TCP is a protocol used to facilitate communication between devices in the Operational Technology (OT) environment. By default, it uses TCP/502 port for communication. 

The IPS engine supports the Modbus TCP decoder, allowing it to decode Modbus protocol messages and enable application control signatures for Modbus commands and parameters. See Matching multiple parameters on application control signatures on page 2272 for information about parameter-level application policies. 

OT IPS signatures must be enabled in the global IPS settings to receive Modbus signatures for application control and vulnerability protection. OT IPS signatures are part of the FortiGuard OT security service, and are excluded by default. 

# To include OT IPS signatures:

```txt
configipsglobal setexclude-signaturesnone end 
```

Modbus application control signatures are listed on Security Profiles $>$ Application Signatures. Search for Modbus to see the Modbus signatures, such as Modbus_Diagnostics and Modbus_Read.Coils. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/16fbc05f004708aa845ca3b3f85fe40280fd02afe8e8a16a6b42c17cdc7c8e62.jpg)


Modbus vulnerability protection signatures are listed on Security Profiles $>$ IPS Signatures. Search for Modbus to see the Modbus signatures. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/7bd30344790a6175368539b0f6ae9d5dad98e37969e3c8d5ae85740b97d7904c.jpg)


By default, the Modbus decoder listens on TCP/502 port only, but can be configured to listen on additional TCP ports. 

To configure the Modbus decoder to listen on additional TCP ports: 

```ruby
config ipsdecoder"modbus Decoder" config parameter "port_list" set value "502:505" end   
end 
```

# AI and ML-based IPS detection

As cyber threats become increasingly sophisticated, traditional signature-based detection is struggling to keep up. To improve it, AI and machine learning-based models are trained on features extracted during protocol decoding, such as HTTP traffic. These models act as classifiers, distinguishing exploits from clean traffic through supervised learning. 

Instead of applying machine learning (ML) models blindly across all traffic, we will first use signatures for preliminary filtering, allowing AI-based detection to be more targeted and efficient. This hybrid approach will reduce false positives while maintaining high performance. 

# CLI syntax

The setting is enabled by default at the IPS global setting level: 

```txt
configipsglobal setmachine-learning-detection{enable|disable} end 
```

The AI/Machine Learning IPS Definitions package is downloaded by FortiOS from FortiGuard through FortiGuard updates. Devices with active IPS subscription can download this package. The package can be viewing in the diagnose autoupdate versions output. 

```txt
diagnose autoupdate versions | grep -A 7 AI   
AI/Machine Learning IPS Definitions   
Version: 2503.00100 signed   
Contract Expiry Date: Thu Jan 1 2032   
Last Updated using manual update on Thu Mar 13 18:01:37 2025   
Last Update Attempt: Thu Mar 13 18:01:37 2025   
Result: Updates Installed 
```

The IPS machine learning database version is displayed in the output of get system status command. 

```txt
get system status   
Version: FortiGate-1101E v7.6.3,build3495,250313 (interim)   
First GA patch build date: 240724   
Security Level: Low   
IPS-MLDB: 2503.00100(2025-03-13 03:43)   
... 
```

The IPS machine learning rules can be displayed in the output of get ips rule status command. For example, looking up rule 57293 returns the following: 

```txt
get ips rule status | grep -B 2 -A 16 57293  
rule-name: "Backdoor.Cobalt.Strike"  
rule-id: 57293 
```

```txt
rev: 0.000  
date: 2025-03-12 09:00:00  
action: pass  
status: enable  
log: disable  
log-packet: disable  
severity: 3.high  
service: TCP, HTTP  
location: client  
os: All  
application: All  
rate-count: 0  
rate-duration: 0  
rate-track: none  
rate-mode: continuous 
```

# Example

In the following example, AI and ML-based IPS detection is implemented on a regular firewall policy. As the IPS machine learning detection runs alongside traditional IPS signature detection, the configuration of the IPS sensor remains the same. 

# To add AI and ML-based IPS detection:

1. Configure an IPS sensor with machine learning signature Backdoor.Cobalt.Strike set to block: 

```txt
configips sensor edit"MI-test" configentries edit1 set rule 57293 setstatus enable set action block next end next end 
```

2. Apply the IPS sensory to a firewall policy: 

```tcl
config firewall policy  
edit 1  
set name "test"  
set srcintf "port2"  
set dstintf "port1"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL" 
```

```txt
set utm-status enable set ssl-ssh-profile "certificate-inspection" set ips-sensor "MI-test" next end 
```

3. Generate traffic from the client. 

4. Review the IPS event logs: 


# execute log filter category 4


```txt
date=2025-03-14 time=11:46:12 eventtime=1741977972028174920 tz=-0700" logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="root" severity="high" srcip=10.1.100.240 srccountry="Reserved" dstip=172.16.200.240 dstcountry="Reserved" srcintf="port2" srcintfrole="undefined" dstintf="port1" dstintfrole="undefined" sessionid=4012 action="dropped" proto=6 service="HTTP" policyid=1 poluuid="9d827014-00fa-51f0-e5af-640cff149b4a" policytype="policy" attack="Backdoor.Cobalt.Strike" srcport=52294 dstport=80 hostname="10.0.2.78" url="/understand/CYBERDOCS31/S4IR30UL" agent="Mozilla/5.0 (Windows NT 6.1; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/52.0.2743.116 Safari/537.36" httpmethod="GET" direction="incoming" attackid=57293 profile="MI-test" ref="http://www.fortinet.com/ids/VID57293" incidentserialno=181403686 msg="backdoor: Backdoor.Cobalt.Strike" forwardedfor="IK_ Z9RMF9GQCAZ5RZZ5CMHSUZZD4YTH6K8=\x07\x10Z%at=Icr>Gav=Jas?Nav?Coy?Lb<B`u?Baz=Jas<Bg~>Ga {2Laz<Mz20az>Fcz>G`t<M} >Ca{Fcr>F`r" crscore=30 craction=8192 crlevel="high" 
```

5. Review the IPS debug logs: 

```txt
# diagnose ips debug enable all
# diagnose debug enable
...
[699@214]ips_process_event: ctx 14: 6 => 2
[699@214]ips_process_event: ctx 14: 2 => 4
[699@214]ips_ml_classify_internal: model=0 labels=[0.9960013, 0.0]@0=0.9960013
[699@214]ips_match_rule: pattern matched 57293,99455: Backdoor.Cobalt.Strike
[699@214]ips_match_rule: matched rule 57293 99455 Backdoor.Cobalt.Strike (weight:0)
[699@214]ips_matchCandidates: set best rule 57293 99455 Backdoor.Cobalt.Strike
[699@214]ips_set_pkt_verdict: action=DROP
[699@214]ips_set_pkt_verdict: turn tcp drop to DROPSESSION
[699@214]ips_reportalert va_internal: v_id=57293, a_id=99455, log=1, log_pkt=1
[699@214]ips_log: id=57293 conf=0x44, action=1
[699@214]ips_logPacket: aid=99455 log=0xb
[699@214]match_ips: disarm ftgd queries when request is to be blocked.
[699@214]ips_process_event: ctx 14: 4 => 3
[699@214]ips_handle_pkt_verdict: drop a session, size=296
[699@214]ips_session_sched_release: serial=7429 close session 0x7f8a84751018, reason 0
[699@214]ips_process_event: ctx 14: 3 => 5
[699@-1]ips_dscct_http Prep_releasesess: sess 214: http release proxy layer 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/61547530aa5696ab0ae695dbbf07d702adcfcd29a393b660fe1f3cc5949b24a1.jpg)


To filter the debug logs to only display the bolded results, enter diagnose ips debug enable ml instead. 

# Support Ethernet layer protocols in the IPS engine

The IPS engine has been enhanced to detect industrial Ethernet protocols such as LLDP, GOOSE, EtherCAT, and PROFINET RT. Device detection starts to detect and log the Ethernet devices through the L2 protocol. Additionally, the IPS sensor detects the Ethernet protocol and logs the traffic. 

Custom signature rules have been enhanced with three new rule options for ethertype, mac_src, and mac_ dst. 

The L2 protocol to be detected by the custom signature is specified by the administrator through the Ethertype hexadecimal value for the ethertype option. 

In Examples 2 and 3 below, the ethertype value of $\theta { \times } 8 8 { \mathsf { c c } }$ is used to detect LLDP protocol traffic. 

The following examples are explored: 

l Example 1: Ethernet protocol device detection on the interface on page 2342 

l Example 2: Ethernet protocol detection with custom IPS signatures on the interface policy on page 2343 

l Example 3: Ethernet protocol detection with custom IPS signatures on the sniffer policy on page 2344 

# Example 1: Ethernet protocol device detection on the interface

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/5645ef1cfac33fa0ad43cca0993dc568ce4621a802e0021f247cfd793352c83e.jpg)


Device detection requires new signatures included in both the IoT Detection package and OT Detection package, which will be available in future FortiGuard updates. 

In this example, the IPS engine detects Ethernet devices, such as those using the LLDP protocol, which contains device information. 

# To apply Ethernet protocol device detection on the interface:

1. Enable device detection and passive gathering of identity information about the host: 

```txt
config system interface edit "port15" set vdom "root" set type physical set device-identification enable set snmp-index 17 next end 
```

2. Apply the interface to the firewall interface policy: 

```txt
config firewallinterface-policy edit1 setinterface"port15" setsrcaddr"all" setdstaddr"all" 
```

```txt
set service "ALL" next end 
```

3. Generate traffic from the client. 

4. Review the application control log for device detection on Ethernet protocol LLDP: 

```txt
# diagnose log filter category 4
# diagnose log display
1: date=2025-03-20 time=18:46:52 eventtime=1742521612517801102 tz=-0700" logid="1059028738"
type="utm" subtype="app-ctrl" eventtype="signature" level="warning" vd="root" ethertype=35020
srcmac="00:0c:29:c6:ae:bf" dstmac="e0:23:ff:83:2d:2d" appid=10008004 srcintf="port15"
srcintfrole="undefined" dstintf="port15" dstintfrole="undefined" policyid=1 poluuid="c5ed61a0-
0445-51f0-1e08-ea9d568326bd" policytype="interface-policy" action="pass" appcat="IoT"
app="LLDP.Device.Test" msg="IoT: LLDP.Device.Test" clouddevice="Vendor=HP, Product=ProCurve
Switich, Model=ProCurve Swtich 2600-8-PWR, Version=H.08.89" apprisk="low" 
```

The ethertype field has been added in the device detection log. The src_mac and dst_mac log fields have been added instead of the source and destination IP addresses. These three new fields are not included for regular application control logs. 

# Example 2: Ethernet protocol detection with custom IPS signatures on the interface policy

In this example, the IPS sensor is able to detect Ethernet protocols by matching signatures in the NIDS database or by using custom-defined signatures. 

# To apply Ethernet protocol detection with custom IPS signatures on the interface policy:

1. Create a new custom signature for LLDP protocol with source MAC address and destination MAC address defined: 

```shell
config ips custom
edit "LLDP-test"
set signature "F-SBID( --attack_id 6312; --name\\"LLDP-test-mac\"; --default_action
drop; --ethertype 0x88cc; --mac_src 00:0c:29:c6:ae:bf; --mac.dst e0:23:ff:83:2d:2d; -- severity high; --status disable; )"
next
end 
```

2. Create a new IPS sensor and allow the new custom signatures to pass: 

```txt
config ips sensor  
edit "l2-test"  
config entries  
edit 1  
set rule 6312  
set status enable  
set action pass  
next 
```

```txt
end next end 
```

The rule identifies the IPS signatures to add to the sensor. 

3. Enable the IPS sensor in a firewall interface policy and apply the new IPS sensor: 

```txt
config firewallinterface-policy edit1 setinterface"port15" setsrcaddr"all" setdstaddr"all" set service"ALL" setips-sensor-status enable setips-sensor "12-test" next end 
```

4. Generate traffic from the client. 

5. Review the IPS sensor log for the Ethernet protocol LLDP custom signature: 

```ini
# diagnose log filter category 4
# diagnose log display
1: date=2025-03-21 time=10:16:03 eventtime=1742577362746522425 tz=-0700" logid="0419016402"
type="utm" subtype="ips" eventtype="signature" level="warning" vd="root" ethertype=35020
srcmac="00:0c:29:c6:ae:bf" dstmac="e0:23:ff:83:2d:2d" srcintf="port15" srcintfrole="undefined"
dstintf="port15" dstintfrole="undefined" policyid=1 poluuid="8fcb4bf0-0675-51f0-fa7a-9fec94e8115c" policytype="interface-policy" action="dropped" attack="/\"LLDP-test\""
attackid=6312 profile="l2-test" incidentserialno=75497498 msg="custom:\"LLDP-test\""
crscore=30 craction=8192 crlevel="high" 
```

A new log ID has been created for the L2 detection logs. 

The ethertype field has been added in the device detection log. The src_mac and dst_mac log fields have been added instead of the source and destination IP addresses. These new fields are not included in a regular IPS sensor log. 

# Example 3: Ethernet protocol detection with custom IPS signatures on the sniffer policy

Ethernet protocol detection is supported in sniffer policies. In this example, the software switch with spanning is set for the sniffer detection. 

# To apply Ethernet protocol detection with custom IPS signatures on the sniffer policy:

1. Create a new software switch with the destination and source ports for spanning configured: 

```txt
config system switch-interface edit "test-sw" set vdom "root" 
```

```batch
set member "port2" "port15" set span enable set span-dest-port "port2" set span-source-port "port15" next end 
```

2. Enable one arm sniffer on the destination interface: 

```txt
config system interface edit "port2" set vdom "root" set ips-sniffer-mode enable set type physical set snmp-index 4 next   
end 
```

3. Create a new custom signature for LLDP protocol with source MAC address and destination MAC address defined: 

```shell
config ips custom
edit "LLDP-test"
set signature "F-SBID( --attack_id 6312; --name\\"LLDP-test-mac\"; --default_action
drop; --ethertype 0x88cc; --mac_src 00:0c:29:c6:ae:bf; --mac.dst 01:80:c2:00:00:0e; -- severity high; --status disable; )"
next
end 
```

4. Configure the IPS sensor: 

```txt
config ips sensor  
edit "g-sniffer-profile"  
set comment "Monitor IPS attacks."  
config entries  
edit 2  
set rule 29844  
set status enable  
set action block  
next  
edit 1  
set rule 6312  
set status enable  
set action pass  
next  
end  
next 
```

5. Apply the interface to the firewall sniffer policy: 

```txt
config firewall sniffer edit 1 set non-ip enable set interface "port2" set ips-sensor-status enable set ips-sensor "g-sniffer-profile" next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/48144017bee538429d4770b52aedf0fc6224d9a22b83e1dcd3beb1ec255d1625.jpg)


Confirm that non-IP address packet sniffing is also enabled. If it is not enabled, L2 traffic will not be detected. 

6. Generate Ethernet traffic and mirror it to the designated interface port. 

7. Review new log for sniffer policy Ethernet protocol detection: 

```txt
# diagnose log filter category 4
# diagnose log display
1: date=2025-04-14 time=17:28:21 eventtime=1744676901127125507 tz=-0700" logid="0419016402"
type="utm" subtype="ips" eventtype="signature" level="warning" vd="root" ethertype=35020
srcmac="00:0c:29:c6:ae:bf" dstmac="01:80:c2:00:00:0e" srcintf="port2" srcintfrole="undefined"
dstintf="port2" dstintfrole="undefined" policyid=1 poluuid="39650ea6-011e-51f0-c237-d19ed520eaf1" policytype="sniffer" action="detected" attack="LLDP-test-mac" attackid=6312
profile="g-sniffer-profile" incidentserialno=216006666 msg="custom: LLDP-test-mac" crscore=30
craction=8192 crlevel="high" 
```

The Ethernet protocol detection does not support traffic logging; only an IPS log will be generated if the sniffer policy is matched. 

# File filter

A file filter can be configured to control the flow of different types of files passing through FortiGate. This is done by setting up rules that specify which file types are allowed or blocked. The file filter can be applied directly to firewall policies and supports various traffic protocols in proxy or flow mode. The feature set setting (proxy or flow) in the file filter profile must match the inspection mode setting (proxy or flow) in the associated firewall policy. For example, a flow-based file filter profile must be used with a flow-based firewall policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/1fbb0f4e36df600c6306a9c32896d3a191b619653341760106ed62e20cdc4327.jpg)


Prior to FortiOS 6.4.1, file filter was embedded in the web filter, email filter, SSH inspection, and CIFS profiles. 

<table><tr><td>Protocol</td><td>Proxy mode</td><td>Flow mode</td></tr><tr><td>CIFS</td><td>Yes</td><td>Yes</td></tr><tr><td>FTP</td><td>Yes</td><td>Yes</td></tr><tr><td>HTTP</td><td>Yes</td><td>Yes</td></tr><tr><td>IMAP</td><td>Yes</td><td>Yes</td></tr><tr><td>MAPI</td><td>Yes</td><td>No</td></tr><tr><td>POP3</td><td>Yes</td><td>Yes</td></tr><tr><td>SMTP</td><td>Yes</td><td>Yes</td></tr><tr><td>SSH</td><td>Yes</td><td>No</td></tr></table>

File filtering is based only on the file type (file meta data) and not on file size or content. A DLP dictionary, sensor, and profile would need to be configured to block files based on size or content, such as SSN numbers, credit card numbers, or regular expressions (see Basic DLP settings on page 2431 for more information). 

The following options can be configured in a file filter profile: 

<table><tr><td>GUI option</td><td>CLI option</td><td>Description</td></tr><tr><td colspan="3">Basic profile settings</td></tr><tr><td>Name</td><td>name &lt;string&gt;</td><td>Enter a unique name for the profile.</td></tr><tr><td>Comments</td><td>comment &lt;var-string&gt;</td><td>Enter a comment (optional).</td></tr><tr><td>Scan archive contents</td><td>scan-archive-contents {enable | disable}</td><td>Enable to scan archive contents.</td></tr><tr><td>Feature set</td><td>feature-set {flow | proxy}</td><td>Select the feature set for the profile. The feature set mode must match the inspection mode used in the associated firewall policy.
• Flow-based
• Proxy-based
If the Feature set option is not visible in the GUI, enter the following in the CLI:
config system settings
set gui-proxy-inspection enable end</td></tr><tr><td>n/a</td><td>log {enable | disable}</td><td>Enable to use file filter logging. This setting is enabled by default.</td></tr><tr><td>n/a</td><td>extended-log {enable | disable}</td><td>Enable to use file filter extended logging. This setting is disabled by default.</td></tr><tr><td>n/a</td><td>replacemsg-group &lt;string&gt;</td><td>Set a replacement message group.</td></tr><tr><td colspan="3">File filter rule settings</td></tr><tr><td>Name</td><td>name &lt;string&gt;</td><td>Enter a unique name for the rule.</td></tr><tr><td>Comments</td><td>comment &lt;var-string&gt;</td><td>Enter a comment (optional).</td></tr><tr><td>Protocols</td><td>protocol {option1}, {option2}, ...</td><td>Set the protocols to apply to the rule. By default, all protocols are configured: CIFS, FTP, HTTP, IMAP, POP3, and SMTP in flow mode. Additionally, MAPI and SSH are configured by default in proxy mode.</td></tr><tr><td>Traffic</td><td>direction {incoming | outgoing | any}</td><td>Set the traffic direction: · Incoming/incoming: match files transmitted in the session's reply direction. · Outgoing/outgoing: match files transmitted in the session's originating direction. · Both/any: match files transmitted in the session's originating and reply directions.</td></tr><tr><td>Password-protected only</td><td>password-protected {yes | any}</td><td>Enable (yes) to match password-protected files. If the setting is not enabled, any file is matched.</td></tr><tr><td>File types</td><td>file-type &lt;name1&gt;, &lt;name2&gt;, ...</td><td>Select the file type. See Supported file types on page 2353 for the list of available options.</td></tr><tr><td>Action</td><td>action {log-only | block}</td><td>Set the action to take for a matched file: · Monitor/log-only: allow the content and write a log message. · Block/block: block the content and write a log message.</td></tr></table>

# Configuring a file filter profile

In this example, a flow-based file filter is created that has two rules. 

l Rule 1: applied to HTTP, FTP, SMTP, IMAP, POP3, and CIFS to monitor any matched .NET, 7-Zip, ActiveMime, ARJ, ASPack, AVI, Base64, Windows batch, BinHex, BMP, Bzip, and Bzip2 files transmitted in the session's originating and reply directions. 

l Rule 2: applied to HTTP, FTP, SMTP, IMAP, POP3, and CIFS to block any matched SIS, TAR. TIFF, torrent, UPX, UUE, WAV, WMA. ZAR archive, XZ, and ZIP files transmitted in the session's originating direction. 

# To configure a file filter in the GUI:

# 1. Configure the filter profile:

a. Go to Security Profiles $>$ File Filter and click Create New. 

b. Enter a name. 

c. Set the Feature set to Flow-based. 

d. In the Rules table, click Create New. 

e. Configure rule 1 as follows: 

<table><tr><td>Name</td><td>r1</td></tr><tr><td>Protocols</td><td>HTTP, FTP, SMTP, IMAP, POP3, CIFS</td></tr><tr><td>Traffic</td><td>Both</td></tr><tr><td>Password-protected only</td><td>Deselect</td></tr><tr><td>File types</td><td>.net, 7z, activemime, arj, aspack, avi, base64, bat, binhex, bmp, bzip, bzip2</td></tr><tr><td>Action</td><td>Monitor</td></tr></table>

f. Click OK to save the rule. 

g. In the Rules table, click Create New and configure rule 2 as follows: 

<table><tr><td>Name</td><td>r2</td></tr><tr><td>Protocols</td><td>HTTP, FTP, SMTP, IMAP, POP3, CIFS</td></tr><tr><td>Traffic</td><td>Outgoing</td></tr><tr><td>Password-protected only</td><td>Deselect</td></tr><tr><td>File types</td><td>sis, tar, tiff, torrent, upx, uue, wav, wma, xar, xz, zip</td></tr><tr><td>Action</td><td>Block</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/634ae6dcdc0166ca324a48b6b18128edcfeb2d21df1f4b086bf02ba7915ef086.jpg)


h. Click OK to save the rule. 

i. Click OK to save the filter profile. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/27c02fc1e6beb6429208c86bfebfd5205193c38a3d2e96e32c7db690a7ecc8d5.jpg)


2. Apply the filter to a policy: 

a. Go to Policy & Objects $>$ Firewall Policy and edit an existing policy or create a new one. 

b. In the Security Profiles section, enable File Filter. 

c. Select the filter from the dropdown box (test). 

d. Configure the other settings as needed. 

e. Click OK. 

# To configure a file filter in the CLI:

1. Configure the file filter profile: 

```txt
config file-filter profile
edit "test"
set comment "
set feature-set flow
set replacemsg-group "
set log enable
set scan-archive-contents enable
config rules
edit "r1"
set comment "
set protocol http ftp smtp imap pop3 cifs
set action log-only
set direction any
set password-protected any
set file-type ".net" "7z" "activemime" "arj" "aspack" "avi" "base64" "bat"
"binhex" "bmp" "bzip" "bzip2"
next
edit "r2"
set comment "
set protocol http ftp smtp imap pop3 cifs
set action block
set direction outgoing
set password-protected any
set file-type "sis" "tar" "tiff" "torrent" "upx" "uee" "wav" "wma" "xar" "xz"
"zip"
next
end
next
end 
```

2. Apply the filter to a policy: 

```tcl
config firewall policy  
edit 1  
set name "filefilter-policy"  
set srcintf "port10"  
set dstintf "port9"  
set srcaddr "all"  
set dstaddr "all"  
set srcaddr6 "all"  
set dstaddr6 "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set profile-protocol-options "protocol"  
set ssl-ssh-profile "protocols"  
set file-filter-profile "test"  
set auto-asic-offload disable 
```

```txt
set np-acceleration disable set nat enable next end 
```

# To view file filter logs in the GUI:

1. Go to Log & Report $>$ Security Events. 

2. Select the File Filter card. 

# To view file filter logs in the CLI:

```txt
# execute log filter category utm-file-filter
# execute log display 
```

# Log samples

```html
date=2020-04-21 time=17:04:02 logid="1900064000" type="utm" subtype="file-filter" eventtype="file-filter" level="warning" vd="root" eventtime=1587513843211612684 tz=-0700" policyid=1 sessionid=1751 srcip=10.1.100.22 srcport=57382 srcintf="port21" srcintfrole="undefined" dstip=172.16.200.44 dstport=445 dstintf="port23" dstintfrole="undefined" proto=6 service="CIFS" profile="filefilter" direction="incoming" action="blocked" username="sample\putty.exe" filesize=454656 filetype="exe" msg="File was blocked by file filter." 
```

```html
date=2020-04-21 time=17:03:54 logid="1900064000" type="utm" subtype="file-filter" eventtype="file-filter" level="warning" vd="root" eventtime=1587513834376811325 tz=-0700" policyid=1 sessionid=1742 srcip=10.1.100.22 srcport=36754 srcintf="port21" srcintfrole="undefined" dstip=172.16.200.44 dstport=22 dstintf="port23" dstintfrole="undefined" proto=6 service="SSH" subservice="SCP" profile="filefilter" direction="incoming" action="blocked" username="1" filename="test.pdf" filesize=571051 filetype="pdf" msg="File was blocked by file filter." 
```

```html
date=2020-04-21 time=17:00:30 logid="1900064000" type="utm" subtype="file-filter" eventtype="file-filter" level="warning" vd="root" eventtime=1587513630482716465 tz=-0700" policyid=1 sessionid=1684 srcip=10.1.100.22 srcport=58524 srcintf="port21" srcintfrole="undefined" dstip=172.16.200.44 dstport=143 dstintf="port23" dstintfrole="undefined" proto=6 service="IMAP" profile="filefilter" direction="incoming" action="blocked" from="pc4user1@qa.fortinet.com" to="pc4user2@qq.fortinet.com" recipient="pc4user2" subject="QA Test" title="1" filename="test.JPG" filesize=48079 filetype="jpeg" msg="File was blocked by file filter." 
```

```html
date=2020-04-21 time=16:59:58 logid="1900064000" type="utm" subtype="file-filter" eventtype="file-filter" level="warning" vd="root" eventtime=1587513598866551739 tz=-0700" policyid=1 sessionid=1674 srcip=10.1.100.22 srcport=39854 srcintf="port21" srcintfrole="undefined" dstip=172.16.200.44 dstport=110 dstintf="port23" dstintfrole="undefined" proto=6 service="POP3" profile="filefilter" direction="incoming" action="blocked" from="pc4user1@qa.fortinet.com" to="pc4user2@qq.fortinet.com" recipient="pc4user2" subject="QA Test"rschein="1" filename="test.JPG" filesize=48079 filetype="jpeg" msg="File was blocked by file filter." 
```

```html
date=2020-04-21 time=16:58:31 logid="1900064000" type="utm" subtype="file-filter" eventtype="file-filter" level="warning" vd="root" eventtime=1587513511516745955 tz=-0700" policyid=1 sessionid=1619 srcip=10.1.100.22 srcport=53144 srcintf="port21" srcintfrole="undefined" dstip=172.16.200.44 dstport=25 dstintf="port23" dstintfrole="undefined" proto=6 service="SMTP" profile="filefilter" direction="outgoing" action="blocked" from="pc4user1@qa.fortinet.com" to="pc4user2@qa.fortinet.com" sender="pc4user1@qa.fortinet.com" recipient="pc4user2@qa.fortinet.com" subject="QA Test"rschein="1" filename="test.PNG" filesize=65173 filetype="png" msg="File was blocked by file filter." 
```

```html
date=2020-04-21 time=16:58:14 logid="1900064000" type="utm" subtype="file-filter" eventtype="file-filter" level="warning" vd="root" eventtime=1587513494608988795 tz=-0700" policyid=1 sessionid=1605 srcip=10.1.100.22 srcport=43186 srcintf="port21" srcintfrole="undefined" dstip=172.16.200.44 dstport=21 dstintf="port23" dstintfrole="undefined" proto=6 service="FTP" profile="filefilter" direction="incoming" action="blocked" filename="index.html" filesize=21 filetype="html" msg="File was blocked by file filter." 
```


* This file type is only available in DLP profiles. 


# Supported file types

File filter allows the FortiGate to block files passing through based on file type based on the file's meta data only, and not on file size or file content. A DLP profile must be configured to block files based on size or content, such as SSN numbers, credit card numbers, or regexp. 

The following file types are supported in file filter and DLP profiles: 

<table><tr><td>Type</td><td>Description</td></tr><tr><td>.net</td><td>Match .NET files.</td></tr><tr><td>7z</td><td>Match 7-zip files.</td></tr><tr><td>activemime</td><td>Match activemime files.</td></tr><tr><td>arj</td><td>Match arj compressed files.</td></tr><tr><td>aspack</td><td>Match aspack files.</td></tr><tr><td>avi</td><td>Match avi files.</td></tr><tr><td>base64</td><td>Match base64 files.</td></tr><tr><td>bat</td><td>Match Windows batch files.</td></tr><tr><td>binhex</td><td>Match binhex files.</td></tr><tr><td>bmp</td><td>Match bmp files.</td></tr><tr><td>bzip</td><td>Match bzip files.</td></tr><tr><td>bzip2</td><td>Match bzip2 files.</td></tr><tr><td>ccpp</td><td>Match ccpp files.</td></tr><tr><td>cab</td><td>Match Windows cab files.</td></tr><tr><td>chm</td><td>Match Windows compiled HTML help files.</td></tr><tr><td>class</td><td>Match class files.</td></tr><tr><td>cod</td><td>Match cod files.</td></tr><tr><td>crx</td><td>Match Chrome extension files.</td></tr><tr><td>dll</td><td>Matchdll files.</td></tr><tr><td>dmg</td><td>Match Apple disk image files.</td></tr><tr><td>elf</td><td>Match elf files.</td></tr><tr><td>exe</td><td>Match Windows executable files.</td></tr><tr><td>flac</td><td>Match flac files.</td></tr><tr><td>fsg</td><td>Match fsg files.</td></tr><tr><td>genscript</td><td>Match generic script files.</td></tr><tr><td>gif</td><td>Match gif files.</td></tr><tr><td>gzip</td><td>Match gzip files.</td></tr><tr><td>hlp</td><td>Match Windows help files.</td></tr><tr><td>hta</td><td>Match hta files.</td></tr><tr><td>html</td><td>Match html files.</td></tr><tr><td>hwp</td><td>Match hwp files.</td></tr><tr><td>iso</td><td>Match ISO archive files.</td></tr><tr><td>jad</td><td>Match Jad files.</td></tr><tr><td>javascript</td><td>Match javascript files.</td></tr><tr><td>jnlp</td><td>Match jnlp files. Only supported in proxy inspection mode.</td></tr><tr><td>jpeg</td><td>MatchJPEG files.</td></tr><tr><td>lzh</td><td>Matchlzh compressed files.</td></tr><tr><td>lzip</td><td>Matchlzip files.</td></tr><tr><td>mach-o</td><td>Match Mach object files.</td></tr><tr><td>mime</td><td>Match mime files.</td></tr><tr><td>mov</td><td>Match mov files.</td></tr><tr><td>mp3</td><td>Match mp3 files.</td></tr><tr><td>mpeg</td><td>Matchmpeg files.</td></tr><tr><td>msi</td><td>Match Windows Installer msifiles.</td></tr><tr><td>msoffice</td><td>Match legacy MS-Office files.doc, ppt, and xIs.</td></tr><tr><td>msofficex</td><td>Match MS-Office XML files. docm, docx, pptm, pptx, xlsm, and xlsx.</td></tr><tr><td>pdf</td><td>Match Acrobat PDF files.</td></tr><tr><td>petite</td><td>Match petite files.</td></tr><tr><td>pfile</td><td>Match pfile files.</td></tr><tr><td>png</td><td>Match png files.</td></tr><tr><td>python</td><td>Match python files.</td></tr><tr><td>rar</td><td>Match rar archives.</td></tr><tr><td>registry</td><td>Match registry files.</td></tr><tr><td>rm</td><td>Match rm files.</td></tr><tr><td>rpm</td><td>Match rpm files.</td></tr><tr><td>shellscript</td><td>Match shell script files.</td></tr><tr><td>sis</td><td>Match sis files.</td></tr><tr><td>sylk</td><td>Match Microsoft symbolic link files.</td></tr><tr><td>tar</td><td>Match tar files.</td></tr><tr><td>tiff</td><td>Match tiff files.</td></tr><tr><td>torrent</td><td>Match torrent files.</td></tr><tr><td>unknown*</td><td>Match unknown files</td></tr><tr><td>upx</td><td>Match upx files.</td></tr><tr><td>uue</td><td>Match uue files.</td></tr><tr><td>wasm</td><td>Match WebAssembly files.</td></tr><tr><td>wav</td><td>Match wav files.</td></tr><tr><td>wma</td><td>Match wma files.</td></tr><tr><td>xar</td><td>Match xar archive files.</td></tr><tr><td>xz</td><td>Match xz files.</td></tr><tr><td>zip</td><td>Match zip files.</td></tr></table>

# Email filter

Email filters can be configured to perform spam detection and filtering. You can customize the default profile, or create your own and apply it to a firewall policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/9a9fa1225bcace6e0e031d5df5901fc38013603b3658445399d3de63491a4738.jpg)


Two kinds of filtering can be defined in a single profile, and they will act independent of one another. 

Filter options can be organized according to the source of the decision: 

l Local options: the FortiGate qualifies the email based on local conditions, such as block/allowlists, banned words, or DNS checks using FortiGuard Antispam. 

l FortiGuard-based options: the FortiGate qualifies the email based on the score or verdict returned from FortiGuard Antispam. 

l Third-party options: the FortiGate qualifies the email based on information from a third-party source (like an ORB list). 

Local and FortiGuard block/allowlists can be enabled and combined in a single profile. When combined, the local block/allowlist has a higher priority than the FortiGuard block list during a decision making process. For example, if a client IP address is blocklisted in the FortiGuard server, but you want to override this decision and allow the IP to pass through the filter, you can define the IP address or subnet in a local block/allowlist with the clear action. Because the information coming from the local list has a higher priority than the FortiGuard service, the email will be considered clean. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/390732e0901a5c61eea02d05af02ea7474f15fe2565f7f8e5a35ff63a3d717dd.jpg)


Some features of this functionality require a subscription to FortiGuard Antispam. 

# Protocol comparison between email filter inspection modes

The following table indicates which email filters are supported by their designated inspection modes. 

<table><tr><td></td><td>SMTP</td><td>POP3</td><td>IMAP</td><td>MAPI</td></tr><tr><td>Proxy</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes (1)</td></tr><tr><td>Flow</td><td>Yes</td><td>Yes</td><td>Yes</td><td>No</td></tr></table>

1. Not available on FortiGate models with 2 GB RAM or less. 

The following topics provide information about email filter profiles: 

l Configuring an email filter profile on page 2357 

l Local-based filters on page 2357 

l FortiGuard-based filters on page 2365 

l Third-party-based filters on page 2367 

l Filtering order on page 2368 

l Protocols and actions on page 2370 

l Configuring webmail filtering on page 2371 

l Spam email header on page 2372 

# Configuring an email filter profile

Email filters can be configured to perform spam detection and filtering. 

# To configure an email filter profile:

1. Go to Security Profiles $>$ Email filter and click Create New. 

2. Configure the following settings: 

<table><tr><td>Name</td><td>Enter a unique name for the profile.</td></tr><tr><td>Comments</td><td>Enter a comment (optional).</td></tr><tr><td>Enable spam detection and filtering</td><td>Enable/disable spam detection and filtering.</td></tr><tr><td>Spam Detection by Protocol</td><td>Configure settings for SMTP, POP3, IMAP, and MAPI protocols. See Protocols and actions on page 2370 and Filtering order on page 2368 for more information.</td></tr><tr><td>FortiGuard Spam Filtering</td><td>The FortiGate consults FortiGuard servers to help identify spammer IP address or emails, known phishing and spam URLs, known spam email checksums, and others. See FortiGuard-based filters on page 2365 for more information.</td></tr><tr><td>Local Spam Filtering</td><td>Enable and configure local spam filters. See Local-based filters on page 2357 for more information.</td></tr></table>

3. Click OK. 

# Local-based filters

There are six types of local spam filters: 

l HELO DNS lookup 

l Return email DNS check 

l Block/allow list 

l Banned words* 

l Trusted IP addresses 

l MIME header* 

* These filters can only be configured in the CLI. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/82d117f6384cd9fcf458a778238f12b9df6e550e126ba5bd43462f894c59ad50.jpg)


By default, HELO DNS and return email DNS checks are done before the block/allow list check. In some situations, such as when configuring a block/allow list to clear an email from performing further filtering, configure the following to give precedence to the block/allow list: 

```txt
config emailfilter profile  
edit <name>  
    config smtp  
    set local-override enable  
    next  
end  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/325db9f41ddfaf1def689314dfc31bad2c8bb38317097b8599ec091e89c4b529.jpg)


HELO DNS lookup and return email DNS checking are not supported while in flowbased inspection mode. See Inspection mode feature comparison on page 2038. 

# HELO DNS lookup

Whenever a client opens an SMTP session with a server, the client sends a HELO command with the client domain name. The FortiGate takes the domain name specified by the client in the HELO and performs a DNS lookup to determine if the domain exists. If the lookup fails, the FortiGate determines that any emails delivered during the SMTP session are spam. The HELO DNS lookup is only available for SMTP traffic. 

# Return email DNS check

The FortiGate performs a DNS lookup on the return field. If no such record exists, the email is treated as spam. When return email DNS checking is enabled, the FortiGate takes the domain in the reply-to email address and reply-to domain, and checks the DNS servers to see if there is an A or MX record for the domain. If the domain does not exist, the FortiGate treats the email as spam. 

# Block/allow list

Block/allow lists can be made from emails or IP subnets to forbid or allow them to send or receive emails. The following table summarizes the configurable options in a block/allow list. 

<table><tr><td>Type</td><td>Description</td><td>Pattern</td><td>Action</td></tr><tr><td>IP/Netmask and 
IPv6/Netmask</td><td>The FortiGate compares the IP address of the client delivering the email to the addresses in the IP address block/allow list specified in the email filter profile.</td><td>The filter is an IP address with a subnet mask.</td><td>Mark as Reject: 
the email is dropped 
before reaching its destination.</td></tr><tr><td></td><td>If a match is found, the FortiGate takes the action configured for the matching block/allow list entry against all delivered email. By default the hdrip setting under config smtp is disabled. If enabled, the FortiGate checks all the IP addresses in the header of SMTP email against the specified IP address block/allow list.</td><td></td><td>• Mark as Spam: the email is allowed through, but it will be tagged with an indicator marking the email as spam. • Mark as Clear: the email is allowed to go through to its destination on the assumption that it is not spam.</td></tr><tr><td>Recipient Address</td><td>The FortiGate compares the sender email address to the contents of the RCPT TO envelope header and To: mail header to the specified pattern. If a match is found, the FortiGate takes the action configured for the matching block/allow list entry.</td><td rowspan="3">•Wildcard: the filter is an email address with a wildcard symbol in place of the variable characters (such as *.example.com or fred@*.com). 
•Regular Expression: the filter is a regular expression. For example, ^[a-z0-9-]+.(1.[a-z0-9-]+)*@ (example|xmple/examp). (com/org/net) can be used to filter based on a number of email domain name combinations.</td><td rowspan="3">• Mark as Spam: the email is allowed through, but it will be tagged with an indicator marking the email as spam. 
• Mark as Clear: the email is allowed to go through to its destination on the assumption that it is not spam.</td></tr><tr><td>Sender Address</td><td>The FortiGate compares the sender email address to the contents of the MAIL FROM envelope header, From: mail header, and Sender: mail header to the specified pattern. If a match is found, the FortiGate takes the action configured for the matching block/allow list entry.</td></tr><tr><td>Subject</td><td>The FortiGate compares the sender email address to the contents of the Subject: mail header to the specified pattern. If a match is found, the FortiGate takes the action configured for the matching block/allow list entry.</td></tr></table>

# Banned words

When banned word checking is enabled, the FortiGate examines emails for words that appear in the banned word list specified in the email filter profile. 

The banned word pattern can be either wildcard or Perl regular expression, which could include part of a word, a whole word, a phrase, multiple words, or multiple phrases. 

Each time the banned word filter detects a pattern in an email, it adds the pattern score to the sum of scores for the message. The score is set when creating a new pattern to block content (set score). Higher scores indicate more offensive content. If the total score of the discovered banned words in the email exceeds the threshold value set in the email filter profile, then the FortiGate treats the email as spam. The score for each pattern is counted only once, even if that pattern appears many times in the email. The default score for banned word patterns is 10, and the default threshold in the email filter is 10. This means that by default, an email message is blocked by a single match. 

For example, if the FortiGate scans an email containing only this sentence: “The score for each word or phrase is counted only once, even if that word or phrase appears many times in the email message.” and the banned word list contains the following patterns: 

<table><tr><td>Banned word pattern</td><td>Pattern type</td><td>Assigned score</td><td>Score added to sum for entire page</td><td>Comments</td></tr><tr><td>word</td><td>Wildcard</td><td>20</td><td>20</td><td>The pattern appears twice, but it is counted once.</td></tr><tr><td>word phrase</td><td>Wildcard</td><td>20</td><td>0</td><td>Both words appear in the email, but they do not appear together as specified in the pattern. There are no matches.</td></tr><tr><td>word*phrase</td><td>Wildcard</td><td>20</td><td>20</td><td>A match occurs as long as “word” appears before “phrase” regardless of what is in between them. The pattern appears twice, but it is counted once.</td></tr><tr><td>mail*age</td><td>Wildcard</td><td>20</td><td>20</td><td>This pattern is a match because “email message” appears in the email.</td></tr></table>

The email would be treated as spam if the banned word threshold is set to 60 or less. 

# To apply a banned word filter to an email filter profile:

1. Configure the banned words list: 

```txt
config emailfilter bword edit 1 set name "banned" config entries edit 23 
```

set pattern-type{wildcard|regexp} set pattern <string> set score $<  1$ -99999> next end next end 

2. Configure the email filter profile: 

```txt
config emailfilter profile
edit "myBannedWordsProfile"
set spam-filtering enable
set options bannedword
set spam-bword-threshold <0 - 2147483647>
set spam-bword-table 23
next
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/a681051dbcdb525109897b3a1b1f774227efd568065b91e21d958ce63c032f6e.jpg)


Once a banned word list is configured in the CLI and applied to an email filter profile, some settings can be edited in the GUI for that particular email filter profile. A banned word profile can be selected, and its Threshold (spam-bword-threshold) can be edited. 

# Trusted IP addresses

When the FortiGate creates a list of trusted IP addresses, any incoming email traffic from these IP address is exempt from having IP-based checks, such as DNSBL, RBL, FortiGuard Antispam service, or locallydefined IP block lists. 

If the FortiGate sits behind a company’s mail transfer units, it may be unnecessary to check email IP addresses because they are internal and trusted. In this case, only external IP addresses would be checked. In some cases, external IP addresses may be added to the list if they are known to not be spam sources. 

# To configure a trusted IP address list:

1. Define the IP address list: 

```txt
config emailfilter iptrust  
edit 1  
set name "trustedIP"  
config entries  
edit 33  
set addr-type {ipv4 | ipv6}  
set ipv4-subnet <IPv4_classnet>  
set ipv6-subnet <IPv6_network>  
next  
end  
next  
end 
```

2. Add the list to the email filter profile: 

```ruby
config emailfilter profile edit "email_filter_profile" set spam-iptrust-table 1 next end 
```

# MIME header

This feature filters by the MIME header. 

# To configure a MIME header check:

1. Define the header content: 

```tcl
config emailfilter mheader  
edit 100  
set name "mheader"  
config entries  
edit 1  
set fieldname <string>  
set fieldbody <string>  
set pattern-type {wildcard | regexp}  
set action {spam | clear}  
next  
end  
next 
```

2. Add the header to the email filter profile: 

```txt
config emailfilter profile  
edit "email_filter_profile"  
set options spamhdrcheck  
set spam-mheader-table 100  
next  
end 
```

# Configuring a local-based email filter

# To configure a local-based email filter in the GUI:

1. Configure the email filter profile: 

a. Go to Security Profiles $>$ Email Filter and click Create New, or edit an existing profile. 

b. Select a Feature set (Proxy-based is used in this example) and enable Enable spam detection and filtering. 

c. In the Local Spam Filtering section, enable the desired filters (HELO DNS Lookup, Return Email DNS Check, Block/Allow List). 

d. In the Block/Allow List table, click Create New. The Create Anti-Spam Block/Allow List Entry pane opens. 

e. Set the Type to IP/Netmask and enter an IP/Netmask. 

f. Select an Action. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/ac83fa0376b0ac282d72e891f94ec86d855bd667c5f91ecf5aefe0689e119407.jpg)


g. Click OK to save the block/allow list. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/c5f5540b35958dee44a32cade29fab087862ad683c25bd881a889c315abf7d09.jpg)


h. Click OK save the email filter profile. 

2. Configure the firewall policy: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New, or edit an existing policy. 

b. Set the inspection-mode to Proxy-based. 

c. Enable the Email Filter option and select the previously created profile. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/1524589f4d887c9ccaf5ded8a841670a7d48ff2a37aff56a7184af7a95261f0c.jpg)


d. Set SSL Inspection to a profile that has deep SSL inspection enabled. 

Deep inspection is required to filter SMTP, POP3, IMAP, or any SSL/TLS encapsulated protocol. 

e. Configure the other settings as needed. 

f. Click OK. 

# To configure a local-based email filter in the CLI:

1. Configure a block/allow list: 

```tcl
config emailfilter block-allow-list  
edit 1  
set name "myBAL"  
config entries  
edit 1  
set status enable  
set type ip  
set action spam  
set addr-type ipv4  
set ip4-subnet 10.1.100.0 255.255.255.0  
next  
end  
next 
```

2. Configure an email filter profile: 

```txt
config emailfilter profile
edit "myLocalEmailFilter"
set spam-filtering enable
set options spambal spamhelodns spamraddrdns
config smtp
set action tag
end 
```

```txt
set spam-bal-table 1 next end 
```

3. Use the profile in a firewall policy: 

```txt
config firewall policy edit1 setinspection-mode proxy setssl-ssh-profile"deep-inspection" set emailfilter-profile"MyLocalEmailFilter" next end 
```

# FortiGuard-based filters

The FortiGate consults FortiGuard servers to help identify spammer IP address or emails, known phishing URLs, known spam URLs, known spam email checksums, and others. For more information, refer to the FortiGuard website. 

There are five FortiGuard spam filtering options: 

l IP address check 

l URL check 

l Detect phishing URLs in email (requires URL check to be enabled) 

l Email checksum check 

l Spam submission 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/e9e851106dc0a4d8f6e8b1ae3f39dd2626ba8dd35cc76ce56ee996d40fa041ec.jpg)


FortiGuard-based filters are not supported while in flow-based inspection mode. See Inspection mode feature comparison on page 2038. 

# IP address check

The FortiGate queries the FortiGuard Antispam service to determine if the IP address of the client delivering the email is in the block list. If there is a match, the FortiGate treats delivered emails as spam. 

The Spam-Spamming.Server category under the Internet Service Database (ISDB) also provides antispam protection, comprising the most recent and active spam IPs based on FortiGuard telemetry. Users may apply this ISDB address group in a firewall policy and specify the mail service to block. However, this category of the ISDB is only a subset of the IPs in the antispam service. For the most comprehensive spam IP reputation protection, use the IP address check feature. 

# URL check

The FortiGate submits all URLs that appear in the email body to the FortiGuard service for checking. If a URL exists in the FortiGuard URL block list, the FortiGate treats the email as spam. 

# Detect phishing URLs in email

The FortiGate submits all URL hyperlinks that appear in the email body to the FortiGuard service for checking. If a URL exists in the FortiGuard URL phishing list, the FortiGate removes the hyperlink from the message. The URL remains in place, but it is no longer a clickable hyperlink. 

# Email checksum check

The FortiGate submits a checksum of each email to the FortiGuard service for checking. If a checksum exists in the FortiGuard checksum block list, the FortiGate treats the email as spam. 

# Spam submission

Spam submission is a way to inform the FortiGuard Antispam service of non-spam messages incorrectly marked as spam. When enabled, the FortiGate adds a link to the end of every email marked as spam. Click the link to notify the FortiGuard Antispam service if an email is marked incorrectly. 

# Configuring FortiGuard filters

# To configure FortiGuard filters in the GUI:

1. Go to Security Profiles $>$ Email Filter and click Create New. 

2. Enable Enable spam detection and filtering. 

3. In the FortiGuard Spam Filtering section, enable the following as needed: 

l IP Address Check 

l URL Check 

l Detect Phishing URLs in Email 

l Email Checksum Check 

l Spam Submission 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/1c5045a00ea6f62d5027ea0f35015f6cdc7c5f7e56b2ce68834b0e810c4304e4.jpg)


# 4. Click OK.

# To configure FortiGuard filters in the CLI:

```txt
config emailfilter profile edit <name> set spam-filtering enable set options spamfsip spamfsurl spamfsphish spamfschksum spamfssubmit next end 
```

<table><tr><td>Option</td><td>Description</td></tr><tr><td>spamfsip</td><td>Check email IP addresses</td></tr><tr><td>spamfsurl</td><td>Check email content URLs</td></tr><tr><td>spamfsphish</td><td>Check email content phishing URLs</td></tr><tr><td>spamfschksum</td><td>Check email checksums</td></tr><tr><td>spamfssubmit</td><td>Add FortiGuard Antispam spam submission text</td></tr></table>

# Third-party-based filters

In addition to local and FortiGuard filters, FortiOS can leverage third-party sources, which are known as DNS-based blackhole lists (DNSBL) or Open Relay Behavior-modification Systems (ORBS). These are maintained lists of IP addresses that have been identified as associated with spamming. 

The following example demonstrates how to configure a DNSBL. The config emailfilter dnsbl command is used to configure either DNSBL or ORBS. 

# To configure a DNSBL:

1. Define the server to get the DNSBL list from: 

```tcl
config emailfilter dnsbl  
edit 100  
set name "dnsbl"  
config entries  
edit 1  
set status enable  
set server <IP address or server name>  
set action {reject | spam}  
next  
end  
next 
```

2. Add the DNSBL list to an email filter profile: 

```txt
config emailfilter profile  
edit "email_filter_profile"  
set options spamrbl  
set spam-rbl-table 100  
next  
end 
```

# Filtering order

The FortiGate checks for spam using various filtering techniques. The filtering order used by the FortiGate depends on which mail protocol is used. 

Filters requiring a query to a server and a reply (FortiGuard Antispam service and DNSBL/ORDBL) are run simultaneously. To avoid delays, queries are sent while other filters are running. The first reply to trigger a spam action takes effect as soon as the reply is received. 

Each spam filter passes the email to the next if no matches or problems are found. If the action in the filter is Mark as Spam, the FortiGate tags the email as spam according to the settings in the email filter profile. If the action in the filter is Mark as Reject, the email session is dropped. If the action in the filter is Mark as Clear, the email is exempt from any remaining filters. For SMTP and SMTPS, if the action is Discard, the email is discarded or dropped. 

# SMTP and SMTPS spam filtering order

The FortiGate scans SMTP and SMTPS email for spam in a specific order, which depends on whether or not the local override feature is enabled. This feature is disabled by default, but enabling it gives priority to local spam filters. 

You can enable local override (set local-override) in an email filter profile to override SMTP or SMTPS remote checks, which includes checks for IP RBL, IP FortiGuard AntiSpam, and HELO DNS with the locally defined antispam block and/or allow lists. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/a2a316b6d1a1cd9655e73b731cc9cc25048fa5a7177fd0f9c1a6d21f2963d908.jpg)


SMTPS spam filtering is available on FortiGates that support SSL content scanning and inspection. 

# To configure local override of an antispam filter:

```tcl
config emailfilter profile  
edit <name>  
    set spam-filtering enable  
    set options spambal spamfsip spamfsurl spamhelodns spamfsphish  
    config smtp  
        set local-override {enable | disable}  
    end  
    set spam-bal-table 1  
    next  
end 
```

# Local override disabled

1. HELO DNS lookup, last hop IP check against ORDBL 

2. Return email DNS check, FortiGuard email checksum check, FortiGuard URL check, FortiGuard IP address check, phishing URLs detection 

3. Last hop IP checks local block/allow list 

4. Envelope address checks local block/allow list 

5. Headers IPs local block/allow list 

6. Headers email address local block/allow list, MIME header checks based on local list of patterns (mheader) 

7. Banned words (subject first, then body) based on local block/allow list (bword) 

# Local override enabled

1. Last hop IP checks local block/allow list 

2. Envelope address checks local block/allow list 

3. Headers IPs local block/allow list, MIME header checks based on local list of patterns (mheader) 

4. Headers email address local block/allow list 

5. Banned words (subject first, then body) based on local list of patterns (bword) 

6. HELO DNS lookup, last hop IP check against ORDBL 

7. Return email DNS check, FortiGuard email checksum check, FortiGuard URL check, FortiGuard IP address check, phishing URLs detection 

# IMAP, IMAPS, POP3, and POP3S spam filtering order

The FortiGate scans IMAP, IMAPS, POP3, and POP3S email for spam in the following order: 

1. MIME headers check, email address block/allow list check 

2. Banned word check on email subject 

3. IP block/allow list check 

4. Banned word check on email body 

5. Return email DNS check, FortiGuard email checksum check, FortiGuard URL check, DNSBL and ORDBL checks 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/d653dd9b931513f6d7c7087d3c57ce15792af776d4b304f074bea707e81a9c83.jpg)


IMAPS and POP3S spam filtering are available on FortiGates that support SSL content scanning and inspection. 

# Protocols and actions

In an email filter profile, there are options to configure settings for SMTP, POP3, IMAP, and MAPI protocols. For each protocol, you can set an action to either discard (block), tag, or pass the log for that protocol. The action options vary per protocol. For the tag action, the spam email can be tagged with configured text in the subject or header. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/3cf63ec126554da6217feb5144fbe6f4ef99cce687da9c20a902404765420c1e.jpg)


Some IMAP clients, such as Outlook Express and Mozilla Thunderbird, do not update the message subject when it is different from the IMAP envelope and the body. As a result, subjects are not tagged in the email list, but they are still tagged in the preview pane. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/f70e330eee280ba61d98f7e30333d3f6880974e8e742b171bbfdcdae532160b1.jpg)


MAPI is only configurable in the CLI and with the proxy feature set. 

# To configure protocols in an email filer:

```tcl
config emailfilter profile
edit <name>
set feature-set {flow | proxy}
set spam-filtering enable
set options {bannedword spambal spamfsip spamfsssubmit spamfschksum spamfsurl spamhelodns
spamraddrdns spamrbl spamhdrcheck spamfsphish}
config smtp
set log-all {enable | disable}
set action {pass | tag | discard}
set tag-type {subject | header | spaminfo}
set tag msg <string>
set hdrip {enable | disable}
set local-override {enable | disable}
end
config imap
set log-all {enable | disable}
set action {pass | tag}
set tag-type {subject | header | spaminfo}
set tag msg <string>
end
config pop3
set log-all {enable | disable}
set action {pass | tag}
set tag-type {subject | header | spaminfo} 
```

```txt
set tag msg <string> end config mapi set log-all {enable | disable} set action {pass | discard} end next end   
options ... The following options are available: - bannedword: content block. spambal: block/allow list. spamfsip: email IP address FortiGuard antispam block list check. spamfsssubmit: add FortiGuard antispam spam submission text. spamfschksum: email checksum FortiGuard antispam check. spamfsurl: email content URL FortiGuard antispam check. spamhelodns: email HELO/EHLO domain DNS check. spamraddrdns: email return address DNS check. spamrbl: email DNSBL and ORBL check. spamhdrcheck: email MIME header check. spamfsphish: email content phishing URL FortiGuard antispam check.   
tag-type {subject | header | spaminfo} Set the tag type: - subject: PREND text to the spam email subject. - header: append a user-defined MIME header to the spam email. - spaminfo: append spam information to the spam email header.   
tag msg <string> Subject text or header added to the spam email.   
hdrip {enable | disable} Enable/disable SMTP email header IP checks for spamfsip, spamrbl, and spambal filters.   
local-override {enable | disable} Enable/disable local filter to override SMTP remote check result. 
```

For more information, see config emailfilter profile in the FortiOS CLI Reference. 

# Configuring webmail filtering

You can configure an email filter to detect and log emails sent by Gmail and Hotmail. These interfaces do not use standard email protocols (SMTP, POP3, or IMAP) and use HTTPS instead. However, you can still configure the email filter to detect emails that pass through the FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/f9366e9587faba68fe1cfb41fc5ca0d8c4504f3bf0fcdb57a03bc83e1517afa6.jpg)


The FortiGate only detects and logs the emails, it does not discard or tag them. 

# To configure webmail filtering:

```txt
config emailfilter profile  
edit <name>  
set spam-filtering enable  
config msn-hotmail  
set log-all enable  
end  
config gmail  
set log-all enable  
end  
next 
```

# Spam email header

The following headers may be added to the x-spaminfo field of email headers: 

<table><tr><td>Header</td><td>Description</td></tr><tr><td>ipbal, path block/allow ip &lt;IP address&gt;</td><td>IP address is contained in the local block/allow list</td></tr><tr><td>dnsbl, path block/allow ip &lt;IP address&gt;</td><td>Email is contained in configured third-party DNS-based blackhole lists (DNSBL), or Open Relay Behavior-modification Systems (ORBS).</td></tr><tr><td>FortiGuard-AntiSpam ip, path block/allow ip &lt;IP address&gt;</td><td>IP address is contained in the FortiGuard antispam block/allow list.</td></tr><tr><td>FortiGuard-AntiSpam ase,</td><td>FortiGuard antispam match (may match using: email checksum, URL check, phishing URL, and others).</td></tr><tr><td>email-address, no.&lt;INT&gt; pattern matched</td><td>Email address is contained in the local block/allow list.</td></tr><tr><td>mime-header, no.&lt;INT&gt; pattern matched</td><td>MIME header contains a match for a configured pattern.</td></tr><tr><td>bannedword, &lt;listid-hexnum hexnum ... hexnum&gt; bannedword, &lt;hexnum hexnum ... hexnum&gt;</td><td>Email contains one or more words listed in the local banned word list.</td></tr><tr><td>helo-dns</td><td>Whenever a client opens an SMTP session with a server, the client sends an HELLO command with the client domain name. The FortiGate takes the domain name specified by the client in the HELLO and performs a DNS lookup to determine if the domain exists. If the lookup fails, the FortiGate determines that any emails delivered during the SMTP session are spam.</td></tr><tr><td>return-email, domain &lt;domain name&gt; has neither MX nor A record</td><td>FortiGate performs a DNS lookup on the return field. If no such record exists, the email is treated as spam.</td></tr><tr><td>return-email, domain name &lt;domain name&gt; has invalid syntax</td><td>Invalid return email domain name.</td></tr><tr><td>return-email, DNS request error for domain &lt;domain name&gt;</td><td>Error when resolving domain name.</td></tr></table>

# VoIP solutions

You can configure VoIP profiles to allow SIP and SCCP traffic and to protect your network from SIP- and SCCP-based attacks. 

FortiOS includes two preloaded VoIP profiles: 

l default 

l strict 

You can customize these profiles, or you can create your own and add them to firewall policies that allow VoIP. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/990cd925238643ab877b9397631215a7f33e3fbe66d8563bb931964f5736ef79.jpg)


VoIP profiles cannot be used in NGFW policy-based mode. See NGFW policy on page 1712 for more information. 

The following topics provide information about VoIP profiles: 

l General use cases on page 2373 

l NAT46 and NAT64 for SIP ALG on page 2377 

l SIP message inspection and filtering on page 2385 

l SIP ALG and SIP session helper on page 2391 

l SIP pinholes on page 2398 

l SIP over TLS on page 2401 

l Voice VLAN auto-assignment on page 2402 

l Scanning MSRP traffic on page 2404 

# General use cases

There are three scenarios in which the FortiOS session initiation protocol (SIP) solution is usually deployed: 

1. The SIP server is in a private network that is protected from the internet by a FortiGate. 

2. The SIP clients are in a private network that is protected from the internet by a FortiGate. 

3. The SIP server is in a private network, such as a corporation's internal network or an ISP’s network, that is protected from the internet by a FortiGate. The SIP clients are in a remote private network, such as a SOHO network, and behind a NAT device that is not aware of SIP applications. 

The following VIP, NAT, and HNT examples show configurations for these common scenarios. 

# VIP

A FortiGate with SIP Application Layer Gateway (ALG) or SIP session helper protects the SIP server from the internet, while SIP phones from the internet need to register to the SIP server and establish calls through it. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/1294dd578663b194ff9a21ddc07ebe171b2088a256323154df1c09fc1c5a8d94.jpg)


A VIP needs to be configured for the SIP server, and the VIP must be applied in a firewall policy for the phones to send REGISTER messages through the FortiGate from port1 to port2. 

Only one firewall policy needs to be configured for all SIP phones on both the internet and private network to register to the SIP server through port1 and set up SIP calls. This example assumes either SIP ALG or SIP session helper is enabled. 

# To configure the VIP for the SIP server:

```ruby
config firewallvip edit"VIP_for_SIP Serversetextip172.20.120.50 setextinf"port1" setmappedip"10.11.101.50" next   
end 
```

# To configure the firewall policy:

```txt
config firewall policy  
edit 1  
set srcintf "port1"  
set dstintf "port2"  
set srcaddr "all"  
set dstaddr "VIP_for_SIP Servers"  
set action accept  
set schedule "always"  
set service "SIP"  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/3fba698cebb012401b60992619c488f968e1da1881dc474ec5ef63607dc1589b.jpg)


Setting service to SIP and not all in the firewall policy can improve protection by restricting the data traffic passing through the FortiGate to the SIP call traffic only. 

# NAT

A FortiGate with SIP ALG or SIP session helper protects the SIP phones and the internal network from the internet, while SIP phones in the internal network need to register to the SIP server installed on the internet and establish calls through it. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/12ff4fac52800695882ddf64478ebd18a1f5cd6e2e3ea3f09d47fe9d21ae2b7a.jpg)


One firewall policy needs to be configured with NAT enabled for SIP phones to send REGISTER messages through the FortiGate from port2 to port1. This example assumes either SIP ALG or SIP session helper is enabled. 

# To configure the firewall policy:

```txt
config firewall policy  
edit 1  
set srcintf "port2"  
set dstintf "port1"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "SIP"  
set nat enable  
next  
end 
```

# HNT

A FortiGate with SIP ALG protects the SIP server from the internet, while SIP phones are in remote private networks behind NAT devices that are not aware of the SIP application. 

In this example, the SIP server is located in an ISP's service cloud that is protected by the FortiGate SIP ALG, and the SIP phones are installed in the home networks of the ISP's customers. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/6f8d739d7a9202bd8ab4b0f938088473edb17a89e9f7c1618fab6e86d183b548.jpg)


The SIP messages traversing the remote NAT devices might have their IP addresses translated by the NAT device at the network layer, but untranslated at the SIP application layer because those NAT devices are not aware of the SIP applications. This causes problems in a SIP session initiated process. Special configurations for the hosted NAT traversal (HNT) are required to resolve this issue. 

# To configure the FortiGate with HNT support for SIP phones A and B to set up calls with each other:

1. Identify port1 as the external interface: 

```txt
config system interface edit "port1" set external enable next end 
```

2. Configure the VIP for the SIP server: 

```txt
config firewallvip edit"VIP_for_SIP Servers" setextip10.21.101.10 setextinf "port1" setmappedip"10.30.120.20" next   
end 
```

3. Configure a VoIP profile with HNT enabled: 

```txt
config voip profile edit "hnt" config sip set hosted-nat-traversal enable set hnt-restrict-source-ip enable 
```

```txt
end next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/aa03fa38d33e614b3d693fc158671692a3afb97300379157738b6ea7c4b046e8.jpg)


hosted-nat-traversal must be enabled. hnt-restrict-source-ip does not have to be enabled, but can be enabled to restrict the RTP packets’ source IP to be the same as the SIP packets’ source IP. 

4. Apply the VoIP profile and VIP in a firewall policy for phone A and B to register and set up SIP calls through the FortiGate and SIP server: 

```txt
config firewall policy  
edit 1  
set srcintf "port1"  
set dstintf "port2"  
set srcaddr "all"  
set dstaddr "VIP_for_SIP Servers"  
set action accept  
set schedule "always"  
set service "SIP"  
set utm-status enable  
set voip-profile "hnt"  
set nat enable  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/550aae98ed9b68f13f2d9cb2135ab6864e2547ca6b84c3638497af3bc41c01a5.jpg)


nat must be enabled in the firewall policy. 

# NAT46 and NAT64 for SIP ALG

NAT46 and NAT64 are supported for SIP ALG. A mix of IPv4 and IPv6 networks can use SIP ALG, allowing for proper call handling. 

# NAT46 example

In this example, SIP phones on the internal network use IPv4, and the SIP server on an external network uses IPv6. NAT46 is used with SIP ALG to allow for seamless communication. A VoIP profile, sip, has already been created. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/1d44282ae43864379a5cdb175fff607481f052c23f7dd7c9f6fff07561877c0f.jpg)


# To configure the FortiGate:

1. Configure a firewall VIP with NAT46 enabled: 

```txt
config firewallvipedit"vip46_server_asterisk"setextip10.1.100.100set nat44 disablesetnat46 enablesetextinf"port1"set ipv6-mappedip2000:172:16:200::44nextend 
```

2. Configure an IPv6 pool: 

```ruby
config firewall1ppool6 edit"client_server_nat46" set startup 2000:172:16:200::200 set endip 2000:172:16:200::207 set nat46 enable next   
end 
```

3. Configure a firewall policy: 

```tcl
config firewall policy  
edit 1  
set name "policy46-1"  
set srcintf "port1"  
set dstintf "port9"  
set action accept  
set nat46 enable  
set srcaddr "all"  
set dstaddr "vip46_server_asterisk"  
set srcaddr6 "all"  
set dstaddr6 "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set inspection-mode proxy  
set voip-profile "sip"  
set logtraffic all  
set auto-asic-offload disable 
```

```txt
set ippool enable setPOOLname6"client_server nat46" next end 
```

To check the SIP calls and session lists when the phones are registering to the SIP server: 

1. View the SIP proxy SIP calls: 

```txt
# diagnose sys sip-proxy calls  
sip calls  
vdom 3 (vdom1) vrf 0 call 7f64bf044b00  
call-id: 1513782757  
txn 7f64bf048f00 (REGISTER)  
cseq 2 dir 0 state 5 status 200 expiry 868 HA 0  
i_session: 7f64bf045e00 r_session: 7f64bf045e00  
register: present  
from: sip:2002@10.1.100.100  
to: sip:2002@10.1.100.100  
src: 10.1.100.22:5060  
dst: [2000:172:16:200::44]:5060  
vdom 3 (vdom1) vrf 0 call 7f64bf076700  
call-id: 1490871789  
txn 7f64bf047a00 (REGISTER)  
cseq 2 dir 0 state 5 status 200 expiry 861 HA 0  
i_session: 7f64bf045000 r_session: 7f64bf045000  
register: present  
from: sip:2001@10.1.100.100  
to: sip:2001@10.1.100.100  
src: 10.1.100.11:5060  
dst: [2000:172:16:200::44]:5060 
```

2. View the IPv4 session list: 

```julia
# diagnose sys session list  
orgin->sink: org pre->post, reply pre->post dev=9->52/52->9 gwy=10.1.100.100/10.1.100.11  
hook=pre dir=org act=noop 10.1.100.11:5060->10.1.100.100:5060(0.0.0.0:0)  
hook=post dir=reply act=noop 10.1.100.100:5060->10.1.100.11:5060(0.0.0.0:0)  
peer=2000:172:16:200::203:65476->2000:172:16:200::44:5060 naf=1  
hook=pre dir=org act=noop 2000:172:16:200::203:65476->2000:172:16:200::44:5060(::::0)  
hook=post dir=reply act=noop 2000:172:16:200::44:5060->2000:172:16:200::203:65476(::::0)  
orgin->sink: org pre->post, reply pre->post dev=9->52/52->9 gwy=10.1.100.100/10.1.100.22  
hook=pre dir=org act=noop 10.1.100.22:5060->10.1.100.100:5060(0.0.0.0:0)  
hook=post dir=reply act=noop 10.1.100.100:5060->10.1.100.22:5060(0.0.0.0:0)  
peer=2000:172:16:200::203:65476->2000:172:16:200::44:5060 naf=1  
hook=pre dir=org act=noop 2000:172:16:200::44:5060->2000:172:16:200::44:5060(::::O)  
hook=post dir=reply act=noop 2000:172:16:200::44:506O->2OOO:172:16:2Ooo::2Ooo:65476(:::O) 
```

3. View the IPv4 expectation session list: 

```txt
# diagnose sys session list expectation  
orgin->sink: org pre->post, reply pre->post dev=9->0/52->0 gwy=0.0.0.0/0.0.0.0  
hook=pre dir=org act=noop 10.1.100.100:0->10.1.100.11:5060(0.0.0.0:0)  
hook=pre dir=org act=noop 0.0.0.0:0->0.0.0.0:0(0.0.0.0:0)  
peer=:::0->:::0 naf=2  
orgin->sink: org pre->post, reply pre->post dev=9->0/52->0 gwy=0.0.0.0/0.0.0.0  
hook=pre dir=org act=noop 10.1.100.100:0->10.1.100.22:5060(0.0.0.0:0)  
hook=pre dir=org act=noop 0.0.0.0:0->0.0.0.0:0(0.0.0.0:0)  
peer=:::0->:::0 naf=2 
```

4. View the IPv6 session list: 

```txt
# diagnose sys session6 list  
hook=pre dir=org act=noop 2000:172:16:200::203:65476->2000:172:16:200::44:5060(:::0)  
hook=post dir=reply act=noop 2000:172:16:200::44:5060->2000:172:16:200::203:65476(:::0)  
peer=10.1.100.100:5060->10.1.100.11:5060 naf=2  
hook=pre dir=org act=noop 10.1.100.11:5060->10.1.100.100:5060(0.0.0.0:0)  
hook=post dir=reply act=noop 10.1.100.100:5060->10.1.100.11:5060(0.0.0.0:0)  
hook=pre dir=org act=noop 2000:172:16:200::200:65476->2000:172:16:200::44:5060(:::0)  
hook=post dir=reply act=noop 2000:172:16:200::44:5060->2000:172:16:200::200:65476(:::0)  
peer=10.1.100.100:5060->10.1.100.22:5060 naf=2  
hook=pre dir=org act=noop 10.1.100.22:5060->10.1.100.100:5060(0.0.0.0:0)  
hook=post dir=reply act=noop 10.1.100.100:5060->10.1.100.22:5060(0.0.0.0:0) 
```

5. View the IPv6 expectation session list: 

```julia
# diagnose sys session6 list expectation  
origin->sink: org pre->post, reply pre->post dev=17->0/52->0  
hook=post dir=org act=noop 2000:172:16:200::44:0->2000:172:16:200::200:65476(::::0)  
hook=pre dir=org act=noop ::0->::0(::::0)  
peer=10.1.100.100:0->10.1.100.22:5060 naf=1  
origin->sink: org pre->post, reply pre->post dev=17->0/52->0  
hook=post dir=org act=noop 2000:172:16:200::44:0->2000:172:16:200::203:65476(::::0)  
hook=pre dir=org act=noop ::0->::0(::::0)  
peer=10.1.100.100:0->10.1.100.11:5060 naf=1 
```

To check the SIP calls and session lists when one phone is calling another phone: 

1. View the SIP proxy SIP calls: 

```txt
diagnose sys sip-proxy calls   
sip calls vdom 3 (vdom1) vrf 0 call 7f64bf057a00 call-id:217ac4733f80ac766c7e0f3a69d317a1@[2000:172:16:200::44]:5060 txn 7f64bf038800 (INVITE) 
```

```txt
cseq 103 dir 1 state 11 status 200 expiry 252 HA 0 i_session: 7f64bf036500 r_session: 7f64bf036500 register: not-present contact[0]: factory 7f64bf057900/4 expectation 7f64bf02cf00/2 session 7f64bf036500 contact[1]: factory 7f64bf057700/3 expectation 7f64bf02ca00/3 session 7f64bf036500 from: sip:2001@[2000:172:16:200::44] to: sip:2002@[2000:172:16:200::200]:65476;o=10.1.100.22;line=28c59e086cac7c9 src: [2000:172:16:200::44]:5060 dst: 10.1.100.22:5060   
vdom 3 (vdom1) vrf 0 call 7f64bf057a00 call-id: 217ac4733f80ac766c7e0f3a69d317a1@[2000:172:16:200::44]:5060 txn 7f64bf038100 (INVITE) cseq 102 dir 1 state 11 status 200 expiry 252 HA 0 i_session: 7f64bf036500 r_session: 7f64bf036500 register: not-present contact[0]: factory 7f64bf057900/4 expectation 7f64bf02cf00/2 session 7f64bf03650o contact[1]: factory 7f64bf05770o/3 expectation 7f64bf02cao/3 session 7f64bf0365o o from: sip:2001@[2000:172:16:20o::44] to: sip:2002@[2000:172:16:2oO::2oO]:65476;o=1o.1.1oo.22;line=28c59eO86cac7c9 src: [2oOO:172:16:2oO::44]:5O6O dst: 1O.1.1OO.22:5O6O   
vdom 3 (vdom1) vrf 0 call 7f64bf0576oO call-id: 18767O6695 txn 7f64bf0373Oo (REGISTER) cseq 2 dir 0 state 5 status 2oo expiry 856 HA O i_session: 7f64bf0365Oo r_session: 7f64bfO365Oo register: present from: sip:2oO2@1o.1.1oo.1oo to: sip:2oO2@1o.1.1oo.1oo src: 1O.1.1oo.22:5O6O dst: [2oOO:172:16:2oO::44]:5O6O   
vdom 3 (vdom1) vrf 0 call 7f64bfO574Oo call-id: 1372246794 txn 7f64bfO35eOo (REGISTER) cseq 2 dir 0 state 5 status 2oo expiry 853 HA O i_session: 7f64bfO35Ooo r_session: 7f64bfO35Ooo register: present from: sip:2oO1@1o.1.1oo.1oo to: sip:2oO1@1o.1.1oo.1oo src: 1O.1.1oo.1I :5O6O dst:[2oOO:172:16:2oO::44]:5O6O   
vdom 3 (vdom1) vrf 0 call 7f64bfO578Oo call-id: 1653O657 txn 7f64bfO38fOo (INVITE) cseq 1o2 dir 1 state 1I status 2oo expiry 252 HA O i_session: 7f64bfO35Ooo r_session: 7f64bfO35Ooo register: not-present contact[O]: factory 7f64bfO579OO/4 expectation 7f64bfO2cc8o/2 session 7f64bfO35OO 
```

```solidity
contact[1]: factory 7f64bf057500/3 expectation 7f64bf02c780/3 session 7f64bf035000 from: sip:2002@[2000:172:16:200::44] to: sip:2001@[2000:172:16:200::44] src: [2000:172:16:200::44]:5060 dst: 10.1.100.11:5060   
vdom 3 (vdom1) vrf 0 call 7f64bf057800 call-id: 16530657 txn 7f64bf037a00 (INVITE) cseq 21 dir 0 state 11 status 200 expiry 252 HA 0 i_session: 7f64bf035000 r_session: 7f64bf035000 register: not-present contact[O]: factory 7f64bf057500/3 expectation 7f64bf02c780/3 session 7f64bf035000 contact[1]: factory 7f64bf057900/4 expectation 7f64bf02cc80/2 session 7f64bf035000 from: sip:2001@10.1.100.100 to: sip:2002@10.1.100.100 src: 10.1.100.11:5060 dst: [2000:172:16:200::44]:5060 
```


2. View the IPv6 session list:


```txt
# diagnose sys session6 list
hook=pre dir=org act=noop 2000:172:16:200::203:17078->2000:172:16:200::44:17090(::::0)
hook=post dir=reply act=noop 2000:172:16:200::44:17090->2000:172:16:200::203:17078(::::0)
peer=10.1.100.100:17090->10.1.100.11:17078 naf=2
hook=pre dir=org act=noop 2000:172:16:200::203:17078->2000:172:16:200::44:17082(::::0)
hook=post dir=reply act=noop 2000:172:16:200::44:17082->2000:172:16:200::203:17078(::::0)
peer=10.1.100.100:17082->10.1.100.22:17078 naf=2
hook=pre dir=org act=noop 10.1.100.22:17078->10.1.100.100:17082(0.0.0.0:0)
hook=post dir=reply act=noop 10.1.100.100:17082->10.1.100.22:17078(0.0.0.0:0)
hook=pre dir=org act=noop 2000:172:16:200::203:65476->2000:172:16:200::44:5060(::::0)
hook=post dir=reply act=noop 2000:172:16:200::44:5060->2000:172:16:200::203:65476(::::0)
peer=10.1.100.100:5060->10.1.100.11:5060 naf=2
hook=pre dir=org act=noop 10.1.100.11:5060->10.1.100.100:5060(0.0.0.0:0)
hook=post dir=reply act=noop 10.1.100.100:5060->10.1.100.11:5060(0.0.0.0:0)
hook=pre dir=org act=noop 2000:172:16:200::203:65476->2000:172:16:200::44:5060(::::):O)
hook=post dir=reply act=noop 25 44 5 6 8 9 1 2 3 4 5 6 8 9
peer=10.1.100.100:55 6 8 9 9 9 9 9 9
hook=pre dir=org act=noop 15 44 5 6 8 9 9 9 9
hook=post dir=reply act=noop 35 44 5 6 8 9 9 
```


3. View the IPv6 expectation session list:


```txt
# diagnose sys session6 list expectation
hook=post dir=org act=noop 2000:172:16:200::44:0->2000:172:16:200::203:65476(||:0)
hook=pre dir=org act=noop ::0->::0(||:0)
peer=10.1.100.100:0->10.1.100.11:5060 naf=1 
```

# 4. View the IPv4 session list:

```julia
# diagnose sys session list  
orgin->sink: org pre->post, reply pre->post dev=9->52/52->9 gwy=10.1.100.100/10.1.100.22  
hook=pre dir=org act=noop 10.1.100.22:17078->10.1.100.100:17082(0.0.0.0:0)  
hook=post dir=reply act=noop 10.1.100.100:17082->10.1.100.22:17078(0.0.0.0:0)  
peer=2000:172:16:200::200:17078->2000:172:16:200::44:17082 naf=1  
hook=pre dir=org act=noop 2000:172:16:200::200:17078->2000:172:16:200::44:17082(:::::0)  
hook=post dir=reply act=noop 2000:172:16:200::44:17082->2000:172:16:200::200:17078(:::::0)  
orgin->sink: org pre->post, reply pre->post dev=9->52/52->9 gwy=10.1.100.100/10.1.100.22  
hook=pre dir=org act=noop 10.1.100.22:5060->10.1.100.100:5060(0.0.0.0:0)  
hook=post dir=reply act=noop 10.1.100.100:5060->10.1.100.22:5060(0.0.0.0:0)  
peer=2000:172:16:200::200:65476->2000:172:16:200::44:5060 naf=1  
hook=pre dir=org act=noop 2000:172:16:200::200:65476->2000:172:16:200::44:5060(:::::0)  
hook=post dir=reply act=noop 2000:172:16:200::44:5060->2000:172:16:200::200:65476(:::::):  
orgin->sink: org pre->post, reply pre->post dev=9->52/52->9 gwy=10.1.100.100/10.1.100.11  
hook=pre dir=org act=noop 10.1.100.11:5060->10.1.100.100:5060(0.0.0.0:):  
hook=post dir=reply act=noop 10.1.100.100:506O->1O.1.1OoN 5O6O( O.O.O.O):  
peer=2Ooo:172:16:2Ooo::2Ooo:65476->2Ooo:172:16:2Ooo::44:5Ooo(::::O)  
hook=pre dir=org act=noop 2Ooo:172:16:2Ooo::2Ooo:65476->2Ooo:172:16:2Ooo::44:5Ooo(::::O)  
hook=post dir=reply act=noop 2Ooo:172:16:2Ooo::44:5Ooo->2Ooo:172:16:2Ooo::2O3:65476(::::O) 
```

# 5. View the IPv4 expectation session list:

```txt
# diagnose sys session list expectation  
orgin->sink: org pre->post, reply pre->post dev=9->0/52->0 gwy=0.0.0.0/0.0.0.0  
hook=pre dir=org act=noop 10.1.100.100:0->10.1.100.11:5060(0.0.0.0:0)  
hook=pre dir=org act=noop 0.0.0.0:0->0.0.0.0:0(0.0.0.0:0)  
peer=:::0->::::0 naf=2  
orgin->sink: org pre->post, reply pre->post dev=9->0/52->0 gwy=0.0.0.0/0.0.0.0  
hook=pre dir=org act=noop 10.1.100.100:0->10.1.100.22:17078(0.0.0.0:0)  
peer=:::0->::::0 naf=2  
orgin->sink: org pre->post, reply pre->post dev=9->0/52->0 gwy=0.0.0.0/0.0.0.0  
hook=pre dir=org act=noop 10.1.100.100:0->10.1.1Oo.22:17O79(0.0.0.0:O)  
peer=:::O->::O naf=2  
orgin->sink: org pre->post, reply pre->post dev=9->O/52->O gwy=O.O.O.O.O.O  
hook=post dir=org act=noop 1O.1.1Oo.22:O->1O.1.1Oo.1OO:17O83(0.O.O.O:O)  
peer=2Ooo:172:16:2ooo::2ooo:17O85->2ooo:172:16:2ooo::44:179O3 naf=1 
```

# Log messages

When the phones are registering to the SIP server: 

```txt
date=2022-02-17 time=16:44:47 eventtime=1645145087805236720 tz=-0800" logid="0814044032"
type="utm" subtype="voip" eventtype="voip" level="information" vd="vdom1" session_id=924 epoch=0
event_id=9 srcip=10.1.100.11 src_port=5060 dstip=2000:172:16:200::44 dst_port=5060 proto=17 src_ 
```

```html
int="port1" dst_int="port9" policy_id=1 profile="sip" voip.proto="sip" kind="register" action="permit" status="authentication-required" duration=0 dir="session_origin" call_id="1868762230" from="sip:2001@10.1.100.100" to="sip:2001@10.1.100.100" 
```

When one phone is calling another phone: 

```txt
date=2022-02-17 time=16:44:53 eventtime=1645145093351288241 tz=-0800" logid="0814044032"
type="utm" subtype="voip" eventtype="voip" level="information" vd="vdom1" session_id=924 epoch=0
event_id=11 srcip=10.1.100.11 src_port=5060 dstip=2000:172:16:200::44 dst_port=5060 proto=17 src_
int="port1" dst_int="port9" policy_id=1 profile="sip" voip.proto="sip" kind="call" action="permit"
status="start" duration=0 dir="session_origin" call_id="133636365" from="sip:2001@10.1.100.100"
to="sip:2002@10.1.100.100" 
```

# NAT64 example

In this example, SIP phones on the internal network use IPv6, and the SIP server on an external network uses IPv4. NAT64 is used with SIP ALG to allow for seamless communication. A VoIP profile, sip, has already been created. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/fc0732c9242db2d664d990e03ff5a55aa68082c9716a8d7850298c7394ffffb1.jpg)


# To configure the FortiGate:

1. Configure a firewall VIP with NAT64 enabled: 

```txt
config firewallvip edit"vip64-1-asterisk" setextip2000:10:1:100::100 set nat66 disable setnat64 enable set ipv4-mappedip 172.16.200.44 next end 
```

2. Configure an IP pool: 

```txt
config firewall1ppool edit"client_server_nat46" set startup 172.16.200.2 set endip 172.16.200.3 set nat64 enable next   
end 
```

3. Configure a firewall policy: 

```tcl
config firewall policy  
edit 1  
set name "policy64-1"  
set srcintf "port1"  
set dstintf "port9"  
set action accept  
set nat64 enable  
set srcaddr "all"  
set dstaddr "all"  
set srcaddr6 "all"  
set dstaddr6 "vip64-1-asterisk"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set inspection-mode proxy  
set voip-profile "sip"  
set logtraffic all  
set auto-asic-offload disable  
set ippool enable  
set poolname "client_server_nat64"  
next  
end 
```

# SIP message inspection and filtering

There are two types of VoIP profiles that can be configured: 

```txt
config voip profile edit <name> set feature-set {ips | voipd} next end 
```

feature-set {ips | voipd} 

Set the inspection feature set. 

l ips: use the IPS Engine feature set for the ips-voip-filter firewall policy option. 

l voipd: use the SIP ALG feature set for voip-profile firewall policy option. 

SIP ALG provides users with security features to inspect and control SIP messages that are transported through the FortiGate, including: 

l Verifying the SIP message syntax. 

l Blocking particular types of SIP requests. 

l Restricting the rate of particular SIP requests. 

Proxy-based SIP ALG (feature-set voipd) is also able to handle features such as pin hole creation and NAT that flow-based SIP inspection cannot. Flow-based SIP (feature-set ips) can handle features such as MSRP decoding and scanning that proxy-based SIP ALG cannot. 

The two VoIP profile types can be configured separately or at the same time on a firewall policy: 

```txt
config firewall policy  
edit 1  
set voip-profile "voip_sip_alg"  
set ips-voip-filter "voip_sip_ips"  
next  
end 
```

Where: 

l voip-profile can select a voip-profile with feature-set voipd. 

l ips-voip-filter can select a voip-profile with feature-set ips. 

The IPS-based VoIP profile (ips-voip-filter) allows flow-based SIP to complement SIP ALG while working together. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/463b238125a353ec3d0d5335d944414dfd152b7fb4fa0d498c40cb8267ec75a6.jpg)


When both SIP ALG and SIP IPS are used and configured with same block rules, SIP IPS will take priority and do the blocking. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/3434e19b3fe5c26dc75e94a533bcd40e4731206d0f36e574e7e005246b4d630f.jpg)


Unlike previous versions (7.0 and 7.2.0-7.2.4) where the firewall policy’s inspection mode determines whether the SIP traffic is scanned by SIP ALG or flow-based SIP, the inspection mode does not matter in this version. A voipd-based VoIP profile will activate SIP ALG inspection, while an ips-based VoIP profile will activate IPS-based SIP inspection. 

A voip-profile can be selected regardless of the inspection-mode used in the firewall policy. 

For more information about the difference between SIP ALG and the SIP session helper, see SIP ALG and SIP session helper on page 2391. 

# Example

In this example, SIP ALG is required for pinhole creation, handling NAT, and controlling SIP messages that requires flow-based SIP. The administrator needs to configure two SIP profiles, one with each feature set (voipd and ips), and apply these SIP profiles in the same firewall policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/e149bfe4f843214cde882897c2e2b4f3a8409562a165528dfdfd93f722a9eb55.jpg)


# To configure SIP ALG with SIP IPS:

1. Configure the VoIP profiles: 

```txt
config voip profile
edit "voip_sip_alg"
set feature-set voipd
set comment "sip_algsimple"
config sip
set log-violations enable
set log-call-summary enable
end
next
edit "voip_sip_ip"
set feature-set ip
set comment "ips_ voip.blocking"
config sip
set block-invite enable
set log-violations enable
end
next
end 
```

2. Configure the firewall policy: 

```tcl
config firewall policy  
edit 1  
set srcintf "port1"  
set dstintf "port9"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set srcaddr6 "all"  
set dstaddr6 "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set inspection-mode proxy  
set ips-sensor "g-default"  
set voip-profile "voip_sip_alg"  
set ips-voip-filter "voip_sip_ips"  
set logtraffic all  
set nat enable  
next  
end 
```

# To verify the SIP proxy SIP calls:

1. Verify the register request: 

```txt
diagnose sys sip-proxy calls sip calls 
```

```txt
vdom 1 (vdom1) vrf 0 call 7f2b99828300  
call-id: 619216389  
txn 7f2b998ad600 (REGISTER)  
cseq 2 dir 0 state 5 status 200 expiry 527 HA 0  
i_session: 7f2b998aac00 r_session: 7f2b998aac00  
register: present  
from: sip:2001@172.16.200.44  
to: sip:2001@172.16.200.44  
src: 10.1.100.11:5060  
dst: 172.16.200.44:5060 
```


2. Verify the invite request:


```txt
diagnose sys sip-proxy calls  
sip calls  
vdom 1 (vdom1) vrf 0 call 7f2b99828300  
call-id: 619216389  
txn 7f2b998ad600 (REGISTER)  
cseq 2 dir 0 state 5 status 200 expiry 316 HA 0  
i_session: 7f2b998aac00 r_session: 7f2b998aac00  
register: present  
from: sip:2001@172.16.200.44  
to: sip:2001@172.16.200.44  
src: 10.1.100.11:5060  
dst: 172.16.200.44:5060 
```

# Sample logs


Register request:


```txt
date=2023-01-13 time=09:46:03 eventtime=1673631963477298677 tz=-0800" logid="0814044032"
type="utm" subtype="voip" eventtype="voip" level="information" vd="vdom1" session_id=17092 epoch=0
event_id=1 srcip=10.1.100.11 src_port=5060 dstip=172.16.200.44 dst_port=5060 proto=17 src_
int="port1" dst_int="port9" policy_id=1 profile="voip_sip_alg" voip.proto="sip" kind="register"
action="permit" status="succeeded" duration=0 dir="session_origin" call_id="619216389"
from="sip:2001@172.16.200.44" to="sip:2001@172.16.200.44" 
```


Invite request:


```txt
date=2023-01-13 time=09:54:43 eventtime=1673632484065549240 tz=-0800" logid="0814044033"
type="utm" subtype="voip" eventtype="voip" level="notice" vd="vdom1" session_id=17092 epoch=0
event_id=0 srcip=10.1.100.11 src_port=5060 dstip=172.16.200.44 dst_port=5060 proto=17 src_
int="port1" dst_int="port9" policy_id=1 profile="voip_sip_ipps" voip.proto="sip" kind="call"
action="block" status="N/A" reason="block-request" duration=0 dir="session_reverse" message_
type="request" request_name="INVITE" call_id="1967779864" count=0 from=("sip:2001@172.16.200.44>")"
to=("sip:2002@172.16.200.44>") attackid=50083 attack="SIP.Invite.Method" 
```

# SIP message syntax inspection

For syntax verification, the following attributes are available for configuration in the VoIP profile to determine what action is taken when a specific syntax error or attack based on invalid syntax is detected. 

For example, the action can be set to pass or discard it. 

```txt
malformed-request-line  
malformed-header-via  
malformed-header-from  
malformed-header-to  
malformed-header-call-id  
malformed-header-cseq  
malformed-header-rack  
malformed-header-rseq  
malformed-header-contact  
malformed-header-record-route  
malformed-header-route  
malformed-header-expries  
malformed-header-content-type  
malformed-header-content-length  
malformed-header-max-forwards  
malformed-header-allow  
malformed-header-p-asserted-identity  
malformed-header-sdp-v  
malformed-header-sdp-o  
malformed-header-sdp-s  
malformed-header-sdp-i  
malformed-header-sdp-c  
malformed-header-sdp-b  
malformed-header-sdp-z  
malformed-header-sdp-k  
malformed-header-sdp-a  
malformed-header-sdp-t  
malformed-header-sdp-r  
malformed-header-sdp-m  
malformed-header-no require*  
malformed-header-no-proxy require* 
```

$* =$ only available in flow mode 

# SIP message blocking

The following options are available in the VoIP profile to block SIP messages: 

```txt
block-long-lines  
block-unknown  
block-ack  
block-bye  
block-cancel  
block-info  
block-invite  
block-message  
block-notify  
block-options  
block-prack  
block-publish 
```

```txt
block-refer  
block-register  
block-subscribe  
block-update  
block-geo-red-options** 
```

$* * { \bf { \Omega } } = { \bf { \Omega } }$ only available in proxy mode 

# SIP message rate limiting

The rate of certain types of SIP requests that are passing through the SIP ALG can be restricted: 

```txt
register-rate  
invite-rate  
subscribe-rate  
message-rate  
notify-rate  
refer-rate  
update-rate  
options-rate  
ack-rate  
prack-rate  
info-rate  
publish-rate  
bye-rate  
cancel-rate 
```

Additionally, flow-based SIP supports the following rate tracking features: 

```txt
register-rate-track none  
invite-rate-track none  
subscribe-rate-track none  
message-rate-track none  
notify-rate-track none  
refer-rate-track none  
update-rate-track none  
options-rate-track none  
ack-rate-track none  
prack-rate-track none  
info-rate-track none  
publish-rate-track none  
bye-rate-track none  
cancel-rate-track none 
```

# Call-Id and Content-Type regex

When the ips VoIP profile feature set is selected, options for Call-Id and Content-Type header values can be configured. 

```txt
config voip profile  
edit <name>  
    config sip  
    set call-id-regex <string>  
    set call-id-regex <string>  
    end  
    next  
end 
```

```txt
- call-id-regex <string> Enter a validation PCRE regular expression for the Call-Id header value.  
- call-id-regex <string> Enter a validation PCRE regular expression for the Content-Type header value. 
```

# SIP ALG and SIP session helper

The SIP session helper is a legacy solution that provides basic support for SIP calls passing through the FortiGate by opening SIP and RTP pinholes, and by performing NAT of the addresses in SIP messages. 

SIP Application Layer Gateway (ALG) provides the same basic SIP support as the SIP session helper. In addition, SIP ALG provides a wide range of features that protect your network from SIP attacks, apply rate limiting to SIP sessions, check the syntax of SIP and SDP content of SIP messages, and provide detailed logging and reporting of SIP activity. 

By default, all SIP traffic is processed by the SIP ALG. If the policy that accepts the SIP traffic includes a VoIP profile, the SIP traffic is processed by that profile. If the policy does not include a VoIP profile, the SIP traffic is processed by the SIP ALG using the default VoIP profile. 


To change between SIP ALG mode and SIP session helper mode:


```txt
config system settings set default-voip-alg-mode {proxy-based | kernel-helper-based} end 
```

```txt
default-voip-alg-mode Set how the FortiGate handles VoIP traffic when a policy that accepts the proxy-based | kernel- traffic does not include a VoIP profile. proxy-based: use SIP ALG to process SIP traffic (default). kernel-helper-based: use the SIP session helper to process SIP traffic. 
```

The default-voip-alg-mode setting works together with the VoIP profile configured in a firewall policy to determine whether SIP ALG, SIP ALG with IPS SIP, or the SIP session helper are used to process the SIP traffic. The following firewall policy settings correspond to the VoIP profiles (see also SIP message inspection and filtering on page 2385). 

```erb
config firewall policy
edit <id>
    set voip-profile <voipd-based_profile>
    set ips-voip-filter <ips-based_profile> 
```

```txt
next end 
```

The following table explains the results of configuring different combinations of the preceding settings. 

<table><tr><td colspan="2">Firewall policy setting</td><td colspan="2">Default VoIP ALG mode setting</td></tr><tr><td>voip-profile</td><td>ips-voip-filter</td><td>kernel-helper-based</td><td>proxy-based</td></tr><tr><td>Yes</td><td>Yes</td><td>SIP ALG + IPS SIP</td><td>SIP ALG + IPS SIP</td></tr><tr><td>Yes</td><td>No</td><td>SIP ALG</td><td>SIP ALG</td></tr><tr><td>No</td><td>Yes</td><td>SIP ALG + IPS SIP</td><td>SIP ALG + IPS SIP</td></tr><tr><td>No</td><td>No</td><td>SIP session helper</td><td>SIP ALG</td></tr></table>

# SIP ALG configurations

SIP ALG can be enabled in several ways. The following configuration examples demonstrate different settings. 

# Example 1

In this example, a voipd-based profile is configured and applied to a firewall policy. The default-voip-algmode remains as the default setting (proxy-based). 

# To configure SIP ALG:

1. Configure the default VoIP ALG mode: 

```txt
config system settings set default-voip-alg-mode proxy-based end 
```

2. Configure the VoIP profile: 

```txt
config voip profile edit "sip-alg-profile" set feature-set voipd config sip set status enable end next end 
```

3. Configure the firewall policy: 

```txt
config firewall policy edit0 set name"VoIP-Proxy" setutm-statusenable 
```

```txt
set voip-profile "sip-alg-profile" next end 
```

# Example 2

In this example, the default-voip-alg-mode is set to kernel-helper-based. A VoIP profile (VoIP-Proxy) has SIP enabled and is applied to a firewall policy. 

# To configure SIP ALG:

1. Configure the default VoIP ALG mode: 

```txt
config system settings set default-voip-alg-mode kernel-helper-based end 
```

2. Configure the VoIP profile: 

```txt
config voip profile  
edit "sip-alg-profile"  
set feature-set voipd  
config sip  
set status enable  
end  
next  
end 
```

3. Configure the firewall policy: 

```txt
config firewall policy edit0 setname"VoIP-Proxy" setutm-status enable set voip-profile"sip-alg-profile" next end 
```

# Example 3

In this example, no VoIP profile is selected in the firewall policy. However, the default-voip-alg-mode is set to proxy-based. The default voip-profile is implicitly applied. 

# To configure SIP ALG to implicitly use the default VoIP profile:

1. Configure the default VoIP ALG mode: 

```txt
config system settings set default-voip-alg-mode proxy-based end 
```

2. Configure the firewall policy: 

```txt
config firewall policy edit0 set name"VoIP-Proxy" setutm-status enable set voip-profile"" next end 
```

# SIP session helper configurations

In some instances, SIP providers may recommend that customers disable SIP ALG on their edge firewall. This is how you can disable SIP ALG and enable the SIP session helper. 

# Example 1

In this example, the default-voip-alg-mode is set to kernel-helper-based, and a VoIP profile is not applied in a firewall policy. Session helper 13 is enabled by default. 

# To configure the SIP session helper:

1. Configure the default VoIP ALG mode: 

```txt
config system settings set default-voip-alg-mode kernel-helper-based end 
```

2. Configure the firewall policy: 

```txt
config firewall policy  
edit0  
set name"VoIP-session-helper"  
set utm-status enable  
set voip-profile ""  
next  
end 
```

3. Configure the session helper: 

```txt
config system session-helper  
edit 13  
set name sip  
set protocol 17  
set port 5060  
next  
end 
```

# Example 2

In this example, the default-voip-alg-mode is set to either proxy-based or kernel-helper-based. A VoIP profile that has SIP disabled is applied to the firewall policy. 

# To configure the SIP session helper:

1. Configure the default VoIP ALG mode: 

```txt
config system settings set default-voip-alg-mode {proxy-based | kernel-helper-based} end 
```

2. Configure the VoIP profile: 

```txt
config voip profile  
edit "sip-disabled-profile"  
set feature-set voipd  
config sip  
set status disable  
end  
next 
```

3. Configure the firewall policy: 

```txt
config firewall policy edit0 set name"VoIP-session-helper" set utm-status enable set voip-profile"sip-disabled-profile" next end 
```

4. Configure the session helper: 

```txt
config system session-helper  
edit 13  
set name sip  
set protocol 17  
set port 5060  
next  
end 
```

# Example 3

In certain scenarios, especially when advised by your SIP provider, it may be necessary to disable the SIP ALG and SIP session helper to ensure proper SIP traffic handling and avoid call issues. 

# To disable the SIP ALG and SIP session helper from managing SIP traffic:

1. Identify the SIP session helper entry: 

```txt
show system session-helper 
```

Look for an entry similar to the following: 

```txt
edit 13 set name sip set protocol 17 set port 5060 next 
```

2. Once identified, remove the SIP session helper: 

```txt
config system session-helper delete 13 end 
```

Repeat this step for other ports if SIP traffic uses different ports. 

3. Change the default SIP mode to set how the FortiGate handles VoIP traffic when a policy that accepts the traffic does not include a VoIP profile. 

```txt
config system settings set default-voip-alg-mode kernel-helper-based end 
```

4. Inspect the firewall policy that governs SIP traffic: 

```txt
show firewall policy 1   
configfirewall policy edit 1 set name"voip to internet" set srcintf "port1" set dstintf "wan1" set action accept set srcaddr "all" set dstaddr "all" set schedule "always" set service "ALL" set utm-status enable set voip-profile "default" set logtraffic all set nat enable next   
end 
```

If no VoIP profile is configured in the policy, skip to the next step. 

5. Modify or remove the VoIP profile: 

l Disable SIP ALG in the VoIP profile: 

```txt
config voip profile  
edit default  
config sip  
set status disable  
set rtp disable  
end  
next  
end 
```

l Remove the VoIP profile from the firewall policy: 

```txt
config firewall policy edit 1 unset voip-profile next end 
```

6. To ensure changes take effect, clear any existing SIP sessions: 

```txt
diagnose sys session filter dport 5060  
# diagnose sys session clear  
# diagnose sys session filter sport 5060  
# diagnose sys session clear 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/8c06a64ab73d9b01ffa98ce903d7172b358166ea4b1fee5578f4f162f1c54cc8.jpg)


Clearing sessions on port 5060 will terminate all active SIP calls passing through the FortiGate. 

7. To ensure your FortiGate device is no longer utilizing SIP Session Helper or the SIP ALG, check the active sessions: 

```markdown
# diagnose sys session list | grep sip 
```

Check for the following flags: 

<table><tr><td>Flag</td><td>Description</td></tr><tr><td>ndr</td><td>Flow SIP (IPS) handles the traffic.</td></tr><tr><td>redir and local</td><td>SIP ALG handles the traffic.</td></tr><tr><td>helper=sip</td><td>SIP kernel helper (session-helper) handles the traffic.</td></tr><tr><td>helper=20 or helper=24</td><td>SIP ALG handles the traffic.</td></tr></table>

If you see any flags other than ndr, it indicates that either the SIP session helper or the SIP ALG is handling the traffic. 

# Modifying the SIP port

Most SIP configurations use TCP or UDP port 5060 for SIP sessions and port 5061 for SIP SSL sessions. If your SIP network uses different ports for SIP sessions, the SIP port can be changed. You can also listen to two TCP and UDP ports . 

# To change the SIP port:

```txt
config system settings set sip-tcp-port 5064 set sip-udp-port 5065 set sip-ssl-port 5066 end 
```

# To listen to two TCP and UDP ports:

```txt
config system settings set sip-tcp-port 5060 5064 set sip-udp-port 5061 5065 end 
```

# To modify the SIP ports for the default SIP session helper:

```asm
config system session-helper  
edit 13  
set name sip  
set protocol 17  
set port 5065  
next  
end 
```

# To add a new session helper to listen on UDP and TCP 5064:

```txt
config system session-helper  
edit 0  
set name sip  
set port 5064  
next  
end 
```

# SIP pinholes

When SIP ALG processes a SIP call, it usually opens pinholes for SIP signaling and RTP/RTCP packets. NAT usually takes place during the process at both the network and SIP application layers. SIP ALG ensures that, with NAT happening, corresponding SIP and RTP/RTCP pinholes are created during the process when it is necessary for call sessions to be established through FortiOS devices. 

By default, SIP ALG manages pinholes automatically, but some special configurations can be used to restrict the pinholes if required. 

# SIP pinhole restriction

The strict-register attribute is enabled by default. When enabled, after a SIP endpoint registers to the SIP server through a firewall policy on the FortiGate, only the SIP messages sent from the same IP address as the SIP server are allowed to pass through the SIP pinhole that is created in the FortiGate to reach the SIP endpoints. If the attribute is disabled, SIP messages from any IP addresses can pass through the pinhole created after the registration. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/e75254ccfaf28a3892fe3f7b77f91cfbc85cda0161c5598bf1d9525cc805c9bb.jpg)


SIP pinhole restriction is only supported by SIP ALG and in proxy mode. 

# To configure registrar connection ability:

```txt
config voip profile edit <name> config sip set strict-register {enable | disable} end next end 
```

# RTP/RTCP pinhole restriction

The nat-port-range setting is used to specify a port range in the VoIP profile to restrict the NAT port range for Real-time Transport Protocol/Real-time Transport Control Protocol (RTP/RTCP) packets in a Session Initiation Protocol (SIP) call session that is handled by the SIP application layer gateway (ALG) in a FortiGate. 

When NAT is enabled, or VIP is used in a firewall policy for SIP ALG to handle a SIP call session established through a FortiGate, the SIP ALG can perform NAT to translate the ports used for the RTP/RTCP packets when they are flowing through the device between the external and internal networks. 

# To edit the translated port range for RTP/RTCP packets:

```ruby
config voip profile edit <name> config sip set nat-port-range <start_port_number>-<end_port_number> end next   
end 
```

```txt
nat-port-range <start_port_number>--<end_port_number> Enter the NAT port range (minimum port number = 5117, default = 5117-65535). 
```

# Example

In this example, Phone 1 is in Subnet 1, and the SIP server and Phone 2 are in Subnet 2. All SIP signaling messages and RTP/RTCP packets go through the SIP server. The RTP/RTCP ports on Phone 1 are configured as 17078/17079. 

The FortiGate administrator wants to use NAT for the port 17078/17079 to 30000/30001. If Phone 1 and Phone 2 are registered to the SIP server, and they establish a call session between them through the FortiGate and the SIP server, then the RTP/RTCP ports 17078/17079 of Phone 1 will be translated to ports 30000/30001. All RTP/RTCP packets going out of port2 have source ports of 30000/30001, and all RTP/RTCP packets going into port2 also have destination ports of 30000/30001. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/2b2ea5cebac4dcda6cb07954899056155256f8d6cb4ea740dd2bf4d9dadce893.jpg)


# To configure the custom port range:

1. Edit the VoIP profile: 

```txt
config voip profile edit "natPortRange" config sip set nat-port-range 30000-30001 end next   
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/29367015-e141-4b35-aec6-2cf8b94e5d01/7b07dd624d66f75354e4be4474ff68c182ec72f61cca33b840fe62c02c186b94.jpg)


It is best practice to configure the starting port as an even number and the ending port as an odd number. 

2. Configure the firewall policy: 

```tcl
config firewall policy  
edit1  
set srcintf port1  
set dstintf port2  
set srcaddr all  
set dstaddr all  
set service SIP  
set action accept  
set schedule always  
set voip-profile natPortRange  
set nat enable 
```