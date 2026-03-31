```ini
svr_cert_x509:NULL  
csr_attributes:Exists  
csr:NULL  
pkey:NULL  
header_ptr:NULL  
tmp_p10:NULL  
[2274] __estsimple_reenroll: \(= = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = 
```

c. The CSR for renewal is successfully generated: 

```ini
[965] est_generate_csr_from_cert: Successfully generated CSR for est-test101  
[2200] _est.simple_post: Data to be posted:  
||||MIIBQDCB5gIBAjAbMRkwFwYDVQQDDBBmaXJld2FsbC1wb3J0YWwxMFkwEwYHKoZI  
zj0CAQYIKoZIzj0DAQcDQgAEQoJQmPedxPNUcfCyRvpqyt1oiiJX/me+TdButUSu  
8hg+9nPF6+xNf+5LmtG/YKHxSyCKG6xB90mJf255Zmx+5qBpMgcGCSqGSIB3DQEJ  
DjFaMfgwCQYDVR0TBAIWADALBgNVHQ8EBAMCB4AwHQYDVR0BBBYEFJV40dUh5v9J  
/6wCV1v8TBqLH12PMB8GA1UdIwQYMBaAFBrfOYTCVuZszyq0JqX9DNJD9T0+MAoG  
CCqGSM49BAMCA0kAMEYCIQCK3Li51F7fXsyKZwtIcYMfvDobY3cKKTTDixtN7QZ2  
jwIhAKUkqfWPAzwcxQaNQw6pyYvo18ymB9aEheeIXZfGI+tV  
||||  
[1728] est CURL_req: URL: https://testrfc7030.com:8443/.well-known/est/simplereenroll  
[1753] est CURL_req: HTTP POST  
[1651] curl_headerDebug_func: Header received:HTTP/1.1 200 OK  
[1651] curl_headerDebug_func: Header received:Status: 200 OK  
[1651] curl_headerDebug_func: Header received:Content-Type: application/pekcs7-mime; smime-type=certs-only  
[1651] curl_headerDebug_func: Header received:Content-Transfer-Encoding: base64  
[1651] curl_headerDebug_func: Header received:Content-Length: 590  
[1651] curl_headerDebug_func: Header received:  
[1787] est CURL_req: Response 200 
```

d. The new certificate is received in PKCS #7 and is saved: 

```ini
[1788] est_curl_req:   
Buffer:MIIBrQYJKoZIhvcNAQcCoIIBnjCCAZoCAQExADALBgkqhkiG9w0BBWGGggGCMIIIB   
fjCCASOgAwIBAgIDB0aYMAoGCCqGSM49BAMCMBcxFTATBgNVBAMTDGVzdEV4YW1w   
...   
[1191] save_pkcs7_certs: Saving pkcs7 response   
[505] est_print_pkcs7: Certs: (1 in total)   
...   
[1220] save_pkcs7_certs: Received 1 certs   
[1228] save_pkcs7_certs: Saving cert(s): is_global:1 est_url:https://testrfc7030.com:8443 source_ip:NULL caidentifier:   
[1246] save_pkcs7_certs: Received 1 cert(s)   
[427] est_print_x509: Version: 3 (0x2) Serial Number: 476824 (0x74698) Issuer: CN=estExampleCA Subject: CN=firewall-portal1 
```

```txt
X509v3 extensions: X509v3 Basic Constraints: CA:FALSE X509v3 Key Usage: Digital Signature X509v3 Subject Key Identifier: 9B:F8:39:D5:21:E6:FF:49:FF:AC:02:57:5B:FC:4C:1A:8B:1E:5D:8F X509v3 Authority Key Identifier: 1A:DF:39:84:C2:56:E6:6C:CF:2A:B4:26:A5:FD:0C:D2:43:F5:3D:3E [827] est_cmdupdate_cert: Cert est-test101 updated in CMDB [1276] save_pkcs7_certs: The cert is saved! [592] estctx_clear_tmp_data: trace [2477] estsimple_reenroll: POST ret:0 [592] estctx_clear_tmp_data: trace 
```

5. Verify the renewed local certificate configuration: 

config vpn certificate local   
(local) # get est-test101   
name : est-test101   
password : \*   
comments :   
private-key : \*   
certificate :   
Subject: CN $=$ firewallall-portal1   
Issuer: CN $=$ estExampleCA   
Valid from: 2023-04-06 22:55:09 GMT   
Valid to: 2024-04-05 22:55:09 GMT   
Fingerprint: D9:51:6C:EF:04:E9:79:8D:A0:EE:10:23:4A:F4:46:B7   
Root CA: No   
Version: 3   
Serial Num:   
07:46:a5   
Extensions:   
Name: X509v3 Basic Constraints   
Critical: no   
Content: 

Note that the Valid to date and time is now 2024-04-05 22:55:09 GMT. 

# Example 3: manually regenerating a local certificate with EST

Note that manually regenerating the certificate will not generate a new server key pair. 

# To manually regenerate a local certificate with EST:

1. Run the following command: 

```txt
# execute vpn certificate local generate est est-test101
Certificate 'est-test101' already exists, re-generate will ignore all the options you have 
```

```txt
provided.   
Are you sure to re-generate the certificate?   
Do you want to continue? (y/n) y 
```

2. Verify the debugs to confirm that the certificate was generated: 

```yaml
# diagnose debug application est -1
# diagnose debug enable
...
[1024] reconstruct_estCtx: Reconstruction succeeded
estctx: is_global:1
    vfid:0
        svr-original_url:https://testrfc7030.com:8443
        svr_hostinfo:NULL
        ca identitieser:
            http_username:estuser
            http_password:* 
            clt_cert:
                svr_cert:
                    srp_username:
                        srp_password:
                        source_ip: (null)
            need_pop:0
            newcert_name:est-test101
            passwd:f51da8548af5fef820edfe6267b0c178e76f7c3eae40ee0900318fc77ab6bd
            rsa_keysize:0
            ec.curvename: (null)
            subject: (null)
            sub_alt_name: (null)
            svr_cert_x509:NULL
            csv attributes: NULL
            csv:NULL
            pkey: NULL
            header_ptr: NULL
            tmp_p10: NULL
[2453] estsimple_reenroll: Try to use est-test101 as client cert to authenticate
[1962] __est curls_set_auth: trace 
```

3. Once the certificate is saved, verify the local certificate configuration: 

```txt
config vpn certificate local  
(local) # get est-test101  
name : est-test101  
password : *  
comments :  
private-key : *  
certificate :  
Subject: CN = firewall-portal1  
Issuer: CN =estExampleCA  
Valid from: 2023-04-13 17:23:40 GMT  
Valid to: 2024-04-12 17:23:40 GMT 
```

```txt
Fingerprint: 4A:96:E1:73:6D:D3:64:FE:A3:A8:28:56:1D:39:05:37  
Root CA: No  
Version: 3  
Serial Num: 07:47:02  
Extensions:  
    Name: X509v3 Basic Constraints  
    Critical: no  
    Content:  
        CA:FALSE  
    Name: X509v3 Key Usage  
    Critical: no  
    Content:  
        Digital Signature  
    Name: X509v3 Subject Key Identifier  
    Critical: no  
    Content:  
        9B:F8:39:D5:21:E6:FF:49:FF:AC:02:57:5B:FC:4C:1A:8B:1E:5D:8F  
    Name: X509v3 Authority Key Identifier  
    Critical: no  
    Content:  
        1A:DF:39:84:C2:56:E6:6C:CF:2A:B4:26:A5:FD:0C:D2:43:F5:3D:3E  
state : OK  
range : global  
source : user  
source-ip : 0.0.0.0  
ike-localid-type : ASN1dn  
enroll-protocol : est  
est-server : https://testrfc7030.com:8443  
est-ca-id :  
est-http-username : estuser  
est-http-password : *  
est-client-cert :  
est-server-cert :  
est-srp-username :  
est-srp-password :  
auto-regenerate-days: 0  
auto-regenerate-days-warning: 0 
```

The Subject Key Identifier is the same, so no new key pair was generated. 

# ACME External Account Binding support

ACME External Account Binding (EAB) is supported as defined in RFC 8555 section 7.3.4. 

EAB is a way to associate an ACME account with an existing non-ACME account, such as a CA customer database, by adding additional information in newAccount requests. This additional information is used by the CA operating the ACME server to verify domain ownership by the requester, without the need for human users to follow interactive, natural-language instructions from the CA. Domain ownership verification is done when you register for EAB with your CA. 

```txt
config vpn certificate local  
edit < name>  
set acme-eab-key-id <key>  
set acme-eab-key-hmac <HMAC>  
next  
end 
```

# Command

# Description

acme-eab-key-id <key> 

External Account Binding Key ID (optional setting). 

acme-eab-key-hmac <HMAC> 

External Account Binding HMAC Key (URL-encoded base64). 

A user obtains EAB from ACME CA or creates it using their web account access provided by ACME CA. Note that this feature is not supported by all CAs; for example, Let's Encrypt CA does not currently support EAB. Once created, EAB can be utilized for ACME certificate enrollment. Some ACME CAs allow the use of EAB as an authentication method, bypassing the standard online verification of domain ownership during the ACME certificate enrollment process via HTTP. 

# Example

In this example, public ZeroSSL CA is used (zerossl.com) as it supports EAB and allows registered accounts to create an EAB online. The server is an Azure VM with a public IP address and DNS. 

# To configure and verify ACME EAB:

1. Create an account with zeroSSL and create the EAB. 

Securely save both the eab-key-id and acme-eab-key-hmac. They are not stored in your account. 

2. On the FortiGate, set the ACME interface to the port that is used for external communication: 

```txt
config system acme set interface port1 end 
```

3. Create a local VPN certificate using ACME as the enrollment protocol: 

```batch
config vpn certificate local
edit "test-acme-zeroSSL"
set enroll-protocol acme2
set acme-ca-uri "https://acme.zerossl.com/v2/DV90"
set acme-email owahn@fortinet.com
set acme-eab-key-id "ZSx3bMEaa99RRt7wIjaRrw"
set acme-eab-key-hmac "DeGr0jpQkZ1hqMVskqpe99dsyyPUM-SS77qqQQTTMM88-yy331kf2D0zmG6dg96aM3-HuHi_OVELPsBFQSLNJw" 
```

```txt
set acme-domain qa-fgt-acme-test-vkonddcbssww2.westus.cloudapp.azure.com next   
By enabling this feature you declare that you agree to the Terms of Service at https://acme.zerossl.com/v2/DV90   
Do you want to continue? (y/n)y   
end 
```


4. Verify the results:


```txt
config vpn certificate local
edit "test-acme-zeroSSL"
get
name : test-acme-zeroSSL
password : *
comments : Renewed with ACME on Tue Mar 4 22:43:35 2025 (UTC)
private-key : *
certificate : Subjeet: CN = qa-fgt-acme-test-vkonddcbssww2.westus.cloudapp. azure.com
Issuer: C = AT, O = ZeroSSL, CN = ZeroSSL RSA Domain Secure Site CA
Valid from: 2025-03-04 00:00:00 GMT
Valid to: 2025-06-02 23:59:59 GMT
Fingerprint:
3F:9A:A8:1F:3A:C4:AB:44:15:66:FD:83:EA:D0:58:01:4E:73:0B:52:69:22:9F:A0:1D:0A:17:FE:6A:7E:33:4
2
Root CA: No
Version: 3
Serial Num:
e8:90:0e:9f:0b:b7:76:3b:76:42:1b:1a:7a:81:02:e6
Extensions:
Name: X509v3 Authority Key Identifier
Critical: no
Content:
C8:D9:78:68:A2:D9:19:68:D5:3D:72:DE:5F:0A:3E:DC:B5:86:86:A6
Name: X509v3 Subject Key Identifier
Critical: no
Content:
4C:B6:A3:DD:20:A4:33:2C:21:8A:B8:BA:96:A3:4E:FD:A3:2B:E3:BA
Name: X509v3 Key Usage
Critical: yes
Content:
Digital Signature, Key Encipherment
Name: X509v3 Basic Constraints
Critical: yes
Content:
CA:FALSE
Name: X509v3 Extended Key Usage
Critical: no
Content: 
```

```txt
TLS Web Server Authentication, TLS Web Client Authentication   
Name: X509v3 Certificate Policies   
Critical: no   
Content:   
Policy: 1.3.6.1.4.1.6449.1.2.2.78   
CPS: https://sectigo.com/CPS   
Policy: 2.23.140.1.2.1   
Name: Authority Information Access   
Critical: no   
Content:   
CA Issuers -   
URI:http://zerossl.crt.sectigo.com/ZeroSSLRSADomainSecureSiteCA.crt   
OCSP - URI:http://zerossl.ocsp.sectigo.com   
Name: CT Precertificate SCTs   
Critical: no   
Content:   
Signed Certificate Timestamp:   
Version : v1 (0x0)   
Log ID : CF:11:56:EE:D5:2E:7C:AF:F3:87:5B:D9:69:2E:9B:E9: 1A:71:67:4A:B0:17:EC:AC:01:D2:5B:77:CE:CC:3B:08   
Timestamp : Mar 4 22:43:32.069 2025 GMT   
Extensions: none   
Signature : ecDSA-with-SHA256   
30:45:02:20:42:95:F3:A6:8D:23:8D:B7:FC:AC:69:E5: 82:78:D7:AA:B6:15:A1:3B:2F:C2:57:66:36:E8:96:63: C4:16:F2:09:02:21:00:E3:59:20:04:3A:34:8B:0F:25: 04:A3:3B:52:AA:F   
Name: X509v3 Subject Alternative Name   
Critical: no   
Content:   
DNS:qa-fgt-acme-test-vkonddcbssww2.westus.cloudapp.azure.com   
state : OK   
range : global   
source : user   
source-ip : 0.0.0.0   
ike-localid-type : ASN1dn   
enrollment-protocol : acme2   
acme-ca-uri : https://acme.zerossl.com/v2/DV90   
acme-domain : qa-fgt-acme-test-vkonddcbssww2.westus.cloudapp.azure.com   
acme-email : owahn@fortinet.com   
acme-eab-key-id : ZSxxxxxxxxxxxxxxxxIjaRrw   
acme-eab-key-hmac : DeGr0xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxBFQSLNJw   
acme-rsa-key-size : 2048   
acme-renew-window : 30 
```

If the certificate details are not shown, check the detailed status and error messages for the enrollment process: 

# diagnose sys acme status-full <acme-domain> 

# Security

The following topics provide information about security: 

l BIOS-level signature and file integrity checking on page 3908 

l Real-time file system integrity checking on page 3912 

l Running a file system check automatically on page 3916 

l Built-in entropy source on page 3917 

l FortiGate VM unique certificate on page 3918 

l Closed network VM license security on page 3919 

l Encrypt configuration files in the eCryptfs file system on page 3921 

l FIPS-CC mode and OpenSSL FIPS provider on page 3921 

l Enhanced administrator password security on page 3923 

# BIOS-level signature and file integrity checking

The BIOS-level signature and integrity checking includes several checks that occur during different stages. 

<table><tr><td>Stage</td><td>Checks</td></tr><tr><td>BIOS-level signature and integrity check during file upload</td><td>Dually-signed images such as the firmware image, AV engine file and IPS engine file are verified during file upload while FortiOS is running.</td></tr><tr><td>BIOS-level signature and integrity check during the boot process</td><td>Dually-signed images such as the firmware image, AV engine file and IPS engine file are verified during the boot process before the kernel is mounted.</td></tr><tr><td>BIOS-level file integrity check during bootup as files are mounted</td><td>Signed hashes of important files related to the kernel, filesystems and AV/IPS engines and executables are verified during bootup as they are mounted and loaded into user space.</td></tr></table>

Each FortiOS GA firmware image, AV engine file, and IPS engine file are dually-signed by the Fortinet CA and a third-party CA. 

Signature checking occurs when the FortiOS firmware, AV, and IPS engine files are uploaded. This allows the FortiGate to either warn users of potential risks involved with uploading an unauthenticated file, or block the file upload depending on the BIOS security level. 

During the boot process before the kernel is loaded, the BIOS also verifies that each file matches their secure hash as indicated by their certificates. Users are warned when there is a failed integrity check, and the system may be prevented from booting depending on the severity and the BIOS security level. 

Once the signature check passes, important files are extracted, mounted and loaded into user space during the bootup. All the important files are verified against their signed hashes to validate the integrity of the files before they can be mounted or loaded into user space. The hash file containing hashes of all executables and shared libraries is also verified to ensure the integrity of the file before the individual hashes are loaded into memory. 

When the system is started, real-time protection kicks in. See Real-time file system integrity checking on page 3912 for more details. 

# BIOS-level signature and integrity check on firmware images

The outcome of the signature and integrity check during file upload and boot process depends on the security level configured in BIOS and the certificate authority that signed the file. 

The security levels on the BIOS are: 

<table><tr><td>FortiOS level</td><td>Behavior</td></tr><tr><td>High</td><td>FortiOS and BIOS only accept certified images.</td></tr><tr><td>Low</td><td>FortiOS and BIOS only accept certified images without a warning and un-certified images with a warning</td></tr></table>

The following table summarizes the use cases and the potential outcome based on the security level. 

<table><tr><td>Use case</td><td colspan="2">Certificate signed by</td><td colspan="2">Outcome based on security level</td></tr><tr><td></td><td>Fortinet CA</td><td>Third-party CA</td><td>Level High</td><td>Level Low</td></tr><tr><td>GA-Certified(GA firmware, Beta firmware, Special Technical Support final builds)</td><td>Yes</td><td>Yes</td><td>Accept</td><td>Accept</td></tr><tr><td>Non-GA certified(Special builds: Special Technical Support and NPI quick builds)</td><td>Yes</td><td>No</td><td>Warning</td><td>Accept</td></tr><tr><td>Interim and Dev builds, or unknown build</td><td>No</td><td>Yes or No</td><td>Reject</td><td>Warning</td></tr></table>

On newer device models, there is a Signed Firmware LED light indicating High or Low BIOS security level. 

On FortiGates without supported BIOS security levels, the device acts like security level High. For example, on a FortiGate-VM that does not have BIOS, the security level is defaulted to level High. 

Platforms with old BIOS versions will support security levels 0, 1, and 2, while FortiOS will support levels High and Low. BIOS level 2 will correspond to the behaviors in Level High, and BIOS level 0 and 1 will correspond to behaviors in Level Low. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/1ee1014fb0bbea42a30a2a7e222a1fbcb3a6a1a7ce882090113906f3e28f8b90.jpg)


Security levels can be verified using the command get system status. 

# Examples of BIOS-level signature and integrity check during file upload

The following examples outline the different use cases when upgrading firmware and AV files on a FortiGate model that supports BIOS security levels, and a FortiGate model that does not support BIOS security levels. 

For more information, see the Firmware & Registration on page 3457 section and Manual updates on page 3824. 

# Upgrading on a device with BIOS security levels

The following use cases are applicable when upgrading firmware and AV files on a FortiGate with BIOS security levels. Firmware is upgraded using the System $>$ Firmware & Registration page, and AV files are upgraded using the System $>$ FortiGuard page. 

<table><tr><td>Security Level</td><td>Use case</td><td>Behavior</td></tr><tr><td>High</td><td>Load certified GA image in TFTP in boot menu</td><td>FortiGate boots up without warning messages.</td></tr><tr><td>High</td><td>Restore certified GA image in CLI</td><td>FortiGate boots up without warning messages.</td></tr><tr><td>High</td><td>Load certified non-GA image in TFTP in boot menu</td><td>FortiGate boots up with a warning message: Warning: Non GA FOS image!</td></tr><tr><td>High</td><td>Restore certified non-GA image in CLI</td><td>FortiGate displays a warning upon upload: Warning: This firmware image is no GA certified! FortiGate boots up with a warning message: Warning: Non GA FOS image!</td></tr><tr><td>High</td><td>Load un-certified interim image in TFTP in boot menu</td><td>The upload is blocked. A warning is displayed: Checking image... This firmware image is not certified! Aborting firmware installation. Please power cycle. System halted.</td></tr><tr><td>High</td><td>Restore un-certified interim image in CLI</td><td>The upload is blocked. A warning is displayed: Image verification failed! ...</td></tr><tr><td>Low</td><td>Load certified GA or non-GA</td><td>FortiGate boots up without warning messages.</td></tr><tr><td></td><td>image in TFTP in boot menu</td><td></td></tr><tr><td>Low</td><td>Restore certified GA or non-GA image in CLI</td><td>FortiGate boots up without warning messages.</td></tr><tr><td>Low</td><td>Load un-certified interim image in TFTP in boot menu</td><td>FortiGate outputs a warning message, but the upload is allowed to proceed:Warning: Image decode failed. Try to continue under security level 1...OKThis firmware image is not certified!Save as Default firmware/Backup firmware/Run image without saving [D/B/R]?After boot up:System file integrity init check failed!</td></tr><tr><td>Low</td><td>Restore un-certified interim image in CLI</td><td>FortiGate outputs a warning message, but the upload is allowed to proceed:Image verification failed!Please continue only if you understand and are willing to accept the risks.Do you want to continue? (y/n)During boot up:Warning: FOS is not authenticated! Continue booting under security level 1...Initializing firewall...After boot up:System file integrity init check failed!</td></tr></table>

# Upgrading on a device without BIOS security levels

The following use cases are applicable when upgrading firmware and AV files on a FortiGate without BIOS security levels. Firmware is upgraded using the System $>$ Firmware & Registration page, and AV files are upgraded using the System $>$ FortiGuard page. A FortiGate 60F is used in these examples and acts like it has security level 1. 

When upgrading from 7.2.4 to 7.4.0 with a dually-signed firmware image, FortiOS verifies the certificates and accepts the image. 

When upgrading from 7.2.4 to 7.4.0 with an unsigned firmware image in the GUI, FortiOS is unable to verify the certificates and the image fails verification. A warning dialog is displayed indicating that This firmware failed signature validation, but the user can click Continue to use the firmware. 

When running 7.4.0 and uploading an unsigned AV engine file on the System $>$ FortiGuard page, FortiOS is unable to verify the certificates and the file fails verification. A warning dialog is displayed indicating that This package file has no signature for validation, but the user can click OK to use the file. 

# BIOS-level file integrity check on important file-system and object files

During bootup, the kernel is required to verify the signed hashes of important file-system and object files. This prevents unauthorized changes to file-systems to be mounted and other unauthorized objects to be loaded into user space on bootup. 

This verification does not depend on the security level of the device. The verification will always run when the firmware image type is a GA, SA, Beta, or Top3 image. If the signed hash verification fails, the system will halt during bootup. 

# Example

Upon detection of an altered IPS library file upon bootup, the system will halt as follows: 

```txt
FortiGate-60F (18:03-01.27.2017)  
Ver:05000012  
Serial number: FGT60FTK1804xxxx  
CPU: 1000MHz  
Total RAM: 2 GB  
Initializing boot device...  
Initializing MAC... nplte#0  
Please wait for OS to boot, or press any key to display configuration menu..... 
```

```txt
Booting OS...   
Reading boot image... 2891501 bytes.   
Initializing firewall...   
fos_ima: System Integrity check failed....   
CPU3: stopping   
CPU1: stopping   
CPU0: stopping 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/05465299a78571f1b6c376c6427cb9e70eddca59acae6c9aa414ac93d5bd0fb1.jpg)


The exact display in the CLI may vary depending on the device model, security level, or reasons for the failed verification. 

# Real-time file system integrity checking

Real-time file system integrity checking has two main purposes: 

l Prevent unauthorized modification of important binaries. 

l Detect unauthorized binaries and prevent them from running. 

# How it works

A hash of all executable binary files and shared libraries are taken during image build time. The file containing these hashes, called the executable hash, is also hashed. This new hash is signed together with other important files like the FortiOS firmware, AV and IPS engine files. 

When the FortiGate boots, the system performs a BIOS level integrity check on the firmware image, the AV engine file, and the IPS engine file. These files are signed by the process described in BIOS-level signature and file integrity checking on page 3908, and the BIOS verifies their signature against their certificates. The hash of the executable hash will also follow the BIOS-level signature and integrity check during the boot process, to prevent any unauthorized changes from being loaded. 

Once these files are verified to be authentic, the BIOS can extract and boot the root filesystem and other executables and libraries, which then go through another file integrity check. 

Once the file integrity checks passes, the corresponding hashes of every executable and shared library can be extracted from the executable hash and loaded into memory. The system is started and real-time protection begins. 

The important executables and binaries are protected from write access and any modifications. It also blocks the kernel from loading any modules. Any unauthorized loading of modules is blocked. If violations are found, logs are triggered. 

When each executable and shared library is initialized, it will be verified against its respective hashes to ensure integrity. If there is a hash mismatch when attempting to run a binary, that binary is blocked from running, and the system is rebooted. A log will be generated with ID 20234. 

If there is a missing hash when attempting to run a binary, then the system is rebooted. A log will be generated with ID 20223. 

The system also runs a periodic check to verify the integrity of important binaries and AV and IPS engines. 

# Log summary

The following logs are recorded when specific actions take place. 

<table><tr><td>Log</td><td>Description</td></tr><tr><td>20230 - LOG_ID_SYS_
SECURITY_WRITE_
VIOLATION 432</td><td>The root filesystem is read only. Any modification triggers this log.</td></tr><tr><td>20231 - LOG_ID_SYS_
SECURITY-hardLINK_
VIOLATION 432</td><td>An attacker trying to replace symlink triggers this log.</td></tr><tr><td>20232 - LOG_ID_SYS_
SECURITY_LOADModule_
VIOLATION 433</td><td>Only the kernel can load modules. Any unusual loading of modules triggers this log.</td></tr><tr><td>20233 - LOG_ID_SYS_</td><td rowspan="3">File hashes are generated for legitimate files during bootup. If a hash cannot be found, the file may be suspicious as it could be a new routine inserted by an attacker. The binary is blocked.</td></tr><tr><td>SECURITY_FILE_HASH_</td></tr><tr><td>MISSING 434</td></tr><tr><td>20234 - LOG_ID_SYS_</td><td rowspan="3">File hashes are generated for legitimate files during bootup. If a hash does not match when the file is exercised, it is an indication that it could have been modified by an attacker. The system is rebooted.</td></tr><tr><td>SECURITY_FILEHASH_</td></tr><tr><td>MISMATCH 434</td></tr></table>

# Detection examples

# Example 1: system reboots due to mismatched hash

```yaml
fos_ima: fos_process_appraise 110: Executable File(/bin/node) doesn't match previous hash, it has been changed Restarting system.   
fos_ima: fos_process_appraise 110: Executable File(/lib/libc.so.6) doesn't match previous hash, it has been changed Restarting system. 
```

Logs similar to the following are captured: 

```txt
date="2023-06-16" time="12:01:44" id=7245222014288399309 bid=471609558 dvid=6533 itime=1686909705  
euid=3 epid=3 dsteuid=3 dstepid=3 logver=604132092 logid="0100020234" type="event"  
subtype="system" level="alert" msg="Hash of executable file(/bin/init) doesn't match the previous." logdesc="Integrity check of Run/loadng Excutable File failed without Integrity measure" severity="alert" eventtime=1686909705825483706 tz="+0200" devid="xxxxxxxxxx" vd="root"  
devname="xxxxxxxxxx"  
date="2023-06-15" time="09:57:54" id=7244819017507013700 bid=470303007 dvid=1431 itime=1686815875  
euid=3 epid=3 dsteuid=3 dstepid=3 logver=604132092 logid="0100020234" type="event"  
subtype="system" level="alert" msg="Hash of executable file(/lib/libc.so.6) doesn't match the previous." logdesc="Integrity check of Run/loadng Excutable File failed without Integrity measure" severity="alert" eventtime=1686815874936267770 tz="+0200" devid="xxxxxxxxxx" vd="root"  
devname="xxxxxxxxxx" 
```

# Example 2: suspected compromise due to an observed indicator of compromise (IoC)

```python
fos_ima: fos_process_appraise 99: Suspicious Executable File(/data2/libcrashpad.so) is missing hash  
...  
fos_ima: fos_process_appraise 99: Suspicious Executable File(/data2/flatkc_info) is missing hash 
```

No logs are found. 

# Corrective action

In the previous examples where a mismatched or missing hash occurs, alert technical support straight away so that they may gather information to start a forensic analysis with our internal PSIRT team. There are two possible outcomes: 

1. The firewall is reporting a false positive, in which a bug causes a mismatched or missing hash. 

Once verified by technical support, the corrective action may to be upgrade to a newer build where the bug is fixed 

2. An actual compromise has occurred, or is occurring. 

The system could be blocking an offending binary that causes the system to malfunction, or the system could reboot to protect itself from compromise. 

In either case, contact technical support for further forensic analysis. If an IoC is detected and it is determined that the persistent threat resides on the FortiGate, a reflash and reload of the firmware may be recommended. 

# Unauthorized firmware modification attempt reporting

In the rare event that unauthorized modification is detected in the firmware, the system will immediately log and report the modification attempt to FortiGuard through a secure channel. Payloads are encrypted to ensure the security of the transferred information. Information about the attempted modification of firmware helps Fortinet Inc. proactively investigate the incident and protect future malicious attempts at compromising the system. 

After reporting the modification attempt, the FortiGate real-time file system integrity checking feature continues with the required actions based on the assessed threat. This may involve reverting the change and rebooting the firewall to mitigate the threat. 

# Example

This example demonstrates when an attempt to alter files in the 'bin' directory was made by a threat actor. 

# Captured log:

1: date=2024-02-16 time=18:29:15 eventtime=1708136955710925685 tz="-0800" logid="0100020230" type $=$ "event" subtype $=$ "system" level $\mathbf { \Psi } _ { \cdot } =$ "alert" vd="vd1" logdesc $=$ "Write Permission Violation" msg=" [Write Violation: try to write readonly file](/bin/lspci)." 

The FortiGate sends an encrypted report to FortiGuard with information about the affected platform and the Modification Attempt such as: 

l FortiGate serial number 

l Model number 

l FortiOS firmware 

l Type of modification attempt (such as Write violation) 

l File path (such as /bin/lspci) 

l File size 

l Time of access and modification 

# Running a file system check automatically

There is an option in FortiOS to enable automatic file system checks if the FortiGate shuts down ungracefully. 

By default, the automatic file system check is disabled. When an administrator logs in after an ungraceful shutdown, a warning message appears advising them to manually run a file system check. A warning also appears in the CLI: 

WARNING: File System Check Recommended! Unsafe reboot may have caused inconsistency in disk drive. It is strongly recommended that you check file system consistency before proceeding. 

Please run 'execute disk scan 17' 

Note: The device will reboot and scan during startup. This may take up to an hour 

# Enabling automatic file system checks

You can enable automatic file system checks in both the GUI and CLI. 

# To enable automatic file system checks in the GUI:

1. Go to System $>$ Settings. 

2. In the Start Up Settings section, enable Auto file system check. 

3. Click Apply. 

System Setings 

Start Up Settings 

Auto file system cl 

USB auto-install 

Detect configuration 

Detect firmware 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/dbe2319c71e7088a6ce4bde61e444ffa8c373c5e5ff6c51d11fbca3c7f6725d7.jpg)


fgt_system.conf 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/c36ad31c516fcd90e2298cf525f2c13327ce462b6a87b638464a78bc1ec46552.jpg)


image.out 

Email Service 

Use custom settin 

SMTP Server 

Port 

Authentication 

Security Mode 

Default Reply To 

notification.fortinet.net 

465 

Disable 

SMTPS 

Apply 

API Preview 

>_ Edit in CLI 

How to Configure Virtual Domains 

Online Help 

Video Tutorial 

# To enable automatic file system checks using the CLI:

```txt
config system global set autorun-log-fsck enable end 
```

# Built-in entropy source

FortiOS includes a built-in entropy source, which eliminates the need for a physical USB entropy token when booting up in FIPS mode on any platform. This enhancement continues to meet the requirements of FIPS 140-3 Certification by changing the source of entropy to CPU jitter entropy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/60d6618220e3ec0b9d240973101df364f479d70714f10d27137b21a36f952340.jpg)


The entropy-token parameter under config system fips-cc is removed if the FortiGate is a SoC3, SoC4, or CP9 device. 

# To verify that jitter entropy is used:

1. Enable FIPS-CC mode, which will cause the FortiGate to reboot: 

config system fats-cc set status enable   
end   
Please enter admin administrator password:****** Please re-enter admin administrator password:******   
Warning: most configuration will be lost, do you want to continue? $(y / n)$ y The system is going down NOW !!   
Please stand by while rebooting the system. Restarting system. ... Reading boot image 2919154 bytes. Initializing firewall... System is starting... 

```txt
FIPS-CC mode: Starting self-tests. Running Configuration/VPN Bypass test... passed Running AES test... passed Running SHA1-HMAC test... passed Running SHA256-HMAC test... passed Running SHA384/512-HMAC test... passed Running RSA test... passed Running ECDSA test... passed Running TLS1.1-KDF test... passed Running TLS1.2-KDF test... passed Running SSH-KDF test... passed Running IKEv1-KDF test... passed Running IKEv2-KDF test... passed Running Primitive-Z test... passed Running Firmware integrity test... passed Running RBG-instantiate test... passed Running RBG-reseed test... passed 
```

```txt
Running RBG-generate test... passed Self-tests passed 
```

2. Verify the entropy token user event logs: 

```txt
execute log filter category event  
# execute log filter field logid 0102038012  
# execute log display 
```

3 logs found. 

3 logs returned. 

```txt
1: date=2023-07-18 time=20:27:56 eventtime=1689737275853093806 tz=-0700" logid="0102038012"
type="event" subtype="user" level="notice" vd="root" logdesc="Seeding from entropy source"
user="system" action="reseeding" msg="Reseeding PRNG from JitterEnt entropy" 
```

```txt
2: date=2023-07-18 time=20:26:56 eventtime=1689737146847643497 tz=-0700" logid="0102038012"
type="event" subtype="user" level="notice" vd="root" logdesc="Seeding from entropy source"
user="system" action="seeding" msg="Seeding PRNG from JitterEnt entropy" 
```

```txt
3: date=2023-07-18 time=19:29:25 eventtime=1689733702417108422 tz=-0700" logid="0102038012" type="event" subtype="user" level="notice" vd="root" logdesc="Seeding from entropy source" user="system" action="seeding" msg="Seeding PRNG from JitterEnt entropy" 
```

# FortiGate VM unique certificate

To safeguard against certificate compromise, FortiGate VM and FortiAnalyzer VM use the same deployment model as FortiManager VM where the license file contains a unique certificate tied to the serial number of the virtual device. 

A hardware appliance usually comes with a BIOS certificate with a unique serial number that identifies the hardware appliance. This built-in BIOS certificate is different from a firmware certificate. A firmware certificate is distributed in all appliances with the same firmware version. 

Using a BIOS certificate with a built-in serial number provides a high trust level for the other side in X.509 authentication. 

Since a VM appliance has no BIOS certificate, a signed VM license can provide an equivalent of a BIOS certificate. The VM license assigns a serial number in the BIOS equivalent certificate. This gives the certificate an abstract access ability, which is similar to a BIOS certificate with the same high trust level. 

# Sample configurations

Depending on the firmware version and VM license, the common name (CN) on the certificate will be configured differently. 

<table><tr><td>License</td><td colspan="2">Firmware</td></tr><tr><td></td><td>6.0</td><td>6.2 and later</td></tr><tr><td>6.0</td><td>CN = FortiGate</td><td>CN = FortiGate</td></tr><tr><td>License</td><td>6.0</td><td>Firmware
6.2 and later</td></tr><tr><td>6.2 and later</td><td>CN = FortiGate</td><td>CN = serial number</td></tr></table>

# To view validated certificates:

1. Go to System $>$ Certificates. 

2. Double-click on a VM certificate. There are two VM certificates: 

l Fortinet_Factory 

l Fortinet_Factory_Backup 

The Certificate Detail Information window displays. 

# Closed network VM license security

The CMS signature is verified immediately after the license is loaded. This ensures that the license is from FortiCare and confirms the authenticity of the license's contents and contracts, enhancing license integrity and customer trust. 


If a valid offline license with a CMS signature is loaded:


```txt
FGVM2VTM22222222# get system status  
Version: FortiGate-VM64-KVM v7.6.0, build9999, 240524  
First GA patch build date: 230509  
Security Level: 0  
Firmware Signature: not-certified  
...  
Serial-Number: FGVM2VTM22222222  
License Status: Valid  
License Expiration Date: 2024-08-02  
VM Resources: 1 CPU/2 allowed, 1992 MB RAM  
...  
FGVM2VTM22222222# diagnose debug vm-print-license  
SerialNumber: FGVM2VTM22222222  
CreateDate: Wed Mar 20 18:47:49 2024  
License expires: Fri Aug 2 00:00:00 2024  
Expiry: 134  
UUID: fdbf7aa999999999a9999aa578127e67  
Default Contract: FMWR:6:20230802:20240804, ENHN:20:20230802:20240804,..., IPMC:6:20230802:20240804  
Key: yes  
Cert: yes  
Key2: yes  
Cert2: yes  
Signature: yes  
Model: 2V (6)  
CPU: 2 
```

```txt
MEM: 2147483647  
VDOM license:  
    permanent: 2  
    subscription: 0 
```


If an old offline license without a CMS signature is loaded:


```txt
FGVM2VTM22222222# get system status  
Version: FortiGate-VM64-KVM v7.6.0, build9999, 240524  
First GA patch build date: 230509  
Security Level: 0  
Firmware Signature: not-certified  
Serial-Number: FGVM2VTM2222222  
License Status: Invalid  
License Expiration Date: 2024-08-02  
VM Resources: 1 CPU/2 allowed, 1992 MB RAM 
```

```txt
FGVM2VTM22222222# diagnose debug vm-print-license  
SerialNumber: FGVM2VTM2222222  
CreateDate: Wed Aug 2 20:18:51 2023  
License expires: Fri Aug 2 00:00:00 2024  
Expiry: 365  
UUID: fdbf7aa999999999a9999aa578127e67  
Default Contract: FMWR:6:20230802:20240804,ENHN:20:20230802:20240804,...,IPMC:6:20230802:20240804  
Key: yes  
Cert: yes  
Key2: yes  
Cert2: yes  
Model: 2V (6)  
CPU: 2  
MEM: 2147483647  
VDOM license: 
```


If an offline license with a modified CMS signature is loaded the license is invalid and there is no signature:


```txt
FGVM2VTM2222222# get system status  
Version: FortiGate-VM64-KVM v7.6.0, build9999, 240524  
First GA patch build date: 230509  
Security Level: 0  
Firmware Signature: not-certified  
Serial-Number: FGVM2VTM2222222  
License Status: Invalid  
License Expiration Date: 2024-08-02  
VM Resources: 1 CPU/2 allowed, 1992 MB RAM 
```

```txt
FGVM2VTM22222222# diagnose debug vm-print-license  
SerialNumber: FGVM2VTM2222222  
CreateDate: Wed Mar 20 18:47:49 2024  
License expires: Fri Aug 2 00:00:00 2024  
Expiry: 134  
UUID: fdbf7aa999999999a9999aa578127e67  
Default Contract: FMWR:6:20230802:20240804,ENHN:20:20230802:20240804,...,IPMC:6:20230802:20240804  
Key: yes  
Cert: yes  
Key2: yes  
Cert2: yes  
Model: 2V (6)  
CPU: 2  
MEM: 2147483647  
VDOM license:  
    permanent: 2  
    subscription: 0 
```

# Encrypt configuration files in the eCryptfs file system

Configuration files are encrypted in the eCryptfs file system when the system reboots or shuts down, and are decrypted when the system boots up and has to load the configuration to CMDB. 

If the device supports TPM, the 32 byte eCryptfs encryption key is randomly generated and stored in the TPM, like the private-data-encryption key. If the device does not support TPM, the key is generated by the cryptographically secure pseudorandom number generator (CSPRNG) and stored on the disk. See Trusted platform module support on page 3533 and TPM support for FortiGate-VM on page 4586 for more information. 

# FIPS-CC mode and OpenSSL FIPS provider

When the device is in FIPS-CC mode, the OpenSSL FIPS provider is installed globally at startup, ensuring that any OpenSSL application is automatically compliant with FIPS regulations. An OpensSSL FIPS provider test (ossl-fips-provider-test) is added, and the self-test runs automatically at startup. The TLSv1.1 KDF self-test is removed. 

The system defaults to the more secure TLSv1.2 and TLSv1.3 protocols instead of SSL3.0 and TLS1.1, and only Diffie-Hellman parameters of 2048 bits or higher are permitted, ensuring a robust security posture and aligning with industry standards. 

When configuring a RADIUS server, Authentication method (auth-type) can only be set to PAP (password authentication protocol), and transport-protocol can only be set to tls. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/8e5444752149ffa92a424809668815ab8e467bdc1c8114f03990c7fb2f6db512.jpg)


# To manually run the OpenSSL FIPS provider self-test:

```txt
execute fats kat ossl-fips-provider-test HMAC : KAT_Integrity : Pass HMAC : Module_Integrity : Pass SHA1 : KAT_Digest : Pass SHA2 : KAT_Digest : Pass SHA3 : KAT_Digest : Pass AES_GCM : KAT_Cipher : Pass AES_ECB_Decrypt : KAT_Cipher : Pass RSA : KAT_Signature : Pass ECDSA : KAT_Signature : Pass ECDSA : KAT_Signature : Pass DSA : KAT_Signature : Pass TLS13_KDF_EXTRACT : KAT_KDF : Pass TLS13_KDF_EXPAND : KAT_KDF : Pass TLS12_PRF : KAT_KDF : Pass PBKDF2 : KAT_KDF : Pass SSHKDF : KAT_KDF : Pass KBKDF : KAT_KDF : Pass HKDF : KAT_KDF : Pass SSKDF : KAT_KDF : Pass X963KDF : KAT_KDF : Pass X942KDF : KAT_KDF : Pass HASH : DRBG : Pass CTR : DRBG : Pass HMAC : DRBG : Pass DH : KAT_KA : Pass ECDH : KAT_KA : Pass RSA_Decrypt : KAT_AsymmetricCipher : Pass RSA_Decrypt : KAT_AsymmetricCipher : Pass RSA_Decrypt : KAT_AsymmetricCipher : Pass Running OSSL-FIPS-TEST test... passed 
```

# Enhanced administrator password security

The PBKDF2 hashing scheme with randomized salts is now used to store system administrator passwords on the FortiGate to enhance security. Previously the SHA256 hashing algorithm was used. 

With this change, a new command is available to maintain FortiOS downgrade: 

```txt
config system password-policy set login-lockout-upon-weaker-encryption {enable | disable} end 
```

# Command

# Description

```txt
login-lockout-upon-weaker-encryption{enable| disable} 
```

Enable/disable system administrator login lockout after downgrade to FortiOS firmware that does not support safer passwords (default $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ disable). 

When disabled, system administrator passwords with SHA256 hash are kept after successfully converting to PBKDF2 hash. SHA256 hashed passwords are used after downgrading to a firmware version that does not support PBKDF2 hashed passwords. 

When enabled, system administrator passwords that are converted to PBKDF2 hash will immediately remove the SHA256 hashed password. Upon downgrading the FortiOS firmware to a lower version, where safer passwords are unsupported, the administrators will be locked out. 

When creating a new administrative user in FortiOS 7.6.1 or later, the PBKDF2 hashing scheme is used to store the password. When displayed in the CLI, the password is encoded with a prefix of PB2: 

```txt
# config system admin  
(admin)# edit admin2  
new entry 'admin2' added  
(admin2)# set accprofile super_admin  
(admin2)# set vdom root  
(admin2)# set password 123456  
(admin2)# show  
config system admin  
edit "admin2"  
set accprofile "super_admin"  
set vdom "root"  
set password ENC  
PB20jOHUbfbWEI7eKFTnKkE/qBgE5md700jpXqiHhHTxo78GnIZshrIq67dT1IUouJSxgEZ6NYeAdAS9vLHpZGLcpBmtfUbfF0a  
6qKaVAN+F9CM=  
next  
end 
```

# Upgrade

To view system administrator passwords before and after upgrade to FortiOS 7.6.1: 

1. Before upgrade to FortiOS 7.6.1 or later, view the encoded password. The encoded password shows a SH2 prefix because it was hashed with the SHA256 algorithm: 

```txt
show system admin   
config system admin edit "admin1" set accprofile "prof_admin" set vdom "root" set password ENC SH2RHqyB8gaEKC10dzpgU6lZg7YSpnb21wWLF0tqzMlpkyKJZyyq3ISFYPyIL/s= next   
end 
```

2. Upgrade to FortiOS 7.6.1 or later. Each system administrator password hashed with SHA256 is stored on FortiGate until each system administrator successfully logs in to FortiOS. 

If a system administrator does not log in to FortiGate after upgrading to FortiOS 7.6.1 or later, their password remains saved as the SHA256 hashed password. 

3. Log in to FortiOS. The password is converted to a PBKDF2 hashed password. 

4. View the encoded password. The encoded password shows a PB2 prefix because it was hashed with the PBKDF2 algorithm: 

```txt
FortiGate login: admin1  
Password:  
Verifying password...  
$ show system admin  
config system admin  
edit "admin1"  
set accprofile "prof_admin"  
set vdom "root"  
set password ENC  
PB2a2X8D3DIT0gXbBXVdknLZb48BKrGTD50z//UrbpWAD5kpFdwqBKie0h8STxL6Db//wQ2ZWN/5FW3+DkX3+0nBE1RNbe  
TKSVi18WcFmSPDQM=  
next  
end 
```

# Downgrade

To support downgrading to an older version that does not support the PBKDF2 hashed password, by default, the old SHA256 hashed password is still stored in the system after being converted to PBKDF2. This is controlled by the following setting that is disabled by default: 

```txt
config system password-policy set login-lockout-upon-weaker-encryption disable end 
```

Downgrading will successfully restore the SHA256 hashed password and operations will continue uninterrupted. 

If the login-lockout-upon-weaker-encryption option is enabled: 

```txt
config system password-policy set login-lockout-upon-weaker-encryption enable end 
```

The SHA256 hashed password will be removed from the system as soon as it is converted to a PBKDF2 hashed password upon a successful login. 

During a downgrade operation, the system will display the following warning: 

```txt
# execute restore image ftp FGT_2601F-v7.6.0.F-build3401-FORTINET.out 172.16.106.105 username password
This operation will replace the current firmware version and reboot the system!
Do you want to continue? (y/n)y
Please wait...
Connect to ftp server 172.16.106.105 ...
Get image from ftp server OK.
Verifying the signature of the firmware image.
Image verification OK!
Warning: Installing image v7.6.0 from v7.6.1 is not a recommended upgrade path. Continuing with the upgrade may result in loss of configuration. Do you want to proceed?
Do you want to continue? (y/n)y
You are downgrading to a version that does not support safer passwords.
After downgrade, some administrative user (e.g., admin1) no longer will be able to login.
Do you want to continue? (y/n) 
```

Administrators can choose to proceed or abort this downgrade. 

Finally, if an administrator wants to restore the SHA256 hashed password for a downgrade, they can do the following: 

1. Disable the login-lockout-upon-weaker-encryption option. 

2. Log out the current administrator. 

3. For each system administrator, log in to the FortiGate to generate the SHA256 hashed password by running the SHA256 hashing algorithm. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/b75eddca51be070b792dc42f033b90851dee2b1dd9de383c084cb4572ca43d39.jpg)


After administrator passwords are converted to PBKDF2 hashed passwords, loading the config file to an older version that does not support safer passwords will lock out the administrators. 

# Configuration scripts

Configuration scripts are text files that contain CLI command sequences. They can be created using a text editor or copied from a CLI console, either manually or using the Record CLI Script function. 

Scripts can be used to run the same task on multiple devices. For example, if your devices use the same security policies, you can enter or record the commands to create those policies in a script, and then run 

the script on each device. You could also create the policies in the GUI, and then copy and paste the CLI commands from the CLI Console using the show command. 

If the FortiGate is managed by FortiManager, scripts can be uploaded to FortiManager and then run on any other FortiGates that are managed by that FortiManager. See Scripts in the FortiManager Administration Guide. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/5603ee18f800145211b525768aee3186c4eb6a354045ae22c9b5a6c00fc07ef7.jpg)


A comment line in a script starts with the number sign (#). Comments are not executed. 

# To run a script using the GUI:

1. Click on your username and select Configuration $>$ Scripts. 

2. Click Run Script. 

3. Select the text file containing the script on your management computer, then click OK. 

The script runs immediately, and the Script Execution History table is updated, showing if the script ran successfully. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/8489220d6edcd37a9f3d7b69c685144962eb0ea81c7e2d108b9172f9086287fc.jpg)


# Workspace mode

Workspace mode allows administrators to make a batch of changes that are not implemented until the transaction is committed. Prior to committing, the changes can be reverted or edited as needed without impacting current operations. 

When an object is edited in workspace mode it is locked, preventing other administrators from editing that object. A warning message will be shown to let the administrator know that the object is currently being configured in another transaction. 

All administrators can use workspace mode; their permissions in workspace mode are the same as defined in their account profile. 

A workspace mode transaction times out after five minutes if there is no activity. When a transaction times out, all changes are discarded. A warning message will be shown to let the administrator know that a timeout is imminent, or has already happened: 

```txt
config transaction id=1 will expire in 30 seconds
config transaction id=1 will expire in 20 seconds
config transaction id=1 will expire in 10 seconds
config transaction id=1 has expired 
```

The following commands are not changeable in a workspace transaction: 

```txt
config system console   
config system resource-limits   
config system elbc   
config system global set split-port set vdom-admin set management-vdom set wireless-mode set internal-switch-mode   
end   
config system settings set opmode   
end   
config system npu   
config system np6   
config system wireless set mode   
end   
config system vdom-property   
config system storage 
```

The execute batch command cannot be used in or to start workspace mode. 

# To use workspace mode:

1. Start workspace mode: 

```txt
execute config-transaction 
```

Once in workspace mode, the administrator can make configuration changes, all of which are made in a local CLI process that is not viewable by other processes. 

2. Commit configuration changes: 

```txt
execute config-transaction commit 
```

After performing the commit, the changes are available for all other processes, and are also made in the kernel. 

3. Abort configuration changes: 

```txt
execute config-transaction abort 
```

If changes are aborted, no changes are made to the current configuration or the kernel. 

# Diagnose commands

diagnose sys config-transaction show txn-meta 

Show config transaction meta information. For example: 

```txt
diagnose sys config-transaction show txn-meta  
txn_next_id=8, txn Nr=2 
```

diagnose sys config-transaction show txn-info 

Show config transaction information. For example: 

```ruby
# diagnose sys config-transaction show txn-info
current_jiffies=680372
txn_id=6, expire_jiffies=706104, cmd_fpath='/dev/cmdb/txn/6_EiL19G.conf'
txn_id=7, expire_jiffies=707427, cmd_fpath='/dev/cmdb/txn/7_UXK6wY.conf' 
```

diagnose sys config-transaction show txn-entity 

Show config transaction entity. For example: 

```javascript
# diagnose sys config-transaction show txn-entity  
vd='global', cli-node-oid=37(system.vdom), txn_id=7. location: fileid=0, storeid=0, pgnr=0, pgidx=0  
vd='global', cli-node-oid=46(system.interface), txn_id=7. location: fileid=3, storeid=0, pgnr=0, pgidx=0 
```

diagnose sys config-transaction show txn-lock 

Show transaction lock status. For example: 

```txt
# diagnose sys config-transaction show txn-lock type=-1, refcnt=0, value=256, pid=128 
```

diagnose sys config-transaction status 

Show the transaction status in the current CLI. 

# Custom languages

Custom languages can be uploaded and used for Agentless VPN portals. Custom languages must be enabled before they can be added in the GUI. 

# To enable custom languages:

```txt
config system global set gui-custom-language enable end 
```

# To configure a custom language in the GUI:

1. Go to System $>$ Custom Languages and click Create New. 

2. Enter the name of the language. 

3. Optionally, enter a comment. 

4. Click Upload and upload the language JSON file from your management computer. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/826a70860e86ce27ad0f7cf91089ae8f26de4f8799608a7732e49bb7bf50fb97.jpg)


5. Click OK. 

# To configure a language for Agentless VPN portals in the GUI:

1. Go to VPN > Agentless VPN Settings. 

2. Set Language to Browser preference or System. 

3. Click OK. 

# To configure a custom language in the CLI:

```html
config system custom-language edit <language> set filename <file> next end 
```

# To configure a language in an Agentless VPN portal in the CLI:

```txt
config vpn ssl web portal edit <portal> set web-mode enable set custom-lang <language> next   
end 
```

# RAID

Most FortiGate devices with multiple disk drives (SSD or HHD) can be configured to use RAID. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/d20ad18addb1aea7e3219ca7791fba1bbae147e10484a94b83f98760b6a62ad2.jpg)


Enabling or disabling RAID, and changing the RAID level, erases all data on the log disk and reboots the device. 

# To verify that the FortiGate has multiple disks:

l List disk devices and partitions: 

```yaml
# execute disk list
Disk SSD1 ref: 255 223.6GiB type: SSD [ATA INTEL SSDSC2KB24] dev: /dev/sda
    partition ref: 1 220.1GiB, 219.0GiB free mounted: Y label: LOGUSEDXA707476A dev: /dev/sda1
start: 2048
Disk SSD2 ref: 16 223.6GiB type: SSD [ATA INTEL SSDSC2KB24] dev: /dev/sdb
    partition ref: 17 62.7GiB, 62.4GiB free mounted: Y label: WANOPTXX1FEBBFA1 dev: /dev/sdb1
start: 2048
    partition ref: 18 63.7GiB, 63.7GiB free mounted: N label: dev: /dev/sdb2 start: 133625856
    partition ref: 19 85.0GiB, 85.0GiB free mounted: N label: dev: /dev/sdb3 start: 267249664 
```

l Display information about all of the disks: 

```txt
# diagnose hardware deviceinfo disk   
Disk SSD1 ref: 255 223.6GiB type: SSD [ATA INTEL SSDSC2KB24] dev: /dev/sda partition ref: 1 220.1GiB, 219.0GiB free mounted: Y label: LOGUSEDXA707476A dev: /dev/sda1 start: 2048   
Disk SSD2 ref: 16 223.6GiB type: SSD [ATA INTEL SSDSC2KB24] dev: /dev/sdb partition ref: 17 62.7GiB, 62.4GiB free mounted: Y label: WANOPTXX1FEBBFA1 dev: /dev/sdb1 start: 2048 partition ref: 18 63.7GiB, 63.7GiB free mounted: N label: dev: /dev/sdb2 start: 133625856 partition ref: 19 85.0GiB, 85.0GiB free mounted: N label: dev: /dev/sdb3 start: 267249664   
Disk SYSTEM(boot) 14.9GiB type: SSD [ATA 16GB SATA Flash] dev: /dev/sdc partition 247.0MiB, 155.0MiB free mounted: N label: dev: /dev/sdc1(boot) start: 1 partition 247.0MiB, 154.0MiB free mounted: Y label: dev: /dev/sdc2(boot) start: 524289 partition ref: 35 14.2GiB, 14.0GiB free mounted: Y label: dev: /dev/sdc3 start: 1048577   
Disk USB-6(userusb) ref: 48 28.6GiB type: USB [SanDisk Ultra] dev: /dev/sdd <<<<==this info for usb disk because i have usb disk on FGT301E partition ref: 49 28.6GiB, 28.6GiB free mounted: Y label: dev: /dev/sdd1 start: 0 Total available disks: 4   
Max SSD disks: 2 Available storage disks: 2 
```

# To check the RAID status:

l RAID enabled: 

```txt
execute disk raid status  
RAID Level: Raid-1  
RAID Status: OK (Background-Synchronizing) (9%)  
RAID Size: 239GB  
Disk 1: OK Used 228GB  
Disk 2: OK Used 228GB 
```

l RAID disabled: 

# execute disk raid status 

RAID Level: Unavailable 

RAID Status: Unavailable 

RAID Size: 0GB 

Disk 1: OK Not-Used 228GB 

Disk 2: OK Not-Used 228GB 

# To enable RAID:

# execute disk raid enable 

This will erase all data on the log disk, and system will reboot! 

Do you want to continue? (y/n)y 

Dependent storage SSD2 removed. 

Dependent storage SSD1 removed. 

Raid-0 created with 2 disks. 

Performing raid on the requested disk(s) and rebooting, please wait.. . 

Configuring raid... 

- unmounting /data2 : ok 

- unmounting /var/log : ok 

- unmounting /usb : ok 

- unmounting /var/storage/SSD2-WANOPTXX0EA0EF17 : ok 

Formatting the disk... 

- unmounting /usb : ok 

Formatting /dev/md0 ... done 

The system is going down NOW !! 

Please stand by while rebooting the system. 

Restarting system. 

# To rebuild the RAID:

# execute disk raid rebuild 

# To rebuild the RAID to another level:

1. Check the supported RAID levels: 

# execute disk raid rebuild-level 

<RAID level> supported: Raid-0, Raid-1 

2. Rebuild the RAID to the required level: 

execute disk raid rebuild-level RAID-1   
This will erase all data on the log disk, and system will reboot!   
Do you want to continue? $(y / n)y$ Dependent storage RAID removed.   
Raid-1 created with 2 disks..   
Performing raid on the requested disk(s) and rebooting, please wait...   
Configuring raid...   
- unmounting /data2 : ok   
- unmounting /var/log : ok   
- unmounting /usb : ok   
 Formatting the disk...   
- unmounting /usb : ok   
 Formatting /dev/md0 ... done   
The system is going down NOW !!   
Please stand by while rebooting the system.   
Restarting system. 

# To disable RAID:

execute disk raid disable This will erase all data on the log disk, and system will reboot! Do you want to continue? (y/n)y Dependent storage RAID removed. Performing format on the requested disk(s) and rebooting, please wait... Configuring raid... - unmounting /data2 : ok - unmounting /var/log : ok - unmounting /usb : ok Formatting the disk... Partitioning and formatting /dev/sda label LOGUSEDX3D36836D ... done Partitioning and formatting /dev/sdb label WANOPTXX1FEBBFA1 ... Sending request for partno $= 0$ start $= 2048$ stop $= 133624230$ Sending request for partno $= 1$ start $= 133625856$ stop $= 267248460$ Sending request for partno $= 2$ start $= 267249664$ stop $= 445414150$ done The system is going down NOW !! Please stand by while rebooting the system. Restarting system. FortiGate-301E (11:11-04.30.2018) 

Reading boot image 3017355 bytes. 

Initializing firewall... 

System is starting... 

# FortiGate encryption algorithm cipher suites

FortiGates use SSL/TLS encryption for HTTPS and SSH administrative access, and Agentless VPN remote access. When establishing an SSL/TLS or SSH connection, you can control the encryption level and the ciphers that are used in order to control the security level. 

# HTTPS access

HTTP administrative access encryption is controlled using the following commands: 

```txt
config system global
    set strong-crypto {enable | disable}
    set admin-https-ssl-versions {tlsv1-1 TLSv1-2 TLSv1-3}
    set admin-https-ssl-ciphersuites {<cipher_1> ... <cipher_n>} 
    set admin-https-ssl-banned-ciphers {<cipher_1> ... <cipher_n>} 
```

When strong encryption is enabled, only TLS 1.2 and TLS 1.3 are allowed. If strong encryption is then disabled, TLS 1.1 has to be manually enabled. 

Setting admin-https-ssl-ciphersuites controls which cipher suites are offered in TLS 1.3. TLS 1.2 and lower are not affected by this command. To disable all TLS 1.3 cipher suites, remove TLS1-3 from adminhttps-ssl-versions. 

Setting admin-https-ssl-banned-ciphers controls which cipher technologies will not be offered for TLS 1.2 and lower. 

Specific cipher suites are supported by each TLS version: 

<table><tr><td>TLS version</td><td colspan="2">Supported cipher suites</td></tr><tr><td rowspan="2">TLS 1.1¹</td><td>ECDHE-RSA-AES256-SHA¹</td><td>AES256-SHA¹</td></tr><tr><td>ECDHE-RSA-AES128-SHA¹</td><td>AES128-SHA¹</td></tr><tr><td rowspan="7">TLS 1.2</td><td>ECDHE-RSA-AES256-GCM-SHA384</td><td>AES256-GCM-SHA384¹</td></tr><tr><td>ECDHE-RSA-AES128-GCM-SHA256</td><td>AES128-GCM-SHA256¹</td></tr><tr><td>ECDHE-RSA-CHACHA20-POLY1305</td><td>AES256-SHA256</td></tr><tr><td>ECDHE-RSA-AES256-SHA384</td><td>AES128-SHA256</td></tr><tr><td>ECDHE-RSA-AES128-SHA256</td><td>AES256-SHA¹</td></tr><tr><td>ECDHE-RSA-AES256-SHA¹</td><td>AES128-SHA¹</td></tr><tr><td>ECDHE-RSA-AES128-SHA¹</td><td></td></tr><tr><td rowspan="3">TLS 1.3</td><td>TLS-AES-128-GCM-SHA256</td><td>TLS-AES-128-CCM-8-SHA256¹</td></tr><tr><td>TLS-AES-256-GCM-SHA384</td><td>TLS-CHACHA20-POLY1305-SHA256</td></tr><tr><td>TLS-AES-128-CCM-SHA256¹</td><td></td></tr></table>


1 Disabled if strong encryption (strong-crypto) is enabled. 


# SSH access

SSH access encryption is controlled using the following command: 

```txt
config system global set admin-ssh-v1 {enable | disable} set strong-crypto {enable | disable} end 
```

```tcl
config system ssh-config
set ssh-enc-algo <algo_1> [<algo_2> ... <algo_n>] 
set ssh-hsk-algo <algo_1> [<algo_2> ... <algo_n>] 
set ssh-kex-algo <algo_1> [<algo_2> ... <algo_n>] 
set ssh-mac-algo <algo_1> [<algo_2> ... <algo_n>] 
```

The algorithms available when configuring set ssh-enc-algo are affected by set strong-crypto as follows: 

<table><tr><td>Strong encryption setting</td><td colspan="2">Supported ciphers</td></tr><tr><td>Enabled</td><td>aes256-gcm@openssh.com</td><td>aes256-ctr</td></tr><tr><td rowspan="8">Disabled</td><td>chacha20-poly1305@openssl.com</td><td>aes128-ctr</td></tr><tr><td>aes192-ctr</td><td>aes256-ctr</td></tr><tr><td>arcfour256</td><td>arcfour128</td></tr><tr><td>aes128-cbc</td><td>3des-cbc</td></tr><tr><td>blowfish-cbc</td><td>cast128-cbc</td></tr><tr><td>aes192-cbc</td><td>aes256-cbc</td></tr><tr><td>arcfour</td><td>rijndael-cbc@lysator.liu.se</td></tr><tr><td>aes128-gcm@openssl.com</td><td>aes256-gcm@openssl.com</td></tr></table>

The following options are available for the ssh-hsk-algo algorithm based on the strong encryption setting: 

<table><tr><td>Strong encryption setting</td><td colspan="2">Supported ciphers</td></tr><tr><td rowspan="3">Enabled</td><td>ecDSA-sha2-nistp521</td><td>ecDSA-sha2-nistp384</td></tr><tr><td>ecDSA-sha2-nistp256</td><td>rsa-sha2-256</td></tr><tr><td>rsa-sha2-512</td><td>ssh-ed25519</td></tr><tr><td rowspan="4">Disabled</td><td>ssh-rsa</td><td>ecDSA-sha2-nistp521</td></tr><tr><td>ecDSA-sha2-nistp384</td><td>ecDSA-sha2-nistp256</td></tr><tr><td>rsa-sha2-256</td><td>rsa-sha2-512</td></tr><tr><td>ssh-ed25519</td><td></td></tr></table>

The following options are available for the ssh-kex-algo algorithm based on the strong encryption setting: 

<table><tr><td>Strong encryption setting</td><td colspan="2">Supported ciphers</td></tr><tr><td rowspan="4">Enabled</td><td>diffie-hellman-group14-sha256</td><td>diffie-hellman-group16-sha512</td></tr><tr><td>diffie-hellman-group18-sha512</td><td>diffie-hellman-group-exchange-sha256</td></tr><tr><td>curve25519-sha256@libssh.org</td><td>ecdh-sha2-nistp256</td></tr><tr><td>ecdh-sha2-nistp384</td><td>ecdh-sha2-nistp521</td></tr><tr><td rowspan="5">Disabled</td><td>diffie-hellman-group14-sha1</td><td>diffie-hellman-group14-sha256</td></tr><tr><td>diffie-hellman-group16-sha512</td><td>diffie-hellman-group18-sha512</td></tr><tr><td>diffie-hellman-group-exchange-sha1</td><td>diffie-hellman-group-exchange-sha256</td></tr><tr><td>curve25519-sha256@libssh.org</td><td>ecdh-sha2-nistp256</td></tr><tr><td>ecdh-sha2-nistp384</td><td>ecdh-sha2-nistp521</td></tr></table>

The following options are available for the ssh-mac-algo algorithm based on the strong encryption setting: 

<table><tr><td>Strong encryption setting</td><td colspan="2">Supported ciphers</td></tr><tr><td rowspan="2">Enabled</td><td>hmac-sha2-256</td><td>hmac-sha2-256-etm@openssh.com</td></tr><tr><td>hmac-sha2-512</td><td>hmac-sha2-512-etm@openssh.com</td></tr><tr><td rowspan="9">Disabled</td><td>hmac-md5</td><td>hmac-md5-etm@openssh.com</td></tr><tr><td>hmac-md5-96</td><td>hmac-md5-96-etm@openssh.com</td></tr><tr><td>hmac-sha1</td><td>hmac-sha1-etm@openssh.com</td></tr><tr><td>hmac-sha2-256</td><td>hmac-sha2-256-etm@openssh.com</td></tr><tr><td>hmac-sha2-512</td><td>hmac-sha2-512-etm@openssh.com</td></tr><tr><td>hmac-ripemd160</td><td>hmac-ripemd160@openssh.com</td></tr><tr><td>hmac-ripemd160-etm@openssh.com</td><td>umac-64@openssh.com</td></tr><tr><td>umac-128@openssh.com</td><td>umac-64-etm@openssh.com</td></tr><tr><td>umac-128-etm@openssh.com</td><td></td></tr></table>

# Agentless VPN

For Agentless VPN connections, the TLS versions and cipher suites are controlled using the following commands: 

```txt
config vpn ssl setting  
set algorithm {high | medium | low}  
set ssl-max-proto-ver {tls1-0 | TLS1-1 | TLS1-2 | TLS1-3}  
set ssl-min-proto-ver {tls1-0 | TLS1-1 | TLS1-2 | TLS1-3}  
set ciphertext suite {TLS-AES-128-GCM-SHA256 TLS-AES-256-GCM-SHA384 TLS-CHACHA20-POLY1305-SHA256 TLS-AES-128-CCM-SHA256 TLS-AES-128-CCM-8-SHA256}  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/664026f4a5e5c7560c60d5492c2e60939c905b68f96a44184cea9323fced6d34.jpg)


Only cipher suites supported by TLS 1.3 can be set using the set ciphersuite command. 


1 This cipher is not available when the Agentless VPN security level (algorithm) is set to high. 


When the Agentless VPN security level (algorithm) is set to high, only high levels are allowed. When it is set to medium, high and medium levels are allowed. When it is set to low, any level is allowed. 

The strong encryption (strong-crypto) command has no effect on the Agentless VPN encryption level or ciphers. 

Specific cipher suites are supported by each TLS version: 

<table><tr><td>TLS version</td><td colspan="2">Supported cipher suites</td></tr><tr><td rowspan="8">TLS 1.0</td><td>ECDHE-RSA-AES256-SHA</td><td>DHE-RSA-CAMELLIA128-SHA</td></tr><tr><td>DHE-RSA-AES256-SHA</td><td>AES128-SHA</td></tr><tr><td>DHE-RSA-CAMELLIA256-SHA</td><td>SEED-SHA¹</td></tr><tr><td>AES256-SHA</td><td>CAMELLIA128-SHA</td></tr><tr><td>CAMELLIA256-SHA</td><td>ECDHE-RSA-DES-CBC3-SHA¹*</td></tr><tr><td>ECDHE-RSA-AES128-SHA</td><td>EDH-RSA-DES-CBC3-SHA¹*</td></tr><tr><td>DHE-RSA-AES128-SHA¹</td><td>DES-CBC3-SHA¹*</td></tr><tr><td>DHE-RSA-SEED-SHA</td><td></td></tr><tr><td rowspan="8">TLS 1.1</td><td>ECDHE-RSA-AES256-SHA</td><td>DHE-RSA-CAMELLIA128-SHA</td></tr><tr><td>DHE-RSA-AES256-SHA</td><td>AES128-SHA</td></tr><tr><td>DHE-RSA-CAMELLIA256-SHA</td><td>SEED-SHA¹</td></tr><tr><td>AES256-SHA</td><td>CAMELLIA128-SHA</td></tr><tr><td>CAMELLIIA256-SHA</td><td>ECDHE-RSA-DES-CBC3-SHA¹*</td></tr><tr><td>ECDHE-RSA-AES128-SHA</td><td>EDH-RSA-DES-CBC3-SHA¹*</td></tr><tr><td>DHE-RSA-AES128-SHA</td><td>DES-CBC3-SHA¹*</td></tr><tr><td>DHE-RSA-SEED-SHA¹</td><td></td></tr><tr><td rowspan="25">TLS 1.2</td><td>ECDHE-RSA-AES256-GCM-SHA384</td><td>ECDHE-RSA-AES128-SHA</td></tr><tr><td>ECDHE-RSA-AES256-SHA384</td><td>DHE-RSA-AES128-GCM-SHA256</td></tr><tr><td>ECDHE-RSA-AES256-SHA</td><td>DHE-RSA-AES128-CCM8</td></tr><tr><td>DHE-RSA-AES256-GCM-SHA384</td><td>DHE-RSA-AES128-CCM</td></tr><tr><td>ECDHE-RSA-CHACHA20-POLY1305</td><td>AES128-CCM8</td></tr><tr><td>DHE-RSA-CHACHA20-POLY1305</td><td>AES128-CCM</td></tr><tr><td>DHE-RSA-AES256-CCM8</td><td>DHE-RSA-AES128-SHA256</td></tr><tr><td>DHE-RSA-AES256-CCM</td><td>DHE-RSA-AES128-SHA</td></tr><tr><td>DHE-RSA-AES256-SHA256</td><td>ECDHE-RSA-CAMELLIA128-SHA256</td></tr><tr><td>DHE-RSA-AES256-SHA</td><td>DHE-RSA-CAMELLIA128-SHA256</td></tr><tr><td>ECDHE-RSA-CAMELLIA256-SHA384</td><td>DHE-RSA-SEED-SHA1</td></tr><tr><td>DHE-RSA-CAMELLIA256-SHA256</td><td>DHE-RSA-CAMELLIA128-SHA</td></tr><tr><td>DHE-RSA-CAMELLIA256-SHA</td><td>AES128-GCM-SHA256</td></tr><tr><td>AES256-GCM-SHA384</td><td>AES128-SHA256</td></tr><tr><td>AES256-CCM8</td><td>AES128-SHA</td></tr><tr><td>AES256-CCM</td><td>CAMELLIA128-SHA256</td></tr><tr><td>AES256-SHA256</td><td>SEED-SHA1</td></tr><tr><td>AES256-SHA</td><td>CAMELLIA128-SHA</td></tr><tr><td>CAMELLIA256-SHA256</td><td>ARIA128-GCM-SHA256</td></tr><tr><td>CAMELLIA256-SHA</td><td>DHE-RSA-ARIA128-GCM-SHA256</td></tr><tr><td>ARIA256-GCM-SHA384</td><td>ECDHE-ARIA128-GCM-SHA256</td></tr><tr><td>DHE-RSA-ARIA256-GCM-SHA384</td><td>ECDHE-RSA-AES256-GCM-SHA384</td></tr><tr><td>ECDHE-ARIA256-GCM-SHA384</td><td>ECDHE-RSA-DES-CBC3-SHA1*</td></tr><tr><td>ECDHE-RSA-AES128-GCM-SHA256</td><td>EDH-RSA-DES-CBC3-SHA1*</td></tr><tr><td>ECDHE-RSA-AES128-SHA256</td><td>DES-CBC3-SHA1*</td></tr><tr><td rowspan="3">TLS 1.3</td><td>TLS-AES-256-GCM-SHA384</td><td>TLS-AES-128-CCM-SHA256</td></tr><tr><td>TLS-CHACHA20-POLY1305-SHA256</td><td>TLS-AES-128-CCM-8-SHA256</td></tr><tr><td>TLS-AES-128-GCM-SHA256</td><td></td></tr></table>


* This cipher is not available when the Agentless VPN security level (algorithm) is set to medium. 


# Additional features

Security hardening for other FortiOS features can also be achieved by managing the encryption level or ciphers. See SSL algorithm security level on page 3941 for more information about different levels of security. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/8fa3d4afb8ccddc579219a228df0589d4f754e20d6af924a4c382325620ad1b2.jpg)


An asterisk (*) represents the default values for each feature. 

Some of these features are described next. 

# WAN optimization

For WAN optimization tunnel connections, the encryption algorithm is controlled using the following commands: 

```txt
config wanopt settings set tunnel-ssl-algorithm{high\* | medium | low} end 
```

# Explicit FTP proxy

For explicit FTP proxy, the encryption algorithm is controlled using the following commands: 

```txt
config ftp-proxy explicit set ssl-algorithmm{high\*midium|low} end 
```

# Explicit web proxy

For explicit web proxy, the encryption algorithm is controlled using the following commands: 

```txt
config web-proxy explicit set ssl-algorithm{high | medium | low\*} end 
```

# SSL Server

For SSL server, the TLS versions and the encryption algorithm are controlled using the following commands: 

```tcl
config firewall SSL-server
edit <name>
    set ssl-algorithm {high* |medium | low} 
```

```batch
set ssl-max-version {tls-1.0* |tls-1.1 |TLS-1.2 |TLS-1.3} setssl-min-version{tls-1.0|tls-1.1|TLS-1.2|TLS-1.3\*} next end 
```

# VIP

For VIP, the TLS versions and the encryption algorithm are controlled using the following commands: 

```txt
config firewallvip setssl-max-version{ssl-3.0|tls-1.1|tls1-2|tls-1.3\*|client} setssl-min-version{ssl-3.0|tls-1.1\*|tls1-2|tls-1.3|client} setssl-algorithm{high\*|medium|low|custom} configssl-cipher-suites edit<priority> setcipher{TLS-AES-128-GCM-SHA256|TLS-AES-256-GCM-SHA384...} set versions {option1},{option2},... next end setssl-server-max-version[ssl-3.0|tls-1.1|tls1-2|tls-1.3|client\*} setssl-server-min-version[ssl-3.0|tls-1.1|tls1-2|tls-1.3|client\*} setssl-server-algorithm{high|medium|low|custom|client\*} configssl-server-cipher-suites edit<priority> setcipher{TLS-AES-128-GCM-SHA256|TLS-AES-256-GCM-SHA384...} set versions {option1},{option2},... next end next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/f17cf6bd979dd90da619532c4f989fd02f377935b2a95c4f2d4c8ecfd57b1fcb.jpg)


The command config ssl-cipher-suites is available only under certain conditions: 

l When set type is set to either server-load-balance or access-proxy 

l When set ssl-algorithm is set to custom 

Similarly, the command config ssl-server-cipher-suites is available only under certain conditions: 

l When set type is set to server-load-balance 

l When set ssl-mode is set to full 

l When set ssl-algorithm is set to custom 

# VoIP

For VoIP, the TLS versions and the encryption algorithm are controlled using the following commands: 

```txt
config voip profile edit <name> 
```

```txt
config sip set ssl-algorithm{high\* |medium | low} set ssl-max-version {ssl-3.0 | tls-1.0\* |tls-1.1 | tls-1.2 | tls-1.3} set ssl-min-version {ssl-3.0 | tls-1.0 |tls-1.1 | tls-1.2 | tls-1.3\*} next   
end 
```

# SSL algorithm security level

<table><tr><td>Option</td><td>Description</td></tr><tr><td>high</td><td>High encryption. Allow only AES and ChaCha.</td></tr><tr><td>medium</td><td>Medium encryption. Allow AES, ChaCha, 3DES, and RC4.</td></tr><tr><td>low</td><td>Low encryption. Allow AES, ChaCha, 3DES, RC4, and DES.</td></tr><tr><td>*custom</td><td>Custom encryption. Use ssl-server-cipher-suites to select the cipher suites that are allowed.</td></tr><tr><td>*client</td><td>Use the same encryption algorithms for both client and server sessions.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/5315183dccb577501457ec43d0c741457dbe391c9820fde8e13f4059a67b750c.jpg)


The SSL algorithm security levels marked with an asterisk $( ^ { * } )$ are not supported across different FortiOS features. 

# Other Products

The security level of communication to and from FortiOS can be managed by controlling the encryption level and ciphers used. See Encryption algorithm security level on page 3943 for more information about different levels of security. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/c26f8fd04e1b0ed360cb7cac38d1354ce21d9d446ccf270d098676d9a4e67cac.jpg)


An asterisk (*) represents the default value for each product. 

Some products that commonly interact with the FortiGate device are listed next. 

# syslog server

For syslog server, the TLS versions and the encryption algorithm are controlled using the following commands: 

```txt
config log syslogd setting set enc-algorithm{high-medium|high|low|disable\*} setssl-min-proto-version{default\*|SSLv3|TLSv1|TLSv1-1|TLSv1-2} 
```

```txt
end   
config log syslogd override-setting set enc-algorithm{high-medium|high|low|disable\*} set ssl-min-proto-version {default\* | SSLv3 | TLSv1 | TLSv1-1 | TLSv1-2}   
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/b3a58e9e65bc407b7677ebcd87a2aab2fcf5d45179949185b642b5cb6ae968d5.jpg)


The command ssl-min-proto-version set to default means that the system global setting will be followed. 

# FortiCloud

For logging to FortiCloud, the TLS versions and the encryption algorithm are controlled using the following commands: 

```txt
config log fortiguard setting set enc-algorithm{high-medium|high\*|low} set ssl-min-proto-version {default\* | SSLv3 | TLSv1 | TLSv1-1 | TLSv1-2} end 
```

# FortiAnalyzer Cloud

For FortiAnalyzer Cloud, the TLS versions and the encryption algorithm are controlled using the following commands: 

```txt
config log fortianalyzer-cloud setting
set enc-algorithm {high-medium | high* | low}
set ssl-min-proto-version {default* | SSLv3 | TLSv1 | TLSv1-1 | TLSv1-2 | TLSv1-3}
end 
```

# FortiAnalyzer

For FortiAnalyzer, the TLS versions and the encryption algorithm are controlled using the following commands: 

```txt
config log fortianalyzer setting set enc-algorithm{high-medium|high\* | low} set ssl-min-proto-version {default\* | SSLv3 | TLSv1 | TLSv1-1 | TLSv1-2 | TLSv1-3}   
end   
config log fortianalyzer override-setting set enc-algorithm{high-medium|high\* | low} set ssl-min-proto-version {default\* | SSLv3 | TLSv1 | TLSv1-1 | TLSv1-2 | TLSv1-3}   
end 
```

# FortiSandbox

For FortiSandbox, the TLS versions and the encryption algorithm are controlled using the following commands: 

```txt
config system fortisandbox
set enc-algorithm {default* | high | low}
set ssl-min-proto-version {default* | SSLv3 | TLSv1 | TLSv1-1 | TLSv1-2}
end 
```

# FortiManager

For central management, the TLS versions and the encryption algorithm are controlled using the following commands: 

```txt
config system central-management
set enc-algorithm {default | high* | low}
end 
```

# Encryption algorithm security level

<table><tr><td>Option</td><td>Description</td></tr><tr><td>*high-medium/ default</td><td>SSL communication with high and medium encryption algorithms.</td></tr><tr><td>high</td><td>SSL communication with high encryption algorithm</td></tr><tr><td>low</td><td>SSL communication with low encryption algorithms.</td></tr><tr><td>*disable</td><td>Disable SSL communication.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/772e73a177849abd007560a45d9fae2fa21fe1208d44f1b2ecacae10029e4aa9.jpg)


Encryption algorithm security levels marked with an asterisk $( ^ { * } )$ are not supported across different products. 

# Conserve mode

Each FortiGate model has a specific amount of memory that is shared by all operations. If most or all of that memory is in use, system operations can be affected in unexpected ways. To control how FortiOS functions when the available memory is very low, FortiOS enters conserve mode. This causes functions, such as antivirus scanning, to change how they operate to reduce the functionality and conserve memory without compromising security. 

Three memory thresholds can be configured: 

```txt
config system global set memory-use-threshold-extreme <integer> set memory-use-threshold-green <integer> set memory-use-threshold-red <integer> end   
memory-use-threshold- extreme <integer> The threshold at which memory usage is considered extreme and new sessions are dropped, in percent of total RAM (70 - 97, default = 95).   
memory-use-threshold- green <integer> The threshold at which memory usage forces the FortiGate to leave conserve mode, in percent of total RAM (70 - 97, default = 82).   
memory-use-threshold- red <integer> The threshold at which memory usage forces the FortiGate to enter conserve mode, in percent of total RAM (70 - 97, default = 88). 
```

# Proxy inspection in conserve mode

The FortiGate's proxy-based inspection behavior while in conserve mode is configured with the antivirus failopen command. 

```txt
config system global set av-failopen {pass | off | one-shot}   
end   
pass This is the default settings. Bypass the antivirus proxy and allow traffic to continue to its destination. Because traffic bypasses the proxy, security profiles that require the antivirus proxy are also bypassed. Security profiles that do not use the antivirus proxy continue to function normally. Use this setting when access is more important than security while the issue is resolved.   
off Force the FortiGate to stop all traffic that uses the antivirus proxy. New sessions are blocked, but active sessions continue to be processed normally unless they request more memory and are then terminated. If a security policy is configured to use antivirus scanning, then the traffic that it permits is blocked while in conserve mode. So, a policy with only IPS scanning enabled will continue normally, but a policy with both IPS and antivirus scanning is blocked because antivirus scanning requires the antivirus proxy. Use this setting when security is more important than access while the issue is resolved.   
one-shot Continue to bypass the antivirus proxy after the FortiGate is out of conserve mode, until the failopen setting is changed or the FortiGate is restarted. 
```

# Flow inspection in conserve mode

The FortiGate's flow-based inspection behavior while in conserve mode is configured with the IPS failopen command. 

```txt
configipsglobal setfail-open{enable|disable} end 
```

l When disabled (default), the IPS engine drops all new sessions that require flow-based inspection. 

l When enabled, the IPS engine does not perform any scans and allows new packets. 

# Diagnostics

When in conserve mode, FortiOS generates conserve mode log messages and SNMP traps, and a conserve mode banner is shown in the GUI. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/acf7053cfe9972b3d4580a2bd258ed09cada3596d827ecd4ac2cc63f9e1e7790.jpg)



To view current information about memory conservation status:


```markdown
# diagnose hardware sysinfo conserve  
memory conserve mode: on  
total RAM: 997 MB  
memory used: 735 MB 73% of total RAM  
memory freeable: 173 MB 17% of total RAM  
memory used + freeable threshold extreme: 947 MB 95% of total RAM  
memory used threshold red: 877 MB 88% of total RAM  
memory used threshold green: 817 MB 82% of total RAM 
```

# To view logs:

1. Go to Log & Report $>$ System Events in the GUI. 

2. If historical FortiView is enabled, select the Logs tab. 

3. If the GUI is unresponsive due to high memory usage, making the logs inaccessible, they can be viewed in the CLI: 

```txt
execute log filter category 1 # execute log display 
```

```html
1: date=2022-11-02 time=16:58:37 eventtime=1667433517502192693 tz=-0700" logid="0100022011" type="event" subtype="system" level="critical" vd="root" logdesc="Memory conserve mode entered" service="kernel" conserve="on" total=997 MB used=707 MB red="877 MB" green="698 MB" msg="Kernel enters memory conserve mode 
```


To view the crash log in the CLI:


```txt
diagnose debug crashlog read 
```

1: 2022-10-27 14:22:36 service $=$ kernel conserve=on total="997 MB" used="720 MB" red="877 MB" 

2: 2022-10-27 14:22:36 green $=$ "817 MB" msg $\left. \vert = \right.$ "Kernel enters memory conserve mode" 

# Using APIs

Administrators can use API calls to a FortiGate to: 

l Retrieve, create, update, and delete configuration settings 

l Retrieve system logs and statistics 

l Perform basic administrative actions, such as a reboot or shut down through programming scripts. 

# Token-based authentication

FortiGate supports only token-based authentication for API calls. Token-based authentication requires the administrator to generate a token, which is then included in each API request for authentication. A token is automatically generated when a new API administrator is created in FortiOS. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/24b6c9d86afd01e5a09170d391b68d223190a2e8fd4d31b4abd8d599958217f9.jpg)


Once the API administrator is created and the token displays, there is no way for the FortiGate to provide this token again. Ensure you record the token, and store it in a safe location; otherwise, you will have to generate a new token. 

# Creating the API administrator and generating the API token

When creating an API administrator, it is best practice to provide this account (and the associated token) with the minimum permissions required to complete the function. For example, if you only plan to use API calls to retrieve statistics or information from the FortiGate, the account should have read permissions. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/bf70058ee1d4413313b4fc58be8c6db15f145375cb63aef9dc75b6a25240bf29.jpg)


The API administrator account used in this topic's examples has full permissions strictly to illustrate various call types and does not adhere to the preceding recommendation. 

See REST API administrator on page 3430 for detailed steps to create a REST API administrator. 

# Best Practices

# Using API tokens with a request header

The API token can be included in any REST API request in either the request header or URL parameter. For added security, it is strongly recommended to use API tokens in the request header or transition your applications to include the API token in the request header instead of the URL parameter. 

To pass the API token in the request header, the user needs to explicitly add the following field to the request header: 

Authorization: Bearer <YOUR-API-TOKEN> 

If the API token must be added to the URL query parameter, then enable the following global setting: 

```txt
config system global set rest-api-key-uri-query enable end 
```

# Configuring security options when creating a REST API administrator

In addition to using API tokens in the request header, for added security when creating a new REST API administrator, one or more of the following fields should be configured, listed in order of configuration difficulty from easy to difficult: 

# l Trusted Hosts

To ensure that only trusted hosts/subnets can access the FortiGate REST API, you should configure the Trusted Hosts field when creating a new REST API administrator. You need your Source Address to create the trusted host. 

# l CORS Allow Origin

Cross Origin Resource Sharing (CORS) allows third-party web apps to make API requests to the FortiGate using the token. For this field, specify the Access-Control-Allow-Origin on API responses. If possible, avoid using ‘*’. 

# l PKI Group

Configure a PKI group to enable peer authentication using certificate matching, which provides an extra layer of security. Both the client certificate and token must match to be granted access to the API. The PKI group is typically specified as the name of a peer group defined under config user group which has PKI members. See Configuring a PKI user on page 3378 for details. 

# Configuring token expiry

It is possible and a good practice to configure an expiry time for an access token. To do this, after a REST API administrator is created, use the following execute command to regenerate the API token and specify an expiry time from 1 - 10080 minutes: 

```txt
execute api-user generate-key <API username> [expiry in minutes] 
```

# Making an API call to retrieve information from the FortiGate

The newly created API token is used to query the FortiGate for all firewall addresses. Many applications can be used for this query; this example uses the curl and Postman clients to demonstrate the functionality. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/b9d16c97e992721ffc11208bc32ce18c03d559f7c5cb63c6bec6ca77d85e9b36.jpg)


To ensure maximum security when using API tokens, HTTPS is enforced. HTTP cannot be used. 

Replace the placeholders below with values for your FortiGate: 

l <FortiGate_address> is the IP address or hostname of your FortiGate as well as the HTTPS port number (default $= 4 4 3$ and does not need to be explicitly specified). 

l <API-TOKEN> is the token you generated. 

# General API call

One of the simplest API calls is api/v2/cmdb/firewall/address, which returns all information about all firewall addresses. 

# To make a general API call using curl:

```shell
curl --insecure \
-H "Accept: application/json" \
-H "Authorization: Bearer <API-TOKEN>" https://<FortiGate_address>/api/v2/cmdb/firewall/address 
```

The backslash (\) allows for multiline commands in curl. You can choose to enter the backslashes or enter the commands into a single wrapping line. 

# To make a general API call using Postman:

1. Open the Postman client. 

2. Go to Settings $>$ General and turn off SSL certificate verification. 

3. Click on New and select HTTP 

4. In the new request, click on the Authorization tab, select Type as Bearer Token and enter <YOUR-API-TOKEN> in the Token field. 

5. Enter a URL like the one below: 

```txt
https://<YOUR-FORTIGATE-ADDRESS>/api/v2/cmdb/firewall/address 
```

6. Click Send. 

# Results of the general API call:

curl and Postman display the output similar to the following (output shortened for brevity): 

```json
{
"http_method": "GET",
"size": 17,
"limitReached": false,
"matched_count": 17,
"nextidx": 16,
"revision": "bd002ee1735120907182831e7528dc8b",
"results": [
    "name": "EMS_ALL_UNKNOWNCLIENTS",
    "q_origin_key": "EMS_ALL_UNKNOWNCLIENTS",
    "uuid": "*******-****-****-****-**********"
    "type": "dynamic",
} 
```

```javascript
"route-tag": 0, "sub-type": "ems-tag", "clearpass-spt": "unknown", "macaddr": [], "country": "", "cache-ttl": 0, "sdn": "", "fsso-group": [], "interface": "", "obj-tag": "", "obj-type": "ip", "tag-detection-level": "", "tag-type": "", "dirty": "clean", "hw-vendor": "", "hw-model": "", "os": "", "sw-version": "", "comment": "", "associated-interface": "", "color": 0, "filter": "", "sdn-addr-type": "private", "node-ip-only": "disable", "obj-id": "", "list": [], "tagging": [], "allow-routing": "disable", "fabric-object": "disable" }, { "name": "EMS_ALL_UNMANAGEABLECLIENTS", "q_origin_key": "EMS_ALL_UNMANAGEABLECLIENTS", "uuid": ""***-***-***-**********", 
```

# Formatting an API call

Since a general API call for address objects returns a large amount of information, it may be beneficial to format the API call to display certain information using the format parameter. In this example, the format parameter is used to display the name and comment for each firewall address. 

# To use the format parameter in an API call using curl:

```shell
curl --insecure \
-H "Accept: application/json" \
-H "Authorization: Bearer <API-TOKEN>" https://<FortiGate_address>/api/v2/cmdb/firewall/address?format="name|comment" 
```

The backslash (\) allows for multiline commands in curl. You can choose to enter the backslashes or enter the commands into a single wrapping line. 

# To use the format parameter in an API call using Postman:

1. Open the Postman client. 

2. Go to Settings $>$ General and turn off SSL certificate verification. 

3. Click on New and select HTTP 

4. In the new request, click on the Authorization tab, select Type as Bearer Token and enter <YOUR-API-TOKEN> in the Token field. 

5. Enter a URL like the one below: 

https://<FortiGate_address>/api/v2/cmdb/firewall/address/? format=name|comment. 

6. Click Send. 

# Results of the formatted API call:

curl and Postman display the output similar to the following (output shortened for brevity): 

```json
{
"http_method": "GET",
"size": 17,
"limitReached": false,
"matched_count": 17,
"nextidx": 16,
"revision": "bd002ee1735120907182831e7528dc8b",
"results": [
    "name": "EMS_ALL_UNKNOWNCLIENTS",
    "q_origin_key": "EMS_ALL_UNKNOWNCLIENTS",
    "comment": ""
],
{
    "name": "EMS_ALL_UNMANAGEABLECLIENTS",
    "q_origin_key": "EMS_ALL_UNMANAGEABLECLIENTS",
    "comment": ""
},
{
    "name": "FABRIC_DEVICE",
    "q_origin_key": "FABRIC_DEVICE",
    "comment": "IPv4 addresses of Fabric Devices."
}, 
```

# Filtering an API call

The filter parameter can be used to specify a field and a keyword to limit what results match and are returned by a call. In this example, the preceding call is used with a filter to return only names and comments for address objects with the word Sales in the name. 

# To use the filter parameter in an API call using curl:

```shell
curl --insecure \
-H "Accept: application/json" \
-H "Authorization: Bearer <API-TOKEN>" https://<FortiGate_address>/api/v2/cmdb/firewall/address?format="name|comment&filter=name@SSLVPN" 
```

The backslash (\) allows for multiline commands in curl. You can choose to enter the backslashes or enter the commands into a single wrapping line. 

# To use the filter parameter in an API call using Postman:

1. Open the Postman client. 

2. Go to Settings $>$ General and turn off SSL certificate verification. 

3. Click on New and select HTTP 

4. In the new request, click on the Authorization tab, select Type as Bearer Token and enter <YOUR-API-TOKEN> in the Token field. 

5. Enter a URL like the one below: 

```txt
https://<FortiGate_address>/api/v2/cmdb/firewall/address/?format=name|comment&filter=name=@SSLVPN. 
```

6. Click Send. 

# Results of the formatted API call:

curl and Postman display the output similar to the following (output shortened for brevity): 

```json
{
    "http_method": "GET",
    "size": 17,
    "limit Reached": false,
    "matched_count": 1,
    "next_idx": 5,
    "revision": "bd002ee1735120907182831e7528dc8b",
    "results": [
        "name": "SSLVPN_TUNNEL_ADDR1",
        "q_origin_key": "SSLVPN_TUNNEL_ADDR1",
        "comment": ""
    ],
    "vdom": "root",
    "path": "firewall",
    "name": "address",
    "status": "success",
    "http_status": 200,
    "serial": "*",
    "version": "*",
    "build":*****
} 
```

For a complete list of API calls, see the Fortinet Development Network (FNDN). A subscription is required to access the FNDN. 

# Configuration backups and reset

Once you successfully configure the FortiGate, it is extremely important that you back up the configuration. In some cases, you may need to reset the FortiGate to factory defaults or perform a TFTP upload of the firmware, which will erase the existing configuration. In these instances, the configuration on the device must be recreated, unless a backup can be used to restore it. 

You can use the GUI or CLI to back up the configuration in FortiOS or YAML format. You have the option to save the configuration file in FortiOS format to various locations including the local PC, USB key, FTP, and TFTP server. FTP and TFTP are only configurable through the CLI. In YAML format, configuration files can be backed up or restored on an FTP or TFTP server through the CLI. 

This topic includes the following information: 

l Backing up and restoring configurations from the GUI on page 3952 

l Backing up and restoring configurations from the CLI on page 3955 

l Configuration revision on page 3959 

l Restore factory defaults on page 3961 

l Secure file copy on page 3961 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/bcbb5af448ea22c6fee7616d7e1efff6033c147d734820c0a6f3fe989199f30e.jpg)


Administrators can back up a configuration file when using an admin profile with access permissions for System set to Read/Write. Therefore, administrators using admin profiles with access permissions for System set to Read cannot back up a config file from the FortiGate or through SCP. 

For more granularity within the admin profile, set access permission for System to Custom to access additional fields. When System is set to Custom, the Administrator Users field dictates whether the config file can be backed up in the GUI. Whereas the Configuration field dictates whether the config file can be backed up in the CLI. 

# Backing up and restoring configurations from the GUI

Configurations can be backed up using the GUI to your PC or a USB disk. 

<table><tr><td>Field</td><td>Description</td></tr><tr><td>Scope</td><td>When the FortiGate is in multi-vdom mode and a user is logged in as a global administrator.</td></tr><tr><td>Backup to</td><td>You can choose where to save the configuration backup file.
• Local PC: Save the configuration file to your PC.
• USB Disk: Save the configuration file to an external USB disk. This option is not available if there is no USB drive inserted in the USB</td></tr><tr><td></td><td>port.</td></tr><tr><td></td><td>You can also back up to FortiManager using the CLI.</td></tr><tr><td>File format</td><td>The configuration file can be saved in FortiOS or YAML format.</td></tr><tr><td>Password mask</td><td>Use password masking when sending a configuration file to a third party. When password masking is enabled, passwords and secrets will be replaced in the configuration file with FortinetPasswordMask.</td></tr><tr><td>Encryption</td><td>Enable Encryption to encrypt the configuration file. A configuration file cannot be restored on the FortiGate without a set password.Encryption is performed using AES-GCM algorithm.</td></tr></table>

# To back up the configuration in FortiOS format using the GUI:

1. Click on the user name in the upper right-hand corner of the screen and select Configuration $>$ Backup. 

2. Direct the backup to your Local PC or to a USB Disk. 

The USB Disk option will not be available if no USB drive is inserted in the USB port. You can also backup to the FortiManager using the CLI. 

3. If VDOMs are enabled, indicate whether the scope of the backup is the entire FortiGate configuration (Global) or only a specific VDOM configuration (VDOM). 

If backing up a VDOM configuration, select the VDOM name from the list. 

4. Enable Encryption. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/9c9716bfb9755ee70f6d1c1fe2c529f4df70ff2fca791fb436489fd47b179380.jpg)


This is recommended to secure your backup configurations and prevent unauthorized parties from reloading your configuration. 

5. Enter a password, and enter it again to confirm it. This password will be required to restore the configuration. 

6. Click OK. 

7. When prompted, select a location on the PC or USB disk to save the configuration file. The configuration file will have a .conf extension. 

# To back up the configuration in YAML format using the GUI:

1. Click on the user name in the upper right-hand corner of the screen and select Configuration $>$ Backup. 

2. Direct the backup to your Local PC or to a USB Disk. 

3. Select YAML for the File format. 

4. Click OK. 

When backing up a configuration that will be shared with a third party, such as Fortinet Inc. Support, passwords and secrets should be obfuscated from the configuration to avoid information being unintentionally leaked. Password masking can be completed in the Backup System Configuration page and in the CLI. When password masking is enabled, passwords and secrets will be replaced in the configuration file with FortinetPasswordMask. 

# To mask passwords in the GUI:

1. Click on the username in the upper right-hand corner of the screen and select Configuration $>$ Backup. 

2. Select YAML as the File format. 

3. Enable Password mask. A warning message is displayed. 

Backup System Configuration 

Backup to 

File format 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/2b1dbaf50f9b980c528d05d9f99966168ef9827c46a2f18b34dbc465fc6c398b.jpg)


ocal PCUSB Disk 

FortiOs 

Password mask 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/167b18248ce56b53ba18bf2ab4cfbd30904778dff003e1bc280dc0f0738bc4cc.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/4706ceaa050828c039cb5cc79472f74641a65e838a78fb4130a97ab4a8f41a00.jpg)


Encryption O 

OK 

Cancel 

4. Click OK. The configuration file is saved to your computer with passwords and secrets obfuscated. 

The following is an example of output with password masking enabled: 

```txt
config system admin  
edit "1"  
set accprofile "prof_admin"  
set vdom "root"  
set password FortinetPasswordMask  
next  
end  
config vpn ipsec phase1-interface  
edit "vpn-1"  
set interface "port1"  
set peertype any  
set net-device disable  
set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1  
set comments "VPN: vpn-1 (Created by VPN wizard)"  
set wizard-type static-fortigate  
set remote-gw 172.16.200.55  
set psksecret FortinetPasswordMask  
next  
end  
config wireless-controller vap  
edit "ssid-1"  
set passphrase FortinetPasswordMask  
set schedule "always"  
next  
end 
```

# Restoring configuration files from the GUI

Configuration files can be used to restore the FortiGate to a previous configuration in the Restore System Configuration page. 

# To restore the FortiGate configuration using the GUI:

1. Click on the user name in the upper right-hand corner of the screen and select Configuration $>$ Restore. 

2. Identify the source of the configuration file to be restored: your Local PC or a USB Disk. The USB Disk option will not be available if no USB drive is inserted in the USB port. You can restore from the FortiManager using the CLI. 

3. Click Upload, locate the configuration file, and click Open. 

4. Enter the password if required. 

5. Click OK. 

When restoring a configuration file that has password masking enabled, obfuscated passwords and secrets will be restored with the password mask. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/bd1120c517d0012ac3220682a8ed1876d187f80148999511ff1e6254e2fdcc04.jpg)


Restoring the FortiGate with a configuration with passwords obfuscated is not recommended. 

# To restore an obfuscated YAML configuration using the GUI:

1. Click on the user name in the upper right-hand corner of the screen and select Configuration $>$ Restore. 

2. Click Upload. The File Explorer is displayed. 

3. Navigate to the configuration file and click Open. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/615e3424f04668902809a8e8685f3d1d958d155e7f88cf8003edb62e1e9b11cb.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/465cdaa6296e3f4328d9096b870ab26f56c38ab746a430b30737e78c247a1b68.jpg)


4. (Optional) Enter the file password in the Password field. 

5. Click OK. The Confirm pane is displayed with a warning. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/739b40bf181e54d068db3d0e5450ea69af72b705557ff0999b0ee005cd867c49.jpg)


6. Toggle the acknowledgment. 

7. Click OK. 

# Backing up and restoring configurations from the CLI

Configuration backups in the CLI are performed using the execute backup commands and can be backed up in FortiOS and YAML format. 

Configuration files can be backed up to various locations depending on the command: 

l flash: Backup the configuration file to the flash drive. 

l ftp: Backup the configuration file to an FTP server. 

l management-station: Backup the configuration file to a management station, such as FortiManager or FortiGate Cloud. 

l sftp: Backup the configuration file to a SFTP server. 

l tftp: Backup the configuration file to a TFTP server. 

l usb: Backup the configuration file to an external USB drive. 

l usb-mode: Backup the configuration file for USB mode. 

<table><tr><td>Command</td><td>Description</td></tr><tr><td># execute backup config</td><td>Back up the configuration in FortiOS format.
Backup your configuration file to:
· flash
· ftp
· management-station
· sftp
· tftp
· usb
· usb-mode</td></tr><tr><td># execute backup full-config</td><td>Backup the configuration, including backups of default configuration settings.
Backup your configuration file to:
· ftp
· sftp
· tftp
· usb
· usb-mode</td></tr><tr><td># execute backup yaml-config</td><td>Backup the configuration in YAML format.
Backup your configuration file to:
· ftp
· tftp</td></tr><tr><td># execute backup obfuscated-config</td><td>Backup the configuration with passwords and secrets obfuscated.
Backup your configuration file to:
· ftp
· management-station
· sftp
· tftp
· usb</td></tr><tr><td># execute backup obfuscated-full-config</td><td>Backup the configuration (including default configuration settings) with passwords and secrets obfuscated.
Backup your configuration file to:
· ftp</td></tr><tr><td></td><td>sftp</td></tr><tr><td></td><td>tftp</td></tr><tr><td></td><td>usb</td></tr><tr><td># execute backup obfuscated-yaml-config</td><td>Backup the configuration in YAML format with passwords and secrets obfuscated.</td></tr><tr><td></td><td>Backup your configuration file to:</td></tr><tr><td></td><td>ftp</td></tr><tr><td></td><td>tftp</td></tr></table>

# To back up the configuration in FortiOS format using the CLI:

For FTP, note that port number, username are optional depending on the FTP site: 

```txt
# execute backup config ftp <backup Filename> <ftp_server>[<ftp_port>] [<user_name>] [<password>]  
[<backup_password>] 
```

or for TFTP: 

```elixir
execute backup config tftp <backup Filename> <tftp_servers> [<backup_password>] 
```

or for SFTP: 

```txt
# execute backup config sftp <backup Filename> <sftp_server>[<:sftp_port>] <user> <password>[<backup_password>] 
```

or: 

```txt
execute backup config management-station <comment> 
```

or: 

```elixir
execute backup config usb <backupFilename> [<backup_password>] 
```

Use the same commands to backup a VDOM configuration by first entering the commands: 

```txt
config vdom edit <vdom_name> 
```

See Backing up and restoring configurations in multi-VDOM mode on page 3557 for more information. 

When backing up a configuration in YAML format, if it is not already specified in the file name, .yaml will be appended to the end. For example, if the file name entered is 301E.conf, the name will become 301E.conf.yaml after the configuration is backed up. 

# To back up the configuration in YAML format using the CLI:

```txt
execute backup yaml-config {ftp | tftp} <filename> <server> [username] [password] 
```

For example: 

```txt
execute backup yaml-config tftp 301E.conf 172.16.200.55 Please wait... The suffix '.yaml' will be appended to the filename if user does not add it specifically. Connect to tftp server 172.16.200.55 ... # Send config file to tftp server OK. 
```

Configuration files can be configured with obfuscated passwords and secrets to not unintentionally leak information when sharing configuration files with third parties. 

# To mask passwords in a configuration backup in the CLI:

```typescript
execute backup obfuscated-config {ftp | management-station | sftp | tftp | usb} 
```

# To mask passwords in the full configuration backup in the CLI:

```typescript
execute backup obfuscated-full-config {ftp | sftp | tftp | usb} 
```

# To mask passwords in a configuration backup with YAML formatting in the CLI:

```txt
execute backup obfuscated-yaml-config {ftp | tftp} 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/2d2bfd43e811b97f12ad50f1dd10db77f1a48127ba373a462b2e101fb340c921.jpg)


If a configuration is being backed up on a server, server information must be included with the command. Other information that may be required with an execute backup command includes file names, passwords, and comments. 

# Restoring configuration files from the CLI

Configuration files can be used to restore the FortiGate using the CLI. 

<table><tr><td>Command</td><td>Description</td></tr><tr><td># execute restore config</td><td>Restore a configuration that is in FortiOS or YAML format. The file format is automatically detected when it is being restored.Configurations can be loaded from:flash: Load the configuration file from flash to firewall.ftp: Load the configuration file from an FTP server.management-station: Load the configuration from a management station.tftp: Load the configuration from from a TFTP server.usb: Load the configuration file from an external USB disk to firewall.usb-mode: Load the configuration file from an external USB disk and reboot.</td></tr></table>

# To restore the FortiGate configuration using the CLI:

For FTP, note that port number, username are optional depending on the FTP site: 

```txt
# execute restore config ftp <backup Filename> <ftp_server>[<:port>] [<user_name>] [<password>] 
[<backup_password>]  
or for TFTP:  
# execute restore config tftp <backup Filename> <ftp_server> [<backup_password>]  
For restoring the configuration from FortiManager or FortiGate Cloud:  
# execute restore config management-station normal <revision ID>  
or:  
# execute restore config usb <backup Filename> [<backup_password>] 
```

The FortiGate will load the configuration file and restart. Once the restart has completed, verify that the configuration has been restored. 

# Troubleshooting

When restoring a configuration, errors may occur, but the solutions are usually straightforward. 

<table><tr><td>Error message</td><td>Reason and Solution</td></tr><tr><td>Configuration file error</td><td>This error occurs when attempting to upload a configuration file that is incompatible with the device. This may be due to the configuration file being for a different model or being saved from a different version of firmware.
Solution: Upload a configuration file that is for the correct model of FortiGate device and the correct version of the firmware.</td></tr><tr><td>Invalid password</td><td>When the configuration file is saved, it can be protected by a password. The password entered during the upload process is not matching the one associated with the configuration file.
Solution: Use the correct password if the file is password protected.</td></tr></table>

# Configuration revision

You can manage multiple versions of configuration files on models that have a 512MB flash memory and higher. Revision control requires either a configured central management server or the local hard drive, if your FortiGate has this feature. Typically, configuration backup to local drive is not available on lower-end models. 

# Central management server

The central management server can either be a FortiManager unit or FortiGate Cloud. 

If central management is not configured on your FortiGate, a message appears instructing you to either enable central management, or obtain a valid license. 

# To enable central management from the GUI:

1. Go to Security Fabric $>$ Fabric Connectors and double-click the Central Management card. 

2. Set the Status to Enabled and select a Type. 

3. Click OK. 

# To enable central management from the CLI:

```txt
config system central-management set type {fortimanager | fortiguard} set mode backup set fmg <IP address>   
end 
```

# To backup to the management server:

```txt
execute backup config management-station <comment> 
```

# To view a backed up revision:

```txt
execute restore config management-station normal 0 
```

# To restore a backed up revision:

```txt
execute restore config management-station normal <revision ID> 
```

# Backing up to a local disk

When revision control is enabled on your FortiGate unit, and configuration backups have been made, a list of saved revisions of those backed-up configurations appears. 

Configuration backup occurs by default with firmware upgrades but can also be configured to occur every time you log out. 

# To configure configuration backup when logging out:

```txt
config system global set revision-backup-on-login enable end 
```

# To manually force backup:

```txt
execute backup config flash <comment> 
```

Configuration revisions are viewed by clicking on the user name in the upper right-hand corner of the screen and selecting Configuration $>$ Revisions. 

To view a list of revisions backed up to the disk from the CLI: 

```txt
execute revision list config 
```

To restore a configuration from the CLI: 

```txt
execute restore config flash <revision ID> 
```

# Restore factory defaults

There may be a need to reset the FortiGate to its original defaults; for example, to begin with a fresh configuration. There are two options when restoring factory defaults: 

<table><tr><td># execute factoryreset</td><td>Reset the device to factory default configuration.
The firmware version and antivirus and IPS attack definitions are not changed.</td></tr><tr><td># execute factoryreset2</td><td>Reset to factory default configuration without losing management access to the FortiGate.
Interface and VDOM configurations, as well as the firmware version and antivirus and IPS attack definitions, are not changed.</td></tr></table>

# Secure file copy

You can also back up and restore your configuration using Secure File Copy (SCP). See How to download a FortiGate configuration file and upload firmware file using secure file copy (SCP). 

You enable SCP support using the following command: 

```txt
config system global set admin-scp enable end 
```

For more information about this command and about SCP support, see config system global. 

# Fortinet Support Tool for capturing incidents

The Fortinet Support Tool application is used to capture real-time debugging information through a REST API key generated directly on the FortiGate device. It can be installed on Windows from the Microsoft Store and on macOS from the App store. 

The program can run in the background for up to 48 hours. This increases the likelihood that it is active during an incident, allowing administrators to gather comprehensive logs and ensuring faster and more efficient troubleshooting. 

# To install the Fortinet Support Tool:

1. Open the Microsoft Store or the App Store. 

2. Search for Fortinet Support Tool. 

3. Install the tool. 

# To generate a support tool key:

1. In the FortiOS GUI, select Generate Support Tool Key. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/118da0d5d40a8f7cf8ef1094f3a21c269b0cc694201b7de6aa2990fa497bc918.jpg)


2. Configure the Connect to (IP/FQDN), Protocol, and Port, and set when the key will expire.. 

# Generate Support Tool Key

Connect to 

10.1.1.11 

Protocol 

HTTPS 

HTTP 

Port 

443 

Expire in 

3 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/9b0bef13f3bf834810e2da5b1d2434c3cd3fa68ea68289a7e57c7e2651ba7cd7.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/2101ef5c951e3d9e33a85c476a85dc67b7a70cfa16159be53c33a74452ae74be.jpg)


days 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/812e9694403e4223112731c1e81c3bd1102aba4a7fd9792e9f460ffde451d252.jpg)


Restrict login to trusted hosts 

Trusted hosts 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/d34ccb8363c26995748ff0a6afed0d487c6ef172d15b257bed36d709bbad8723.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/bb684a1cd4f9dbb0e79407da3581f0dc33efff51c9fbca604e0e7e47ef2e680c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/b298f67097f1f3bf1b19b200488d7625bf7d569e14ceecff9a4b61ce8313ea2d.jpg)


Generate key 

Close 

Generate an access key that can be used by the Fortinet Support Tool application for temporary read-only APl access to the FortiGate.The application will use this access key to capture debug information over a period of time to assist Fortinet support and development teams. 

A REST APl admin named 

"fortinet_support_tool_access" will be created/updated.To immediately revoke access,delete this admin under System > Administrators. 

The Fortinet Support Tool will attempt to connect to this device using the specified IP/FQDN, protocol, and port. 

3. Optionally, configure trusted hosts. 

4. Click Generate key. 

Generate Support Tool Key 

This is the only place this key willbe provided. Copyit to your clipboard and enter it into the Fortinet Support Tool application for temporary read-onlyAPlaccess tothis FortiGate. Only provide this key to trusted parties. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/a09486c0525c98e57a639e38d9a64ec6cedfb34f8c1ae48422b7e1112283e407.jpg)


Generate an access key that can be used by the Fortinet Support Toolapplication for temporary read-only APl access to the FortiGate.The application willuse this access key to capture debug information over a period of time to assist Fortinet support and development teams. 

AREST APl admin named 

"fortinet_support_tool_access"will be created/updated.To immediately revoke access,delete this admin under System > Administrators. 

5. Copy the generated key, then click Close. 

# To create a new capture:

1. Open the Fortinet Support Tool and go to the capture tab. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/1fdc0d187a89f5d204719e64aa5f71a6a2d38ccfd867c375bb65e68ef4a014bb.jpg)


2. Paste the generated key into the field. The connection will start to be established immediately. You can also select Recent devices to try to reconnected to a previously used device. 

3. Select the scenario to analyze. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/4575835fcb9d4cd556bd4726554f6b99f869429780c0c517e8c623dfe6cee170.jpg)


The user interface can only be captured using the Fortinet Support Tool Chrome extension. 

4. Select the daemons to collect logs and apply filters as needed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/d4b0173bcd7e035297260c313e27a895813b3026d280e0f78a3ea270b5fa0838.jpg)


5. Specify the file name and length of the capture. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/63afb689edefb4e7c3380a00bac659921ae87f26ce5443d651306a184a818c22.jpg)


6. Click Start capture. 

7. After the capture completes, or is manually stopped, save the capture file to the computer. 

# To view a capture:

# 1. Click Select capture file to get started.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/9add5ae1f4f3ca3a432f70766a4c80ddf50194f87c78a82e02e7ce5948a5240d.jpg)


You can also select Recently viewed to review a previously opened capture. 

# 2. Select a capture file with the extensions .fgtcapture, .ftntguicap, or .ftntcap for review.

# When playing .fgtcapture or .ftntguicap files:

l Top-left section: Video frame 

l Bottom-left section: Resource chart 

l Right section: Tabs including: 

l Summary 

l Device Info (Config, Crash log, Licenses, Table size, Profiling) 

l Client Info 

l Logs 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/9eec33e8a8153908e3b9d8e3e5871de496e78240c5981d61f4569deab9f9fb3a.jpg)


# When playing .ftntcap files:

l Left section: Three resource charts 

l Right section: Tabs including: 

l Summary 

l Device Info (General [Config, Crash log, Table size, Profiling], CLI diagnostics [System, Hardware, Filesystem, HA, Session, Update], REST API responses) 

l Logs 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/a88f7bb3564d13fb6cc2be73527a2ed846138556eb7b43410ef654fadabc4f21.jpg)


# To configure the Fortinet Support Tool general settings:

# 1. Go to the Settings tab.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/8db08f412d21659ba66405bbedd6ea57e5a896d3a79a283d3c7e568a502451e3.jpg)


# 2. Adjust the Theme to Dark or Light (default).

3. Configure whether or not the application window is automatically maximized when viewing a capture file. 

4. Click Clear all application data to clear all of the application data, such as recent devices or captures. 

# Fortinet Security Fabric

The Fortinet Security Fabric provides an intelligent architecture that interconnects discrete security solutions into an integrated whole to detect, monitor, block, and remediate attacks across the entire attack surface. It delivers broad protection and visibility into every network segment and device, be they hardware, virtual, or cloud based. 

l The physical topology view shows all connected devices, including access layer devices. The logical topology view shows information about the interfaces that each device is connected to. 


* FortiAnalyzer or Cloud Logging is a required component for the Security Fabric. Either FortiAnalyzer, FortiAnalyzer Cloud, or FortiGate Cloud can be used to meet this requirement. 


l Security rating checks analyze the Security Fabric deployment to identify potential vulnerabilities and highlight best practices to improve the network configuration, deploy new hardware and software, and increase visibility and control of the network. 

l Fabric connectors provide integration with multiple SDN, cloud, and partner technology platforms to automate the process of managing dynamic security updates without manual intervention. 

l Automation pairs an event trigger with one or more actions to monitor the network and take the designated actions automatically when the Security Fabric detects a threat. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/d304374f6cf54625e858264e5638ef34084c7db27cf378f7a364d3d4e1a84c01.jpg)


As part of improvements to reducing memory usage, FortiGate models with 2 GB RAM can authorize up to five devices when serving as a Fabric root. 

The affected models are the FortiGate 40F, 50G, and 60F series devices and their variants. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/2a6525619517d594ec5c3a9a93561f51a4726d58371e144d93bd44bab626ecb1.jpg)


A maximum of 35 downstream FortiGates is recommended. 

# Components

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/a6bcaf6cb260b62dcfcc5890a2892c0e16061bcfd1b08295593b3c3587d83954.jpg)


As part of improvements to reducing memory usage, FortiGate models with 2 GB RAM can authorize up to five devices when serving as a Fabric root. 

The affected models are the FortiGate 40F, 50G, and 60F series devices and their variants. 

The Fortinet Security Fabric consists of different components that work together to secure you network. 

The following devices are required to create a Security Fabric: 

<table><tr><td>Device</td><td>Description</td></tr><tr><td>FortiGate</td><td>FortiGates are the core of the Security Fabric and can have one of the following roles:</td></tr><tr><td></td><td>Root: the root FortiGate is the main component in the Security Fabric. It is typically located on the edge of the network and connects the internal devices and networks to the internet through your ISP. From the root FortiGate, you can see information about the entire Security Fabric on the Physical and Logical Topology pages in the GUI.
Downstream: after a root FortiGate is installed, all other FortiGate devices in the Security Fabric act as Internal Segmentation Firewalls (ISFWs), located at strategic points in your internal network, rather than on the network edge. This allows extra security measures to be taken around key network components, such as servers that contain valuable intellectual property. ISFW FortiGates create network visibility by sending traffic and information about the devices that are connected to them to the root FortiGate.
A maximum of 35 downstream FortiGates is recommended.
See Configuring the root FortiGate and downstream FortiGates on page 3974 for more information about adding FortiGate devices in the Security Fabric.
FortiGate documentation: https://docs.fortinet.com/product/fortigate</td></tr><tr><td>FortiAnalyzer*</td><td>FortiAnalyzer gives you increased visibility into your network, centralized monitoring, and awareness of threats, events, and network activity by collecting and correlating logs from all Security Fabric devices. This gives you a deeper and more comprehensive view across the entire Security Fabric.
See Configuring FortiAnalyzer on page 3984 for more information about adding FortiAnalyzer devices in the Security Fabric.
FortiAnalyzer documentation: https://docs.fortinet.com/product/fortianalyzer</td></tr><tr><td>Cloud Logging*</td><td>There are two options for cloud logging: FortiAnalyzer Cloud and FortiGate Cloud. Either can be used to enable the Security Fabric root device; however, if using FortiGate Cloud, all downstream devices must belong to the same FortiCloud account.
See Configuring cloud logging on page 3986 for more information about configuring a Security Fabric with FortiGate Cloud.
FortiGate Cloud documentation: https://docs.fortinet.com/product/fortigate-cloud</td></tr></table>


The following devices are recommended: 


<table><tr><td>Device</td><td>Description</td></tr><tr><td>FortiClient</td><td>FortiClient adds endpoint control to devices that are located in the Security Fabric, allowing only traffic from compliant devices to flow through the FortiGate. FortiClient compliance profiles are applied by the first FortiGate that a device's traffic flows through. Device registration and on-net status information for a device that is running FortiClient appears only on the FortiGate that applies the FortiClient profile to that device. FortiClient documentation: https://docs.fortinet.com/product/forticlient</td></tr><tr><td>FortiClient EMS</td><td>FortiClient EMS is used in the Security Fabric to provide visibility across your network, securely share information, and assign security profiles to endpoints. See Configuring FortiClient EMS on page 3995 for more information about adding FortiClient EMS devices in the Security Fabric.FortiClient EMS documentation: https://docs.fortinet.com/product/forticlient</td></tr><tr><td>FortiAP</td><td>Add FortiAP devices to extend the Security Fabric to your wireless devices. Devices connected to a FortiAP appear in the Physical and Logical Topology pages in the Security Fabric menu.See Configuring LAN edge devices on page 4020 for more information about adding FortiAP devices in the Security Fabric.FortiAP documentation: https://docs.fortinet.com/product/fortiap</td></tr><tr><td>FortiSwitch</td><td>A FortiSwitch can be added to the Security Fabric when it is managed by a FortiGate that is in the Security Fabric with the FortiLink protocol, and connected to an interface with Security Fabric Connection enabled. FortiSwitch ports to become logical extensions of the FortiGate.Devices connected to the FortiSwitch appear in the Physical and Logical Topology pages in the Security Fabric menu, and security features, such as FortiClient compliance profiles, are applied to them.See Configuring LAN edge devices on page 4020 for more information about adding FortiSwitch devices in the Security Fabric.FortiSwitch documentation: https://docs.fortinet.com/product/fortiswitch</td></tr><tr><td>FortiExtender</td><td>FortiExtender cellular gateways provide ultra-fast LTE and 5G wireless to connect and scale any WAN edge.See Configuring LAN edge devices on page 4020 for more information about adding FortiExtender devices in the Security Fabric.FortiExtender documentation: https://docs.fortinet.com/product/fortiextender</td></tr><tr><td>FortiManager</td><td>Add FortiManager to simplify the network management of devices in the Security Fabric by centralizing management access in a single device. This allows you to easily control the deployment of security policies, FortiGuard content security updates, firmware revisions, and individual configurations for devices in the Security Fabric.See Configuring central management on page 4022 for more information about adding FortiManager devices in the Security Fabric.FortiManager documentation: https://docs.fortinet.com/product/fortimanager</td></tr><tr><td>FortiSandbox</td><td>Add FortiSandbox to your Security Fabric to improve security with sandbox inspection. Sandbox integration allows FortiGate devices in the Security Fabric to automatically receive signature updates from FortiSandbox and add the originating URL of any malicious file to a blocked URL list.See Configuring sandboxing on page 4027 for more information about adding FortiSandbox devices in the Security Fabric.FortiSandbox documentation: https://docs.fortinet.com/product/fortisandbox</td></tr><tr><td>FortiADC</td><td>FortiADC devices optimize the availability, user experience, and scalability of enterprise application delivery. They enable fast, secure, and intelligent acceleration and distribution of even the most demanding enterprise applications. FortiADC documentation: https://docs.fortinet.com/product/fortiadc</td></tr><tr><td>FortiDDoS</td><td>FortiDDoS is a Network Behavior Anomaly (NBA) prevention system that detects and blocks attacks that intend to disrupt network service by overutilizing server resources. FortiDDoS documentation: https://docs.fortinet.com/product/fortiddos</td></tr><tr><td>FortiDeceptor</td><td>FortiDeceptor automatically lays out a layer of decoys and lures, which helps conceal sensitive and critical assets behind a fabricated deception surface to confuse and redirect attackers while revealing their presence on your network. See Configuring FortiDeceptor on page 4055 for more information about adding FortiDeceptor devices in the Security Fabric. FortiDeceptor documentation: https://docs.fortinet.com/product/fortideceptor</td></tr><tr><td>FortiMail</td><td>FortiMail antispam processing helps offload from other devices in the Security Fabric that would typically carry out this process. See Configuring FortiMail on page 4056 for more information about adding FortiMail devices in the Security Fabric. FortiMail documentation: https://docs.fortinet.com/product/fortimail</td></tr><tr><td>FortiMonitor</td><td>FortiMonitor is a holistic, SaaS-based digital experience and network performance monitoring solution. It facilitates deep analysis of both network health metrics and application performance to identify potential problem areas that impact user access. See Configuring FortiMonitor on page 4057for more information about adding FortiMonitor devices in the Security Fabric. FortiMonitor documentation: https://docs.fortinet.com/product/fortimonitor</td></tr><tr><td>FortiNAC</td><td>FortiNAC provides visibility to all administrators to see everything connected to their network, and the ability to control those devices and users, including dynamic, automated responses. See Configuring FortiNAC on page 4058 for more information about adding FortiNAC devices in the Security Fabric. FortiNAC documentation: https://docs.fortinet.com/product/fortinac</td></tr><tr><td>FortiNDR</td><td>FortiNDR (formerly FortiAl) uses artificial neural networks (ANN) that can deliver sub-second malware detection and a verdict. Add FortiNDR to your Security Fabric to automatically quarantine attacks. See Configuring FortiNDR on page 4060 for more information about adding FortiNDR devices in the Security Fabric. FortiNDR documentation: https://docs.fortinet.com/product/fortindr</td></tr><tr><td>FortiTester</td><td>FortiTester can be used for performance testing and validating network security infrastructure and services. It provides a comprehensive range of application test cases to evaluate equipment and right-size infrastructure.</td></tr><tr><td></td><td>See Configuring FortiTester on page 4060 for more information about adding FortiTester devices in the Security Fabric.FortiTester documentation: https://docs.fortinet.com/product/fortitesteter</td></tr><tr><td>FortiWeb</td><td>FortiWeb defends the application attack surface from attacks that targetapplication exploits. You can also configure FortiWeb to apply web applicationfirewall features, virus scanning, and web filtering to HTTP traffic to help offloadfrom other devices in the Security Fabric that would typically carry out theseprocesses.See Configuring FortiWeb on page 4063 for more information about addingFortiWeb devices in the Security Fabric.FortiWeb documentation: https://docs.fortinet.com/product/fortiweb</td></tr><tr><td>FortiWLC</td><td>FortiWLC delivers seamless mobility and superior reliability with optimized clientdistribution and channel utilization. Both single and multi channel deploymentoptions are supported, maximizing efficiency to make the most of available wirelessspectrum.FortiWLC documentation: https://docs.fortinet.com/product/wireless-controller</td></tr><tr><td>FortiVoice</td><td>FortiVoice includes integrated high-definition voice, conferencing, and faxcapabilities that enables organizations to communicate and collaborate easily andsecurely.See Configuring FortiVoice on page 4062 for more information about addingFortiVoice devices in the Security Fabric.FortiVoice documentation: https://docs.fortinet.com/product/fortivoice-enterprise</td></tr><tr><td>Other Fortinetproducts</td><td>Other Fortinet products can be added to the Security Fabric, includingFortiAuthenticator, FortiToken, FortiCache, and FortiSIEM.Document: https://docs.fortinet.com/</td></tr><tr><td>Third-partyproducts</td><td>Third-party products that belong to the Fortinet Fabric-Ready Partner Program canbe added to the Security Fabric.</td></tr></table>

# Security Fabric connectors

This section contains information about how to configure the following devices as part of the Fortinet Security Fabric: 

l Configuring the root FortiGate and downstream FortiGates 

l Configuring logging and analytics on page 3983 

l Configuring FortiAnalyzer on page 3984 

l Configuring cloud logging on page 3986 

l Configuring FortiClient EMS on page 3995 

l Synchronizing FortiClient ZTNA tags on page 4017 

l Configuring LAN edge devices on page 4020 

l Configuring central management on page 4022 

l Configuring sandboxing on page 4027 

l Connecting to FortiTelemetry agents on page 4037 

l Connecting to FortiData on page 4042 

l Configuring supported connectors on page 4046 

l Configuring FortiNDR on page 4060 

l Configuring FortiDeceptor on page 4055 

l Configuring FortiMail on page 4056 

l Configuring FortiMonitor on page 4057 

l Configuring FortiNAC on page 4058 

l Configuring FortiTester on page 4060 

l Configuring FortiVoice on page 4062 

l Configuring FortiWeb on page 4063 

l Allowing FortiDLP Agent communication through the FortiGate on page 4065 

# System requirements

To set up the Security Fabric, the devices that you want to include must meet the Product Integration and Support requirements in the FortiOS Release Notes. 

Some features of the Security Fabric are only available in certain firmware versions and models. Not all FortiGate models can run the FortiGuard Surface Attack Security Rating Service if they are the root FortiGate in a Security Fabric. For more information, see the Special Notices in the FortiOS Release Notes. 

# Prerequisites

l If devices are not already installed in your network, complete basic installation and configuration tasks by following the instructions in the device documentation. 

l FortiGate devices must be operating in NAT mode. 

# Configuring the root FortiGate and downstream FortiGates

The following procedures include configuration steps for a typical Security Fabric implementation, where the edge FortiGate is the root FortiGate with other FortiGates that are downstream from the root FortiGate. 

For information about the recommended number of downstream FortiGates, see the FortiOS Best Practices. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/1d3ff8df446b3e9e6bb59175824f21d615b96ee16724b6d7c2b039517d773da3.jpg)


As part of improvements to reducing memory usage, FortiGate models with 2 GB RAM can authorize up to five devices when serving as a Fabric root. 

The affected models are the FortiGate 40F, 50G, and 60F series devices and their variants. 

# Prerequisite

l The FortiGates must be operating in NAT mode. 

# Configuring the root FortiGate

The edge FortiGate is typically configured as the root FortiGate, as this allows you to view the full topology of the Security Fabric from the top down. The following steps describe how to add the FortiGate to serve as the root device. 

# To configure the root FortiGate:

1. On the root FortiGate, go to Security Fabric $>$ Fabric Connectors and double-click the Security Fabric Setup card. 

2. Set the Security Fabric role to Serve as Fabric Root. 

3. Enter a Fabric name. 

4. Ensure Allow other Security Fabric devices to join is enabled. 

5. Select the interfaces that will be listening for device join requests. Enabling an interface here has the same effect as going to Network $>$ Interfaces, editing an interface, and enabling Security Fabric Connection under Administrative Access. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/93fe1f31a0d7a45db42f872136207b01b8ef8f6f08d2066db00fa1e09c202721.jpg)


6. Optionally, enable Allow downstream device REST API access to allow access to the REST API of the root FortiGate for API requests coming from downstream Security Fabric devices. This option must be enabled to use certain supported devices (such as FortiDeceptor, FortiMonitor, and FortiNAC) and the Fabric event trigger. 

7. Click OK. 

# Using the root FortiGate with disk to store historic user and device information

This backend implementation allows the root FortiGate in a Security Fabric to store historic user and device information in a database on its disk. This will allow administrators to visualize users and devices over a period of time. 

The daemon, user_info_history, stores this data on the disk. The information source for the historical data will be the user_info daemon, which would be recorded on the disk when user_info notifies user_info_history that a user has logged out or the device is no longer connected. 

# Adding downstream devices

Downstream device serial numbers can be pre-authorized from the root FortiGate, or allowed to join by request. New authorization requests include the device serial number, IP address, and HA members. HA members can include up to four serial numbers and is used to ensure that, in the event of a fail over, the secondary FortiGate is still authorized. A downstream device's certificate can also be used to authorize the device by uploading the certificate to the root FortiGate. 

The LAN Edge Devices card on the Fabric Connectors page displays a summary about the FortiGates, FortiAPs, FortiSwitches, and FortiExtenders in the Fabric. Information about the device type, number of devices, and number of unregistered and unauthorized devices is displayed. If there are devices that do not have a green checkmark in the Status column, hover over the status message to view the tooltip with required action. In this example, there is a downstream FortiGate that require authorization. The tooltip includes a link to the System $>$ Firmware & Registration page to authorize the FortiGates. 


Core Network Security Connectors


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/950e0f851e02f97b7221f7cd2e2f0f48480233fd3258f8d812092b2f2cd61f24.jpg)



Security Fabric Connectors


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/8a178f5038c3c3e0a275bb99b9cce6a5f93c391ef590837731ca8f759a06de33.jpg)


The Supported Connectors card displays the icons of different Fortinet devices that support full Security Fabric integration. See Configuring supported connectors on page 4046 for more information about configuring supported Fabric connectors. 

# Pre-authorizing the downstream FortiGate

When a downstream Fortinet device's serial number or certificate is added to the trusted list on the root FortiGate, the device can join the Security Fabric as soon as it connects. After the new device is authorized, connected FortiAP and FortiSwitch devices are automatically included in the topology, where they can be authorized with one click. 

The interface that connects to the downstream FortiGate must have Security Fabric Connection enabled. 

# To pre-authorize a FortiGate:

1. On the root FortiGate, go to Security Fabric $>$ Fabric Connectors and double-click the Security Fabric Setup card. 

2. In the Device authorization field and click Edit. The Device Authorization pane opens. 

3. Click Create New to add a new device for pre-authorization. 

4. Enter the device name in the Name field. 

5. Select the Authorization type, either Serial Number or Certificate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/4364b57183b0734d6ca6dd413f50a10eaf3f9fd35589d527567f52df428cfc64.jpg)


6. If Certificate is selected, click Browse to upload the downstream device's certificate from the management computer. 

7. Set the Action to Accept. 

8. Click OK and add more devices as required. 

9. Click OK. 

# To configure a downstream FortiGate to connect to an upstream FortiGate:

1. Configure the downstream FortiGate: 

a. On the downstream FortiGate, go to Security Fabric $>$ Fabric Connectors and double-click the Security Fabric Setup card. 

b. Set the Security Fabric role to Join Existing Fabric. 

c. Enter the IP address of the root FortiGate in the Upstream FortiGate IP/FQDN field. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/eef80637fc77fff5571aa591f03a10cdb6b58c4effdca0503d3cfbc602b322ce.jpg)


d. Click OK. 

2. On the root FortiGate, go to Security Fabric $>$ Physical Topology and verify that the downstream FortiGate that you added appears in the Security Fabric topology. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/1c3f896e02fa7b880d459a65f3933ab4bc4960888c4b8a3608ca0cb9cd9837f6.jpg)


# Authorizing a downstream FortiGate

When you log in to an unauthorized downstream FortiGate, the log in prompt includes the option to authorize the device on the root FortiGate. 

# To authorize a downstream FortiGate:

1. Log in to the unauthorized, downstream device. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/da766c4f4aaffd7a907520c2f9337de2e10f2654bff095af2f80869d72a3c07a.jpg)


2. In the Fabric Setup step, click Review Authorization on Root FortiGate. 

A pop-up window opens to a log in screen for the root FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/42289e32b7c3f6196b3b48adff31b58fec417a0b33598986def428a6160c5ca7.jpg)


# Fortinet Security Fabric

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/dc4dd18aa75f40a3812dfb61241624af1e446876e09357233ef6fc318c51fe50.jpg)


3. Enter the log in credentials for the root FortiGate, then click Login. 

A list of pending authorizations is shown. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/7e9cc2fa56c103215fa629ed808ec7d010b5984e872f4b0a83fd06fcb3b84a40.jpg)


# Fortinet Security Fabric

ERootFortiGate--sf-74-may10.fortidemo.fortinet.com:14003- 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/52c7df998438b03302beabc5296f8db2de314a5d79583c460e40b29c34ba627f.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/1f591def51ffc0190194caa685dd8be35592d5cc03070df9f1d5d341d983fd43.jpg)


FGVM9 

Type 

Management IP 

FortiCloud FortiCloud account account 

Allow 

Deny 

Later 

oK 

Cancel 

4. Select Allow and then click OK to authorize the downstream FortiGate. You can also select Deny to reject the authorization, or Later to postpone the decision to the next time that you log in. 

When authorization is allowed, the pop-up window closes, and the log in prompt shows that the downstream FortiGate has been authorized. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/2ccecdd661ea8e779233b8083e8f855b1df0f88d758b27ee21f5d42cf8e6d111.jpg)


5. Click Done to log in to the downstream FortiGate. 

# Triggering authorization from the GUI

A downstream device can be authorized in the root FortiGate's GUI by using the Firmware & Registration page (see Authorizing devices on page 3490 for more information). 

# To authorize a downstream FortiGate from the Firmware & Registration page:

1. Go to System $>$ Firmware & Registration. 

2. Select the unauthorized device and click Authorization $>$ Authorize. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/7b2ed046c4d163844677d88128767e994ca6c4e2064e7e6b4d09d16d2286e192.jpg)


A notification appears in the top-right corner once the device is authorized. 

3. Refresh the page. The FortiGate's status is now Online. 

# Registering the downstream devices to FortiCloud

In this example, a downstream FortiGate has just been authorized, but it is not registered to a FortiCloud account. A device can be registered on the root FortiGate to a FortiCloud account. 

# To register the downstream FortiGate from the root:

1. Log in to the root FortiGate and go to System $>$ Firmware & Registration 

2. Select an unregistered device and click Register. The Device Registration pane opens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/62102500ff3faa3502ba48c361922d1df021c26d833429b695de0d0a7e6a0e5f.jpg)


3. Enter the required information (password, country/region, reseller, and end-user type). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/ec01de4bea8706c6b38c47f223ec7f25cfe1d3e19d81c62131258a8d3902fd2e.jpg)


4. Click Submit. The Registration Summary pane opens. 

5. Click Close. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/daf1fae691f6b3cd92ea58aa8f5552e9b2613d25971523bad4733c40dc0993e3.jpg)


You can use IPAM to automatically assign subnets to downstream FortiGates to prevent duplicate IP addresses from overlapping within the same Security Fabric. See IPAM on page 478. 

# Deauthorizing a device

A device can be deauthorized to remove it from the Security Fabric in the root FortiGate's GUI by using the Firmware & Registration page (see Authorizing devices on page 3490 for more information). 

# To deauthorize a device from the Firmware & Registration page:

1. Go to System $>$ Firmware & Registration. 

2. Select the authorized device and click Authorization $>$ Deauthorize. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/d56c8909b3ef1024745585e49747389d9c98d6be7b1f8a8efde38eb9ceea390a.jpg)


A notification appears in the top-right corner once the device is deauthorized. 

3. Refresh the page. The FortiGate is moved to the bottom of the list, and it's status is Unauthorized. 

After a device is deauthorized, the serial number is saved in a trusted list that can be viewed in the CLI using the show system csf command. For example, this result shows a deauthorized FortiSwitch: 

```batch
show system csv
config system csv
set status enable
set group-name "Office-Security-Fabric"
set group-password *** 
```

```txt
config trusted-list edit "FGT6HD391800000" next edit "S248DF3X1700000" set action deny next end end 
```

# CLI commands

Use the following commands to view, accept, and deny authorization requests, to view upstream and downstream devices, and to list or test Fabric devices: 

<table><tr><td>Command</td><td>Description</td></tr><tr><td>diagnose sys csf authorization pending-list</td><td>View pending authorization requests on the root FortiGate.</td></tr><tr><td>diagnose sys csf authorization accept [serial number]</td><td>Authorization a device to join the Security Fabric.</td></tr><tr><td>diagnose sys csf authorization deny [serial number]</td><td>Deny a device from joining the Security Fabric.</td></tr><tr><td>diagnose sys csf downstream</td><td>Show connected downstream FortiGates.</td></tr><tr><td>diagnose sys csf downstream-devices &lt;device type&gt;</td><td>Show downstream fabric devices.</td></tr><tr><td>diagnose sys csf upstream</td><td>Show connected upstream devices.</td></tr><tr><td>diagnose sys csf fabric-device list</td><td>List all known Fabric devices.</td></tr><tr><td>diagnose sys csf global</td><td>Show a summary of all connected members in Security Fabric.</td></tr></table>

# Desynchronizing settings

By default, the settings for FortiAnalyzer logging, central management, sandbox inspection, and FortiClient EMS are synchronized between all FortiGates in the Security Fabric. 

# To disable automatic synchronization:

```txt
config system csv set configuration-sync local end 
```

# Configuring logging and analytics

FortiAnalyzer or Cloud Logging is a required component for the Security Fabric. Either FortiAnalyzer, FortiAnalyzer Cloud, or FortiGate Cloud can be used to meet this requirement. These settings are configured on the Logging & Analytics card on the Security Fabric $>$ Fabric Connectors page. If there are multiple services enrolled on the FortiGate, the preference is: FortiAnalyzer Cloud logging, FortiAnalyzer logging, then FortiGate Cloud logging. 

The following topics provide more information about configuring the logging and analytics connector: 

l Configuring FortiAnalyzer on page 3984 

l Configuring cloud logging on page 3986 

# Logs Sent daily chart for remote logging sources

The Logs Sent widget displays a chart for a select remote logging source (FortiAnalyzer, FortiGate Cloud, and FortiAnalyzer Cloud). Once configured, the same data is available on the FortiAnalyzer and Cloud Logging tabs of the Logging & Analytics card. 

# To add the Logs Sent widget:

1. Go to Dashboard $>$ Status and click Add Widget. 

2. Search for Logs Sent and click to add the widget to the dashboard. 

3. Select a Logging Source (FortiAnalyzer, FortiAnalyzer Cloud, or FortiGate Cloud). FortiAnalyzer Cloud is used in this example. 

4. Click OK and click Close. The FortiAnalyzer Logs Sent Daily widget is displayed in the dashboard. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/038bf2ffb09cd8203effa4c36c1ee45091f93225ea0094b82a98aa84e620546a.jpg)


# To view the chart on the Logging & Analytics card:

1. Go to Security Fabric $>$ Fabric Connectors and double-click the Logging & Analytics card. 

The Logging Settings pane is displayed. 

2. Go to the FortiAnalyzer or Cloud Logging tabs to view the Remote Logs Sent Daily chart. FortiAnalyzer Cloud is used in this example. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/cc3ff0b0c954cf8fe13843e853842585664c75b62ad97d33246a5c032e8cde00.jpg)


3. Click OK to close the pane. 

# Configuring FortiAnalyzer

FortiAnalyzer allows the Security Fabric to show historical data for the Security Fabric topology and logs for the entire Security Fabric. For more information about using FortiAnalyzer, see the FortiAnalyzer Administration Guide. 

# To authorize a FortiAnalyzer in the Security Fabric:

1. In FortiAnalyzer, configure the authorization address and port: 

a. Go to System Settings $>$ Settings. 

b. In the Fabric Authorization section, enter an Authorization Address and Authorization Port. This is used to access the FortiAnalyzer login screen. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/a1907b6e6dc8399d95e8bcdb2064882fd5bf47c96bb308eaaa6887db85916c2e.jpg)


c. Click Apply. 

2. In FortiOS, go to Security Fabric $>$ Fabric Connectors and double-click the Logging & Analytics card. 

3. On the FortiAnalyzer tab, set the Status to Enabled. 

4. Enter the FortiAnalyzer IP in the Server field. 

5. Optionally, configure the remaining log settings: 

Upload option 

Select the frequency of log uploads to the remote device: 

l Real Time: logs are sent to the remote device in real time. 

l Every Minute: logs are sent to the remote device once every minute. This option is unavailable if the Security Fabric connection is configured. 

l Every 5 Minutes: logs are sent to the remote device once every 

<table><tr><td></td><td>five minutes. This is the default option. This option is unavailable if the Security Fabric connection is configured.
·store-and-upload: store logs to a local disk before uploading to FortiAnalyzer or FortiManager at a scheduled time. This option is only available in the CLI.</td></tr><tr><td>Allow access to FortiGate REST API</td><td>Define access to FortiGate REST API:
·Enable: the REST API accesses the FortiGate topology and shares data and results.
·Disable: the REST API does not share data and results.</td></tr><tr><td>Verify FortiAnalyzer certificate</td><td>Define the FortiAnalyzer certificate verification process:
·Enable: the FortiGate will verify the FortiAnalyzer serial number against the FortiAnalyzer certificate. When verified, the serial number is stored in the FortiGate configuration.
·Disable: the FortiGate will not verify the FortiAnalyzer certificate against the serial number.</td></tr></table>

6. Click OK. The FortiAnalyzer Connection status is Unauthorized and a pane might open to verify the FortiAnalyzer's serial number. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/e679d2108402bf91c954a0dfd125f936afd26ab59f292443be1592779022b788.jpg)


7. Click Accept. 

8. Double-click the Logging & Analytics card again. 

9. Click OK in the confirmation popup to open a window to authorize the FortiGate on the FortiAnalyzer. A login screen opens in a new browser window. 

10. Enter the username and password, then click Login. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/1e48d7c146ead71bf33988690556e22031fb7d3d6627b266dc55b21fbea26eca.jpg)



Fortinet Security Fabric


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/5affa6cc705a0543a108317fa7dcb60357186b3f0a5a4351d36fee710c590118.jpg)


The authorization dialog opens. 

11. Select Approve in the row for the FortiGate, and then click OK to authorize the FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/51a62e7f0726920a4333ef54d8c569c0f90b7a905f2e1f03199f4d5bdb879820.jpg)


# Fortinet Security Fabric

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/bc451da73f5d4b36a62051f89a379511053715564f8f8637a7d2dad497f49045.jpg)


12. In FortiOS, Connection status is now Authorized on the Logging Settings pane. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/562ee894468aef469209ec8c8043ccbc97dbcc4caef737672b9d16f2c823e58e.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/24334b321f6ccbc63670f603148ff4f28ba60b14564800c3823dd09dc36b104d.jpg)


FortiGates with a FortiAnalyzer Cloud license can send all logs to FortiAnalyzer Cloud. 

# Configuring cloud logging

There are two options available in the Cloud Logging tab of the Logging & Analytics connector card: FortiGate Cloud and FortiAnalyzer Cloud. If there are multiple services enrolled on the FortiGate, the preference is: FortiAnalyzer Cloud logging, FortiAnalyzer logging, then FortiGate Cloud logging. 

This topic covers the following cloud logging aspects: 

l Configuring FortiGate Cloud 

l Registration and activation 

l Enabling logging to FortiGate Cloud 

l Logging into the FortiGate Cloud portal 

l Configuring a Security Fabric with FortiGate Cloud logging 

l Cloud sandboxing 

l Configuring FortiAnalyzer Cloud 

# Configuring FortiGate Cloud

FortiGate Cloud is a hosted security management and log retention service for FortiGate devices. It provides centralized reporting, traffic analysis, configuration management, and log retention without the need for additional hardware or software. 

FortiGate Cloud offers a wide range of features: 

l Simplified central management 

FortiGate Cloud provides a central GUI to manage individual or aggregated FortiGate and FortiWiFi devices. Adding a device to the FortiGate Cloud management subscription is straightforward. FortiGate Cloud has detailed traffic and application visibility across the whole network. 

l Hosted log retention with large default storage allocated 

Log retention is an integral part of any security and compliance program, but administering a separate storage system is onerous. FortiGate Cloud takes care of this automatically and stores the valuable log information in the cloud. Different types of logs can be stored, including Traffic, System Events, Web, Applications, and Security Events. 

l Monitoring and alerting in real time 

Network availability is critical to a good end-user experience. FortiGate Cloud enables you to monitor your FortiGate network in real time with different alerting mechanisms to pinpoint potential issues. Alerting mechanisms can be delivered via email. 

l Customized or pre-configured reporting and analysis tools 

Reporting and analysis are your eyes and ears into your network’s health and security. Pre-configured reports are available, as well as custom reports that can be tailored to your specific reporting and compliance requirements. The reports can be emailed as PDFs, and can cover different time periods. 

l Maintain important configuration information uniformly 

The correct configuration of the devices within your network is essential for maintaining optimum performance and security posture. In addition, maintaining the correct firmware (operating system) level allows you to take advantage of the latest features. 

l Service security 

All communication (including log information) between the devices and the cloud is encrypted. Redundant data centers are always used to give the service high availability. Operational security measures have been put in place to make sure your data is secure — only you can view or retrieve it. 

For more information, refer to the FortiGate Cloud documentation. 

<table><tr><td colspan="2">When you run a function in FortiGate Cloud that applies to FortiGates, such as running a script, FortiGate Cloud may not pass the actual username of the user who performed the action to FortiOS:
· For remotely accessing a FortiGate from FortiGate Cloud, if the FortiGate Cloud administrator has enabled Cloud Access Anonymous Mode, FortiGate Cloud passes the username of the FortiGate Cloud user who performed the action as a randomized @fortigatecloud.com email address, such as 4aa567e55bc8@fortigatecloud.com, to FortiOS. If the FortiGate Cloud admin has disabled Cloud Access Anonymous Mode, FortiGate Cloud passes the actual username of the FortiGate Cloud user who performed the action as FortiOS.
· For other management features that a user can perform from FortiGate Cloud, such as running a script, FortiGate Cloud passes the username of the FortiGate Cloud user who performed the action as FortiGateCloud to FortiOS.
Consequently, when viewing logs on the affected FortiGate, you may see 4aa567e55bc8@fortigatecloud.com or FortiGateCloud as a username. For managed security service provider customers, this provides enhanced security by preventing subusers from seeing the primary account email address in the FortiGate logs.</td></tr><tr><td colspan="2">For FortiGates managed by FortiGate Cloud, automatic firmware patch may be enabled depending on the FortiGate Cloud version and portal in use. See the Administration Guide for the applicable FortiGate Cloud version and portal:
· Standard Portal Administration Guide
· 25.1.a Portal (Beta) Administration Guide
· Premium Portal Administration Guide</td></tr></table>

# Registration and activation

<table><tr><td colspan="2">Before you can activate a FortiGate Cloud account, you must register your device first.</td></tr></table>

FortiGate Cloud accounts can be registered manually through the FortiGate Cloud website, https://www.forticloud.com, or you can easily register and activate your account directly from your FortiGate. 

# To activate your FortiGate Cloud account:

1. On your device, go to Dashboard $>$ Status. 

2. In the FortiGate Cloud widget, click the Not Activated $>$ Activate button in the Status field. 

3. A pane will open asking you to register your FortiGate Cloud account. Click Create Account, enter your information, view and accept the terms and conditions, and then click OK. 

4. A second dialogue window opens, asking you to enter your information to confirm your account. This sends a confirmation email to your registered email. The dashboard widget then updates to show that confirmation is required. 

5. Open your email, and follow the confirmation link it contains. 

A FortiGate Cloud page will open, stating that your account has been confirmed. The Activation Pending message on the dashboard will change to state the type of account you have, and will provide a link to the FortiGate Cloud portal. 

# Enabling logging to FortiGate Cloud

# To enable logging to FortiGate Cloud:

1. Go to Security Fabric $>$ Fabric Connectors and double-click the Logging & Analytics card. 

2. On the Cloud Logging tab, set Type to FortiGate Cloud. 

3. Select an upload option: 

l Real Time: logs are sent to the cloud device in real time. 

l Every Minute: logs are sent to the cloud device once every minute. 

l Every 5 Minutes: logs are sent to the cloud device once every five minutes (default). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/d577e44ecd30eaf34ed58d8dd39dc8413c223b7eb5873089aaf4ab46cffe0079.jpg)


If the Security Fabric connection is configured, only the Real Time option is available. 

# 4. Click OK.

# Logging into the FortiGate Cloud portal

Once logging has been configured and you have registered your account, you can log into the FortiGate Cloud portal and begin viewing your logging results. There are two methods to reach the FortiGate Cloud portal: 

l If you have direct network access to the FortiGate: 

a. Go to Dashboard $>$ Status. 

b. In the FortiGate Cloud widget, in the Status field, click Activated $>$ Launch Portal, or, in the Licenses widget, click Support $>$ Login to My Account. 

l If you do not have access to the FortiGate’s interface, visit the FortiGate Cloud website (https://www.forticloud.com) and log in remotely, using your email and password. It will ask you to confirm the FortiGate Cloud account you are connecting to and then you will be granted access. 

# Configuring a Security Fabric with FortiGate Cloud logging

A Security Fabric can be created on the root device using FortiGate Cloud for cloud logging. When the FortiCloud account enforcement is enabled (by default), members joining the Fabric must be registered to the same FortiCloud account. Devices that are not activated with FortiCloud are also allowed. 

For example, the root FortiGate (FGT_10_101F) is configured with FortiGate Cloud logging. In the Security Fabric settings, the FortiCloud account enforcement option is enabled by default. The downstream FortiGate, FGT-F-VM, with the same FortiCloud account ID is able to join the Fabric. 

# To configure a Security Fabric with FortiCloud logging in the GUI:

1. Configure the Security Fabric settings on the root FortiGate (see Configuring the root FortiGate and downstream FortiGates on page 3974). The FortiCloud account enforcement setting is enabled by 

default. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/7826ec5f17a0f7c6b67b1d4ecfad9862540662f50bb3aa5bef2865bb33c09290.jpg)


2. Configure FortiCloud logging on the root FortiGate: 

a. Go to Security Fabric $>$ Fabric Connectors and double-click the Logging & Analytics card. 

b. On the Cloud Logging tab, set Type to FortiGate Cloud. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/36f966d7c2ba7010e191450173184ff03ed6c7235055f2077f51db6fd5b2f197.jpg)


c. Click OK. 

3. Configure the FGT-F-VM to join the Security Fabric: 

a. Go to Security Fabric $>$ Fabric Connectors and double-click the Security Fabric Setup card. 

b. Set Security Fabric role to Join Existing Fabric. 

c. Click OK. The FortiGate is authorized and successfully joins the Security Fabric. 

4. Check the FortiCloud logging settings: 

a. Go to Security Fabric $>$ Fabric Connectors and double-click the Logging & Analytics card. 

b. Go to the Cloud Logging tab. The settings are automatically retrieved from the root FortiGate and the Account is the same. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/7c52e3e67de8151dca51d1b645cc0dcdf15ea5012261380fa89632b83848792d.jpg)


# To configure a Security Fabric with FortiCloud logging in the CLI:

```txt
config log fortiguard setting set status enable set upload-option realtime end 
```

The FortiCloud account enforcement setting is enabled by default in the Security Fabric settings: 

```txt
show system csv  
config system csv  
set status enable  
set group-name "CSF_101"  
set forticloud-account-enforcement enable  
end 
```

# Cloud sandboxing

FortiGate Cloud can be used for automated sample tracking, or sandboxing, for files from a FortiGate. This allows suspicious files to be sent to be inspected without risking network security. If the file exhibits risky behavior, or is found to contain a virus, a new virus signature is created and added to the FortiGuard antivirus signature database. 

See Configuring sandboxing on page 4027 for instructions to configure FortiGate Cloud Sandbox. Sandboxing results are shown on the Sandbox tab in the FortiGate Cloud portal. 

# Configuring FortiAnalyzer Cloud

FortiAnalyzer Cloud differs from FortiAnalyzer in the following ways: 

l You cannot enable FortiAnalyzer Cloud in vdom override-setting when global FortiAnalyzer Cloud is disabled. 

l You must use the CLI to retrieve and display logs sent to FortiAnalyzer Cloud. The FortiOS GUI is not supported. 

l You cannot enable FortiAnalyzer Cloud and FortiGate Cloud at the same time. 

For more information, see Licensing in the FortiAnalyzer Cloud Deployment Guide. 

In the Security Fabric $>$ Fabric Connectors $>$ Logging & Analytics card settings, FortiAnalyzer Cloud is grayed out when you do not have a FortiAnalyzer Cloud entitlement. When you have a FortiAnalyzer Cloud entitlement, FortiAnalyzer Cloud is available and you can authenticate by the certificate. 

In FortiAnalyzer Cloud, you can view logs from FortiOS in the Event $>$ All Types page. 

<table><tr><td>Add Filter</td><td>Date/Time</td><td>Level</td><td>Device ID</td><td>Action</td><td>Message</td><td>User</td><td>User Interface</td></tr><tr><td>1</td><td>10:52:45</td><td>alert</td><td>FGHS1E5800000000</td><td></td><td>Configuration is changed in the admin session</td><td>admin</td><td>suh(10.6.30.254)</td></tr><tr><td>2</td><td>05-01-18:07</td><td>alert</td><td>FGHS1E5800000000</td><td></td><td>Configuration is changed in the admin session</td><td>admin</td><td>suh(10.6.30.254)</td></tr><tr><td>3</td><td>05-01-18:00</td><td>alert</td><td>FGHS1E5800000000</td><td></td><td>Configuration is changed in the admin session</td><td>admin</td><td>suh(10.6.30.254)</td></tr><tr><td>4</td><td>05-01-17:57</td><td>alert</td><td>FGHS1E5800000000</td><td>login</td><td>Administrator ddd login failed from https://10...</td><td>ddd</td><td>https://10.6.30.254)</td></tr><tr><td>5</td><td>05-01-17:57</td><td>information</td><td>FGHS1E5800000000</td><td>Edit</td><td>Edit log.fortanalyzer-cloud-filter</td><td>admin</td><td>suh(10.6.30.254)</td></tr><tr><td>6</td><td>05-01-17:56</td><td>information</td><td>FGHS1E5800000000</td><td>Edit</td><td>Edit log.settling</td><td>admin</td><td>suh(10.6.30.254)</td></tr><tr><td>7</td><td>05-01-17:56</td><td>notice</td><td>FGHS1E5800000000</td><td>connect</td><td>Connected to FortiAnalyzer fortanalyzer.fr...</td><td></td><td></td></tr><tr><td>8</td><td>05-01-17:55</td><td>alert</td><td>FGHS1E5800000000</td><td>login</td><td>Administrator ccc login failed from https://10...</td><td>ccc</td><td>https://10.6.30.254)</td></tr><tr><td>9</td><td>05-01-17:55</td><td>alert</td><td>FGHS1E5800000000</td><td>login</td><td>Administrator bb login failed from https://10...</td><td>bbb</td><td>https://10.6.30.254)</td></tr><tr><td>10</td><td>05-01-17:53</td><td>alert</td><td>FGHS1E5800000000</td><td>login</td><td>Administrator aaa login failed from https://10...</td><td>aaa</td><td>https://10.6.30.254)</td></tr><tr><td>11</td><td>05-01-17:53</td><td>information</td><td>FGHS1E5800000000</td><td>Edit</td><td>Edit log.fortanalyzer-cloud-overide-fitter</td><td>admin</td><td>suh(10.6.30.254)</td></tr><tr><td>12</td><td>05-01-17:53</td><td>information</td><td>FGHS1E5800000000</td><td>logout</td><td>Administrator admin timed out on https://10...</td><td>admin</td><td>https://10.6.30.254)</td></tr><tr><td>13</td><td>05-01-17:53</td><td>notice</td><td>FGHS1E5800000000</td><td>perf-stats</td><td>Performance statistics: average CPU: 0, mem...</td><td></td><td></td></tr><tr><td>14</td><td>05-01-17:53</td><td>information</td><td>FGHS1E5800000000</td><td></td><td>Delete 1 old report files</td><td></td><td></td></tr><tr><td>15</td><td>05-01-17:51</td><td>notice</td><td>FGHS1E5800000000</td><td>connect</td><td>Connected to FortiAnalyzer fortanalyzer.fr...</td><td></td><td></td></tr><tr><td>16</td><td>05-01-17:48</td><td>notice</td><td>FGHS1E5800000000</td><td>perf-stats</td><td>Performance statistics: average CPU: 0, mem...</td><td></td><td></td></tr><tr><td>17</td><td>05-01-17:48</td><td>information</td><td>FGHS1E5800000000</td><td></td><td>Delete 1 old report files</td><td></td><td></td></tr><tr><td>18</td><td>05-01-17:48</td><td>information</td><td>FGHS1E5800000000</td><td></td><td>Delete 2 old report files</td><td></td><td></td></tr><tr><td>19</td><td>05-01-17:45</td><td>information</td><td>FGHS1E5800000000</td><td>login</td><td>Administrator admin logged in successfully fr...</td><td>admin</td><td>https://10.6.30.254)</td></tr><tr><td>20</td><td>05-01-17:45</td><td>notice</td><td>FGHS1E5800000000</td><td>connect</td><td>Connected to FortiAnalyzer fortanalyzer.fr...</td><td></td><td></td></tr><tr><td>21</td><td>05-01-17:33</td><td>information</td><td>FGHS1E5800000000</td><td></td><td>Delete 1 old report files</td><td></td><td></td></tr><tr><td>22</td><td>05-01-17:21</td><td>information</td><td>FGHS1E5800000000</td><td>Edit</td><td>Edit log.settling</td><td>admin</td><td>suh(10.6.30.254)</td></tr><tr><td>23</td><td>05-01-17:20</td><td>information</td><td>FGHS1E5800000000</td><td>login</td><td>Administrator admin logged in successfully fr...</td><td>admin</td><td>https://10.6.30.254)</td></tr><tr><td>24</td><td>05-01-17:20</td><td>information</td><td>FGHS1E5800000000</td><td>login</td><td>Administrator admin logged in successfully fr...</td><td>admin</td><td>suh(10.6.30.254)</td></tr><tr><td>25</td><td>05-01-17:20</td><td>information</td><td>FGHS1E5800000000</td><td></td><td>FS224D3214000736 Discovered</td><td>Switch-Controller</td><td>fortrelink</td></tr><tr><td>26</td><td>05-01-17:20</td><td>notice</td><td>FGHS1E5800000000</td><td>connect</td><td>Connected to FortiAnalyzer fortanalyzer.fr...</td><td></td><td></td></tr><tr><td>27</td><td>05-01-17:18</td><td>information</td><td>FGHS1E5800000000</td><td>Edit</td><td>Edit system administrator</td><td>admin</td><td>GUI(10.6.30.254)</td></tr><tr><td>28</td><td>05-01-17:18</td><td>information</td><td>FGHS1E5800000000</td><td>Edit</td><td>Edit log.fortanalyzer-cloud-setting</td><td>admin</td><td>GUI(10.6.30.254)</td></tr><tr><td>29</td><td>05-01-17:18</td><td>notice</td><td>FGHS1E5800000000</td><td>connect</td><td>Connected to FortiAnalyzer fortanalyzer.fr...</td><td></td><td></td></tr><tr><td>30</td><td>05-01-17:16</td><td>information</td><td>FGHS1E5800000000</td><td>login</td><td>Administrator admin logged in successfully fr...</td><td>admin</td><td>https://10.6.30.254)</td></tr><tr><td>31</td><td>05-01-17:14</td><td>notice</td><td>FGHS1E5800000000</td><td></td><td>The rtp daemon adjusted time from Wed Ma...</td><td></td><td></td></tr></table>

# To configure FortiAnalyzer Cloud logging in the GUI:

1. Go to Security Fabric $>$ Fabric Connectors and double-click the Logging & Analytics card. 

2. Select the Cloud Logging tab and set the Type to FortiAnalyzer Cloud. 

3. Optionally, configure the remaining log settings: 

<table><tr><td>Upload option</td><td>Select the frequency of log uploads to the remote device:
• Real Time: logs are sent to the remote device in real time.
• Every Minute: logs are sent to the remote device once every minute. This option is unavailable if the Security Fabric connection is configured.
• Every 5 Minutes: logs are sent to the remote device once every five minutes. This is the default option. This option is unavailable if the Security Fabric connection is configured.</td></tr><tr><td>Allow access to FortiGate REST API</td><td>Define access to FortiGate REST API:
• Enable: the REST API accesses the FortiGate topology and shares data and results.
• Disable: the REST API does not share data and results.</td></tr><tr><td>Verify FortiAnalyzer Cloud certificate</td><td>Define the FortiAnalyzer Cloud certificate verification process:
• Enable: the FortiGate will verify the FortiAnalyzer Cloud serial number against the FortiAnalyzer certificate. When verified, the serial number is stored in the FortiGate configuration.
• Disable: the FortiGate will not verify the FortiAnalyzer Cloud certificate against the serial number.</td></tr></table>

4. Click OK. A prompt appears to verify the FortiAnalyzer Cloud serial number. 

# 5. Click Accept.

6. The verified FortiAnalyzer Cloud certificate appears in the settings. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/12917a571df7a2987453500e471e07a46c484912d9a6dc7f9cdf47538b254936.jpg)


# To enable FortiAnalyzer Cloud logging in the CLI:

1. Configure the FortiAnalyzer Cloud settings: 

```tcl
config log fortianalyzer-cloud setting  
set status enable  
set ips-archive disable  
set certificate-verification enable  
set serial "FAZVCLTM1900000"  
set access-config enable  
set enc-algorithm high  
set ssl-min proto-version default  
set conn-timeout 10  
set monitor-keepalive-period 5  
set monitor-failureRetry-period 5  
set upload-option realtime  
end 
```

2. Configure the FortiAnalyzer Cloud filters: 

```txt
config log fortianalyzer-cloud filter set severity information set forward-traffic disable set local-traffic disable set multicast-traffic disable set sniffer-traffic disable set anomaly disable set voip disable set dlp-archive disable end 
```

# To disable FortiAnalyzer Cloud logging for a specific VDOM in the CLI:

1. Enable override FortiAnalyzer in the general log settings: 

```txt
config log setting set faz-override enable end 
```

2. Disable the override FortiAnalyzer Cloud setting: 

```txt
config log fortianalyzer-cloud override-setting set status disable end 
```

# To set FortiAnalyzer Cloud logging to filter for a specific VDOM in the CLI:

1. Enable override FortiAnalyzer in the general log settings: 

```txt
config log setting set faz-override enable end 
```

2. Enable the override FortiAnalyzer Cloud setting: 

```txt
config log fortianalyzer-cloud override-setting set status enable end 
```

3. Configure the override filters for FortiAnalyzer Cloud: 

```txt
config log fortianalyzer-cloud override-filter  
set severity information  
set forward-traffic disable  
set local-traffic disable  
set multicast-traffic disable  
set sniffer-traffic disable  
set anomaly disable  
set voip disable  
set dlp-archive disable  
end 
```

# To display FortiAnalyzer Cloud logs in the CLI:

```txt
# execute log filter device fortianalyzer-cloud
# execute log filter category event
# execute log display 
```

# Sample log

```html
date=2019-05-01 time=17:57:45 idseq=60796052214644736 bid=100926 dvid=1027 itime="2019-05-01 17:57:48" euid=3 epid=3 dsteuid=0 dstepid=3 logver=602000890 logid=0100032002 type="event" 
```

```html
subtype="system" level="alert" srcip=10.6.30.254 dstip=10.6.30.9 action="login" msg="Administrator ddd login failed from https(10.6.30.254) because of invalid user name" logdesc="Admin login failed" sn="0" user="ddd" ui="https(10.6.30.254)" status="failed" reason="nameinvalid" method="https" eventtime=1556758666274548325 devid="FG5H1E5818900000" vd="root" dtime="2019-05-01 17:57:45" itime_t=1556758668 devname="FortiGate-501E" 
```

```html
date=2019-05-01 time=17:57:21 idseq=60796052214644736 bid=100926 dvid=1027 itime="2019-05-01 17:57:23" euid=3 epid=3 dsteuid=0 dstepid=3 logver=602000890 logid=0100044546 type="event" subtype="system" level="information" action="Edit" msg="Edit log.fortianalyzer-cloud.filter " logdesc="Attribute configured" user="admin" ui="ssh(10.6.30.254)" cfgtid=164757536cfgpath="log.fortianalyzer-cloud.filter"cfgattr="severity[information->critical]" eventtime=1556758642413367644 devid="FG5H1E5818900000" vd="root" dtime="2019-05-01 17:57:21" itime_t=1556758643 devname="FortiGate-501E" 
```

# Configuring FortiClient EMS

The FortiGate Security Fabric root device can link to FortiClient Endpoint Management System (EMS) and FortiClient EMS Cloud (a cloud-based EMS solution) for endpoint connectors and automation. Multiple EMS servers can be added to the Security Fabric, including FortiClient EMS Cloud server. EMS settings are synchronized between all Fabric members. 

To enable cloud-based EMS services, the FortiGate must be registered to FortiCloud with an appropriate user account. The following examples presume that the EMS certificate has already been configured. 

# To add an on-premise FortiClient EMS server to the Security Fabric in the GUI:

1. On the root FortiGate, go to System $>$ Feature Visibility and enable Endpoint Control. 

2. Go to Security Fabric $>$ Fabric Connectors and double-click the FortiClient EMS card. 

3. Enable an EMS, and set Type to FortiClient EMS. 

4. Enter a name and IP address or FQDN. 

When connecting to a multitenancy-enabled EMS, Fabric connectors must use an FQDN to connect to EMS, where the FQDN hostname matches a site name in EMS (including "Default"). The following are examples of FQDNs to provide when configuring the connector to connect to the default site and to a site named SiteA, respectively: default.ems.yourcompany.com, sitea.ems.yourcompany.com. See Multitenancy. 

5. Optionally, enable EMS External Feed. See Malware external feed from EMS on page 2113 for more information about using this setting in an AV profile. 

6. Click OK. 

A window appears to verify the EMS server certificate: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/bd1d7746d23538db95243b00334d29a985ca12a62d2840d384f5affb59e10484.jpg)


# 7. Click Accept.

The Connection status is now Connected: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/2407ea7aaeb01e203088b22e55109ccacbf5c44368506c53e1e4343e464d39e1.jpg)


8. If the device is not authorized, log in to the FortiClient EMS to authorize the FortiGate under Administration $>$ Fabric Devices. 

In FortiClient 7.2.5 and above, approvals are performed under Fabric & Connectors $>$ Fabric Devices. 

# To add a FortiClient EMS Cloud server to the Security Fabric in the GUI:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/17536883e4c17211c498ad2e0913c2bb3f715c018a22dde65e6f78792a530202.jpg)


FortiClient EMS Cloud can only be configured when the FortiGate is registered to FortiCloud and the EMS Cloud entitlement is verified. 

If the FortiCloud account does not pass the FortiClient EMS Cloud entitlement check, the option is not selectable in the FortiClient EMS connector settings. 

1. Go to Security Fabric $>$ Fabric Connectors and double-click the FortiClient EMS card. 

2. Set the Type to FortiClient EMS Cloud. 

3. Enter a name. 

4. Click OK. 

A window appears to verify the EMS server certificate. 

5. Click Accept. 

The Connection status is now Connected. 

# To test connectivity with the EMS server:

1. Go to Security Fabric $>$ Fabric Connectors and double-click the FortiClient EMS card. 

2. In the Connection status section, click Refresh. 

# To add an on-premise FortiClient EMS server to the Security Fabric in the CLI:

```tcl
config endpoint-control fitems  
edit {1 | 2 | 3 | 4 | 5}  
set status {enable | disable}  
set name <string>  
set server <ip_address>  
set certificate <string>  
set https-port <integer>  
set source-ip <ip_address>  
next  
end 
```

The https-port is the EMS HTTPS access port number, and the source-ip is the REST API call source IP address. 

# To add a FortiClient EMS Cloud server to the Security Fabric in the CLI:

```txt
config endpoint-control fitems  
edit {1 | 2 | 3 | 4 | 5}  
set status {enable | disable}  
set name <string>  
set fortinetone-cloud-authentication enable  
set certificate <string>  
next  
end 
```

# To verify the EMS Cloud entitlement in the CLI:

```txt
diagnose test update info 
```

# To verify an EMS certificate in the CLI:

```txt
execute fmtems verify ims137 Subject: C = CA, ST = bc, L = burnaby, 0 = devqa, OU = top3, CN = sys169.qa.fortinet.cm, emailAddress = xxxx@xxxxxxx.xxx Issuer: CN = 155-sub1.fortinet.com Valid from: 2017-12-05 00:37:57 GMT Valid to: 2027-12-02 18:08:13 GMT Fingerprint: D3:7A:1B:84:CC:B7:5C:F0:A5:73:3D:BB:ED:21:F2:E0 Root CA: No Version: 3 Serial Num: 01:86:a2 
```

# Extensions:

Name: X509v3 Basic Constraints 

Critical: yes 

Content: 

CA:FALSE 

Name: X509v3 Subject Key Identifier 

Critical: no 

Content: 

35:B0:E2:62:AF:9A:7A:E6:A6:8E:AD:CB:A4:CF:4D:7A:DE:27:39:A4 

Name: X509v3 Authority Key Identifier 

Critical: no 

Content: 

keyid:66:54:0F:78:78:91:F2:E4:08:BB:80:2C:F6:BC:01:8E:3F:47:43:B1 

DirName:/C=CA/ST=bc/L $=$ burnaby/O=devqa/OU=top3/CN=fac155.fortinet.com/emailAddress $=$ xyguo@fortinet.c om 

serial:01:86:A4 

Name: X509v3 Subject Alternative Name 

Critical: no 

Content: 

DNS:sys169.qa.fortinet.cm 

Name: X509v3 Key Usage 

Critical: no 

Content: 

Digital Signature, Non Repudiation, Key Encipherment, Data Encipherment, Key 

Agreement, Certificate Sign, CRL Sign, Encipher Only, Decipher Only 

Name: X509v3 Extended Key Usage 

Critical: no 

Content: 

TLS Web Server Authentication, TLS Web Client Authentication 

EMS configuration needs user to confirm server certificate. 

Do you wish to add the above certificate to trusted remote certificates? (y/n)y 

# FortiClient multi-tenancy

Multi-tenancy gives administrators the flexibility to deploy a single FortiGate with access to multiple FortiClient EMS servers, or a single FortiClient EMS with multiple tenants. The FortiGate can support up to seven EMS servers in a single VDOM. When multi-VDOM is enabled on the FortiGate, each VDOM can override the global EMS configurations to connect to their own EMS servers. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/60f81cbc2d15d6c9df08f10d103a92da02911d3cbe11fb7203e567e8f10fa7ab.jpg)


The override feature requires FortiClient EMS 7.2.1 and later, and FortiGate running FOS 7.4.0 or later. To use override with FortiClient EMS Cloud, a FortiGate must be running FOS 7.4.4 or later. To connect to a FortiClient Cloud instance registered under a FortiCloud sub-OU in the GUI, a FortiGate must be running FOS 7.6.1 or later. 

This functionality can be applied to MSSP (managed security service provider) configurations, and each VDOM has its own FortiClient EMS card for the EMS server or instance. 

The following reference table provides a high-level view of single versus multi-tenancy scenarios, depending on the status of the FortiGate (whether VDOM is enabled or disabled) and FortiClient EMS: 

<table><tr><td>FortiGate</td><td>Single FortiClient EMS instance</td><td>Multiple FortiClient EMS instances</td><td>Single FortiClient EMS instance with multi-tenancy</td></tr><tr><td>No VDOM</td><td>Single tenant</td><td>Multi-tenancy without override</td><td>Multi-tenancy without override</td></tr><tr><td>VDOM</td><td>Global FortiClient EMS multi-tenancy</td><td>Multi-tenancy with override</td><td>Multi-tenancy with override</td></tr></table>

These scenarios can further be demonstrated as follows: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/1959f1c9daac4c288199dfd62ba7e56192c28ebdfeccdae0791675042a44042a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/044512a1105e1571d45a7d19ddaa019ae809f076b8b76193f63b807fcca24d36.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/24c4259fdd6ce356cbbca22aee1dd1426bd5c95f09d4fa33a9e9257d5f5d3dd8.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/37f403fa7cec37b9d09e27532b1b73272820aec0f6bf62400c1a3b4ca3ebe15c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/228dd92f2ddecb37849bea06ad4cef3fb6e4fe431b0e91f8d1d7d6f2c0070359.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/e22938f08c8b3f2fb969e92ec439fa629ae94fc47772d9121bb0d71fa2d261d4.jpg)


# Basic configurations

In a single VDOM configuration, you can configure multiple EMS servers. 

# To configure FortiClient EMS servers in a single VDOM set up:

1. Go to Security Fabric $>$ Fabric Connectors. 

2. Double-click on the FortiClient EMS card to edit. 

3. For each EMS server, click Enabled, and fill in the configurations for that EMS server. 

4. Click OK to save the settings. 

In a multi-VDOM configuration, first configure the global EMS configurations, then configure override on each VDOM. If a VDOM does not enable override, it will inherit the global configurations. 

# To configure FortiClient EMS servers in a multi-VDOM set up:

1. In the Global VDOM, go to Security Fabric $>$ Fabric Connectors. 

2. Double-click on the FortiClient EMS card to edit. 

3. For each EMS server, click Enabled, and fill in the configurations for that EMS server. 

4. Click OK to save the settings. 

5. Enter a VDOM. 

6. From the CLI, edit the following settings: 

```txt
config endpoint-control settings set override enable end 
```

7. Back in the GUI, go to Security Fabric $>$ Fabric Connectors. 

8. Configure each EMS server as needed. 

9. Click OK to save. 

# Advanced configurations

FortiGate supports connecting to a FortiClient Cloud instance registered under a sub-OU in FortiCloud. Furthermore, a FortiGate can override FortiClient Cloud access key setting on a per-VDOM basis. With these enhancements, a FortiGate can support FortiClient Cloud in multi-tenancy scenarios. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/5ff50a321d7b7e1942f99b28128f4fc67670ef9d737ca3ebefcf466a04e25094.jpg)


This feature includes the following scope and limitations: 

l The FortiGate will perform an entitlement check on the registered FortiCloud Account to verify a FortiClient Cloud entitlement exists on the root FortiCloud account. If the FortiGate has no FortiClient Cloud entitlement, you cannot select the FortiClient EMS Cloud type or input an access key. 

l Using the FortiClient Cloud access key, a FortiGate can connect to a FortiClient Cloud instance belonging to a sub-OU in the same FortiCloud account or a different FortiCloud account. 

l Within the same VDOM, the FortiGate can have an EMS connector connecting to multiple FortiClient Cloud instances. 

The FortiClient Cloud access key can be implemented in the cloud-authentication-access-key parameter in the CLI. 

```txt
config endpoint-control fctems-override edit 1 set status enable set name <name> set fortinetone-cloud-authentication enable set cloud-authentication-access-key <key> next end 
```

# Examples

Example 1: Enabling override on the root VDOM using the CLI 

# To enable override on the root VDOM in the CLI:

1. Enable override on the required VDOMs: 

```txt
config endpoint-control settings set override enable end 
```

2. Configure the EMS server on the desired VDOM: 

```tcl
(root) config endpoint-control fctems-override  
edit 1  
    set status enable  
    set name "ems140_root"  
    set server "172.16.200.140"  
    set serial-number "FCTEMS8821*****"  
    set tenant-id "000000000000000000000000000000"  
    set capabilities fabric-auth silent-approval websocket websocket-malware push-ca-certs  
common-tags-api tenant-id single-vdom-connector  
next  
edit 2  
    set name "ems133_root"  
    set server "172.16.200.133"  
    next  
end 
```

# Example 2: Connecting to different FortiClient Cloud instances

In this example, a FortiGate will connect to different FortiClient Cloud instances between the Global EMS connector, root and vdom1. 

# To connect to different FortiClient Cloud instances in the CLI:

1. Obtain the access by from FortiClient Cloud by going to FortiCloud $>$ FortiClient Cloud. 

2. Click Access Key and switch to the FortiGate Access Key tab. 

3. Click Create New Key to generate a new key. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/d6cef695f4a29c19bd79eaf37c37cddf53536296a5962bdfbe28bfe94ae1b349.jpg)


4. Repeat this for another FortiClient Cloud instance to be applied to vdom1. 

5. On the FortiGate with multi-VDOM enabled, configure the Global EMS connector: 

```tcl
config global
config endpoint-control fctems
edit 2
    set status enable
    set name "Cloud EMS Global"
    set fortinetone-cloud-authentication enable
    set serial-number "FCTEMSXXXXXX"
    set tenant-id "00000000000000000000000000"
    next
end
end 
```

6. Switch to and configure the root VDOM: 

```tcl
config vdom  
edit root  
config endpoint-control settings  
set override enable  
end  
config endpoint-control fctems-override  
edit 1  
set status enable  
set name "cloud_ems_root"  
set fortinetone-cloud-authentication enable  
set cloud-authentication-access-key "XXXXXXXXXXXXXXXXXX"  
set serial-number "FCTEMSXXXXXX"  
set tenant-id "00000000000000000000000000"  
next  
end  
next 
```

7. Repeat the same steps for vdom1: 

```txt
config vdom edit vdom1 config endpoint-control settings set override enable 
```

```txt
end   
config endpoint-control fctems-override edit 1 set status enable set name "cloud_vdom1" set fortinetone-cloud-authentication enable set cloud-authentication-access-key "xxxxxxxxxxxxxxxxxx" set serial-number "FCTEMSxxxxxxxxxx" set tenant-id "00000000000000000000000000" next   
end   
next 
```

8. From the CLI, run the following commands to troubleshoot. 

```shell
diagnose endpoint filter show-large-data yes  
# diagnose debug application fcncd -1  
# diagnose debug enable 
```

A successful connection will look like the following: 

```txt
[ec Ez worker base prep resolver:382] Outgoing interface index 0 for 1 (cloud_vdom1). [ec ez worker prep_data_url:190] Full URL: https://sf.00000-xxxxxxxxxxxxxxxxxxxxxx.fortinetca2.fortinet.com/api/v1/system/serial_number [ec ez worker base prep ssl:429] verify peer method: 3, current ssl_cb: (nil), new ssl_cb: 0x55c1163571b0 [ec_ems_context Submit_work:642] Call submitted successfully. obj-id: 0, desc: REST API to get EMS Serial Number., entry: api/v1/system/serial_number. [__match_server_cert_key:462] verifypeer_method: 3 
```

# To connect to different FortiClient Cloud instances in the GUI:

1. Obtain the access by from FortiClient Cloud by going to FortiCloud $>$ FortiClient Cloud. 

2. Click Access Key and switch to the FortiGate Access Key tab. 

3. Click Create New Key to generate a new key. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/5a9f9808d7cf376beb4c5a7df132bb421730b26a68d8f67abed1888ffd9c2f8e.jpg)


4. Repeat this for another FortiClient Cloud instance to be applied to vdom1. 

5. On the FortiGate with multi-vdom enabled, go to Global. 

a. Go to Security Fabric $>$ Fabric Connectors. 

b. Edit the FortiClient EMS connector. 

c. Set Status to Enabled. 

d. Set Type to FortiClient EMS Cloud. 

e. Set Name to Cloud_EMS_Global. 

f. Set Connect via to FortiCloud Account. 

g. Click OK to save. Verify the certificate when prompted and continue saving the settings. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/90a8779692163ec9a0ff812e385aa56c67cdca46e0adce1ba21faaa4cbe9dab2.jpg)


6. Switch to the root vdom. 

a. Go to Security Fabric $>$ Fabric Connectors. 

b. Edit the FortiClient EMS connector. 

c. Set Status to Enabled. 

d. Set Type to FortiClient EMS Cloud. 

e. Set Name to cloud_ems_root. 

f. Set Access key to the key retrieved from FortiClient Cloud. 

g. Click OK to save. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/a90f0befe7b84c41d8f5d30e817fdba851bc43fc93b2460ffb5b5bf30251447e.jpg)


# 7. Repeat the same steps above for vdom1.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/93c496bfc67a9b7f3e0ec54e729c0df765538d445ac13e14c8281a3425b3d31c.jpg)


# FortiClient EMS capabilities

FortiClient EMS supports many capabilities that are integrated with the FortiGate though the EMS connector. New versions of FortiClient EMS may support new capabilities. The FortiGate can detect and synchronize the capabilities from each EMS server as it establishes the EMS connection. 

Use the config endpoint-control fctems command on FortiGate to enable the following capabilities: 

<table><tr><td>Capability</td><td>Description</td></tr><tr><td>fabric-author</td><td>Allow this FortiGate to load the authentication page provided by EMS to authenticate itself with EMS.</td></tr><tr><td>silent-approval</td><td>Allow silent approval of non-root or FortiGate HA clusters on EMS in the Security Fabric.</td></tr><tr><td></td><td>For an example, see Using EMS silent approval in the Security Fabric on page 4006.</td></tr><tr><td>websocket</td><td>Enable/disable web sockets for this FortiGate. Override behavior using websocket-override.</td></tr><tr><td>websocket-malware</td><td>Allow this FortiGate to request malware hash notifications over websocket.</td></tr><tr><td>push-ca-certs</td><td>Enable/disableyncing deep inspection certificates with EMS.
For an example, see Allowing deep inspection certificates to be synchronized to EMS and distributed to FortiClient on page 4007.</td></tr><tr><td>common-tags-api</td><td>Can receive tag information from New Common Tags API from EMS.</td></tr><tr><td>tenant-id</td><td>Allow this FortiGate to retrieve Tenant-ID from EMS.</td></tr><tr><td>client-avatars</td><td>Allow this FortiGate to retrieve avatars from EMS by fingerprint.</td></tr><tr><td>single-vdom-connector</td><td>Allow this FortiGate to create a VDOM connector to EMS.</td></tr><tr><td>fgt-sysinfo-api</td><td>Allow this FortiGate to send additional info to EMS.</td></tr><tr><td>ztna-server-info</td><td>Allow this FortiGate to send VDOM's ZTNA server information to EMS.</td></tr><tr><td>used-tags</td><td>Allow this FortiGate to send used-tag information to EMS through the FortiOS REST API.
Requires FortiClient EMS 7.4.4 or later.
With the used-tags capability set, FortiGate uses the REST API (fabric/tag_list) to:
• Send the updated used-tag list to EMS when a tag is added, updated, or removed from FortiGate
• Send an empty used-tag list to EMS when a VDOM is added or deleted on FortiGate
• Send all used tags from all VDOMs on FortiGate
• Send all used tags to EMS after a connection between FortiGate and EMS is restored after being down.</td></tr></table>

# Using EMS silent approval in the Security Fabric

FortiClient EMS with Fabric authorization and silent approval capabilities can approve the root FortiGate in a Security Fabric once, and then silently approve remaining downstream FortiGates in the Fabric. Similarly in an HA scenario, an approval only needs to be made once to the HA primary unit. The remaining cluster members are approved silently. 

# To use EMS silent approval:

1. Configure the EMS entry on the root FortiGate or HA primary: 

config endpoint-control fctems ed 

```txt
set status enable  
set name "ems139"  
set fortinetone-cloud-authentication disable  
set server "172.16.200.139"  
set https-port 443  
set source-ip 0.0.0.0  
set pull-sysinfo enable  
set pull-vulnerabilities enable  
set pull-tags enable  
set pull-malware-cache enable  
unset capabilities  
set call-timeout 30  
set websocket-override disable  
next  
end 
```

When the entry is created, the capabilities are unset by default. 

2. Authenticate the FortiGate with EMS: 

```txt
execute fctems verify ems_139 
```

The FortiGate will enable the Fabric authorization and silent approval based on the EMS supported capabilities. 

```txt
config endpoint-control fctems  
edit 1  
set server "172.18.62.12"  
set capabilities fabric-auth silent-approval websocket  
next  
end 
```

3. Configure a downstream device in the Security Fabric (see Configuring the root FortiGate and downstream FortiGates on page 3974 for more details). The downstream device will be silently approved. 

4. Configure a secondary device in an HA system (see HA active-passive cluster setup on page 3601 and HA active-active cluster setup on page 3609 for more details). The secondary device will be silently approved. 

# Allowing deep inspection certificates to be synchronized to EMS and distributed to FortiClient

On FortiClient EMS versions that support push CA certs capability, the FortiGate will push CA certificates used in SSL deep inspection (see Deep inspection on page 2523 for more details) to the EMS server. On the EMS server, the CA certificates can be selected in the managed endpoint profiles so they can be installed on managed endpoints. FortiClient EMS 7.0.1 and later is required to use this feature. 

# To configure deep inspection certificate synchronization to EMS:

1. Configure the EMS Fabric connector: 

```txt
config endpoint-control fctems  
edit 2  
set status enable  
set name "ems138"  
set fortinetone-cloud-authentication disable  
set server "172.16.200.138"  
set https-port 443  
set source-ip 0.0.0.0  
set pull-sysinfo enable  
set pull-vulnerabilities enable  
set pull-tags enable  
set pull-malware-cache enable  
set capabilities fabric-auth silent-approval websocket websocket-malware push-ca-certs  
set call-timeout 30  
set websocket-override disable  
next  
end 
```

2. Apply the certificate to an SSL/SSH profile for deep inspection: 

```batch
config firewallssl-ssh-profile edit"deep-inspection" setcomment"Read-only deep inspection profile." confighttps set ports443 setstatusdeep-inspection end ... set server-cert-mode re-sign set caname"Fortinet_CA_SSL" set untrusted-caname"Fortinet_CA-Untrusted" next end 
```

The default deep inspection profile, CA certificate, and untrusted CA certificates are used in this example. 

3. Configure the firewall policy: 

```txt
config firewall policy edit 1 set name "deep-inspection" set srcinf "port14" set dstinf "port13" set action accept set srcaddr "all" set dstaddr "all" set schedule "always" set service "ALL" set utm-status enable 
```

```txt
set inspection-mode proxy set ssl-ssh-profile "deep-inspection" set av-profile "default" set nat enable next end 
```

4. In EMS, verify that the CA certificate was pushed to EMS: 

a. Go to Endpoint Policy & Components $>$ CA Certificates. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/3047a51138f0b53084d39be9c9fcd8633ba1c53b6c6d73d45384cc47fd5cd07c.jpg)


b. Verify the certificate table to see that the EMS server received the CA certification from the different FortiGates. 

5. Select the CA certificate in the endpoint profile: 

a. Go to Endpoint Profiles $>$ System Settings and edit a profile. The default profile is used in this example. 

b. In the Other section, enable Install CA Certificate on Client and select the Fortinet_CA_SSL certificate for the desired endpoint. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/b3b46d1053bf9825b9328b0c90ecb7475353df51c2cd72f2885bb297e52cb846.jpg)


c. Click Save. 

After the FortiClient endpoint is registered, it receives the CA certificate. When the FortiClient endpoint tries to access the internet through the FortiGate with the firewall policy that has deep inspection, no warning message is displayed. The server certificate is trusted with the installed CA certificate to complete the certificate chain. 

# Verification

Before configuring deep inspection certificate synchronization, a warning message is displayed when a FortiClient endpoint accesses the internet through the FortiGate with the firewall policy that has deep inspection. The FortiClient certificate store does not have the FortiGate's CA that is used in the deep inspection SSL/SSH profile. 

For example, accessing https://www.facebook.com in Chrome shows a warning. In the address bar, clicking Not secure $>$ Certificate opens the Certificate dialog, which indicates that Windows does not have enough information to verify the certificate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/166f41acae7a1e7c6f755d0dc0cd31a7e2f7454163eeb8d2b1906439493f5e82.jpg)


After the EMS profile is pushed to FortiClient endpoint, the expected FortiGate's certificate is shown in its certificate store. 

# To verify the deep inspection certificate synchronization:

1. In Chrome, go to Settings $>$ Privacy and security and open Manage certificates. 

2. Click the Trusted Root Certification Authorities tab. The FortiGate's certificate appears in the list. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/56fd4395e74a97dbda380ef736d084fa736d0396d7a45f8a7a360a6ca85da0d7.jpg)


3. On the FortiClient endpoint using Chrome, go to https://www.facebook.com. The website is displayed. 

4. In the address bar, click the padlock, then click Certificate. The dialog displays the valid certificate information. 

# facebook

Connect with friends and the world around you on Facebook. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/2a27088dd6dd257a0d4f8216a8115c9166e0eece738862d5fdebdcec5b01d26e.jpg)


```txt
English (US) François (Canada) Espanol 中文(简体) 韩国  日本语 Portugues (Brasil) Deutsch Italiano + Sign Up Log In Messenger Facebook Lite Watch People Pages Page Categories Places Games Locations Marketplace Facebook Pay Groups Jobs Oculus Portal Instagram Instagram Local Fundraisers Services Voting Information Center About Create Ad Create Page Developers Careers Privacy Cookies Ad Choices Terms Help
```

# Diagnostics

Use the diagnose endpoint fctems json deep-inspect-cert-sync command in FortiOS to verify the certificate information. In the following example, there are multiple VDOMs with FortiGates in HA mode. 

# To verify the primary FortiGate:

```json
FGT_EC_Primary (global) # diagnose endpoint fctems json deep-inspect-cert-sync  
JSON:  
```  
```
{
    "fortigates": [
        "FG2K5E39169******",
        "FG2K5E39169****"
    ],
    "vdoms": [
        "vdom":"root",
        "certs":[
            "name":"Fortinet_CA_SSL",
            "cert":"----BEGIN CERTIFICATE-----\nMIID5jCCAs6g...Sfu+Q8zE8Crmt6L1X/bv+q\n-----END 
CERTIFICATE-----\n"
        ],
        "name":"Fortinet_CA-Untrusted",
        "cert":"----BEGIN CERTIFICATE-----\nMIID8DCCAtig...3zBbfzP+nVUpC\nZDPRZA==\n-----END 
CERTIFICATE-----" 
    ]
} 
```

```txt
"certs":[ { "name":"Fortinet_CA_SSL", "cert":"----BEGIN CERTIFICATE-----\nMIID5jCCAs6g...Sfu+Q8zE8Crt6L1X/bv+q\n----END CERTIFICATE----\n"} }, { "name":"Fortinet_CA-Untrusted", "cert":"----BEGIN CERTIFICATE-----\nMIID8DCCatig...3zBbfzP+nVUpC\nZDPRZA==\n----END CERTIFICATE----" } ] } ] 
```


To verify the secondary FortiGate:


```txt
FGT_EC_Seondary(global) # diagnose endpoint fctems json deep-inspect-cert-sync  
JSON:  
```
{
    "fortigates": [
        "FG2K5E39169******",
        "FG2K5E39169******"
    ],
    "vdoms": [
        "vdom":"root",
        "certs": [
            "name":"Fortinet_CA_SSL",
            "cert":"----BEGIN CERTIFICATE-----\nMIID5jCCAs6g...Sfu+Q8zE8Crmt6L1X/bv+q\n----END CERTIFICATE-----\n"
        ],
        "name":"Fortinet_CA-Untrusted",
        "cert":"----BEGIN CERTIFICATE-----\nMIID8DCCAtig...3zBbfzP+nVUpC\nZDPRZA==\n----END CERTIFICATE-----\n"
    ]
} 
```

```txt
"name":"Fortinet_CA-Untrusted", "cert":"----BEGIN CERTIFICATE----\nMIID8DCCAtig...3zBbfzP+nVUpC\nZDPRZA==\n-----END CERTIFICATE------" } ] 1 1 
```

# Allowing FortiClient EMS connectors to trust EMS server certificate renewals based on the CN field

When a FortiGate establishes a Fabric connection with FortiClient EMS, the FortiGate must trust the CA that signed the server certificate. Upon the approval of the EMS certificate, the FortiGate saves the CN field and will trust future certificates that are signed by the same CA and have the same CN field. This allows EMS servers to update their certificates at regular intervals without requiring re-authorization on the FortiGate side, as long as the CN field matches. This prevents interruptions to the EMS Fabric connection when a certificate is updated. Previously, upon the user's approval of the certificate, the certificate fingerprint was saved on the FortiGate, and this required the FortiGate to re-authorize the EMS connection each time the server certificate is updated. 

```txt
config endpoint-control fitems edit <id> set trust-ca-cn {enable | disable} next end 
```

This feature is supported for EMS on-premise and cloud connections, and is the default setting. To authorize based on the certificate fingerprint, disable the trust-ca-cn setting. If the setting is changed back to be enabled at a later time, the user will have to re-approve the EMS certificate. 

# To configure the EMS Fabric connector to trust EMS server certificate renewals based on the CN field:

```txt
config endpoint-control fctems  
edit 1  
set status enable  
set name "ems133"  
set dirty-reason none  
set fortinetone-cloud-authentication disable  
set server "172.18.62.35"  
set https-port 443  
set serial-number "FCTEM58822000000"  
set tenant-id "000000000000000000000000000"  
set source-ip 0.0.0.0  
set pull-sysinfo enable  
set pull-vulnerabilities enable  
set pull-tags enable  
set pull-malware-cache enable  
set capabilities fabric-auth silent-approval websocket websocket-malware push-ca-certs 
```

```txt
common-tags-api tenant-id set call-timeout 30 set out-of-sync-threshold 180 set websocket-override disable set interface-select-method auto set trust-ca-cn enable next end 
```

# To verify the configuration:

1. Download the FortiGate configuration file. 

2. Verify the ca-cn-info entry, which lists the trusted CA certificate information. In this example, ems133 connector has trust-ca-cn enabled and ems138 connector has trust-ca-cn disabled. For ems138, the ca-cn-info entry does not appear, and there is a certificate-fingerprint field instead: 

```txt
config endpoint-control fctems
edit 1
set status enable
set name "ems133"
set server "172.18.62.35"
set serial-number "FCTEM58822000000"
set tenant-id "000000000000000000000000000"
set capabilities fabric-auth silent-approval websocket websocket-malware push-ca-certs
common-tags-api tenant-id
set ca-cn-info "C = CA, ST = BC, L = VANCOUVER, O = FTNT, OU = ReleaseQA, CN =
Release_QA, emailAddress = *****@fortinet.comRelease_QA"
next
edit 2
set status enable
set name "ems138"
set server "172.18.62.18"
set serial-number "FCTEM58821000000"
set tenant-id "000000000000000000000000000"
set capabilities fabric-auth silent-approval websocket websocket-malware push-ca-certs
common-tags-api tenant-id
set certificate-fingerprint
"18:51:76:67:EB:4C:31:A1:51:3F:74:F7:8E:1D:47:5C:18:0F:FE:45:DF:52:91:52:37:OB:27:E7:F1:85:5B:
01:8C:7D:FB:2D:C7:D2:CC:FE:4A:E3:0E:A9:2A:1C:27:4D:D2:A6:C5:87:B8:97:98:57:75:10:15:28:EF:A2:2
3:7C"
set trust-ca-cn disable
next
...
end 
```

3. Run diagnostics to view the certificate information: 

```python
# diagnose test application fcnacd 96  
ems_id 1, certificate authority and common name: C = CA, ST = BC, L = VANCOUVER, O = FTNT, OU = ReleaseQA, CN = Release_QA, emailAddress = *****@fortinet.comRelease_QA  
ems_id 1, fingerprint_sha512: 
```

```txt
ems_id 2, certificate authority and common name:  
ems_id 2, fingerprint_sha512:  
18:51:76:67:EB:4C:31:A1:51:3F:74:F7:8E:1D:47:5C:18:0F:FE:45:DF:52:91:52:37:0B:27:E7:F1:85:5B:0  
1:8C:7D:FB:2D:C7:D2:CC:FE:4A:E3:0E:A9:2A:1C:27:4D:D2:A6:C5:87:B8:97:98:57:75:10:15:28:EF:A2:23  
:7C 
```

# FortiClient troubleshooting

# Certificate not trusted

When configuring a new connection to an EMS server, the certificate might not be trusted. 

```txt
FortiClient EMS Status Connection EMS certificate not authorized Refresh Certificate Not authorized Authorized 
```

When you click Authorize, a warning displays: The server certificate cannot be authenticated with installed CA certificates. Please install its CA certificates on this FortiGate. 

In the CLI, an error message displays when you try to verify the certificate: 

```txt
execute fctems verify Win2K16-EMS certificate not configured/verified: 2  
Could not verify server certificate based on current certificate authorities. Error 1--92-60-0 in get SN call: EMS Certificate is not signed by a known CA. 
```

The default FortiClient EMS certificate that is used for the SDN connection is signed by the CA certificate that is saved on the Windows server when FortiClient EMS is first installed. You can manually export and install it on the FortiGate. 

# To manually export and install the certificate on to the FortiGate:

1. Export the EMS certificate on the server that EMS is installed on: 

a. On the Windows server that EMS is installed on, go to Settings $>$ Manage computer certificates. 

b. In the certificate management module, go to Trusted Root Certification Authorities $>$ Certificates. 

c. Right click on the certificate issued by FortiClient Enterprise Management Server and select All Tasks $>$ Export. 

d. The Certificate Export Wizard opens. Click Next. 

e. Select Base-64 encoded X.509, then click Next. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/fd8c68a905032306fa6526820a26bf047323ea7a74f550b59ffbd4881b8d276c.jpg)


f. Enter a file name for the certificate and click Browse to select the folder where it will be located, then click Next. 

g. Review the settings, then click Finish. The certificate is downloaded to the specified folder. 

2. On the FortiGate, import the certificate: 

a. Go to System $>$ Certificate. By default, the Certificate option is not visible, see Feature visibility on page 3855 for information. 

b. Click Import $>$ CA Certificate. 

c. Set Type to File, and click Upload to import the certificate from the management computer. 

d. Click OK. The imported certificate is shown in the Remote CA Certificate section of the certificate table. 

3. Try to authorize the certificate on the FortiGate: 

a. Go to Security Fabric $>$ Fabric Connectors and edit the FortiClient EMS connector. The connection status should now say that the certificate is not authorized. 

b. Click Authorize. The following warning is shown: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/52713cfa894dca67b317a64cf30babaf298e861e656a24e4549b645c42c9290f.jpg)


The warning can also be seen in the CLI: 

```txt
execute fctems verify Win2K16-EMS   
failure in certificate configuration/verification: -4   
Could not verify EMS. Error 1--94-0-401 in get SN call: Authentication denied. 
```

4. Authorize the FortiGate on EMS: 

a. Log in to the EMS server console and go to Administration $>$ Fabric Devices. 

b. Select the serial number of the FortiGate device, then click Authorize. 

5. Try to authorize the certificate on the FortiGate again: 

a. On the FortiGate, go to Security Fabric $>$ Fabric Connectors and edit the FortiClient EMS card. 

b. Click Refresh. 

c. When presented with the EMS server certificate, click Accept to accept the certificate. Your connection should now be successful and authorized. 

d. Click OK. 

# Synchronizing FortiClient ZTNA tags

ZTNA tags (formerly FortiClient EMS tags in FortiOS 6.4 and earlier) are tags synchronized from FortiClient EMS as dynamic address objects on the FortiGate. FortiClient EMS uses zero-trust tagging rules to automatically tag managed endpoints based on various attributes detected by the FortiClient. When the FortiGate establishes a connection with the FortiClient EMS server through the EMS Fabric connector, it pulls zero-trust tags containing device IP and MAC addresses and converts them to read-only dynamic address objects. It also establishes a persistent WebSocket connection to monitor for changes in zero-trust tags, which keeps the device information current. These ZTNA tags can then be used in ZTNA rules, firewall rules, and NAC policies to perform security posture checks. ZTNA tags are displayed in the Device Inventory widget, FortiClient widget, and Asset Identity Center page. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/1f4d81c6a254e39aca3f13e87617053545d4cdd83c23ea9c41f1627cb4596962.jpg)


By enabling ZTNA EMS tag checking in a firewall policy, you can include EMS tag information in the traffic log. 

When primary and secondary ZTNA EMS tag checking is enabled using address groups, the Primary EMS tag and Secondary EMS tag fields will be included in the GUI traffic logs. Likewise, the emstag and emstag2 fields will be included in the CLI traffic logs. 

When using WebSocket, EMS pushes notifications to the corresponding FortiGate when there are updates to tags or other monitored attributes. The FortiGate then fetches the updated information using the REST API over TCP/8013. When WebSocket is not used (due to an override or unsupported EMS version), updates are triggered on demand from the FortiGate side over the REST API. 

If the WebSocket capability is detected, the capabilities setting will automatically display the WebSocket option. You can use the diagnose test application fcnacd 2 command to view the status of the WebSocket connection. 

In the following example, the FortiGate connects to and retrieves ZTNA tags from a FortiClient EMS configured with tagging rules. It is assumed that zero-trust tags and rules are already created on the FortiClient EMS. For more information, see the Zero Trust Tags section of the EMS Administration Guide. 

# To verify zero-trust tags in FortiClient EMS:

1. Go to Zero Trust Tags $>$ Zero Trust Tagging Rules to view the tags. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/711a3f378b18ed9718df7766655f44f268bd36d8fdd1415409dd1c59822c6a27.jpg)


2. Go to Zero Trust Tags $>$ Zero Trust Tag Monitor to view the registered users who match the defined tag. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/7c18f98ae312be77150e41a626506f6a5067092f4f084b3da0f93b387804ad4a.jpg)


# To configure the EMS Fabric connector to synchronize ZTNA tags in the GUI:

1. Configure the EMS Fabric connector: 

a. On the root FortiGate, go to Security Fabric $>$ Fabric Connectors and double-click the FortiClient EMS card. 

b. Set the Status to Enabled for one of the EMS servers. 

c. Enable Synchronize firewall addresses. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/5844ae8b766beea5c262bc0082b1d88299eb5724253047d6c5f06f6f1d503edf.jpg)


d. Configure the other settings as needed and validate the certificate. 

e. Click OK. 

2. Enable ZTNA: 

a. Go to System $>$ Feature Visibility and enable Zero Trust Network Access. 

b. Click Apply. 

3. Go to Policy & Objects $>$ ZTNA and select the ZTNA Tags tab. You will see the ZTNA IP and ZTNA MAC tags synchronized from the FortiClient EMS. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/52564abc28dbae7a9405a04681457dba6f11cff2b1952492906d6e9935ab953c.jpg)


# To configure the EMS Fabric connector to synchronize ZTNA tags in the CLI:

1. Configure the EMS Fabric connector on the root FortiGate: 

```txt
config endpoint-control fctems  
edit 1  
set status enable  
set name "WIN10-EMS"  
set server "192.168.20.10"  
set https-port 443  
set pull-sysinfo enable  
set pull-vulnerabilities enable  
set pull-tags enable  
set pull-malware-cache enable  
set capabilities fabric-auth silent-approval websocket next  
end 
```

2. Verify which IPs the dynamic firewall address resolves to: 

```txt
# diagnose firewalldynamictask   
List all dynamic addresses:   
FCTEMS0000100000_all.registered_clients:ID(51) ADDR(172.17.194.209) ADDR(10.10.10.20)   
...   
FCTEMS0000100000_Low:ID(78) ADDR(172.17.194.209) ADDR(10.10.10.20)   
...   
FCTEMS0000100000_Malicious-File-Detected:ID(190) 
```

ADDR(172.17.194.209) 

ADDR(10.10.10.20) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/fc0b79dd46a871c29d1b6d8caab0d28230a0d4c3a2edf2678c5cbbe17cc3317f.jpg)


When running the FortiGate in multi-VDOM mode, by default, EMS is configured in the global VDOM. All ZTNA tags synchronized with the globally configured EMS are shared by all VDOMs. FortiOS 7.4 and later supports configuring EMS on a per-VDOM basis. See Configuring FortiClient EMS and FortiClient EMS Cloud on a per-VDOM basis for more information. 

# Configuring LAN edge devices

The LAN Edge Devices connector card displays a summary about the FortiGates, FortiAPs, FortiSwitches, and FortiExtenders in the Security Fabric. Information about the device type, number of devices, and number of unregistered and unauthorized devices is displayed. If there are devices that do not have a green checkmark in the Status column, hover over the status message to view the tooltip with required action. In this example, there are FortiAPs and FortiSwitches that are not registered. The tooltip includes a link to the System $>$ Firmware & Registration page to register or authorize the devices. The tooltip for FortiExtenders includes a link to the Network $>$ FortiExtenders $>$ Managed FortiExtenders page to register or authorize the devices. 

Core Network Security Connectors 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/4330bc65b76f828b6f04564357eecea3af02a5a7eb82c21d8253f97798a9aba2.jpg)


# Security Fabric Setup

Fabric Root 

fabric 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/f8f0a162232fc637f037ebccbb461ded2c1895df8c04d3438a64f12d6c2452d5.jpg)


# Logging & Analytics

Enabled 

Disabled 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/5fe943934a64b2f65f6c8b5fe4f646756671f7400e5fdee1947e5aec3d1c6f4d.jpg)


# FortiClient EMs

? Enabled 

10.100.88.5 

# LAN Edge Devices

Device Type 

Device Count 

Status 

FortiGate 

FortiAP 

X FortiSwitch X FortiSwitch 

言 FortiExtender 言 FortiExtender

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/44239537a9a13ccf7ecae2a96c45332a6f8e696e73c54c768bf27d2e5d8b0507.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/40387c1a0ede29b92a3682c601032966d1b4a829fa167e8529c1a208e9ec97cd.jpg)


All authorized & registe 

③devices not registered 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/e71058b527032119d880a7516db3dca6a8212bba5b992234efdc55bc46707b3a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/c0aa2759e3d197a1a7238c875e2dd3a6c91307dfb08b69fdaef90ecf375ce008.jpg)


③devices not registered 

None configured 

Go to the Firmware & Registration page to authorize your FortiGate and handle any other device related concerns. 

Firmware&Registration 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/2f2c8d2c989014878104d6101e06e26a156fab6175c5670576fbcbcb639af58d.jpg)


If the default auto-auth-extension-device settings on the FortiAP or FortiSwitch have been modified, manual authorization in the Security Fabric may not be required. 

For more information about configuring FortiAPs, see Configuring the FortiGate interface to manage FortiAP units and Discovering, authorizing, and deauthorizing FortiAP units. 

For more information about configuring FortiSwitches, see Discovering, authorizing, and deauthorizing FortiSwitch units. 

For more information about configuring FortiExtenders, see Adding a FortiExtender on page 690 and FortiExtender and FortiGate integration. 

The following example shows how to register a FortiSwitch that has been authorized to join the Security Fabric. The procedure is similar for FortiAPs and FortiExtenders. If the device requires authorization, refer to Authorizing devices on page 3490. 

# To register a FortiSwitch:

1. Connect the device to the root FortiGate. 

2. On the root FortiGate, go to System $>$ Firmware & Registration. (Use the same page for a FortiAP, or Network $>$ FortiExtenders $>$ Managed FortiExtenders for a FortiExtender.) 

3. Select the unregistered device and click Register. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/284e398d06ad3e3fe6c9ac70f580f0264bca57d80c06e1b37c839236c09e257a.jpg)


The Device Registration pane opens and the FortiGate verifies the registration information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/f442109466b282d5c1b102bfa255a0a36fd3872d86c62c6b658df043cc5318fa.jpg)


4. Once the registration process is complete, click Close. 

# Configuring central management

The Central Management Fabric connector card on the root FortiGate is used to configure the FortiManager settings, which includes on-premises FortiManager, FortiGate Cloud, and FortiManager Cloud. After the Central Management connector is configured, it automatically synchronizes with any connected downstream devices. 

This topic covers the following central management aspects: 

l Configuring FortiManager 

l Configuring FortiManager Cloud 

# Configuring FortiManager

Once the Central Management Fabric connector is configured, the root FortiGate pushes this configuration to downstream FortiGates. FortiManager provides remote management of FortiGate devices over TCP port 541. The FortiManager must have internet access for it to join the Security Fabric. 

Once configured, the FortiGate can receive antivirus and IPS updates, and allows remote management through FortiManager or the FortiGate Cloud service. The FortiGate management option must be enabled so that the FortiGate can accept management updates to its firmware and FortiGuard services. 

Adding a FortiManager device to the Security Fabric requires the following steps in FortiOS, which can be completed in the GUI or CLI: 

l Specify the FortiManager IP address or domain name. 

l Approve the FortiManager serial number returned by the FortiManager server certificate. This ensures that the administrator is connecting the FortiGate to the desired FortiManager. 

After completing the steps in FortiOS, go to FortiManager to complete the process by authorizing the FortiGate. 

# To add a FortiManager to the Security Fabric in the GUI:

1. On the root FortiGate, go to Security Fabric $>$ Fabric Connectors and double-click the Central Management card. 

2. Set the Status to Enabled. 

3. Set the Type to On-Premises. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/0a6dbec05c583cc74f4fcf83d17c339dc34459c51044f4f56e6d2818aa742390.jpg)


4. Enter the IP/Domain Name of the FortiManager. 

5. Click OK. 

The Verify FortiManager Serial Number pane appears. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/1a7c1c9913b6a7bbaf3263bac5d2ff30287a5cfa469909a8e5bdd550e23f92ad.jpg)


6. Review the serial number, and click Accept. 

The Request Sent & Received pane appears, indicating the FortiGate must be authorized on FortiManager. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/ab2be26afc620776c86df61cdf45fc6d58f1cbed1646e019ff0252742df3c9a5.jpg)


7. Go to FortiManager and authorize the FortiGate. See Authorizing the FortiGate in FortiManager on page 4026. 

8. After the FortiGate is registered, log in to FortiGate again as either read-only or read/write. 

9. Go to Security Fabric $>$ Fabric Connectors and double-click the Central Management card. The Connection Status is updated to Connected. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/1673ccf8a10610601628b2ad25c27fc8a924927b8a2d8dfa4f2aab1680bbf542.jpg)


# To add a FortiManager to the Security Fabric in the CLI:

1. Enter the FortiManager connection information: 

config system central-management set type fortimanager set fmg {<IP_address> | <Domain name>}   
end   
The Serial Number for FortiManager is not entered. In order to verify identity of FortiManager serial number is needed. If serial number is not set, connection will be set as unverified. FortiGate can establish a connection to obtain the serial number now.Do you want to try to connect now? $(y / n)y$ Obtained serial number from FortiManager 172.16.200.1 is: FMGVMSTM2300xxxx Do you confirm that this is the correct serial number? $(y / n)y$ Successfully registered to FortiManager. This device may need to be authorized on FortiManager. Auto firmware upgrade in system.fortiguard has been paused since this FortiGate is now managed by FortiManager. The upgrade will resume automatically when this FortiGate is released from FortiManager. The upgrade status may be viewed using the following command diagnose test application forticldd 13. Any pending automatic patch-level firmware upgrade has been removed 

2. Go to FortiManager and authorize the FortiGate. See Authorizing the FortiGate in FortiManager on page 4026. 

3. If necessary on FortiGate, use the diagnose fdsm central-mgmt-status command to diagnose the connection. 

l If the connection is not yet successful because the FortiManager serial number is not verified, the following information is displayed: 

```txt
diagnose fdsm central-mgmt-status  
Connection status: Handshake  
Registration status: Unknown  
Serial: FMGVMSTM2300xxxx 
```

l If the connection is up, but the FortiGate has not been authorized by FortiManager, the following information is displayed: 

```txt
diagnose fdsm central-mgmt-status Connection status: Up Registration status: Unregistered Serial: FMGVSTM2300xxxx 
```

l If the connection is up, and the FortiGate has been authorized, the following information is displayed: 

```txt
diagnose fdsm central-mgmt-status  
Connection status: Up  
Registration status: Registered  
Serial: FMGVMSTM2300xxxx 
```

# Authorizing the FortiGate in FortiManager

After completing the GUI or CLI steps in FortiOS, go to FortiManager to authorize the FortiGate to complete the process. 

# To authorize the FortiGate in FortiManager:

1. On FortiManager, go to Device Manager and find the FortiGate in the Unauthorized Devices list. 

The unauthorized device list is located in the root ADOM, regardless of the firmware version of the root ADOM or FortiOS. 

2. Select the FortiGate device or devices, and click Authorize in the toolbar. 

3. In the Authorize Device pop-up, adjust the device names as needed, select the appropriate ADOM (if applicable), and click OK. 

For more information about using FortiManager, see the FortiManager Administration Guide. 

# Configuring FortiManager Cloud

This cloud-based SaaS management service is available through FortiManager. This service is included in FortiCloud accounts with a FortiManager Cloud account level subscription (ALCI). 

# Configuring a per-device license

Once the FortiGate has acquired a contract named FortiManager Cloud, FortiCloud creates a cloud-based FortiManager instance under the user account. You can launch the portal for the cloud-based FortiManager from FortiCloud, and its URL starts with the User ID. 

You can use a FortiGate with a contract for FortiManager Cloud to configure central management by using the FQDN of fortimanager.forticloud.com. A FortiGate-FortiManager tunnel is established between FortiGate and the FortiManager instance. 

After the tunnel is established, you can execute FortiManager functions from the cloud-based FortiManager portal. 

# To configure FortiManager Cloud central management:

1. Enable FortiManager Cloud. 

a. Go to Security Fabric $>$ Fabric Connectors and double-click the Central Management card. 

b. Set the Status to Enabled. 

c. Set the Type to FortiManager Cloud. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/051bddf725fcceb3ca105b33b25420bb5cf28d3ddbbe4019b302fee3429e38db.jpg)


# d. Click OK.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/e78f4907d8cb204b3dab9a937d4a04471c37813a5fc0899b30d7eed7f14e7b8e.jpg)


The FortiManager Cloud button can only be selected if you have a FortiManager Cloud product entitlement. 

2. In the FortiManager Cloud instance, go to Device Manager and authorize the FortiGate. See Authorizing devices for more information. 

When using the FortiGate to enable FortiManager Cloud, the FortiGate appears as an unauthorized device. After authorizing the FortiGate, it becomes a managed device. 

In FortiOS, the Security Fabric $>$ Fabric Connectors page now displays green arrow in the Central Management card because FortiManager Cloud is registered. 

# Diagnostics

# To verify the contract information:

```txt
# diagnose test update info contract
...
System contracts:
...
Account contracts:
FMGC,Thu Dec 2 16:00:00 2022
... 
```

# To verify the FortiManager Cloud instance has launched and the FortiGate is registered:

```txt
diagnose fdsm central-mgmt-status  
Connection status: Up  
Registration status: Registered  
Serial: FMGVSTM2300xxxx 
```

# Configuring sandboxing

The Security Fabric supports the following types of FortiSandbox deployments: 

<table><tr><td>Type</td><td>Description</td><td>Requirements</td><td>Next steps</td></tr><tr><td>FortiGate Cloud Sandbox(Forti Sandbox SaaS)</td><td>Files are sent toFortinet's Cloud Sandboxcluster forpost-processing.</td><td>·The FortiGate mustbe subscribed tothe AdvancedMalware Protection(AMP) license,which includes theAV license.</td><td>·Activate andconfigure yourFortiGate CloudSandbox.
·Use post-transferscan with Antivirus.</td></tr><tr><td>FortiGuard Inline 
Malware Prevention 
System</td><td>Files are sent to 
Fortinet's Cloud Sandbox 
cluster for real-time 
processing.</td><td>·The FortiGate must 
  either be 
  subscribed to the 
  Enterprise 
  Protection bundle 
  or have an a la carte 
  Inline Malware 
  Prevention license.</td><td>·Verify your license. 
·Configure your FortiGate. 
·Use Inline Scan with 
  Antivirus. 
·Verify Sandbox 
  detection.</td></tr><tr><td>Forti Sandbox Cloud 
(Forti Sandbox PaaS)</td><td>Files are sent to a 
 dedicated FortiCloud 
 hosted instance of 
 Forti Sandbox for 
 processing.</td><td>·FortiCloud premium 
 license. 
·FortiSandbox 
 Cloud entitlement. 
·The FortiGate and 
 FortiCloud licenses 
 are registered to 
 the same account.</td><td>·Provision your 
 dedicated instance. 
·Configure your 
 FortiGate for post-
  transfer scan or inline 
 scan. 
·Verify Sandbox 
 detection.</td></tr><tr><td>FortiSandbox 
Appliance</td><td>Files are sent to a 
 physical or VM 
 appliance, typically 
 residing on premise, for 
 processing.</td><td>·None</td><td>·Configure your 
 FortiSandbox. 
·Configure your 
 FortiGate for post-
  transfer scan or inline 
 scan. 
·Verify Sandbox 
 detection.</td></tr></table>

To apply sandboxing in a Security Fabric, connect one of the FortiSandbox deployments, then configure an antivirus profile to submit files for dynamic analysis. The submission results supplement the AV signatures on the FortiGate. FortiSandbox inspection can also be used in web filter profiles. 

In a Security Fabric environment, sandbox settings are configured on the root FortiGate. Once configured, the root FortiGate pushes the settings to other FortiGates in the Security Fabric. 

# FortiGate Cloud Sandbox (FortiSandbox SaaS)

FortiGate Cloud Sandbox allows users to take advantage of FortiSandbox features without having to purchase, operate, and maintain a physical appliance. It also allows you to control the region where your traffic is sent to for analysis. This allows you to meet your country's compliance needs regarding data storage locations. 

Users are not required to have a FortiCloud account to use FortiGate Sandbox Cloud. 

The submission to the cloud with a valid FortiGuard Antivirus (AVDB) license is rate limited per FortiGate model. Refer to the Service Description for details. For those without an AVDB license, the submission is limited to only 100 per day. 

To configure FortiGate Cloud Sandbox, you must first activate the connection. Note that FortiGate Cloud Sandbox is decoupled from FortiGate Cloud logging, so you do not need to have a FortiCloud account or have cloud logging enabled. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/5e5ddfad3f3ae7c2e47c52eaa4911a6df24abb0d2e7b6b80890b7976351210ca.jpg)


To ensure proper connectivity to FortiGate Cloud Sandbox, on the FortiGate in Security Profiles $>$ AntiVirus, create a profile with Send files to FortiSandbox for inspection configured, and create a firewall policy with logging enabled that uses the Sandbox-enabled AV profile. 

# To enable FortiGate Cloud Sandbox in the GUI:

1. Go to Security Fabric $>$ Fabric Connectors and double-click the Sandbox card. 

2. Set the Status to Enabled. 

3. Set the Type to FortiGate Cloud. 

4. Select a Region from the dropdown. 

5. Click OK. 

# To activate the FortiGate Cloud Sandbox connection:

```txt
execute forticloud-sandbox region   
0 Europe   
1 Global   
2 Japan   
3 US   
Please select cloud sandbox region[0-3]:3 
```

After a region is selected, the following configuration is added: 

```txt
config system fortiguard set sandbox-region <region> end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/a7a3c67b335090cc81d1fc04ab1975b51921c4836bfa3e210ef5066d2a4a36f7.jpg)


Alternatively, using the execute forticloud-sandbox update command also works. 

# To obtain or renew a FortiGuard antivirus license:

1. See the How to Purchase or Renew FortiGuard Services video for FortiGuard antivirus license purchase instructions. 

2. Once a FortiGuard license is purchased and activated, users are provided with a paid FortiSandbox Cloud license. 

a. Go to Dashboard $>$ Status to view the FortiSandbox Cloud license indicator. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/ca980ace14737927121d98b85b5b36519473eb436f614de36beb05126aec9b30.jpg)


b. Alternatively, go to System $>$ FortiGuard to view the FortiSandbox Cloud license indicator. 

# FortiSandbox Cloud (FortiSandbox PaaS)

FortiSandbox Cloud offers more features and better detection capability. Connecting to FortiSandbox Cloud will automatically use the cloud user ID of the FortiGate to connect to the dedicated FortiSandbox Cloud instance. The FortiGate automatically detects if there is a valid entitlement. 

The following items are required to initialize FortiSandbox Cloud: 

l A FortiCloud premium account. 

l A valid FortiSandbox Cloud contract on the FortiGate. To view contract information in the CLI, enter diagnose test update info. The User ID at the end of the output shows FortiCloud which FortiSandbox Cloud account the FortiGate is connected to. 

l A provisioned FortiSandbox Cloud. See Deploying FortiSandbox Cloud for information. 

# To configure FortiSandbox Cloud in the GUI:

1. Go to Security Fabric $>$ Fabric Connectors and double-click the Sandbox card. 

2. Set the Status to Enabled. 

3. Set the Type to FortiSandbox Cloud. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/3b2f5aa5c4ab7bc85eea6615ace5504d31bb52963251c21d4cf880624ca99bd3.jpg)


If the FortiSandbox Cloud option is grayed out or not visible, enter the following in the CLI: 

config system global set gui-fortigate-cloud-sandbox enable end 

4. Click OK. 

# To configure FortiSandbox Cloud in the CLI:

```txt
config system fortisandbox  
set status enable  
set forticloud enable 
```

set server fortisandboxcloud.com end 

If the FortiGate does not detect the proper entitlement, a warning is displayed and the CLI configuration will not save. 

If the FortiSandbox Cloud is running version 4.0.0 and later, the FortiGate will automatically connect to fortisandboxcloud.com, and then discover the specific region and server to connect to based on which region the customer selected to deploy their FortiSandbox Cloud instance. The FortiGate must have a FortiCloud premium account license and a FortiSandbox Cloud VM license for this functionality. 

# FortiSandbox appliance

FortiSandbox appliance is the on-premise option for a full featured FortiSandbox. Connecting to a FortiSandbox appliance requires that Cloud Sandbox is disabled. 

FortiOS can authenticate FortiSandbox using Fortinet CA certificates. Third-party certificates are not supported. 

By default, FortiOS uses an automatic certificate verification process to authenticate FortiSandbox. In the fabric connector, enable FortiSandbox and enter its IP address. FortiOS connects to FortiSandbox to retrieve and display its serial number for verification. Once verified, FortiOS adds the serial number to the cn (Common Name) field. 

You can also disable automatic certificate verification, and use the CLI to manually configure CA (Certificate Authority) and CN fields for FortiSandbox. 

FortiOS uses the following methods with FortiSandbox: post transfer and inline. Certificate checks and verification have only been implemented for the post-transfer method. 

# To enable FortiSandbox appliance in the GUI:

1. Go to Security Fabric $>$ Fabric Connectors and double-click the Sandbox card. 

2. Set the Status to Enabled. 

3. In the Server field, enter the FortiSandbox device's IP address. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/a6393ef93cc2019f26fd5fb425e9e57036633a4b6643600a14d3dd7d78479eab.jpg)


4. Optionally, enter a Notifier email. 

5. Click OK. A verification message is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/de404e8978421fdfcac9ed32e8dd5a8dad48aeb5572b94c950d53a3916542b67.jpg)


6. Click Accept to verify the correct serial number. 

The serial number is displayed beside Verify FortiSandbox certificate, and the Connection status is Connected. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/1fb6be59285c6aa44aaa146d78edda380192f80d20f76c43d01885608466b5c8.jpg)


# To enable FortiSandbox appliance in the CLI:

1. Enable FortiSandbox and configure its IP address: 

```txt
config system fortisandbox  
set status enable  
set forticloud disable  
set server "172.18.70.76"  
end 
```

2. After the message is displayed, type y to establish a connection and retrieve the FortiSandbox serial number: 

```txt
In order to verify identity of FortiSandbox serial number is needed. If serial number is not set, connection will be set as unverified and access to local config and files will be accessible only with user name/password. FortiGate can establish a connection to obtain the serial number now. Do you want to try to connect now? (y/n)y 
```

3. After FortiOS obtains the FortiSandbox serial number, type y to verify it: 

```txt
Obtained serial number from X509 certificate of FortiSandbox is: FSA3KET321000049  
Serial number from certificate MUST be the same as serial number observed in FortiSandbox.  
If these two serial numbers don't match, connection will be dropped.  
Please make sure the serial numbers are matching.  
Do you confirm that this is the correct serial number? (y/n)y 
```

FortiOS adds the serial number to the cn field. 

4. Show the FortiSandbox settings to verify the CN field: 

```txt
show system fortisandbox  
config system fortisandbox  
set status enable  
set server "172.18.70.76"  
set cn "FSA3KET321000049"  
end 
```

5. Check the FortiSandbox connection status: 

```txt
execute system fortisandbox test-connectivity Reachable. 
```

# To configure CN and CA fields in the CLI:

1. Configure the fabric connector with CN and CA fields: 

```txt
config system fortisandbox  
set status enable  
set server "172.18.70.76"  
set ca "Fortinet_CA_Backup"  
set cn "FSA3KET321000049"  
set certificate-verification disable  
end 
```

2. Check the connection status: 

```txt
execute system fortisandbox test-connectivity Reachable 
```

# Authorizing the FortiGate from FortiSandbox Cloud and a FortiSandbox appliance

Once the FortiGate makes a connection to the FortiSandbox Cloud or appliance, the FortiGate must be authorized. See FortiGate devices in the FortiSandbox Administration guide for information. 

# Antivirus profiles

An antivirus profile must be configured to send files to the sandbox. Once submitted, sandbox inspection is performed on the file to detect malicious activities. The FortiGate can use the dynamic malware detection database from the sandbox to supplement the AV signature database. See Using FortiSandbox posttransfer scanning with antivirus on page 2093 for more information. 

FortiSandbox inline scanning is supported on FortiSandbox appliances in proxy and flow mode. When inline scanning is enabled, the client's file is held while it is sent to FortiSandbox for inspection. Once a verdict is returned, the appropriate action is performed on the held file. If there is an error or timeout on the FortiSandbox, the FortiGate's configuration determines what to do with the held file. See Using FortiSandbox inline scanning with antivirus on page 2095 for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/ef772768e533d785a36b559baf3abb159a19d962e593118d1c3c5a2f38b25c24.jpg)


Inline scanning requires FortiSandbox version 4.2 or later. 

# Web filter profiles

Sandbox inspection can be used in web filter profiles. The FortiGate uses URL threat detection database from the sandbox to block malicious URLs. See Block malicious URLs discovered by FortiSandbox on page 2162 for more information. 

# FortiSandbox Files FortiView monitor

In the FortiSandbox Files FortiView monitor, users can select a submitted file and drill down to view its static and dynamic file analysis. The full FortiSandbox report can be downloaded in PDF format. This feature works with FortiGate Cloud Sandbox, FortiSandbox Cloud, and FortiSandbox appliance. FortiSandbox must be running version 3.2.1 and later. 

PDF reports are downloaded on-demand. By default, only 10 are kept in memory. PDFs are deleted from memory after 24 hours. 

# Prerequisites:

1. Add FortiSandbox to the Security Fabric. 

2. Configure an AV profile with Send files to FortiSandbox for inspection enabled (see Using FortiSandbox post-transfer scanning with antivirus on page 2093). 

3. Configure a firewall policy with the AV profile that allows traffic to the internet. 

4. Add the Top FortiSandbox Files FortiView monitor (see Adding FortiView monitors on page 169). 

5. On a client PC, attempt to download a suspicious file. 

# To view the FortiSandbox analysis and download the PDF:

1. Go to Dashboard $>$ FortiSandbox Files. The entry appears in the table, but the analysis is not available yet because the Status is Pending. The default view is Files. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/a3251439960a815e97e91c5d2892fb7113a7f4f1261e11cf93ae1665d9d1554c.jpg)


2. After about five to ten minutes, refresh the table. The analysis is now available. 

3. Select the entry, then right-click and select Drill Down to Details. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/8ac3804b7bb67fc929ef2ef8b9e2007dbd1eecb799ba91171681ecb6dd50e70b.jpg)


The Sandbox File Analysis Drill Down pane opens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/7218f0fe68d8af213b1c6d556235e914c8ede5568d094709aeb51e28f63a81a0.jpg)


4. Click Download full report to download the detailed PDF report. 

5. Change the view to Reports to verify that the file was downloaded successfully. The reports contains FortiSandbox job information and detailed file information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/d7dd931096faa74f31391b27bb7a56342cba2da6f01376c1d4080ee8c5fc2eb7.jpg)


When the file type is not supported, a warning message appears that the file was not scanned when the Sandbox File Analysis Drill Down pane opens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/228b943285428b74f81cf46926e8341bb36923d76c18cd20c05e5b4e67df8596.jpg)


UnabletodownloadFortiSandboxfileanalysis.Filemaynothavebeen scannedbytheFortiSandboxduetoinvalidfiletype.Pleasecheckon theFortiSandboxtoseeverifyisfilereceivedaVMscan. 

To change the maximum number of PDFs kept in memory: 

# diagnose test analytics-pdf-report max <integer> 

The range is 1 - 10, and the default is 10. After the FortiGate is restarted, this value will revert to the default. 

# Connecting to FortiTelemetry agents

This topic applies only to a FortiGate acting as a FortiTelemetry Controller with FortiTelemetry enabled on the System $>$ Feature Visibility page. For a summary of FortiTelemetry-related tasks that you can do in FortiOS, see FortiTelemetry on page 123. See also FortiTelemetry Administration Guide. 

The FortiTelemetry Controller connects to FortiTelemetry agents through the Telemetry connector. The following agent connection methods are supported: 

l FortiTelemetry Controller automatically discovers telemetry agents and displays them in the Telemetry connector for manual authorization. You must authorize each agent before the controller can use it. 

l You can configure pre-authorized telemetry connectors, and FortiTelemetry Controller uses the connectors to automatically authorize discovered telemetry agents for use. 

FortiTelemetry agents are either hardware-based or software-based. Deployed agents must be in the same subnet as the internal interface of the FortiTelemetry Controller. 

After FortiTelemetry agents are authorized, a telemetry address with the agent's name and Telemetry subtype is automatically created. 

# Viewing the Telemetry connector and agents

The Telemetry connector displays the number of FortiTelemetry agents. Edit the Telemetry card to display the list of agents, and edit each agent to display and edit its details. 

# To view the Telemetry connector and FortiTelemetry agents:

1. Go to Security Fabric > Fabric Connectors. The Telemetry connector is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/6d8d79eb92400a2363e84b6f87570b5a73381b5a517a6307cde8d6ab960177f0.jpg)


Telemetry 

Status 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/78ea2b50e942176b35d70a47a9ee3e3ee96726c30f187a8a2148fffc9aa6ad99.jpg)


Enabled 

Agents 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/dd6bb8ad212c1c03bc5de4ff55e638fa1b2ac541487c62bf245c6c54a1d2e80b.jpg)


Monitored Tasks 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/cf2f028a7e70c54efcf69099a591d5e1323f7bce89d8fdd8b19e5c22a9cf0fb7.jpg)


<table><tr><td>Status</td><td>Status of FortiTelemetry: Enabled or Disabled.</td></tr><tr><td>Agents</td><td>The number of online, authorized FortiTelemetry agents discovered by the FortiTelemetry Controller.</td></tr><tr><td>Monitored Tasks</td><td>Number of tasks being monitored by the FortiTelemetry agents based on the configured telemetry profile(s) selected in the firewall policy used by the FortiTelemetry Controller.</td></tr></table>

2. Click the Telemetry connector, and click Edit. The FortiTelemetry Settings pane opens. 

FortiTelemetry agents are grouped by interface. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/87ed145f777862bc8aa537414f28c3f7168a54a0318ec7a88a5d25a56000c6cb.jpg)


<table><tr><td>Create new</td><td>Click to create pre-authorized Telemetry connectors to automatically authorize FortiTelemetry agents. See Configuring pre-authorized telemetry connectors on page 4041.</td></tr><tr><td>Name</td><td>Name of the FortiTelemetry agent.</td></tr><tr><td>Status</td><td>Status of the FortiTelemetry agent.
Change the status by hovering over the status to display the Edit icon.
Click Edit to choose Authorization, Unauthorized, or Reject and click Apply.</td></tr><tr><td>Agent Profile</td><td>Profile assigned to the agent when FortiTelemetry Controller discovers the agent.
FortiTelemetry Controller automatically creates and assigns the following profiles when no pre-configured profiles exist:
• The Auto-WINDOWS agent profile is assigned to software agents.
• The Auto-FTL100G agent profile is assigned to hardware agents.
• The Auto-MACOS agent profile is assigned to software agents.
Agent profile details can be viewed in the CLI using the config telemetry-controller agent-profile command.</td></tr><tr><td>Agent Model</td><td>Model of the agent: Windows for software agents and FTL100G for hardware agents.</td></tr><tr><td>Agent Version</td><td>Agent version.</td></tr><tr><td>IP</td><td>IP address of the FortiTelemetry agent.</td></tr></table>

3. Select an agent to access additional buttons, such as Edit, Delete, and More. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/d19e554846cc9df47961b03f54a524d4c25583fbeea63ee4564c1d377ddad701.jpg)


4. Select an agent and click Edit. The Telemetry Agent pane opens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/10fe7e232df6795e89828bf2ba8afbdbdbc6d89ef9a7f68478463bf3b0c4589e.jpg)


5. Click OK to close the Telemetry Agent pane. 

6. Click Cancel to close the FortiTelemetry Settings pane. 

# Authorizing discovered FortiTelemetry agents

The FortiTelemetry Controller automatically discovers FortiTelemetry agents, displays them in the Telemetry connector, and assigns to each agent a profile. 

You must manually authorize each discovered FortiTelemetry agent before the FortiTelemetry Controller can use it. 

Some settings can be edited in the GUI or CLI, such as adding an alias or comment or changing the authorization status. 

# To authorize FortiTelemetry agents in the GUI:

1. Go to Security Fabric $>$ Fabric Connectors. 

2. Click the Telemetry connector, and click Edit. The FortiTelemetry Settings pane opens. 

3. Select an agent, and click More $>$ Set Status $>$ Authorize. 

# To authorize FortiTelemetry agents in the CLI:

1. By default, automatically discovered telemetry agents are unauthorized, but you can authorize each agent after it connects to FortiGate. 

```txt
config telemetry-controller agent  
edit "FT100GTK24000002"  
set authz authorize  
next  
end 
```

# To edit FortiTelemetry agent settings in the GUI:

1. Go to Security Fabric $>$ Fabric Connectors. 

2. Click the Telemetry connector, and click Edit. The FortiTelemetry Settings pane opens. 

3. Select an agent, and click Edit to view or edit the following options on the Telemetry Agent pane: 

<table><tr><td>Name</td><td>Displays the name of the FortiTelemetry agent. You cannot change the name.</td></tr><tr><td>Alias</td><td>Enter an alias for the FortiTelemetry agent.</td></tr><tr><td>Authorization</td><td>Change the authorization status to Authorization, Unauthorized, or Reject.</td></tr><tr><td>Agent Profile</td><td>Displays the assigned agent profile. You cannot change the profile.</td></tr><tr><td>Comments</td><td>Enter optional comments to help identify the agent.</td></tr></table>

4. Click OK to save changes. 

# Configuring pre-authorized telemetry connectors

You can configure telemetry connectors to automatically authorize agents after they connect to the FortiTelemetry Controller. You must know the agent name to configure pre-authorized telemetry connectors. The agent name is used to match the discovered agent to the corresponding telemetry connector. 

You can create and use a custom agent profile, or you can use a default agent profile (Auto-WINDOWS and Auto-MACOS for software agents, and Auto-FTL100G for hardware agents) if the FortiTelemetry Controller has created a default agent profile. 

If you create an agent profile, ensure that the model in the agent profile matches the type of agent used. 

# To create agent profiles in the CLI:

1. Create an agent profile for the type of agent you are using. 

A profile for hardware agents should use the ftl-100g model, and a profile for software agents should use the windows or macos model. 

```txt
config telemetry-controller agent-profile edit "WINDOWS-pre-auth" set comment dev win devices set model windows next edit "FTL100G-pre-auth" set comment hardware set model ftl-100g next edit "MACOS-pre-auth" set comment dev macos devices set model macos next end 
```

# To create pre-authorized telemetry connectors in the GUI:

1. Go to Security Fabric $>$ Fabric Connectors. 

2. Click the Telemetry connector, and click Edit. The FortiTelemetry Settings pane opens. 

3. Click Create New, and set the following options on the Telemetry Agent pane: 

<table><tr><td>Name</td><td>Enter the agent name.</td></tr><tr><td></td><td>The name starts with FTLWIN for Windows agents, FTLMAC for macOS agents and FT100G for hardware agents.</td></tr><tr><td>Alias</td><td>(Optional) Enter an alias for the FortiTelemetry agent.</td></tr><tr><td>Authorization</td><td>Select Authorization.</td></tr><tr><td>Agent Profile</td><td>Select an agent profile. Ensure the model configured in the profile matches the type of agent.</td></tr><tr><td>Comments</td><td>(Optional) Enter optional comments to help identify the agent.</td></tr></table>

4. Click OK. The telemetry connector is displayed in the uncategorized list until the FortiTelemetry Controller discovers the corresponding telemetry agent and uses the connector to automatically authorize the agent and assign a status of Online. 

# To create pre-authorized telemetry connectors in the CLI:

1. Create a pre-authorized telemetry connector for each agent to specify the agent name, authorization, and agent profile. 

The name starts with FTLWIN for Windows agents, FTLMAC for macOS agents and FT100G for hardware agents. 

```tcl
config telemetry-controller agent  
edit "FT100GTK24000007"  
set alias "FTL100G"  
set authz authorized  
set agent-profile "FTL100G-pre-auth"  
next  
edit "FTLWIN8662451639"  
set alias "WINDOWS-108"  
set authz authorized  
set agent-profile "WINDOWS-pre-auth"  
next  
edit "FTLMAC0123456789"  
set alias "macOS"  
set authz authorized  
set agent-profile "MACOS-pre-auth"  
next  
end 
```

# Connecting to FortiData

Fabric connectors are used to integrate FortiData with FortiGate. You must configure both FortiData and FortiGate to establish the connection between them. Configure the products in the following order: 

1. On FortiData, configure a fabric connector to FortiGate, and add FortiGate as an allowed device. See Connecting FortiData to FortiGate on page 119. 

2. On FortiGate, enable FortiData. See Enabling FortiData on page 4042. 

3. On FortiGate, authorize FortiData. See Authorizing FortiData on page 4043. 

Information about Diagnostics on page 4044 is also included. 

See FortiData labels on page 2488 for information about using FortiData labels. 

# Enabling FortiData

FortiData can be enabled only in the CLI. 

# To enable FortiData in the CLI:

# 1. In FortiOS, enable FortiData:

```txt
config system fortidata set status enable unset source-ip set interface-select-method auto set vrf-select 0 end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>status {enable | disable}</td><td>Enable/disable FortiData.</td></tr><tr><td>source-ip &lt;string&gt;</td><td>Source IPv4 address used to communicate with FortiData.</td></tr><tr><td>interface-select-method {auto | sdwan | specify}</td><td>Specify how to select outgoing interface to reach server.
• auto: Set outgoing interface automatically.
• sdwan: Set outgoing interface by SD-WAN or policy routing rules.
• specify: Set outgoing interface manually.</td></tr><tr><td>vrf-select</td><td>VRF ID used for connection to server (0 to 511, default = 0).</td></tr></table>

# Authorizing FortiData

On FortiGate, authorize FortiData to establish a connection between the two products. 

# To authorize FortiData:

1. On the Security Fabric $>$ Fabric Connectors page, click the FortiData card and select Authorize. Accept the certificate and verify that the status of the FortiData card changes to Online. 

<table><tr><td colspan="9">Core Network Security Connectors</td></tr><tr><td colspan="9">Security Fabric Setup</td></tr><tr><td>Role</td><td colspan="4">Fabric Root</td><td colspan="2">Logging &amp; Analytics</td><td colspan="2">FortiClient EMS</td></tr><tr><td>Fabric name</td><td colspan="4">fabric</td><td>FortiAnalyzer</td><td>Connected</td><td>ems-local</td><td>Connected</td></tr><tr><td colspan="5">LAN Edge Devices</td><td>Cloud Logging</td><td>Disabled</td><td colspan="2">IP address</td></tr><tr><td>Device Type</td><td>Device Count</td><td>Status</td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>FortiGate</td><td>9</td><td>All authorized &amp; registered</td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>FortiAP</td><td>0</td><td>None configured</td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>FortiSwitch</td><td>1</td><td>device not registered</td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>FortiExtender</td><td>0</td><td>None configured</td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td colspan="9">Security Fabric Connectors</td></tr><tr><td colspan="9">External Connectors</td></tr><tr><td colspan="9">Asset Identity Center</td></tr><tr><td colspan="9">Workshop</td></tr><tr><td colspan="9">Log &amp; Report</td></tr><tr><td colspan="9">Central Management</td></tr><tr><td rowspan="3">Status</td><td rowspan="3" colspan="4">Disabled</td><td>FortiSandbox</td><td>Telemetry</td><td>FortiMail</td><td>FortiData</td></tr><tr><td>FortiSandbox</td><td>Status</td><td>Serial FVM01TM25000400</td><td>Serial FDTVM</td></tr><tr><td>Status</td><td>Disabled</td><td>Status Waiting for Authorization Method Certificate</td><td>Status Online</td></tr><tr><td colspan="9">Fabric Connector</td></tr><tr><td>Name</td><td colspan="4">FEVM</td><td colspan="2">Fabric Connector</td><td colspan="2">Fabric Connector</td></tr><tr><td>Status</td><td colspan="4">Offline</td><td>NAME</td><td>FGVM</td><td>Name FGVM</td><td>FGVM</td></tr><tr><td rowspan="3">Method</td><td rowspan="3" colspan="4">Certificate</td><td>Serial</td><td>FGVM</td><td>Serial FGVM</td><td>Serial FGVM</td></tr><tr><td>Status</td><td>Offline</td><td>Status Offline</td><td>Status Offline</td></tr><tr><td>Method</td><td>Serial Number</td><td>Method Serial Number</td><td>Method Serial Number</td></tr></table>

To further verify the authorization status in FortiData, go to the Fabric $>$ Connector page and ensure that the authorization status is Authorized. 

# Fabric   Connector

# Enable Security Fabric

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/af4e477b5bc59fb283072446067b5a2da1c6a70f3d66d1b398b688d29996104d.jpg)


# FortiGate Root IP Address

# Management IP Adress

# Authorization Status

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/27adcc182f16ac5efbfedfae10ea41b96bf377badd4762dc0ca0225667758eb8.jpg)


# Authorized

# Port

443 

2. Go to the Log & Report $>$ System Events page and verify the log stating that the FortiGate is successfully connected to the FortiData. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/23f6859ed992145736e77d72781a330ca83d7cad333cdd1197256fbe77454c67.jpg)


# Diagnostics

Use the following diagnose commands to debug FortiData integration issues: 

l Verify the integration is successful and a list of supported file types is returned: 

```txt
diagnose sys icb status  
current time 2025-06-18 15:32:39 -07:00  
icb.status_update.count: 21  
icb.status_update.last.time: 1750282634  
icb.status_update.last.age: 3325 
```

```txt
icb.status_updateated.last.local: 2025-06-18 14:37:14 -0700  
======== fai ____________  
icb.state: stop  
icb.file_type_list: not available  
______________ fsa ____________  
icb.state: stop  
icb.file_type_list: not available  
______________ fortidata ____________  
icb.state: ready  
icb.file_type_list:  
ft.1: AVFT_JAVASCRIPT (7)  
ft.2: AVFT_MSOFFICE (10)  
ft.3: AVFT_PDF (42)  
ft.4: AVFT_MSOFFICEX (52)  
ft.5: AVFT_C_CPP (110)  
ft.6: AVFT_JPEG (1006)  
ft.7: AVFT_GIF (1007)  
ft.8: AVFT_TIFF (1008)  
ft.9: AVFT_PNG (1009)  
ft.10: AVFT_BMP (1010)  
icb.file_type Extensions:  
ext.1: avif  
ext.2: cer  
ext.3:cfg  
ext.4: conf  
ext.5: crt  
ext.6: csv  
ext.7: env  
ext.8: go  
ext.9: ini  
ext.10: java  
ext.11:jpeg  
ext.12: json  
ext.13:key  
ext.14:kt  
ext.15: md  
ext.16: odp  
ext.17: ods  
ext.18: odt  
ext.19:p7b  
ext.20:pem  
ext.21: php  
ext.22:py  
ext.23:rtf  
ext.24:service  
ext.25:sh  
ext.26:tiff  
ext.27:toml  
ext.28:txt  
ext.29:webp  
ext.30:yaml 
```

ext.31: yml 

l Show statistics: 

# diagnose sys icb stats 

l Restart the ICB manager daemon: 

# diagnose sys icb restart 

l Query FortiData-related information: 

# diagnose sys fortidata {labels | local-labels | service-ip} 

# Configuring supported connectors

The Supported Connectors card displays the icons of different Fortinet devices that support full Security Fabric integration. Configuration of supported connectors requires some configuration on FortiOS and some configuration on the supported connector device. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/9c5d60d9b91b47df5b48c125921fd9553b346baecd77e2d70ff34cd47a0b6874.jpg)


Click a device name card to access documentation that explains how configure it in the Security Fabric. 

# Supported connectors overview

The following is an overview of how to add supported connectors to the Security Fabric: 

1. In FortiOS, ensure Security Fabric is enabled, and prepare the root FortiGate for communication with supported Security Fabric devices. See Preparing FortiGate for supported Security Fabric devices on page 4047. 

2. (Optional) Configure pre-authorization of the supported Security Fabric device. See Configuring preauthorization of supported Security Fabric devices on page 4049. 

3. On the supported Security Fabric device, configure the device to join the Security Fabric. See: 

l Configuring FortiDeceptor on page 4055 

l Configuring FortiMail on page 4056 

l Configuring FortiMonitor on page 4057 

l Configuring FortiNAC on page 4058 

l Configuring FortiNDR on page 4060 

l Configuring FortiTester on page 4060 

l Configuring FortiVoice on page 4062 

l Configuring FortiWeb on page 4063 

4. Wait for the supported Security Fabric device to establish a connection with the root FortiGate in the Security Fabric. 

5. In FortiOS, authorize the supported Security Fabric device. See Authorizing supported connectors on page 4054. 

If the supported device is pre-authorized, you can skip this step. 

6. In FortiOS, go to Security Fabric $>$ Physical Topology or Security Fabric $>$ Logical Topology to view information about the authorized device. 

# Preparing FortiGate for supported Security Fabric devices

Before adding supported Security Fabric devices to FortiGate, ensure the following: 

l On FortiGate, ensure that Security Fabric is enabled. 

l On the root FortiGate of the Security Fabric, ensure that Allow other Security Fabric devices to join is enabled. 

l On the root FortiGate, ensure that the appropriate interface is enabled to listen for supported Fabric devices. 

l (As needed) On the root FortiGate, ensure that Allow downstream device REST API access is enabled, if the device requires REST API access to the root FortiGate, and select an administrator profile. 

The minimum permission required for the selected Administrator profile is Read/Write for User & Device (set authgrp read-write). 

See Configuring the root FortiGate and downstream FortiGates on page 3974 for details. 

Although optional, you can configure pre-authorization of the supported Fabric device on the root FortiGate. Pre-authorized devices can join the Security Fabric at any time, and do not require manual authorization in FortiOS. See Configuring pre-authorization of supported Security Fabric devices on page 4049. 

The following table identifies commands used for adding supported devices to the Security Fabric. 

# Command

config system interface edit <port name> set allowaccess 

# Description

Specify management access to the port for the supported Security Fabric device. 

<table><tr><td>Command</td><td>Description</td></tr><tr><td>{protocols} next end</td><td></td></tr><tr><td>config system csv set status enable</td><td>Enable the Security Fabric on FortiGate.</td></tr><tr><td>config system csv set group-name &lt;string&gt;</td><td>Specify a group name for the Security Fabric.</td></tr><tr><td>config system csv set downstream-access enable</td><td>On the root FortiGate of the Security Fabric, enable downstream access.</td></tr><tr><td>config system csv set downstream-accprofile &lt;string&gt;</td><td>Specify the administration profile used for REST API access.</td></tr><tr><td>config system csv config trusted-list</td><td>Configure pre-authorization for a device.</td></tr></table>

In this example FortiNDR is added to the Security Fabric using the CLI. 

# To add FortiNDR to the Security Fabric in the CLI:

1. Configure the interface to allow other Security Fabric devices to join: 

```txt
config system interface edit "port1" set allowaccess ping https ssh http fgfm fabric next end 
```

2. Enable the Security Fabric: 

```txt
config system csv  
set status enable  
set group-name "fabric-ai"  
end 
```

3. In FortiNDR, configure the device to join the Security Fabric: 

```txt
config system csv  
set status enable  
set upstream-ip 10.6.30.14  
set management-ip 10.6.30.251  
end 
```

4. Authorize the FortiNDR in FortiOS: 

```tcl
config system csv  
config trusted-list  
edit "FAIVMSTM21000000"  
set authorization-type certificate  
set certificate "***********"  
next  
end 
```

# Configuring pre-authorization of supported Security Fabric devices

When the serial number or certificate for a supported Security Fabric device is added to the trusted list on the root FortiGate, the device can join the Security Fabric as soon as it connects. 

Pre-authorization is optional. When a supported Security Fabric device connects to the Security Fabric without pre-authorization configured, you can manually authorize the device in FortiOS. See Authorizing supported connectors on page 4054. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/597b72102ea076c392c860f42188325df38dceff9a73a22cb9afb500bbda48ce.jpg)


Before you can configure pre-authorization with a certificate, you must download the certificate for the device to your management computer. 

# To configure pre-authorization in the GUI:

1. On the root FortiGate, go to Security Fabric $>$ Fabric Connectors and double-click the Security Fabric Setup card. 

2. In the Device authorization field and click Edit. The Device Authorization pane opens. 

3. Click Create New to add a new device for pre-authorization. 

4. Enter the device name in the Name field. 

5. Select the Authorization type, either Serial Number or Certificate. 

6. If Certificate is selected, click Browse to upload the certificate from the management computer for the supported Security Fabric device. 

7. Set the Action to Accept. 

8. Click OK and add more devices as required. 

9. Click OK. 

# To configure pre-authorization in the CLI:

This example shows how to configure pre-authorization of a FortiVoice with a certificate. 

```tcl
config system csv  
config trusted-list  
edit "<name>"  
set action accept  
set authorization-type certificate  
set certificate "--BEGIN CERTIFICATE--" 
```

```lua
<encrypted_certificate_data>   
...   
---END CERTIFICATE----" next end   
end 
```

# Pre-authorizing using the FortiMail certificate

In this example, FortiMail is configured for pre-authorization using a certificate. 

# To pre-authorize FortiMail using a third-party or default certificate:

1. Log in to FortiMail. 

2. Download the certificate. For example, in Chrome: 

a. In the left side of the address bar, click the icon to view the site information. 

b. Click Certificate. 

c. Click the Details tab, then click Copy to File. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/93aa03fdf931b5b6bea9dceaab45f57b52f9699a53ed39bb880084424d309d5c.jpg)


d. The Certificate Export Wizard opens. Click Next to continue. 

e. For the file format, select Base-64 encoded X.509 (.CER), then click Next. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/e3b9c19ac98a63af7821e512246ed5b2c1490ab30591d595789b90270ef2449a.jpg)


f. Browse to the folder location and enter a file name, then click Next. 

g. Click Finish, then click OK to close the dialog box. 

3. In FortiOS, go to Security Fabric $>$ Fabric Connectors and double-click the Security Fabric Setup card. 

4. Beside Device authorization, click Edit $>$ Create New and configure the following: 

a. Enter the FortiMail serial number. 

b. Set the Authorization type to Certificate. 

c. Click Browse to upload the .CER file you saved previously. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/155e0c9b4ccea61bc3c42e319ae1b323648ac22c971225951461f157e25bfdc4.jpg)



d. Click OK.


# Pre-authorizing using the FortiVoice certificate

In this example, FortiVoice is configured for pre-authorization using a certificate. 

# To pre-authorize a FortiVoice using a third-party or default certificate in the GUI:

1. Log in to the FortiVoice. 

2. Download the certificate. For example, in Chrome: 

a. In the left side of the address bar, click the icon to view the site information. 

b. Click Certificate. 

c. In the Certificate window, click the Details tab, then click Copy to File. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/51fb72be9b83d6ccbbabab651535ed8f680fbf24c7c342f1716b02d6ee8e7691.jpg)


# Certificate

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/48c84fef2f260bfefa6d721b9b3c27c4d42b5543083db92ba4eb0c1c1202fcca.jpg)


# General

# Details

# Certification Path

# Show:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/72ce6f9a53090e770f31efae90684fc9184c706a3fbf4c70e355586e71e85aec.jpg)


# Value

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/ddfe875e58558cbb3d8401ab2d58e7e205848ff8be9a9f5936970464dfdc28ca.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/0b966a81284787f7d6b5410d4d3125ea91acf82b1ef09d754e7be4ff0b6914e0.jpg)


# Field

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/36afb75286e38fa1149a77444d76cbb2f3ddab3bdd0f564017700354602a887f.jpg)


Serial number 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/d1d86437a7d6b88a339a945b3324d77ba3827e582c3aa3262ddfd10650ff5aef.jpg)


Signature algorithm 

Signature hash algorithm 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/1f02a8209f65f1efe4998579d912eb8241b0ed54dca04caf7f9c9b501e4865f0.jpg)


Issuer 

E $=$ support@fortinet.com 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/aa389c948664f0bae0459d1e836d33cd9bccdc32d470bff9107054c9cb42fe86.jpg)


For tiVoiceEnterprise 

ou $=$ For tiVoiceEnterprise 

0 $=$ Fortinet 

L $=$ Sunnyvale 

S $=$ California 

c = Us 

sha256RSA 

sha256 

support@fortinet.com, suppo... 

Friday, July 3, 2015 10:31:14.... 

Monday, January 18, 2038 8.:... 

suppart@fartinet.com.Fortivo. 

RSA (7048 Rits) 

Copy to File... 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/343a86a06314e212d497ab743ed12d1aed106b43c166693b32fc163b37f0d714.jpg)


d. The Certificate Export Wizard opens. Click Next. 

e. Set the format to Base-64 encoded X.509 (.CER), then click Next. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/13388c79558638055b39ca4ebc33f8361f8fff478737faa1691288fa640622bb.jpg)


f. Browse to the folder location, enter a file name, then click Next. 

g. Click Finish, then click OK to close the wizard. 

3. In FortiOS, go to Security Fabric $>$ Fabric Connectors and double-click the Security Fabric Setup card. 

4. Beside Device authorization, click Edit. 

5. Click Create New and enter the following: 

a. In the Name field, enter the FortiVoice serial number. 

b. Set the Authorization type to Certificate. 

c. Upload the .CER file. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/df1caafe1aad5c9210f2fd4823631451e5a5c1acd5ffbf59cdc348c7a99968a7.jpg)


d. Click OK, then close the Device authorization pane. 

# Pre-authorizing using the FortiWeb certificate

In this example, FortiWeb is configured for pre-authorization using a certificate. 

# To authorize a FortiWeb to join the Security Fabric in FortiOS:

1. Go to Security Fabric $>$ Fabric Connectors and double-click the Security Fabric Setup card. 

2. Beside Device authorization, click Edit. The Device authorization pane opens. 

3. Add the FortiWeb: 

a. Click Create New and enter a device name. 

b. For Authorization type, select Certificate. 

c. Click Browse to upload the certificate. 

d. For Action, select Accept. 

e. Click OK. The FortiWeb appears in the table. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/3e89d69327ea2b03a4784492db10faafa50f7add0e805d7f822f39f3b44ede22.jpg)


# Authorizing supported connectors

Supported connectors can be authorized from the Security Fabric $>$ Fabric Connectors page. 

For information about authorizing other devices, see Authorizing devices on page 3490. 

# To authorize a supported connector in the GUI:

1. Go to Security Fabric $>$ Fabric Connectors , either by selecting it in the tree menu, or clicking the link in the notification center dropdown. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/4229ec8eabc14c15eb2f47b195b85508201be0405416c2b758f77a9750a7fe54.jpg)


2. In the Security Fabric Connectors section, click on the card of the unauthorized device, and select Authorize. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/8168aa0ec1a09307fb0664cd7417d3c20d33878525d24e6129b3afb45846b34d.jpg)


3. Verify the device certificate, then click Accept. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/3db54dd56de80a0f047efd2605ebac284ac43a204b6975c14e6110e507c1d274.jpg)


The device is authorized and should come online in a few moments. If the device does not come online in six to eight minutes, check its connection settings. 

# To authorize a supported connector in the CLI:

```txt
config system csv  
config trusted-list  
edit "<serial number>"  
set action accept  
next  
end  
end 
```

# Configuring FortiDeceptor

FortiDeceptor can be added to the Security Fabric so it appears in the topology views and the dashboard widgets. 

FortiDeceptor requires REST API access to FortiGate. 

# To add FortiDeceptor to the Security Fabric in the GUI:

1. In FortiOS, ensure that FortiGate is prepared to add FortiDeceptor to the Security Fabric. See Preparing FortiGate for supported Security Fabric devices on page 4047. 

2. (Optional) In FortiOS, configure pre-authorization of FortiDeceptor to enable the device to join the Security Fabric as soon as it connects. See Configuring pre-authorization of supported Security Fabric devices on page 4049. 

3. In FortiDeceptor, integrate the device: 

FortiDeceptor instructions are included for convenience. For the latest FortiDeceptor instructions, see the FortiDeceptor Administration Guide. 

a. Go to Fabric $>$ Quarantine Integration. 

b. Click Quarantine Integration With New Device. 

c. Click the toggle to enable the device. 

d. For Upstream IP Address, enter the root FortiGate's management IP address. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/9d5e034642d637be807e06a3c0f6a18c100f29d2180e441a5677a82603238ee6.jpg)


e. Click Apply. 

4. In FortiOS, authorize the FortiDeceptor. See Authorizing supported connectors on page 4054. 

If FortiDeceptor is pre-authorized, you can skip this step. 

5. Go to Security Fabric $>$ Physical Topology or Security Fabric $>$ Logical Topology to view more information. 

Physical topology view: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/ac9b4af8e2080f79818e68fe007665aa0e6716c18ee6dc75e8f263ad54168154.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/0d3ab753195d73aba45c8dcbb1145c716c8fc5cf473ad0e54d1db403ba778fe3.jpg)


# Logical topology view:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/faeece6952f0da419a80f2f491deb99bea8a8106550dd2de62a2dab5a485adf4.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/8cdc3fc3df6e559b05c2308eebcb36824a4d344f08789346a55d8084b0aaaf7a.jpg)


# Configuring FortiMail

FortiMail can be added to the Security Fabric so it appears in the topology views and the dashboard widgets. 

# To add FortiMail to the Security Fabric in the GUI:

1. In FortiOS, ensure that FortiGate is prepared to add FortiMail to the Security Fabric. See Preparing FortiGate for supported Security Fabric devices on page 4047. 

2. (Optional) In FortiOS, configure pre-authorization of FortiMail to enable the device to join the Security Fabric as soon as it connects. See Configuring pre-authorization of supported Security Fabric devices on page 4049. 

3. In FortiMail, integrate the device: 

FortiMail instructions are included for convenience. For the latest FortiMail instructions, see the FortiMail Administration Guide. 

a. Go to System $>$ Customization and click the Corporate Security Fabric tab (or the Corporate Security Fabric tab in FortiMail 6.4.2 and earlier). 

b. Click the toggle to enable the Fabric. 

c. Enter the Upstream IP Address (root FortiGate) and the Management IP of the FortiMail. 

d. Click Apply. 

4. In FortiOS, authorize the device. See Authorizing supported connectors on page 4054. 

If FortiMail is pre-authorized, you can skip this step. 

5. On FortiOS, go to Security Fabric $>$ Physical Topology or Security Fabric $>$ Logical Topology to view more information. 

# Configuring FortiMonitor

FortiMonitor can be added to the Security Fabric so it appears in the topology views and the dashboard widgets. 

FortiMonitor requires REST API access to FortiGate. 

# To add FortiMonitor to the Security Fabric:

1. In FortiOS, ensure that FortiGate is prepared to add FortiMonitor to the Security Fabric. See Preparing FortiGate for supported Security Fabric devices on page 4047. 

2. (Optional) In FortiOS, configure pre-authorization of FortiMonitor to enable the device to join the Security Fabric as soon as it connects. See Configuring pre-authorization of supported Security Fabric devices on page 4049. 

3. In FortiMonitor, start configuring the device to join the Security Fabric (see Enable Security Fabric monitoring for detailed instructions): 

a. Complete the Discovery Details page. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/86619c05faf0ed11600036b4388782534ce9d1b6fb6d171dce4c3d180bafa5fa.jpg)


4. In FortiOS, authorize the FortiMonitor. See Authorizing supported connectors on page 4054. 

If FortiMonitor is pre-authorized, you can skip this step. 

5. Go to Security Fabric $>$ Physical Topology or Security Fabric $>$ Logical Topology to view more information. Physical topology view: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/e249210af5543312288bad4ed6fd6b4f4f36be57bd3a76a16b1a7c1259e71ead.jpg)


Logical topology view: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/c5724acc59a0dfa798265c4929e1e6b2ef2026a47186acb563f8cf99f0ef64a5.jpg)


6. In FortiMonitor, complete the device configuration. (See Enable Security Fabric monitoring for detailed instructions.) 

# Configuring FortiNAC

A FortiNAC device can be added to the Security Fabric on the root FortiGate. After the device has been added and authorized, you can log in to the FortiNAC from the FortiGate topology views. 

FortiNAC requires REST API access to FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/c64382b50a42b51434cfce0df1eacfa122f08d9886a56d1459f63c5581f12adc.jpg)


Adding a FortiNAC to the Security Fabric requires a FortiNAC with a license issued in the year 2020 or later that includes an additional certificate. The device cannot be added if it has an older license. Use the licensetool in the FortiNAC CLI to determine if your license includes the additional certificate. 

# To add FortiNAC to the Security Fabric in the GUI:

1. In FortiOS, ensure that FortiGate is prepared to add FortiNAC to the Security Fabric. See Preparing FortiGate for supported Security Fabric devices on page 4047. On the root FortiGate, Allow downstream device REST API access must be enabled. 

2. (Optional) In FortiOS, configure pre-authorization of FortiNAC to enable the device to join the Security Fabric as soon as it connects. See Configuring pre-authorization of supported Security Fabric devices on page 4049. 

3. On FortNAC, configure telemetry and input the IP address of the root FortiGate. See the FortiNAC Security Fabric SSO guide for more information. 

4. In FortiOS on the root FortiGate, authorize the FortiNAC. See Authorizing supported connectors on page 4054. 

If FortiNAC is pre-authorized, you can skip this step. 

5. Go to Security Fabric $>$ Physical Topology or Security Fabric $>$ Logical Topology to view more information. Physical topology view: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/174e04dad91070daa7b9798d1c46ddc067f001b3c7fa5d3e42f4dfa90e9d4350.jpg)



Logical topology view:


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/a76c2e36a022ce510740655c93e7c41a4a3498983af21c33778c7a04d7f91242.jpg)


6. Run the following command in the CLI to view information about the FortiNAC device's status: 

```txt
diagnose sys csv downstream-devices fortinac { "path":"FG5H1E5818900126:FNVMCATM20000306", "mgmt_ip_str":"10.1.100.197", "mgmt_port":0, "admin_port":8443, "serial":"FNVMCATM20000306", "host_name":"adnac", "device_type":"fortinac", "upstream_intf":"port2", "upstreamSerializable":"FG5H1E5818900126", "is_discovered":true, 
```

```json
"ip_str":"10.1.100.197", "downstream_intf":"eth0", "authorize":"FG5H1E5818900126", "idx":1   
} 
```

# Configuring FortiNDR

FortiNDR (formerly FortiAI) can be added to the Security Fabric so that it appears in the topology views and the dashboard widgets. 

# To add FortiNDR to the Security Fabric in the GUI:

1. In FortiOS, ensure that FortiGate is prepared to add FortiNDR to the Security Fabric. See Preparing FortiGate for supported Security Fabric devices on page 4047. 

2. (Optional) In FortiOS, configure pre-authorization of FortiNDR to enable the device to join the Security Fabric as soon as it connects. See Configuring pre-authorization of supported Security Fabric devices on page 4049. 

3. On FortiNDR: 

a. Verify that the pre-trained models (engines) are up to date. See FortiGuard in the FortiNDR Administration Guide for more information. 

b. Configure and authorize the FortiGate. See Security Fabric Connector in the FortiNDR Administration Guide for more information. 

4. In FortiOS on the root FortiGate, authorize the FortiNDR. See Authorizing supported connectors on page 4054. 

If FortiNDR is pre-authorized, you can skip this step. 

5. On FortiOS, go to Security Fabric $>$ Physical Topology or Security Fabric $>$ Logical Topology to view more information. 

# Configuring FortiTester

FortiTester can be added to the Security Fabric and authorized from the Security Fabric topology views. Once added, the FortiTester will appear in the Security Fabric widget on the dashboard. 

# To add FortiTester to the Security Fabric in the GUI:

1. In FortiOS, ensure that FortiGate is prepared to add FortiTester to the Security Fabric. See Preparing FortiGate for supported Security Fabric devices on page 4047. 

2. (Optional) In FortiOS, configure pre-authorization of FortiTester to enable the device to join the Security Fabric as soon as it connects. See Configuring pre-authorization of supported Security Fabric devices on page 4049. 

3. In FortiTester, enable the Security Fabric: 

See also the FortiTester Administration Guide. 

a. Go to System Settings $>$ Security Fabric $>$ Settings. 

b. Click the toggle to enable the device (Enable Security Fabric). 

c. Enter the FortiGate Root IP Address. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/6d777107e5dfc881236cc63e31d69630394db3d4e9e00fe07bb345fd464129bd.jpg)


d. Click Apply. 

4. In FortiOS, authorize the FortiTester. See Authorizing supported connectors on page 4054. If FortiTester is pre-authorized, you can skip this step. 

5. Go to Security Fabric $>$ Physical Topology or Security Fabric $>$ Logical Topology to view more information. Physical topology view: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/20ca247040fc303556ab3b7d613595f727122b967d75352ecd708142663a807b.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/de4018764d7fe3a5e2482aa98f82aa0b2bb0a8cd290cc4f9799654168f5d5eb9.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/15017bfe7191706dab315890d7cb74f76f11facfa302f572e93ed2ad34eb785d.jpg)


Logical topology view: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/0eff550d403aa18e90b3092ce2c80d0212ac960c773a44f367dd4898325dd3e6.jpg)


# Configuring FortiVoice

A FortiVoice can be added to the Security Fabric on the root FortiGate. Once the FortiVoice is added and authorized, you can log in to the device from the Security Fabric topology pages. 

# To add FortiVoice to the Security Fabric in the GUI:

1. In FortiOS, ensure that FortiGate is prepared to add FortiVoice to the Security Fabric. See Preparing FortiGate for supported Security Fabric devices on page 4047. 

2. (Optional) In FortiOS, configure pre-authorization of FortiVoice to enable the device to join the Security Fabric as soon as it connects. See Configuring pre-authorization of supported Security Fabric devices on page 4049. 

3. On FortiVoice, enable the Security Fabric. See Enabling Security Fabric in the FortiVoice Phone System Administration Guide. 

4. In FortiOS, authorize the FortiVoice. See Authorizing supported connectors on page 4054. If FortiVoice is pre-authorized, you can skip this step. 

5. Go to Security Fabric $>$ Physical Topology or Security Fabric $>$ Logical Topology to view more information. Physical topology view: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/f4610977bc264bad691fa9d5989114a7816a0af685bf01d6f3fa091eeec8d27d.jpg)


# Logical topology view:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/a035ac2c0f8303d520297e27b7daf3269a8e1635ebc410b4c2cd23e5c1453547.jpg)


# 6. For additional device (FortiFone) information, go to the Security Fabric $>$ Asset Identity Center page.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/dd84c190c2c03793333c374e0648f8330313c4fec0a95e86589c33e163ecff21.jpg)


# Configuring FortiWeb

A FortiWeb can be added to the Security Fabric on the root FortiGate. 

# To add FortiWeb to the Security Fabric in the GUI:

1. In FortiOS, ensure that FortiGate is prepared to add FortiWeb to the Security Fabric. See Preparing FortiGate for supported Security Fabric devices on page 4047. 

2. (Optional) In FortiOS, configure pre-authorization of FortiWeb to enable the device to join the Security Fabric as soon as it connects. See Configuring pre-authorization of supported Security Fabric devices on page 4049. 

3. On FortiWeb, edit the FortiGate Fabric Connector settings. See Fabric Connector: Single Sign On with FortiGate. The Connection Status is currently Authorize pending. 

4. In FortiOS, authorize the FortiWeb. See Authorizing supported connectors on page 4054. If FortiWeb is pre-authorized, you can skip this step. 

5. Go to Security Fabric $>$ Physical Topology or Security Fabric $>$ Logical Topology to view more information. Physical topology view: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/6cdd82a18894b977a203ffc2acc0d9e1eb52d5f5d35c72bf101f99ae20c3c7fd.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/676a98685ac9ced3af5594036b7897e33dbfec4900bf0f74bd33e0cd26c2e83e.jpg)


# Logical topology view:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/ae5082e12c757484c1f2871fccd00a67f07efc472d6c22fdf6f98e1f5d3b8ef6.jpg)


Security Fabric: CSF 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/0f2844e2efd97092445132f0e92712581c7def47b4306c6fed32942c2c522ffa.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/15a9b068ff0aa816598f2e7f9566cae87e4c40afc8816c6412025c318e35301c.jpg)


Topology last updated 1 minute(s) and O second(s) ago. Security Rating results that ran 23 minute(s) and 14 second(s) ago were aggregated. 

Update Now 

# Allowing FortiDLP Agent communication through the FortiGate

Every FortiDLP Agent requires a direct connection to the FortiDLP Cloud to report real-time data and receive configuration updates. This is outlined in Allowing communication between the FortiDLP Agent and FortiDLP Cloud. 

As such, FortiDLP Agents operating behind the FortiGate firewall must be able to reach the FortiDLP Cloud servers. The servers must be trusted by the FortiGate and a corresponding firewall policy must allow traffic to these servers. 

# To view the FortiDLP Cloud server addresses on the FortiGate:

1. Go to Policy & Objects $>$ Internet Service Database. 

2. Search for FortiDLP. 

3. Double-click the Fortinet-FortiDLP.Cloud entry to view it. 

4. In the right hand panel, click View/Edit Entries to see the addresses. 

# To allow traffic to FortiDLP Cloud servers:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Click Create new. 

3. Select the Incoming interface and the Outgoing interface. 

4. Select the Source address. 

5. For the Destination address 

a. Click in the field and, in the slide-out pane, select Internet Service from the drop-down menu. 

b. Search for FortiDLP. 

c. Select the Fortinet-FortiDLP.Cloud entry. 

d. Click Close. 

6. Leave remaining settings as their default values and click OK. 

# Using the Security Fabric

The following topics provide information about using and deploying the Security Fabric: 

l Dashboard widgets on page 4066 

l Topology on page 4067 

l Asset Identity Center page on page 4074 

l OT asset visibility and network topology on page 4079 

l KEV information in IoT/OT vulnerabilities on page 4086 

l WebSocket for Security Fabric events on page 4090 

l Deploying the Security Fabric on page 4091 

l Deploying the Security Fabric in a multi-VDOM environment on page 4099 

l Other Security Fabric topics on page 4105 

# Dashboard widgets

Security Fabric widgets can be added to FortiGate dashboards, including: 

l Security Fabric status on page 4066 

l FortiGate Cloud on page 4066 

# Security Fabric status

The Security Fabric status widget shows a summary of the devices in the Security Fabric. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/45b349f3ae01722161f42be6d3c4dc42c433e726600ad27587af9201eaa567de.jpg)


Hover the cursor over the top icons to view pop-ups showing the statuses of the devices in the fabric. 

The device tree shows devices that are connected, or could be connected, to you Security Fabric, according to the following color scheme: 

l Blue: connected to the network 

l Gray: not configured or not detected 

l Red: no longer connected or not authorized 

Hover over a device in the tree to view details about the device, such as it's serial number, operation mode, IP address, CPU and memory usage, and others, depending on the device type. 

Unauthorized FortiAP and FortiSwitch devices are highlighted in the list, and can be authorized by clicking on the device name. 

# FortiGate Cloud

The FortiGate Cloud widget shows the FortiGate Cloud status and information. If your account is not activated, you can activate it from the widget. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/b43926fca9b3f0aa531e0075fe80efc641c57944aebe60a63bd1a17acfbf8a21.jpg)


# To activate your FortiGate Cloud account:

1. Click on the Not Activated button and select Activate. The Activate FortiGate Cloud pane opens. 

2. If you already have an account: 

a. Fill in your email address, password, country or region, and reseller. 

b. Click OK. 

3. If you are creating an account: 

a. In the FortiCloud field select Create Account. 

b. Fill in all of the required information. 

c. Click OK. 

# Topology

The full Security Fabric topology can be viewed on the root FortiGate. Downstream FortiGate devices' topology views do not include upstream devices. 

The Physical Topology page shows the physical structure of your network, including all connected devices and the connections between them. The Logical Topology page shows information about the interfaces that connect devices to the Security Fabric. 

In both topology pages, you can use filtering and sorting options to control the information that is shown. Hover the cursor over a device icon, port number, or endpoint to open a tooltip that shows information about that specific device, port, or endpoint. Right-click on a device to log into, configure, or deauthorize it. Right-click on an endpoint to perform various tasks, such as drilling down for more details in FortiView, quarantining the host, and banning the IP address. 

The small number that might be shown in the top right corner of a device icon is the number of security ratings recommendations or warnings for that device. The circle color indicates the severity of the highest security rating check that failed. Clicking it opens the Security Rating page. See Security rating on page 4138 for more information. 

# Views

From the dropdown list beside the search bar, select one of the following views: 

l Device Traffic: organize devices by traffic. 

l Device Count: organize devices by the number of devices connected to it. 

l Device Operating System: organize devices by operating system. 

l Device Hardware Vendor: organize devices by hardware vendor. 

l Risk: only include devices that have endpoints with medium, high, or critical risk values of the specified type: All, Compromised Host, Vulnerability, or Threat Score. 

l No Devices: do not show endpoints. 

# Endpoint groups

The Device Traffic and Device Count views display endpoint groups as donut charts, with the total number of endpoints in the group in the center of the chart. Each sector of the donut chart represents a different endpoint operating system. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/01c937e486a8c0676ca2f1599a10dbbb0ed18caab2a1641a44b7715a7ad155c7.jpg)


To zoom in on a donut chart, click any chart sector. Each sector represents a different endpoint OS. Hovering over each sector allows you to see the OS that the sector represents and the number of endpoints that have that OS installed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/a31534f924b1e90ec8f3edc0104da3c3a4528a991b6dc716cb1048419fbe7485.jpg)


In this example, the endpoint group contains a total of nine endpoints, with the following OSes installed: 

<table><tr><td>Donut sector color</td><td>OS</td><td>Number of endpoints</td></tr><tr><td>Orange</td><td>Linux</td><td>2</td></tr><tr><td>Green</td><td>FortiMail</td><td>1</td></tr><tr><td>Red</td><td>FortiManager</td><td>1</td></tr><tr><td>Blue</td><td>Other</td><td>5</td></tr></table>

To view the endpoint group in a bubble pack display, click the $^ +$ button in the center of the donut chart. You can view each individual endpoint in the bubble pack view. 

# FortiAP and FortiSwitch devices

Newly discovered FortiAP and FortiSwitch devices are initially shown in the topologies with gray icons to indicate that they have not been authorized. To authorize a device, click on the device icon or name and select Authorize. Once authorized, the device icon will turn blue. 

Right-click on an authorized FortiAP device to Deauthorize or Restart the device. Right-click on a FortiSwitch device to Deauthorize, Restart, or Upgrade the device, or to Connect to the CLI. 

FortiAP and FortiSwitch links are enhanced to show link aggregation groups for the inter-switch link (ISL-LAG). To differentiate them from physical links, ISL-LAG links are shown with a thicker line. The endpoint circles can also be used as a reference to identify ISL-LAG groups that have more than two links. 

# Managed clients connected over a VPN

When managed clients are connected over a VPN, EMS collects user information about these registered clients, such as the VPN connection information. The FortiGate can synchronize this user information from 

EMS and display it in the logical topology view to provide a detailed picture of clients and their associated VPN interfaces. 

Client using an IPsec VPN interface: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/bd933b02cb52a41755c63a4499d923352b04794e3a503612e3e0559e5dfb173d.jpg)


Client using an Agentless VPN interface: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/362cc652e256ea6823fc290a56aa5f8e63e6582a45d51099f24fe4fc7a3b1ab3.jpg)


# Critical risks

Click the Critical Risks button to see a list of endpoints that are deemed critical risks, organized by threat severity. These are the red endpoints in the current topology view. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/84bef0229f541dc9963619a1f811bbeda52c378b91b6fd8ef16d85fef523997d.jpg)


For each endpoint, the user's photo, name, IP address, email address, and phone number are shown. The number of vulnerabilities of each severity is shown, and if the IoC verdict is that the endpoint is compromised. 

If applicable, the endpoint's host can be quarantined (click Quarantine Host) or their IP address can be banned (click Ban IP). 

The dropdown menu also provides options to drill down to more information on compromised hosts or endpoint vulnerabilities. 

# Consolidated risk view

The consolidated Risk view mode displays different risks within the Security Fabric topology. You can use the Risk view mode to filter threats by Compromised Hosts, Vulnerability, and Threat Score. 

# To access the consolidated risk view mode:

1. On one of the topology pages, in the view option dropdown list beside the search bar, select Risk. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/61f715b5c4ce4a1e2a3c64e78d87b3301408ce66c74d7cd11edad94735ae2ba2.jpg)


2. Select one of the following options from the Risk Type dropdown menu: 

a. All 

b. Compromised Hosts 

c. Vulnerability 

d. Threat Score 

3. When devices fit into the risk metric, they will appear in the endpoint groups. Click the $^ +$ in the endpoint group to display the devices in a bubble chart. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/31b4ec83675ab223ebd1d25bc1a71230dd70a3e56e05477ece881b8c88df123a.jpg)


# Viewing and controlling network risks in topology view

On the physical and logical topology pages, you can view and control compromised hosts. Compromised hosts behind a FortiSwitch or FortiAP can be quarantined. 

# To view a compromised endpoint host:

1. Test that FortiGate detects a compromised endpoint host by opening a browser on the endpoint host and entering a malicious website URL. The browser displays a Web Page Blocked! warning and does not allow access to the website. 

2. On the root FortiGate, go to Security Fabric $>$ Physical Topology or Security Fabric $>$ Logical Topology. Expand the endpoint group connected to a FortiSwitch or FortiAP. 

The endpoint host connected to the switch is highlighted in red. Mouse over the endpoint host to view a tooltip that shows the IoC verdict. The endpoint host is compromised. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/f2f0848d0844a52a1c0c17dbee3264478faad55a1d459ff38894972007ac51d8.jpg)


# To quarantine a compromised endpoint host:

1. On the Physical Topology or Logical Topology page, right-click the endpoint host and select Quarantine Host. 

A dialog displays the FortiGate, host MAC address, and description of the host to be quarantined. Quarantine entries for each MAC address will be created on the FortiGate that the FortiSwitch or FortiAP is connected to. 

2. Click OK. 

3. Go to Dashboard $>$ Assets & Identities and click the Quarantine widget to expand it. 

4. In the top-right corner, use the dropdown to select the FortiGate in which this host was quarantined. In this example, it is the Enterprise_Second_Floor FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/a76f1db9722938c2aa590ada87533b63e86786d292fe2ef703b2a6e5cb109e3d.jpg)


5. On the endpoint host, open a browser and visit a website such as https://www.fortinet.com/. If the website cannot be accessed, this confirms that the endpoint host is quarantined. 

# To show the quarantined device from the CLI:

1. Log in to the downstream device where the host was quarantined (Enterprise_Second_Floor). 

2. Enter the following show command: 

```txt
Enterprise_Seond_Floor # show user quarantine   
config user quarantine   
set firewall-groups"QuarantinedDevices"   
config targets edit "Erin Malone PC" set description "Manually quarantined" config macs edit \*\*::\*\*::\*\*::\*\* set description "manual-qtn Hostname: Erin Malone PC" next end next end 
```

# Asset Identity Center page

The Asset Identity Center page unifies information from detected addresses, devices, and users into a single page, while building a data structure to store the user and device information in the backend. The Asset view groups information by Device, while the Identity view groups information by User. Hover over a device or a user in the GUI to perform different actions relevant to the object, such as adding a firewall device address, adding an IP address, banning the IP, quarantining the host, and more. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/f474d721d738625f1c7ee9fba2daf2805e518150087f489589b57b38551cbfa4.jpg)


When the FortiGate does not have a disk: 

l Device charts are hidden on the Security Fabric $>$ Asset Identity Center page. 

l In Dashboard $>$ Assets & Identities, the widget preview page displays a total count instead of the preview chart for asset-related widgets. Asset-related widgets include Assets, Assets - FortiClient and Assets - Vulnerability. 

# To view the Asset Identity Center page:

1. Go to Security Fabric $>$ Asset Identity Center. 

2. Click Asset to view information by device. 

There are four donut charts with device related information: Software OS, Vulnerability Level, Status, and Interface. 

The default table columns are Device, Software OS, Address, User, FortiClient User, Vulnerabilities, Status, and Endpoint Tags. The optional columns are Device Family, Device Type, EMS Serial, EMS Tenant ID, Firewall Address, FortiSwitch, Hardware Vendor, Hardware Version, Hostname, Interface, IP Address, Last Seen, Port, Server, VLAN, and Vulnerability Level. 

Devices with vulnerabilities are highlighted in red. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/ac007d655a9914299b73b28241be3dcaeca5095fe3edb568e3f1d23ee2e2310a.jpg)


3. Click Identity to view information by user. The default table columns are User, Device, and Properties. The optional columns are IP Address, Logoff Time, and Logon Time. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/2acd3343ebac76f180d4bb79284df650a5aa955b758709278367de687e5db6a5.jpg)


Each view has a dropdown option to view the information within different time frames (Latest, 1 hour, 24 hours, and 7 days). The page displays user and device relationships, such as which users are logged in to multiple devices or if multiple users are logged in to single devices. 

4. Hover over a device in the list to view the tooltip and possible actions. The options under the Firewall Address dropdown are Create Firewall Device Address and Create Firewall IP Address. The options under the Quarantine dropdown are Quarantine Host and Ban IP. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/7d3c0051a39a0b897199209dcc2e32fd586d38d7332b08b50153c5468f4d2ccc.jpg)


# Diagnostics

The following options are available for diagnose user-device-store unified <option>: 

<table><tr><td>Option</td><td>Description</td></tr><tr><td>device-memory-query</td><td>Get device records and associated user records from memory.</td></tr><tr><td>device-query</td><td>Get device records and associated user records from memory and disk.</td></tr><tr><td>user-memory-query</td><td>Get user records and associated device records from memory.</td></tr><tr><td>user-query</td><td>Get user records and associated device records from memory and disk.</td></tr><tr><td>re-query</td><td>Retrieve query by &lt;query-id&gt; &lt;iteration-start&gt; &lt;iteration-count&gt;(takes 0-3 arguments).</td></tr><tr><td>list</td><td>List unified queries.</td></tr><tr><td>clear</td><td>Delete all unified queries.</td></tr><tr><td>dump</td><td>Dump unified query stats by &lt;query-id&gt; (takes 0-1 arguments).</td></tr><tr><td>delete</td><td>Delete unified query by &lt;query-id&gt; (takes 0-1 arguments).</td></tr><tr><td>stats</td><td>Get statistics for unified queries.</td></tr><tr><td>debug</td><td>Enable/disable debug logs for unified queries.</td></tr></table>

# IoT vulnerabilities

Hovering over the data in the Vulnerabilities column displays a list of FortiGuard IoT/OT Detected Vulnerabilities and FortiClient Detected Vulnerabilities. Clicking the View IoT/OT Vulnerabilities button in the tooltip opens the View IoT/OT Vulnerabilities table that includes the Vulnerability ID, Type, Severity, Reference, Description, and Patch Signature ID. Each entry in the Reference column includes the CVE number and a link to the CVE details. 

The following settings are required to display IoT devices: 

1. The FortiGate must have a valid Attack Surface Security Rating service license. 

2. Device detection must be configured on a LAN interface used by IoT devices. 

# To configure device detection in the GUI:

a. Go to Network $>$ Interfaces and edit a LAN interface. 

b. Enable Device detection. 

c. Click OK. 

# To configure device detection in the CLI:

```txt
config system interface edit <name> set device-identification enable next end 
```

3. Configure a firewall policy with an application control sensor. 

# To view IoT asset vulnerabilities in the GUI:

1. Go to Security Fabric $>$ Asset Identity Center. Ensure the Asset list view is selected. 

2. Select a device with IoT vulnerabilities. 

3. Hover over the Vulnerabilities count to view the tooltip and click View IoT/OT Vulnerabilities. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/612f187cc9de6b153ef202571ceed7bb727ac8c3f76a19d463020bcfe897b9d2.jpg)


A table with the list of vulnerabilities and related information for the device is displayed, including the CVE references and descriptions. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/5bc66bd614c254974ec3f94a751db48a53548f055ace2267b34dbf3ec3b5491e.jpg)


4. Click a hyperlink in the Reference column to view more information about the CVE, or click Close. 


To view IoT asset vulnerabilities in the CLI:


```txt
# diagnose user-device-store device memory list
...
device_info
'ipv4_address' = '1.1.1.2'
'mac' = '*':'*:**:**:**
'hardwareVASdor' = 'Samsung'
'hardware_type' = 'Home & Office'
'hardware_family' = 'Computer'
...
'purdue_level' = '3'
'iot_vuln_count' = '57'
'max_vuln_level' = 'Critical'
'total_vuln_count' = '100'
...
iot_info
'vendor' = 'Mozilla'
'product' = 'Firefox'
'version-min' = '113.0'
'validity' = 'true'
iot_vulnerability
'vulnerability_id' = '551873'
'severity' = '2'
'type' = 'Improper Authentication'
'description' = 'The SSL protocol, as used in certain configurations in Microsoft Windows and Microsoft Internet Explorer, Mozilla Firefox, Google Chrome, Opera, and other products, encrypts data by using CBC mode with chained initialization vectors, which allows man-in-the-middle attackers to obtain plaintext HTTP headers via a blockwise chosen-boundary attack (BCBA) on an HTTPS session, in conjunction with JavaScript code that uses (1) the HTML5 WebSocket API, (2) the Java URLConnection API, or (3) the Silverlight WebClient API, aka a "BEAST" attack.'\
'references' = 'CVE-2011-3389'
'date-added' = '2023-04-19T12:12:32' 
```

```csv
'date_update' = '2023-04-19T12:12:32'  
iot_vulnerability  
'vulnerability_id' = '534577'  
'severity' = '2'  
'type' = 'Other'  
'description' = 'The hb_buffer)_ensure function in hb-buffer.c in HarfBuzz, as used in Pango 1.28.3, Firefox, and other products, does not verify that memory reallocations succeed, which allows remote attackers to cause a denial of service (NULL pointer dereference and application crash) or possibly execute arbitrary code via crafted OpenType font data that triggers use of an incorrect index.'  
'references' = 'CVE-2011-0064'  
'date-added' = '2023-04-19T11:59:20'  
'date_update' = '2023-04-19T11:59:20'  
iot_vulnerability  
'vulnerability_id' = '525700'  
'severity' = '1'  
'type' = 'Other'  
'description' = 'The SPDY protocol 3 and earlier, as used in Mozilla Firefox, Google Chrome, and other products, can perform TLS encryption of compressed data without properly obfuscating the length of the unencrypted data, which allows man-in-the-middle attackers to obtain plaintext HTTP headers by observing length differences during a series of guesses in which a string in an HTTP request potentially matches an unknown string in an HTTP header, aka a "CRIME" attack.'  
'references' = 'CVE-2012-4930'  
'date-added' = '2023-04-18T12:56:10'  
'date_update' = '2023-04-18T12:56:10' 
```

# OT asset visibility and network topology

When the Operational Technology (OT) feature is enabled, tabs are added in the Asset Identity Center page to view the OT asset list and OT network topology using Purdue Levels. This feature is available regardless of whether a Security Fabric is enabled. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/81fb57e146f4c33b8133bfc864c858eab3fefeac9aa675447285c26202364956.jpg)


When the FortiGate does not have a disk: 

l Device charts are hidden on the Security Fabric $>$ Asset Identity Center page. 

l In Dashboard $>$ Assets & Identities, the widget preview page displays a total count instead of the preview chart for asset-related widgets. Asset-related widgets include Assets, Assets - FortiClient and Assets - Vulnerability. 

# To enable the OT features in the GUI:

1. Go to System $>$ Feature Visibility. 

2. In the Additional Features section, enable Purdue Levels. 

3. Click Apply. 

# To enable the OT features in the CLI:

config system settings set gui-ot enable end 

Once enabled, the Security Fabric $>$ Asset Identity Center page displays an Asset Identity List tab and an OT View tab. 

l The Asset Identity List tab includes a configurable Purdue Level column and a Show in OT View option for selected devices in the table. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/1aae78ccc9bbc4485578db0677c26392024c0adb2ded38d6d606206d6d506bae.jpg)


l The OT View tab shows a topology of detected components and connections mapped to Purdue Levels. The default view is locked, but devices can be dragged and dropped to other Purdue Levels if the view is unlocked. 

Devices are assigned Purdue Level 3 by default and can be changed (except to level S, 0, or external), including FortiGates, managed FortiSwitches, and FortiAPs. 

The following diagram lists the Purdue Levels based on OT network topologies: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/0b7db7f50b5c71e69fae19cbc1859ea931900547d09ecce7d9b0c6efb02a34b0.jpg)


# To change the Purdue Level in the Asset Identity List tab:

1. Go to Security Fabric $>$ Asset Identity Center and select the Asset Identity List tab. 

2. Add the Purdue Level column to the table: 

a. Hover over the table header and click the gear icon (Configure Table). 

b. Select Purdue Level. 

c. Click Apply. 

3. Select a device and hover over the Purdue Level value. 

4. Click the pencil icon to edit the level. 

5. Select a value from the dropdown. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/4aacc22efb9f554f6bf9309e3ccadd736227f7118c1f82f42ab5ef05c19913f0.jpg)


6. Click Apply. 

# To change the Purdue Level in the OT View tab:

1. Go to Security Fabric $>$ Asset Identity Center and select the OT View tab. 

2. Click Unlock View. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/361178e85c0255df2ad35fffacbb8271c9ff2af953c460b69100fa0bfc22124b.jpg)


3. Select a device. 

4. Drag the device icon to another level row. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/060837f708182d56b1a32e254e22ee9456c0c60f49b5a53a610e3f88322580ac.jpg)


5. Optionally, click Lock View to revert to the locked view. 

# To change the Purdue Level in the CLI:

<table><tr><td colspan="2"># diagnose user-device-store device memory ot-purdue-set &lt;mac&gt; &lt;ip&gt; &lt;level&gt;</td></tr><tr><td>mac</td><td>Enter the MAC address of the device.</td></tr><tr><td>ip</td><td>Enter the IPv4 address of the device.</td></tr><tr><td>level</td><td>Enter the Purdue Level: 1, 1.5, 2, 2.5, 3, 3.5, 4, 5, 5.5.</td></tr></table>

# To configure the FortiGate Purdue Level in the CLI:

```txt
config system global set purdue-level <level 1 - 5.5> end 
```

# To configure the managed FortiSwitch Purdue Level in the CLI:

```txt
config switch-controller managed-switch edit "<managed FortiSwitch name>" 
```

```txt
set purdue-level <level 1 - 5.5> next end 
```


To configure the FortiAP Purdue Level in the CLI:


```txt
config wireless-controller wtp edit "<WTP ID>" set purdue-level <level 1 - 5.5> next end 
```

# Configuring the Purdue Level for discovered assets based on detected interface

The default Purdue Level can be set or unset in the CLI (default-purdue-level) within the system interface configuration. The default Purdue Level can be applied to discovered assets based on the interface with which they were detected. This feature requires a FortiGuard Industrial Security Service (ISS) license on the FortiGate so the Industrial Database (ISDB) can be used. Device identification must be enabled on interfaces connected to OT devices. 

```txt
config system interface edit <name> set device-identification enable set default-purdue-level {1 | 1.5| 2 | 2.5| 3 | 3.5 | 4 | 5 | 5.5} next end 
```

By default, the default-purdue-level value is 3. If the asset's Purdue Level is manually overridden, then it takes precedence over this default value set in the interface. 

For example, if the default Purdue Level on port1 is changed to 3.5, subsequently, the Purdue Level of a detected device on port1 is manually changed to 4 on the Asset Identity Center page. After the manual change on the device, the Purdue Level remains at 4. 

# To configure the default Purdue Level:

1. Configure the interface settings: 

```txt
config system interface edit "port1" set device-identification enable set default-purdue-level 3.5 next end 
```

2. Verify that the Purdue Level as been updated in the user device store list: 

diagnose user-device-store device memory list   
Record #1:   
device_info 'ipv4_address' = '192.168.1.64' 'mac' $=$ \*\*: \*\*: \*\*: \*\*: \*\*   
'hardwareVASdor' $=$ Dell   
'hardware_type' $=$ Home & Office   
'hardware_family' $=$ Computer   
'vdom' $=$ root   
'os_name' $=$ Windows   
'os_version' $=$ 10/2016   
'last_seen' $=$ '1680115135   
'host_src' $=$ mwbs   
'unjoined_forticlient_endpoint' $=$ false   
'is_online' $=$ true   
'active_start_time' $=$ '1680113976   
'dhcp_lease_status' $=$ leased   
'dhcp_lease_expire' $=$ '1680651757   
'dhcp_lease_reserved' $=$ false   
'dhcp_server_id' $=$ '2   
'is_fortiguard_src' $=$ true   
'purdue_level' $=$ '3.5 

3. Go to Security Fabric $>$ Asset Identity Center and select the Asset Identity List tab. The device's Purdue Level is currently 3.5. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/0cc57e07bdc94d599f38655aa8b1aa89738b32ff995caa7f1bbeca1cea22d101.jpg)


4. Manually change the device's Purdue Level: 

a. Select the device and hover over the Purdue Level value. 

b. Click the pencil icon to edit the level. 

c. Select 4 and click Apply. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/8f5ccbc13301d1aef2e12911c6f838cf8b2d86b05b46554163162d462208de5c.jpg)


5. Verify that the Purdue Level as been updated in the user device store list: 

```txt
diagnose user-device-store device memory list Record #1: 
```

```python
device_info
'ipv4_address' = '192.168.1.64'
'mac' = '*':'*:**:'*:**
'hardwareVASdor' = 'Dell'
'hardware_type' = 'Home & Office'
'hardware_family' = 'Computer'
'vdom' = 'root'
'os_name' = 'Windows'
'os_version' = '10 / 2016'
'last_seen' = '1680115467'
'host_src' = 'mwbs'
'unjoined_forticlient_endpoint' = 'false'
'is_online' = 'true'
'active_start_time' = '1680113976'
'dhcp_lease_status' = 'leased'
'dhcp_lease_expire' = '1680651757'
'dhcp_lease_reserved' = 'false'
'dhcp_server_id' = '2'
'is_fortiguard_src' = 'true'
'purdue_level' = '4'
... 
```

# KEV information in IoT/OT vulnerabilities

Known Exploited Vulnerabilities (KEVs) information is included in IoT/OT vulnerabilities in the user/device store. KEV counts and warnings are displayed in the Assets widget on the Asset & Identities dashboard, enhancing security visibility. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/4c804da82c88c3b5771d2310922515a7b60bd94a91d1262d415d402cf893fe01.jpg)


To enable device detection for IoT/OT devices, device identification must be enabled on the interface and utm-status must be enabled in firewall policy: 

```txt
config system interface  
edit <interface>  
set device-identification enable next  
end  
config firewall policy  
edit <policy ID>  
set utm-status enable next  
end 
```

# Example

When Ubuntu is updated and upgraded from an older version, like 18.04, using the sudo apt-get update && sudo apt-get -y upgrade command, OT device information is logged in an appctrl log and sent to WAD: 

1: date=2024-11-15 time=10:00:53 eventtime=1731621653528292983 tz="+1200" logid="1059028704" type $=$ "utm" subtype $=$ "app-ctrl" eventtype $=$ "signature" level ${ . } =$ "information" vd="vd1" appid=10000501 srcip=10.1.100.11 srccountry="Reserved" dstip=91.189.91.81 dstcountry="United States" srcport=37186 dstport $\mathtt { \_ 8 0 }$ srcintf $=$ "port2" srcintfrole="undefined" dstintf="port1" dstintfrole $=$ "undefined" proto ${ = } 6$ service $=$ "HTTP" direction $=$ "outgoing" policyid=1 poluuid="b8a98718- dfc9-51ee-3aff-53c8c1b65d82" policytype $=$ "policy" sessionid=1469 applist $=$ "g-default" action="pass" appcat="OT" app $^ { 1 = }$ "Canonical.Ubuntu" hostname $^ { 1 = }$ "ca.archive.ubuntu.com" incidentserialno=170919395 url ${ } . = { }$ "/ubuntu/dists/bionic/InRelease" agent $=$ "Debian APT-HTTP/1.3 (1.6.17)" httpmethod $=$ "GET" msg="OT: Canonical.Ubuntu" clouddevice $=$ "Vendor=Canonical, Product $=$ Ubuntu, Version=18.04" apprisk $=$ "low" 

WAD then sends a device query to FortiGuard to retrieve the vulnerability list for this OT device. The KEV information is included in the vulnerability list and can be viewed in the GUI and CLI. 

# To view the KEV information in the GUI:

1. Go to Dashboard $>$ Assets & Identities. 

2. Expand the Assets widget. The KEV vulnerabilities are shown in the Vulnerabilities column: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/cbc1a00d1f17c9a7e0a39dc00a9065e1ea21516dfc07996da114edba2259570a.jpg)


3. Hover over the device name. In the tooltip, a Known Exploited Vulnerabilities detected label is added when KEVs are detected for IoT/OT: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/20ce25f24683d6d5acbbf758831729c09949cf7d58b8b2c19b548998d60bf657.jpg)


4. Hover over the vulnerabilities. In the tooltip, the CVEs in KEV category field shows the number of potential KEVs detected by the FortiGuard IoT/OT service: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/05667641d204694b8db7cafe13d7f62d4c31992f089b415d1fa1bd704967299a.jpg)


5. In the tooltip, click View vulnerabilities to open the Asset Details pane on the Vulnerabilities tab and select IoT/OT. 

A KEV label is shown as a critical severity label next to the CVE-ID in the Reference column, and a KEV column can be added to show if a vulnerability has a KEV. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/7f0005324021fd552a261c37a86fc7308664218432eaa49e6032f7f986de9f8c.jpg)


# To view the KEV information in the CLI:


# diagnose user-device-store device memory list


```ruby
Record #1: device_info
'ipv4_address' = '10.1.100.11'
'mac' = 'f2:d7:39:5d:40:11'
'hardware_type' = 'Unknown'
'vdom' = 'vd1'
'os_name' = 'Ubuntu'
'hostname' = 'PC01'
'last Seen' = '1731621105'
'host_src' = 'mwbs'
'unjoined_forticlient_endpoint' = 'false'
'is_online' = 'false'
'active_start_time' = '1731612432'
'is_fortiguard_src' = 'false'
'purdue_level' = '3'
'iot_vuln_count' = '200'
'iot_kev_count' = '1'
'max_vuln_level' = 'High'
'total_vuln_count' = '200'
'device_type' = 'OT'
'generation' = '16'
interface_info
'ipv4_address' = '10.1.100.11'
'mac' = 'f2:d7:39:5d:40:11'
'master/mac' = 'f2:d7:39:5d:40:11'
'detected_INTERFACE' = 'port2'
'last Seen' = '1731621105'
'is/master_device' = 'true'
'is Detected_INTERFACErole_wan' = 'false' 
```

```txt
'detected_INTERFACEfortitelemetry' = 'false'  
'is_online' = 'false'  
'is_fortiguard_src' = 'false'  
iot_info  
'vendor' = 'Canonical'  
'product' = 'Ubuntu'  
'version-min' = '18.04'  
'validity' = 'true'  
'outdated' = 'false'  
'db_date_update' = '2024-11-14T20:40:07'  
'kev_db_datereleased' = '2024-11-14T18:00:41'  
iot_vulnerability  
'vulnerability_id' = '944608'  
'severity' = '3'  
'type' = 'Resource Management Errors'  
'description' = 'It was discovered that a nft object or expression could reference a nft set on a different nft table, leading to a use-after-free once that table was deleted.'  
'references' = 'CVE-2022-2586'  
'keys' = 'CVE-2022-2586'  
'date-added' = '2024-01-15T09:00:30'  
'date updater' = '2024-01-15T09:00:30' 
```

# WebSocket for Security Fabric events

With the WebSocket for Security Fabric events, subscribers to the WebSocket (such as the Firmware & Registration page) are updated upon new Fabric events and alert users to reload the page. 

# Example

# To deauthorize a downstream FortiGate:

1. Go to System $>$ Firmware & Registration and select a downstream FortiGate in the table. 

2. Right-click on the device and select Authorization $>$ Deauthorize. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/b3802e43ca51c13e1d36269a4c28ee17b66b8105ac3c7116243c73760d6e8ee5.jpg)


3. An alert appears in the bottom-right corner of the page. Click Reload Now to refresh the page. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/720c935b1dc2a42f5d6d7f135431fbb3bd08533a44e36bda1cea2b6cd5d4e0f2.jpg)


The deauthorized FortiGate's status is now listed as Unauthorized. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/bb3ed9e5e57c282fd63e824e28c812bec2103c8e6ba775356753817da1d43b2c.jpg)


# Deploying the Security Fabric

This topic provides an example of deploying Security Fabric with three downstream FortiGates connecting to one root FortiGate. To deploy a Security Fabric, you need a FortiAnalyzer running firmware version 6.2 or later. 

The following shows a sample network topology with three downstream FortiGates (Accounting, Marketing, and Sales) connected to the root FortiGate (Edge). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/97aad7ab3076b66bed352d64327fb46f4dbbb77d89c065aa77023deca088a0c7.jpg)


# To configure the root FortiGate (Edge):

1. Configure the interfaces: 

a. Go to Network $>$ Interfaces. 

b. Edit port16: 

l Set Role to DMZ. 

l For the interface connected to FortiAnalyzer, set the IP/Network Mask to 192.168.65.2/255.255.255.0 

c. Edit port10: 

l Set Role to LAN. 

l For the interface connected to the downstream FortiGate (Accounting), set the IP/Network Mask to 192.168.10.2/255.255.255.0 

d. Edit port11: 

l Set Role to LAN. 

l For the interface connected to the downstream FortiGate (Marketing), set the IP/Network Mask to 192.168.200.2/255.255.255.0 

2. Configure the Security Fabric settings: 

a. Go to Security Fabric $>$ Fabric Connectors and double-click the Security Fabric Setup card. 

b. Select the Settings tab, and set the Security Fabric role to Serve as Fabric Root. 

c. Enter a Fabric name, such as Office-Security-Fabric. 

d. Ensure Allow other Security Fabric devices to join is enabled and add port10 and port11. 

e. Click OK. 

3. Configure the FortiAnalyzer logging settings: 

a. Go to Security Fabric $>$ Fabric Connectors and double-click the Logging & Analytics card. 

b. Select the Settings tab, select the FortiAnalyzer tab, and set the Status to Enabled. 

c. Enter the FortiAnalyzer IP in the Server field (192.168.65.10). The Upload option is automatically set to Real Time. 

d. Click Refresh. 

A warning message indicates that the FortiGate is not authorized on the FortiAnalyzer. The authorization is configured in a later step on the FortiAnalyzer. 

e. Click OK. The FortiAnalyzer serial number is verified. 

4. Create the address objects to use in the firewall policies: 

a. Go to Policy & Objects $>$ Addresses. 

b. Click Create New. 

l Set Name to FAZ-addr. 

l Set Type to Subnet. 

l Set Subnet/IP Range to 192.168.65.10/32. 

l Set Interface to any. 

c. Click OK. 

d. Click Create New. 

l Set Name to Accounting. 

l Set Type to Subnet. 

l Set Subnet/IP Range to 192.168.10.10/32. 

l Set Interface to any. 

e. Click OK. 

5. Create a policy to allow the downstream FortiGate (Accounting) to access the FortiAnalyzer: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

l Set the Name to Accounting-to-FAZ. 

l Set srcintf to port10. 

l Set dstintf to port16. 

l Set srcaddr to Accounting-addr. 

l Set dstaddr to FAZ-addr. 

l Set Action to Accept. 

l Set Schedule to Always. 

l Set Service to All. 

l Enable NAT. 

l Set IP Pool Configuration to Use Outgoing Interface Address. 

b. Click OK. 

6. Create a policy to allow the two downstream FortiGates (Marketing and Sales) to access the FortiAnalyzer: 

a. In the root FortiGate (Edge), go to Policy & Objects $>$ Addresses and click Create New. 

l Set Name to Marketing-addr. 

l Set Type to Subnet. 

l Set Subnet/IP Range to 192.168.200.10/32. 

l Set Interface to any. 

b. Click OK. 

c. In the root FortiGate (Edge), go to Policy & Objects $>$ Firewall Policy and click Create New. 

l Set Name to Marketing-to-FAZ. 

l Set srcintf to port11. 

l Set dstintf to port16. 

l Set srcaddr to Marketing-addr. 

l Set dstaddr to FAZ-addr. 

l Set Action to Accept. 

l Set Schedule to Always. 

l Set Service to All. 

l Enable NAT. 

l Set IP Pool Configuration to Use Outgoing Interface Address. 

d. Click OK. 

# To configure the downstream FortiGate (Accounting):

1. Configure the interface: 

a. Go to Network $>$ Interfaces. 

b. Edit interface wan1: 

l Set Role to WAN. 

l For the interface connected to root, set the IP/Network Mask to 192.168.10.10/255.255.255.0 

2. Configure the default static route to connect to the root FortiGate (Edge): 

a. Go to Network $>$ Static Routes and click Create New or Create New $>$ IPv4 Static Route. 

l Set Destination to 0.0.0.0/0.0.0.0. 

l Set Interface to wan1. 

l Set Gateway Address to 192.168.10.2. 

b. Click OK. 

3. Configure the Security Fabric: 

a. Go to Security Fabric $>$ Fabric Connectors and double-click the Security Fabric Setup card. 

b. In the Settings tab, set the Security Fabric role to Join Existing Fabric. 

FortiAnalyzer automatically enables logging. Settings for the FortiAnalyzer are retrieved from the root FortiGate (Edge) when FortiGate (Accounting) connects to the root FortiGate (Edge). 

c. Upstream FortiGate IP is filled in automatically with the default static route Gateway Address of 192.168.10.2 set in the previous step. 

d. Disable Allow other Security Fabric devices to join, because there is no downstream FortiGate connecting to it. 

e. Click OK. 

# To configure the downstream FortiGate (Marketing):

1. Configure the interface: 

a. Go to Network $>$ Interfaces. 

b. Edit port12: 

l Set Role to LAN. 

l For the interface connected to the downstream FortiGate (Sales), set the IP/Network Mask to 192.168.135.11/255.255.255.0. 

c. Edit wan1: 

l Set Role to WAN. 

l For the interface connected to the root FortiGate (Edge), set the IP/Network Mask to 192.168.200.10/255.255.255.0. 

2. Configure the default static route to connect to the root FortiGate (Edge): 

a. Go to Network $>$ Static Routes and click Create New or Create New $>$ IPv4 Static Route. 

l Set Destination to 0.0.0.0/0.0.0.0. 

l Set Interface to wan1. 

l Set Gateway Address to 192.168.200.2. 

b. Click OK. 

3. Configure the Security Fabric: 

a. Go to Security Fabric $>$ Fabric Connectors and double-click the Security Fabric Setup card. 

b. In the Settings tab, set the Security Fabric role to Join Existing Fabric. FortiAnalyzer automatically enables logging. Settings for the FortiAnalyzer are retrieved from the root FortiGate (Edge) when FortiGate (Marketing) connects to the root FortiGate (Edge). 

c. Upstream FortiGate IP is filled in automatically with the default static route Gateway Address of 192.168.200.2 set in the previous step. 

d. Enable Allow other Security Fabric devices to join and add port12. 

e. Click OK. 

4. Create the address objects to use in the firewall policies: 

a. Go to Policy & Objects $>$ Addresses and click Create New. 

l Set Name to FAZ-addr. 

l Set Type to Subnet. 

l Set Subnet/IP Range to 192.168.65.10/32. 

l Set Interface to any. 

b. Click OK. 

c. Click Create New. 

l Set Name to Sales-addr. 

l Set Type to Subnet. 

l Set Subnet/IP Range to 192.168.135.10/32. 

l Set Interface to any. 

d. Click OK. 

5. Create a policy to allow another downstream FortiGate (Sales) going through FortiGate (Marketing) to access the FortiAnalyzer: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

l Set Name to Sales-to-FAZ. 

l Set srcintf to port12. 

l Set dstintf to wan1. 

l Set srcaddr to Sales-addr. 

l Set dstaddr to FAZ-addr. 

l Set Action to Accept. 

l Set Schedule to Always. 

l Set Service to All. 

l Enable NAT. 

l Set IP Pool Configuration to Use Outgoing Interface Address. 

b. Click OK. 

# To configure the downstream FortiGate (Accounting):

1. Configure the interface: 

a. Go to Network $>$ Interfaces. 

b. Edit interface wan1: 

l Set Role to WAN. 

l For the interface connected to root, set the IP/Network Mask to 192.168.10.10/255.255.255.0 

2. Configure the default static route to connect to the root FortiGate (Edge): 

a. Go to Network $>$ Static Routes and click Create New or Create New $>$ IPv4 Static Route. 

l Set Destination to 0.0.0.0/0.0.0.0. 

l Set Interface to wan1. 

l Set Gateway Address to 192.168.10.2. 

b. Click OK. 

3. Configure the Security Fabric: 

a. Go to Security Fabric $>$ Fabric Connectors and double-click the Security Fabric Setup card. 

b. In the Settings tab, set the Security Fabric role to Join Existing Fabric. 

FortiAnalyzer automatically enables logging. Settings for the FortiAnalyzer are retrieved from the root FortiGate (Edge) when FortiGate (Accounting) connects to the root FortiGate (Edge). 

c. Upstream FortiGate IP is filled in automatically with the default static route Gateway Address of 192.168.10.2 set in the previous step. 

d. Disable Allow other Security Fabric devices to join, because there is no downstream FortiGate connecting to it. 

e. Click OK. 

# To configure the downstream FortiGate (Sales):

1. Configure the interface: 

a. Go to Network $>$ Interfaces. 

b. Edit wan2: 

l Set Role to WAN. 

l For the interface connected to the upstream FortiGate (Marketing), set the IP/Network Mask to 192.168.135.10/255.255.255.0. 

2. Configure the default static route to connect to the upstream FortiGate (Marketing): 

a. Go to Network $>$ Static Routes and click Create New or Create New $>$ IPv4 Static Route. 

l Set Destination to 0.0.0.0/0.0.0.0. 

l Set Interface to wan2. 

l Set Gateway Address to 192.168.135.11. 

b. Click OK. 

3. Configure the Security Fabric: 

a. Go to Security Fabric $>$ Fabric Connectors and double-click the Security Fabric Setup card. 

b. In the Settings tab, set the Security Fabric role to Join Existing Fabric. 

FortiAnalyzer automatically enables logging. Settings for the FortiAnalyzer are retrieved from the root FortiGate (Edge) when FortiGate (Sales) connects to the root FortiGate (Edge). 

c. Upstream FortiGate IP is filled in automatically with the default static route Gateway Address of 192.168.135.11 set in the previous step. 

d. Disable Allow other Security Fabric devices to join, because there is no downstream FortiGate connecting to it. 

e. Click OK. 

# To authorize downstream FortiGates (Accounting, Marketing, and Sales) on the root FortiGate (Edge):

1. In the root FortiGate (Edge), go to System $>$ Firmware & Registration. 

The table highlights two connected FortiGates with their serial numbers that are unauthorized. 

2. Select the unauthorized device and click Authorization $>$ Authorize. 

After they are authorized, the two downstream FortiGates (Accounting and Marketing) appear in the Security Fabric widget. This means that the two downstream FortiGates (Accounting and Marketing) have successfully joined the Security Fabric. 

3. The table now highlights the Sales FortiGate with the serial number that is connected to the downstream Marketing FortiGate that is unauthorized. 

4. Select the highlighted FortiGate and click Authorization $>$ Authorize. 

After it is authorized, the downstream FortiGate (Sales) appears in the Topology tree in the Security Fabric widget. This means that the downstream FortiGates (Sales) has successfully joined the Security Fabric. 

# To use FortiAnalyzer to authorize all the Security Fabric FortiGates:

1. Authorize all the Security Fabric FortiGates on the FortiAnalyzer side: 

a. On the FortiAnalyzer, go to System Settings $>$ Network $>$ All Interfaces. 

b. Edit port1 and set IP Address/Netmask to 192.168.65.10/255.255.255.0. 

c. Go to Device Manager $>$ Unauthorized. All of the FortiGates are listed as unauthorized. 

i. Select all the FortiGates and select Authorize. The FortiGates are now listed as authorized. After a moment, a warning icon appears beside the root FortiGate (Edge) because the FortiAnalyzer needs administrative access to the root FortiGate (Edge) in the Security Fabric. 

ii. Click the warning icon and enter the admin username and password of the root FortiGate (Edge). 

2. Check FortiAnalyzer status on all the Security Fabric FortiGates: 

a. On each FortiGate, go to Security Fabric $>$ Fabric Connectors and double-click the FortiAnalyzer Logging card. 

b. Check that Storage usage information is shown. 

# To check Security Fabric deployment result:

1. On FortiGate (Edge), go to Dashboard $>$ Status and check the Security Fabric widget. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/0ce44508e6b798218b26026a0399bc043808f0a1e962ef5516120dc36eccc282.jpg)


2. On FortiGate (Edge), go to Security Fabric $>$ Physical Topology. 

This page shows a visualization of access layer devices in the Security Fabric. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/200b86ad6da86288aecdca834a2fe393f7d0e987b0477c6f2cc34947b62556f0.jpg)


3. On FortiGate (Edge), go to Security Fabric $>$ Physical Topology. 

This dashboard shows information about the interfaces of each device in the Security Fabric. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/8049b1ccfd633b98bc59049a233cdf85a9f804ba2ceb5abeda5dbbee0aa99b67.jpg)


# To run diagnostics:

1. To view the downstream FortiGate pending authorization on the root FortiGate : 

<table><tr><td>Edge # diagnose sys csf 
Serial</td><td>Authorization 
IP Address</td><td>pending-list 
HA-Members</td><td>Path</td></tr><tr><td>FG201ETK18902514</td><td>0.0.0.0</td><td></td><td>FG3H1E5818900718:FG201ETK18902514</td></tr></table>

2. To view the downstream FortiGates after they join Security Fabric on the root or first level downstream FortiGate: 

```txt
Edge # diagnose sys csv downstream  
1: FG201ETK18902514 (192.168.200.10) Management-IP: 0.0.0.0 Management-port:0 parent: FG3H1E5818900718 path:FG3H1E5818900718:FG201ETK18902514 
```

```txt
data received: Y downstream intf:wan1 upstream intf:port11 admin-port:443   
authorizer:FG3H1E5818900718   
2: FGT81ETK18002246 (192.168.10.10) Management-IP: 0.0.0.0 Management-port:0 parent:   
FG3H1E5818900718 path:FG3H1E5818900718:FGT81ETK18002246 data received: Y downstream intf:wan1 upstream intf:port10 admin-port:443 authorizer:FG3H1E5818900718   
3: FG101ETK18002187 (192.168.135.10) Management-IP: 0.0.0.0 Management-port:0 parent:   
FG201ETK18902514 path:FG3H1E5818900718:FG201ETK18902514:FG101ETK18002187 data received: Y downstream intf:wan2 upstream intf:port12 admin-port:443   
authorizer:FG3H1E5818900718 
```

3. To view the upstream FortiGate after the downstream FortiGate joins Security Fabric: 

```txt
Marketing # diagnose sys csv upstream   
Upstream Information:   
Serial Number:FG3H1E5818900718   
IP:192.168.200.2   
Connecting interface:wan1   
Connection status:Authorized 
```

# Deploying the Security Fabric in a multi-VDOM environment

A Security Fabric can be enabled in multi-VDOM environments. This allows access to all of the Security Fabric features, including automation, security rating, and topologies, across the VDOM deployment. 

l Users can navigate to downstream FortiGate devices and VDOMs directly from the root FortiGate using the Fabric selection menu. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/730076686d6623b090acdb1c400068a6ac974848e893615152b161e5d7d2d7c1.jpg)


l The logical topology shows all of the configured VDOMs. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/fe770218c6b74326923c466765684df6a0f19aad6dbaca985645b8f33bf97145.jpg)


l Security rating reports include results for all of the configured VDOMs as well the entire Fabric. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/d4c7b267320b51bfcd939d79d3cafb372df39e28eb40e7328eb8dab46303ca6d.jpg)


Downstream FortiGate devices must connect to the upstream FortiGate from its management VDOM. 


Topology


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/2c3bd7b38e9fa645707eace2ff3a41d52e8c01c2a87936d3cd2639d6e91fb991.jpg)


In this topology, there is a root FortiGate with three FortiGates connected through two different VDOMs. The root FortiGate is able to manage all devices running in multi-VDOM mode. 

This example assumes multi-VDOM mode is already configured on each FortiGate, and that FortiAnalyzer logging is configured on the root FortiGate (see Configuring FortiAnalyzer on page 3984 and Configuring the root FortiGate and downstream FortiGates on page 3974 for more details). 

# To enable multi-VDOM mode:

config system global set vdom-mode multi-vdom end 

# Device configurations

# Root FortiGate (Root-E)

The Security Fabric is enabled, and configured so that downstream interfaces from all VDOMs can allow other Security Fabric devices to join. 

# To configure Root-E in the GUI:

1. Go to Security Fabric $>$ Fabric Connectors and double-click the Security Fabric Setup card. 

2. Set the Security Fabric role to Serve as Fabric Root. 

3. Enable Allow other Security Fabric devices to join and click the $^ +$ to add the interfaces (vlan50 and vlan90) from the vdom_nat1 and root VDOMs. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/7d42db6e0f7d43faed4ee6ebb512a89761c93530a7be0de51066cb4b3bd978f7.jpg)


4. Configure the other settings as needed. 

5. Click OK. 

# To configure Root-E in the CLI:

1. Enable the Security Fabric: 

```txt
config system csv  
set status enable  
set group-name "CSF_E"  
end 
```

2. Configure the interfaces: 

```txt
config system interface edit "vlan50" set vdom "vdom nat1" ... set allowaccess ping https ssh http fgfm fabric 
```

```txt
...   
next   
edit "vlan90" set vdom "root"   
...   
set allowaccess ping https ssh http fgfm fabric   
...   
next   
end 
```

# Downstream FortiGate 1 (Downstream-G)

# To configure Downstream-G in the GUI:

1. Go to Security Fabric $>$ Fabric Connectors and double-click the Security Fabric Setup card. 

2. In the Settings tab, set the Security Fabric role to Join Existing Fabric. 

3. Enter the Upstream FortiGate IP, which is the IP of the root FortiGate vdom_nat1 interface (192.168.5.5). Downstream-G must use the interface from the management VDOM to connect to the upstream FortiGate IP. 

4. Enable Allow other Security Fabric devices to join and click the $^ +$ to add the downstream interface (swvlan71) from the FG-traffic VDOM. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/58ef24e4f90f67d1f27212d850614928734c132f8e5b1799953c9247163c6734.jpg)


5. Configure the other settings as needed. 

6. Click OK. 

# To configure Downstream-G in the CLI:

1. Enable the Security Fabric: 

```txt
config system csf set status enable 
```

```batch
set upstream-ip 192.168.5.5 end 
```

2. Configure the interfaces: 

```txt
config system interface edit "sw-vlan71" set vdom "FG-traffic" ... set allowaccess ping https ssh http fgfm fabric ... next end 
```

# Downstream FortiGate 2 (Level2-downstream-H)

# To configure Level2-downstream-H in the GUI:

1. Go to Security Fabric $>$ Fabric Connectors and double-click the Security Fabric Setup card. 

2. In the Settings tab, set the Security Fabric role to Join Existing Fabric. 

3. Enter the Upstream FortiGate IP, which is the IP of the root VDOM on Downstream-G (192.168.71.7). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/eac9611415dd7329c0b36bd29bbf09efd3b271f43f7804fa4bbb83de78fe7238.jpg)


4. Configure the other settings as needed. 

5. Click OK. 

# To configure Level2-downstream-H in the CLI:

```txt
config system csv  
set status enable  
set upstream-ip 192.168.71.7  
end 
```

# Downstream FortiGate 3 (Level1-downstream-10)

# To configure Level1-downstream-10 in the GUI:

1. Go to Security Fabric $>$ Fabric Connectors and double-click the Security Fabric Setup card. 

2. In the Settings tab, set the Security Fabric role to Join Existing Fabric. 

3. Enter the Upstream FortiGate $I P$ , which is the IP of the root VDOM on Root-E (192.168.9.5). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/e422c7d162795d9848818855e8033a22cf20236228b79c5d0e5cdee9a1040e90.jpg)


4. Configure the other settings as needed. 

5. Click OK. 


To configure Level1-downstream-10 in the CLI:


```txt
config system csv  
set status enable  
set upstream-ip 192.168.9.5  
end 
```

# Device authorization and verification

# To authorize the downstream devices on the root FortiGate:

1. On Root-E, go to System $>$ Firmware & Registration. 

2. Select the unauthorized device and click Authorization $>$ Authorize for each downstream FortiGate. Once all the devices are authorized, the physical topology page shows the root and downstream FortiGates. The logical topology page shows the root and downstream FortiGates connected to interfaces in their corresponding VDOMs. 

# Other Security Fabric topics

The following topics provide instructions on configuring other Security Fabric use cases: 

l Synchronizing objects across the Security Fabric on page 4105 

l Group address objects synchronized from FortiManager on page 4112 

l Security Fabric over IPsec VPN on page 4113 

l Leveraging LLDP to simplify Security Fabric negotiation on page 4119 

l Integrate user information from EMS and Exchange connectors in the user store on page 4122 

# Synchronizing objects across the Security Fabric

When the Security Fabric is enabled, various objects such as addresses, services, and schedules are synced from the upstream FortiGate to all downstream devices by default. FortiOS has the following settings for object synchronization across the Security Fabric: 

l Set object synchronization (fabric-object-unification) to default or local on the root FortiGate. 

l Set a per object option to toggle whether the specific Fabric object will be synchronized or not. After upgrading from 6.4.3, this option is disabled for supported Fabric objects. The synchronized Fabric objects are kept as locally created objects on downstream FortiGates. 

l Define the number of task workers to handle synchronizations. 

The firewall object synchronization wizard helps identify objects that are not synchronized and resolves any conflicts. A warning message appears in the topology tree if there is a conflict. 

# Summary of CLI commands

# To configure object synchronization:

```txt
config system csf
    set fabric-object-unification {default | local}
    set configuration-sync {default | local}
    set fabric-workers <integer> 
```

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>fabric-object-unification</td><td>default: Global CMDB objects will be synchronized in the Security Fabric. 
local: Global CMDB objects will not be synchronized to and from this device. 
This command is available on the root FortiGate. If set to local, the device does not synchronize objects from the root, but will send the synchronized objects downstream.</td></tr><tr><td>configuration-sync</td><td>default: Synchronize configuration for FortiAnalyzer, FortiSandbox, and Central Management to root node. 
local: Do not synchronize configuration with root node.</td></tr><tr><td></td><td>If downstream FortiGates are set to local, the synchronized objects from the root to downstream are not applied locally. However, the downstream FortiGate will send the configuration to lower FortiGates.</td></tr><tr><td>fabric-workers</td><td>Define how many task worker process are created to handle synchronizations (1-4, default = 2). The worker processes dies if there is no task to perform after 60 seconds.</td></tr></table>

The per object setting can be configured on the root FortiGate as follows: 

```ruby
config firewall1<object> edit <name> set fabric-object{enable|disable} next   
end 
```

# Where:

l <object> is one of the following: address, address6, addrgrp, addrgrp6, service category, service custom, service group, schedule group, schedule onetime, or schedule recurring. 

l Enabling fabric-object sets the object as a Security Fabric-wide global object that is synchronized to downstream FortiGates. 

l Disabling fabric-object sets the object as local to this Security Fabric member. 

l If a device in the Fabric is in multi-VDOM mode, the GUI will not display the Fabric synchronization option. Even if this is enabled in the CLI, the object will not be synchronized to any downstream devices. 

# Sample topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/d755dcfe362c7434d284adebc65af2f08fd665f01b19520d40f468e54e1601a7.jpg)


In this Security Fabric, the root FortiGate (FGTA-1) has fabric-object-unification set to default so the Fabric objects can be synchronized to the downstream FortiGate. The level 1 downstream FortiGate (FGTB-1) has configuration-sync set to local, so it will not apply the synchronized objects locally. The level 2 downstream FortiGate (FGTC) has configuration-sync set to default, so it will apply the synchronized objects locally. 

In this example, firewall addresses and address groups are used. Other supported Fabric objects have the same behaviors. The following use cases illustrate common synchronization scenarios: 

l If no conflicts exist, firewall addresses and address groups can be synchronized to downstream FortiGates (see example below). 

l If a conflict exists between the root and downstream FortiGates, it can be resolved with the conflict resolution wizard. After the conflict is resolved, the firewall addresses and address groups can be synchronized to downstream FortiGates (see example below). 

l If set fabric-object (Fabric synchronization option in the GUI) is disabled for firewall addresses and address groups on the root FortiGate, they will not be synchronized to downstream FortiGates (see 

example below). 


To configure the FortiGates used in this example:


```txt
FGTA-1 # config system csv  
set status enable  
set group-name "fabric"  
set fabric-object-unification default  
end 
```

```txt
FGTB-1 # config system csv  
set status enable  
set upstream-ip 10.2.200.1  
set configuration-sync local  
end 
```

```txt
FGTC # config system csv  
set status enable  
set upstream-ip 192.168.7.2  
set configuration-sync default  
end 
```

# To synchronize a firewall address and address group in the Security Fabric:

1. Configure the firewall address on the root FortiGate: 

```txt
FGTA-1 # config firewall address  
edit "add_subnet_1"  
set fabric-object enable  
set subnet 22.22.22.0 255.255.255.0  
next  
end 
```

2. Configure the address group on the root FortiGate: 

```txt
FGTA-1 # config firewall addgrp edit "group_subnet_1" set member "add_subnet_1" set fabric-object enable next end 
```

3. Check the firewall address and address group on the downstream FortiGates: 

```txt
FGTB-1 # show firewall address add_subnet_1  
entry is not found in table 
```

```txt
FGTB-1 # show firewall addrgrp group_subnet_1  
entry is not found in table 
```

The synchronized objects are not applied locally on this FortiGate because configuration-sync is set to local. 

```txt
FGTC # show firewall address add_subnet_1  
config firewall address  
edit "add_subnet_1"  
setuuid 378a8094-34cb-51eb-ce40-097f298fcfdc  
set fabric-object enable  
set subnet 22.22.22.0 255.255.255.0  
next  
end 
```

```tcl
FGTC # show firewall addrgrp group_subnet_1  
config firewall addrgrp  
edit "group_subnet_1"  
setuuid 4d7a8a52-34cb-51eb-fce7-d93f76915319  
set member "add_subnet_1"  
set color 19  
set fabric-object enable  
next  
end 
```

The objects are synchronized on this FortiGate because configuration-sync is set to default. 

# To resolve a firewall address and address group conflict in the Security Fabric:

1. On FGTC, create a firewall address: 

a. Go to Policy & Objects $>$ Addresses and select Address. 

b. Click Create new. 

c. Configure the following: 

```txt
Name sync_add_1  
IP/Netmask 33.33.33.0 255.255.255.0 
```

d. Click OK. 

2. On FGTA-1 (Fabric root), create the firewall address with same name but a different subnet: 

a. Go to Policy & Objects $>$ Addresses and select Address. 

b. Click Create new. 

c. Configure the following: 

```txt
Name sync_add_1  
IP/Netmask 11.11.11.0 255.255.255.0  
Fabric synchronization Enable 
```

d. Click OK. 

3. Add the address to a different address group than what is configured on FGTC: 

a. Go to Policy & Objects $>$ Addresses and select Address Group. 

b. Click Create new. 

c. Configure the following: 

<table><tr><td>Name</td><td>sync_group4</td></tr><tr><td>Members</td><td>sync_add_1</td></tr><tr><td>Fabric synchronization</td><td>Enable</td></tr></table>

d. Click OK. 

4. Open the notification center drop dropdown. There is a message that 1 Firewall object is conflict with other FortiGates in the fabric. 

5. Resolve the conflict: 

a. Click the message in the notification center drop dropdown. The Firewall Object Synchronization pane opens. 

b. Click Rename All Objects. The conflicted object will be renamed on the downstream FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/b561a6af205c201fbbb644dbf1c87ab4695549d567e2056f15c5ac65b5553639.jpg)


c. The conflict is resolved. Click Close to exit the Firewall Object Synchronization pane. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/530d919ba900b80487d5f716dc747dd08151e7eabd735d9b3cfc8f29109028cb.jpg)


6. Verify the results on the downstream FortiGates: 

a. On FGTB-1, go to Policy & Objects $>$ Addresses. 

b. Search for sync_add_1 and sync_group4 in the Address and Group Address pages, respectively. No results are found. The synchronized objects are not applied locally on this FortiGate because configuration-sync is set to local. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/ae49dc46a3a13246cbaa42f6ba47cd653184245846848d4989f3e1e0b349b17f.jpg)


c. On FGTC, go to Policy & Objects $>$ Addresses. 

d. Search for sync_add_1 in the Address page. The original firewall address sync_add_1 was renamed to sync_add_1_FGTC by resolving the conflict on FGTA-1. The address sync_add_1 and address group sync_group4 are synchronized from FGTA-1. 

# To disable Fabric synchronization on the root FortiGate in the GUI:

1. On FGTA-1, create a firewall address: 

a. Go to Policy & Objects $>$ Addresses and select Address. 

b. Click Create new. 

c. Configure the following: 

Name 

add_subnet_3 

IP/Netmask 33.33.33.0 255.255.255.0 

Fabric synchronization Disable 

d. Click OK. 

2. Create the firewall address group and add the address: 

a. Go to Policy & Objects $>$ Addresses and select Address Group. 

b. Click Create new. 

c. Configure the following: 

```txt
Name group_subnet_3  
Members add_subnet_3  
Fabric synchronization Disable 
```

d. Click OK. 

3. On FGTB-1, go to Policy & Objects $>$ Addresses and search for subnet_3. No results are found because Fabric synchronization is disabled on the root FortiGate (FGTA-1). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/bcd938a5d7045ccc2fa3a4df17e56f1d968d18f0e0fc48a97eb72bf9a8be9355.jpg)



No results


0 Security Rating ssues 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/2318e6bb56a57856bafe798cc75b1129b42b7ee700c3ae5734bb7d46d0ced03e.jpg)


Updated: 10:19:56 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/f4211f833cba49cbe5457043e2c71f7e1ad531c3ea924aa05f75324d226a3685.jpg)


4. On FGTC, go to Policy & Objects $>$ Addresses and search for subnet_3. No results are found because Fabric synchronization is disabled on the root FortiGate (FGTA-1). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/635cca86d1aaaa14976153f098bf49f2307b91a29d2e7ef27fed0a8a16ce5694.jpg)



No results


0 Security Rating Issues 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/6de3f63fb1fece9c305a8cde12e8f52b9daecba61e35ee70e5fef913cd6c7548.jpg)


Updated: 10:19:56 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/7a0b98a87d668fed4bba405413561fd5d3eaafa0366ba7973eb76e7a8ca068ba.jpg)


# To disable Fabric synchronization on the root FortiGate in the CLI:

1. Configure the firewall address on the root FortiGate: 

```txt
FGTA-1 # config firewall address  
edit "add_subnet_3"  
set subnet 33.33.33.0 255.255.255.0  
set fabric-object disable  
next  
end 
```

2. Configure the address group on the root FortiGate: 

```txt
FGTA-1 # config firewall addgrpedit "group_subnet_3"set member "add_subnet_3" set fabric-object disable 
```

```txt
next end 
```

3. Check the firewall address and address group on the downstream FortiGates: 

```txt
FGTB-1 # show firewall address add_subnet_3  
entry is not found in table 
```

```txt
FGTB-1 # show firewall addrgrp group_subnet_3  
entry is not found in table 
```

```txt
FGTC # show firewall address add_subnet_3  
entry is not found in table 
```

```txt
FGTC # show firewall addrgrp group_subnet_3  
entry is not found in table 
```

The objects are not synchronized from the root FortiGate (FGTA-1) because the fabric-object setting is disabled. 

# Group address objects synchronized from FortiManager

Address objects from external connectors that are learned by FortiManager are synchronized to FortiGate. These objects can be grouped together with the FortiGate CLI to simplify selecting connector objects in the FortiGate GUI. Multiple groups can be created. 

This option is only available for objects that are synchronized from FortiManager. 

# To add an object to a connector group:

```txt
config user adgrp edit <object_name> set server-name "FortiManager" set connector-source <group_name> next end 
```

# Example

In this example, objects learned by the FortiManager from an Aruba ClearPass device are synchronized to the FortiGate. Some of the objects are then added to a group called ClearPass to make them easier to find in the object list when creating a firewall policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/bf95d361ab21c4ad3ed085757e0d959990086c01632b492c034f57c0db96763c.jpg)


Prior to being grouped, the synchronized objects are listed under the FortiManager heading in the object lists. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/5b596c2e71899f169cdf8a0d41347340943a1c776c91634d8585251fb445a7fb.jpg)


# To add some of the objects to a group:

```txt
config user adgrp edit "cp_test_FSSORULE" set server-name "FortiManager" set connector-source "ClearPass" next edit "cp_test[AirGroup v2]" set server-name "FortiManager" set connector-source "ClearPass" next end 
```

The objects are now listed under the ClearPass heading. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/1d103e5a960ced30ee1ebb8b29ea1d18c34376f6bf48e8ab64fffac92845b615.jpg)


# Security Fabric over IPsec VPN

This is an example of configuring Security Fabric over IPsec VPN. 

# Sample topology

This sample topology shows a downstream FortiGate (HQ2) connected to the root FortiGate (HQ1) over IPsec VPN to join Security Fabric. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/eaa95e7b62e7fb21d9dae203fd41ef76f3603c7dbb6727514776559276e82be1.jpg)


# Sample configuration

# To configure the root FortiGate (HQ1):

1. Configure the interface: 

a. Go to Network $>$ Interfaces. 

b. Edit port2: 

l Set Role to WAN. 

l For the interface connected to the internet, set the IP/Network Mask to 10.2.200.1/255.255.255.0 

c. Edit port6: 

l Set Role to DMZ. 

l For the interface connected to FortiAnalyzer, set the IP/Network Mask to 192.168.8.250/255.255.255.0 

2. Configure the static route to connect to the internet: 

a. Go to Network $>$ Static Routes and click Create New or Create New $>$ IPv4 Static Route. 

l Set Destination to 0.0.0.0/0.0.0.0. 

l Set Interface to port2. 

l Set Gateway Address to 10.2.200.2. 

b. Click OK. 

3. Configure the IPsec VPN: 

a. Go to VPN > IPsec Wizard. 

l Set Name to To-HQ2. 

l Set Template Type to Custom. 

l Click Next. 

l Set Authentication to Method. 

l Set Pre-shared Key to 123456. 

b. Leave all other fields in their default values and click OK. 

4. Configure the IPsec VPN interface IP address which will be used to form Security Fabric: 

a. Go to Network $>$ Interfaces. 

b. Edit To-HQ2: 

l Set Role to LAN. 

l Set the IP/Network Mask to 10.10.10.1/255.255.255.255. 

l Set Remote IP/Network Mask to 10.10.10.3/255.255.255.0. 

5. Configure the IPsec VPN local and remote subnets: 

a. Go to Policy & Objects $>$ Addresses. 

b. Click Create New 

l Set Name to To-HQ2_remote_subnet_2. 

l Set Type to Subnet. 

l Set IP/Network Mask to 10.10.10.3/32. 

c. Click OK. 

d. Click Create New 

l Set Name to To-HQ2_local_subnet_1. 

l Set Type to Subnet. 

l Set IP/Network Mask to 192.168.8.0/24. 

e. Click OK. 

f. Click Create New 

l Set Name to To-HQ2_remote_subnet_1. 

l Set Type to Subnet. 

l Set IP/Network Mask to 10.1.100.0/24. 

g. Click OK. 

6. Configure the IPsec VPN static routes: 

a. Go to Network $>$ Static Routes. 

b. Click Create New or Create New $>$ IPv4 Static Route. 

l For Named Address, select Type and select To-HQ2_remote_subnet_1. 

l Set Interface to To-HQ2. 

Click OK. 

c. Click Create New or Create New $>$ IPv4 Static Route. 

l For Named Address, select Type and select To-HQ2_remote_subnet_1. 

l Set Interface to Blackhole. 

l Set Administrative Distance to 254. 

d. Click OK. 

7. Configure the IPsec VPN policies: 

a. Go to Policy & Objects $>$ Firewall Policy 

b. Click Create New. 

l Set Name to vpn_To-HQ2_local. 

l Set Incoming Interface to port6. 

l Set Outgoing Interface to To-HQ2. 

l Set Source to To-HQ2_local_subnet_1. 

l Set Destination to To-HQ2_remote_subnet_1. 

l Set Schedule to Always. 

l Set Service to All. 

l Disable NAT. 

c. Click OK. 

d. Click Create New. 

l Set Name to vpn_To-HQ2_remote. 

l Set Incoming Interface to To-HQ2. 

l Set Outgoing Interface to port6. 

l Set Source to To-HQ2_remote_subnet_1, To-HQ2_remote_subnet_2. 

l Set Destination to To-HQ2_local_subnet_1. 

l Set Schedule to Always. 

l Set Service to All. 

l Enable NAT. 

l Set IP Pool Configuration to Use Outgoing Interface Address. 

e. Click OK. 

8. Configure the Security Fabric: 

a. Go to Security Fabric $>$ Fabric Connectors and double-click the Security Fabric Setup card. 

b. Select the Settings tab, and set the Security Fabric role to Serve as Fabric Root. 

c. Enter a Fabric name, such as Office-Security-Fabric. 

d. Ensure Allow other Security Fabric devices to join is enabled and add VPN interface To-HQ2. 

e. Click OK. 

9. Configure the FortiAnalyzer logging settings: 

a. Go to Security Fabric $>$ Fabric Connectors and double-click the Logging & Analytics card. 

b. Select the Settings tab, select the FortiAnalyzer tab, and set the Status to Enabled. 

c. Enter the FortiAnalyzer IP in the Server field (192.168.8.250). The Upload option is automatically set to Real Time. 

d. Click Refresh. The FortiAnalyzer serial number is verified. 

e. Click OK. 

# To configure the downstream FortiGate (HQ2):

1. Configure the interface: 

a. Go to Network $>$ Interfaces. 

b. Edit interface wan1: 

l Set Role to WAN. 

l For the interface connected to the internet, set the IP/Network Mask to 192.168.7.3/255.255.255.0. 

c. Edit interface vlan20: 

l Set Role to LAN. 

l For the interface connected to local endpoint clients, set the IP/Network Mask to 10.1.100.3/255.255.255.0. 

2. Configure the static route to connect to the internet: 

a. Go to Network $>$ Static Routes and click Create New or Create New $>$ IPv4 Static Route. 

l Set Destination to 0.0.0.0/0.0.0.0. 

l Set Interface to wan1. 

l Set Gateway Address to 192.168.7.2. 

b. Click OK. 

3. Configure the IPsec VPN: 

a. Go to VPN > IPsec Wizard. 

l Set VPN Name to To-HQ1. 

l Set Template Type to Custom. 

l Click Next. 

l In the Network IP Address, enter 10.2.200.1. 

l Set Interface to wan1. 

l Set Authentication to Method. 

l Set Pre-shared Key to 123456. 

b. Leave all other fields in their default values and click OK. 

4. Configure the IPsec VPN interface IP address which will be used to form Security Fabric: 

a. Go to Network $>$ Interfaces. 

b. Edit To-HQ1: 

l Set Role to WAN. 

l Set the IP/Network Mask to 10.10.10.3/255.255.255.255. 

l Set Remote IP/Network Mask to 10.10.10.1/255.255.255.0.0. 

5. Configure the IPsec VPN local and remote subnets: 

a. Go to Policy & Objects $>$ Addresses. 

b. Click Create New 

l Set Name to To-HQ1_local_subnet_1. 

l Set Type to Subnet. 

l Set IP/Network Mask to 10.1.100.0/24. 

c. Click OK. 

d. Click Create New 

l Set Name to To-HQ1_remote_subnet_1. 

l Set Type to Subnet. 

l Set IP/Network Mask to 192.168.8.0/24. 

e. Click OK. 

6. Configure the IPsec VPN static routes: 

a. Go to Network $>$ Static Routes and click Create New or Create New $>$ IPv4 Static Route. 

l For Named Address, select Type and select To-HQ1_remote_subnet_1. 

l Set Interface to To-HQ1. 

b. Click OK. 

c. Click Create New or Create New $>$ IPv4 Static Route. 

l For Named Address, select Type and select To-HQ1_remote_subnet_1. 

l Set Interface to Blackhole. 

l Set Administrative Distance to 254. 

d. Click OK. 

7. Configure the IPsec VPN policies: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

l Set Name to vpn_To-HQ1_local. 

l Set Incoming Interface to vlan20. 

l Set Outgoing Interface to To-HQ1. 

l Set Source to To-HQ1_local_subnet_1. 

l Set Destination to To-HQ1_remote_subnet_1. 

l Set Schedule to Always. 

l Set Service to All. 

l Disable NAT. 

b. Click OK. 

c. Click Create New. 

l Set Name to vpn_To-HQ1_remote. 

l Set Incoming Interface to To-HQ1. 

l Set Outgoing Interface to vlan20. 

l Set Source to To-HQ1_remote_subnet_1. 

l Set Destination to -HQ1_local_subnet_1. 

l Set Schedule to Always. 

l Set Service to All. 

l Disable NAT. 

d. Click OK. 

8. Configure the Security Fabric: 

a. Go to Security Fabric $>$ Fabric Connectors and double-click the Security Fabric Setup card. 

b. In the Settings tab, set the Security Fabric role to Join Existing Fabric. FortiAnalyzer automatically enables logging. FortiAnalyzer settings will be retrieved when the downstream FortiGate connects to the root FortiGate. 

c. Set the Upstream FortiGate IP to 10.10.10.1. 

d. Click OK. 

# To authorize the downstream FortiGate (HQ2) on the root FortiGate (HQ1):

1. In the root FortiGate (HQ1), go to System $>$ Firmware & Registration. 

The table highlights the connected FortiGate with its serial numbers that is unauthorized. 

2. Select the unauthorized device and click Authorization $>$ Authorize. 

After authorization, the downstream FortiGate (HQ2) appears in the Security Fabric widget. This means the downstream FortiGate (HQ2) has successfully joined the Security Fabric. 

# To check the Security Fabric over IPsec VPN:

1. On the root FortiGate (HQ1), go to Security Fabric $>$ Physical Topology. 

The root FortiGate (HQ1) is connected by the downstream FortiGate (HQ2) with VPN icon in the middle. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/bfb10f1e7a288520fb30a73b996dec39fbe5c39059e9fc796e9c4090743470bf.jpg)


2. On the root FortiGate (HQ1), go to Security Fabric $>$ Logical Topology. 

The root FortiGate (HQ1) VPN interface To-HQ2 is connected by downstream FortiGate (HQ2) VPN interface To-HQ1 with VPN icon in the middle. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/fee23fb27711d60b81c7f997e55efbd7d27baa90255b87fe188f75588cce289a.jpg)


# To run diagnostics:

1. To view the downstream FortiGate pending authorization on root FortiGate (HQ1): 

```txt
HQ1 # diagnose sys csv authorization pending-list Serial IP Address HA-Members Path 
```

```txt
FG101ETK18002187 0.0.0.0  
FG3H1E5818900718:FG101ETK18002187 
```

2. To view the downstream FortiGate (HQ2) after it joins the Security Fabric: 

```txt
HQ1 # diagnose sys csv downstream  
1: FG101ETK18002187 (10.10.10.3) Management-IP: 0.0.0.0 Management-port:0 parent: FG3H1E5818900718 path:FG3H1E5818900718:FG101ETK18002187 data received: Y downstream intf:To-HQ1 upstream intf:To-HQ2 admin-port:443 authorizer:FG3H1E5818900718 
```

3. To view the root FortiGate (HQ1) on the downstream FortiGate (HQ2) after joining the Security Fabric: 

```txt
HQ2 # diagnose sys csf upstream  
Upstream Information:  
Serial Number:FG3H1E5818900718  
IP:10.10.10.1  
Connecting interface:To-HQ1  
Connection status:Authorized 
```

# Leveraging LLDP to simplify Security Fabric negotiation

LLDP reception is enabled on WAN interfaces, which prompts FortiGates that are joining the Security Fabric if the upstream FortiGate asks. 

l If the interface role is undefined, LLDP reception and transmission inherit settings from the VDOM. 

l If the interface role is WAN, LLDP reception is enabled. 

l If the interface role is LAN, LLDP transmission is enabled. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/2ec20a83a28d7aacbc000cbfe3997d85d373a35d7599dad8bd28ce7d37b06463.jpg)


When a FortiGate B's WAN interface detects that FortiGate A's LAN interface is immediately upstream (through the default gateway), and FortiGate A has Security Fabric enabled, FortiGate B will show a notification on the GUI asking to join the Security Fabric. 

# To configure LLDP reception and join a Security Fabric in the GUI:

1. On FortiGate A, go to Network $>$ Interfaces. 

2. Configure an interface: 

l If the interface's role is undefined, under Administrative Access, set Receive LLDP and Transmit LLDP to Use VDOM Setting. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/50fb2e83101de8e89fe083c661f8273c255910e175aa4413b39dfc75d31149ab.jpg)


l If the interface's role is WAN, under Administrative Access, set Receive LLDP to Enable and Transmit LLDP to Use VDOM Setting. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/abb3a05b6fb0bf736427bc069ab0c6e45ce42d0cc551bb6447538fab2cbbebc0.jpg)


l If the interface's role is LAN, under Administrative Access, set Receive LLDP to Use VDOM Setting and Transmit LLDP to Enable. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/f7a77753dc30ac0dcd57d87aed6b89e4c5790b47b3191dd414881c53fa2175e5.jpg)


3. Click OK. A notification is shown on FortiGate B, You can connect to a Security Fabric via an upstream FortiGate at 10.10.10.1. 

4. Click the notification. The Security Fabric Settings page opens. All the required settings automatically configured. 

5. Click OK to apply the settings. 

# To configure LLDP reception and join a Security Fabric in the CLI:

1. Configure the interface on FortiGate A: 

l Undefined role 

```txt
config system interface edit "port3" set lldp-reception vdom set lldp-transmission vdom set role undefined next end 
```

l WAN role 

```txt
config system interface edit "wan1" set lldp-reception enable set lldp-transmission vdom set role wan next end 
```

l LAN role 

```txt
config system interface edit "port2" set lldp-reception vdom set lldp-transmission enable set role lan 
```

```txt
… next end 
```

2. Edit the Security Fabric settings on FortiGate B: 

```txt
config system csv  
set status enable  
set upstream-ip 10.2.200.1  
end 
```

# Integrate user information from EMS and Exchange connectors in the user store

When a FortiClient endpoint is managed by EMS, logged in user and domain information is shared with FortiOS through the EMS connector. This information can be joined with the Exchange connector to produce more complete user information in the user store. 

The diagnose user-device-store device memory list command displays detailed device information. 

# Example

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/8dd35db2a15ab9d72dfcc793ca47f9376261778417bbdf5b0cb46cf78f54996b.jpg)


In this example, the FortiClient PC user (test1) logs on to the AD domain (FORTINET-FSSO.COM), which is also the same domain as the Exchange server. The user information is pushed to the EMS server that the user is registered to. The FortiGate synchronizes the information from EMS, and at the same time looks up the user on the Exchange server under the Exchange connector. If the user exists on the Exchange server, additional information is fetched. These details are combined in the user store, which is visible in the FortiClient widget in the Status dashboard. 

# To configure the Exchange server:

```batch
config user exchange  
edit "exchange-140"  
set server-name "W2K8-SERV1"  
set domain-name "FORTINET-FSSO.COM"  
set username "Administrator" 
```

```batch
set password \*\*\*\*\*\* next end 
```


To configure the EMS server:


```txt
config endpoint-control fctems  
edit 1  
set status enable  
set name "ems133"  
set server "172.18.62.12"  
set certificate-fingerprint "4F:A6:76:E2:00:4F:A6:76:E2:00:4F:A6:76:E2:00:E0"  
next  
end 
```

# To view the user information in the GUI:

1. Go to Dashboard $>$ Status. 

2. In the FortiClient widget, hover over a device or user name to view the information. 


To view the user information in the CLI:


```python
diagnose user-device-store device memory list   
...   
Record #13: device_info 'ipv4_address' = '10.1.100.185' 'mac' = '00:0c:29:11:5b:6b' 'hardwareVASdor' = 'VMware' 'vdom' = 'root' 'os_name' = 'Microsoft' 'os_version' = 'Windows 7 Professional Edition, 32-bit Service Pack 1 (build   
7601)' 'hostname' = 'win7-5' 'unauth_user' = 'Administrator' 'last_seen' = '1611356490' 'host_src' = 'forticlient' 'user_info_src' = 'forticlient' 'is_forticlient_endpoint' = 'true' 'unjoined_forticlient_endpoint' = 'false' 'is_forticlient_unauth_user' = 'true' 'avatar_source' = 'OS' 'domain' = 'Fortinet-FSSO.COM' 'forticlient_id' = '\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* 
```

```txt
'vuln_count_high' = '0'  
'vuln_count_info' = '0'  
'vuln_count_low' = '0'  
'vuln_count_medium' = '0'  
'is_online' = 'true'  
interface_info  
'ipv4_address' = '10.1.100.185'  
'mac' = '00:0c:29:11:5b:6b'  
'master_mac' = '00:0c:29:11:5b:6b'  
'detected_INTERFACE' = 'port10'  
'last Seen' = '1611356490'  
'is/master_device' = 'true'  
'is(detected_INTERFACErole_wan' = 'false'  
'detected_INTERFACEfortitelemetry' = 'true'  
'forticlient_GATEway-interface' = 'port10'  
'on_net' = 'true'  
'is_online' = 'true' 
```

# Configuring the Security Fabric with SAML

Security Assertion Markup Language (SAML) is an open standard for exchanging authentication and authorization data between one Identity Provider (IdP) and one or more Service Providers (SP). Both parties exchange messages using the XML protocol as transport. FortiGate firewall devices can be configured as IdPs or SPs. 

When the Security Fabric is enabled, you can configure the root FortiGate as the IdP. You can also configure downstream FortiGates to be automatically configured as SPs, with all links required for SAML communication, when added to the Security Fabric. Administrators must still be authorized on each device. Credentials are verified by the root FortiGate, and login credentials are shared between devices. Once authorized, an administrator can move between Fabric devices without logging in again. 

Optionally, the downstream FortiGate can also be manually configured as an SP, and then linked to the root FortiGate. 

The authentication service is provided by the root FortiGate using local system admin accounts for authentication. Any of the administrator account types can be used for SAML log in. After successful authentication, the administrator logs in to the first downstream FortiGate SP, and can then connect to other downstream FortiGates that have the SSO account properly configured, without needing to provide credentials again, as long as admins use the same browser session. In summary, the root FortiGate IdP performs SAML SSO authentication, and individual device administrators define authorization on FortiGate SPs by using security profiles. 

# Configuring single-sign-on in the Security Fabric

SAML SSO enables a single FortiGate device to act as the identify provider (IdP), while other FortiGate devices act as service providers (SP) and redirect logins to the IdP. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/a4c3704c41ed621dacc474d41aa0ce9b7599d7ce3861904a56452692bf72547d.jpg)


Only the root FortiGate can be the identity provider (IdP). The downstream FortiGates can be configured as service providers (SP). 

The process is as follows: 

1. Configuring the root FortiGate as the IdP on page 4125 

2. Configuring a downstream FortiGate as an SP on page 4126 

3. Configuring certificates for SAML SSO on page 4128 

4. Verifying the single-sign-on configuration on page 4129 

You can also use the CLI. See CLI commands for SAML SSO on page 4130. 

# Configuring the root FortiGate as the IdP

# To configure the root FortiGate as the IdP:

1. Log in to the root FortiGate. 

2. Go to Security Fabric $>$ Fabric Connectors and double-click the Security Fabric Setup card. 

3. Enable SAML Single Sign-On. The Mode field is automatically populated as Identity Provider (IdP). 

4. Enter an IP address in the Management IP/FQDN field. 

5. Enter a management port in the Management port field. 

The Management IP/FQDN will be used by the SPs to redirect the login request. The Management IP/FQDN and Management port must be reachable from the user's device. 

# 6. Select the IdP certificate.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/8e1c0c30ee3d550c06930e736909671417f44ce9bf9d032ba98a90539a04773d.jpg)


# 7. Click OK.

# Configuring a downstream FortiGate as an SP

There are two ways to configure the downstream FortiGate: 

l From the root FortiGate 

l From within the downstream device 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/1c3ea84fb3b76a69782c2692e3e496a1b586ee2ad40e0326a62c7df75d4eb4b9.jpg)


An SP must be a member of the Security Fabric before you configure it. 

# To configure the downstream FortiGate from the root FortiGate:

1. Log in to the root FortiGate. 

2. Go to Dashboard $>$ Status and locate the Security Fabric widget. 

3. In the topology tree, hover over a FortiGate and click Configure. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/35db9a70579baecc2b688280dfd5cb12f010d90ac8fd31a1bf77911cfba46a89.jpg)


The Configure pane opens. 

4. Select a SAML Single Sign-On option. Auto sets the device to SP mode. Manual allows you to configure the SSO settings by clicking Advanced Options. 

5. Select a Default login page option. 

6. Select one of the following Default admin profile types: prof_admin, super_admin, or super_admin_ readonly. 

7. Enter an IP address in the Management IP/FQDN field. 

8. Enter a management port in the Management port field. The Management IP/FQDN will be used by the IdP and so other SPs can redirect to each other. The Management port must be reachable from the user's device. 

9. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/a428e7e460311f1c9f7f5675cc215954c84d3a27a5d9a96e86068241f25d4450.jpg)


# To configure the downstream FortiGate within the device:

1. Log in to the downstream FortiGate. 

2. Go to Security Fabric $>$ Fabric Connectors and double-click the Security Fabric Setup card. 

3. In the Settings tab, select a SAML Single Sign-On option. Auto sets the device to SP mode. Manual allows you to configure the SSO settings by clicking Advanced Options. 

4. Select a Default login page option. 

5. Select one of the following Default admin profile types: prof_admin, admin_no_access, super_admin, or super_admin_readonly. 

6. Enter an IP address in the Management IP/FQDN field. 

7. Enter a management port in the Management port field. 

The Management IP/FQDN will be used by the IdP and so other SPs can redirect to each other. The Management port must be reachable from the user's device. 

8. Click OK. 

# Configuring certificates for SAML SSO

Because communication between the root FortiGate IdP and FortiGate SPs is secured, you must select a local server certificate in the IdP certificate option on the root FortiGate. When downstream SPs join the IdP (root FortiGate), the SP automatically obtains the certificate. 

In the following SP example, the IdP certificate displays REMOTE_Cert_2, which is the root server certificate for the IdP: 

It is possible to manually import a certificate from an SP to the IdP so it can be used for authentication. 

# To manually import an SP certificate to an IdP:

1. Add the certificate: 

a. On the SP, go to Security Fabric $>$ Fabric Connectors and double-click the Security Fabric Setup card. 

b. Click Advanced Options. The SAML SSO pane opens. 

c. Enable SP certificate and select a certificate from the dropdown box. 

d. Click Download. The certificate is downloaded on the local file system. 

e. Click OK to close the SAML SSO pane. 

f. Click OK to close the Security Fabric Setup card. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/89bdd9decb3cb170cccc1721dd0ad91a58e7a9ee0f6ad1ca911fdc341d966c10.jpg)


2. Import the certificate: 

a. On the IdP, go to Security Fabric $>$ Fabric Connectors and double-click the Security Fabric Setup card. 

b. Click Advanced Options. The SAML SSO pane opens. 

c. In the Service Providers table, select the SP from step 1 and click Edit. 

d. Enable SP certificate and in the dropdown box, click Import. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/e00e8c235569270720b7320a40ee2106ce5b9b5835865bebd3cbd4e93e7410e6.jpg)


The Upload Remote Certificate window opens. 

e. Click Upload and select the certificate downloaded in step 1. 

f. Select REMOTE_Cert_2. 

g. Click OK. The certificate is imported. 

h. In the IdP certificate list, select the certificate that you imported. 

i. Click OK to close the SAML SSO pane. 

j. Click OK to close the Security Fabric Setup card. 

# Verifying the single-sign-on configuration

After you have logged in to a Security Fabric member using SSO, you can navigate between any Security Fabric member with SSO configured. 

# To navigate between Security Fabric members:

1. Log in to a Security Fabric member that is using SSO. 

2. In the top banner, click the name of the device you are logged in to. A list of Security Fabric members displays. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/fa6c0c475bbbaa9813aaca472a08eb5ab558168ef5166df29dd3f23b466fa866.jpg)


3. Click a Security Fabric member. The login page appears. Click Sign in with Security Fabric. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/1e76a7170e1dcf3929738277f8c75c2266338ad6ae30e40f40ff5439e024197d.jpg)


4. A prompt appears that an SSO administrator account has been created. Click Continue. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/361317516de8a2ed733bd93ac67b5e57ed54423c2650ea1550eb9385bde2e89e.jpg)


You are now logged in to the Security Fabric member with SSO. The letters "SSO" also display beside the user name in the top banner. 

5. Go to System $>$ Administrators $>$ Single-Sign-On Administrator to view the list of SSO admins created. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/73096134181b0b9eafd096b3ca5f213972fc7a3cb47fdabf9389b1c6715f2813.jpg)


# CLI commands for SAML SSO

To enter a question mark (?) or a tab, Ctrl + V must be entered first. Question marks and tabs cannot be typed or copied into the CLI Console or some SSH clients. 

# To configure the IdP:

```txt
config system saml  
set status enable  
set role identity-provider  
set cert "Fortinet_Factory"  
set server-address "172.16.106.74"  
config service-providers  
edit "csf_172.16.106.74:12443"  
set prefix "csf_ngczjwqxujfsbhrg9ivhehwu37fml20"  
set sp-entity-id "http://172.16.106.74/metadata/"  
set sp-single-sign-on-uri "https://172.16.106.74/saml/?acs"  
set sp-single-login-uri "https://172.16.106.74/saml/?sls"  
set sp-portal-uri "https://172.16.106.74/saml/login/"  
config assertion-attributes  
edit "username"  
next  
edit "tdoc@fortinet.com"  
set type email  
next  
end 
```

```txt
next end end end 
```


To configure an SP:


```shell
config system saml  
set status enable  
set cert "Fortinet_Factory"  
set ip-entity-id "http://172.16.106.74/saml-idp/csf_  
ngczjwqxujfsbhrg9ivhehwu37fm120/metadata/"  
set ip-single-sign-on-uri "https://172.16.106.74/csf_  
ngczjwqxujfsbhrg9ivhehwu37fm120/login/"  
set ip-single-login-uri "https://172.16.106.74/saml-idp/csf_  
ngczjwqxujfsbhrg9ivhehwu37fm120/login/"  
set ip-cert "REMOTE_Cert_1"  
set server-address "172.16.106.74:12443"  
end 
```


To configure an SSO administrator:


```txt
config system sso-admin  
edit "SSO-admin-name"  
set accprofile <SSO admin user access profile>  
set vdom <Virtual domain(s) that the administrator can access>  
next  
end 
```

# SAML SSO with pre-authorized FortiGates

You can set up SAML SSO authentication in a Security Fabric environment by starting with a root FortiGate that has one or more pre-authorized FortiGates. 

After the initial configuration, you can add more downstream FortiGates to the Security Fabric, and they are automatically configured with default values for a service provider. 

# To set up basic SAML SSO for the Security Fabric:

1. Log in to the root FortiGate of the Security Fabric. 

2. Go to Security Fabric $>$ Fabric Connectors and double-click the Security Fabric Setup card. 

3. Join two pre-authorized FortiGates to the root FortiGate (see Configuring the root FortiGate and downstream FortiGates on page 3974). 

4. Configure the IdP (see Configuring the root FortiGate as the IdP on page 4125). 

5. Configure the SPs (see Configuring a downstream FortiGate as an SP on page 4126). 

# Navigating between Security Fabric members with SSO

After you have logged in to a Security Fabric member by using SSO, you can navigate between any Security Fabric member with SSO configured. This can be done using the Security Fabric members dropdown menu or by logging in to a FortiGate SP from the root FortiGate IdP. 

# Security Fabric members dropdown

The Security Fabric members dropdown menu allows you to easily switch between all FortiGate devices that are connected to the Security Fabric. You can also use this menu to customize a FortiGate in the Security Fabric. 

# To navigate between Security Fabric members:

1. Log in to a Security Fabric member by using SSO. 

2. In the top banner, click the name of the device you are logged into with SSO. A list of Security Fabric members is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/3494b733ab715721636ccb53bd6e4cfb45e2f6272b1f0c1c5bf130e93064626d.jpg)


3. Click the Security Fabric member. 

You are logged in to the Security Fabric member without further authentication. 

# To customize a FortiGate in the Security Fabric:

1. In the Security Fabric members dropdown menu, hover the cursor over a FortiGate so the tooltip is shown. 

2. Click Configure. The Configure pane opens. 

3. Edit the settings as required. 

4. Click OK. 

# Logging in to an SP from the root IdP

The following example describes how to log in to a root FortiGate IdP, and navigate to other FortiGate SPs in the Security Fabric without further authentication. The local administrator account is named test3. The local administrator account must also be available as an SSO administrator account on all downstream FortiGate SPs. Different tabs of the same browser are used to log in to the various FortiGates. 

# To log in to a FortiGate SP from a root FortiGate IdP:

1. Log in to the root FortiGate IdP by using the local administrator account. In this example, the local administrator account is named test3. 

2. Go to Dashboard $>$ Status and locate the Security Fabric widget. 

3. In the topology tree, click one of the downstream FortiGate SPs, and select Login to <name of FortiGate>. The login screen is displayed. 

4. In the login screen, select Single Sign-On. 

By using cookies in your local browser for the already-authenticated SSO administrator, FortiGate logs you in to the downstream FortiGate SP as the SSO administrator. In this example, the SSO administrator name is test3. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/ceaaf8d380f8751e044ce2320e8c48e6b29b7cba3d41fe806e6492813d0156ef.jpg)


5. While still logged into the root FortiGate IdP in your browser, go to the browser tab for the root FortiGate IdP, and log in to another FortiGate SP that is displayed on the Security Fabric widget in the GUI. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/985727275cac4148f472f14ee45c01d10233f75bc5c84bedb0682032525c31f2.jpg)


SAML SSO login uses SAML_IDP session cookies of already authenticated admin users in your local browser cache to send to the root FortiGate IdP for authentication. If your browser cache is manually cleared, or you close your browser, you must authenticate again. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/f4420a2cbe7b95ca8762315e926ff2da2ddcccff5d49ae5140f2d3ab8465424f.jpg)


It is possible to log in to one downstream FortiGate SP in a Security Fabric, and then open another tab in your browser to connect to another FortiGate SP that is not a member of the Security Fabric. 

This is useful in cases where the SSO administrator and the local system administrator on the FortiGate SP both have the same login name, but are two different entities. 

# Integrating FortiAnalyzer management using SAML SSO

When a FortiGate acting as a Security Fabric root is configured as a SAML SSO identity provider (IdP), the FortiAnalyzer of the Security Fabric can register itself as a service provider (SP). This simplifies the configuration by enabling the setting in FortiAnalyzer to facilitate Fabric SSO access to the FortiAnalyzer once authenticated to the root FortiGate. When signed in using SSO, the FortiAnalyzer includes a Security Fabric navigation dropdown, which allows easy navigation to FortiGates in the Fabric. 

# To enable FortiAnalyzer as a Fabric SP in the GUI:

1. On the root FortiGate, go to Security Fabric $>$ Physical Topology or Logical Topology. 

2. In the topology, click the FortiAnalyzer icon and select Login to FortiAnalyzer. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/e3813cdfc95837223efa43bfbe098bf5e7e596f6a5bd41970a636afca3476adc.jpg)


3. Enter the credentials to log in. A Security Fabric must be configured with the Fabric devices listed under the Fabric name. 

4. See Enabling SAML authentication in a Security Fabric in the FortiAnalyzer Administration Guide for more details. 

# To enable FortiAnalyzer as a Fabric SP in the CLI:

1. In FortiAnalyzer, enable the device as a Fabric SP: 

```txt
config system saml  
set status enable  
set role FAB-SP  
set server-address "192.168.1.99"  
set user-auto-create enable  
end 
```

FortiAnalyzer will register itself on the FortiGate as an appliance. 

2. Verify the configuration in FortiOS: 

```batch
show system saml   
config system saml   
set status enable   
set role identity-provider   
set cert "fortigate/domain.tld"   
set server-address "192.168.1.99"   
config service-providers edit "appliance_192.168.1.103" set prefix "csf_76sh0bm4e7hf1ty54w42yrrv88tk8uj" set sp-entity-id "http://192.168.1.103/metadata/" set sp-single-sign-on-uri "https://192.168.1.103/saml/?acs" set sp-single-login-uri "https://192.168.1.103/saml/?sls" set sp-portal-uri "https://192.168.1.103/saml/login/" config assertion-attributes edit "username" next 
```

```txt
edit "filename" set type profile-name next end next end end 
```

# To navigate between devices using SAML SSO in FortiOS:

1. Log in to the root FortiGate. 

2. Go to Security Fabric $>$ Physical Topology or Logical Topology. 

3. In the topology, click the FortiAnalyzer icon and select Login to FortiAnalyzer. 

# Integrating FortiManager management using SAML SSO

When a FortiGate is configured as the SAML SSO IdP, FortiManager can be added as an SP. 

# To configure FortiManager as a Fabric SP:

1. On the root FortiGate, go to Security Fabric $>$ Fabric Connectors, and edit the Security Fabric Setup connector. 

2. In the SAML Single Sign-On section, click Advanced Options. 

3. In the Service Providers section, click Create New. 

4. Enter a name and a prefix for the SP. FortiOS generates a unique prefix, but you can enter your own. 

5. In SP address, enter the FortiManager address including the port number. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/780713874dfa329d13fceaa8f20d7519175ff10cb56495fe1a56611012d517fc.jpg)


6. Click OK. 

7. In FortiManager, go to System Settings $>$ SAML SSO and in the Single Sign-On Mode section, click Service Provider (SP). 

8. Configure the IdP Settings: 

a. For IdP Type, click Fortinet. 

b. For IdP Address, enter the root FortiGate address including the port number. 

c. Enter the Prefix of the SP. 

d. For IdP Certificate, import the same certificate used on the root FortiGate. 

# e. Click Apply.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/c90ae9659586833b87b0de14b94e175eb32c12aba1bbab1b92af1e6f5a415c97.jpg)


9. To verify that the configuration works, log out of FortiManager and log in using the Login via Single-Sign-On link. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/426ae29126e21c62fb1f86ce267fadaa58a06073aa08f9b4446f05cb54d7e421.jpg)


# Advanced option - FortiGate SP changes

From a root FortiGate IdP, you can edit each of the FortiGate SPs. For example, you can edit a FortiGate SP to generate a new prefix, or you can add or modify SAML attributes. When you generate a new prefix value, it is propagated to the respective downstream FortiGates. 

# To edit an SP from the root FortiGate (IdP):

1. Go to Security Fabric $>$ Fabric Connectors and double-click the Security Fabric Setup card. 

2. Click Advanced Options. The SAML SSO pane opens. 

3. In the Service Providers table, select a device and click Edit. The Edit Service Provider pane opens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/40625d2c1e05006ec9539cd409bb8ebbdfabd18a1f7cb7971217d8fbfa440aa9.jpg)


4. Edit the settings as needed. 

5. Click OK. 

# Security rating

The security rating uses real-time monitoring to analyze your Security Fabric deployment, identify potential vulnerabilities, highlight best practices that can be used to improve the security and performance of your network, and calculate Security Fabric scores. 

The Security Fabric $>$ Security Rating page contains the following tabs: 

l Security Controls on page 4138 

l Vulnerabilities on page 4143 

This section also includes: 

l Security Fabric score on page 4145 

l Security rating insights on page 4146 

l Logging the security rating on page 4148 

l Security rating visibility on page 4148 

l Security rating tooltip controls New on page 4153 

# Security Controls

On the Security Fabric $>$ Security Rating page, the Security Controls tab displays the results for all security rating checks: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/83f8875d0c599822ddfb2e7344e9db2a7b88b4b516c991d79790e41d8b484c39.jpg)


l A summary chart identifies of how many items passed, failed, or are exempt from security rating checks. 

l Categories against which the security rating tests were run are identified (such as Uncategorized, Audit Logging & Monitoring, Data Protection, and so on) and the assigned grade for each category is displayed (such as A, B, $F ,$ and so on). 

The letter grade is calculated based on the percent of tests in a category that passed: 

l $A = 9 0 \%$ and above 

l $B = 8 0 \%$ to $190 \%$ 

l $C = 7 0 \%$ to $1 \%$ 

l $\mathsf { D } = 6 0 \%$ to $< 7 0 \%$ 

l $E = 5 0 \%$ to $< 6 0 \%$ 

l F = Less than $50 \%$ 

For example, if eight out of ten tests in a category passed, then $80 \%$ of the tests passed, and the category would be given a B grade. 

l A report of details that is organized in the following security rating categories: Fabric Coverage (available for devices in a Security Fabric), Optimization, Security Posture, and Uncategorized. Expand each category to display rows of test details. Click each row to display the Test Details pane. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/69a93be6c20d4fc7a3ac117160ac825a777e2addb80baad57a9a35f2c243fcf7.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/487dcf9ba3071bcec8b2e886c3d1738ce32a71ec11ebaa88782e2f980eb98b8c.jpg)


The following licensing options are available for security rating checks: 

l A base set of free checks 

l A licensed set that requires a FortiGuard Security Rating Service subscription The base set of free checks can be run locally on FortiGate. Full details about security rating including the free and licensed checks available can be found in the Security Rating Reference Guide. 

# To view security controls:

1. On the root FortiGate, go to Security Fabric $>$ Security Rating. The Security Controls pane opens. 

2. For the graded test categories, hover the cursor over a test category to view the calculation breakdown. 

3. For the summary chart, click the Passed, Failed, or Exempt words or associated colors in the chart to filter the report results. 

For example, click Failed to display only failed tests in the report. 

Click Result to remove the filter, or click the X beside the filter in the Search bar 

4. Expand each security rating category in the report to view its details. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/594be22588f0ab6889b20b747441e73f0502d482761ba62fea515ef8b849091e.jpg)


5. In the report, click each row to view its Test details pane, which includes two tabs: Results and Info & Compliance. 

Click Details to hide and display the Test details pane for a selected row in the report. 

If a test category failed, the Results section includes a link to the GUI page where you can resolve the problem. 

The Info & Compliance tab includes the security controls used for the test and links to specific FSBP, PCI, or CIS compliance policies. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/31d3c58c9f4816224ad00fa3ea1a2e0321245b754c12be3480c14bbe20e572a3.jpg)


6. Select FSBP, PCI, or CIS to filter the report for the selected compliance policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/ec4ab0629d18006c5533f839c9702eb98bc740dca74f5e210aaed8c250d7aae6.jpg)


The FortiGate must have a valid Attack Surface Security Rating license to view security ratings grouped by CIS. 

# 7. Click Export to export the report to a CSV or JSON file.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/6af3656297b338ecc893b0befc39ab4cc572e64ab7a19cdb1c03016687680186.jpg)


# 8. Click the gear icon to customize the report table by adding more columns.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/5c42cb49f1205c73b4e881daf0914110a67526192e5de0179b1c15d8735644ad.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/583d07421062175602094c48b64317967de511a736f8917efef759916f5db0fa.jpg)


To exit the current view, click the x beside the search item to return to the summary view. 

# Multi-VDOM mode

In multi-VDOM mode, security rating reports can be generated in the Global VDOM for all of the VDOMs on the device. Administrators with read/write access can run the security rating report in the Global VDOM. Administrators with read-only access can only view the report. 

On the report scorecards, the Scope column shows the VDOMs that the check was run on. 

Global scope: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/896f5f09728adaaaa725f8a019043273a07f6243ed6f694a591452966d3d18e1.jpg)


# VDOM scope:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/6e965832a480441e3e830c9e26c0fd2249505fc7da0ff3b578dcd96e2f50f968.jpg)


The security rating event log is available on the root VDOM. 

# Security rating check scheduling

By default, security rating checks are scheduled to run automatically every eight hours. 

The security rating also runs automatically for only the specific check when the relevant configuration changes are made. 

# Vulnerabilities

On the Security Fabric $>$ Security Rating page, the Vulnerabilities tab displays PSIRT advisory and Outbreak detection entries that are included in the downloaded Security Rating package: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/d432487b9879f28f9951b8b72122a9b4d818e10a30a2d3b072faccddbff9512f.jpg)


# PSIRT-related notifications

On a FortiGate with a valid Firmware license, the separate Security Rating package downloaded from FortiGuard supports PSIRT vulnerabilities, which are highlighted in security rating results. PSIRT Package Definitions are part of the Firmware entitlement. 

# To verify the FortiGuard license entitlement in the GUI:

1. Go to System $>$ FortiGuard and expand the License Information table. 

2. Expand the Firmware & General Updates section. 

3. Check that PSIRT Check definitions appears in the list and the license is valid. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/d4bb643d34bd49c0a094e67d94ac2f5ee7ec238dfcaaa9c52ac831abfa29d4e1.jpg)


# To verify the FortiGuard license entitlement in the CLI:

```txt
# diagnose autoupdate versions
...
Security Rating Data Package
Version: 5.00022
Contract Expiry Date: Fri Nov 24 2023
Last Updated using scheduled update on Mon Sep 11 09:44:21 2023
Last Update Attempt: Tue Sep 12 16:29:10 2023
Result: No Updates 
```

The following notifications are visible in the GUI. 

l Warning message: if the security rating result indicates a vulnerability with a critical severity, then the FortiOS GUI displays a warning message in the header and a new notification under the bell icon. The View Vulnerability link appears in the header for global administrators. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/2d9e9eac2279903a2320bc1cf11e6a9a9c34b926ac32fb09ede316751136cd93.jpg)


Clicking the warning message redirects to the System $>$ Firmware & Registration page, where administrators are encouraged to update any affected Fortinet Fabric devices to the latest firmware releases to resolve the critical vulnerabilities. 

l Tooltip: a tooltip for the critical vulnerability label on the System $>$ Firmware & Registration page lists the vulnerability, and it links to the Security Fabric $>$ Security Rating page where more details about the vulnerability are displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/8129027db339ed91e25275ddc4a8c6e81a4caa52aa927e2f1976fdbc4374e13a.jpg)


# To view vulnerability results after performing security rating scan:

```markdown
# diagnose reportrunner vuln-read  
Index: 0  
Name: FG-IR-23-001: FortiOS / FortiManager / FortiAnalyzer / FortiWeb / FortiProxy / FortiSwitchManager - Heap buffer underflow in administrative interface  
FortiGate Serial: FGVM02TM23000000 
```

# To clear the vulnerability result:

```txt
diagnose reportrunner vuln-clean Deleted temporary critical vulnerability file 
```

# FortiGuard IoT vulnerability-related checks

There are two rating checks in the Security Posture report related to IoT vulnerabilities: 

l The FortiGuard IoT Detection Subscription rating check will pass if the System $>$ FortiGuard page shows that the IoT Detection Definitions (under the Attack Surface Security Rating entitlement) is licensed. In this example, the result is marked as Passed because the license is valid. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/88cef3e260d9c1676045bc2a8ab33a0cd7655bb8278347e846ea14386d8c0d9e.jpg)


l The FortiGuard IoT Vulnerability rating check will fail if any IoT vulnerabilities are found. Hover over the device name to display the tooltip, which includes an option to View IoT Vulnerabilities. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/8ca98af3f741bd52cc5edda1504edf22624de43078f5bfd5ec81c66e297ec929.jpg)


To detect IoT vulnerabilities, the FortiGate must have a valid IoT Definitions license, device detection must be configured on a LAN interface used by IoT devices, and a firewall policy with an application control sensor must be configured. 

# Security Fabric score

The Security Fabric score is calculated when a security rating check is run, based on the severity level of the checks that are passed or failed. A higher scores represents a more secure network. Points are added for passed checks and removed for failed checks. 

<table><tr><td>Severity level</td><td>Weight (points)</td></tr><tr><td>Critical</td><td>50</td></tr><tr><td>High</td><td>25</td></tr><tr><td>Medium</td><td>10</td></tr><tr><td>Low</td><td>5</td></tr></table>

To calculate the number of points awarded to a device for a passed check, the following equation is used: 

$$
\text {s c o r e} = \frac {\text {<   s e v e r i t y l e v e l w e i g h t >}}{\text {<   # o f F o r t i G a t e s >}} \times \text {<   s e c u r e F o r t i G a t e m u l t i p l i e r >}
$$

The secure FortiGate multiplier is determined using logarithms and the number of FortiGate devices in the Security Fabric. 

For example, if there are four FortiGate devices in the Security Fabric that all pass the compatible firmware check, the score for each FortiGate device is calculated with the following equation: 

$$
\frac {5 0}{4} \times 1. 2 9 2 = 1 6. 1 5 \mathrm {p o i n t s}
$$

All of the FortiGate devices in the Security Fabric must pass the check in order to receive the points. If any one of the FortiGate devices fails a check, the devices that passed are not awarded any points. For the device that failed the check, the following equation is used to calculated the number of points that are lost: 

$$
\text {s c o r e} = <   \text {s e v e r i t y l e v e l w e i g h t} > x <   \text {s e c u r e F o r t i G a t e m u p d i s i p l e r} >
$$

For example, if the check finds two critical FortiClient vulnerabilities, the score is calculated with the following equation: 

$$
- 5 0 \times 2 = - 1 0 0 \text {p o i n t s}
$$

Scores are not affected by checks that do not apply to your network. For example, if there are no FortiAP devices in the Security Fabric, no points will be added or subtracted for the FortiAP firmware version check. 

# Security rating insights

Objects, such as firewall policies or interfaces, with security rating recommendations are highlighted in the GUI. Hover over highlighted objects to display a Security Rating Insights tooltip. A Security Rating Insights button also displays at the bottom of the table. 

Dismissed issues are unique for each administrator. Hashes for dismissed notifications are saved in local storage. If a user clears the local storage, all issues will show up again as not dismissed. 

Once an issue is resolved, the notification disappears after the next security rating report runs. 

# To view security rating insights for firewall policies:

1. Go to Policy & Objects $>$ Firewall Policy. 

Objects with security rating recommendations are highlighted. 

2. Hover over any highlighted object to display a tooltip that shows Security Rating Insights: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/6416770934056d81e72a6feb42f19d6a99ad0aa1f2419a8c53296bf8e7259fa2.jpg)


3. Below the table, click Security Rating Insights to display relevant issues. 

4. Select an issue, such as Unused Policies to display a banner and filter that you can use to filter down to the applicable entries. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/96c67317411b734f7821ae9dc707c93c2ca8c4850dcca22f35c1b076e40489f3.jpg)


5. Click the X in the banner to close the issue. 

# To view security rating insights for network interfaces:

1. Go to Network $>$ Interfaces. 

Objects with security rating recommendations are highlighted. 

2. Hover over any highlighted object to display a tooltip that shows Security Rating Insights: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/bf8e2be69490e11bae84f936e9ad1916b07d0087821e17e8fb8e603d122cecf5.jpg)


3. Below the table, click Security Rating Insights to display relevant issues. 

4. Select an issue to display a banner and filter that you can use to filter down to the applicable entries. 

5. Click the X in the banner to close the issue. 

# Logging the security rating

The results of past security checks are available on the Log & Report $>$ System Events page. Click the Security Rating Events card to see the detailed log. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/5f809275d80a2193e414f0857dc178b0ca305134f0e4485ee1ef20218ab8150b.jpg)


An event filter subtype can be created for the Security Fabric rating so event logs are created on the root FortiGate that summarize the results and show detailed information for the individual tests. 

# To configure security rating logging using the CLI:

```txt
config log eventfilter set security-rating enable end 
```

# Security rating visibility

Security ratings tests that are not relevant can be hidden, streamlining the user experience by displaying only pertinent information. 

A Security Fabric is not required for this feature. If multiple FortiGates are in a Security Fabric, hidden security ratings can be synchronized from the root FortiGate device to downstream FortiGate devices, or overridden locally on the downstream devices. 

# To disable showing a security rating control in the default report:

1. Go to Security Fabric $>$ Security Rating. 

2. Find Unsecure Protocol - Telnet in the table, right-click on it, and select Report Visibility $>$ Hide. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/81d892fed453fa28474645b43c4c50317112ebd46234c0077509f96749e7d14a.jpg)


The Unsecure Protocol - Telnet control is no longer shown in the list. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/f369685b26fe0084a70f861c62828555556ce29f70a3d4b88ce6f75cf06f065d.jpg)


3. Change the View to All to show the Unsecure Protocol - Telnet control in the table when Report Visibility is set to Hide. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/ca4683d2f6a48b96aa53f8855992ff481c5e505e45762ad4d5f55c622e913057.jpg)


All hidden controls are then shown in the table. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/7ad4502dcb0f631293956acbaca97dfa74251c94aa08cfe31d986ea8dd0f509d.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/7ce337b11d5f97727b68a2f95e4deac0fad99730a3c6753f7b17a78a97bc8e20.jpg)


The Visibility column is not shown by default. Edit the column settings to show it in the table. See Column settings on page 55 for details. 

# To disable showing a security rating control as an insight across the GUI:

1. Go to Network $>$ Interfaces. 

2. Edit an interface to enable TELNET administrative access. 

3. Click on the Security Rating Insights, or hover over the interface name to see the Unsecure Protocol - Telnet warning. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/9fc1305b0079a10d32376104f5bef3544bcc25dcd67ebd09bacf6bc800a6dc9a.jpg)


4. Go to Security Fabric $>$ Security Rating. 

5. Find Unsecure Protocol - Telnet in the table, right-click on it, and select Insight Visibility $>$ Hide. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/e73feea01baecbb8d0c787d79e39274f3879f9571311ac2cece9077c0bcf5378.jpg)


6. Go to Network $>$ Interfaces. 

7. Click on the Security Rating Insights, or hover over the interface name to see that the Unsecure Protocol - Telnet warning is no longer shown. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/5cdb77e506f06d71e3d31a237c27b64a37a2fc16eb991444a7313f4f9efa6a6a.jpg)


# To configure security rating control in the CLI:

```txt
config system security-rating controls edit <control name> set display-report {enable | disable} set display-insight {enable | disable} next end 
```

<table><tr><td>Variable</td><td>Description</td></tr><tr><td>display-report {enable | disable}</td><td>Enable/disable displaying the Security Rating control in the default report (default = enable).</td></tr><tr><td>display-insight {enable | disable}</td><td>Enable/disable displaying the Security Rating control as an insight across the GUI (default = enable).</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/c4a96912117914375e41d9e9334adf562aac78e6df87fa7d808511db23b71609.jpg)


Security rating control names are hidden in the CLI until they are configured. 

# To configure synchronizing security rating visibility settings on downstream devices in a Security Fabric:

```txt
config system csv
set configuration-sync {default | local}
end 
```

```txt
config system security-rating settings set override-sync {enable | disable} end 
```

<table><tr><td>Variable</td><td>Description</td></tr><tr><td>configuration-sync {default | local}</td><td>Configuration sync mode.
• default: Synchronize configuration for IPAM, FortiAnalyzer, FortiSandbox, and Central Management to root node (default).
• local: Do not synchronize configuration with root node.</td></tr><tr><td>override-sync {enable | disable}</td><td>Enable/disable overriding Security Rating control settings that are synchronized from the Security Fabric&#x27;s root FortiGate (default = disable).</td></tr></table>

When configuration-sync is set to local, the system security-rating settings command is not available. 

# Security rating tooltip controls NEW

Security Rating tooltips include a footer button to view all insights for a configuration object, plus individual controls to hide specific insights directly from the tooltip. Hidden insights are still indicated, improving visibility and user control. 

In the Security Rating Insight, tooltips to allow actions for the individual insights so they can be hidden directly from the tooltip. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/abb8dcf358a39a9cc11cfc28750bfbf505559a8d45564723429cbbabdb230143.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/b756762e6ead409d6fefa4b1750579e3477444febd41a38ad63a7ff2def8b4e9.jpg)


The insights can also be hidden or unhidden using the CLI: 

```txt
config system security-rating controls edit "DeviceDiscovery" set display-insight {enable | disable} 
```

next end 

In the tooltip, the View all insights button will open the Security Rating page, where a special filter is preapplied that shows all the insights (hidden or not) for the specific entry. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/3deef1bad81d92396a0c1bbbc1631ca4615892b12485d57778a90dd050a0ed5f.jpg)


Security Rating is visible in the VDOM scope for global administrators, and is displayed in both the Global and VDOM scopes. 

l Global 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/150974eeac0d6e95f2839006ebb7ba8238dc0be5991b0a2f15213cdb9a77045d.jpg)


l Root VDOM 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/c7669bfe2051cf54c94e755fdb43e6da06763e2df454cbffb9917cf4bee1ec64.jpg)


# l VDOM

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/3c532c81cdf54b360c733d4bb63717bb67b90df8c9075491ac189463706d317a.jpg)


# Automation stitches

Automation stitches automate the activities between the different components in the Security Fabric, which decreases the response times to security events. Events from any source in the Security Fabric can be monitored, and action responses can be set up to any destination. 

The automation settings can be synchronized within the Security Fabric, or can only apply to an individual FortiGate in the Security Fabric. Automation stitches can only be created on the root FortiGate in a Security Fabric. 

# To configure automation setting synchronization in a Security Fabric:

```txt
config automation setting set fabric-sync {enable | disable} end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/8fd1008962e25907921bc43bee5a2675a7b1dba8dfcbf84b556950e7f7f647c4.jpg)


Automation stitches can also be used on FortiGates that are not part of a Security Fabric. 

An automation stitch consists of two parts: the trigger and the actions. The trigger is the condition or event on the FortiGate that activates the action, for example, a specific log, or a failed log in attempt. The action is what the FortiGate does in response to the trigger. 

Automation stitches that use cloud-based actions (AWS Lambda, Azure Function, Google Cloud Function, and AliCloud Function) have the option to delay an action after the previous action is completed. 

Diagnose commands are available in the CLI to test, log, and display the stitch history and settings. 

# Creating automation stitches

To create an automation stitch, a trigger event and a response action or actions are selected. Automation stitches can be tested after they are created. 

In the GUI, go to Security Fabric $>$ Automation and click Create New. Automation stitches, actions, and triggers are configured in separate dialogs. 

The stitch Action execution can be set to either Sequential or Parallel. In sequential execution, actions will execute one after another with a delay (if specified). If one action fails, then the action chain stops. This is the default setting. In parallel execution, all actions will execute immediately when the stitch is triggered. 

When creating a stitch, clicking Add Trigger and Add Action displays a list of available triggers and actions, and the option to create a new one. 

# Create New Automation Stitch

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/ecb4a6dcfb2026cf5e10c52a4c1e680732e1ff4cf6b635e3c8373ac248d88cd8.jpg)


# Guides

Execute a CLI script based on CPU and memory thresholds 

Default automation stitches 

Relevant Documentation 

Video Tutorials 

Automation for debug commands? 

See More 

# Stitch

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/594382760e8013f0f94276a5b8838b85f27bf1b504398820326845d9988f2936.jpg)


Cancel 

Once the stitch is configured, a process diagram of the trigger, actions, and delays is displayed. A delay can be added before an action if Sequential action execution is used. Executing the next action can be delayed by up to 3600 seconds (one hour). 

# Create New Automation Stitch

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/552484793121fdfcf044128c26f9665cefc2014ee9c397766a608636bb4f3af8.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/3348a4fa0540827427a801d458638fd89854feede728761eff163dfb12c8cb87.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/04dcb7e1d3a7ec840bf766fb043c3dcff2824388517fa1a2139f57287b236965.jpg)


Triggers and actions can be configured separately, and then added to an automation stitch. 

The maximum number of automation stitches that are allowed to run concurrently can be configured in the CLI (32 - 256, default = 128). 

# To configure the maximum number of concurrent automation stitches:

```html
config automation setting set max-concurrent-stitches <integer> end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/f7aa4f2d1ff4163602044b57e4dab198aed2d9f16c373e49046991a050b46d1c.jpg)


Starting in FortiOS 7.6.4, administrators can use the CLI to control memory pool usage by the automation daemon. The reserved memory scales with the number of concurrent automation stitches to reduce the overall memory overhead across all FortiGate models. 

```txt
config automation setting set secure-mode {enable | disable} end 
```

# Tabs on the Automation page

On the Security Fabric $>$ Automation page, there are tabs for Stitch, Trigger, and Action. The Stitch tab is the default view that lists the trigger and actions used in each stitch. Individual triggers and actions can be created or edited in the corresponding tabs. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/f10284ace6d434dcd6da3235e882e4bf67353dcd4298957e2f210dd2ab341364.jpg)


Click Trigger to view the list of triggers. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/9136238ab02ebbd1fdc0296c606536ec58b76cf4d4eb08e89dba79511b8647d0.jpg)


Click Action to view the list of actions. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/9ace62dc93781f2d0d8201167430a28e1fbc5b4366c74ef1f4a7f55b950ec576.jpg)


# Sample configuration

The following example shows how to configure an automation stitch with an Any Security Rating Notification trigger with AWS Lambda and Email actions. There is a 60-second delay before the Email action. 

# To configure the automation stitch in the GUI:

1. Go to Security Fabric $>$ Automation and click Create New. 

2. Enter the stitch name and description. 

3. Configure the trigger: 

a. Click Add Trigger. 

b. Select Any Security Rating Notification. 

c. Click Apply. 

4. Configure the AWS Lambda function action: 

a. Click Add Action. 

b. Click Create and select AWS Lambda. 

c. Enter the following: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/96d5aad104f466da45d8433c2d36be5c3b7362e3a0b2517e86a8639ff8ac8657.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/07c35060a4ade470f2d0e7721fd90d085f31d02283e929e655564612bb812ae3.jpg)


d. Click OK. 

e. Select the action in the list and click Apply. 

5. Configure the Email notification action: 

a. Click Add Action. 

b. Click Create and select Email. 

# c. Enter the following:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/ff6217a622afa32d1970ea8a2fdb938129a47aa24fedc5a85560b52351b278f2.jpg)


# d. Click OK.

e. Select the action in the list and click Apply. 

6. Click the Add delay located between both actions. Enter 60 and click OK. 

7. Click OK. 

# To configure the automation stitch in the CLI:

# 1. Configure the trigger:

```txt
config system automation-trigger edit "Any Security Rating Notification" set event-type security-rating-summary set report-type any next end 
```

# 2. Configure the actions:

```txt
config system automation-action  
edit "aws_no_delay"  
set action-type aws-lambda  
set aws-api-key xxxxxxxxxx  
set url "xxxxxxxxxxx.execute-api.us-east-1.amazon.com/xxxxxx"  
config http-headers  
edit 1 
```

```txt
set key "header2" set value "header2_value" next end next edit "email_action" set action-type email set email-to "test@fortinet.com" set email-subject "email action for test" set replacement-message enable next end 
```

# 3. Configure the stitch:

```tcl
config system automation-stitch  
edit "aws_no_delay"  
set description "aws action test"  
set trigger "Any Security Rating Notification"  
config actions  
edit 1  
set action "aws_no_delay"  
set required enable  
next  
edit 2  
set action "email_action"  
set delay 60  
set required enable  
next  
end  
next 
```

# Testing automation stitches

In the GUI, go to Security Fabric $>$ Automation, right-click on the automation stitch and select Test Automation Stitch. 

In the CLI, enter diagnose automation test <automation-stitch name>. 

# Default automation stitches

The following default automation stitches are included in FortiOS: 

l Compromised Host Quarantine 

l Firmware upgrade notification 

l FortiAnalyzer Connection Down 

l Network Down 

l HA Failover 

l Incoming Webhook Quarantine 

l License Expired Notification 

l Reboot 

l Security Rating Notification 

To view and edit the automation stitches in the GUI, go to Security Fabric $>$ Automation. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/335296e6819bbcefe3458190c8f5e4f126b7b1b342d44ce2b1e31102b918fdcd.jpg)


# CLI configurations

# Compromised Host Quarantine

```txt
config system automation-action
edit "Access Layer Quarantine"
set description "Quarantine the MAC address on access layer devices (FortiSwitch and FortiAP)." 
```

```txt
config system automation-trigger edit "Compromised Host" set description "An incident of compromise has been detected on a host endpoint." next end 
```

```tcl
config system automation-stitch  
edit "Compromised Host Quarantine"  
set description "Quarantine a compromised host on FortiAPs, FortiSwitches, and FortiClient EMS."  
set status disable  
set trigger "Compromised Host"  
config actions  
edit 1  
set action "Access Layer Quarantine"  
next  
edit 2  
set action "FortiClient Quarantine"  
next  
end  
next 
```

# Firmware upgrade notification

```txt
config system automation-action
edit "Email Notification"
set description "Send a custom email to the specified recipient(s)." 
set action-type email 
set forticare-email enable 
set email-subject "%log.logdesc%" 
set message "%log%" 
next 
```

```txt
config system automation-trigger edit "Auto Firmware upgrade" set description "Automatic firmware upgrade." set trigger-type event-based set event-type event-log set logid 22094 22095 32263 next   
end 
```

```txt
config system automation-stitch  
edit "Firmware upgrade notification"  
set description "Automatic firmware upgrade notification."  
set status enable  
set trigger "Auto Firmware upgrade"  
config actions  
edit 1  
set action "Email Notification"  
set delay 0  
set required disable  
next  
end 
```

```txt
next end 
```


FortiAnalyzer Connection Down


```txt
config system automation-action
edit "Email Notification"
set description "Send a custom email to the specified recipient(s)." 
set action-type email 
set forticare-email enable 
set email-subject "%log.logdesc%" 
set message "%log%" 
next
end 
```

```txt
config system automation-trigger edit "FortiAnalyzer Connection Down" set description"A FortiAnalyzer connection is down." set event-type event-log set logid 22902 next   
end 
```

```tcl
config system automation-stitch
edit "FortiAnalyzer Connection Down"
set description "Send an email notification when the connection to FortiAnalyzer is lost."
set status disable
set trigger "FortiAnalyzer Connection Down"
config actions
edit 1
set action "Email Notification"
next
end
next 
```


Network Down


```txt
config system automation-action
edit "Email Notification"
set description "Send a custom email to the specified recipient(s)." 
set action-type email 
set forticare-email enable 
set email-subject "%log.logdesc%" 
set message "%log%" 
next 
```

```batch
config system automation-trigger edit "Network Down" 
```

```tcl
set description "A network connection is down."  
set event-type event-log  
set logid 20099  
config fields  
edit 1  
    set name "status"  
    set value "DOWN"  
    next  
end  
next 
```

```txt
config system automation-stitch  
edit "Network Down"  
set description "Send an email when a network goes down."  
set status disable  
set trigger "Network Down"  
config actions  
edit 1  
set action "Email Notification"  
next  
end  
next 
```

# HA Failover

```txt
config system automation-action
edit "Email Notification"
set description "Send a custom email to the specified recipient(s)." 
set action-type email 
set forticare-email enable 
set email-subject "%log.logdesc%" 
set message "%log%" 
next 
```

```txt
config system automation-trigger edit "HA Failover" set description"A HA failover has occurred." set event-typeha-failover next   
end 
```

```txt
config system automation-stitch  
edit "HA Failover"  
set description "Send an email when a HA failover is detected."  
set status disable  
set trigger "HA Failover"  
config actions  
edit 1 
```

```txt
set action "Email Notification" next end next end 
```

# Incoming Webhook Quarantine

```txt
config system automation-action edit "Access Layer Quarantine" set description "Quarantine the MAC address on access layer devices (FortiSwitch and FortiAP)." set action-type quarantine next edit "FortiClient Quarantine" set description "Use FortiClient EMS to quarantine the endpoint device." set action-type quarantine-forticlient next end 
```

```txt
config system automation-trigger edit "Incoming Webhook Call" set description "An incoming webhook call is received" set event-type incoming-webhook next end 
```

```txt
config system automation-stitch edit "Incoming Webhook Quarantine" set description "Quarantine a provided MAC address on FortiAPs, FortiSwitches, and FortiClient EMS using an Incoming Webhook." set status disable set trigger "Incoming Webhook Call" config actions edit 1 set action "Access Layer Quarantine" next edit 2 set action "FortiClient Quarantine" next end next end 
```

# License Expired Notification

```txt
config system automation-action
edit "Email Notification"
set description "Send a custom email to the specified recipient(s)." 
set action-type email 
```

```batch
set forticare-email enable  
set email-subject "%log.logdesc%"  
set message "%log%"  
next  
end 
```

```txt
config system automation-trigger  
edit "License Expiry"  
set description "A FortiGate license is near expiration."  
set event-type license-near-expiry  
set license-type any  
next  
end 
```

```batch
config system automation-stitch  
edit "License Expired Notification"  
set description "Send an email notification when a license is near expiration."  
set status disable  
set trigger "License Expiry"  
config actions  
edit 1  
set action "Email Notification"  
next  
end  
next 
```

# Reboot

```txt
config system automation-action
edit "Email Notification"
set description "Send a custom email to the specified recipient(s)." 
set action-type email 
set forticare-email enable 
set email-subject "%log.logdesc%" 
set message "%log%" 
next
end 
```

```txt
config system automation-trigger edit "Reboot" set description"A FortiGate is rebooted." set event-type reboot next end 
```

```txt
config system automation-stitch  
edit "Reboot"  
set description "Send an email when a FortiGate is rebooted."  
set status disable  
set trigger "Reboot"  
config actions 
```

```txt
edit 1 set action "Email Notification" next end next end 
```

# Security Rating Notification

```txt
config system automation-action
edit "Email Notification"
set description "Send a custom email to the specified recipient(s)." 
set action-type email 
set forticare-email enable 
set email-subject "%log.logdesc%" 
set message "%log%" 
next 
```

```txt
config system automation-trigger edit "Any Security Rating Notification" set description "A security rating summary report has been generated." set event-type security-rating-summary set report-type any next end 
```

```tcl
config system automation-stitch
edit "Security Rating Notification"
set description "Send an email notification when a new Security Rating report is available."
set status disable
set trigger "Any Security Rating Notification"
config actions
edit 1
set action "Email Notification"
next
end
next 
```

# Incoming Webhook Quarantine stitch

The Incoming Webhook Quarantine stitch for API calls to the FortiGate accepts multiple parameters (MAC address and FortiClient UUID) from an Incoming Webhook trigger, which enacts either the Access Layer Quarantine action (MAC address) or the FortiClient Quarantine action (FortiClient UUID). This is a default automation stitch included in FortiOS. 

# To trigger the Incoming Webhook Quarantine stitch in the GUI:

# 1. Create a new API user:

a. Go to System $>$ Administrators. 

b. Click Create New $>$ REST API Admin. 

c. Configure the New REST API Admin settings, and copy the API key to the clipboard. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/eccf3290040008078d7d7b639e528119f2a236cb12c59aefc28413706d4fc1b8.jpg)


# 2. Enable the stitch:

a. Go to Security Fabric $>$ Automation. 

b. Under Incoming Webhook, right-click Incoming Webhook Quarantine, and select Select Status > Enable. 

# 3. Get the sample cURL request:

a. Click the Trigger trigger tab. 

b. Under Incoming Webhook, right-click Incoming Webhook Call, and select Edit. 

c. In the API admin key field, enter the API key you recorded previously. The Sample cURL request field updates. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/ec28b770c281942af7b224d48aac725adc571753fa5ebb72f4f52c8db9e9cb66.jpg)


d. Copy the Sample cURL request to the clipboard. 

e. Click OK. 

# 4. Execute the request:

a. Edit the sample cURL request you just copied. 

b. Add parameters to the data field ("mac" and "fctuid"), and then execute the request. 

```batch
root@pc:~# curl -k -X POST -H 'Authorization: Bearer cfgtct1mmx3fQxr4khb994p7swdfmk' --data '{"mac":"0c:0a:00:0c:ce:b0", "fctuid":"0000BB0B0ABD0D00B0D0A0B0E0F0B00B"}'  
https://172.16.116.226/api/v2/monitor/system/automation-stitch/webhook/Incoming%20Webhook%20Quarantine 
```

```txt
{ "http_method":"POST", "status":"success", "http_status":200, "serial":"FGT00E0Q00000000"， "version":"v6.4.0"， "build":1545 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/16319a2531721051ccb52707c52dd57c0ee21e30004dfde59193b84b19d4c3e2.jpg)


Encode spaces in the automation stitch name with %20. For example, Incoming%20Webhook%20Quarantine 

Once the automation stitch is triggered, the MAC address is quarantined by the FortiGate, and an event log is created. The FortiClient UUID is quarantined on the EMS server side. 

# To trigger the Incoming Webhook Quarantine stitch in the CLI:

1. Create a new API user and note the API key: 

```txt
config system api-user 
```

2. Enable the automation stitch: 

```tcl
config system api-user  
edit "api"  
set api-key******************  
set accprofile "api_profile"  
set vdom "root"  
config trusthost  
edit 1  
set ipv4-trusthost 10.6.30.0 200.200.200.0  
next  
end  
next 
```

3. Edit the cURL request to include parameters in the data field ("mac" and "fctuid"), then execute the request: 

```batch
root@pc56:~# curl -k -X POST -H 'Authorization: Bearer cfgtct1mmx0fQxr4khb000p70wdfmk' --data
{' "mac":"0c:0a:00:0c:ce:b0", "fctuid":"3000BB0B0ABD0D00B0D0A0B0E0F0B00B"}'
https://100.10.100.200/api/v2/monitor/system Automation-
stitch/webhook/Incoming%20Webhook%20Quarantine 
```

```javascript
{ "http_method":"POST", 
```

```txt
"status":"success",  
"http_status":200,  
"serial":"FGT00E0Q00000000",  
"version":"v6.4.0",  
"build":1545 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/e2b41265a4e2347d7075b666138be85385056c66a7e7e7d003dabd7a94f277aa.jpg)


Encode spaces in the automation stitch name with %20. For example, Incoming%20Webhook%20Quarantine. 

Once the automation stitch is triggered, the MAC address is quarantined by the FortiGate, and an event log is created. The FortiClient UUID is quarantined on the EMS server side. 

# Sample log

```html
date=2020-02-14 time=15:37:48 logid="0100046600" type="event" subtype="system" level="notice"  
vd="root" eventtime=1581723468644200712 tz=-0800" logdesc="Automation stitch triggered"  
stitch="Incoming Webhook Quarantine" trigger="Incoming Webhook Quarantine"  
stitchaction="Compromised Host Quarantine/quarantine, Compromised Host Quarantine/quarantine-forticlient" from="log" msg="stitch: Incoming Webhook Quarantine is triggered." 
```

# Triggers

There are two types of automation triggers that can be configured in automation stitches: static and dynamic. 

Static automation triggers are included in FortiOS by default. They require only a name, description, and one setting. Static automation triggers can be edited, but they cannot be deleted. 

Dynamic automation triggers require multiple settings to be configured. Dynamic automation triggers can be created by clicking the Create New button on the Trigger tab, or clicking Create within the Create Automation Stitch page. 

The following table outlines the available static triggers. 

<table><tr><td>Trigger</td><td>Description</td></tr><tr><td>Anomaly Logs</td><td>An anomalous event has occurred. See Event log category triggers on page 4187 for an example.</td></tr><tr><td>Any Security Rating Notification</td><td>A summary is available for a recently run Security Rating report. The default report type is Any. Other available options include: 
• Security Posture 
• Fabric Coverage 
• Optimization</td></tr><tr><td>AV &amp; IPS DB Update</td><td>The antivirus and IPS database is updating.</td></tr><tr><td>Compromised Host</td><td>An indicator of compromise (IoC) is detected on a host endpoint. Additional actions are available only for Compromised Host triggers:</td></tr><tr><td></td><td>• Access Layer Quarantine
• FortiClient Quarantine
• VMware NSX Security Tag
• IP Ban</td></tr><tr><td>Configuration Change</td><td>A FortiGate configuration change has occurred.</td></tr><tr><td>Conserve Mode</td><td>A FortiGate entered conserve mode due to low memory. See Execute a CLI script based on memory and CPU thresholds on page 4237 for an example.</td></tr><tr><td>FortiGate Cloud-Based IOC</td><td>IOC detection from the FortiGate Cloud IOC service.
This option requires an IOC license, a web filter license, and FortiCloud logging must be enabled.</td></tr><tr><td>HA Failover</td><td>An HA failover is occurring.</td></tr><tr><td>High CPU</td><td>A FortiGate has high CPU usage. See Execute a CLI script based on memory and CPU thresholds on page 4237 for an example.</td></tr><tr><td>IPS Logs</td><td>An IPS event has occurred.</td></tr><tr><td>License Expiry</td><td>A FortiGuard license is expiring. The default license type is Any. Other available options include:
The license type must be selected. Options include:
• FortiCare Support
• FortiGuard Web Filter
• FortiGuard AntiSpam
• FortiGuard AntiVirus
• FortiGuard IPS
• FortiGuard Management Service
• FortiGate Cloud</td></tr><tr><td>Local Certificate Expiry</td><td>A local certificate is about to expire. See Certificate expiration trigger on page 4191 for an example.</td></tr><tr><td>Reboot</td><td>A FortiGate is rebooting.</td></tr><tr><td>SSH Logs</td><td>An SSH event has occurred.</td></tr><tr><td>Traffic Violation</td><td>A traffic policy has been violated.</td></tr><tr><td>Virus Logs</td><td>A virus event has occurred.</td></tr><tr><td>Web Filter Violation</td><td>A web filter policy has been violated.</td></tr></table>

The following table outlines the available dynamic triggers. 

<table><tr><td>Category</td><td>Trigger</td><td>Description</td></tr><tr><td colspan="3">Security Fabric</td></tr><tr><td></td><td>Fabric Connector Event</td><td>An event has occurred on a specific Fabric connector. See Fabric connector event trigger on page 4179 for details.</td></tr><tr><td></td><td>FortiAnalyzer Event Handler</td><td>The specified FortiAnalyzer event handler has occurred. See FortiAnalyzer event handler trigger on page 4174 for details.</td></tr><tr><td></td><td>FortiGate Cloud Event Handler</td><td>The specified FortiGate Cloud event handler has occurred. This option requires a FortiGate Cloud log retention license.</td></tr><tr><td colspan="3">Miscellaneous</td></tr><tr><td></td><td>FortiOS Event Log</td><td>The specified FortiOS log has occurred. Multiple event log IDs can be selected, and log field filters can be applied. See FortiOS event log trigger on page 4184 for an example.</td></tr><tr><td></td><td>Incoming Webhook</td><td>An incoming webhook is triggered.</td></tr><tr><td></td><td>Schedule</td><td>A scheduled monthly, weekly, daily, hourly, or one-time trigger. Set to occur on a specific minute of an specific hour on a specific day. When using the one-time trigger, set to occur on specific date and time in the future. See Schedule trigger on page 4193 for an example.</td></tr></table>

# FortiAnalyzer event handler trigger

You can trigger automation stitches based on FortiAnalyzer event handlers. This allows you to define rules based on complex correlations across devices, log types, frequencies, and other criteria. 

To set up a FortiAnalyzer event handler trigger: 

1. Configure a FortiGate event handler on the FortiAnalyzer 

2. Configure FortiAnalyzer logging on the FortiGate on page 4176 

3. Configure an automation stitch that is triggered by a FortiAnalyzer event handler on page 4176 

# Configure a FortiGate event handler on the FortiAnalyzer

On the FortiAnalyzer, configure an event handler for the automation stitch. In this example, the event handler is triggered by two or more invalid log in attempts to the FortiGate in less than one minute. See Creating a custom event handler in the FortiAnalyzer Administration Guide for more information. 

# To configure an event handler on the FortiAnalyzer:

1. Go to Incidents & Events $>$ Event Handlers and click Create New. 

2. Set Name to log-handler. 

3. Set Event Handler Type to Basic. 

4. Enable Automation Stitch. 

5. Click Add New Rule and configure a rule with two conditions: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/1f185917154f368bfba8ebc52ddc1d9b6a23c7c93f3fa391a880a6be7832256b.jpg)


<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>login</td></tr><tr><td>Event Severity</td><td>Medium</td></tr><tr><td>Log Device Type</td><td>FortiGate</td></tr><tr><td>Log Type</td><td>Event Log (event)</td></tr><tr><td>Log Subtype</td><td>System (system)</td></tr><tr><td>Log Field</td><td>Log ID (logid)</td></tr><tr><td>Log Filters</td><td>All Filters</td></tr><tr><td>Log Field</td><td>Level (pri)</td></tr><tr><td>Match Criteria</td><td>Equal To</td></tr><tr><td>Value</td><td>Alert</td></tr><tr><td>Log Field</td><td>Action (action)</td></tr><tr><td>Match Criteria</td><td>Equal To</td></tr><tr><td>Value</td><td>login</td></tr><tr><td>Trigger an event when</td><td>A group contains 2 or more log occurrences
All logs were generated within a duration of 1m</td></tr><tr><td>Tags</td><td>(Optional) InvalidLogin</td></tr></table>

6. Configure the other settings as needed then click OK. 

7. Click OK. 

# Configure FortiAnalyzer logging on the FortiGate

See Configuring FortiAnalyzer on page 3984 for more information. 

# To configure FortiAnalyzer logging:

1. On the FortiGate, go to Security Fabric $>$ Fabric Connectors, double-click the Logging & Analytics card, and go to the FortiAnalyzer tab. 

2. Check that the Status is Enabled. 

3. Set Server to the IP address of the FortiAnalyzer. 

4. Set Upload option as needed. 

5. Click OK and accept the FortiAnalyzer certificate. 

6. On the FortiAnalyzer, authorize the FortiGate. See Unauthorized devices in the FortiAnalyzer Administration Guide 

# Configure an automation stitch that is triggered by a FortiAnalyzer event handler

When a FortiAnalyzer event handler is triggered, it sends a notification to the FortiGate automation framework, which generates a log and triggers the automation stitch. 

# To configure an automation stitch that is triggered by a FortiAnalyzer event handler in the GUI:

1. Go to Security Fabric $>$ Automation and click Create New. 

2. Enter the stitch name, auto-faz-1. 

3. Configure the trigger: 

a. Click Add Trigger. 

b. Click Create and select FortiAnalyzer Event Handler. 

c. Enter the following: 

<table><tr><td>Name</td><td>auto-faz-1</td></tr><tr><td>Event handler name</td><td>log-handler</td></tr><tr><td>Event severity</td><td>Medium</td></tr></table>

# Event tag

Optional. Enter only if you have specified a custom tag for the event handler. 

In this case, set to InvalidLogin. 

d. Click OK. 

e. Select the trigger in the list and click Apply. 

4. Configure the Email notification action: 

a. Click Add Action. 

b. Click Create and select Email. 

c. Enter the following: 

<table><tr><td>Name</td><td>auto-faz-1_email</td></tr><tr><td>To</td><td>Enter an email address</td></tr><tr><td>Subject</td><td>CSF stitch alert</td></tr><tr><td>Body</td><td>User login FortiGate failed attempts %log%%</td></tr></table>

d. Click OK. 

e. Select the action in the list and click Apply. 

5. Click OK. 

# To configure an automation stitch that is triggered by a FortiAnalyzer event handler in the CLI:

1. Create an automation trigger: 

```txt
config system automation-trigger edit "auto-faz-1" set event-type faz-event set faz-event-name "log-handler" set faz-event-severity "medium" set faz-event-tags "InvalidLogin" next end 
```

2. Create an automation action: 

```txt
config system automation-action
edit "auto-faz-1_email"
set action-type email
set email-to "smith@ztnademo.com"
set email-subject "CSF stitch alert"
set message "User login FortiGate failed attempts %log%"
next
end 
```

3. Create the automation stitch: 

```txt
config system automation-stitch edit "auto-faz-1" set trigger "auto-faz-1" 
```

```txt
config actions edit 1 set action "auto-faz-1_email" set required enable next end next end 
```

# View the trigger event log

# To view the trigger event log:

1. Attempt to log in to the FortiGate with the wrong password twice in a row. 

2. Check that two system logs with severity Alert are generated on the FortiGate: 

```txt
execute log filter field subtype system # execute log filter category event # execute log display ... 11: date=2025-06-06 time=11:59:14 eventtime=1749236354989858133 tz=-0700" logid="0100032002" type="event" subtype="system" level="alert" vd="root" logdesc="Admin login failed" sn="0" user="admin" ui="https(172.16.7.254)" method="https" srcip=172.16.7.254 dstip=172.16.7.1 action="login" status="failed" reason="passwd_INVALID" msg="Administrator admin login failed from https(172.16.7.254) because of invalid password" 12: date=2025-06-06 time=11:59:12 eventtime=1749236352450280347 tz=-0700" logid="0100032002" type="event" subtype="system" level="alert" vd="root" logdesc="Admin login failed" sn="0" user="admin" ui="https(172.16.7.254)" method="https" srcip=172.16.7.254 dstip=172.16.7 .1 action="login" status="failed" reason="passwd_INVALID" msg="Administrator admin login failed from https(172.16.7.254) because of invalid password" 
```

3. This triggers an event on the FortiAnalyzer that sends a notification to the FortiGate automation framework: 

```txt
# diagnose debug application autod -1
# diagnose debug enable
__handle_req_body()-109: subscriber update: name subscriber-node msg_type 0 msg_len 309:
{"format":0,"category_filter":2,"free_style":[["category":"event","filter":"(logid 0100022040
0100065304 0100022041 0100065305 0100022042 0100065306 0100022043 0100022044 0100022045
0100022901 0100022902 0100022903 0100022808 0100022809 0100053400 0100053401 0100026004
0100065311),"filter_type":"include"}}
pid:2086-_handle msg()-414: Subscriber:4 received package. pubid:0 pkgid:97 pkg_index:0
pid:2086-_handle pkg_logs()-356: Subscriber:4 processing package size:1512 logs:1 pickup:1
pid:2086-_subscr_close.cur pkg()-140: close package size:1512 logs:1
__action_email_hdl()-190: email action (auto-faz-1_email) is called.
from:
to:tsmith@ztnademo.com;
subject:CSF stitch alert 
```

An alert email is sent out and an automation stitch log is generated. The email sent by the action will look similar to the following: 

CSF stitch alert 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/5405695fefbaf4f46850601a30ebb2f8445444c8b214337244d6e76130fda03f.jpg)


DoNotReply@fortinet-notifications.com 

To O tsmith@ztnademo.com; 

<table><tr><td>Commit</td><td>← Reply</td><td>→ Reply All</td><td>→ Forward</td><td>···</td></tr></table>

Fri 6/6/2025 12:00 PM 

ALERT:This message originatedoutsideoftheFortinetnetwork.BECAUTlOUs before clickinganylinkoropeninganattachment. 

UserlgiFratecfullyte6:6evei9t-"gid" type="eent"subtype="system"level="notice"d"rot"logdesc="IntealMessge"acflag="no"alertid"256" logcount="2"alertime="1749236373"devid="FGVM02TM25007749"devname="FortiGate-VM64-KVM"groupby1="0100320" groupby="oub"adfl"serity"m"sject"gido"tag"triggeameladler"ot epid=3"euid="3"epip=172.16.7.254"srcip=172.16.7.54dstip=172.16.7.1epname172.16.7.254"euname="NVA"extrafo{} ephostname=" epmac=" eposname=" eposversion=" 

4. To view the log in the GUI, go to Log & Report $>$ System Events, select General System Events, and from the log location dropdown select FortiAnalyzer. 

5. To view the trigger event log in the CLI: 

# execute log display 

9: date=2025-06-06 time=11:59:37 eventtime=1749236376747950301 tz="-0700" logid="0100046600" type $=$ "event" subtype $^ { \ast = }$ "system" level $\mathbf { \Psi } _ { \cdot } =$ "notice" vd $=$ "root" logdesc $=$ "Automation stitch triggered" stitch="auto-faz-1" trigger="auto-faz-1" stitchaction="auto-faz-1_email" from $=$ "log" msg="stitch:auto-faz-1 is triggered. 

# Fabric connector event trigger

With the Fabric Connector Event trigger, any supported Fabric connector is able to trigger an automation stitch on the FortiGate based on a specific event defined on the Fabric connector. Currently, only FortiDeceptor 4.1 and later supports this trigger for the Insider Threat, Notify Ban, and Notify Unban events. 

In the following example, an authorized FortiDeceptor in the Security Fabric deploys a decoy called ubuntu16 configured with SSH, SAMBA, HTTP, and HTTPS services. 

This example assumes the Security Fabric is already configured. Refer to Configuring the root FortiGate and downstream FortiGates and FortiDeceptor for detailed configuration steps. On the root FortiGate, the Allow downstream device REST API access option must be enabled (set downstream-access enable). The minimum permission required for the selected Administrator profile is Read/Write for User & Device (set authgrp read-write). 

Three stitches are configured, one for each FortiDeceptor trigger type: 

<table><tr><td>Stitch name</td><td>Fabric connector event trigger</td><td>Actions</td></tr><tr><td>fortideceptor-threat</td><td>Insider threat</td><td>Email and IP ban</td></tr><tr><td>fortideceptor_ban</td><td>Notify ban</td><td>Email and IP ban</td></tr><tr><td>fortideceptor_unban</td><td>Notify unban</td><td>Email and CLI script</td></tr></table>

# To configure stitches with the Fabric connector event trigger in the GUI:

1. Configure the triggers: 

a. Go to Security Fabric $>$ Automation, select the Trigger tab, and click Create New. 

b. In the Security Fabric section, click Fabric Connector Event and enter the following: 

<table><tr><td>Name</td><td>fdc_Insider_Treat</td></tr><tr><td>Description</td><td>Insider_Treat</td></tr><tr><td>Connector</td><td>Select the FortiDeceptor connector</td></tr><tr><td>Event Name</td><td>Insider Threat</td></tr></table>

c. Click OK. 

d. Repeat these steps to create two more triggers with the following settings: 

<table><tr><td>Name</td><td>fdc_Notify_Ban</td></tr><tr><td>Description</td><td>Notify_Ban</td></tr><tr><td>Connector</td><td>Select the FortiDeceptor connector</td></tr><tr><td>Event Name</td><td>Notify Ban</td></tr><tr><td>Name</td><td>fdc_Notify_Unban</td></tr><tr><td>Description</td><td>Notify_Unban</td></tr><tr><td>Connector</td><td>Select the FortiDeceptor connector</td></tr><tr><td>Event Name</td><td>Notify Unban</td></tr></table>

2. Configure the actions (the default IP Ban action will be added later to the stitch): 

a. Go to Security Fabric $>$ Automation, select the Action tab, and click Create New. 

b. In the Notifications section, click Email and enter the following: 

<table><tr><td>Name</td><td>email_log</td></tr><tr><td>To</td><td>Enter an email address</td></tr><tr><td>Subject</td><td>CSF stitch alert</td></tr></table>

c. Click OK. 

d. Repeat these steps to create a CLI Script (in the General section) action with the following settings: 

<table><tr><td>Name</td><td>fdc_unban</td></tr><tr><td>Script</td><td>diagnose user banned-ip delete src4 %%log.srcip%%</td></tr><tr><td>Administrator profile</td><td>super_admin</td></tr></table>

3. Configure the fortideceptor_threat stitch: 

a. Go to Security Fabric $>$ Automation, select the Stitch tab, and click Create New. 

b. Enter the name, fortideceptor_threat. 

c. Click Add Trigger. Select fdc_Insider_Threat and click Apply. 

d. Click Add Action. Select email_log and click Apply. 

e. Click Add Action. Select IP Ban and click Apply. 

f. Click the Add delay located between both actions. Enter 5 and click OK. 

g. Click OK. 

4. Configure the fortideceptor_ban stitch: 

a. Go to Security Fabric $>$ Automation, select the Stitch tab, and click Create New. 

b. Enter the name, fortideceptor_ban. 

c. Click Add Trigger. Select fdc_Notify_Ban and click Apply. 

d. Click Add Action. Select email_log and click Apply. 

e. Click Add Action. Select IP Ban and click Apply. 

f. Click the Add delay located between both actions. Enter 5 and click OK. 

g. Click OK. 

5. Configure the fortideceptor_unban stitch: 

a. Go to Security Fabric $>$ Automation, select the Stitch tab, and click Create New. 

b. Enter the name, fortideceptor_unban. 

c. Click Add Trigger. Select fdc_Notify_Unban and click Apply. 

d. Click Add Action. Select email_log and click Apply. 

e. Click Add Action. Select fdc_unban and click Apply. 

f. Click the Add delay located between both actions. Enter 5 and click OK. 

g. Click OK. 

# To configure stitches with the Fabric connector event trigger in the CLI:

1. Configure the triggers: 

```txt
config system automation-trigger  
edit "fdc_Insider,Threat"  
set description "Insider,Threat"  
set event-type fabric-event  
set serial "FDC-VMTM210000**"  
set fabric-event-name "insider_threat"  
next  
edit "fdc_Notify_Ban"  
set description "Notify_Ban"  
set event-type fabric-event  
set serial "FDC-VMTM210000**"  
set fabric-event-name "notify_ban"  
next  
edit "fdc_Notify_Ubana"  
set description "Notify_Ubana"  
set event-type fabric-event  
set serial "FDC-VMTM210000**"  
set fabric-event-name "notify_unban"  
next  
end 
```

2. Configure the actions: 

```txt
config system automation-action edit "IP Ban" set action-type ban-ip next edit "fdc_unban" set action-type cli-script 
```

```batch
set script "diagnose user banned-ip delete src4 %%log.srcip%%"  
set output-size 10  
set timeout 0  
set accprofile "super_admin"  
next  
edit "email_log"  
set action-type email  
set email-to "******@fortinet.com"  
set email-subject "CSF stitch alert"  
next  
end 
```


3. Configure the stitches:


```tcl
config system automation-stitch  
edit "fortidecceptor-threat"  
set trigger "fdc_Insider_Threat"  
config actions  
edit 1  
    set action "email_log"  
    set required enable  
next  
edit 2  
    set action "IP Ban"  
    set delay 5  
    set required enable  
next  
end  
next  
edit "fortidecceptor_ban"  
set trigger "fdc_Notify_Ban"  
config actions  
edit 1  
    set action "email_log"  
    set required enable  
next  
edit 2  
    set action "IP Ban"  
    set delay 5  
    set required enable  
next  
end  
next  
edit "fortidecceptor_unban"  
set trigger "fdc_Notify_Ubana"  
config actions  
edit 1  
    set action "email_log"  
    set required enable  
next  
edit 2  
    set action "fdc_unban" 
```

```txt
set delay 5 set required enable next end next end 
```

# Verification

A device with IP 172.16.200.33 uses SSH to access the decoy (ubuntu16) deployed in the FortiDeceptor. The FortiDeceptor will detect the attacker IP 172.16.200.33, automatically quarantine it, and send the insider threat notification to the FortiGate. This notification will trigger the fortideceptor_threat stitch due to the insider threat event trigger, so an email alert is sent and the attacker IP (172.16.200.33) is banned. 

In FortiDeceptor, if the attacker IP (172.16.200.33) is manually blocked or unblocked, the FortiDeceptor will send out the internal block or unblock notification to FortiGate (see Quarantine Status for more details). This notification will trigger the fortideceptor_ban or fortideceptor_unban stitch due the notify ban or unban event trigger. An email alert is sent, and based on the event, the IP is banned or the CLI script runs to unban the IP. 

# To view the quarantine details in FortiDeceptor:

# 1. Go to Fabric $>$ Quarantine Status.

a. Automatic quarantine: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/a1efce706326c1ecf5a3d2dff6e9c09a171dca4262ee47be79ac37397442b2b4.jpg)


b. Manual block or unblock: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/50749791002ffe93c51630bdd460668d5c936a69e40c2596a6ddac1c300ed3d2.jpg)


# To confirm that the stitch was triggered in the FortiOS GUI:

# 1. Go to Security Fabric $>$ Automation and select the Stitch tab.

a. Triggered insider threat: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/ccb46155ba22ce0b5b52b53c94267ade7ccbbb57830ed84fa9eac75fb3af063c.jpg)


# b. Triggered notify ban or unban:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/d4dcd9153886aba4a0bd79765b87ccbfa16b950d1dc35d76e8124ab25b423d91.jpg)


# To view the quarantined IP details in the FortiOS CLI:

```txt
# diagnose user banned-ip list
src-ip-addr created expires cause
172.16.200.33 Wed Jan 5 15:57:41 2022 indefinite Administrative 
```

If the IP is unbanned by the stitch, the list will be empty: 

```txt
# diagnose user banned-ip list
src-ip-addr created expires cause 
```

# FortiOS event log trigger

You can configure a FortiOS event log trigger for when a specific event log ID occurs. You can select multiple event log IDs, and apply log field filters. FortiOS event log triggers can be configured from the Security Fabric $>$ Automation $>$ Trigger page, or by using the shortcut on the Log & Report $>$ System Events > Logs page. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/fd5251b5ea9b8081f41184a1491e6c32710b968a5cfc049988fd02e315294f21.jpg)


A maximum of 16 log IDs can be set as triggers for the event log. 

# To configure a FortiOS event log trigger in the GUI:

1. Go to Security Fabric $>$ Automation, select the Trigger tab, and click Create New. 

2. In the Miscellaneous section, click FortiOS Event Log. 

3. Enter a name and description. 

4. In the Event field, click the $^ +$ to select multiple event log IDs. The Event options correspond to the Message Meaning listed in the FortiOS Log Message Reference. Hover over an entry to view the tooltip that includes the event ID and log name. In this example, the Admin login successful event in the GUI corresponds to log ID 32001, which is LOG_ID_ADMIN_LOGIN_ SUCC. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/36df1fb0e3fefd2a5750f0e519dda44f1a10aeb79b70d7318ed82b3d33812a68.jpg)


5. In the Field filter(s) field, click the $^ +$ to add multiple field filters. The configured filters must match in order for the stitch to be triggered. 

a. To view the list of available fields for a log, refer to the FortiOS Log Message Reference by appending the log ID to the document URL (https://docs.fortinet.com/document/fortigate/7.6.6/fortios-log-message-reference/<log_ID>). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/ac2987a8879f6f88519cacd04de23ba332f9b1f1222cd8936c1d14dc022a88f6.jpg)


6. Click OK. 

To configure a FortiOS event log trigger in the CLI: 

```txt
config system automation-trigger  
edit "event_login.logout"  
set description "trigger for login logout event"  
set event-type event-log  
set logid 32001 32003  
config fields  
edit 1  
set name "user"  
set value "csv"  
next  
edit 2  
set name "srcip" 
```

```txt
set value "10.6.30.254" next end next end 
```

# System Events page shortcut

A FortiOS Event Log trigger can be created using the shortcut on the System Events $>$ Logs page. In this example, a trigger is created for a FortiGate update succeeded event log. 

# To configure a FortiOS Event Log trigger from the System Events page:

1. Go to Log & Report $>$ System Events and select the Logs tab. 

2. Select a log for a successful FortiGate update, then right-click and select Create Automation Trigger. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/eba61e2f6063589f5ac8f823557fe0420a03e2b9a7258cdc8d082acdca45dc1f.jpg)


The Create New Automation Trigger pane opens to configure the FortiOS Event Log settings. 

3. Enter a name (such as trigger-update). The Event field is already populated with FortiGate update succeeded. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/21d07d0a2b2cde2720b71c7e9de0a682e8719f5275f1b5e30d807a65d13970ff.jpg)


4. Optionally in the Field filter(s) field, click the $^ +$ to add multiple field filters. The configured filters must match in order for the stitch to be triggered. 

5. Click OK. The trigger is now listed on the Security Fabric $>$ Automation $>$ Trigger page. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/8cdbb029451285e71f74f11f00dea88a3d9351715047606a0a3ad57e6e0a279f.jpg)


# Event log category triggers

There are six default automation triggers based on event log categories: 

l Anomaly logs 

l IPS logs 

l SSH logs 

l Traffic violations 

l Virus logs 

l Web filter violations 

When multi-VDOM mode is enabled, individual VDOMs can be specified so that the trigger is only applied to those VDOMs. 

```txt
config system automation-trigger edit "Anomaly Logs" 
```

```txt
set trigger-type event-based set event-type anomaly-logs set vdom <name>   
next edit "IPS Logs" set trigger-type event-based set event-type ips-logs set vdom <name>   
next edit "SSH Logs" set trigger-type event-based set event-type ssh-logs set vdom <name>   
next edit "Traffic Violation" set trigger-type event-based set event-type traffic-violation set vdom <name>   
next edit "Virus Logs" set trigger-type event-based set event-type virus-logs set vdom <name>   
next edit "Webfilter Violation" set trigger-type event-based set event-type webfilter-violation set vdom <name>   
next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/543ac618ef0220d0359271c8ff60b241df4abb95bb7d18ab997a5cbea48dc69f.jpg)


A maximum of 16 log IDs can be set as triggers for the event log. 

# Example

In this example, an automation stitch is created that uses the anomaly logs trigger and an email notification action. The trigger specifies which VDOMs should be used. There is a three-second delay between the trigger and action. 

# To configure an automation stitch with the anomaly logs trigger in the GUI:

1. Configure the trigger: 

a. Go to Security Fabric $>$ Automation, select the Trigger tab. 

b. Edit the Anomaly Logs trigger. 

c. Add the required VDOMs (root, vdom-nat, vdom-tp). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/8cae7696d30df2a6c13766f0b230ced85db8259314ef5a4e935a21bc0b7b7330.jpg)


d. Click OK. 

2. Configure the action: 

a. Go to Security Fabric $>$ Automation, select the Action tab, and click Create New. 

b. In the Notifications section, click Email and enter the following: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/222492413675a6e3525f85f97ad9851a2d6338a8ec73e40479e7f73849b5cbdd.jpg)


c. Click OK. 

3. Configure the stitch: 

a. Go to Security Fabric $>$ Automation, select the Stitch tab, and click Create New. 

b. Enter the name, anomaly-logs-stitch. 

c. Click Add Trigger. Select Anomaly Logs and click Apply. 

d. Click Add Action. Select email_default_rep_message and click Apply. 

e. Click Add delay (between the trigger and action). Enter 3 and click OK. 

f. Click OK. 

# To configure an automation stitch with the anomaly logs trigger in the CLI:

1. Configure the trigger: 

```txt
config system automation-trigger edit "Anomaly Logs" set event-type anomaly-logs set vdom "root" "vdom-nat" "vdom-tp" next end 
```

2. Configure the action: 

```batch
config system automation-action edit "email_default_rep_message" 
```

```batch
set action-type email set email-to "admin@fortinet.com" set email-subject "CSF stitch alert" set replacement-message enable next end 
```

3. Configure the stitch: 

```tcl
config system automation-stitch  
edit "anomaly-logs-stitch"  
set description "anomaly-logs"  
set trigger "Anomaly Logs"  
config actions  
edit 1  
set action "email_default_rep_message"  
set delay 3  
set required enable  
next  
end  
next 
```

# Verification

Once the anomaly log is generated, the automation stitch is triggered end the email notification is sent. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/633927b8d922950486015b7b2c6e1082174d5eac9596df1592a142135af96ac2.jpg)


CSF stitch alert 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/f93a92283deb8593282185709c2521efbf5f891cee7203e057094bed49576d70.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/bd560c3048e548e2c8c259f027dda8e0cff58a960d6daa4e597bd7230f9c4532.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/1c022fe5563cf68eda4fda55f8f858998359b1d2002bbbe3ad22ebcdb0aae9c8.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/990249d49029fb02fdb0291ea8dc869b5655cb4e4f1a84e5ea2350837c96e839.jpg)


# Security Fabric Automation

FGVMSLTM21000000: anomaly-logs-stitch 

```html
date=2022-03-10 time=17:01:05 devis="FGVMSLTM21000000" devname="FGT-98-vdom" eventtime=1646960465580547357 tz=-0800" logit="0720018432" type="utm" subtype="anomaly" eventtype="anomaly" level="alert" vd="vdom-nat" severity="critical" srcip=168.10.199.186 srccountry="United States" dstip=224.141.85.77 dstcountry="Reserved" srcintf="port10" srcintfrole="lan" dstintf="port2" dstintfrole="undefined" sessionid=0 action="clear_session" proto=6 service="tcp/20480" vrf=32 count=1123 attack="tcp_syn_flood" srcport=2560 dstport=20480 attackid=100663396 policyid=0 ref="http://www.fortinet.com/ids/VID100663396" msg="anomaly: tcp_syn_flood" crscore=50 cfrac=4096 crlevel="critical" group22 
```

# To confirm that the stitch was triggered in the GUI:

1. Go to Security Fabric $>$ Automation and select the Stitch tab. 

2. Verify the Last Triggered column. 


To confirm that the stitch was triggered in the CLI:


# diagnose test application autod 2   
...   
stitch: anomaly-logs-stitch destinations: all trigger: Anomaly Logs type:anomaly logs field ids: (id:6)vd $\equiv$ root,vdom-nat,vdom,tp local hit: 1 relayed to: 0 relayed from: 0 actions: email_defaultloon message type:email interval:0 delay:3 required:yes subject: CSF stitch alert body: $\% \% \log \% \%$ sender: mailto:admin@fortinet.com; 

# Certificate expiration trigger

The local certificate expiry trigger (local-certificate-near-expiry) can be used in an automation stitch if a user-supplied local certificate used for Agentless VPN, deep inspection, or other purpose is about to expire. This trigger relies on a VPN certificate setting in the CLI configuration setting for the certificate log expiring warning threshold: 

```txt
config vpn certificate setting set cert-expire-warning <integer> end cert-expire-warning Set the certificate log expiring warning threshold, in days (0 - 100, default = 14). 
```

# Example

In this example, the default local certificate expiry trigger is used with an email notification action to remind an administrator to re-sign or load a new local certificate to avoid any service interruptions. The local certificate, fw-cert-30-days, will expire in 30 days. The certificate log expiring warning threshold is set to 31 days. 


To configure the certificate log expiring warning threshold:


```txt
config vpn certificate setting set cert-expire-warning 31 end 
```

# To configure an automation stitch with the local certificate expiry trigger in the GUI:

# 1. Configure the action:

a. Go to Security Fabric $>$ Automation, select the Action tab, and click Create New. 

b. In the Notifications section, click Email, and enter the following: 

<table><tr><td>Name</td><td>email_no_rec_message</td></tr><tr><td>To</td><td>Enter an email address.</td></tr><tr><td>Subject</td><td>CSF stitch alert</td></tr></table>

c. Click OK. 

# 2. Configure the stitch:

a. Go to Security Fabric $>$ Automation, select the Stitch tab, and click Create New. 

b. Enter the name, cert-expiry. 

c. Click Add Trigger. Select Local Certificate Expiry and click Apply. 

d. Click Add Action. Select email_no_rep_message and click Apply. 

e. Click OK. 

# To configure an automation stitch with the local certificate expiry trigger in the CLI:

# 1. Configure the trigger:

```txt
config system automation-trigger edit "Local Certificate Expiry" set description"A local certificate is near expiration." set event-type local-cert-near-expiry next end 
```

# 2. Configure the action:

```txt
config system automation-action  
edit "email_no_rep_message"  
set action-type email  
set email-to "********@fortinet.com"  
set email-subject "CSF stitch alert"  
next  
end 
```

# 3. Configure the stitch:

```txt
config system automation-stitch  
edit "cert-expiry"  
set trigger "Local Certificate Expiry"  
config actions  
edit 1  
set action "email_no_rec_message"  
set required enable  
next  
end 
```

next end 

# Verification

Once the event log is generated for the local certificate expiry, the automation stitch is triggered end the email notification is sent. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/7c0bed07acbce82f5beb53f320af298d7ce8fadf5d31072b7b24f5f906f8fae1.jpg)


CSF stitch alert 

expire in 29 days." 

# To confirm that the stitch was triggered in the GUI:

1. Go to Security Fabric $>$ Automation and select the Stitch tab. 

2. Verify the Last Triggered column. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/52dbe83f6acd6d36e518803ef726c85f61113e9466ec6cf77271dc1a017e5f38.jpg)


# To confirm that the stitch was triggered in the CLI:

```txt
# diagnose test application autod 3   
alert mail log count: 0   
stitch: cert-expiry local hit: 1 relayed to: 0 relayed from: 0 last trigger:Thu Jun 23 09:32:21 2022 last relay: actions: email_no_message: done: 1 relayed to: 0 relayed from: 0 last trigger:Thu Jun 23 09:32:21 2022 last relay:   
logid to stitch mapping: id:22207 local hit: 1 relayed hits: 0 cert-expiry 
```

# Schedule trigger

The schedule automation trigger can be used for monthly, weekly, daily, hourly, or one-time triggers, including a one-time configuration backup to a disk, a reboot, or a shutdown. 

```typescript
config system automation-trigger edit <name> set trigger-type scheduled set trigger-frequency {hourly | daily | weekly | monthly | once} set trigger-hour <integer> set trigger-minute <integer> set trigger-weekday {sunday | monday | tuesday | wednesday | thursday | friday | saturday} set trigger-day <integer> set trigger-datetime <YYYY-MM-DD HH:MM:SS> next end 
```

```txt
trigger-frequency {hourly | daily | weekly | monthly | once} Set the scheduled trigger frequency (default = daily).
```
Trigger-hour <integer> Set the hour of the day on which to trigger (0 - 23, default = 1), available for daily, weekly, and monthly schedule.
```
Trigger-minute <integer> Set the minute of the hour on which to trigger (0 - 59, default = 0), available for hourly, daily, weekly, and monthly schedule.
```
Trigger-weekday {Sunday | monday | tuesday | wednesday | thursday | friday | satrudary} Set the day of the week to trigger, available for weekly schedule.
```
Trigger-day <integer> Set the day within a month to trigger, available for monthly schedule.
```
Trigger-datetime <YYYY-MM-DD HH:MM:SS> Set the trigger time in YYYY-MM-DD HH:MM:SS format for one-time triggers. 
```

# Example

In this example, an automation stitch is created to trigger a one-time configuration backup to a disk. The backup will occur August 5, 2022 at 4:00 AM. 

# To schedule a one-time automation stitch in the GUI:

# 1. Configure the trigger:

a. Go to Security Fabric $>$ Automation, select the Trigger tab, and click Create New. 

b. In the Miscellaneous section, click Schedule. 

c. Enter a name (schedule-once) in the Name field. 

d. In the Frequency dropdown list, select Once. 

e. Select when the trigger will occur in the Date/Time fields. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/d466a72af0a3e0ab8e560140f23add5b5e6e7f73e0ed39a80992eb45944e6389.jpg)


f. Click OK. 

2. Configure the stitch: 

a. Go to Security Fabric $>$ Automation, select the Stitch tab, and click Create New. 

b. Enter the name, backup-once. 

c. Click Add Trigger. Select schedule-once and click Apply. 

d. Click Add Action. Select Backup Config Disk and click Apply. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/c53637b18278a32ee7278c8e70276e2301499150ee76edd0db085f5c2b1da02b.jpg)


e. Click OK. The backup configuration will occur once at the date and time you set. 

# To schedule a one-time automation stitch in the CLI:

1. Configure the trigger: 

```txt
config system automation-trigger edit "schedule-once" set trigger-type scheduled set trigger-frequency once set trigger-datetime 2022-08-05 04:00:00 next end 
```

2. Configure the action: 

```txt
config system automation-action edit "Backup Config Disk" 
```

```txt
set description "Backup the configuration on disk." set action-type system-actions set system-action backup-config next end 
```

3. Configure the stitch: 

```tcl
config system automation-stitch  
edit "backup-once"  
set trigger "schedule-once"  
config actions  
edit 1  
set action "Backup Config Disk"  
set required enable  
next  
end  
next 
```

4. To view automation stitch information: 

```txt
diagnose test application autod 3   
stitch: backup-once (scheduled) local hit: 0 relayed to: 0 relayed from: 0 last trigger: last relay: next scheduled trigger:Fri Aug 5 05:00:00 2022 actions: Backup Config Dis: done: 0 relayed to: 0 relayed from: 0 last trigger: last relay:   
logic to stitch mapping:   
id:0 (scheduled stitches) local hit: 0 relayed hits: 0 backup-once 
```

# Actions

There are two types of automation actions that can be configured in automation stitches: static and dynamic. 

Static automation actions are included in FortiOS by default. They require only a name, description, and one setting. Static automation actions can be edited, but they cannot be deleted. 

Dynamic automation actions require multiple settings to be configured. Dynamic automation actions can be created by clicking the Create New button on the Action tab, or clicking Create within the Create Automation Stitch page. 

Multiple actions can be added to an automation stitch. Actions can be reorganized in the Edit Automation Stitch page by dragging and dropping the actions in the diagram. 

The following table outlines the available static actions. 

<table><tr><td>Action</td><td>Description</td></tr><tr><td>Access Layer Quarantine</td><td>This option is only available for Compromised Host triggers.
Quarantine the MAC address on access layer devices (FortiSwitch and FortiAP).</td></tr><tr><td>FortiClient Quarantine</td><td>This option is only available for Compromised Host triggers.
Use FortiClient EMS to block all traffic from the source addresses that are flagged as compromised hosts.
Quarantined devices are flagged on the Security Fabric topology views.
Go to the Dashboard &gt; Assets &amp; Identities &gt; Quarantine widget to view and manage quarantined IP addresses.</td></tr><tr><td>FortiNAC Quarantine</td><td>This option is only available for Compromised Host and Incoming Webhook triggers.
Use FortiNAC to quarantine a client PC and disable its MAC address. See FortiNAC Quarantine action on page 4200 for details.</td></tr><tr><td>IP Ban</td><td>This option is only available for Compromised Host triggers.
Block all traffic from the source addresses flagged by the IoC.
Go to the Dashboard &gt; Assets &amp; Identities &gt; Quarantine widget to view and manage quarantined IP addresses.</td></tr><tr><td>System Action &gt; Backup Config Disk</td><td>Back up the FortiGate&#x27;s configuration. The default minimum interval is 0 seconds. See System actions on page 4259 for an example.</td></tr><tr><td>System Action &gt; Reboot FortiGate</td><td>Reboot the FortiGate. The default minimum interval is 5 minutes (300 seconds in the CLI). See System actions on page 4259 for an example.</td></tr><tr><td>System Action &gt; Shutdown FortiGate</td><td>Shut down the FortiGate. The default minimum interval is 0 seconds.</td></tr></table>

The following table outlines the available dynamic actions. 

<table><tr><td>Category</td><td>Action</td><td>Description</td></tr><tr><td colspan="3">Security Response</td></tr><tr><td></td><td>VMware NSX Security Tag</td><td>This option is only available for Compromised Host triggers. If an endpoint instance in a VMware NSX environment is compromised, the configured security tag is assigned to the compromised endpoint. See VMware NSX security tag action on page 4203 and VMware NSX-T security tag action on page 4208 for details.</td></tr><tr><td colspan="3">Notifications</td></tr><tr><td></td><td>Email</td><td>Send a custom email message to the selected recipients. At least one recipient and an email subject must be specified.</td></tr><tr><td></td><td></td><td>Enable Send to FortiCare email to send the message to the email address associated with the FortiCare Support entitlement. This is the FortiCloud email address visible on the System &gt; FortiGuard page under the FortiCare Support license information.The email body can use parameters from logs or previous action results. Wrapping the parameter with %% will replace the expression with the JSON value for the parameter, for example: %%results.source%% is the source property from the previous action.Replacement messages can be enabled in the email body to create branded email alerts. See Replacement messages for email alerts on page 4212 for details.</td></tr><tr><td></td><td>FortiExplorerNotification</td><td>Send push notifications to FortiExplorer Go for iOS.The FortiGate must be registered to FortiCare on the mobile app that will receive the notification.</td></tr><tr><td></td><td>Slack Notification</td><td>Send a notification to a Slack channel. See Slack Notification action on page 4216 for details.</td></tr><tr><td></td><td>Microsoft TeamsNotification</td><td>Send a notification to channels in Microsoft Teams. See Microsoft Teams Notification action on page 4221 for details.</td></tr><tr><td colspan="3">Cloud Compute</td></tr><tr><td></td><td>AWS Lambda</td><td>Send log data to an integrated AWS service. See AWS Lambda action on page 4226 for details.</td></tr><tr><td></td><td>Azure Function</td><td>Send log data to an Azure function. See Azure Function action on page 4228 for details.</td></tr><tr><td></td><td>Google Cloud Function</td><td>Send log data to a Google Cloud function. See Google Cloud Function action on page 4230 for details.</td></tr><tr><td></td><td>AliCloud Function</td><td>Send log data to an AliCloud function. See AliCloud Function action on page 4231 for details.</td></tr><tr><td colspan="3">General</td></tr><tr><td></td><td>CLI Script</td><td>Run one or more CLI scripts. See CLI script action on page 4233 for details. See Execute a CLI script based on memory and CPU thresholds on page 4237 for an example.</td></tr><tr><td></td><td>Webhook</td><td>Send an HTTP request using a REST callback. See Webhook action on page 4242 for details, and Slack integration webhook on page 4255 and Microsoft Teams integration webhook on page 4257 for examples.</td></tr><tr><td></td><td>Alert</td><td>Generate a FortiOS dashboard alert.This option is only available in the CLI.</td></tr><tr><td></td><td>Disable SSID</td><td>Disable the SSID interface. This option is only available in the CLI.</td></tr></table>

# Variables in actions

A variable can be used to extract information from a trigger event, or the results of a previous action. When the variable is used within an action, the information can be inserted into the content of the new action. 

For example, in an automation stitch where a trigger event is an event log and the action is an email notification, the email action can use the %%log%% variable to add the log into the email body. In an automation stitch which executes a webhook action followed by an email action, the email action can use the %%results%% variable to place the webhook results into the email body. 

Both the %%log%% and %%results%% variables can use sub-variables to drill down on a portion of the source. 

For instance, using the following trigger event log: 

```html
date=2025-02-06 time=18:32:21 devid="FGVM04TM2400xxxx" devname="FGDocs"
eventtime=1738895541338331122 tz=-0800" logid="0100032002" type="event" subtype="system"
level="alert" vd="root" logdesc="Admin login failed" sn="0" user="abc" ui="https(192.168.2.204)" method="https" srcip=192.168.2.204 dstip=192.168.2.87 action="login" status="failed"
reason="passwd_INVALID" msg="Administrator abc login failed from https(192.168.2.204) because of invalid password" 
```

l %%log.user%% returns abc 

l %%log.status%% returns failed 

l %%log.devname%% returns FGDocs 

l Sub-variables are determined by the log format and output. 

Conversely, %%results%% requires an input from a previous action that returns a valid JSON payload. For example, this could be a JSON payload from a webhook action: 

```jsonl
{ "x": "example content x", "y": "example content y", "results": { "port1": { "ip": "10.10.10.15", "allowaccess": "https" } }, "speeds": [ 100, 1000, 10000 ]   
} 
```

l %%results.result.port1.ip%% returns 10.10.10.15 

l %%results.result.port1.allowaccess%% returns https 

l %%results.x%% returns example content x 

l %%results[set_ip].y%% returns the value of property y from a previous action called set_ip 

l %%results.speeds. $1 \%$ returns the item in the array index 1 from the array speeds 

# FortiNAC Quarantine action

Users can configure an automation stitch with the FortiNAC Quarantine action with a Compromised Host or Incoming Webhook trigger. When the automation is triggered, the client PC will be quarantined and its MAC address is disabled in the configured FortiNAC. 

In this example, the FortiNAC has been configured to join an enabled Security Fabric. See Configuring FortiNAC on page 4058 for more information. 

The FortiNAC must also be configured to isolate disabled hosts: 

l Endpoints connecting to FortiWiFi or wired ports on FortiGate: 

l See the requisite Configure FortiNAC section in the FortiGate Endpoint Management Integration Guide. 

l Endpoints connecting to FortiAP: 

l Set the Dead End VLAN. See Model configuration. 

l Endpoints connecting to FortiSwitch: 

l Set the Dead End VLAN. See Model configuration. 

l Add the switch to the physical address filtering group. See Systems groups and Modify a group. 

# To configure an automation stitch with a FortiNAC quarantine action in the GUI:

1. Create a new API user and generate the API key: 

a. Go to System $>$ Administrators and click Create New $>$ REST API Admin. 

b. Configure the settings as needed. 

c. Click OK. The New API key window opens. 

d. Copy the key to the clipboard and click Close. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/ed22eea4-d855-40e7-b441-289eedbd935a/e7cf9c5b5447981f1673a97cc0c0b401a6c52aaff9c21c6a40b4f823857e71e5.jpg)


e. Click OK. 

2. Configure the automation stitch trigger: 

a. Go to Security Fabric $>$ Automation and click Create New. 

b. Enter the stitch name (auto_webhook). 

c. Click Add Trigger. 

d. Click Create and select Incoming Webhook. 

e. Enter a name (auto_webhook). 

f. Click OK. 

g. Paste the key in the API admin key field. 