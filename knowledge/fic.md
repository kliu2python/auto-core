# Admin Guide

FortiIdentity Cloud 26.1 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/33a2c713b2aa92f0b43191d274cbb653f1d09db650ccb1248a00cc7e33062512.jpg)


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

# Change log 12

# Introduction 13

# Licensing and availability 14

Subscription licensing 14 

Time-based SKUs and their services 14 

Stackable co-termed licenses 15 

Resource rules 15 

Renewing or upgrading FTC subscriptions with FIC SKUs 16 

Free licenses 16 

30-day trial license 16 

Free three-user license 17 

SMS licensing 17 

Email notification on license balance status 18 

# Support for EU GDPR 19

New customers 19 

Device Migration 20 

For existing accounts using SSO application 21 

Adding devices 21 

# Architecture 22

# Acronyms and abbreviations 23

# Quickstart guide 24

Step 1: Registering FortiProduct (FortiGate) 24 

Step 2: Getting FIC license 25 

Option 1: Trial license 25 

Option 2: Paid license 25 

Step 3: Configuring SSL VPN and a local user on FGT with FortiIdentity Cloud enabled for MFA 26 

Step 4: Activating the local user on FTM app 26 

Step 5: Configuring FortiClient on the login server 26 

Step 6: User login authentication 26 

Getting started—FGT-FIC users 27 

Registering your FIC subscription 27 

Upgrading FortiOS 28 

Logging into the FortiIdentity Cloud portal 28 

Activating FGT VDOMs for FIC service 28 

Adding an admin user for FIC service 29 

Adding a local user for FIC service 29 

Adding remote FortiGate users for FIC service 

Getting started—FAC-FIC users 31 

Registering your FIC subscription 31 

Upgrading FortiAuthenticator OS 32 

Logging into the FortiIdentity Cloud portal 32 

Activating FAC for FIC service 32 

Adding an admin user for FIC service 33 

Adding a local user for FIC service 33 

Enabling FIC service for remote users 34 

# Main features 35

# Compatibility 40

Compatible Fortinet applications 40 

Supported browsers 41 

# Important notes 42

Trial account API request limit 42 

The same token for the same user on multiple applications 42 

A single FIC user in multiple applications 43 

Admin accounts and realms 43 

Supported OTP hard tokens 44 

Supported FIDO security key 44 

No SMS MFA with FAC as LDAP server 44 

FAC users' name issues on FIC GUI 44 

How to use FortiClient 44 

Use auto push 45 

Use OTP 47 

Enabling/Disabling FIC end-users on FortiGate 47 

Account disablement and closure 47 

# FortiToken Mobile 49

Supported FortiToken Mobile apps 49 

Activating FTM tokens 50 

Activating third-party tokens 50 

Using FTM tokens 50 

# Use cases 52

One Token shared by different applications 52 

Changing separate tokens to a single token 53 

Independent token 54 

Auto-Alias features—using the same email address 55 

Splitting user quota among different realms 57 

FIC account lockout (2FA) 61 

Managing access to FIC 62 

Controlling risky conditions 63 

Adaptive Authentication 63 

Creating adaptive authentication policy 63 

Creating adaptive authentication profile 63 

Applying adaptive authentication profile to an application 64 

Applying adaptive authentication profile to a realm 64 

Synchronizing LDAP remote users in wildcard user group from FortiGate 65 

Transferring devices on FIC 67 

ZTNA HTTPS access proxy with FIC MFA 68 

Adding FIC MFA to remote access IPsec VPN 68 

Creating users 68 

Creating a user group 69 

Configuring FIC as Microsoft Entra external authentication service provider 70 

MFA authentication context handling 76 

Use cases 76 

Configuring FIC as the IdP proxy for FortiSASE 77 

Step 1: Configuring FIC as the IdP proxy for an external IdP 77 

Step 2: Configuring FIC as the IdP for FortiSASE 78 

FortiIdentity Cloud as OIDC provider 81 

Configuring FIC as an OIDC provider 82 

End-user experience 84 

# Maintenance 87

Adding, syncing, and deleting users 87 

Adding, syncing, and deleting applications (FortiProducts) 88 

Service debugging 89 

# Applications 90

Creating FortiProduct applications 90 

Transferring application (FC account lockout) 90 

Replacing an old FortiGate with a new one 91 

Applications in HA mode 91 

Configuring the primary FortiGate 92 

Configuring a backup FortiGate 93 

Applications for third-party usage 94 

# FortiCloud 95

Your FortiCloud account 95 

Logging into an OU account 95 

Launching FortiIdentity Cloud 96 

Logging in as a regular FIC user 96 

Logging in as an IAM user 96 

# FortiIdentity Cloud GUI 98

# Dashboard 101

Last 10 authentication attempts in 30 days 101 

Monitoring FIC status 102 

Pagination for accounts with multiple sub-admin users 102 

# Managing users 103

Onboarding users 105 

Onboarding users by sending passwords to end users 105 

Onboarding users by email invitation 106 

End user experience 107 

Best Practices 107 

Batch-adding users 107 

Enabling Auto-alias by Email 108 

Adding user aliases 109 

Auto-assigning FTKs to selected users 109 

Getting a new FTM token 109 

Hiding/showing full FortiAuthenticator username 110 

Viewing a user's applications 110 

Using a temporary token 110 

Editing a user 110 

Deleting users from FIC 111 

# Managing admin groups 112

Creating a sub-admin group 113 

Adding users to the admin group 113 

Adding realms to the admin group 113 

Editing sub-admin group configuration 114 

Deleting a sub-admin group 114 

# FortiProducts 115

Editing a FortiProduct 116 

Viewing additional information about an application 116 

Deleting a FortiProduct 116 

Assigning a FortiProduct to a realm 116 

Managing realms 117 

Creating a custom realm 118 

Editing a realm 118 

Deleting a realm 118 

Viewing realm permission 119 

Removing sub-admin groups from a realm access list 119 

Viewing realm settings 119 

Managing user groups 119 

# Web Applications 121

Adding a web app 121 

Regenerating API credentials 122 

Editing a web app 122 

Deleting a web app 122 

Configuring secret rotation policy 123 

Enabling secret rotation policy 123 

Expiration email notification 124 

Restoring expired secret rotation policies in Enforce mode 124 

Best practice to rotate secrets with zero downtime 124 

Configuring per-SP authentication settings 124 

Key benefits 125 

Selecting SP-specifc authentication settings 125 

An example use case 

# Management Applications 127

Creating a management application 127 

Regenerating management application secret 127 

Deleting a management application 127 

# SCIM client integration 128

Features and benefits 128 

Supported SCIM client applications 129 

Use case 129 

Integrating FIC with SCIM clients 130 

Configuring FIC as SCIM server 130 

Configuring Okta as SCIM client 131 

Configuring Azure as SCIM client 131 

Configuring FortiAuthenticator as SCIM client 131 

Demo configurations 132 

Demo: Configuring FIC as the SCIM server 132 

Demo: Configuring Okta as SCIM client 133 

Demo: Configuring Azure as SCIM client 137 

Demo: Configuring FortiAuthenticator as SCIM client 144 

Known issues and special notes 147 

# Using SSO applications 149

Use Cases 150 

Example 1: Google SAML as IdP and FortiGate SSL VPN as SP 150 

Example 2: Azure as SAML IdP and FortiGate as SP 159 

Example 3: Google OIDC as IdP 161 

Example 4: Azure OIDC as IdP 168 

Example 5: FortiGate IPsec as SP 172 

Example 6: ZTNA application gateway with SAML as SP 178 

Example 7: Secure authentication for LDAP user source via ZTNA server 182 

Configuring per-SP authentication settings 188 

Key benefits 188 

Selecting SP-specifc authentication settings 189 

An example use case 189 

OIDC Parameters 190 

AMR/ACR Handling 191 

Dynamic Prompt Handling 192 

OAuth2 Standard Error Responses 192 

# Adding user source 194

Using Google social login as user source 195 

Configuring Google as user source 195 

upport for LDAP/AD user source 197 

Configuring FIC/LDAP user source 197 

LDAP/AD authentication methods 198 

ZTNA Tunnel support 201 

# Managing End-User Portal 204

Configuring End-User Portal 204 

nfiguring IdP user source 205 

eping SSO applications off End-User Portal 206 

# Configuring domain mapping 207

# Managing device ownership 208

Validating device ownership 209 

ansferring devices 209 

ansferring devices on FIC 210 

anaging device transfer 211 

Performing factory reset 212 

# Managing HA clusters 213

Searching fora standalone device 213 

Adding devices to a cluster 213 

Moving devices between clusters 214 

Removing devices from a cluster 214 

# Using mobile tokens 215

# Using hardware tokens 216

Adding hard tokens manually 216 

Batch-uploading hard tokens 217 

Assigning a hard token to a user 218 

Deleting hard tokens 218 

# Using passkeys 219

Use Case 219 

Registering FortiToken 410 USB key in Windows devices 220 

Registering a USB passkey for an end user 220 

Authenticating with the USB passkey in IdP proxy 225 

Registering phone passkeys for an end user 228 

Authenticating with a phone passkey in IdP proxy 233 

Viewing logs for passkeys 239 

Deleting a passkey 242 

# Session monitor 245

Viewing basic session information 245 

Viewing detailed session information 246 

Terminating a session 246 

Search functionality 246 

# Logs 247

Usage data 247 

Authentication logs 247 

Viewing authentication logs 248 

Management logs 249 

Viewing management logs 249 

SMS logs 251 

Viewing SMS logs 251 

Filtering SMS logs 252 

Filtering logs by date 252 

Exporting SMS logs 252 

Order logs 252 

Viewing order details 253 

# Using templates 254

Creating a custom template 254 

Editing a template 255 

Using templates 255 

Applying a token activation/transfer notification template 255 

Applying an email OTP template 256 

Applying an SMS OTP template 256 

Deleting a template 256 

Alarms 257 

Creating a user quota alarm 257 

Creating an SMS credit balance alarm 

# Managing custom branding 258

Creating an SSO application branding theme 258 

Creating an End-User Portal branding theme 258 

Applying custom branding theme to SSO application 259 

Applying custom branding theme to End-User Portal 259 

Deleting a branding scheme configuration 260 

# Managing global settings 261

Multi-Realm Mode 261 

Disabling Multi-Realm Mode 262 

Share-Quota Mode 262 

Account Disable/Delete Notification 262 

Auto-Create Application 262 

Username Case & Accent Sensitive 262 

# Managing realm settings 264

General settings 264 

Enabling Auto-alias by Email 266 

Authentication scheme 266 

FTM MFA settings 269 

Email MFA settings 271 

SMS MFA settings 271 

Managing password policy 272 

Managing user verification 272 

# Alarm routing 274

Configuring receiver groups 274 

Configuring receivers 274 

# Adaptive authentication 275

Viewing adaptive authentication policies 276 

Creating an adaptive authentication policy 276 

Creating a Bypass MFA policy 278 

Creating an impossible-to-travel policy 279 

Editing an adaptive auth policy 280 

Deleting an adaptive auth policy 280 

Viewing adaptive auth profiles 280 

Creating an adaptive authentication profile 281 

Applying adaptive authentication profiles 281 

Editing an adaptive auth profile 282 

Deleting an adaptive authentication profile 282 

# Managing certificates 283

# FortiOS CLI commands for FortiIdentity Cloud 284

Global system configuration 284 

Accessing FIC management commands 285 

Configuring admin users 285 

Configuring local users 286 

Configuring local LDAP users for FIC service 287 

Configuring wildcard LDAP users for FIC service 287 

Configuring local RADIUS users for FIC service 288 

Diagnosing FortiIdentity Cloud 289 

Showing user ldap 290 

# Licenses 291

Licenses 291 

Purchasing licenses with FortiPoints 292 

Impact of newly purchased licenses on current licenses 293 

# Product documentation 295

# Release history 296

26.1 296 

25.4 296 

25.3.c 296 

25.3.b 297 

25.3.a 297 

25.2.b 297 

25.2.a 297 

25.1.a 297 

24.3.a 298 

24.2.a 298 

23.4.b 298 

23.4.a 298 

23.3.b 299 

23.3.a 299 

23.1.a 299 

22.4.a 300 

22.3.a 300 

22.2.d 300 

22.2.c 300 

22.2.b 301 

22.2.a 301 

21.4.d 301 

21.4.a 301 

21.3.d 302 

21.3.c 302 

21.3.b 302 

21.3.a 302 

21.2.d 302 

21.2.c 303 

21.2.a 303 

21.1.a 303 

20.4.d 303 

20.4.c 304 

20.4.a 304 

20.3.e 304 

20.3.d 304 

20.2.c 305 

20.1.b 305 

20.1.a 305 

4.4.c 305 

4.4.b 306 

4.3.a 306 

4.2.d 306 

4.2.c 306 

4.2.b 306 

# Technical support 307

Preparing for technical support 307 

Getting your Fortinet product serial number ready 307 

Licensed customers 307 

Customers with FTM tokens migrated from FortiGate to FIC 307 

Creating a technical support ticket 308 

# Change log 310

# Change log

<table><tr><td>Release Date</td><td>Product Version</td></tr><tr><td>February 2, 2026</td><td>Updated, adding Batch-adding users on page 107.</td></tr><tr><td>January 15, 2026</td><td>Initial release.</td></tr></table>

# Introduction

Many of today’s most damaging security breaches could have been prevented by the use of multi-factor authentication (MFA). FortiIdentity Cloud solves this by offering a secure, easy-to-use, MFA-as-a-service for users of Fortinet products such as FortiGate (FGT) and FortiAuthenticator (FAC) as well as third-party web applications. 

From provisioning to revocation, FortiIdentity Cloud offers a robust platform for managing your multi-factor authentication deployment. Its intuitive dashboard is accessible anywhere over the internet. It’s a highly available platform that can scale support from organizations with a single FortiGate to managed service providers managing hundreds of FortiProducts and/or third-party Web apps. 

FortiIdentity Cloud is easily deployed without additional hardware, software, or ACL changes, and expands as your needs grow. FortiIdentity Cloud is a subscription service available through the purchase of time-based licenses, where all licenses are stackable with co-termed renewal options. 

FortiIdentity Cloud has many innovative features to proactively reduce the risk of data breach while making it convenient and simple for your end-users to use. 

# Licensing and availability

l Subscription licensing on page 14 

l Free licenses on page 16 

l SMS licensing on page 17 

l Email notification on license balance status on page 18 

# Subscription licensing

FortiIdentity Cloud is a subscription-based MFA cloud service. To take advantage of the service, you must subscribe by purchasing a license (i.e., SKU) based on the number of FIC service end-users in your account for the year. Refer to Time-based SKUs and their services on page 14 for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/ef4c4fcd954d1ad04138c0b4975ffd4d6841463d6666c8ee17e0f46333025192.jpg)


l Your FIC license is valid for one year only, and must be activated within one year after the date of purchase. 

l Licenses that are not activated automatically expire one year after the date of purchase. 

l Time-based SKUs and their services on page 14 

l Stackable co-termed licenses on page 15 

l Resource rules on page 15 

l Renewing or upgrading FTC subscriptions with FIC SKUs on page 16 

# Time-based SKUs and their services

The following table lists licensing options of the time-based subscriptions by SKU. 

<table><tr><td>SKU</td><td>User Limit</td><td>Description</td></tr><tr><td>FC1-10-IDCLD-445-02-12</td><td>25 - 499</td><td>Annual, per-user, cloud-managed Fortildentity subscription, including 125 SMS credits per user and FortiCare Premium Support per year.</td></tr><tr><td>FC2-10-IDCLD-445-02-12</td><td>500 - 1,999</td><td>Annual, per-user, cloud-managed Fortildentity subscription, including 125 SMS credits per user and FortiCare Premium Support per year.</td></tr><tr><td>FC3-10-IDCLD-445-02-12</td><td>2,000 - 9,999</td><td>Annual, per-user, cloud-managed Fortildentity subscription, including 125 SMS credits per user and FortiCare Premium Support per year.</td></tr><tr><td>FC4-10-IDCLD-445-02-12</td><td>10,000 or more</td><td>Annual, per-user, cloud-managed Fortildentity subscription
10,000 or more users, including 125 SMS credits per user and FortiCare Premium Support per year.</td></tr></table>

# Stackable co-termed licenses

Suppose that you start FIC service on August 1, 2025 with a 500-user license (i.e., FC3-10-IDCLD-445-01-12) which expires on August 1, 2026. On October 15, 2025, you decide to add 100 more end-users to your account, so you purchase another license for 100 end-users (i.e., FC2-10-IDCLD-445-01-12). Those two licenses are independent of each other. The 500-user license will expire on August 1, 2026, and the 100-user license will expire on October 15, 2026. 

You can also add licenses to an old SKU with a new SKU. If you have a license with the IDCLD SKU, you can add a license with the new IDCLD SKU. For example, on December 1, 2025, you want to add a 25-user license and you want it to expire on the same date as your 500-user license does. In this case, the new co-termed license will be stacked on top of the original 500-user license. The cost of the new license will be prorated so that it expires on August 1, 2026; it will have the same expiration date as the original 500-user license, but with a new limit of 525 users. 

In the first case, the new license is independent of the original license, which can be purchased based on its SKU. In the second case, you will have to reach out to our license renewal team (renewals@fortinet.com) for assistance. 

For more information, see Time-based SKUs and their services on page 14 and SKUs vs. applications and realms supported in the Admin Guide. 

# Resource rules

For a licensed account, when the total purchased user quota is x among the licenses, the related resource quota is calculated as follows: 

<table><tr><td>Resource</td><td>Quota</td></tr><tr><td>Users</td><td>x</td></tr><tr><td>Realms</td><td>If x ≤ 500, then x; if x &gt; 500, then 500 + x/10</td></tr><tr><td>Applications (Web, Management, SCIM, SSO, and End User Portal) combined</td><td>Maximum (x/10, 5)</td></tr><tr><td>User Sources</td><td>Maximum (x/10, 5)</td></tr><tr><td>Certificates</td><td>Maximum (x/10, 5)</td></tr><tr><td>Branding</td><td>Maximum (x/10, 5)</td></tr><tr><td>Domains</td><td>Maximum (x/10, 5)</td></tr><tr><td>User Groups</td><td>Maximum (x/10, 5)</td></tr><tr><td>Profil</td><td>100</td></tr><tr><td>Policies</td><td>200</td></tr><tr><td></td><td>x/10 will truncate any decimal places if the result is not an integer. For example, if x = 49, x/10 is counted as 4.
For realms, if the total purchased user quota is x and x is equal to or less than 500, the maximum number of realms allowed is also x; if the total purchased user quota is greater than 500, the maximum number of realms allowed is 500 + x/10. For example, if user quota is 400, the maximum number of realms allowed is 400; if user quota is 600, the maximum number of realms allowed is 560.
For maximum (x/10, 5), if the total purchased user quota is x, the maximum number of the target resource is the greater value between x/10 and 5. For example, if user quota is 40, the maximum number of the target resource is 5; if user quota is 60, the maximum number of the target resource is 6.</td></tr></table>

# Renewing or upgrading FTC subscriptions with FIC SKUs

Effective August 2025, FortiToken Cloud (FTC) has been renamed to FortiIdentity Cloud (FIC). 

If you're an existing customer who began your FortiToken Cloud service with the legacy TKCLD SKUs and wish to renew or upgrade your subscriptions with the new FortiIdentity Cloud licenses, you can simply purchase the new IDCLD SKUs that best suit your needs. These new licenses will integrate seamlessly with your account— whether they are co-termed with your existing FortiToken Cloud licenses or operate independently. Also, the new IDCLD SKUs are seat-based, meaning that you can purchase the exact number of user quotas needed rather than choosing a predefined pack of users. 

For more information about FortiIdentity Cloud SKUs, see Time-based SKUs and their services on page 14. 

# Free licenses

FortiIdentity Cloud offers the following free licenses: 

l 30-day trial license 

l Free three-user license 

# 30-day trial license

If you have registered under FortiCloud on support.fortinet.com, FortiIdentity Cloud (FIC) automatically enables your 30-day free trial when you log into the FIC portal (FIC.fortinet.com) for the first time. The free trial license 

supports up to five end users, five realms, five applications, and five user sources. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/f5612c5651e0c501a94277c7279aaa38ff72e38fb03386b002e37481f9a27a85.jpg)


After activating the free trial license, you will receive a welcome email. The email includes, among other things, the expiration date of the free trial license and instructions about how to purchase a paid license. 

If, at the end of your free trial, you want to continue using FIC service, you can purchase a license (SKU) that best fits your needs. For licensing information, see Licensing options. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/9c46edbb9438395fe11b04573578db8af043cae5a03ca8d1b68ca0c7d38001bd.jpg)


You will receive another welcome email when activating a paid license. The email shows, among other things, the user quota and expiration date of your license. 

# Free three-user license

FIC also offers a free three-user license. To be eligible for this free license, you must have a valid FortiCare support contract, such as an active FortiGate or FortiAuthenticator license. You can activate this free three-user license from the GUI or CLI of the Fortinet device by selecting Activate Trial or by adding a new user. You can also activate it directly from the FIC portal. 

The license supports three end users, three realms, five applications, and one user source. The license remains active as long as the device’s support contract is valid; it expires when the support contract ends. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/7c8de92afb42d4b9f965ee6f633d13faed67b62ad5ad7e835a2ab3d1b639dbcd.jpg)


If you have a valid FortiCare support contract, you will be prompted to activate the free three-user license instead of the 30-day trial license when you log into the FIC portal for the first time. You can switch to the 30-day trial later using the 30-day trial button in the upper-right corner of the FIC Dashboard page. 

However, if you activate the 30-day trial license first, you cannot switch to the free three-user license right away. You must wait until the 30-day trial license has expired to be able to activate the free three-user license. 

If you have users configured in FIC during the 30-day trial and you still have a valid FortiCare support contract when the 30-day trial has ended, the system will automatically activate the free three-user license when the 30-day trial license has expired. 

Neither the 30-day trial license nor the free three-user license includes SMS service. And neither can be added to or combined with any paid FIC license. They become expired when a paid FIC license is added to your account. 

# SMS licensing

FortiIdentity Cloud uses credits-based SMS accounting. Each regular license (SKU) option allows for 125 SMS credits for each end user annually. If you need more SMS credits, refer to the following table. 

<table><tr><td>SKU</td><td>SMS Credits</td><td>Description</td></tr><tr><td>FIC-SMS-2500</td><td>2,500</td><td>One or more SMS credits may be consumed per SMS message sent based on Country Code. The license must be activated within one year of purchase. Unused SMS credits expire three years after the date of activation.</td></tr><tr><td>FIC-SMS-10K</td><td>10,000</td><td>One or more SMS credits may be consumed per SMS message sent based on Country Code. The license must be activated within one year of purchase. Unused SMS credits expire three years after the date of activation.</td></tr><tr><td>FIC-SMS-25K</td><td>25,000</td><td>One or more SMS credits may be consumed per SMS message sent based on Country Code. License must be activated within one year of purchase. Unused SMS credits expire three years after the date of activation.</td></tr></table>

The number of credits that FIC charges for SMS use varies, depending on where the end-user's phone number is registered. For more information, see SMS Rate Card. 

# Email notification on license balance status

Once the user count in your account becomes greater than the user quota, your account will be marked as an expired account. After your account expires, FIC offers a 30-day grace period. During the 30-day grace period, you (the FIC admin) still have full admin access to the FIC portal, existing users in your account are still able to authenticate using FIC, and your account usage will continue to be calculated, but you will not be able to add more users to your account. 

After the 30-day grace period, if there is no new license applied, your account will be marked as disabled, and the existing users will not be able to get authenticated by FIC. FIC will send out email reminders to your account at 30-, 14-, and 1-day intervals to remind you that the account is going to be disabled. 

After 90 days of being disabled, your account will be deleted from the FIC system if there is no license applied. FIC will send out email reminders to the account at 30-, 14-, and 1-day intervals to remind you that the account is going to be deleted. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/37a9553729d29af759de06a2849da98f47b57ba47526dd6f586079ecf2198750.jpg)


FIC provides a switch button for enabling/disabling email notifications (Settings > Global > Account Disable/Delete Notification.) The default setting of this feature is to receive all email notifications. 

# Support for EU GDPR

FortiIdentity Cloud (FIC) supports EU's General Data Protection Regulation (GDPR) compliance by offering data residency in European Union (EU)-based data centers, ensuring that personal data remains within GDPR jurisdictions. It collects only minimal personal information necessary for authentication and ensures that all data is encrypted both in transit and in residency. The service supports user consent management, data access, and deletion requests in line with GDPR rights. With granular access controls, audit logging, and documented breach response procedures, FIC enables organizations to maintain accountability and transparency. Fortinet also provides Data Processing Agreements (DPAs) to clarify roles and responsibilities under the regulation. 

FIC's Support for EU GDPR enables our EU customers to select data centers located within the European Union. This regional support enhances data sovereignty, supports lawful data processing, and aligns with the GDPR's requirements for data residency, security, and user rights. 

# New customers

New EU customers can sign up directly through the eufic.fortinet.com portal by selecting EU (European Union) during sign-up to have their account provisioned for the EU region, as shown in the following screen capture. The admin can then register any new device to this account. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/027aa310bef04615d589170c21d59913ad73373977936da3585768446050210c.jpg)


Alternatively, if you have a device running on FortiOS 7.4.8, you can update the system global to point to Europe and initiate the account from the FortiGate CLI: 

1. In FortiOS, run config system global. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/70ad62119332937703f2b1d02b26a5fcc394da8e137c9d87a0e25fa0257159ac.jpg)


Make sure that set fortitoken-cloud-region is set to eufic.fortinet.com, as shown in the following screen capture. 

```txt
FGVM32TM25000448 (global) # show  
config system global  
set alias "FGVM32TM25000448"  
set fortitoken-cloud-region "eufic.fortinet.com"  
set gui-auto-upgrade-setup-warning disable  
set hostname "FGVM32TM25000448"  
set sslvpn-web-mode enable  
settimezone "US/Pacific"  
end 
```

2. Run execute fortitoken-cloud trial. This should set the FIC account specifically for the EU region. 

```txt
FGVMULTM2: (Interim)# execute fortitoken-cloud trial  
FortiToken Cloud service status: licensed. Region code: 01. Region name: eu.  
Service balance: 3.00 users. Expiration date: 2026-06-18. Customer ID: 
```

# Device Migration

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/1587ac92f4a8bdf428af93bb7ca9ccd99e9fd5902ec98fb1740b92b00fb1e84d.jpg)


Existing FIC customers in EU countries with their accounts originally set up for North America cannot migrate their data or services to the EU region retroactively. Instead, they must delete end users from the devices and their FIC account, create their new accounts by selecting the EU region, and add the devices and end users to their new accounts. 

# Case 1: Migrating devices from an existing account in North America to a new account in EU

1. Delete all users on the device(s) using FIC portal. Ensure that the device(s) is/are deleted in FIC as well. 

2. Submit a request with FortiCare (support.fortinet.com) to transfer the device(s) to your new EU account. 

3. Refer to Transferring devices on FIC. 

4. After successful transferring the device(s) to your EU account, add the users to the device(s). This will synch the users and the device(s) to your new EU account. 

# Case 2: Moving the same account from North America to EU

1. Delete all users from the device(s) and FIC using FIC portal. 

2. In FortiOS 7.4.8, reset the region first before proceeding to the next steps. 

3. Run execute fortitoken cloud region-reset. 

4. Log in to eufic.fortinet.com with the same account and be sure to choose EU (European Union) when setting the region. 

5. Alternatively, in a FortiOS 7.4.8 device that is registered with the account, you can set global config to EU, and then add a user which will synch to the EU account. Other devices in the same account will now be able to synch to the EU account. 

# For existing accounts using SSO application

1. Create a new account in eufic.fortinet.com. 

2. Recreate all SSO applications, user source(s), and SSO application users in the new EU account. (Note: The same step applies to local IdP users as well.) 

# Adding devices

To add a new FortiGate device (running on FortiOS 7.4.8 or later) to an existing EUFIC account, you must first ensure that the device is registered to the same FortiCare account as the EUFIC service and then connect the FortiGate to the EUFIC region using one of the following methods in FortiOS: 

l Run the command: 

```txt
config system global set fortitoken-cloud-region eufic.fortinet.com end 
```

l Run the command: 

```txt
execute fortitoken-cloud region-info 
```

This command communicates with FortiIdentity Cloud to retrieve the account details and will automatically populate the eufic.fortinet.com region setting under config system global. 

l Create a new user with FortiToken Cloud for two-factor authentication 

When you create a new user in the FortiGate and enable it for FortiToken Cloud for two-factor authentication, the system will automatically update the fortitoken-cloud-region to eufic.fortinet.com in the global configuration. 

# Architecture

The following topology highlights the network architecture of the FortiIdentity Cloud end-to-end solution. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/0740515a8794e5a659ecf89c88cb61d96411ee07ed2b525394621eae01af6f11.jpg)


The following describes the workflow of the FIC MFA authentication process: 

1. The user enters their username and password which will be first sent over to the connected apps or services. 

2. The apps or services will then relay the credentials to the connected Fortinet devices. 

3. The Fortinet devices will then consult the connected system of records (e.g., SAML, LDAP, or RADIUS servers) to verify the credentials. 

4. Upon successful verification, a FortiIdentity Cloud code will be sent to the user. 

5. Once the user enters the code either manually or via push notification, FIC will verify the code. 

6. If the code verification is successful, the Fortinet devices will be notified. 

7. At this point, the authentication process is completed, and the user should be able to successfully log into their apps or services. 

# Acronyms and abbreviations

The table below lists the acronyms and/or abbreviations used in this document and/or on the FIC portal. 

<table><tr><td>Acronym/Abbreviation</td><td>Terminology</td></tr><tr><td rowspan="2">2FA</td><td>Two-factor authentication</td></tr><tr><td>Note: This term is used in FortiGate/FortiOS. It carries the same meaning as &quot;MFA&quot; (listed below) used in Fortildentity Cloud.</td></tr><tr><td>MFA</td><td>Multi-factor authentication.</td></tr><tr><td>Auth</td><td>Authentication</td></tr><tr><td>FAC</td><td>FortiAuthenticator</td></tr><tr><td>FC</td><td>FortiCloud</td></tr><tr><td>FGT</td><td>FortiGate</td></tr><tr><td>FOS</td><td>FortiOS</td></tr><tr><td>FIC</td><td>Fortildentity Cloud</td></tr><tr><td>FTK</td><td>FortiToken (hardware token)</td></tr><tr><td>FTM</td><td>FortiToken Mobile (software token)</td></tr><tr><td>IdP</td><td>Identity Provider</td></tr><tr><td>OIDC</td><td>OpenID Connect</td></tr><tr><td>OU</td><td>Organizational Unit</td></tr><tr><td>OTP</td><td>One-time password</td></tr><tr><td>SAML</td><td>Security Assertion Markup Language</td></tr><tr><td>SCIM</td><td>System for Cross-domain Identity Management</td></tr><tr><td>SMS</td><td>Short message service</td></tr><tr><td>SP</td><td>Service Provider</td></tr><tr><td>SSO</td><td>Single sign-on</td></tr><tr><td>TOTP</td><td>Time-based one-time password</td></tr><tr><td>UTC</td><td>Universal Time Coordinated (or Coordinated Universal Time)</td></tr></table>

# Quickstart guide

This quickstart guide shows how to configure an application to use FIC service for end-to-end authentication. The instructions are for configuring a local FortiGate SSL VPN user to log in using MFA with FIC push notification. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/7fd387432331040dae1de7fa14954e4c66b4c4c5fc81fc56a521143197ed1274.jpg)


What you need: 

l FortiGate or FortiAuthenticator 

l FortiClient 

l FortiToken Mobile app 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/4d22e4516ccc804f75c6d50613c20c3b965fff0f67d21d76b77667895b524bc4.jpg)


For information on the compatibility of the aforementioned Fortinet applications, refer to Compatible Fortinet applications on page 40. 

# Step 1: Registering FortiProduct (FortiGate)

Register the FortiGate (FGT) under your FortiCloud (FC) account. If you don’t have an FC account, go to https://support.fortinet.com/ to register a new FortiCloud account. Register your FGT license under your FC account, and then, if a license file is required for you to use your device (e.g., FortiGate VM), you can download the license file from https://support.fortinet.com/. 

# Registering more Fortinet products with Asset Management

You must register your products to receive FortiGuard services and contact customer support. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/0eb970d250ba2a972be5f412fac3e9e4a1004d52e849cf98b7940e0bbc679953.jpg)


Register Now 

# Step 2: Getting FIC license

FIC provides free trial licenses and paid licenses. You can choose one based on your preference. The following instructions show you how to get a license: 

# Option 1: Trial license

If you have registered under FortiCloud from support.fortinet.com, FortiIdentity Cloud (FIC) automatically enables your 30-day free trial license when you log into the FIC portal (FIC.fortinet.com) for the first time. The free trial license can only support up to five end users and five realms. It does not include SMS support. 

# Option 2: Paid license

l How to purchase FIC licenses 

l How to register your FIC license 

# Step 3: Configuring SSL VPN and a local user on FGT with FortiIdentity Cloud enabled for MFA

Configure SSL VPN and a local user on the FGT. See SSL VPN setting up on FGT. 

# Step 4: Activating the local user on FTM app

Install the FTM app on your phone, and activate the user created by scanning the activation code in the email that the user sent with the FTM app. Make sure that system notifications have been enabled for the FTM phone to ensure that it can receive notifications. 

l FortiToken Mobile on page 49 

l Supported FortiToken Mobile apps on page 49 

l Activating FTM tokens on page 50 

l Activating third-party tokens on page 50 

l Using FTM tokens on page 50 

# Step 5: Configuring FortiClient on the login server

Install FortiClient on the server to be used for logging in the user, and configure the SSL VPN tunnel which connects to the FGT from FortiClient. 

Link: Connecting from FortiClient to SSL VPN 

# Step 6: User login authentication

The user logs in with FortiClient on the server. After entering their username and password, the user will receive a notification from the FTM app on the phone. They can click Approve to log into the system via SSL VPN. 

# Getting started—FGT-FIC users

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/34f89f353bab4151a56c234e9ec131d0945cca7b0c65541a0d8a591d0e0a06c1.jpg)


By default, FIC service is enabled on FGT VDOMs. So an FGT VDOM with a valid FIC license automatically becomes an application of FIC the moment it is created. 

FIC supports up to four MFA methods, namely FTM, FTK, SMS, and email. The MFA method is set on a per-realm basis. The default method is FTM, but the admin user can change it to another method if needed. Sub-admins can then further change the MFA methods for end-users in their assigned realms to something other than the default (i.e., FTM). See Managing users on page 103 for MFA methods used by end-users. 

If you use FGT as an authentication client of FIC, you may complete the following steps to get started with FIC: 

1. Registering your FIC subscription on page 27. 

2. Upgrading FortiOS on page 28. 

3. Logging into the FortiIdentity Cloud portal on page 28. 

4. Activating FGT VDOMs for FIC service on page 28. 

5. Adding an admin user for FIC service on page 29. 

6. Adding a local user for FIC service on page 29. 

7. Adding remote FortiGate users for FIC service on page 30. 

# Registering your FIC subscription

Upon purchasing your FIC service subscription, you'll receive via email a license certificate (a .PDF file) with a registration code in it. Your first step is to register your FIC subscription on FortiCloud. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/2c51471d833533155e2eb9ff035304d1a3a713a983cb332f14f0f83d0146c933.jpg)


Be sure to register your FIC subscription to the same FortiCloud (FC) account under which your FGT is registered. 

# To register your FIC subscription:

1. Have your FIC license certificate ready. 

2. Launch your web browser. 

3. Log into FortiCloud at https://support.fortinet.com/ with your FortiCloud username and password. 

4. On the FortiCloud banner across the top of the page, click Services to open the drop-down menu. 

5. Click Asset Management to open the Asset Management page. 

6. From the side menu, click Register Product. 

7. Follow the prompts onscreen to complete the registration. 

# Upgrading FortiOS

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/412f8c8a016b42f838a693729daf9a1b08667b10a0fc5f1926dad8059013edac.jpg)


FortiIdentity Cloud requires FortiOS (FOS) version 7.2.x, 7.4.x, or 7.6.x. Be sure to upgrade your FortiOS to a supported version, if needed. 

# To upgrade your FortiOS:

1. Log into your FGT device. 

2. From the menu (on the left), click System>Firmware. 

3. Click Browse to browse for FOS version 7.2.x, 7.4.x, or 7.6.x. 

4. Follow the instructions onscreen to complete upgrading your FOS on the device. 

# Logging into the FortiIdentity Cloud portal

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/252263e6e9d6075fe7ec1e2268c8d2c7c43d5907cc1e544f32527c0d3585f9d4.jpg)


All FortiCloud (FC) registered users can access the FIC portal. If your organization has multiple FIC accounts, you'll see a list of your FIC accounts after you sign in on FortiCloud. You can then select an account to open it on the FIC portal. During a session, you can switch from one account to another using the Account drop-down menu in the upper-right corner of the GUI. 

Access to FIC is managed by FortiCloud SSO authentication via FortiAuthenticator (FAC). Upon receiving your login request, the system redirects you to FortiCloud which is the FortiCloud (FC) SSO page. From there, you must use your FC master account username and password to log in. After authenticating your identity using multi-factor authentication (MFA), the system grants you access to the FIC portal. 

# To log in to the FIC portal:

1. Open your web browser, point to https//fic.fortinet.com, and press the Enter key on your keyboard. 

2. In the upper-right corner of the page, click LOGIN. 

3. Enter your FC master account username and password, and press LOGIN. Once you've logged in, the FortiIdentity Cloud landing page opens, showing your FIC account (or a list of accounts if your organization has multiple FIC accounts). 

4. Click your account or one of your accounts to open it. The FIC Dashboard page opens. 

# Activating FGT VDOMs for FIC service

In order for your FortiGate (FGT) users to take advantage of the MFA feature provided by FortiIdentity Cloud, make sure that FIC service is enabled on the FGT device. 

By default, FortiIdentity Cloud service is enabled in FortiOS. However, if for some reason, FIC is not enabled on your FGT, you must manually enable it to proceed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/0514db7c3334f2cf262a0472b3eba8099f38b9365dd0043fc7432ab0c6f30839.jpg)


Only an FGT global admin user can activate FIC service on a per-FGT device basis, not by specific VDOMs. 

# To activate FGT VDOMs for FIC service:

```txt
FortiGate-VM64 # config global  
FortiGate-VM64 (global) # config system global  
FortiGate-VM64 (global) # set fortitoken-cloud enable  
FortiGate-VM64 (global) # end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/f16799ada17ed4c72f1bbb6dd8c8a61d061770314409d3218690bd90f049057f.jpg)


"set fortitoken-cloud enable" is a "local" command and does not trigger communication with the FIC server. It simply enables FGT VDOM admin users to manage FIC users locally using the FGT CLI. 

# Adding an admin user for FIC service

You can add FGT VDOM admin users for FIC service using the following commands: 

```txt
config system admin  
edit <admin username>  
set accprofile <super_admin>  
set vdom root  
set two-factor fortitoken-cloud  
set email-to <admin_user@fortinet.com>  
set password ENC SH2aEARTfqHbNJ8E2087zSFAYqak8t14t+AiQxH+XWhZMKJQMfoPZS002MDPCo=  
next  
end 
```

For more information, see Configuring admin users on page 285. 

# Adding a local user for FIC service

Once you are sure that your FIC service is enabled on your FGT device, you can add VDOM users and enable them for FIC service using the following commands: 

```txt
config user local  
edit <username>  
set type password  
set two-factor fortitoken-cloud  
set email-to <user@abc.com>  
setpasswd-time 2018-05-15 08:41:35  
setpasswd ENC  
51sXDNIDYqPgRvahKx6jh+HACElPinhC+yXCDva6ytEaH+bHM5G0+AFkwFVJdEpidKBIY0xn2L1LPPpvSmWRhXhAFAP770ofUdf 
```

Ss9eydatFw/BY/4WgCimfir1E0LdtTRjV09oaCj6LTPBYzZJsyrImmKx7benWG1tTOXWgmktUy88WR02rdUB8ZZdBTfDfDoBAL 2Q $= =$ next end 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/f0e1a8f10cb0721f62c9d9df6e717614fd9a457613e462cd914ed0220723c8f8.jpg)


As an option for two-factor authentication, “FortiIdentity-cloud” becomes available only when FIC service is enabled on FGT. 

Upon execution of the above commands, a local FGT user is created and is set to use FIC for MFA authentication. Information about the user automatically appears on the Users page of the FIC portal. If the user is the first user of the FGT VDOM that you've added for FIC service, the VDOM appears on the applications page as well. 

For more information, see Configuring local users on page 286. 

# Adding remote FortiGate users for FIC service

Your can use the following commands to configure FortiGate wildcard LDAP users to use FortiIdentity Cloud for MFA: 

```txt
config user ldap edit "EngLDAP" set server "xxx.xx.xxx.xx" set cnid "uid" set dn "dc=srv,dc=world" set type regular set two-factor fortitoken-cloud set username "cn=Manager,dc=srv,dc=world" set password ENC Lwdyb+/k6e4TtSk070t0DAczAcbgEGKohA== next end 
```

Wildcard LDAP users are those of a remote LDAP server user group, whose user configuration is unknown to FortiGate. Each end-user should have the following attributes configured on the LDAP server: 

l mail: user_email_address (e.g., mail: user1@abc.com) 

l mobile: user_phone_number (e.g., mobile: +14080123456) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/dde738e8357c5d2f3276f8cb94d932728d03e9c9773c3a6c07751f8a8ea4cd96.jpg)


l In FortiOS, the "mail" attribute is mandatory and required of each user, while the "mobile" attribute is optional. 

l FIC requires that the phone number be in the format of " $^ +$ (country_code) (areacode_number)". 

l All end-users under the “dn” on LDAP server are synchronized to FIC, which could be a large number. Setting “dn” to a proper level of the LDAP directory can manage the number of users who have FIC enabled. 

See Configuring wildcard LDAP users for FIC service on page 287 for more information. 

# Getting started—FAC-FIC users

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/afa08cc51046f01aaf9445ec5f10982b6dd7d7c36ce86b7e13f6f8b3a9d1f60f.jpg)


l Tasks such as creating FAC users and enabling them for FIC service can and must be performed on the FAC GUI only; no FAC Console commands are available for such operations. 

l FIC supports token activation via SMS and synchronization of mobile numbers for end-users with FortiAuthenticator as the application. For FortiAuthenticator and FIC compatibility, refer to Compatible Fortinet applications on page 40. 

l FIC supports OTP via email or SMS as an MFA method for end users with FAC as an application, as long as the realm associated with the FAC (or end-user) MFA method is provisioned properly. 

If you use FAC as an authentication client of FIC, you can complete the following steps to get started with FIC: 

1. Registering your FIC subscription on page 31. 

2. Upgrading FortiAuthenticator OS on page 32. 

3. Logging into the FortiIdentity Cloud portal on page 32. 

4. Activating FAC for FIC service on page 32. 

5. Adding an admin user for FIC service on page 33. 

6. Adding a local user for FIC service on page 33. 

7. Enabling FIC service for remote users on page 34 

# Registering your FIC subscription

Upon purchasing your FIC service subscription, you'll receive via email a license certificate (a .PDF file) with a registration code in it. Your first step is to register your FIC subscription on FortiCloud. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/dfdd69e4b5b033f6bf2b833f7faf8289f8efe678b80c4abf6c47a0d1192937e9.jpg)


Be sure to register your FIC subscription to the same FortiCloud (FC) account where your FortiAuthenticator (FAC) is registered. 

# To register your FIC subscription:

1. Have your FIC license certificate ready. 

2. Launch your web browser. 

3. Log into FortiCloud at https://support.fortinet.com/ with your FortiCloud username and password. 

4. On the FortiCloud banner across the top of the page, click Services to open the drop-down menu. 

5. Click Asset Management. 

6. From the side menu, click Register Product. 

7. Follow the prompts onscreen to complete the registration. 

# Upgrading FortiAuthenticator OS

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/4a305830a994a7256dfdad04fc1212d3a9f45a9e4378830a7f60ef24b22f8686.jpg)


FortiIdentity Cloud requires FortiAuthenticator (FAC) version 6.4.x, 6.5.x, or 6.6.x. Be sure to upgrade your FortiAuthenticator to a supported version, if needed. 

# To upgrade your FAC OS:

1. Log into your FAC device. 

2. From the menu (on the left), click System>Firmware. 

3. Click Browse to browse for FAC version 6.4.x, 6.5.x, or 6.6.x. 

4. Follow the instructions onscreen to complete upgrading your FAC OS on the device. 

# Logging into the FortiIdentity Cloud portal

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/f80ad5dae1ebbd26879405009d7f7da1579cff70600db0c3aa1c8d308392e91f.jpg)


All FortiCloud (FC) registered users can access the FIC portal. If your organization has multiple FIC accounts, you'll see a list of your FIC accounts after you sign in on FortiCloud. You can then select an account to open it on the FIC portal. During a session, you can switch from one account to another using the Account drop-down menu at the bottom of the main menu. 

Access to FIC is managed by FortiCloud SSO authentication via FortiAuthenticator (FAC). Upon receiving your login request, the system redirects you to FortiCloud which is the FortiCloud (FC) SSO page. From there, you must use your FC master account username and password to log in. After authenticating your identity using multi-factor authentication (MFA), the system grants you access to the FIC portal. 

# To log in to the FIC portal:

1. Open your web browser, point to https//fic.fortinet.com, and press the Enter key on your keyboard. 

2. In the upper-right corner of the page, click LOGIN. 

3. Enter your FC master account username and password, and press LOGIN. Once you've logged in, the FortiIdentity Cloud landing page opens, showing your FIC account (or a list of accounts if your organization has multiple FIC accounts). 

4. Click your account or one of your accounts to open it. The FIC Dashboard page opens. 

# Activating FAC for FIC service

In order for your FortiAuthenticator (FAC) users to take advantage of the MFA feature provided by FortiIdentity Cloud, you must make sure that FIC service is enabled on your FAC devices. 

By default, FIC service is enabled on FAC. If, for some reason, FIC is not enabled on the FAC, you must manually enable it to proceed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/479d521bff4be1b88761a0f1c3548e70b88d416d887a86543ac7128ec6e98f60.jpg)


Only the FAC admin user can activate FIC service on FAC devices. 

# Adding an admin user for FIC service

You may add an FAC admin user for FIC service using the following procedures: 

1. From the FAC menu, click Authentication>User Management>Local Users. 

2. From the top of the page, click Create New. 

3. Specify a unique username. 

4. For Role, select the Administrator radio button. 

5. Click Full permission to enable it. 

6. Click OK.The page refreshes. 

7. On the Edit User page (depending on your FAC version), select One-Time Password (OTP) authentication > FortiToken $>$ Choose Hardware or Mobile $>$ Choose Default, Email or SMS if Mobile was chosen. 

8. Click User Information. 

9. Enter the user's email address or SMS information as needed based on the option you chose earlier. 

10. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/4e258bccd96c7f5eb13eb4b79eb6ff534f8f65e3bff712587d447bcc07d0259b.jpg)


Names of FIC users created on FAC show up on the FIC GUI and in email notifications with some unwanted characters in corner brackets before and after them. 

# Adding a local user for FIC service

Once you are sure that your FIC service is enabled on your FAC device, you can create local FAC users and enable them for FIC service using the following procedures: 

1. From the FAC menu, click Authentication>User Management>Local Users. 

2. From the top of the page, click Create New. 

3. Specify a unique username. 

4. For Role, select the User radio button. 

5. Click OK. 

6. On the Edit User page (depending on your FAC version), select One-Time Password (OTP) authentication > FortiToken $>$ Choose Hardware or Mobile $>$ Choose Default, Email or SMS if Mobile was chosen. 

7. Click User Information. 

8. Enter the user's first name and last name. 

9. Enter the user's email address or SMS information as needed based on the option you chose earlier. 

10. Click OK. 

Once a user is created on FAC, information about the user automatically appears on the Users page of the FIC portal. If the user is the first user of the FAC that you've added for FIC service, the FAC device appears on the applications page as well. 

FAC supports local and remote users. FAC remote users are those imported into FAC form an LDAP/AD or RADIUS server. They are stored in FAC without their passwords (which are still kept in the remote directory). Such imported users are stored in FAC as Remote Users, and are unique per directory. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/74e8c603f39ad3aa78bbd3e06aa5765cc79938343c6fe462cc5f8982e0b27fd9.jpg)


Names of FIC users created on FAC show up on the FIC GUI and in email notifications with some unwanted characters in corner brackets before and/or after them. 

# Enabling FIC service for remote users

If you already have some remote users configured, you can also enable FIC service for those remote users (e.g., remote LDAP, RADIUS and SAML users). 

For more detailed configuration instructions regarding remote servers and users, refer to the FAC cookbook https://docs.fortinet.com/document/fortiauthenticator/6.4.0/cookbook. 

1. From the FAC menu, click Authentication>User Management>Remote Users. 

2. On the top right, select the type of user (e.g., LDAP, RADIUS, SAML, etc.). 

3. Click in the row of the user you wish to edit. 

4. On the Edit User page (depending on your FAC version), select One-Time Password (OTP) authentication > FortiToken $>$ Choose Hardware or Mobile $>$ Choose Default, Email or SMS if Mobile was chosen. 

5. Click User Information. 

6. Enter the user's email address or SMS information as needed based on the option you chose earlier. 

7. Click OK. 

# Main features

# FortiCloud SSO

Integration with FortiCloud provides unified single sign-on (SSO) access to all your Fortinet cloud service offerings. 

# Free trial licenses

FIC offers a 30-day free trial license which can support up to five FIC end users and five realms for FortiCloud accounts. (SMS messages are not included.) 

# Time-based annual subscriptions

FIC offers time-based subscriptions that are stackable and co-termed, giving you the flexibility to scale up your FIC MFA service with ease. 

# Authentication and Management logs

FIC provides comprehensive authentication and management logs to keep you informed of all authentication and management events that have happened in your account. 

# Global administrator and sub-admin support

FIC now enables the global admin to create sub-admin accounts to better allocate and manage resources across all the accounts under management. 

# Access to all accounts by admin users

Global admins are able to access all FIC accounts belonging to their organization, choose which of their accounts to open upon login, and switch to any of their other accounts during the session. 

# Realm support

FIC enables admin users to create realms to effectively allocate resources and better manage end users. 

# Multi-factor authentication (MFA) for FGT and FAC devices

FIC provides a cloud-based MFA solution for all your Fortinet products, such as FortiGate (FGT) and FortiAuthenticator (FAC), and third-party web apps as applications. 

# Integration with FOS

FIC works seamlessly with FortiOS (FOS). For more information, refer to Compatible Fortinet applications on page 40. 

# Support for MFA bypass and new token request

FIC admin users can allow end uses to bypass MFA and request new tokens on behalf of end users easily from the GUI. 

# Automatic lockout of users for excessive MFA failures

FIC automatically locks out end users when they have breached their specified MFA failure threshold, ensuring security and integrity of your account. 

# Temporary token

You can enable your end users to use temporary tokens for MFA authentication when they do not have their authentication devices with them, while leaving their existing authentication methods intact. If an end user forgets to carry his/her FTM device around and needs to log into the firewall or SSLVPN using MFA, you can enable the temporary token for the user and set the expiration time. The user can log into the firewall or SSL VPN using the temporary token until it expires. The user can get temporary tokens by email or SMS. 

# Disabling MFA after account disabled

FortiIdentity Cloud can enable existing users in disabled accounts to bypass MFA. There have been many customer cases when users are locked out due to expired licenses or exceeded quotas. With this feature, you are able to delete users by performing a user sync or delete a particular user. In the portal, you are able to change user settings, including bypass MFA. After MFA is bypassed, auth requests should succeed. 

# Secure, cross-platform token transfer

You can securely transfer your FIC and third-party tokens between iOS and Android devices using the FortiToken Mobile (FTM) app. 

# Support for remote FortiGate users

You can configure FortiGate wildcard LDAP users to use FIC for MFA. 

# Auto log-out

FIC automatically logs out a user if the GUI has been idle for more than ten minutes, safeguarding the security and integrity of your asset on FIC. 

# Real-time usage statistics

You can view daily, monthly, and current usage data easily from the GUI. 

# Support for HA clusters

FIC supports FGT and FAC HA cluster configuration. You can add or remove auth devices to or from the FIC portal. You can view your FGT and FAC devices in any cluster from the applications page. 

# Support for custom logo

You can upload custom logo images to replace the default Fortinet banner at the bottom of the FTM app on your end users' mobile devices. 

# Support for multiple MFA options

FIC offers four MFA methods —FTM (FortiToken Mobile), email, SMS, and FTK (FortiToken, which is a hardware token). 

# Auto-alias by email

Many FIC end-users have different usernames in different applications and different domains. For the same token, a single FIC user may have different usernames in different FIC applications. FIC now allows for different usernames to be attributed to the same user (i.e., same person) so that only one token (FTM or FTK) needs to be assigned to that same user. It does this by providing an Auto-alias by Email option, which, once turned on, enables FIC to automatically put usernames into an alias if they use the same email address. 

# Realm-based user quota

Global admins can allocate user quota by realm to effectively manage their assets and end users. 

If you are a Managed Security Service Provider (MSSP), you can split out your user quota to sub-accounts. Subaccount holders can create their own passwords and have their private login portal. They can use MFA, bypass, block, and realm configurations to manage their own end users. An MSSP can manage all their sub-accounts from the FortiIdentity Cloud portal. 

# Export of logs in .CSV

You can export FIC authentication and management logs in .CSV format for record-keeping and sharing. 

# SMS usage

The SMS Log page enables you to view your SMS usage. 

# Device ownership transfer

You can transfer device ownership with or without device data. 

# Replay protection

You have three (high, medium, and low) levels of MFA replay protection to choose from when configuring realm settings. 

# Effective end-user management

You can effectively monitor and manage your end users from the FIC portal. 

# Support for pagination

Pagination enables you to limit the number of records returned in each API request. This ensures that the system can respond to API requests faster, and present information in a more organized and user-friendly manner. For more information, refer to the FortiIdentity Cloud API. 

# SMS usage restriction

This mechanism prevents users from using FIC's SMS function if the destination is a restricted country by law. Once implemented, FIC will automatically pop up a message on its GUI, informing users of the restriction when it detects the SMS messages that are being sent to a restricted country. 

# IdP Proxy

Identity Provider Proxy (IdP) combines the capability of IdP and Service Provider (SP) in one. With FortiIdentity Cloud providing the SAML and OIDC interface, applications can be part of the FIC SaaS service and take full advantage of the existing SSO protocol to integrate with not only the Forti-ecosystem, but third-party applications and IdPs as well. 

# Passkeys

FIC supports passkeys using Webauth, which is a core component of FIDO Alliance’s FIDO2 set of specifications. The web-based API allows websites to update their login pages to add FIDO-based authentication on supported browsers and platforms. This enables end users to leverage common devices to easily authenticate to online services in both mobile and desktop environments. 

# SCIM

SCIM provides a standardized, secure methodology for exchanging information between IT systems. It ensures interoperability across domains without expensive custom integrations. SCIM auto-provisioning can free up valuable IT resources for critical tasks while boosting productivity across the entire organization. 

# Migrate FTM tokens from FortiGate and FortiAuthenticator

FortiGate and FortiAuthenticator (FAC) administrators can migrate their FTM tokens to FIC. Upon completion of migration, FIC automatically generates a one-year free transfer license for the migrated account to cover the number of end users corresponding to the total number of FTM tokens that have been transferred. For more information, visit Migrate FTM tokens to FortiIdentity Cloud. 

# Batch-add User

This features enables admin users to batch-add end-users from different realms manually or by importing enduser information in .cvs files. 

# User group

This feature enables admin users to set up authorization groups of users, grant different access rights to users by user group. 

# Integration with Microsoft Entra ID

FIC now can be configured as an Entra MFA external authentication method (EAM) method provider. See Configuring FIC as Microsoft Entra external authentication service provider on page 70. 

# End-user Portals

This feature enables end users to update their profiles, phone numbers, and MFA methods and register FIDO tokens on their own based on the permissions granted by the administrator. See Managing End-User Portal on page 204. 

# FortiSASE VPN user SSO through FortiIdentity Cloud

Working in tandem with FortiClient, this feature enables customers to use FIC MFA to manage their FortiSASE VPN users SSO. See Configuring FIC as the IdP proxy for FortiSASE on page 77. 

# Allow end users to use additional MFA methods

This feature enables end users to use MFA methods other than the default set in their realm to authenticate, especially when they are unable to access or use the default MFA method, for example, mobile phones. If email is chosen as an additional MFA method, FIC will automatically switch from SMS to email when SMS service becomes unavailable (for instance, due to no or inadequate SMS quota or geographical limitation or restrictions). See . 

# Support for Local IdP

FortiIdentity Cloud's local IdP feature enables end users to log into their End-user Portal and applications using their user username and password local to FortiIdentity Cloud rather than any external identity provider, such as Google, Azure, etc. 

# Support for OIDC Provider

FortiIdentity Cloud can be configured as an OpenID Provider (OP) for authenticating users and issuing tokens to a Relying Party (RP). When configured in tandem with its local IdP, FIC can be the authentication source and provide end-to-end OP functionality. For more information, see FortiIdentity Cloud as OIDC provider on page 81. 

# Allow rooted device

This features enables administrators to effectively manage rooted devices in their environment. For more information, see General settings on page 264. 

# Support for subdomain for End-user Portal

This feature enables you to create the End-user Portal using your custom URL rather than the URL generated by FortiIdentity Cloud. For more information, see Configuring End-User Portal on page 204. 

# Compatibility

l Compatible Fortinet applications on page 40 

l Supported browsers on page 41 

# Compatible Fortinet applications

FortiIdentity Cloud 26.1 works in tandem with the following Fortinet applications: 

<table><tr><td>Fortinet Application</td><td>Application Version</td></tr><tr><td>FortiOS</td><td>• 7.2.0 or later
• 7.4.0 or later
• 7.6.0 or later</td></tr><tr><td>FortiClient for Windows</td><td>• 7.2.0 or later</td></tr><tr><td>FortiClient for MacOS</td><td>• 7.2.0 or later</td></tr><tr><td>FortiClient for Linux</td><td>• 7.2.0 or later</td></tr><tr><td>FortiAuthenticationator</td><td>• 6.4.0 or later
• 6.5.0 or later
• 6.6.0 or later</td></tr><tr><td>FortiSandbox</td><td>• 4.0.0 or later</td></tr><tr><td>FortiADC</td><td>• 7.2.1 or later
• 7.4.0 or later
• 7.6.0 or later</td></tr><tr><td>FortiManager</td><td>• 7.2.2 or later
• 7.4.0 or later
• 7.6.0 or later</td></tr><tr><td>FortiAnalyzer</td><td>• 7.2.2 or later
• 7.4.0 or later
• 7.6.0 or later</td></tr><tr><td>FortiPortal</td><td>• 7.2.0 or later
• 7.4.0 or later</td></tr><tr><td>FortiPAM</td><td>• 1.2.0 or later
• 1.3.0 or later
• 1.4.0 or later</td></tr><tr><td></td><td>• 1.6.0 or later</td></tr><tr><td>FortiToken Mobile for iOS</td><td>• 5.6.0 or later</td></tr><tr><td>FortiToken Mobile for Android</td><td>• 5.5.0 or later</td></tr><tr><td>FortiToken Mobile for Windows</td><td>• 5.1.0 or later</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/a4aac89ee4c9a8c4d18950544de83854c3f585004882ef38da10b87e974e4175.jpg)


l Using IPsec with FortiClient as a SAML application with FIC is not supported on FortiClient versions 7.2 and earlier. 

# Supported browsers

FortiIdentity Cloud supports the latest versions of the following web browsers: 

l Google Chrome 

l Mozilla Firefox 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/fa4d23d41b212dfe826ae3ab90e555917d78193cfe11ba1df4adb018597cdfca.jpg)


Other web browsers may work as well, but have not been rigorously tested. 

# Important notes

This section discusses some important notes regarding the use of FIC. 

l Trial account API request limit on page 42 

l The same token for the same user on multiple applications on page 42 

l A single FIC user in multiple applications on page 43 

l Admin accounts and realms on page 43 

l Supported OTP hard tokens on page 44 

l Supported FIDO security key on page 44 

l No SMS MFA with FAC as LDAP server on page 44 

l FAC users' name issues on FIC GUI on page 44 

l How to use FortiClient on page 44 

l Enabling/Disabling FIC end-users on FortiGate on page 47 

l Account disablement and closure on page 47 

# Trial account API request limit

FIC offers limited access to its REST APIs for its trial customers. Trial customers can test out FIC's Web application APIs and IdP-related APIs for free as long as they abide by the following restrictions: 

l Each trial account can make up to 60 API requests with a 5-minute period. 

l Any request exceeding the aforementioned limit will be rejected. In such a case, the user will get a "429 Too Many Requests HTTP" error, along with the message "Trial request limit exceeded. Please retry after 5 minutes." 

l Trial users who exceed 240 API requests within a 5-minute period risk having their accounts disabled altogether. 

# The same token for the same user on multiple applications

FortiIdentity Cloud allows the same end-user created on two or more applications to use the same FortiToken Mobile (FTM) or FortiToken (FTK) token for its services, as long as: 

l The applications are FIC-supported apps, such as Fortinet products or third-party Web apps. 

l The applications are assigned to the same realm in FortiIdentity Cloud. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/e889df047aca20edf0a1c45cb334875e152f741f3abe75314377bd2cc0f84b37.jpg)


The same end-user created on the applications can be of different usernames. For more detailed information, see A single FIC user in multiple applications on page 43. 

# A single FIC user in multiple applications

A given FIC end-user can be in two or more applications (FGT and/or FAC devices), resulting in the so-called "asingle-user-in-multiple-appications" situation. For example, User-1 can be in FGT-1 and FGT-2. An FIC admin user is able to see all applications (FGTs) for a given end-user on the FIC portal. 

You must keep the following two important points in mind when handling such a situation: 

(1) When you disable (remove) User-1 from FGT-1, it still exists in FGT-2. As a result, User-1 still remains in FIC. The only way to remove User-1 from FIC is to remove it from both FGT-1 and FGT-2. 

(2) Suppose you have enabled User-1 for FIC in FGT-1 and FGT-2, and User-1 has a token from FIC. You disable User-1 in FGT-1, but leave it still enabled in FGT-2 so that it still exists in FIC. Later on, if you enable User-1 again without assigning a new FIC token to it, User-1 will continue to use the same FIC token that it has used before. Now suppose, instead of enabling User-1 again in FGT-1, you assign SMS from FGT-1 (an FGT internal feature that is not available in FIC) as the MFA method for User-1. This is what is going to happen: If User-1 attempts to log into FGT-1, the user will get an SMS from FGT-1; but if User-1 attempts to log into FGT-2, the user will have to use the FIC token. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/362e47994db039bf54c3c04f3136a3e30337a0b770895e99ae00581f94918118.jpg)


FortiIdentity Cloud uses the multi-realm concept. As a result, two identical end-users can co-exist on two different applications assigned to two different realms. 

# Admin accounts and realms

The FIC account of a customer organization that has logged into the FIC portal first and/or your primary account in FortiCloud will be automatically assigned the FIC global admin role; all accounts under your FortiCloud primary account will be assigned the sub-admin role by default, with no realm assigned (including the default realm) to them, and therefore will not be able to see any FIC data. The global admin must create admin groups and map the sub-admins with realms in order for them to view and manage realm resources. 

For more information on how to create admin groups and grant permissions to sub-admins, see Managing admin groups on page 112. 

# Supported OTP hard tokens

FortiIdentity Cloud supports FortiToken (FTK) FTK-200B and FTK-210 OTP hard tokens only. The FTK-200CD tokens (with token serial number prefix FTK-211) are NOT supported. 

# Supported FIDO security key

FortiToken 410 (FTK-410) is required for use with Passkey. For more information about FTK-410, visit FortiToken 410. 

# No SMS MFA with FAC as LDAP server

FortiIdentity Cloud (FIC) does not support SMS MFA authentication for end users configured on FortiAuthenticator as a native LDAP server, because a FortiAuthenticator native LDAP server does not allow FIC to query users' phone numbers. 

# FAC users' name issues on FIC GUI

Names of FIC end-users created on FortiAuthenticator (FAC) earlier than v.6.6.0 show up with prefixed and suffixed characters in corner brackets on the FIC GUI and in email notifications. This is because FAC differentiates the same username populated by multiple user sources to FAC. To remove the prefix and the suffix from a FAC username, select the FAC username and click the Hide Full FAC username’button. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/2443b0f8d63fe4b19c5ca9af483945613d9d976177c8ba96c7404bdbaf0cbda9.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/9005142b6bb78801626d673f493bc9a19bd27b72611ee6d24e4ce871bbc28320.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/65a0a7d9add97d9541f0d24b99fd089ea43fa4a77f9533f0246200ecbe20f42b.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/73323ab82b88e091c69bfca6217cc65ab51e9322becd261d8da4f97f4763fd6e.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/6208951f1351634f320a7c5f3c161482de45786c1a581cffbd2dc2bd693cd4a1.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/5d069636ee3cb24fa4f74f6f1929b6064c7bb4998429121dbb38df2d79e4ec6c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/dbc79ce8507ba76d907a5b61b3f145cbfa934786b5a1ef47a2d491f4c516493f.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/cd94023915656ba9a0146f8e7e0e0c44af5edc02a5a67413e16f3e4c7c1b25a4.jpg)


Hide Full FAC Username 

# How to use FortiClient

FortiIdentity Cloud supports FortiClient for both auto push and manual OTP. To use FortiClient with FortiIdentity Cloud, you must make sure that Notificationis enabled on the FortiToken Mobile app on your mobile device. For 

auto push, you must also ensure that Enable push is selected in Settings>Realm>FTM on the FortiIdentity Cloud portal. 

# Use auto push

Upon entering your username and password, do the following: 

1. On FortiClient, log in with your username and password. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/6c47392682af3317f581e1f525cc92f5db2b164388a3052749a549388b1c8165.jpg)


VPN Name 

Username 

Password 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/02d0d4b7321ed5932ce1ae2d53d936dc695aec53dea0e531a16eacbbc41c34f3.jpg)


Connect 

# 2. On your mobile device, press Approve.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/70cfac3074132be8ae653af23985e2fd8a12428756e1b60735ce292cdb3382dc.jpg)



3. Wait for FortiClient to complete the remote access login.


# Use OTP

Upon entering your username and password, do the following: 

1. In the Token window on FortiClient, enter the OTP obtained from your mobile device, and click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/9245d43bb9617efd12c06513c3b5447f9ca5fb6bdd0fdc6feb379dc834f646ea.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/5fce51aad62e33fa12d990dc042fd5622bcd4c9521cff3e246b7cb74299357b6.jpg)



Enter token code or no code to send a notification to your FortiToken Mobile


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/40395f59a17f2037cdc23159f1e091dd7f63ba92cf3990b4d3fa7b444d92bb82.jpg)


2. Wait for FortiClient to complete the remote access login. 

# Enabling/Disabling FIC end-users on FortiGate

If you have end-users with FortiIdentity Cloud for 2FA enabled on a FortiGate, they will remain on the FIC portal if you disable them on the FortiGate because FIC keeps a record of its end users regardless of the their status on FGT. If you want to remove the end users from the FIC portal, you must do one of the following: 

l Delete the end users from the FGT. 

l Revoke the tokens from the end users. 

l Delete the end users from the FIC portal (Note: This method does not delete the end users on the FGT, so it is best to delete them from the FGT.) 

# Account disablement and closure

FortiIdentity Cloud will disable an account 30 days after its license has expired, and close the account 90 days after it has been disabled. Before disabling or closing the account, FIC will send out email notifications to the customer 30,14, and 1 day(s) in advance about the pending account expiration or closure. To avoid service 

interruption, it is your responsibility to ensure that your account is in good status, and renew your license before it expires. 

# FortiToken Mobile

FTM is an OATH-compliant, event- and time-based, one-time password (OTP) generator application for mobile devices. It generates OTP codes on your mobile device without the need for a physical token. It allows you to install Fortinet tokens and third-party tokens, including tokens for multi-factor authentication used by Dropbox, Google Authenticator, Amazon, Facebook, Microsoft, Yahoo, Snapchat, PayPal, eBay, and LastPass. 

This section covers the following topics: 

l Supported FortiToken Mobile apps on page 49. 

l Activating FTM tokens on page 50. 

l Activating third-party tokens on page 50. 

l Using FTM tokens on page 50. 

# Supported FortiToken Mobile apps

FIC supports FTM for mobile devices running on the latest versions of Apple iOS or Google Android, as described in the following table. 

<table><tr><td>FTM app</td><td>Supported mobile OS</td><td>Supported devices</td></tr><tr><td>FortiToken Mobile for iOS 5.6.0 or later</td><td>Apple iOS 12 and later</td><td>iPhone and iPad</td></tr><tr><td>FortiToken Mobile for Android 5.5.0 or later</td><td>Google Android 10 and later</td><td>Android phone and tablet</td></tr><tr><td>FortiToken Mobile for Windows 5.1.0 or later</td><td>Windows 10 version 14393.0 or higher</td><td>Windows PC, tablet, and phone</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/f2cafc80be5a977db65b5ef2a0f3b14c83b2f5f82eda9665bcc3e1a19c460b3c.jpg)


You can download and install the app directly onto your Apple iOS or Google Android devices. No cellular network is required. If you do not have cellular service, use your WiFi access instead. 

# To get FTM for iOS:

1. Start your iOS device. 

2. Go to App Store. 

3. Search for FortiToken Mobile. 

4. Download and install the app. 

# To get FTM for Android:

1. Start your Android device. 

2. Go to Google Play. 

3. Search for FortiToken Mobile. 

4. Download and install the app. 

# To get FTM for Windows:

1. Start your Windows device. 

2. Go to Microsoft Store. 

3. Search for FortiToken Windows. 

4. Download and install the app. 

# Activating FTM tokens

After your system administrator assigns you a token, you receive a notification with an activation code via SMS or email depending on the option your system administrator has chosen. 

You must activate your token by the expiration date. Otherwise, you will have to contact your system administrator for the token to be reassigned for activation. 

For more information, refer to Activating FortiToken Mobile on a mobile phone. 

# Activating third-party tokens

The steps for activating a third-party token are the same as those for activating a Fortinet token. Depending on the token vendor, you may be able to activate the token by scanning the QR code as well. 

Please refer to our REST API QuickStart Guide for more information on how to create a third-party user https://docs.fortinet.com/document/fortiidentity-cloud/latest/rest-api/698584/get-access-token-and-createusers-from-web-apps. 

# Using FTM tokens

Upon opening the FTM app on your iPhone, your token will be visible on the app's home screen. The token is a 6-digit OTP which updates dynamically every 30 seconds. 

If you have multiple tokens installed, they all show up on the home screen. 

# To use an FTM token:

1. From your iPhone, start the FortiToken Mobile app. 

2. On the home screen, press and hold on an OTP code, and tap Copy. 

3. From your iPhone, start FIC. 

4. Log in with your username and password. 

5. Paste the OTP code when prompted. 

You should be able to log into FIC after you pass the MFA process. 

For more information on FTM Push with CLI configuration for FortiGate, refer to: 

https://docs.fortinet.com/document/fortigate/7.2.4/administration-guide/927108/fortitoken-mobile-push. 

# Use cases

l One Token shared by different applications on page 52 

l Changing separate tokens to a single token on page 53 

l Independent token on page 54 

l Auto-Alias features—using the same email address on page 55 

l Splitting user quota among different realms on page 57 

l FIC account lockout (2FA) on page 61 

l Managing access to FIC on page 62 

l Controlling risky conditions on page 63 

l Synchronizing LDAP remote users in wildcard user group from FortiGate on page 65 

l Transferring devices on FIC on page 210 

l ZTNA HTTPS access proxy with FIC MFA on page 68 

l Adding FIC MFA to remote access IPsec VPN on page 68 

l Configuring FIC as Microsoft Entra external authentication service provider on page 70 

l MFA authentication context handling on page 76 

l Configuring FIC as the IdP proxy for FortiSASE on page 77 

l FortiIdentity Cloud as OIDC provider on page 81 

# One Token shared by different applications

You can share the same token used by one end-user with different applications. A single end-user can be defined by the same username on different applications but in the same realm or the same email address on different applications. If multi-realm mode is enabled, the newly registered application will be assigned to a new realm; if multi-realm mode is disabled, the newly registered application will only be assigned to the “default” realm. 

For example, if you have one user named “user1” with FIC MFA on FGT, you need to create a new user named “user1” with FIC MFA on FAC, “user1” can share the first token without allocating a new token for the “user1” on FAC if the application for FGT and FAC are under the same realm on FIC. Having the same user name is the default condition for sharing the same token between different applications on FIC. The same email address can be set for token-sharing from FIC as well. 

This use case also applies when you have the same auth device but the auth device serial number is changed. If there are multiple users with FIC MFA on one application, but the application serial number is changed for any reason, the users can be synced to FIC with the new serial number under the same realm as the application with the preceding serial number. Then all users can keep the previous token without going through the re-activation process. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/70642485654f7e61b33a36705b8b7d8c9e650eb18a708371c1e679b2c5b8ec79.jpg)


If you are trying to add a new FortiGate and are having difficulties with getting the new FortiGate’s application(s) to show up, it may help to use the exec fortitoken-cloud update command in the CLI on the new FortiGate. 

1. Create a user “user1” in the application “client1”, which is assigned under the realm “realm1”. For more information, see https://docs.fortinet.com/document/fortiidentity-cloud/latest/admin-guide/367002/adda-local-user-for-FIC-service. 

2. Activate the token in FortiToken Mobile. 

3. Create a user with the same username “user1” in another application “client2”, which is also assigned under the same realm “realm1”. Note that if you are trying to assign the token on the FortiGate, there may be a warning message that says that you don’t have enough resources to add the new user. This is a false negative and you should still click “OK” after editing the user. 

4. The activated token will also be assigned to the newly created user in “client2” which can use MFA login. 

Once you have completed the steps above, the application count for the user should be higher than 1 and it should look like this: 

# Auth Client Count

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/0f261e0bc4fc3854db171e67846f8e84748dbc9c601ba56288bbadac323adb53.jpg)


And if you click the number, you should be able to see the details about the user having more applications under it: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/2534e516797d1107408def3568a66266ee22a2b7f2db9288579b3dabde0ef9bb.jpg)


# Changing separate tokens to a single token

When you change Multi-Realm Mode from enable to disable (Settings>Realm>Multi-Realm Mode), the same user in different client applications (even with different usernames) will use the same token. The following illustrates how switching Multi-Realm Mode from enable to disable will impact the behavior of FIC. 

1. FortiGate1 with the serial number "FG200ETK1990xxxx" and FortiGate2 with the serial number "FG300ETK1990xxxx" are registered under the FC account (fortinet_account@gmail.com). 

2. As long as the realm has enough resources, FIC will automatically create two realms: “FG200ETK1990xxxxroot” and “FG300ETK1990xxxx-root”, and FGT1 and FGT2 will be assigned to those two separate realms. 

3. In this case, a user created in FGT1 named “Jack Talyor” is assigned one token, and a user created in FGT2 named “Jack Talyor” is assigned another token. They are two separate users with the same username but use separate tokens. 

4. If you want to switch to one-token login mode (Users with the same username use one token only), you can move FGT1 and FGT2 to the same realm, for example, the “default” realm, from realms “FG200ETK1990xxxx-root” and “FG300ETK1990xxxx-root”. 

5. The users will be merged on the Users page, the two users named “Jack Taylor” will be merged into one “Jack Taylor” and the application count will increase to “2”. The same token will be shared by the two users named “Jack Taylor”. By default, the token will be kept for the application migrated to the “default” realm first, and the token for the user in the second migrated application will be removed. 

6. Right now, “Jack Taylor” will only need one token to log into the two FGT resources. 

7. Additionally, if you want to always use one-token login mode, you can navigate to Settings>Global and disable Multi-Realm Mode. You must also move all existing applications to the same realm, for example the “default” realm. 

8. After Step 7, the existing applications will use single token mode and newly assigned applications will also migrate to the “default” realm and use single token mode. 

# Independent token

When Multi-Realm Mode is enabled (Settings>Global>Multi-Realm Mode), newly registered applications will be assigned to new realms. This function is very convenient for admin users who are in Managed Security Service Provider (MSSP) business. 

1. FortiGate1 with serial number (FG200ETK1990xxxx) and FortiGate2 with serial number (FG300ETK1990xxxx) are registered under the same FC account. 

2. As long as the realm has enough resources, FIC will automatically create two realms: FG200ETK1990xxxxroot and FG300ETK1990xxxx-root, and FGT1 and FGT2 will be assigned to those two separate realms. 

3. In this case, a user created in FGT1 named “Jack Taylor” is assigned one token, and a user created in FGT2 named “Jack Taylor” is assigned another token. They are two separate users with the same username but use different tokens. 

4. If the two “Jack Taylors” exist in two realms, some events could be confusing. For example, if “Jack Taylor” is deleted from FGT1, the “Jack Taylor” still exists in FIC. This scenario looks like "Jack Taylor" has never been deleted on FGT1. In fact, the “Jack Taylor” is no longer in FGT1, but only exists in FGT2. 

5. Solution: Log into FGT2 and delete “Jack Taylor”. Then execute the console command “exec fortitokencloud sync” in FGT. This will remove the user “Jack Taylor” in FIC. After deleting the user in FGT2, assign application FGT1 and application FGT2 to the same realm, for example, the “default” realm. This will prevent the situation from happening. 

# Auto-Alias features—using the same email address

Many FIC end users with the same email address have different usernames in different applications and different domains. FIC allows for different usernames to be attributed to the same user (i.e., same person) so that only one token (FTM or FTK) needs to be assigned to that same user. It does this using its auto-alias by email option. 

Auto-alias by email is disabled by default, but you can enable it using the following procedures: 

1. Click Settings>Realm. 

2. Scroll down until you see the Auto-alias by Email option, and enable it. 

Once the Auto-alias by Email feature is enabled, all newly created usernames with the same email address are automatically set as an alias under the same username. The existing usernames with the same email address will not be grouped into an alias, but you can manually set up aliased users. See Managing users on page 103. 

It is important to note that aliased users must be in the same realm. Usernames with the same email address are still set as unique users if they are in different realms, even when the auto-alias feature is enabled. 

FIC also allows you to set up user aliases manually. In this way, the users are not required to have the same email. To enable this feature, just follow the steps below: 

1. Click User Management >Users. 

2. Select any number of users in the same realm. 

3. Click Add User Alias on the top of the page. 

4. Select the base username when prompted, and click Yes. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/4a047385e95ac1e587ffad471364f39bcf6cb7b5cda36b772ec26077fb6b79e2.jpg)


Once the user alias is formed, the base user’s username changes to boldfaced and the application Count will be increased based on how many users are selected in Step 2. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/bf387edef7571e865d01b7eb417f8a24677eca5fd0ec885067bd47eb87be8c69.jpg)


# testmigrate1

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/84cc8bf7a60a239d7531d50aa6ce2dcf877ef9840f55bbea786f9b7c9f5e8442.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/c9e3126fb0e17e84d69304b86afeb23c7745387fdc5380164a7baf8c87ec9eb9.jpg)


Email 

test@fortinet.com 

To remove the user aliases that have different email addresses: 

1. Find any user alias you want to remove, and click the number in the application Count column. 

2. Select any users you want to remove from the user alias group by clicking the checkbox. 

# Auth Client List for Use

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/51952c6f4fbca34a20cb1f4d892f01a38e0f70af0f21aa413943cbccb6dfe90d.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/115345e89bd1547b45e811c9707ed2338c83dbcc07955a5d86d764912c0ddac8.jpg)


testmigrate1 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/a6289003f5df32827d5381f8a1e4d2ebd0298203c646e3561cae7c2663fb5f35.jpg)


testmigrate5 

# 3. Click the Remove Alias button.

Rows per page: 10 

1-2 of 2 

Close 

Remove Alias 

To remove the user aliases that have the same email address, be sure to disable the Auto-alias by Email option first in the Settings>Realm page. Once the auto-alias feature is disabled, follow the same steps above to remove the user aliases. 

# Splitting user quota among different realms

FortiIdentity Cloud enables you to split out user quota among sub-accounts. Sub-accounts can also use functions like MFA, bypass, block, and realm configuration. This is the so-called “Managed Security Service Provider” capability. The host account holder can create sub-accounts and assign user quotas to the subaccounts. Each sub-account can create its own password and has its own private login portal. The account holder is the security service provider and can manage all of the sub-accounts on the FortiIdentity Cloud portal. 

# To create a sub-account:

1. Log in to fic.fortinet.com using the host account holder's credential. 

2. Click the username (email ) in the upper-right corner, and select My Account. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/8f8240175ee76562f67826ea428af6a6091693cb5d2729c36c20a0104eb0c30d.jpg)


3. The browser will be navigated to support.fortinet.com automatically. 

4. Click Manage User in the left sidebar to open the sub-users list. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/94273cd252f9c0e5a5a44b42d79b595bf645094af4374195c2355a50b5056427.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/ba62e9661d3bb8380ef694db6673ccb56e03fc0fa96150795153191a605a76bf.jpg)


5. In the upper-right corner of the sub-users list, click the (Add user button). 

6. Enter the sub-user client information, including Username, Email (Account ID), and Telephone. Additionally, enter some details, such as “purchased 10 user quotas”, in the Description field. 

7. Select Limit Access, which allows you (the host account holder) to assign specific devices (e.g., FortiGates) to this sub-user. 

8. Click Save. 

# Account

# 司Manage User

My Account (IAM version) 

# Add User

User Name:* 

Email (Account ID):* 

Confirm Email (Account ID):* 

Description: 

# Permissions

Customer Service 

√RMA/DOA 

√Technical Assistance 

√ Send renewal notices 

√Can create user 

Save 

9. The sub-user clients will receive an email, asking them to create their own login passwords for fic.fortinet.com. 

10. After the sub-users are created, the host account holder can assign resources to them, including user quotas, realms, and applications. For more details of assigning resources, see Managing admin groups on page 112. 

The following steps show how to use this feature: 

1. The host account holder creates a sub-user “subuser1” by using the provided client’s email. Clients can use their own email and password to log into fic.fortinet.com, and can see the user quota assigned to them by the host account holder. 

2. The host account holder can assign a user quota to a client in FIC: 

a. Navigate to User Management >Realms, and click Add Realm. 

b. Mouse over the newly created realm, and select Edit in the pop-up tool menu. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/fc374ed44ae114478a7cb925c3d1e59ecbbb2617771f0172f40cfbcd63fe6386.jpg)


c. Assign a user quota, and click Save. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/b7b15c5c23acb09404f9b956649f56f9078af7fb364820e08e8254c5e1510713.jpg)


3. The host account holder can assign the realms to a client in FIC: 

a. Navigate to Settings>Administrators, and click Add Admin Group. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/477f97a5f291ea76d60298ff73920c5a096249754992b1133ff10959f68c4698.jpg)


b. Edit the admin group by clicking the new group name. 

c. Assign to this group the sub-account in Admins in Group and the realm in Managed Realms which were created in Step 2, and click Apply. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/3b90de175b4ca7e69a1902cea7e50a5e0a17b8eaec67728ccb6189309c326556.jpg)


4. The host account holder can assign applications to the client by selecting Applications>FortiProducts. 

5. The client can see the users created by the host on the assigned FortiProduct, for example, FortiGate. 

# FIC account lockout (2FA)

You may find yourself unable to log in as an FortiGate (FGT) admin. For example, Jack is an FIC admin and manages two FortiGates: FGT1 and FGT2. He has enabled MFA for FGT admin login. When the FIC account is validated, everything is working fine. However, because he did not renew his license after receiving the account disablement email notification sent by FIC, Jack’s FIC account is disabled. In this situation, the MFA login function is blocked. Jack can’t log into the FGT admin portal to see users who are enabled for MFA login authentication. Jack is allowed to log into his FIC account and perform some limited activities, including enable bypass, setup bypass for users, and delete auth devices. 

1. Log into the FIC portal, fic.fortinet.com, navigate to Settings>Realm, find the realm which contains the users for whom Jack wants to set up bypass, select Enable Bypass, and click Apply Changes. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/07758bce6776f11bc1eeb9fefa5d82a161d339dd1bc99c30a43ab68daedd5a74.jpg)


2. Navigate to User Management $>$ Users, find the FGT admin user, click Edit, and click bypass in the Status row. 

3. Now, the FGT admin is not required to use MFA to log into FIC anymore. Jack can log into the FGT admin portal and remove the FIC setup in the admin user until he renews the license. 

# Managing access to FIC

As an FIC global administrator, you can view your associated sub-accounts and assign realms to different admin groups for better realm management. For example, you can manage your headquarter's realm and several realms assigned to your local branches. You can create one sub-account for each of your branch administrators and each admin group, and then assign realms to each admin group. 

1. Log into the global administrator account or the first sub-admin account under the global administrator account. Note: Only a global administrator or the first sub-admin can edit the Administrators' page. 

2. Click User Management $>$ Administrators, identify the group of interest and mouse over it. 

3. From the pop-up tool menu, click Edit. 

4. To change the group name, highlight the Group Name and type a new name over it. 

5. To modify the description of the group, highlight the Group Description, and type a new one over it. 

6. To add more sub-admins to the group, click Manage Admin, and select the admins of interest, and click Apply. 

7. To delete a sub-admin, identify the sub-admin and click the Delete icon. 

8. To add more realms to the group, click Manage Realm, select the realms of interest, and click Apply. 

9. To delete a realm, identify the realm and click the Delete icon. 

# Controlling risky conditions

# Adaptive Authentication

You can bypass OTP verification of MFA under certain “safer” conditions and deny such attempts under some otherwise “risky” conditions. You can pre-configure OTP verification of MFA based on trusted subnet/geolocation and time of day/day of week. For more details about how to configure it, go to Adaptive authentication on page 275. 

# Creating adaptive authentication policy

1. Click Settings>Adaptive Auth>Policies. 

2. Click Add Policy. 

3. Make the desired entries and/or selections. 

4. Click Apply. 

# Creating adaptive authentication profile

1. Click Settings>Adaptive Auth $>$ Profiles. 

2. Click Add Profile. 

3. Make the desired entries and/or selections. 

4. Click Apply. 

# Applying adaptive authentication profile to an application

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/3210bd0056a545c5aeb202a075630733bd80b334aeb004d877c83bac8544377a.jpg)


1. Click Applications $>$ FortiProducts. 

2. Locate the application of interest, and click Edit in the pop-up tool menu. 

3. Select an adaptive auth profile. 

4. Click Apply. 

# Applying adaptive authentication profile to a realm

1. Click Settings $>$ Realm $>$ General. 

2. Scroll down to Adaptive Auth Profile, and select a profile. 

3. Click Apply Changes. 

# Last login

The Last Login feature enables you to let end-users use trusted IPs or subnets to log in by bypassing the MFA requirement within a specified time period. 

# Enabling the Last Login feature in Adaptive Auth Policy

1. Click Settings $>$ Adaptive Auth $>$ Policies. 

2. Specify a unique name. 

3. For Action, select Bypass MFA 

4. For Filters, select Subnet Filter. 

5. In the Subnets field, enter the IP address or subnet, and click the $^ +$ sign. (Note: The IP or Subnet must be supported by the FortiProduct). 

6. Click Last Login and specify a reasonable MFA Interval time period. (Note: The range of this period is from 1 to 72 hours.) 

7. Select a schedule configuration set in the Schedule section. 

8. Click Apply. 

9. Add the newly created policy to a profile and select the same action, i.e., Bypass MFA. 

10. Apply the newly created profile to any applications (including FortiProducts and Web Apps) and any realms whose users are going to use those trusted IPs or Subnets. 

# Impossible travel

The Impossible Travel feature enables FIC to detect and block suspicious login attempts. Upon detecting a login request coming far away from the normal geographical location, for example, a login request from Russia for a device used by an employee who is based in the United States, FIC will block it. Using this feature, FIC can effectively identify suspicious sign-in attempts based on the distance and time elapsed between two subsequent user sign-in attempts. The feature works with IP addresses in the format that FortiProducts support. 

# Enabling the Impossible Travel feature in Adaptive Authentication policy:

1. Click Adaptive Auth $>$ Policy $>$ Add Policy. 

2. Enter a unique policy name. 

3. For Actions, select Enforce MFA/Block. 

4. Select Location Filter. 

5. Select the country or countries. 

6. Click Impossible Travel. 

7. Select a schedule configuration in the Schedule section. 

8. Click Apply. 

9. Add the policy to any profile. Be sure to select the same action, i.e., Enforce MFA/Block. 

10. Apply the profile to any applications (including FortiProducts and Web Apps) and any Realms whose users are going to log in from those locations. 

# Synchronizing LDAP remote users in wildcard user group from FortiGate

LDAP is commonly used in user management. FortiIdentity Cloud supports different types of LDAP, including ADLDAP, Open LDAP, etc. In FortiGate, for example, you can set up a filter to manage a group of users that have the same attributes, such as the same organization, department, or role. 

Group filters can be used to reduce the number of the Active Directory users returned, and only synchronize the users who meet the group filter criteria. 

# User case

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/a925eb2a5e72e0bb398057f17f7acfd97ca5b4ec822aab0bc818458e7aff8b4d.jpg)


This feature is supported on FortiGate devices running on FOS 7.4.5 or later, or FOS 7.6.0 or later. 

To synchronize Active Directory users and apply two-factor authentication using FortiIdentity Cloud, two-factor authentication must be enabled in the user LDAP object definition in FortiOS. 

Two-factor authentication for LDAP group filtering can only be configured in the CLI: 

```txt
FGVMULTM00000000(root) # show user ldap   
config user ldap edit string> set server <ip address> set cnid <string> set dn <string> set type {Simple | Anonymous | Regular} set two-factor <fortitoken-cloud> set two-factor-filter <string> set username <string> set password <string> next   
end 
```

In the following examples, a user ldap object is defined to connect to an Active Directory on a Windows server. The search will begin in the root of the cloudsolutionsqa.com directory. 

```txt
FGVMULTM00000000(root) # show user ldap   
config user ldap edit "ad-136" set server "00.000.00.0" set cnid "sAMAccountName" set dn "DC=cloudsolutionsqa,DC=com" set type regular set two-factor fortitoken-cloud set two-factor-filter "&(objectClass=user)(memberOf=Cn=ftc- ops,ou=QA,dc=cloudsolutionsqa,dc=com))" set username "ldapadmin" set password \*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* next end 
```

When no group filter is used, all users in Active Directory with a valid email or mobile number will be retrieved; when a group filter is used, only users in that group will be filtered. In the example above, the group filter is ftcops. 

For more syntax and diagnostic details, please check FortiOS Release Notes at Administration Guide | FortiGate / FortiOS 7.4.5 | Fortinet Documentation Library. 

# Transferring devices on FIC

You can transfer devices from one FIC account to another using the FIC portal. While the transfer is being processed, your end users should not notice any changes in their user experience. For example, if they have logged in through VPN, they can continue using VPN while the device is being transferred. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/86fb283e127db857cbda2a66b4fd0cacd91eaf1a7efeb2701c08d7a645eda148.jpg)


FortiIdentity Cloud approves device transfer requests automatically if the source account has been removed or merged into another account in FortiCare. We strongly recommend clearing any sensitive user data off the device before removing it from the source account or merging it with another FortiCare account. 

# To transfer a device with data:

1. Submit a device ownership transfer ticket in FortiCare. 

2. Wait until after the ticket is processed and the ownership is transferred to the new owner in FortiCare. For example, Account A is the original owner and Account B is the new owner. 

3. Now the owner of either Account A or B can start the device transfer by selecting Applications > FortiProducts $>$ Ownership. 

4. Click Go to. 

5. Under Devices, locate the device whose OWNERSHIP STATUS is marked Inconsistent. 

6. Click the tool icon, and selectTransfer. 

7. If you are NOT the owner of the new account who has initiated the device ownership transfer, click Applications >FortiProducts>Ownership>Tasks, locate the transfer task, and click Approve. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/0709b95f09157d10ee131a90f4faf3dd47b95f8b81293ed2374e8bc450ceb609.jpg)


l Device ownership transfer tasks are viewable by both parties involved in the transfer process. 

l A device ownership transfer task cannot be initiated and approved by the same party. If you have initiated a device ownership transfer task, you must wait for the other party to approve it. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/418bf5514fbee5f61b125d3aa7480ae971a5256652d827f06ae98c932f309ac1.jpg)


8. Wait until the Progress column shows $100 \%$ and the Status column shows Complete. By then, the ownership of the device should have been transferred to the new owner, and any old data left on the device should have been wiped out. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/5eb84dfb6d7047f775e8d4af9c40c4f7e2c44f6ea7d861a5937238244245cdf0.jpg)


Transfer tasks will remain on the page for 24 hours before being deleted automatically. 

# To transfer a device without data:

If all data related to the old account has been removed from the device, FIC can automatically transfer the device ownership to the new owner. However, the device will not appear in the new account. To establish a new connection between the FIC portal and the application (FortiGate for this case), you must log into the FortiGate device and run the CLI command "execute forttoken-cloud update". 

# ZTNA HTTPS access proxy with FIC MFA

1. Configure a ZTNA HTTPS access proxy on FortiGate by following the instructions in ZTNA HTTPS access proxy example. 

2. Configure FIC MFA for end-users. If you use LDAPS to authenticate end-users on an internal Microsoft AD, you can set up FIC MFA by referring to the instructions in ZTNA session-based form authentication. 

# Adding FIC MFA to remote access IPsec VPN

This use case shows how to add FIC multi-factor authentication (MFA) to a FortiClient dialup VPN configuration (see FortiClient as dialup client). 

# Creating users

# To create users from the GUI:

1. Select User & Device > User Definition. 

2. Select Create New. 

3. Select Local User, and click Next. 

4. Name the user "test-ipsec". 

5. Enable the User Account Status. 

6. Enter a unique password for the user. 

7. Enter the user's email address. 

8. Enable two-factor Authentication, and set the Authentication Type to FortiIdentity Cloud. 

9. Click OK. 

10. Repeat Steps 1 through 9 to create another user named "testipsec2". 

# To create users from the Console:

```txt
config user local
edit "test-ipsec"
set type password
setpasswd <user-password>
set two-factor fortitoken-cloud
set email-to <user@abc.com>
next
end
config user local
edit "testipsec2"
set type password
setpasswd <user-password>
set two-factor fortitoken-cloud
set email-to <user@abc.com>
next
end 
```

# Creating a user group

# To create a user group from the GUI:

1. Select User & Device > User Groups. 

2. Click Create New. 

3. Name the user group "ipsecgrp". 

4. Set User Group Type to Firewall . 

5. Click the $^ +$ sign (Add) in the Member box to add users "test-ipsec" and "testipsec2" to the user group. 

6. Click OK. 

# To create a user group from the Console:

```txt
config user group edit "ipsegrp" set member "test-ipsec" "testipsec2" next end 
```

# Configuring FIC as Microsoft Entra external authentication service provider

In May 2024, Microsoft introduced the Entra ID external authentication method provider feature. An external authentication provider can integrate with Entra ID tenants as an external authentication method (EAM) provider, which can satisfy the second factor of MFA requirement. 

An EAM must be implemented on top of Open ID Connect (OIDC). This implementation requires at least three public-facing endpoints: 

l An OIDC discovery endpoint 

l A valid OIDC authentication endpoint 

l The public certificates of the EAM provider 

The following diagram shows the network topology of the configuration: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/52205bb8a1f4c851a869b0c423fc73a003ed4534c2bbafe37f3744e94eca4add.jpg)


# Step 1: Adding FIC app in Entra admin center

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/7e0749a74335606e3c6632b77b4d9e0d112666bafaac6a3bebcc3ef0b3d3a9fd.jpg)


1. Log into Microsoft Entra admin center. 

2. Select Applications >App registrations. 

3. Enter a unique name for the app. 

4. For Redirect URI (optional), select None. (Note: The redirect URI will be generated on the FIC portal later.) 

5. Click Register. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/ace90dfb23184e913251304335288e16bfcb0e5acf6c9b0269e345ad25f0de97.jpg)


Upon successful registration, you will receive an Application (client) ID that Microsoft generated. Be sure to save the Application (client) ID as you will need it later in the configuration. 

# Step 2: Creating the Microsoft app on FIC portal

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/ec754487325efc0d94f53462a253d833033204ed2ef7f916384b14af46b81ef8.jpg)


1. Select Applications $>$ SSO. 

2. Click Add SSO Application. 

3. Name the Microsoft app. 

4. For Realm, select the realm in which the end users of the Microsoft app reside. 

5. For Audience ID, enter the Application (client) ID that you have saved in Microsoft Entra admin center. 

6. For Redirect URI, enter the default Microsoft URI. 

7. Make the other entries and/or selections on the page. 

8. Click Next. 

9. Follow the prompts onscreen to complete the configuration. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/dc81ea18bbeba86a4ff512b126a5210506b5eeb9e1a1a79a796e658213785f4c.jpg)


l Once the Microsoft app has been created, you will receive the FIC App ID, the discovery endpoint, and the authorization endpoint. 

l If no Signing Cert is provided, the application will use the default certificate for authentication. 

# Step 3: Updating the FIC app in Entra admin center

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/fc653398c0320909933116645b52847b8723da41f2be38624b89d38d4ba85540.jpg)


1. In Microsoft Entra admin center, select Applications $>$ App registrations $>$ All Applications. 

2. Locate the FIC app, click to open it, and make the desired updates to its Client credentials and Redirect URI. 

3. To add client credentials, go to Certificates and upload the public key downloaded from the FIC portal. 

4. To add Redirect URI, go to Redirect URI, click Add a platform, choose Web Applications, and enter the authorization endpoint generated from the FIC portal. 

# Step 4: Registering FIC as Entra MFA external method provider

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/aa84d4790ce77c4ca5cbf4ebbee21d1f5b3fe3dc8a1329e2f570fe8ade2880e1.jpg)


1. In Microsoft Entra admin center, select Protection -> Authentication methods -> Policies -> Add external method(Preview). 

2. For Client ID, enter the Application ID generated from the FIC portal. 

3. For Discovery Endpoint, enter the discovery endpoint generated from the FIC portal. 

4. For App ID, enter the Application (client) ID generated from Microsoft. 

5. Upon securing the permission, enable Enable and target. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/62fa9a598c4b94e788d7142d7a9689e311cd237e7c3a25246ed51a70087709fd.jpg)


l Up to this point, FIC should have been successfully set up as the EMA. With this configuration, all apps in your Microsoft account will use FIC for MFA. 

l If you prefer using MFA methods other than FIC for your different Microsoft apps, you can take advantage of Microsoft's custom authentication strengths feature. For more information, visit https://learn.microsoft.com/enus/entra/identity/authentication/concept-authentication-strengthadvanced-options. Keep in mind that "Password $^ +$ Software AUTH token" is the MFA setting that you should pick when configuring custom authentication strength in Microsoft that corresponds to the type of MFA that Microsoft considers FIC to be in this case. 

# Step 5: Setting Conditional Access policy to assign users to EMA

# New

Control access based on Conditional Access policy to bring signals together, to make decisions,and enforce organizational policies. 

Name * 

Example:'Device compliance app policy' 

Assignments 

Users 

O users and groups selected 

Target resources 

NetworkNEW 

Conditions ① 

0 conditions selected 

Access controls 

Grant 

Session 

0 controls selected 

Control access based on all or specific apps, internet resources,actions,or authentication context. Learn more 

Select what this policy applies to 

Resources (formerly cloud apps) 

Include 

Exclude 

Select 

Edit filter 

None 

Select 

Office 365 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/a973bdf325d95eeb534ab98762853fd1f3b47c93cf967fa81c979dc728618da3.jpg)


Office 365① 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/09291b6f0fe927cfbccf6b0e5a6ba9efc084ddf0ea3dc50d463c6eb502681158.jpg)


To create a Conditional Access policy 

targeti anrwitn Global Secure Access (GSA) asa resource,make sure GSA isdeployed in your tenant. Learn more_ 

1. Select Protection $- >$ Conditional Access $- >$ Policies. 

2. Create a new policy, and assign users or groups to it. For Target resources, select All resources (formerly 'All cloud apps') or Selected resources. (Note: If you choose Selected resources, you must select one, for example, Office 365.) 

3. For Access Controls, select Grant access $>$ Require multifactor authentication. 

4. Set Enable policy to On. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/d6d959b6c7824876653e452fd3f55666e2aabdf81484cb24844109747d45fa63.jpg)


Make sure to create a new user in FIC with the same username as the preferred username for the target user in Microsoft Entra admin center for identification. 

# MFA authentication context handling

This section discusses the implementation of local IdP support for Entra Mandate where it serves as an Identity Provider (IdP) in federation with Entra ID as Service Provider (SP). 

Microsoft has announced changes to Entra ID, which requires Identity Providers to properly include authentication context information in SAML responses. These changes are documented in the following Microsoft resources: 

l https://learn.microsoft.com/en-us/entra/identity/authentication/concept-mandatory-multifactorauthentication 

l https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-mfa-expected-inbound-assertions 

The enhanced MFA authentication context handling feature ensures that FIC properly responds to authentication requests from Entra ID with appropriate authentication context information in SAML responses. This enables Entra ID to correctly evaluate whether the authentication meets its security requirements. 

# Use cases

When FIC acts as the Identity Provider, the following behaviors are expected based on the authentication request from the Service Provider: 

l No authentication context or PasswordProtectedTransport: 

When the SP authentication request has no authentication context or does not specify 

PasswordProtectedTransport and the user successfully authenticates with MFA, then FIC will include MFA information in the SAML response to the SP. 

l Mandatory MFA with successful MFA authentication: 

When the SP authentication request specifies mandatory MFA and the user successfully authenticates with MFA, then FIC will include the MFA authentication context in its SAML authentication response. 

l Mandatory MFA without successful MFA authentication: 

When the SP authentication request specifies mandatory MFA and the user successfully authenticates WITHOUT MFA, then FIC will include the NoAuthnContext status code in its SAML authentication response. 

# Configuring FIC as the IdP proxy for FortiSASE

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/c27ebf7490aeb13580ddc5b85fe3a124094f56e0bf6f658e7b0b9a26bc285ed8.jpg)


This use case covers a situation in which a customer has FortiIdentity Cloud, FortiSASE, and one or more identity providers (IdPs) such as Google, Azure, and/or Okta in their network ecosystem. They would like to configure FIC as the IdP proxy for the upstream external identity provider(s) and also the proxy to be used by multiple FortiSASE SAML service providers (SPs) such as EMS, SIA, and SWG. This setup simplifies the SSO configuration and enables the customer to take advantage of the capabilities (such as MFA, adaptive authentication, bypass, and so on) that FIC offers in a homogeneous and centralized manner. 

The following sections provide step-by-step instructions about (1) how to configure FIC as the IdP proxy for an external IdP, and (2) how to connect FIC (the IdP proxy of the external IdP) to FortiSASE. 

# Step 1: Configuring FIC as the IdP proxy for an external IdP

1. On the FIC portal, create a realm. See Managing realms on page 117. 

2. Navigate to Authentication and select the realm that you've just created and create an authentication user source. 

3. Provide the details of your external IdP, such as Google SAML app, Azure SAML app, Google OIDC, or Azure OIDC. 

4. In your external IdP app, make sure that this FIC authentication user source is configured as the SP. 

# Step 2: Configuring FIC as the IdP for FortiSASE

You can now configure FIC as the IdP proxy for different service providers (SPs) of FortiSASE to authenticate with the same user source in FIC. The following are examples for configuring FortiSASE VPN and SWG to use FIC as the IdP proxy. 

# Scenario 1: Configuring FIC for FortiSASE VPN SSO users

Part 1: Setting up the SSO application in FIC to connect with FortiSASE VPN 

1. On the FIC portal, navigate to Applications $>$ SSO Applications $>$ Create a new SSO Application. 

2. Make sure that the application is in the same realm where the end users reside. 

3. For SP Metadata, provide the metadata from the FortiSASE VPN User SSO configuration file. 

4. For Authentication $>$ User Source, select the authentication user source configured in Step 1. 

5. (Optional), if you want to set the MFA methods for the end users to authenticate with, see https://docs.fortinet.com/document/fortiidentity-cloud/latest/admin-guide/699630/managing-realmsettings. 

Part 2: Configuring FortiSASE VPN user connection to FIC through SSO 

1. On the FortiSASE portal, select VPN User SSO to configure a VPN user SSO. 

2. For Identity Provider Configuration, make the required entries or selections as highlighted in the following screenshot. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/861a352d5755fab797be9f35e5b47aa5845ea082702fb063528730d434a3c227.jpg)


IdP metadata can be obtained from the SSO Application details in the FIC Portal and furnished in the FortiSASE Identity Provider configuration file. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/a7079bfe39f7ba915cb583d953754ba5843ea289c66651e81c32547eef396b76.jpg)


3. Click Submit. 

4. Then, click Onboard Users on the right (highlighted above) to enable the end users to download and install FortiClient on their devices. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/7e332d1eb54ba65c3565e5e1cc6e8a31df2056376946eb2a87825265486cd652.jpg)


You can let your end users download FortiClient using any of the following options: 

l Download the installer 

l Send the link to users 

l Send the Invitation code 

Refer to FortiSASE documentation for instructions on how to use each of these options. 

5. Click Close when done. 

Part 3: FortiSASE VPN end-user SSO experience with FIC 

Upon successful installation of FortiClient, FortiSASE VPN users can access the VPN server anytime from FortiClient. Each time, their request will trigger FIC authentication with the default MFA method set by the administrator. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/a8a3e8620691c3a2a0924f201f09568385392da0ee09f7df5af5f5ed9cf56982.jpg)


# Scenario 2: Configuring FIC for FortiSASE SWG SSO users

Part 1: Setting up the SSO application in FIC to connect with FortiSASE SWG 

1. On the FIC portal, navigate to Applications $>$ SSO Applications $>$ Create a new SSO Application. 

2. Make sure that the application is in the same realm where the end users reside. 

3. For SP Metadata, provide the metadata from the FortiSASE SWG User SSO configuration file. 

4. For Authentication>User Source, select the authentication user source configured in Step 1. 

Part 2: Configuring FortiSASE SWG user connection to FIC through SSO 

1. On the FortiSASE portal, enable SWG for FortiSASE under System $>$ SWG Configuration. 

2. Select SWG User SSO to configure an SWG user SSO. 

3. For Identity Provider Configuration, make the required entries or selections as highlighted in the following screenshot. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/3c2bb3e2698e3a313c39359fd84543982d39fb8e36f79d4601c7d08667db2a2f.jpg)


4. Click Submit. 

5. Go back to System $>$ SWG Configuration, and copy the Hosted PAC File. 

6. Configure the proxy settings on the endpoints. For more information, see https://docs.fortinet.com/document/fortisase/latest/mature-swg-with-vpn-deploymentguide/976373/configuring-proxy-settings-on-endpoints. 

# FortiIdentity Cloud as OIDC provider

FortiIdentity Cloud (FIC) can be configured as an OpenID Provider (OP) for authenticating users and issuing tokens to a Relying Party (RP). When configured in tandem with its local IdP, FIC can be the authentication source as well and provide end-to-end OP functionality. 

You may also configure other third-party IdP providers as authentication user sources based on your environment. For configurations supported by FIC as OIDC OP, refer to the "./well-known/openedconfiguration" generated by FIC when the configuration is completed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/2ac6a8b90dc8bbe5cda02847d27c152de2c8994d2882ab4cca36e87745533006.jpg)


While Implicit grant type is supported, we do not recommend using it unless there is no other alternative for your application. 

# Configuring FIC as an OIDC provider

In the following example, we demonstrate the steps to configure FIC as an OIDC OP and a test on-prem grafana setup as RP. We also use FIC Local IdP as the user source for the first factor authentication. 

1. Navigate to Applications $>$ SSO. 

2. Click Add SSO Application. 

3. For Interface, select OIDC, and provide the other necessary details as in the following sample. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/abd5cd7feda98ddd9f50f9847646b9dcc7eba75690bc7ab489b771ee31136560.jpg)


4. Click Next. 

Under Interface Detail, the IdP metadata will be generated by FIC and will be displayed as in the following screenshot. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/3d476be06bc3839fe6b52b77b304d44723cea4f2d88eb816d2e64ccfb72744ef.jpg)


For the Redirect URI, ensure to provide a valid Redirect URI as documented by your RP. In this sample, we use an on-prem grafana setup. The Redirect URI provided by grafana is https://<grafana ip>:<grafana port>/login/generic_oauth. Make sure to click the $" + "$ button to have the Redirect URI added. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/1f62e58faa2db4a57311f871825a739a8585d70d7ace4b3a52e8a7e9c1f4e6d9.jpg)


5. Click Next. 

6. Under the Authentication tab, select a user source. 

In this example, we use a Local IdP source to demonstrate the capability of FIC acting as an OIDC provider along with a local user source. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/bc138988599e50c94e584f1dae6f76506175363c12daf7b5d74ad846d3173bfe.jpg)


7. Click Next. 

8. Under the Attribute Mapping tab, enter any attribute mapping that might be needed by the RP, and click Save. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/672e1f3378082fc292ae1f5d2f49d0d92b7bb07e64440bc989c22382bec70ba0.jpg)


9. Copy the Client Secret as it will be visible only once, and click Acknowledge. 

10. Once the configuration is completed, click the tools pop-up menu (the three vertical dots), and click Details to view all the required IdP metadata. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/1566d41fa41c6736c5e6c9bb316bcc3d20184c757b1f2b0e0e3af09d4b7aa801.jpg)


11. On your RP, furnish the IdP metadata from FIC as shown in the above screenshot. The following sample shows the configuration the on-prem grafana setup acting as the RP. 

```yaml
- name: GF_AUTHGENERIC_OAUTH_ENABLED
    value: "true"
- name: GF_AUTHGENERIC_OAUTH_NAME
    value: OIDC
- name: GF_AUTHGENERIC_OAUTHCLIENT_ID
    value: -
- name: GF_AUTHGENERIC_OAUTHCLIENT_secret
    value: J
- name: GF_AUTHGENERIC_OAUTH_AUTH_URL
    value: https://auth.fortinet.com/oidc/
- name: GF_AUTHGENERIC_OAUTH_TOKEN_url
    value: https://auth.fortinet.com/oidc/B
- name: GF_AUTHGENERIC_OAUTH_SCOPES
    value:翻开 profile email
- name: GF_AUTHGENERIC_OAUTH_USE_PKCE
    value: "true"
- name: GF_AUTHGENERIC_OAUTH_USE_REFRESH_TOKEN
    value: "true"
- name: GF_AUTHGENERIC_OAUTH_DISCOVERY_URL
    value: https://auth.fortinet.com/oidc/
- well-known/openid-configuration
```

12. Click User Management>Users, and create users in your realm to facilitate login. 

13. Make sure that the user type is Local User for the first factor authentication to be performed by FIC. 

# End-user experience

1. In the RP (the on-prem grafana in this case), select Sign in with OIDC. 

With Local IdP enabled for this account and Local IdP configured as the user source, FIC will perform the first factor authentication. 

2. When navigating to FIC’s auth.fortinet.com page, the user enters their username and password configured on the FIC. 

# Login to Your Account

Username 

username 

Password 

After successful first factor authentication, the user is prompted for MFA by FIC based on their MFA method. In this example, the user has Passkey configured, so passkey will be prompted by default. 

# Confirm Your ldentity

Select a verification option 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/56b46b0dc1b4b65fcd699e3d5a50ecd9a2b5d3fda24fe98851a1cd56519d1b9c.jpg)


Passkey 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/a14d3ff0d09747ee68fea8a79b1b5e0b1789df428180bd5b00be2ed830fcd86c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/d2ce15c214215c8b89ddbaae0b9f2637ab4ac21b762f62d4e74c283a25300671.jpg)


SMS ****7041 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/1434be1250f905ce7a997592ee6b306d9c35eec10c73378435827ccdf229b267.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/61e668edce0a74029ac8f6b1be510b2ffbdc1f941b3d0e44fc3f80eb81a7b711.jpg)


Email *@*** 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/aec7d933538b74d43237e71fb06cdc20a87b027864c33f660f4ac2ab10c76adb.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/30b69a93c90207f4794ff37b7d6190f04cfdf3515254c86fff82d837bd311e4f.jpg)


After successful second-factor authentication, the user can successfully log into grafana. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/5c919f3141c375c7eb33bacf83d4fd0ffda037752f74e363790247f61211ef1e.jpg)


This sample demonstrates that, with FIC Local IdP for the first factor and a variety of MFA methods to choose from, administrators can secure their applications by configuring FIC as the OIDC provider. 

# Maintenance

l Adding, syncing, and deleting users on page 87 

l Adding, syncing, and deleting applications (FortiProducts) on page 88 

l Service debugging on page 89 

# Adding, syncing, and deleting users

When a user is created with FIC as the authentication method on an application (e.g., FortiGate), the user data is automatically added to the FIC system. 

When a user with FIC as auth method on an application is deleted, the user data is automatically deleted from the FIC system. Deleting an application from the FIC portal deletes all users on the application. Additionally, you can delete individual users in the Users page of the FIC portal. You can sync user data anytime from the application (FortiGate in this case) to FIC by running the "exec fortitoken-cloud sync" command, as discussed in the following use case. 

# Use case

1. Create or delete users in FGT. 

2. Run “exec fortitoken-cloud sync” on FGT to sync users with FIC auth method to FIC: 

l If syncing works well, the output will show: 

```txt
Sync status: {"status": "complete", "msg": {"delete": {"success": 0, "failure": 0}, "modify": {"success": 0, "failure": 0}, "create": {"success": 3, "failure": 0}} User synchronization completed! 
```

l If syncing failed, the output will show: 

```txt
Sync status: {"status": "complete", "msg": {"delete": {"success": 0, "failure": 0}, "modify": {"success": 0, "failure": 0}, "create": {"success": 0, "failure": 3}}}  
User synchronization completed! 
```

l If you encounter the “failure” as shown above, check to see if this application exists in the FIC side by searching the SN in the applications $>$ FortiProducts page. 

l If it does not exist, check to see if the switch Auto-create Auch Client is enabled in the Settings > Global page. 

l If it does exist, check to see if the user quota has reached the maximum, or if the realm assigned has available quota and if the Share-quota Mode is disabled. 

l If the connection to FIC is unstable or unavailable, the output will show: 

```txt
Cannot find ftc server!  
Cannot retrieve user information from FortiToken Cloud!  
Command fail. Return code -1 
```

# Adding, syncing, and deleting applications (FortiProducts)

When an application communicates to FIC for the first time, this application will be added to the FIC system automatically. The first communication can be triggered by creating an FIC user on the application or by running some CLI commands on the application. The application can be deleted from the FIC portal by choosing Applications>FortiProducts or Web. 

# Use cases

l Register a new FortiProduct, for example FortiGate, using the license or serial number of the device, create a new VDOM in FGT, or delete a VDOM. 

l Run “exec fortitoken-cloud update” on FGT to sync VDOMs (applications in FIC) to FIC. 

l If syncing works well, the output will show: 

List of VDOMs updated to FortiToken Cloud. 

l After syncing, if the Multi-realm Mode is disabled, any new application will be assigned to the default realm. When Multi-realm Mode is enabled, any new application registered in FIC will be automatically assigned to a new realm. 

# How to debug

FortiIdentity Cloud has special debug mode in the FOS (ex. FortiGate) side. Before you perform any user sync/delete/add operation, the debug mode can be opened by running: 

```txt
config global (if the multi-vdom mode is enabled)  
diag fortitoken-cloud debug enable (to enable the FTC debug mode)  
diagnose debug console timestamp enable (to add the timestamp to log output)  
diag debug appl fnbamd -1  
diag debug application httpsd 255  
diag debug enable (to start the show debug message) 
```

After running the CLI commands shown above, if any FIC user sync/delete/add action is triggered, the log message will show in the CLI. Or, if another CLI is open and executes “exec fortitoken-cloud update”, the log will also display because it manually triggers the FortiIdentity Cloud user update in FOS (ex. FortiGate). 

If you are unable to fix the error message using the aforementioned commands, the FortiIdentity Cloud support team is standing by to provide any assistance if needed. Just create a support ticket and submit it to our TAC team. We will respond to your service request and resolve your issue as soon as possible. It’s recommended that you attach the debug log output in the ticket to enable the TAC team or the FortiIdentity Cloud Support Team to investigate the error faster. To contact technical support, visit Technical Support. 

# Service debugging

You can debug FIC service using the Log & Report $>$ Authentication Logs /Management Logs on the FIC admin portal if your end users are unable to authenticate using FIC. The Authentication Logs show authentication requests and responses, and the Management Logs show management events such as adding, deleting, or updating users. 

To check the status of the FIC server, click Help on the main menu, and select the Status Monitoring tab. 

# Applications

An application can be hardware, software, or a third-party web application that FIC uses to perform user authentication. When creating a user, it is mandatory to have an application assigned to a realm in order for FIC to perform authentication with FortiProducts or third-party web apps. Once an application is created, you will be able to set the realms and adaptive auth profiles that the application uses. Note that by default, an application is automatically created when you connect your FortiGate to FIC. If you do not see the application (i.e., FortiGate) after connecting it to FIC, you can run the "execute fortitoken-cloud update" command which sends an updated list of VDOMs to FortiIdentity Cloud so that applications can be created for each VDOM on the FortiIdentity Cloud portal. Ensure that Auto-create application is enabled on the Settings $>$ Global page. For how to get started with applications, see QuickStart Guide. 

l Creating FortiProduct applications on page 90 

l Transferring application (FC account lockout) on page 90 

l Replacing an old FortiGate with a new one on page 91 

l Applications in HA mode on page 91 

l Applications for third-party usage on page 94 

# Creating FortiProduct applications

While you can create web app and management applications directly from the FIC portal, applications under Applications $>$ FortiProducts can be created only when you successfully link the devices to your FortiIdentity Cloud account. That is to say, you must create a user on a FortiProduct (e.g., FortiGate) and select FIC as the 2FA method. 

For more information on how to set up your FortiProducts, please visit our DOCUMENT LIBRARY (https://docs.fortinet.com/). 

# Transferring application (FC account lockout)

If one of your account owners has left your organization, the associated account will be locked out. If you still want to keep using the application which was registered under the locked account, you can transfer the ownership of the application from one FC account to another FC account. 

# To transfer an application to a new account:

1. Transfer the FortiGate to the new account by submitting a ticket (Support $>$ FORTICARE > Create a Ticket): Fortinet Service & Support. 

2. Log into the FIC portal with the new FC account to validate the device ownership from the Devices (HA) page. 

3. Choose either of the following options: 

l Delete—Clicking the Delete button to remove all existing user information in FIC side and transfer the ownership afterward. 

l Transfer—Clicking the Transfer button to migrate all existing user information in FIC side and transfer the ownership afterward. 

4. Refer to Transferring devices on FIC on page 210 for instructions on how to migrate device data. 

application clean-up/migration may take some time, so be sure to validate the device again until the device has been transferred to the new FC account. If Delete is selected, all users with FIC MFA on the FGT can be synced to FIC, and the end-users need to be re-activated with a new token if you want to keep the users on the FGT. If Transfer is selected, all users with FIC MFA on the FGT can be migrated to the new FIC account and do not need to be re-activated. 

# Replacing an old FortiGate with a new one

When replacing a FortiGate device, the most important thing to remember is to back up the FortiGate configuration and restore it to the new FortiGate. For backup issue, refer to Administration Guide | FortiGate / FortiOS 7.2.2 | Fortinet Documentation Library. 

# In the FortiIdentity Cloud:

1. Select Applications $>$ FortiProducts. 

2. Find the old FGT by searching its serial number in search bar. 

3. Select the device from the application list, and click Delete. 

After the old FortiGate is removed, you can register the new FortiGate to your FC account by entering the registration code from the device or the license number if it is a VM. After the device is registered under the FC account, you can enable FortiIdentity Cloud on the FortiGate. This is important because you are going to restore the users who are using FortiIdentity Cloud as the MFA method in the next step. 

Now, it’s time to restore the configuration from the old FortiGate. After the basic configuration is restored, the end-users will also be restored. (Note: If the users exist in VDOMs, you need to back up/restore the VDOMs configuration.) 

Finally, the users and applications will be updated if Auto-create application is enabled in the Settings $>$ Global page. Otherwise, you need to run the exec fortitioken-cloud update command to manually update the VDOMs information from the FortiGate to FortiIdentity Cloud and update the users' information. 

After you finish all these steps, the new FortiGate should be set up and ready to use. 

# Applications in HA mode

Applications in an HA cluster are shared by all members of the cluster. This is to ensure that the cluster members are using the same applications to preserve HA functionality. For more information about how to configure HA clusters in the GUI, see the FortiProducts section. 

Before creating an HA cluster, make sure that the FortiGates are running the same version of the FortiOS and that the interfaces are not configured to get their addresses from DHCP or PPPoE. Also, switch ports are not allowed to be used as HA heartbeat interfaces. If necessary, convert switch ports to individual interfaces. 

# Configuring the primary FortiGate

1. On the primary FortiGate, go to System $>$ Settings and change the Host name to identify it as the primary FortiGate in the HA cluster. 

Host name 

Edge-Primary 

2. Go to System > HA and set the Mode to Active-Passive. Set the Device priority to a higher value than the default (in the example, 250) to ensure that this FortiGate will always be the primary FortiGate. Also, set the group name and password. 

3. Make sure you select the Heartbeat interfaces (in the example, the HA port if it exists; it does not have to use port3 or port4). 

# Single heartbeat interface:

<table><tr><td>Mode</td><td>Active-Passive</td></tr><tr><td>Device priority</td><td>250</td></tr></table>

# Cluster Settings

<table><tr><td>Group name</td><td colspan="2">Edge-HA-Cluster</td></tr><tr><td>Password</td><td colspan="2">Change</td></tr><tr><td>Session pickup</td><td></td><td></td></tr><tr><td>Monitor interfaces</td><td colspan="2">+</td></tr><tr><td>Heartbeat interfaces</td><td>ha</td><td>×</td></tr></table>

# Multiple heartbeat interfaces:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/0d85dc3bf87e4e050a5dde2f3c8c31efe1f400081aa423f3b527921a3073fb59.jpg)


# Cluster Settings

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/fd64eca7cb4a42b89427ae7db2c4a32304bf9116e6b83b639fa0b17ec0148c27.jpg)


# Heartbeat Interface Priority

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/6a4876b453c089476a42fe9a319dd7dff59ec16ea8882ac423697f4e282b1d73.jpg)


# Configuring a backup FortiGate

1. On the backup FortiGate, go to System $>$ Settings and change the Host name to identify it as the backup FortiGate in the HA cluster. 

Host name 

Edge-Backup 

2. Go to System > HA and set the Mode to Active-Passive. Set the Device priority to a lower value than the primary (for example, 200) to ensure that this FortiGate will always be the backup FortiGate, only to be activated when the primary FortiGate is down. Also, set the group name and password. 

You can use the FIC MFA service with a cluster of auth devices. Both single and multiple auth devices in a cluster are supported. You can add or remove auth devices on the FIC portal. For example, let’s say you have a system admin who maintains multiple auth devices, and some of them are FortiGate HA cluster members. The system admin has set one FortiGate cluster member to be a standalone device. The FIC system admin can check if FortiGate standalone device has been removed from the FIC device cluster. If it still shows up in the cluster due to it being out-of-sync between FortiGate and FIC, the system admin can manually take it out. 

# Applications for third-party usage

l Web apps — https://docs.fortinet.com/document/fortiidentity-cloud/latest/rest-api/597289/web-app 

l Management apps — https://docs.fortinet.com/document/fortiidentity-cloud/latest/restapi/816036/management-app 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/a41e50898cad58d41bcf1a9f8ecebec6172d3e08f362a2ce693ba2da8cdacb7a.jpg)


The links above provide instructions on how to configure applications from the GUI and examples for how to use the applications with Python, Curl and Postman. 

# FortiCloud

As part of FortiCloud (FC) — the umbrella of Fortinet's Cloud service offerings, the top of the FortiIdentity Cloud portal provides a one-stop access to all services and resources available on FC as well as tools for managing your FC account, as shown in the screen capture below. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/7e4afb0e5b8eb467e2efce61e909f10becaf56848f34517ed10a69688600b9cf.jpg)


FortiCloud 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/93273592dd498f97e3cc3c1e7890f70145d1f4d913cc48c9466dae1caf08f89c.jpg)


Services 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/d79a0cddc291338e5de85ee44ea4a52c2e3ddb6ad9c3a57c1de02d16e8a83e58.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/24771607e8738f35fec090b44b5f959deb53ed9c4d4341ddadc9396ed588591d.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/71bdc90481a64cd506df9b363c832c941d532702dd73bbb142a4bc6aec90591e.jpg)


You can access the FortiCloud page by clicking your username (email address) in the upper-right corner of the FortiIdentity Cloud portal. 

# Your FortiCloud account

As shown in the image above, the upper-right corner of the FIC portal shows your FortiCloud account ID, which typically is the email address that you've registered on FC. Clicking your account ID or the down arrow next to it opens a drop-down menu with a list of options for managing your FC account. 

# Logging into an OU account

You can access FIC using IAM user accounts or an Organizational Unit (OU) account when logging in with your IAM user credentials. Once the login credentials have been verified, you can then choose to proceed with an OU account. OU access is dependent on the permission profile assigned to your login credentials. Available OUs and member accounts will turn blue when you mouse over them and display the Select button. 

For more information about Organizations and OUs, see the Organization Portal Guide. 

For more information on IAM, see the Identity & Access Management Guide. 

# To access Organizational Unit accounts with IAM user credentials:

1. In the upper-right corner of the FIC portal, click the ftc_iam drop-down and select an OU account. 

2. Enter the username and password, and click LOG IN. A list of Organizational Units and member accounts is displayed. 

3. Select the access method: 

l Hover over an OU and click Select to log in to a root account. 

l Hover over an OU member account and click Select to log into the account. 

# To access Organizational Unit accounts with external IdP credentials:

1. Log in using your company's ID provider. 

2. Select the Service Provider. 

3. Select Organizations. 

4. Select the access method: 

l Hover over an OU and click Select to log in to a root account. 

l Hover over an OU member account and click Select to log into the account. 

# Launching FortiIdentity Cloud

After your FortiIdentity Cloud (FIC) account is created, you can log on to the FIC portal from anywhere using a web browser and your login credentials. 

# Logging in as a regular FIC user

Regular FIC users are admin users that are created on FortiProducts (e.g., FortiGate, FortiAuthenticator, etc.). 

# To log in as a regular FIC user:

1. Start your web browser. 

2. Point to https://fic.fortinet.com, and press the Enter key on your keyboard. 

3. On the FortiIdentity Cloud landing page, click LOGIN. 

4. Select Email user. 

5. Enter your FIC EMAIL and PASSWORD. Note: The email address that you provided when creating your FIC account is your FIC username or account name. Be sure to use the same email address when logging in to the FIC portal. 

6. Click LOGIN AS EMAIL USER. 

7. Start your email application, open the email notification, copy the security code and paste it in the SECURITY CODE field, and click GO. 

8. Click the desired FIC account (if you have more than one account) to open it. 

# Logging in as an IAM user

The Identity and Access Management (IAM) portal is an advanced feature of FortiCloud. An IAM user is one created by the super-admin of a FortiCloud account. IAM users of FIC can only assume the role of a sub-admin on the FIC portal. 

# To log in as an IAM user of FIC:

1. Start your web browser. 

2. Point to https://fic.fortinet.com, and press Enter on your keyboard. 

3. In the upper-right corner of the FortiIdentity Cloud landing page, click LOGIN. 

4. Select IAM user. 

5. Enter your ACCOUNT ID/ALIAS, USERNAME (email address), and PASSWORD. 

6. Click LOG IN AS IAM USER. 

# FortiIdentity Cloud GUI

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/41ac2b5b262d589df296e517134f80b34c81bb5ef42c0bfe158b0e79974ecfef.jpg)


l Both global admin and sub-admin users can access the FortiIdentity Cloud admin portal, but sub-admin users will not be able to see any data until the global admin has delegated realms to them. 

l The global admin account is the first account from your organization that has logged in to the FIC portal. The owner/user of the main FC account of your organization is your de facto FIC global admin. 


The FIC GUI has the following main menus:


<table><tr><td>Menu</td><td>Description</td></tr><tr><td>Dashboard</td><td>Shows some key statistics about your FIC account. For more information, see Dashboard on page 101.</td></tr><tr><td>User Management</td><td>·Users — Shows information of your FIC users. See Managing users on page 103.
·User Groups — Shows information of your FIC user groups. See Managing user groups on page 119.
·Realms — Shows realms assigned to sub-admin users and provides tools for adding and deleting realms, viewing realm permission, and viewing or changing realm settings. See Managing realms on page 117.
·Administrators — (Accessible to the global admin only) Creates sub-admin groups and assign realms to them. See Managing admin groups on page 112.</td></tr><tr><td>Applications</td><td>·FortiProducts — Manages FortiProducts as authentication applications. See FortiProducts on page 115.
·Web — Manages web applications. See Web Applications on page 121.
·Management — Manages management applications. See Management Applications on page 127.
·SCIM — Manages SCIM applications. See SCIM client integration on page 128.
·SSO — Manages SSO applications. See Using SSO applications on page 149.
·End-User Portals — Manages end-user portals. See Managing End-User Portal on page 204.</td></tr><tr><td>Authentication</td><td>·User Source — Configures user sources for SSO applications. See Adding user source on page 194.
·Domain Mapping — Configures domain mapping for SSO applications. See Configuring domain mapping on page 207.
·Tunnel — Configures a secure connection (ZTNA tunnel) to access users from an on-prem AD/LDAP Directory for importing and</td></tr><tr><td></td><td>authenticating users. See Support for LDAP/AD user source on page 197.</td></tr><tr><td>Security Devices</td><td>·Mobile Token — Shows mobile tokens available in your realm or account, and provides tools for adding or deleting hard tokens. See Using mobile tokens on page 215.
·Hardware Token — Shows hardware tokens available in your realm or account, and provides tools for adding or deleting hard tokens. See Using hardware tokens on page 216.
·Passkey — Displays the passkeys in your system. For more information, see Using passkeys on page 219 and Managing user verification on page 272.</td></tr><tr><td>Monitor</td><td>·IdP Sessions — Manages authenticated user sessions in real time. See Session monitor on page 245.</td></tr><tr><td>Log and Report</td><td>·Usage — Shows your account usage data. See Usage data on page 247.
·Authentication Logs — Shows your authentication event logs. See Authentication logs on page 247.
·Management Logs — Shows your management event logs. See Management logs on page 249.
·SMS Logs — Shows your SMS usage logs. See SMS logs on page 251.
·Orders — Shows all the purchase orders that you placed. See Order logs on page 252.</td></tr><tr><td>Customization</td><td>·Templates — Customizes your FIC message templates. See Using templates on page 254.
·Branding — Customizes the look and feel of your SSO applications or end-user portals. See Managing custom branding on page 258.</td></tr><tr><td>Settings</td><td>·Global — Manages certain settings at the system level. See Managing global settings on page 261.
·Realm — Manages the settings of a selected realm. See Multi-Realm Mode on page 261.
·Alarm — Manages alarm events. See Alarms on page 257.
·Alarm Routing — Manages alarm receiver groups. See Alarm routing on page 274.
·Adaptive Auth — Manages adaptive authentication profiles and policies. See Adaptive authentication on page 275.
·Certificates — Manages Identity Provider (IdP) Signing Certificates. See Managing certificates on page 283.</td></tr><tr><td>Licenses</td><td>·Lists all the licenses in your account. See Licenses on page 291.
·Provides a tool for purchasing licenses directly from the FIC portal. See Purchasing licenses with FortiPoints on page 292.</td></tr><tr><td>Help</td><td>The Help menu has the following options:</td></tr><tr><td></td><td>• Contact Support</td></tr><tr><td></td><td>• Purchasing Guide</td></tr><tr><td></td><td>• SMS Rate</td></tr><tr><td></td><td>• Online Help</td></tr><tr><td></td><td>• FAQ</td></tr><tr><td></td><td>• Status Monitoring</td></tr></table>

# Dashboard

By default, the Dashboardpage opens upon log-in. During a session, you can navigate to this page from any of the other pages by clicking Dashboard on the main menu. 

The Dashboard presents the following information about your account: 

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>FORTIPRODUCTS</td><td>The number of FortiProducts (e.g., FortiGate, FortiAuthenticator, etc.).</td></tr><tr><td>SMS CREDITS</td><td>The number of available SMS credits.</td></tr><tr><td>ALARM EVENT</td><td>The number of alert events that have been triggered vs. the number of alert events that have been configured.</td></tr><tr><td>EXPIRATION DATE</td><td>The date when your current license expires.</td></tr><tr><td>APPLICATIONS / MAX APPLICATIONS</td><td>The number of applications currently in your account vs. the maximum number of applications that your license can support.</td></tr><tr><td>USERS / MAX USERS</td><td>The number of users currently in your account vs. the maximum number of users that your license can support.</td></tr><tr><td>REALMS / MAX REALMS</td><td>The number of realms currently in your account vs. the maximum number of realms that your license can support,</td></tr></table>

# Last 10 authentication attempts in 30 days

This section of the Dashboard shows the 10 most recent authentication attempts over the past 30 days, with the following information about each event: 

<table><tr><td>Column</td><td>Description</td></tr><tr><td>TIMESTAMP</td><td>The date and time of the authentication event. 
Note: FIC captures the time of the event in UTC time, and then converts it to the client browser's local time which is the time shown in the timestamp.</td></tr><tr><td>USERNAME</td><td>The username of the FIC end-user who requested authentication.</td></tr><tr><td>ACTION</td><td>The type of authentication action.</td></tr><tr><td>RESULT</td><td>The outcome of the authentication request, which can be either of the following: 
• Success 
• Failed</td></tr><tr><td>APPLICATION</td><td>The authentication client that made the request.</td></tr><tr><td>MESSAGE</td><td>A system-generated message about the authentication request.</td></tr><tr><td></td><td>FIC extracts the data from its Authentication logs. You can sort the logs by clicking the column headers (except for the Result column) of the table.</td></tr></table>

# Monitoring FIC status

FortiIdentity Cloud provides the monitor system for FIC’s core service, includes API Services, Portal, FortiCloud Login, MFA, Email, SMS and FTM push. The monitor page shows the health status of those services in the past one month and current status. If customers have met any unexpected behaviors, both FortiIdentity Cloud team or customers can come to check the health status history. Based on the case, FIC team can do more investigation or customers can be notified of what happened in that period. 

To access the Status Monitoring, select Help>Status Monitoring. In addition, you can access the page directly by typing fic.fortinet.com/status. 

# Pagination for accounts with multiple sub-admin users

To avoid taking too long to query multiple sub-admin users within a master account all at once when logging in, FIC paginates the list of accounts by 5 per page. 

# Managing users

<table><tr><td>Column</td><td>Description</td></tr><tr><td>Checkbox</td><td>This checkbox only applies to users who use FTM for MFA. It enables you to select a user, and then click the NEW FTM TICKN button to request a new FTM token for the user. See Getting a new FTM token on page 109.</td></tr><tr><td>USERNAME</td><td>The username of the user.</td></tr><tr><td>STATUS</td><td>The status of the user, which can be a combination of any of the following: 
· (active)—The user is enabled. 
Note: By default, all new users are enabled to use FIC for MFA. The FIC administrator can click this button to quickly deactivate a user when necessary. For more information, see the following bullet. 
· (disabled)—This button enables the administrator to temporarily stop the user from using FIC. 
Note: If a user is disabled, FIC will deny all log-in requests from the user. It must be noted that disabling a user only prevents the user from using FIC, but does not remove the user from your account. FIC will continue counting it toward your user quota for the user until the user is removed from your account. The admin user can also click this button to enable the user if the user is disabled. 
· (locked)—The user is locked out. 
Note: FIC locks a user out when the user has exceeded the specified maximum number of log-in attempts allowed. See Managing realm settings on page 264. 
· (unlocked)—The user is unlocked. 
Note: FIC automatically unlocks users based on their lockout settings. The admin user can also manually unlock a locked user by clicking the (locked) button. 
· (Temporary token deactivated)—Temporary token is deactivated. 
· (Temporary token activated)—Temporary token is activated. 
· (pending)—A token assigned to the user has not been activated yet. 
· (expired)—The user's token activation code has expired. 
· (bypass)—The user is allowed to bypass MFA. 
· (no bypass)—The user is not allowed to bypass MFA. 
Note: The admin user can enable MFA bypass on a user from here only</td></tr><tr><td></td><td>if Enable Bypass is enabled on the Settings page. See Managing realm settings on page 264. Otherwise, when you click the (no bypass) icon, a tool tip will appear asking you to turn on Enable Bypass on the Settings page.</td></tr><tr><td>MFA</td><td>The MFA method used by the user, which can be one of the following:·FTM (soft token)·Email·SMS·FTK (FortiToken, a hardware token)</td></tr><tr><td>NOTIFICATION</td><td>The method by which FIC sends FTM token activation/transfer notifications to the user, which can be either of the following:·Email—FIC sends FTM token activation/transfer notifications to the user's email address.·SMS—FIC sends FTM token activation/transfer notifications by SMS to the user's mobile phone.Note: If the user's notification method is set to SMS, make sure that the mobile phone number in the system is valid, and that you have enough credits in your account to send OTPs by SMS. For more information, see Managing realm settings on page 264.</td></tr><tr><td>EMAIL</td><td>The user's email address.Note: The admin user is able to edit users' email addresses.</td></tr><tr><td>MOBILE PHONE</td><td>The user's mobile phone number, if available.Note: The phone number must be in the format of "+" Country Code Area Code Phone Number", e.g., +1 4082221234. You can edit an end-user's mobile phone numbers.</td></tr><tr><td>REALM</td><td>The realm where the user resides.</td></tr><tr><td>TYPE</td><td>User type: remote or local</td></tr><tr><td>REF COUNT</td><td>The number of applications with referenced to the user.</td></tr><tr><td>LAST-login</td><td>The timestamp of the user's last successful login.</td></tr><tr><td>Tool Button</td><td>The tool button (three dots) on the far right of the row provides the following options:·Edit — Edits the user's settings.·Manage Passkey — Manages the user's passkeys.·Send Invite — Sends an activation email to the newly added user for onboarding.·Delete — Deletes the user.</td></tr></table>

l Onboarding users on page 105 

l Batch-adding users on page 107 

l Enabling Auto-alias by Email on page 108 

l Adding user aliases on page 109 

l Auto-assigning FTKs to selected users on page 109 

l Getting a new FTM token on page 109 

l Hiding/showing full FortiAuthenticator username on page 110 

l Viewing a user's applications on page 110 

l Using a temporary token on page 110 

l Editing a user on page 110 

l Deleting users from FIC on page 111 

# Onboarding users

This topic explains how to onboard end-users in FortiIdentity Cloud (FIC). FIC offers two ways for onboarding users: (1) after an end-user is added, the admin sets a password for the user and communicates it to the user by email or phone, and (2) once users are added, FIC automatically sends out email invitations to the users who then set their own passwords in the self-service End-User Portal. 

# Onboarding users by sending passwords to end users

# To add users individually:

1. Log into the FortiIdentity Cloud portal. 

2. Navigate to User Management $>$ Users, and click Batch Add. 

3. Select a realm. 

4. Ensure the Activate by invitation toggle switch is turned off. 

5. Enter the user's Username, Email, and Mobile Phone. 

6. For Type, select Local User. 

7. Click the $^ +$ sign. 

8. Click Save. 

All users you have entered are added to the Users page at once. 

Alternatively, you can add multiple users all at once by downloading the Users_template.csv file, filling it out with the required user information, and then uploading it to FIC. 

# To batch-add users using the Users_template:

1. Click User Management $>$ Users $>$ Batch Add. 

2. Click Download CSV Template. 

3. Open the Users_template.csv file, and populate it with the username, email address, mobile phone number of the user(s) to be added, and set the type as Local. 

4. Save the file. 

5. Click Upload CSV file. 

6. Ensure the Activate by invitation toggle switch is turned off. 

7. Click Save. 

Once the users are added to FIC, you must assign a password to each added user and then communicate the password to the user by email or phone. This can be useful for quickly adding a couple of users, but very inconvenient for adding a larger number of users. This is where the method of onboarding users by email invitation comes into play, as discussed in the following section. 

# Onboarding users by email invitation

Onboarding users by email invitation allows administrators to introduce a large number of users to FIC with minimal effort while maintaining security standards. The system handles the complexity of identity provider management and secure invitation delivery. 

# Onboarding users by email invitation offers the following benefits:

l Scalability — Easily onboards large numbers of users without manual intervention 

l Security — Eliminates the need to communicate passwords through potentially insecure channels 

l Efficiency — Reduces administrative overhead by automating user creation and invitation processes 

l Improved user experience — Provides a seamless onboarding experience for end users through selfservice password creation in FIC's highly customizable End-User Portal. 

# To onboard users by email invitation:

1. Log into the FortiIdentity Cloud portal. 

2. Navigate to User Management $>$ Users, and click Batch Add. 

3. Select a realm. 

4. Activate by invitation — When this option is enabled, the newly created user(s) will be disabled by default until they accept the invitation and complete the onboarding process successfully. 

5. If the Activate by invitation option in the previous step is enabled, the Send invitation automatically toggle switch will appear. Enabling this option will send the invitation email to the user right after the user is added. Note: This option can only be enabled when an end-user portal is configured for the realm. 

6. If Send invitation automatically in the previous step is enabled, the Enable Mobile Number Self-Enrollment toggle switch will appear along with an Invitation Link expiration drop-down for choosing an expiration duration for the invitation link. 

7. The Enable Mobile Number Self-Enrollment takes effect only when the Default Auth Method is set to SMS for the associated realm and the user does not have a phone number set. 

Note: When adding a user, the settings you choose for Enable Mobile Number Self-enrollment and Invitation Link expirationwill override the same settings set at the realm level. 

8. Enter the username, email, mobile phone, and the type for the user (Remote or Local). 

Note: If no Local IdP user source exists in the specified realm, FortiIdentity Cloud will automatically create one when a Local user is first created in the realm. If a Local IdP user source already exists in the realm, the Local user will be automatically added to the existing Local IdP. 

9. Click Save and ensure all the users are successfully added. 

10. A CSV file with the user details can also be uploaded using the Upload CSV file button to bulk import users. 

11. If Send invitation automatically option was not enabled in Step 6, invitations can be sent by clicking the three vertical dots against the user and choosing Send Invite. 

12. To send bulk invites, the admin can choose the checkbox for the applicable users and click the Send Invite button. 

13. Once an invitation is sent to the user, it can be revoked by clicking the three vertical dots against the user and choosing Revoke invitation. Note that if multiple invitations are sent to the same user, only the latest sent invite will be active and the rest will be automatically revoked by the system. 

14. Bulk revocation can be done using the Revoke Invitation button at the top of the page. 

15. The options to send or revoke invites will not be visible after a user onboards successfully. 

16. If the admin wishes to send invitation again to a user already successfully onboarded, the admin can disable the user. Once the user is disabled, the Send invite option will be visible again for the user. 

# End user experience

1. Click Accept Invitation in the invitation email. The End-User Portal configured for the realm opens up and prompts the user to input the token code sent to their email. The email is the one configured by the admin during the user creation. 

2. Enter the token code sent to their email. 

3. After successfully verifying, if the user is a Local User, they can set a password that satisfies the requirement set by the admin. For Remote users, the step to set a password will not appear. 

4. If the MFA for the user is set as FTM by the admin, a QR code will be displayed on screen for the end user to scan and activate the FTM token. 

5. If the Admin had enabled the Enable Mobile Number Self-Enrollment option, the end-user will be prompted to add their phone number only when the Default Auth Method is set to SMS for the user and the user does not have a phone number set by the admin. A SMS verification code will be sent to the number to verify and complete the number enrollment. 

# Best Practices

l Plan your realm structure — Organize realms logically to align with your business structure and/or locations. 

l Validate user contact information — Ensure that email addresses and mobile numbers are accurate before sending invitation. 

l Configure appropriate MFA policies — Require user MFA enrollment to enhance security. 

# Batch-adding users

1. Log into the FortiIdentity Cloud portal. 

2. Navigate to User Management >Users, and click Batch Add . 

3. Select a realm. 

4. Enter the user's username, email, and mobile phone number. 

5. For Type, select Local User or Remote User. 

6. Click the $^ +$ sign. 

# 7. Click Save.

All users you have entered are added to the Users page at once. 

Alternatively, you can add multiple users all at once by downloading the Users_template.csv file, filling it out with the required user information, and then uploading it to FIC. 

# To batch-add users using the Users_template:

1. Click User Management $>$ Users $>$ Batch Add. 

2. Click Download CSV Template. 

3. Open the Users_template.csv file, and populate it with the username, email address, and mobile phone number of the user to be added, and select the desired user type. 

4. Save the file. 

5. Click Upload CSV file. 

6. Click Save. 

# Enabling Auto-alias by Email

Many FIC end-users have different usernames in different applications and different domains.  By the same token, a single FIC user may have different usernames in different FIC applications.  For example, John Doe II may have the following usernames: 

l user1 in VPN 

l user_one in a web app 

l u1 as a system admin 

l user1@company.com on an email server 

FIC allows for different usernames to be attributed to the same user (i.e., same person) so that only one token (FTM or FTK) needs to be assigned to the same user. It does this by providing an Auto-alias by Email option, which, once turned on, enables FIC to automatically put usernames into an alias if they use the same email address. 

Auto-alias by Email is disabled by default, but you can enable it using the following procedures: 

1. Click Settings>Realm>General. 

2. Scroll down until you see Auto-alias by Email and select it. 

Once Auto-alias by Emailis enabled, all usernames with the same email address are automatically set as an alias under the same username. 

It is important to note that aliased users must be in the same realm. Usernames with the same email address but are in different realms are still set as unique users, even when the auto-alias feature is enabled. 

# Adding user aliases

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/384c146487a774f59b3d2149c14199d24effc20faa1f912ad0165ad4d61818de.jpg)


The Add User Alias button becomes available only when Auto-alias by Email is enabled on theSettings page of a realm. It enables you to select users of interest on the Users page, and group them together using an alias. Aliased users show up in boldface on the Users page. 

1. Click User Management>Users. 

2. Select the users of interest. 

3. Click Add User Alias. 

4. Choose a base user. 

5. Click Yes. 

# Auto-assigning FTKs to selected users

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/77e40ed64441e6f72010684107df46e2b64fa91db3030936dc3b94fd60739d2b.jpg)


The Auto-Assign FTK button enables FIC to automatically assign hardware tokens to selected users. 

1. Click User Management $>$ Users. 

2. Select the user(s). 

3. Click Auto-Assign FTK . 

4. Click Yes. 

# Getting a new FTM token

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/9737ea26aee5071c9dd86936ea2e232a85f1f0fd21bad058dadb0955f53d9cf0.jpg)


You can request a new FTM token for an end-user only if the user's current MFA method is FTM. 

1. Click User Management $>$ Users. 

2. Select the user(s). 

3. Click New FTM Token. 

4. Click Yes. 

# Hiding/showing full FortiAuthenticator username

By default, the usernames of FIC users created on FortiAuthenticator (FAC) show up with prefixed and suffixed characters in corner brackets on the FIC GUI. This is due to the fact that FAC differentiates the same username populated by multiple user sources. The Users page provides an option to let you toggle between showing and hiding those extra characters. 

To hide/show the extra characters in the usernames of users added on FAC, click Hide/Show Full FAC Username. 

# Viewing a user's applications

1. Click User Management >Users. 

2. Identify the user of interest. 

3. Click the numeric value in the REF COUNT column. 

# Using a temporary token

The temporary token feature enables end-users, who do not have their authentication devices with them, to use MFA function temporarily. The Temporary Token icon can be found in the Users >Edit page. The Temporary Token icon is greyed out when the feature is disabled, and turns green when it is enabled. When activated, the user will receive OTP for MFA authentication either by email or SMS. Temporary token is deactivated when the user is using an authentication device for MFA authentication, or when the temporary token has expired. 

# To assign a temporary token to a user:

1. Click User Management $>$ Users. 

2. Locate the user, click the tool icon, and select Edit. 

3. In the Status field, click the grey temporary token icon. 

4. Select aTemporary Auth Method, and set the Expiration Time. 

5. Click Apply. 

# Editing a user

1. Click User Management >Users. 

2. Locate the user. 

3. Click the tool icon and select Edit. 

4. Make the desired changes as described in the following table, and click Apply. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/004ebc0155e866f5fcf6200d998e610eef97b41e29c573a05be312ca1b47454c.jpg)


Changes that you've made here become effective when you click Apply. An error message will pop up if the system encounters an error when validating the changes. In that case, you must correct the error and try to apply the changes again. 

# Deleting users from FIC

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/e47f461b36ce4027ff74a60e0a08cd3ab9cbf366cdfcca27228a96c62e0c805c.jpg)


l Before deleting a user, pay special attention to the confirmation message. 

l Make sure that the user is not in use any more. Deleting a user in use will result in authentication failure of the user. 

l The same user may be referenced by multiple Fortinet devices. Make sure that the user is not in use by any other Fortinet devices before deleting it. 

Users that are deleted from a FortiGate can still show up on the FIC portal if the two are out of sync. To prevent this, you can either run the execute fortitoken-cloud sync command on the FortiGate or remove users directly from the FIC portal. 

1. Click User Management $>$ Users. 

2. Highlight the user that has already been deleted from FortiGate. 

3. Click the tool icon and select Delete. 

4. Click Yes. 

# Managing admin groups

FortiIdentity Cloud has two levels of admins: global_admin (global administrator) and sub_admin (subadministator). Anyone from a customer organization with a valid user account on FortiCloud (FC) can log on to the FIC portal using their FC username and password. By default, the FC account holder from your organization who logs onto the FIC portal first automatically becomes the global_admin of your FIC account. In addition, the main FC account holder of your organization is the de facto global_admin of your FIC account. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/4fa40f554110625979aba322417a554b52558cbd436d4766bfa5d841504dedb1.jpg)


The Administrators menu is accessible to global_admin users only; sub_admin users will not be able to see this menu. 

The Administrators page shows all the admin groups that the global_admin has created. It also provides the tools for the global_admin to manage admin groups. By default, all admins created by the global_admin become sub_admins. 

You (the global_admin) can access the Administrators page by click Administrators on the main menu. 

The following table highlights the information of sub-admin group configuration shown on the Administrators page. 

<table><tr><td>Column Header</td><td>Description</td></tr><tr><td>NAME</td><td>The name of an admin group.</td></tr><tr><td>DESCRIPTION</td><td>The description of the group. (Optional)</td></tr><tr><td>LEVEL</td><td>The level of administration of the group:
·global_admin—The highest level of administration.
  Note:The global_admin group is the default admin account, and cannot be deleted.
·sub_admin—Any admin group that the global admin has added. Users in a sub-admin group are all sub-admin users. They can only access the realms assigned to their group, and manage the applications in those realms and the users on those applications.</td></tr><tr><td>MEMBER COUNT</td><td>The number of sub-admins in the group.
Note: The numeric value indicates the number of users (sub-admins) in a given admin group. Clicking the value opens a pop-up window that shows the usernames, email addresses, and user IDs of those users.</td></tr><tr><td>Tools</td><td>The tool bar slides in from the right end of the row when you mouse over the entry in the table. It shows the following tools:
·Edit—Edits the administrator group.
·Delete—Deletes the administrator group.</td></tr></table>

l Creating a sub-admin group on page 113 

l Adding users to the admin group on page 113 

l Adding realms to the admin group on page 113 

l Editing sub-admin group configuration on page 114 

l Deleting a sub-admin group on page 114 

# Creating a sub-admin group

1. Click User Management $>$ Administrators, and click Add Admin Group. 

2. Specify the group name. 

Note: The group name can only contain lower-case letters from "a" to "z" and/or numeric values from "0" to "9", and special characters such as underscore "_" and/or hyphen "-". It must be between 3 and 36 characters in length. 

3. (Optional) Enter a brief description of the group. 

4. Click Save. 

Note: The sub-admin group that you've just created appears on the Administrators page. Your then need to add sub-admin users and assign realms to the group, as discussed in the following sections. 

# Adding users to the admin group

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/c0768c3d8c6be6f7c9aed66032769e595fdd962134383e78a7621253ecb9821a.jpg)


You must have sub-admin users already in your account to add them to a sub-admin group. 

1. Locate the administrator that you've just created, click the tool icon, and select Edit. 

2. Click Manage Admin. 

3. Select the admin(s), and click Apply. 

# Adding realms to the admin group

Once you have added sub-admins to a group, you must assign realms to the group to enable the sub-admins to manage the applications and FIC end users in those realms. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/c2ff4f63fb7148c5c278303a66f8e84759e756d74e962b52cd5dfabe74b9a915.jpg)


l Only the global admin can add realms to an admin group. 

l You must have realms created first before assigning them to a sub-admin group. See Managing realms on page 117. 

l Sub-admin users cannot see any data on the FIC portal until/unless the global admin has assigned realms to their group. 

1. Click Manage Realm. 

2. Select the realm(s), and click Apply. 

# Editing sub-admin group configuration

You can edit an admin group by changing its name and description, and/or by adding or deleting sub-admins and realms in the group. 

1. Click User Management $>$ Administrators. 

2. Locate the group of interest. 

3. Click the tools icon and select Edit. 

4. Make the desired changes, and click Apply. 

# Deleting a sub-admin group

The global admin can delete any sub-admin group, except the default 'global_admin" group. Also, when deleting an admin group with sub-admins in it, you must delete the sub-admin users from the group first before deleting the group. 

1. Click User Management $>$ Administrators. 

2. Locate the admin group. 

3. Click the tool icon, and click Delete. 

4. Click Yes. 

# FortiProducts

The FortiProducts page shows information about all Fortinet products as applications in your FIC account. You can open the FortiProducts page by clicking Applications $>$ FortiProducts on the main menu. 

The following table highlights the information on the FortiProducts page. 

<table><tr><td>Column</td><td>Description</td></tr><tr><td>Checkbox</td><td>Unchecked by default. If checked, the application becomes selected and the DELETE button is enabled. You can then click the DELETE button to remove the selected applications. For more information, see Deleting a FortiProduct on page 116.
Note: You can select all the applications at once by checking the checkbox in the column header.</td></tr><tr><td>ALIAS</td><td>The alias of the application.</td></tr><tr><td>NAME</td><td>The name of the application.</td></tr><tr><td>TYPE</td><td>The type of application, which can be any of the following:
• FortiAuthenticator
• FortiGate
• FortiGateVM
• FortiSandbox
Note: FIC assigns applications type based on the serial number and model of the product.</td></tr><tr><td>COUNT</td><td>The number of FIC end-users on the applications.
Note: Clicking the numeric value opens a dialog which shows the list of FIC end-users on an applications, along with some basic user information.</td></tr><tr><td>REALM NAME</td><td>The name of the realm to which the applications is assigned.</td></tr><tr><td>Tools</td><td>The tool bar slides in from the right end of the row when you hover the cursor over an entry. It provides the following tools:
• Edit — Change certain settings of the application.
• Details — Shows some detailed information of the application.
• Delete — Deletes the applications.</td></tr><tr><td colspan="2">· FIC is able to detect an FortiGate device as soon as the FIC API activates it for FIC, and populates the applications page with information of the device.
· You can sort the table by clicking any of the column headers.</td></tr></table>

# Editing a FortiProduct

1. Click Applications >FortiProducts. 

2. Identify the FortiProduct. 

3. Click the tool icon, and select Edit. 

4. Make the desired changes. 

5. Click Apply. 

# Viewing additional information about an application

1. On the FortiProducts page, identify the FortiProduct. 

2. Click the tool icon, and select Details. 

# Deleting a FortiProduct

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/95264bec0850b1f8215e5ff8b8b5ae17b4c5447588cc972621ad7d48fa65d42c.jpg)


Deleting an application removes all FIC end-users from it unless a user is also on another application. 

1. Click Applications $>$ FortiProducts. 

2. Identify the FortiProduct. 

3. Click the tool icon, and select Delete. 

4. Be sure to read the message. 

5. Click Yes. 

# Assigning a FortiProduct to a realm

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/0118460b05a218c043bcf6e78e8c76e3dc563580343650005b6a1ada35882c8a.jpg)


A FortiProduct must be assigned to a realm. Otherwise, you cannot add users to or sync users from it. For more information, see Managing realms on page 117. 

1. Click Applications $>$ FortiProducts. 

2. Locate the unassigned FortiProduct. 

3. Click the tool icon, and select Edit . 

4. Click the Realm drop-down menu, and select a realm. 

5. Read the message. 

6. Click Yes. 

7. Click Apply. 

# Managing realms

In FortiIdentity Cloud, a realm is a container that has a set of users that can be referenced to other users in the same realm and can be controlled by the same realm settings, including MFA method and adaptive auth profile. With realms, admin users can control settings such as user quota and MFA method. FIC comes with a default realm for your convenience. 

The Realms page shows information about the realms under your management. It also provides tools for managing realms. If you are a global admin, you can see all realms assigned to all sub-admin groups in your account; if you are a sub-admin user, you can see the realms assigned to your sub-admin group only. 

You can open the Realms page by clicking User Management $>$ Realms. 

The following table highlights the information on the Realms page. 

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>Check box</td><td>Enables you to select a realm. 
Note: The Delete button above the table becomes activated when a realm is selected. You can click the button to delete the realm. Alternatively, you can delete a realm by clicking the corresponding Delete icon in the Actions column. For more information, see Deleting a realm on page 118.</td></tr><tr><td>NAME</td><td>The name of a realm.</td></tr><tr><td>USER COUNT</td><td>The number of users in the realm.</td></tr><tr><td>USER QUOTA</td><td>The number of user quota allocated to the realm.</td></tr><tr><td>DESCRIPTION</td><td>A brief description about the realm that the global admin added when creating the realm.</td></tr><tr><td>APPLICATION COUNT</td><td>The number of applications assigned to the realm.</td></tr><tr><td>Tool</td><td>The tool bar slides in from the right end of the row when you hover the cursor over an entry. It has the following tools: 
• Edit Realm—Edits the name and/or description of the selected realm. If you are on a time-based subscription, you are also able to set or change the user quota allocation to the selected realm within the set value range. 
• Refresh Realm—Get the latest data about the realm. 
• Show Permission—Opens a dialog which shows the sub-admin groups that have access to the realm. You can also remove sub-admin groups from the access list by deleting them.</td></tr><tr><td></td><td>• Settings—Opens the Settings page which shows the settings of the realm. See . 
• Delete—Deletes the realm. See Deleting a realm on page 118.</td></tr></table>

l Creating a custom realm on page 118 

l Editing a realm on page 118 

l Deleting a realm on page 118 

l Viewing realm permission on page 119 

l Removing sub-admin groups from a realm access list on page 119 

l Viewing realm settings on page 119 

# Creating a custom realm

1. Click User Management Realms. 

2. Click Add Realm. 

3. Specify the name of the realm. 

4. (Optional) Enter a brief description. 

5. Click Save. 

6. On the Realms page, locate the realm that you have just created. 

7. Click the tool icon, and select the Edit. 

8. Set the user quota to be allocated to the realm. 

9. Click Save. 

# Editing a realm

1. On the Realms page, identify the realm. 

2. Click the tool icon, and select Edit . 

3. Make the desired changes to the realm name and the description. 

4. Click Save. 

# Deleting a realm

1. On the Realms page, identify the realm. 

2. Click the tool icon, and select Delete. 

3. Click Yes. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/eae7e20ec4b2eeb740015a9c89df8d8ff32751693008f6314084e615128eb777.jpg)


l The default realm cannot be modified or deleted. 

l If a realm has applications assigned to it, you must delete the applications from the realm before deleting the realm. 

# Viewing realm permission

1. On the Realms page, identify the realm. 

2. Click the tool icon, and selectShow Permission. 

3. View the sub-admin groups that have access to the realm in the Access List for Realm dialog. 

4. Click Close. when done. 

# Removing sub-admin groups from a realm access list

1. On the Realms page, identify the realm. 

2. Click the tool icon, and select how Permission. 

3. In the Access List for Realm dialog, identify the sub-admin group(s), and click the X sign (Delete). 

# Viewing realm settings

1. On the Realms page, identify the realm. 

2. Click the tool icon, and select Settings. 

# Managing user groups

The User Groups page shows the user groups that you have created. It shows the following information: 

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>NAME</td><td>Name of the user group.</td></tr><tr><td>DESCRIPTION</td><td>Description of the group.</td></tr><tr><td>REALM</td><td>Realm the user group is associated with.</td></tr><tr><td>USER COUNT</td><td>Number of users in the group.</td></tr><tr><td>Tool Button</td><td>The tool button (three dots) on the far right of the row provides the following options: 
• Edit. See Editing a user group on page 120. 
• Delete. See Deleting a user group on page 120.</td></tr></table>

l Adding a user group on page 120 

l Editing a user group on page 120 

l Deleting a user group on page 120 

# Adding a user group

1. Click User Management >User Groups. 

2. Click Add User Group. 

3. Under the Group Information tab, enter the required information, and click Next. 

4. Under the Users tab, select the user(s) and click Next. 

5. Under the Permissions tab, select an option in the CUSTOMIZED PERMISSION column. 

6. Click Save. 

# Editing a user group

1. Click User Management >User Groups. 

2. Identify the user group. 

3. Click the tool icon, and select Edit. 

4. Make the desired changes. 

5. Click Save. 

# Deleting a user group

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/ee1248126f24343314ddd077f4a0e4e7894164fdaa034ea3789ba7c08a21fb1f.jpg)


To delete a user group, you must remove all users from the user group first. 

1. Click User Management $>$ User Groups. 

2. Identify the user group. 

3. Click the tool icon, and select Edit . 

4. Delete all users in the group. to remove them from the user group. 

5. On the User Groups page, click the tool icon and select Delete. 

6. Click Yes. 

# Web Applications

The Applications Web page enables you to manage web applications in your account. You can open the page by clicking Applications $>$ Web on the main menu. 

The following table highlights the information on the Web page. 

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>NAME</td><td>The name of a web app.</td></tr><tr><td>CLIENT ID</td><td>A unique, read-only ID that FIC has generated for an application.</td></tr><tr><td>COUNT</td><td>The number of FIC end-users on the application.</td></tr><tr><td>REALM NAME</td><td>The name of the realm to which the application is assigned.</td></tr><tr><td>SECRETE</td><td>Part of the secret.
Note: Click the icon to regenerate the secret for the application.</td></tr><tr><td>AUTH SCOPE</td><td>Can be either of the following:
• Self
• Realm</td></tr><tr><td>LAST UPDATE</td><td>The time when the application was last updated.</td></tr><tr><td>Tools</td><td>The tool bar slides in from the right end of the row when you hover the cursor over an entry. It provides the following tools:
• Edit—Edits the settings of a web app as application
• Delete—Deletes the web app as application.</td></tr></table>

l Adding a web app on page 121 

l Regenerating API credentials on page 122 

l Editing a web app on page 122 

l Deleting a web app on page 122 

# Adding a web app

When a new application is added, FIC assigns it the default name "MyAuthClient" which can be edited. If you add more applications of the same type, FIC will append a sequence number starting with "1" to the subsequent application names, e.g., "MyAuthClient1", "MyAuthClient2", and so on. 

You need to select a realm from the list of realms in your account and assign the new application to it. Otherwise, the application will be assigned to the default realm. You must assign the application to a custom realm to add end-users to it. 

When creating an application, FIC generates a unique read-only Client ID. It also generates the API credentials which the application needs when accessing the FortiIdentity Cloud API server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/598b5e7ae10d55b75f8252b1f6d88965e3e6980466462271f4b603a331dd12da.jpg)


Paid customers have full access to FortiIdentity Cloud APIs; trial customers only have limited access to the APIs with certain restrictions. For more information, refer to Trial account API request limit on page 42. 

1. Click Applications $>$ Web. 

2. Click Add Web Application. 

3. Make the required entries or selections. 

4. Click Save. 

# Regenerating API credentials

1. Click Applications > Web. 

2. Locate the web application. 

3. In the SECRETE column, click the regenerate secret icon, and select either of the following: 

l Display on portal—Shows the secret on the GUI. 

l Send to email—Sends the secret to the email address that you have specified. You must open the email to retrieve it. The email message contains instructions on how to use the secret. 

4. Click Save. 

# Editing a web app

1. Click Applications > Web. 

2. Locate the web application. 

3. Click the tool icon, and select Edit. 

4. Make the desired changes. 

5. Click Save. 

# Deleting a web app

1. Click Applications $>$ Web. 

2. Locate the web application. 

3. Click the tool icon, and select Delete. 

4. Read the message. 

5. Click Yes. 

# Configuring secret rotation policy

The secret rotation feature enhances security by allowing administrators to enforce automatic rotation policies for secrets associated with Web, Management, and SCIM apps. This section explains how to configure and manage secret rotation policies to maintain the security of your FIC applications. 

# Enabling secret rotation policy

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/6108f1b259093d1ff854c669a8b828bd4d893aa2bf63cddd08d3125bfdf41f07.jpg)


1. Log into the FIC admin portal, create a Web, Management, or SCIM app (Applications>Web >Add Web Application; Applications>Management>Add Mgmt Application; Applications>SCIM>Add SCIM Application). The image above shows the dialog of Add New Web Application. 

2. Enable the Secret Policy by selecting one of the following policy options: 

l Disabled — The client secret is permanent and will not expire until the admin changes it. 

l Permissive — The admin can choose to configure secret expiry from 30 to 365 days. Notification about upcoming secret expiry will be sent to the admin, but the client secret will continue to function even after expiry. 

l Enforce — The admin can choose to configure secret expiry from 30 to 365 days. The admin will be notified before the secret expires. After expiry, the secret cannot be used anymore and a new secret is needed. 

3. Set the rotation interval (Policy Lifetime) which ranges from 30 to 365 days. Refer to the following recommendations: 

l High-security environments: 30 to 90 days 

l Standard environments: 90 to 180 days 

l Low-risk environments: 180 to 365 days 

4. Click Save. 

# Expiration email notification

For a Permissive or Enforce secret rotation policy, you will receive two notifications before the policy expires: 

l 30-day notification — The first notification is sent approximately 30 days before secret expiration to alert administrators about impending expiration and encourage initiation of the secret rotation process. 

l 7-day notification — The final notification is sent 7 days before secret expiration to reinforces the urgency of updating the secret. 

# Restoring expired secret rotation policies in Enforce mode

1. Log into the FIC admin portal. 

2. Navigate to Applications $>$ Web, Management, or SCIM. 

3. Locate the application, click the three vertical dots on the far-right of the entry, and select Edit. 

4. Manually update the expired secret rotation policy. 

5. Distribute the new secret to all relevant applications. 

6. Verify that the updated application is functioning correctly. 

# Best practice to rotate secrets with zero downtime

When a secret is about to expire, rotating the secret could lead to a brief period of downtime between when the secret is rotated in FIC and when it's updated in the related application. The following steps could prevent system downtime: 

l Before the secret expires, create another secret with a similar scope and realm setting as applicable. 

l Update the new secret in the applications before the old one expires. This ensure that both secrets will be active, leading to no downtime during secret rotation. 

# Configuring per-SP authentication settings

The per-SP setting feature allows system administrators to configure and manage SSO application settings on a per-service provider basis. This granular control mechanism enables organizations to apply unique configurations, policies, and restrictions to individual applications other than what is set at the realm level. 

# Key benefits

l Granular control — Apply specific settings to individual service providers rather than using blanket configurations across the entire realm where the application is created. 

l Policy enforcement — Implement targeted security policies and compliance requirements per service provider. 

l Customized experience — Deliver tailored functionality and user interfaces to different service providers. 

# To enable per-SP settings:

1. Navigate to Applications $>$ SSO. 

2. Click Add SSO Application. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/da36a1321d38720c543326a7256bc97b254649c2b2779b4915f8068b82afa82a.jpg)


3. Under the Authentication tab, select the options for MFA Provider, IdP Proxy, and Local IdP. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/cb37b49a7b9edd87b56ca24c9439582d2a003d9d6074286b4af56de6badcd804.jpg)


l By default, the application will inherit the MFA Provider, IdP Proxy, and Local IdP settings set in the realm. If a setting is updated under the Authentication tab of the SP, it will take precedence over the settings configured at the realm level. 

l The same applies to End-User Portal configuration as well. For each end-user portal, the authentication settings can be uniquely defined under the Authentication tab of the Add User Portal page (End-User Portals>Add User Portal). 

# Selecting SP-specifc authentication settings

The following are the authentication settings that can be controlled per SP: 

l MFA Provider — Select Allowed MFA Methods 

l IdP Proxy — Enable/Disable MFA 

l Local IdP — Select Authentication Scheme 

# An example use case

Normally, you can set a Password only authentication policy in the realm Authentication settings so that the users from the FIC’s Local IdP user source can log in without the need for MFA. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/e802a9d6c6a73d9e45c3d95cfe5cf4e2b1831a040600569863b1e0a1b38367ce.jpg)


However, if there is a critical finance application configured with FIC’s Local IdP in the same realm for which the compliance team has made MFA a mandatory requirement, you can set the Authentication Scheme to Password with Allowed MFA methodsfor the finance application without the need to change the setting for the entire realm. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/be45111298d67239853af6df6515c8944ff907d55ae7804a78973adb7d88dac9.jpg)


# Management Applications

In FortiIdentity Cloud, a management application is a special type of web application. It is a solution for remote API access and management of customer resources, such as realms, applications, users, and tokens, etc. You can set the scope of management applications to your entire account or the realm that you specify. 

l Creating a management application on page 127 

l Regenerating management application secret on page 127 

l Deleting a management application on page 127 

# Creating a management application

1. Click Applications $>$ Management. 

2. Click Add Mgmt Application. 

3. Specify the name of the application. 

4. Select a Management Scope. 

5. Click Save. 

# Regenerating management application secret

1. Click Applications >Management. 

2. Identity the application. 

3. In the SECRET column, click the regenerate icon. 

4. Select a method for receiving the new secret. 

5. Click Save. 

# Deleting a management application

1. Click Applications >Management. 

2. Identify the application. 

3. Click the tool icon, and select Delete. 

4. Read the message. 

5. Click Yes. 

# SCIM client integration

FortiIdentity Cloud has integrated with SCIM client applications. SCIM, which stands for System for Crossdomain Identity Management, is an open standard for cloud-based user provisioning. SCIM provides a standardized, secure methodology for exchanging information between IT systems or identity domains. This ensures interoperability across domains without expensive custom integrations. SCIM auto-provisioning increases productivity across the entire organization. Besides freeing up IT resources to focus on more missioncritical tasks. SCIM, in tandem with access management systems, can reduce the time needed to grant access to backend infrastructure and boost employee productivity at the same time. 

l Features and benefits on page 128 

l Use case on page 129 

l Supported SCIM client applications on page 129 

l Integrating FIC with SCIM clients on page 130 

l Demo configurations on page 132 

l Known issues and special notes on page 147 

# Features and benefits

FIC and SCIM client integration offers the following features and benefits: 

# User provisioning

Automated creation of user accounts in target systems based on changes in the identity provider (IdP). When a new user is added to the IdP or updates are made to existing user attributes, the SCIM server communicates these changes to the connected applications or services, ensuring that user accounts are consistently provisioned across the ecosystem. 

# User deprovisioning

When a user is deactivated or removed from the identity provider, the SCIM server ensures that corresponding actions are taken in connected systems to deactivate or delete the user account. 

# Attribute synchronization

Synchronize user attributes (such as name, email, group memberships, roles, etc.) between the identity provider and connected systems. Changes made to user attributes in one system are propagated to other systems, ensuring consistency and accuracy of user data across the organization's IT infrastructure. 

# Group management

Manage user groups and their memberships across different systems. Group-provisioning and deprovisioning functionalities enable organizations to efficiently manage access permissions by automatically updating group 

memberships based on changes in the identity provider. 

# Security

Implement security measures such as authentication, authorization, and secure communication protocols (e.g., HTTPS) to ensure the confidentiality, integrity, and availability of sensitive identity data exchanged between systems. 

# Standards compliance

SCIM is built on standard web protocols such as HTTP and JSON, making it interoperable with and widely supported by various identity management solutions, cloud services, and applications. A SCIM server streamlines identity management processes, reduces manual effort, enhances security, and improves the efficiency of user lifecycle management in organizations with complex IT environments. Compliance with SCIM specifications ensures seamless integration and compatibility with other SCIM-compliant systems. 

# Supported SCIM client applications

FIC and SCIM integration involves configuration of FIC as the SCIM server and one or more SCIM-compliant cloud-based applications as SCIM clients. For current release, FIC has been fully tested with the following SCIM client applications: 

l Okta 

l Azure 

l FortiAuthenticator 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/b47490bc1f25d62f1d9da5ea8dad3ab585b998a03412da29b5139167d0194c15.jpg)


FortiIdentity Cloud is fully compliant with SCIM specifications and, therefore, can work with any SCIM client application on the market. 

# Use case

Imagine a large multinational corporation with offices spread across the globe. Each office has its own identity management system, handling employee accounts, permissions, and access to resources. However, managing user identities across these disparate systems is not an easy task. This is where SCIM comes in handy. 

In this scenario, the corporation decides to implement SCIM to streamline the management of user identities across all its offices. Here's how it works: 

l Centralized identity management — With SCIM, the corporation can establish a central identity management system that serves as the authoritative source of user identities. The system contains a master user directory where all employee identities are stored. 

l Automated user provisioning — Whenever a new employee joins the company, their information is entered into the central identity management system. SCIM allows for automated provisioning, meaning that user accounts can be automatically created in the various office-specific identity systems without manual intervention. 

l Consistent user data — SCIM ensures that user data remains consistent across all systems. If an employee updates their profile information (such as changing their job title or contact details), those changes are automatically propagated to all relevant systems via SCIM. 

l Simplified access management — With SCIM, access permissions can be managed centrally. When an employee leaves a company or changes roles in the company, access privileges are updated in real time across all the systems, reducing the risk of unauthorized access. 

l Interoperability — SCIM provides a standardized way for different identity management systems to communicate with each other. This ensures interoperability between systems from different vendors, allowing the corporation to use the best-in-class solutions for each office while still maintaining a cohesive identity management strategy. 

l Audit trail and compliance — SCIM provides a comprehensive audit trail, allowing administrators to track changes to user identities and access permissions. This is crucial for compliance purposes because it ensures that the corporation meets regulatory requirements related to data security and privacy. 

Overall, by implementing SCIM, the corporation can achieve greater efficiency, consistency, and security in managing user identities across its distributed infrastructure 

# Integrating FIC with SCIM clients

Suppose your organization is using Okta, Azure, and/or FortiAuthenticator to manage user identity, you must integrate these applications with FIC and sync their users or user groups to FIC. In so doing, you are turning FIC into a SCIM server and those applications SCIM clients. The integration enables end-users of those applications to authenticate themselves through FIC — the SCIM server. 

FIC-SCIM client integration requires the following two major steps: 

1. Configure FIC as the SCIM server. 

2. Configure one or more SCIM client applications (i.e., Okta, Azure, or FortiAuthenticator) as SCIM client(s). 

For detailed steps for configuring the SCIM server and SCIM clients, refer to the following sections: 

l Configuring FIC as SCIM server on page 130 

l Configuring Okta as SCIM client on page 131 

l Configuring Azure as SCIM client on page 131 

l Configuring FortiAuthenticator as SCIM client on page 131 

# Configuring FIC as SCIM server

1. Go to https://FIC.fortinet.com. 

2. From the main menu, select Applications $>$ SCIM. 

3. Select Add SCIM Application. 

4. Make the desired entries or selections. 

5. Click Save. 

# Configuring Okta as SCIM client

1. Log into your Okta admin account. 

2. Select Application $>$ Browse App Catalog, search for SCIM 2.0 Test App ( Header Auth), and add the application. 

3. Select Add Integrations $>$ Provisioning $>$ Enable API integration, and configure the following: 

a. Base URL: https://fic.fortinet.com:9696/api/v2/scim/ 

b. API Token: (Bearer+space-Copied Secret) 

c. Click Test API Credentials 

4. Assignments: 

a. Add the users (Tom/Mike ) or group. 

b. Remove the users or group. 

# Configuring Azure as SCIM client

1. Go to https://portal.azure.com, and log into your corp account. 

2. Click Enterprise Applications $>$ New Applications to create a new application. 

3. Upon creation of the new application, click Provisioning $>$ Select Automatic $>$ Admin Credentials, and configure the following: 

a. Tenant URL: https://fic.fortinet.com:9696/api/v2/scim/ 

b. Secret Token: Copied Secret 

c. Test Connection 

4. Manage users and groups: 

a. To add a user or group, click Add user/group, select the user or group, and click Assign. 

b. To remove a user, select the user and remove the assignment. 

# Configuring FortiAuthenticator as SCIM client

1. Log into your FAC admin account. 

2. Click Authentication $>$ SCIM $>$ Service Provider $>$ Create New. 

3. In the Create New SCIM Service Provider window, configure the following: 

a. Name:test-scim 

b. SCIM endpoint: https://fic.fortinet.com:9696/api/v2/scim/ 

c. Access Token: copied secret 

4. Click Sync to automatically add exiting users to the SCIM server. 

# Demo configurations

This sections provides sample configurations for FIC and SCIM client integration. 

l Demo: Configuring FIC as the SCIM server on page 132 

l Demo: Configuring Okta as SCIM client on page 133 

l Demo: Configuring Azure as SCIM client on page 137 

l Demo: Configuring FortiAuthenticator as SCIM client on page 144 

# Demo: Configuring FIC as the SCIM server

1. Go to http://fic.fortinet.com and log in. 

2. Click Applications>SCIM >Add SCIM Application, and configure the following: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/f2eb2be8fb3745f79f6d7739a6aabaa5f1a6bcae3a441475a041b6fba68c4582.jpg)


l Name: test-scim1, for example 

l Realm : <default> 

l Adaptive Auth Profile: --None-- 

3. Click Save. The following page opens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/a4c87eaf710f3f50d26d71b9cd4b0cd3b29f22137ae0bab10fa48a44d9e50c6a.jpg)


4. Copy the secret. Be sure to apply the secret to the SCIM clients (i.e., Okta, Azure, or FortiAuthenticator) that you are going to configure. 

# Demo: Configuring Okta as SCIM client

1. Go to http://okta.com, and log in with your Corp account. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/5d948598a55f357970d9e5ca5732e41a5e4938667ca71302b2035a56422118d9.jpg)


2. Click Applications $>$ Browse App Catalog. 

Applications 

Developer Edition provides a limited number of apps. 

Deactivate unused apps or check outour plans page.Contactus to findaplanthat is right for yourorganization. 

Create App Integration 

Browse App Catalog 

3. Search for SCIM 2.0 Test App (Header Auth). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/fa51cef8a7cd85e8502e28523c03912fc6bbab644c4f291d28f2cdaef708f405.jpg)


4. Click SCIM 2.0 Test App (Header Auth) and Add Integration. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/4ccd110ee562ac6456555836c69e247c340daa5ce7f46d1cc3aef9f10e64c64a.jpg)


5. Okta Add SCIM Provisioning: 

a. After your integration is created, click the General tab. 

b. Click Edit. 

c. In the Provisioning section, select SCIM and click Save. 

Add SCIM 2.0 Test App (Header Auth) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/6380bf478bf0f6dd65d528658351a9efa74b3f967b28e3235c4468ae18c2225b.jpg)


# General settings· Required

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/08ab3bac9122acda2ef3a612b461195e500e91d3a2b500b390b8571e363f2f63.jpg)


6. Choose Provisioning options: 

l From the integration settings page, choose the Provisioning tab. The SCIM connection settings appear under Settings Integration. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/8ee64345c06775ef47cbb6f2542c3b77b88b81903ca73e512935a0121667dc07.jpg)


# 7. Click Edit.

l Specify the SCIM connector base URL and the field name of the unique identifier for your users on your SCIM server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/52a7f4e2b36c283bd56cf188edf894b925ae84f4632e5a4ff24ea560c9ee208d.jpg)


8. Assign the users to the applications by selecting Applications $>$ Assignments $>$ Assign to People, and click Assign. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/5002707b382b4902506c5f4b7e43a8ff771ef1061987cd135d50772b39b50e15.jpg)


# 9. Add the users:

a. Create the Okta new user and add the email id field. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/afb7ad587ab64f3c38ad6e9f986d4d63be744d16c73613fe481f8598bc202d40.jpg)


# 10. Add the groups:

a. Create the okta new group and add the user to the group 

b. Assign the users to the applications by selecting Applications $>$ Assignments $>$ Assign to group, and Assign. 

# Assign SClM 2.0 Test App (Header Auth) to Groups?

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/73a21786532f3e65a1806bd06c9e416955c1e86be5bf7b64bd0aa66d5bf20da6.jpg)


11. Remove the users and groups from the app: 

a. Click the X button remove the user or group. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/d76d89d2a1a5525b8c743d734f40d1e6630422a624e1be8a28f40586f6250a2b.jpg)


# Demo: Configuring Azure as SCIM client

1. Go to https://portal.azure.com. 

2. Click Enterprise Applications. 

# Azure services

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/076fa0a376c9c5eb2a814558a9dd07f653151633d33aa343bce43fde300f42f5.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/9de1ef9545f1a852c2dddc04fd702ef8cb96ceac8b169521dbac7ff1599661c2.jpg)



Enterprise applications


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/8535e1cde1dfce64196ca5f91deb0c33ade4b9dfeb6e236fde08993f188d42a0.jpg)



Enterprise applications


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/2084feafba676bc0d1bcd754df1d065eece8b1668e120913a3bba17aa15abb41.jpg)



View


3. Click Create your Own applications. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/c20d53758e884b4ad8c962b168ef30b1fce20ea09ed29736591b5a37214d478a.jpg)


# Microsoft Azure

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/efbab34b8670d9d5607efc8025de3824e301bb574fa97d7907ab7aa4d1a98aa3.jpg)


Enterprise applications | All applici 

Overview 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/9d5a9c75f778276a2d87e98aa183bbdc6baa565e01d123924904fc9cc81fa8bc.jpg)


New application 

# Browse Microsoft Entra Gallery

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/32f4c54f80a41db08b2c9f46d3fd3962f694673463cbebf654ea99fafd1037c8.jpg)


Create your own application 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/0ac3e12d8f60cc46259d8c11983bc77b923b2ce56696147372649e75f8535984.jpg)


Got feedback 

TheMicrosoft Fntra Ann Gallerv isa catalng nf thousand 

# Create your own application

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/28e20643e00764b00286f741c46f92ae2e39f93db35f2d75ab961a2ed1c9a3b0.jpg)


Got feedback? 

If you are developing your own application,using Application Proxy,or wal application that is not in the gallery，you cancreate your own application h 

What'sthe name of your app? 

ftc-scim-test2 

What are you looking todo with your application? 

$\bigcirc$ Configure Application Proxy forsecure remoteaccess toanon-premis 

$\bigcirc$ Register an application to integrate with Microsoft Entra ID (App you'r 

$\circledcirc$ Integrateanyother application you don'tfind in the galery (Non-galle 

Create 

# 4. Review the application that you've just created.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/0860ebaf510786687be0cdc97b563472c7a3066bee64a7a923652dbf59e48e62.jpg)


# ftc-scim-test2 | Overview

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/60425bb9e8068b6131fca6ee13afe7dec95f390275772f9842990f86faed4f56.jpg)


# 5. Click Provisioning and select Automatic Provisioning Mode.

# Provisioning

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/fcff458efccbcf752f11b4658cd0b069b2281793aac7325535e9eb323ea49b15.jpg)


Save 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/ec21e1b29d6685344824bf37374e1533f796845119356e2ec86a6b67789fca1f.jpg)


Discard 

Provisioning Mode 

Automatic 

UseMicrosoft Entra tomanage thecreationand synchronizationof useraccounts inftc-scim-test2 based on userand groupassignment. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/a39b23566d7c974f4234d049fa9ac0d67e7c181515d634ac481c8f1cf781cbda.jpg)


Admin Credentials 

Admin Credentials 

Microsoft Entra needs thefollwing informationtoconnect toftc-scim-test2'sAPland synchronize userdata. 

Tenant URL* 

https://ftc.fortinet.com:9696/api/v2/scim/ 

SecretToken 

Test Connection 

# 6. Add the users to the applications:

a. Go to the applications and click the newly created the application FIC-scim-test2. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/7cc1490b3870b3509af20bdbc98cf80da0b825f0d489ddcd4cdf33f5ca515eca.jpg)


# ftc-scim-test2| Users and groups

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/20cb5d1d292a9540f3ce15db2d2f1a28f0a5441d76942a0c80f17fc69b074e05.jpg)


b. Click Add user/group, select the user(s), and click Assign. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/98823bec63d17d4ed34dfa7cdd797dd67fbf52bf9d2d77d3bc51a91ea78e51b5.jpg)


c. Add to the assignment and click Assign. 

# Add Assignment

theapplication. 

# Users

Select a role 

# Assign

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/4ec42aef1aae304d7bdfa4bb03b8fc1dd2189d5c0de527f7c4fff2c360e2db61.jpg)


ftc-scim-test2 | Overview 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/69b7d108eae0ef72ee59903183343e8ff454ea4179b92d3da7e19ca6743f4361.jpg)


# Provisioning:

a. Click Provisioning and Restart. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/75cead4e74d99bb9833ef8dec59bee9a07506367f165cc8b2c86da0e3e54021b.jpg)


# ftc-scim-test2 | Overview

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/43791a5f3ff6b7cda7a6c90e4c29c6e3877bcd7c923712e4dfaf485bbe8e1323.jpg)


# Overview

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/fd67611c8169a2178d5cc04a98a89ffb66fba4ccff17ea299257e2819f3aa808.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/28fb700fafd18a417c856c33eef6984bb9fb2b26aac47d0231376d2e88087b81.jpg)


# Remove User:

| Users and groups 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/ba6fa7990babdebbb0670b4bef4ae20efd366c25663c2f40806e9c7c45623df4.jpg)


# On-Demand Provision:

Go to Enterprise Applications>All Applications>your-Applications>Provisioning>Provision on demand. 

Example: 

a. Search and select the user or group. 

8 ftc-scim-apr23 | Provision on demand 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/8a58d4ae390c86d6c1979ac24470dddd1df69dd55dea62c71a5ace3a4ad1331a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/0d482b5874f098eded24c3d256537a3d116ffb91d75b1eabf8aeff67f439dd17.jpg)


LearnMore 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/8c79e7ceba33cbc5a7793666ff491d349678de78d0d8edde3ec21ae5d9700803.jpg)


Got feedback? 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/22c2ec1302960f073052e28191814342695fd2c9aa11debe44b57e22f680e4f5.jpg)


Overview 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/02835130b33c933ba15d2b63f3f7b25e71cfe914a2fd4b619b2925c1e1deb1a7.jpg)


Provision on demand 

Provision on-demand fora subset of users or groups before roling it out broadly to your organizi membersat a time. 

Manage 

i No userorgroup willbe provisioned on-demandthat would not have been provisionedthroughthe regu 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/4162ed43f0483cdc734fb0cd6303b94c339847a64e4f619fda0c9e664406fce7.jpg)


Provisioning 

Select a user or group 

Search for user or group by name, userPrincipalName or mail 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/00dbf5e96eb068314076289a9300fee22e1baf1edb71ec7f592316fe78cdf7af.jpg)


Usersand groups 

b. For groups, select the members. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/02d8091a92066282e46bea071c113c1a4e525314a7b56d629c868c39ea4eee4e.jpg)


ftc-scim-apr23 | Provision on demand 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/da42149b923bb826214dcf7b84f1a0330ad0bf9dba133124211555f6f5366761.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/365a00ec136b9280b697bc22d45b7d60a0fd7143601a306cd8ad6505d41400c1.jpg)


Learn More 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/65d97f5648085721dfdbc4b4f8a90583a0b5843bab616d4f4a984f034687d158.jpg)


Got feedback? 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/be94d921e29439023fc655859d416705cff54630de40e803dd806baaaa5ea9a4.jpg)


Overview 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/8276312c4af1c6fe46cf358d714d48b90fc17db42905df9cc35923b789040396.jpg)


Provision on demand 

Provision on-demand for a subset of users or groups before rolling it out broadly to your organizal members at a time. 

Manage 

i Nouserorgroup willbeprovisionedon-demand that would nothavebeenprovisioned throughthereguli 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/c9d0eb78c197c2fee4864ce91ef38ce5f5dffaa1ec8d8d8dddf3626b84bc695e.jpg)


Provisioning 

Selected group 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/8018cbc12b5087fec9a24736c14109ec7e279a71e599f25513d26c111f5ae2c6.jpg)


azure-rc11-grp9 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/080d7567370c430784dfa12e1629434b2e93aef3bfc551ac9553f225c825704a.jpg)


Users and groups 

Selected users 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/f6feb52c47760500a7b0293c530441043547c67209b30c71721eef38286a55a1.jpg)


View members only 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/81cc4b4a7205604ee6f879d5f5b14bd9c48edeac2fc3c0adaf2535c09e847cc9.jpg)


Expression builder 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/83c2d0fca45ef5ecb1f3ae17025dae8cecb358bbfec7f55e0ab3449831cf2274.jpg)


View all users 

Monitor 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/54e03aabbfd37d3f3176b575c02c9bf53a6b13f0683248584a491a99187a1409.jpg)


Provisioning logs 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/f196924f1081a2c133875bcc0ca2572e39b5412a85c7917f817beffe46e31694.jpg)


Audit logs 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/2b8af61351866ae65961cc5e415f5e22bc7c30c1c227838e2cae34508c15cff5.jpg)


Insights 

Troublest 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/6975230138152f7f45d6aa12a93fa53b2ee081ea4204afdbad9d2bc3af338f2c.jpg)


New support request 

Provision 

c. Click Provision. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/44312a2bc0f98d19663b4db50027b3f9aea7d3aaa00bd372fbf3caff4246dbbc.jpg)


# Perform action

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/cd24c3aede17efb1d62e7059156b1c659592844aa7cb79d1ef7ba709645375d3.jpg)


# d. Check the Provision logs:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/afe7524398967d6bd5e162040b77f6fbe1dc79999ea0c8da27cd41cfbd5f7292.jpg)


ftc-scim-apr23|Provisioning logs 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/3d03dd83eabfd7f56a19580782826148db941cf82a16f7e185c2f740a9570321.jpg)


# Demo: Configuring FortiAuthenticator as SCIM client

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/bee26b48d09c3cff3947b41f4999718ba02059d51eb45f2951387cacdeece6ad.jpg)


l This demo is conducted using FortiAuthenticator VM v6.6.1, Build 1660 (GA) release. 

l For more information about FortiAuthenticator, visit https://docs.fortinet.com/document/fortiauthenticator/6.6.0/administrationguide/684814/service-providers. 

# Configure the SCIM service provider

1. Click Authentication>SCIM>Service Provider>Create New. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/c4faaca837c06aa5ecf4ab85beec373b69a12d5476fe214dcb1209e8a7f19ff1.jpg)


2. Make the entries and/or selections as described in the following table, and click Save. 

# Edit Service Provider

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>Name</td><td>Enter the name of the SCIM service provider (SP).</td></tr><tr><td>SCIM endpoint</td><td>Enter the SCIM SP IP address.</td></tr><tr><td>Access token</td><td>Enter the SCIM SP access token.</td></tr></table>

# Users/Groups To Synchronize

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>Remote auth. server</td><td>From the drop-down, select a remote authentication server (LDAP, RADIUS, or SAML) or select local users.</td></tr><tr><td>Synchronization set</td><td>Select from the following two options to synchronize users/groups:
• All users/groups (default)
• Custom (Note: If selected, you must select the user groups from the Available Groups list and move them to the Chosen Groups list. Only selected user groups and members of those user groups are syncsed. For remote LDAP servers, only groups with the list of users are included. These are groups without LDAP filter.)</td></tr></table>

# User Attributes Mapping

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>User name</td><td>Enter the user name. The default value is userName.</td></tr><tr><td>First name</td><td>Enter the user&#x27;s first name. The default value is name.givenName.</td></tr><tr><td>Last name</td><td>Enter the user&#x27;s last name. The default value is name.familyName.</td></tr><tr><td>Email</td><td>Enter the user&#x27;s email address. The default value is emails[type eq &quot;work&quot;].value.</td></tr><tr><td>Phone number</td><td>Enter the user&#x27;s phone number.</td></tr><tr><td>Mobile number</td><td>Enter the user&#x27;s mobile number. The default value is phoneNumbers[type eq&quot;mobile&quot;].value.</td></tr><tr><td>User display name</td><td>Enter the user&#x27;s display name. The default value is displayName.</td></tr><tr><td>Company</td><td>Enter the user&#x27;s company name. The default value is organization.</td></tr><tr><td>Department</td><td>Enter the user&#x27;s department. The default value is department.</td></tr><tr><td>Title</td><td>Enter the user&#x27;s title. The default value is title.</td></tr><tr><td>Active</td><td>Enter the user status. The default value is active. 
Custom fields configured in Authentication&gt;User Account Policies&gt;Custom User Fields.</td></tr></table>

# Group Attributes Mapping

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>Group display name</td><td>Enter the group&#x27;s display name. The default value is displayName.</td></tr><tr><td>Group members</td><td>Enter the group&#x27;s members. The default value is members.</td></tr></table>

# Sync users/groups to FortiIdentity Cloud

1. From the main menu, click Authentication >SCIM>Service Provider. 

2. Checkmark the SCIM service provider that you've just created. 

3. Click Edit to open the Edit SCIM Service Provider page. 

4. Click Sync. 

# Add a local user

1. From the main menu, click Authentication>User Management>Local Users>Create New. 

2. Make the required entries and selection as shown in the following screenshot. 

3. Click Save. 

# CreateNew Local User

Username: 

Password creation: 

Password: 

Password confirmation: 

AllowRADIUSauthentication 

Force password change on next logon 

# Role

Role: 

Administrator 

Sponsor 

User 

# Account Expiration

OEnable account expiration 

# IAM

Account: 

[Please Select] 

Save 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/1907e3611a7093f60f5c32c2bce3292ab104c16c11f0c48f024d3e0a70a43a08.jpg)


# User Information

Display name: 

First name: 

Email: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/0034fe60315b2995c38c9e4d6e95b4927a2affb88d378f13feaf2adede97503e.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/26110a4335f66ba0c8ee07265b76a01dbefaee4c50ecf69e110ec80f2ea938f2.jpg)


The user that you have just created is now added to FortiAuthenticator and FIC (the SCIM server). 

1. Checkmark the user of interest, and click Delete. 

2. Click Yes, I'm sure to the confirmation. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/821e9937ed9e4d84deced310bd62d6bbee07e16214d2b3df0a22c1c0a9da80e2.jpg)


The selected user is now removed from both FortiAuthenticator and FIC. 

# Known issues and special notes

# Common to all SCIM client applications:

l FIC (the SCIM server) allows no more than eight fields in a user profile to be updated at any given time. 

# Okta-specific:

l For Primary Phone Type, you must specify "mobile". 

l Deactivated and deleted users are not reflected on FIC. 

l When deactivating and re-activating a user, you must assign the user to the application again. 

l Users disabled on FIC are not removed from the group. 

l Users added to exiting groups do not show up on FIC. 

l Users removed from one group and then assigned to another are not reflected on FIC. 

# Azure-specific:

Because Azure auto-provisioning happens once every 40 minutes, the following operations carried out on Azure are not reflected on FIC in real time: 

l Removing users from a group 

l Re-assigning users to a group 

l Adding new users to exiting groups 

l Removing users from one group and assigning them to other groups 

# FortiAuthenticator-specific:

l Assigning users to or removing them from a user group 

l Re-assigning users to another group 

l Removing user groups 

l Adding users to an exiting group 

l Moving users between groups 

# Using SSO applications

An SSO application serves as a bridge or gateway between a federation of SAML IdPs and a federation of SAML SPs, as illustrated in the following diagram: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/650f75d34629f9ed0388adb957fc8ae7d6b3ad013ea4b8365e728eacdeb54a15.jpg)


To an SP, an IdP Proxy looks like an ordinary IdP. Likewise, to an IdP, an IdP Proxy looks like an SP. Thus an IdP Proxy has the combined capability of both an IdP and an SP. 

With FIC providing the SAML and OIDC IdP interface, we can move the application into the scope of FIC SaaS service and make use of existing SSO protocol to integrate with the Fortinet ecosystem, which already supports SAML log-in. This relieves Fortinet devices from private integration with FIC, as long as they use SAML SP for authentication. FIC can introduce new features such as FIDO and adaptive authentication without downstream support. 

Furthermore, customers no longer need to worry about device serial numbers and FIC license ownership. 

For more information, see Use Cases on page 150. 

# Use Cases

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/9e592e079bd2470a0bfe9ca6480ae0522a8bb2be77d27ae7d1de776e91a83470.jpg)


l Most IdP vendors require a subscription for full access to their services. Be sure to check with your IdP and SPs vendors to see if a premium subscription is required to access their services. 

l This feature is only available to FIC customers with a full subscription. It is not available to trial customers. 

One example would be that a customer already has a setup with an IdP and multiple SPs, but doesn't have MFA. Let's say that they're using Google as the IdP to provide the user source and SSL VPN through a FortiGate as the SP. With their current setup, if their end-users try to log in through SSL VPN, they will be directed to the Google login page, where once they input their username and password, they will immediately be allowed to log into SSL VPN. With FIC's IdP Proxy setup, the end-users will experience following instead: 

Google login > FIC 2FA OTP page > FGT SSL VPN. 

l Example 1: Google SAML as IdP and FortiGate SSL VPN as SP on page 150 

l Example 2: Azure as SAML IdP and FortiGate as SP on page 159 

l Example 3: Google OIDC as IdP on page 161 

l Example 4: Azure OIDC as IdP on page 168 

l Example 5: FortiGate IPsec as SP on page 172 

l Example 6: ZTNA application gateway with SAML as SP on page 178 

l Example 7: Secure authentication for LDAP user source via ZTNA server on page 182 

# Example 1: Google SAML as IdP and FortiGate SSL VPN as SP

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/0bebc124933af601fda48d3b74968430bbc5f5f1b9bcdc3ec03bfb4c11c4f701.jpg)


The FortiGate device used in this example setup is running on FortiOS 7.4.3. 

1. Go to Authentication $>$ User Source and click Add User Source: 

2. Configure the Source Information. Note that Google cannot use Login Hint. 

3. On admin.google.com, go to Apps $>$ Web and mobile apps, and then add a custom SAML app: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/4c4e8b49cc4977d9103ab98a21e621f2a47eb7b9abdb887e93c6bee3bc62016c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/481a98948e7bc7d53b3e7a06ffd4a4365630517439a27ea4d1c929010bce9657.jpg)


4. Download the metadata, and get the certificate from this page and click Continue. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/2b1235ca2122fbc8ec741c4a06127f40496058bbb12ac7120827486d469a2d70.jpg)


5. Provide SP metadata details from FIC (under Interface Detail) on Google. 

# SP Metadata

Entity ID ① /proxy_metadatal 

ACS URL $\textcircled{\scriptsize { \mathrm { i } } }$ https://auth.fortinet.com/saml/MUl /proxy_acs/ □ 

SLO URL $\textcircled{\scriptsize { \mathrm { i } } }$ https://auth.fortinet.com/saml/MU /proxy_logout/ □ 

# X Add custom SAML app

# Service provider details

https://auth.fortinet.com/saml/MU /proxy_acs/ 

https://auth.fortinet.com/saml/MU /proxy_metadata/ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/b0513614f9ffa7847018bac0985dc696e95151f0cb4326f4319301ba223de9d9.jpg)


6. In this example we map the primary email attribute to the username attribute. 

# X Add custom SAML app

# Attributes

Primary email 

username 

7. On FIC, click Import Metadata and import the metadata file you downloaded earlier in Step 4. Note that Google does not have a Logout URL. 

# IdPMetadata

# ImportMetadata

Entity ID ① https://accounts.google.com/o/saml2?idpid=C0 

Login URL ① https://accounts.google.com/o/saml2/idp?idpid=C0 https://accounts.google.com/o/saml2/idp?idpid=C0 

Logout URL Logout URL 

8. Load the certificate that you got in Step 4 here in FIC, and click Save now to save the entire user source setting. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/3f744f983d4fe74544d62688f5bb17af9b0a4a2945cd70c285ba0598485091b6.jpg)


9. On FIC, go to Applications $>$ SSO > Add SSO Application: 

10. Configure the General Information. 

11. On FGT, we assume you already have SSL VPN set up. Create a new single sign-on under User & Authentication $>$ Single Sign-On. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/1d4bcb6f61f9517b786abf5670b23a69c0a9b4634647fca3013dbb01791b5a30.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/ba010dc4519bdc2de6dd11bca0b83ebdf60d0146e9c0fd47e6e57d691d62d76f.jpg)


12. Put your SSL VPN address into the Address field and take note of the Entity ID, Assertion consumer service URL, and Single logout service URL. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/50b47052b8a22a757d01836a71245e00e8a7160e2615833b12db92feecf7fa46.jpg)


13. Add the details into the SP Metadata section on FIC. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/e9a6ca7907c8d7d54eb237e5ccd723cd079d1041dec7bf6a6182357050ef608c.jpg)


14. For Interface Detail, set it like this in this example. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/db5b768f28f639ab56fbb72fba91af01274450bd62700ab66713d3ab711ad1c9.jpg)


15. Get the IdP Metadata and input it into the next page on the FGT single sign-on wizard. 

# IdPMetadata

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/fe9d0d90b97dceca72d4eca5fd683b70327c113f0301317420af5d21e766038c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/5aee704276c60b8f2b8b9bd8ba4411298a219d91927f06245d7a19f06fef598c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/7b653b62cf9e9daf267c2beb96f202459b754160dcfe5c4dadfe39ff8c148320.jpg)


16. Configure as such and click Submit. You then need to add the SAML server that you've just created to the user group and your SSL VPN firewall policy as well. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/e782a789136151d40d6bbc331b1e7299f8e1d8135f56f4e7bac682e2f6ed3599.jpg)


17. To obtain the certificate, go to Applications $>$ SSO, locate the SAML application, click the tool icon, select Details, download the Signing Certificate, and import it into FGT. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/a3fda794419c4f63c22ff209732b19325ffe685cc2f70584ef06f48f26a7ab4f.jpg)


18. On FIC, map your new SP to the IdP that you configured earlier, and click Save . 

Authentication 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/00e71dbcd6339afabc85d249d58e1cc8ade0229f479f4ff5a32092acba79269c.jpg)


19. To add users on Google, go to Directory $>$ Users > Add new user: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/cdc718daeebeb5aa219e139e5e6f66ea46b168e3158fd1e46655951fadf2d5f6.jpg)


20. You can manage user access here. In our example we've turned the access on for all users on our Google account. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/bb8ea83a8d13d088ab589e73915a4d25f1ea6aed179616cdfe8d207d91cf2764.jpg)


21. On FIC, add the same user using the same username (the email in our example) by going to User Management $>$ Users $>$ Batch Add. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/1d193a67473ea52fab12d391dd65e6cfcd9c9a56a4797f380a0c427b27626594.jpg)


22. Once the users is added, set up FortiClient to be used to log in to this SSL VPN setup. First of all, change the remoteauthtimeout parameter in the CLI because its default value of 5 is too short for end-users to properly log into SSL VPN. 

```txt
config system global set remoteauthtimeout 300 end 
```

In this example, we set remoteauthtimeout to the maximum value of 300. You can set it to a lower value to suit your needs as long as it gives your end-users enough time to go through the login process. 

23. In FortiClient, create a new VPN connection as shown in the following illustration. You can choose to use FortiClient’s internal browser or your own computer’s default browser if you select “Use external browser as user-agent for saml user authentication." 


Edit VPN Connection


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/3321aeab33f92dd8affc5253c56f9fc5e2a8343c8474283acbe09eff440abeb9.jpg)


24. Click Save. You will be taken to the following Google's sign-in page when trying to connect to the VPN: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/6aa9b6a3207de3e3efe17a99093eb0e16a0f1aaa98035b0bd8af3dffaaa9fac5.jpg)


Sign in 

Use your Google Account 

Forgot email? 

Learn more about using Guest mode 

Create account 

25. Log in, and you are now taken to the OTP page. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/63cc933e0255423bbe0192508a9c42f60f189d84455916191c05efe93877707d.jpg)


26. Verify the token using your selected MFA method when you created the user on FIC earlier. Now the enduser should be able to log into the SSL VPN through FortiClient. 

# Example 2: Azure as SAML IdP and FortiGate as SP

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/a8a80124f8e4410ef1c8602ea48e0ca139d74dab75e87e39e2fb52d3e6d2d745.jpg)


The FortiGate device used in this example setup is running on FortiOS 7.4.3. 

1. Create users on Azure on portal.azure.com. Go to Home $>$ Default Directory $>$ Users $>$ All users $>$ New user. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/121f756684857253fe3c8e75632acedf55ec21d44bda250f2de7e6bd3d476e63.jpg)


2. Create a single sign-on app in Home $>$ Enterprise Application. This is also where you will be pasting in your SP metadat as we did with the Google example. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/dbc8ee78c04ed470dd86d7c63ec13256a4daab08e8664b0048c7fe84aaa69a90.jpg)


3. While creating the app, add a claim for the username. The following illustration shows the setting used in our example. 

Attributes & Claims 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/cebe12732a5783c4132b046d630751e49cdb59bd80dbf5716e03e520f8aaf99c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/78ad551c7da7f7b5ddc5bb8f84d16c9b7d9d8ff6be53f32464bbaef79ba44698.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/717564fd66ac7b151452a7c31a19e614044aa98de9c198c53b2569718df02f64.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/ed37527491a0801ba86d0c9b61dab33488127de5d3afb63fff2ffb9065b55cdd.jpg)


Required claim 

Claim name 

Type 

Value 

Additional claims 

Claim name 

Type 

Value 

http://schemas.xmlsoap.org/ws/20o5/05/identity/claims/emailadd... 

SAML 

user.mail 

http://schemas.xmlsoap.org/ws/2005/05/identity/claims/givenname 

user.g 

http://schemas.xmlsoap.org/ws/2005/05/identity/claims/name 

SAML 

user.u 

http://schemas.xmlsoap.orq/ws/2005/05/identity/claims/surname 

SAML 

user.st 

username 

SAML 

user.userprincipalname 

4. Here is the example that shows FIC configured for Azure as the IdP. Note that the Login Hint is "login_hint" for Azure. 

# General ~

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/7bd24ea0743ed320f97990288e81d45e71a80c0a0af0d8d96e2347e031a4b46b.jpg)


5. Click Save. For the rest of the setup, the SP config should be the exact same as the other example with Google. See Example 1: Google SAML as IdP and FortiGate SSL VPN as SP on page 150. 

# Example 3: Google OIDC as IdP

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/032f576c3b27cdb4b4f1e6a3a8e1ce0e1ee8d319a55920c0434811071d347cba.jpg)


In this example, the SP can be any supported Fortinet application. For a complete list of supported Fortinet applications, see Compatible Fortinet applications on page 40. 

1. To set up OPenID Connect (OIDC) using Google, you need to create a project in your Google Cloud Platform. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/c86321c4c1f3ae3a05b4a6dc6d67bacd0eebe0d8bb0a163c89a323f4d49a28dc.jpg)


2. Follow the prompts onscreen to configure the project, as shown in the following screenshots. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/09d0e632efcff98e8c96a5aea1bc3c418e880e355dd0b1a81ce6358ed43c4c32.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/cb395493fff032c1f5dfaadbfd88a2c1b697f4b32cb125de201342fa2d6169b9.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/671c278de8384edf1f7c66ac11c603eb581c72746fc3fa8057f10e0d2405da00.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/d200b2c9206dc284d03ab232fe464618f443e97dc698a5595eb94e7638f6e775.jpg)


3. Select External to authorize any Google user to log into your application and press CREATE. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/926bd20e42c01f189caf19a1dc530d2e97d93486857065dec3aa47903f6e4c9d.jpg)


4. Now you can fill in your application name, your support email, your developer contact information and press SAVE AND CONTINUE. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/15ff92178fd7b90bb49936360fce78992a208dbca1f1d04b0e7bae82432b1deb.jpg)


5. Do not add any scopes on the next page, and press SAVE AND CONTINUE: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/6c8544f17491e8753aa085d49e3e01e735ed98a829aaa5c4b82f2ca72a338b96.jpg)


6. Add some test users on the next page if you'd like, and press SAVE AND CONTINUE. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/a6744c34d613aae59ceddd9a003390fa48ab332e89df98c045df72756e284268.jpg)


7. Click on the top menu CREATE CREDENTIALS $>$ OAuth client ID. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/7167c1f750541eba802ba0d616097d4c2cc72edddaa485714b527e98faea6c95.jpg)


8. Now before we continue to the next page, on FIC, create a new user source and set the Interface to OIDC. 

9. Take note of the Callback URL in the following screenshot. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/24eb65f715c4c9ecda115677238c79c48988944ad950aac34859eed5ca907b05.jpg)


10. Select Web application as Application type, and add the Callback URL in the Authorized redirect URIs list, then press CREATE. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/03f5ce1335ee94a8dc6f1e3689b21d92dbc0380e6d25043db6a1fa94bde94065.jpg)


11. Then copy your Client ID and Client Secret and fill out the rest of the fields as shown in the following illustration. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/0c612008107a688f5bf4128b6e2ca7f21c167141bf04800b8dc6c6e2d71a47f1.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/7f2bed81471bda59f1e5660d5efc674183d7c2b5f64b1dbb8659fea6de14746a.jpg)


In the example above, we are mapping the "username" attribute to "email" because we're identifying the users on Google via email, and the attribute we're using to identify the users is "username." 

12. When you're done, click Save. This should work with the existing SPs that you've set up on FIC. 

# Example 4: Azure OIDC as IdP

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/77233765ba09e1b05734c08b8da8bef19a816ea2792315595a425530906f6e63.jpg)


In this example, the SP can be any supported Fortinet application. For a complete list of supported Fortinet applications, see Compatible Fortinet applications on page 40. 

1. In order to set up OIDC for Microsoft, you need to go to your Microsoft Azure Portal, search for Azure Active Directory, and click it. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/6da172e3dc7246e97f5cb98e78cc542409b8c75bafe06217b328f778894014f4.jpg)


2. Select Manage $>$ App registrations, and click New registration. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/143af0e53b3540cd5422bba87461680b7fbd39d82a56bb3a3013f0abc3a0dfcb.jpg)


3. On FIC, create a new user source and set the Interface to OIDC just like in the Google OIDC example. Take note of the callback URL. Then, on the next page in Azure, fill in your application name, select Accounts in any organizational directory (Any Azure AD directory - Multitenant) and personal Microsoft accounts (e.g. Skype, Xbox) to allow anyone to log in, add a Web Redirect URI with the callback URL from FIC, and click Register. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/be34a066bbee403ed7da99a9c9446373fe2f52523da6295ea46b8e25a92c67a6.jpg)


4. On that resulting page, copy the Client Id (under Application (client) ID, and click Add a certificate or secret: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/c55b3fcd7b23c0aeb564ab591246770a9978bd79c79c19d3d7aa88e751abe2f6.jpg)


# 5. Now, under Client secrets (0), click New client secret:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/11eb76cde02c92860d6550ee3c25b3e1f697b9f8233fc5cd50635d90a33d69b3.jpg)


# 6. Click Add in that dialog without changing anything.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/25ffd8029be63d652dcfc7d7c24de7d504b05974bb5f132d079a8e1b4fddccc4.jpg)


# 7. On the resulting page, copy your Secret Value.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/284da08622dbac1008937fc3da82326848dcc438e26272973aa633e075652e70.jpg)


8. Going back to the FIC configuration, note that if your users do not have any email set on them in Azure, then you'll need to configure a custom username attribute. In our example, we do not had any email configured on our Azure users so we're configuring the username attribute with Microsoft Azure's "preferred_ 

username" field in order for FIC to be able to identify the username from the access token. You can read up more in Microsoft's documentation about which fields are included their OIDC access tokens if you wish to use different fields: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/d1c8af3944f3a3cb18ac1e8f24ab10e562255966acf9e2cc5dc95a8e24f029ac.jpg)


9. And here is what we are going to put in the OpenID Configuration section for our example: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/4a0a8aeae6d75d88ffd595b86b3243f9f7cb3ad15aeb5765824520a57a7cc1cb.jpg)


10. If you used "preferred_username", make sure to configure the attribute mapping as well: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/95b96bf89f955765c8d60203808e00a4810692a89acbdafee5a2edd48d7d7727.jpg)


11. You already got the client and the secret from earlier. If you need to reference the other fields, you can get it from here in Azure by clicking Endpoints in the Overview page of your app: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/c71150e6285245e69c1a7a2977b71c12d98d53be356db80ad9b103959f5d40bf.jpg)


12. After clicking Save in FIC, this Azure OIDC IdP should be ready to be added into your FIC IdP proxy setup. 

# Example 5: FortiGate IPsec as SP

1. On the FIC portal, click Applications $>$ SSO > Add SSO Application. 

2. In the General Information and Interface Detail sections, make the required entries and selections. 

3. Leave the FIC GUI page open, launch the FortiGate GUI, and click User & Authentication $>$ Single Sign-On. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/b1e52ad16e5779259a128d4e9444bfb81d958c0247368b7ae5c09eb403bff15f.jpg)


4. In the Address field, enter the IPsec address that you want to use. In this example, we use Port 9443 for the auth-ike-saml-port, so make sure to append the port number to the address. Then take note of the Entity ID, Assertion consumer service URL, Single logout service URL, and copy and paste them into the SP Metadata section in the FIC SAML app that you have added in Steps 1 through 2. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/d064ff9e69254c34439265dcfb7dc4f9d13d98262adc28e88c8dafa3081edf59.jpg)


5. Click Next. 

6. Then go back to the FortiGate GUI, copy the Entity ID, SSO URL, and SLO URL from the IdP Metadata section on FIC to the Identity Provider Details section on FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/e9dff3f66654bb5db8d7dedb448f673a7e168471a4a788198dbc5945bd1b24ad.jpg)


7. Go back to the FIC portal to complete configuring the SAML app that you left off in Step 2 by clicking Applications $>$ Web $>$ Authentication to configure its authentication settings, (optionally) add any customized attribute that you may want, and click Save. 

8. Click Applications >Web, and locate the SAML application that you have created. Then click the tool icon, select Details, and download the signing certificate to your local machine. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/9d013dec0237d44660743ad5057e0e6fced24f96571ebeb8f6405f59fc13789a.jpg)


9. Go back to the FortiGate GUI (Step 4 above), and import the certificate to the FortiGate, and click Submit. 

10. Now on the FortiGate, launch the Console interface and start configuring the IPsec VPN using the following CLI command. 

```txt
config system global set auth-ike-saml-port 9443 end 
```

11. The ike-saml-server setting enables a configured SAML server to listen on a FortiGate interface for SAML authentication requests from FortiClient remote access IPsec VPN clients. Currently, this setting can only be configured in the CLI as follows. Here, “vpnsaml” is the name we used in the single sign-on setting we configured earlier. 

```txt
config system interface edit <name> set Ike-saml-server vpnsaml next end 
```

12. Next, configure the IPsec VPN certificate either from the FortiGate GUI or Console interface. 

To configure the IPsec VPN certificate from the GUI: 

a. Go to User & Authentication $>$ Authentication Settings, and select the certificate from the Certificate drop-down menu. 

b. Import the certificate on the FortiGate by following the procedures in Import a certificate. 

To configure the IPsec VPN certificate in the CLI: 

a. Make sure that the certificate (i.e., VPN-Certificate) has been imported to the FortiGate. 

b. Execute the following commands: 

```txt
config user setting set auth-cert "VPN_Certificate" end 
```

13. Configure IPsec VPN on the FortiGate with FortiClient as the dial-up client: 

a. Go to VPN > IPsec Tunnels. 

b. Click Create New $>$ IPsec Tunnel. 

The VPN Creation Wizard is displayed. 

c. Enter the Name as FCT_SAML. 

Note: This example does not use the VPN wizard for the IPsec tunnel configuration, but configures a Custom IPsec tunnel instead. 

d. Configure the Template type as Custom. 

e. Click Next. 

f. Configure the following options: 

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>Name</td><td>FCT_SAML</td></tr><tr><td>Comments</td><td>(Optional)</td></tr><tr><td>Network</td><td></td></tr><tr><td>IP Version</td><td>IPv4</td></tr><tr><td>Remote Gateway</td><td>Dialup User</td></tr><tr><td>Interface</td><td>port1
Select the IPsec tunnel gateway interface.</td></tr><tr><td>Mode Config</td><td>Enable</td></tr><tr><td>Use system DNS in mode config</td><td>(Optional) Enable FortiClient to use the host's DNS server after it connects to VPN.</td></tr><tr><td>Assign IP From</td><td>Enable
Select Address/Address Group from the dropdown list.</td></tr><tr><td>IPv4 mode config</td><td></td></tr><tr><td>Client Address Range</td><td>VPN(Client_IP_Range
VPN(Client_IP_Range is configured from 10.212.134.1 to 10.212.134.200. If it is not already created, select Create &gt; Address from the dropdown menu to create a new address object. See Subnet for more information.</td></tr><tr><td>Subnet Mask</td><td>255.255.255.255</td></tr><tr><td>DNS Server</td><td>8.8.8.8</td></tr><tr><td>Authentication</td><td></td></tr><tr><td>Method</td><td>Pre-shared key</td></tr><tr><td>Pre-shared key</td><td>Enter the pre-shared key of at least six characters.</td></tr><tr><td>IKE</td><td></td></tr><tr><td>Version</td><td>2</td></tr><tr><td>Peer Options</td><td></td></tr><tr><td>Accept Types</td><td>Any peer ID</td></tr><tr><td>Phase 1 Proposal</td><td></td></tr><tr><td>Encryption</td><td>AES128</td></tr><tr><td>Authentication</td><td>SHA256</td></tr><tr><td></td><td>Select the desired Encryption and Authentication algorithms that should also match with Phase1 Proposals configured on FortiClient. See Configuring IPsec VPN profile on FortiClient.</td></tr></table>

g. Keep the other settings as default. 

h. Click OK. The newly created IPsec tunnel should now be visible under VPN > IPsec Tunnels. 

i. Because IKEv2 uses EAP for user authentication, enable EAP using the following CLI command inside the configured IPsec tunnel for user authentication: 

```txt
config vpn ipsec phase1-interface edit "FCT_SAML" set eap enable set eap-identity send-request next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/b13afc099b39b648b1fa410febe2e763867a477addfdf3c01389c763456f8c79.jpg)


For advanced custom configurations as per your requirement, see Remote access. 

14. Configure firewall policies using the following steps: 

a. Go to Policy & Object $>$ Firewall Policy. 

b. Click Create New. 

c. Make the following entries: 

<table><tr><td>Parameters</td><td>Description</td></tr><tr><td>Name</td><td>IPsec to DMZ
Enter the desired name.</td></tr><tr><td>Incoming Interface</td><td>FCT_SAML
Select the configured IPsec tunnel.</td></tr><tr><td>Outgoing Interface</td><td>DMZ
Select the interfaces that FortiClient needs access to when it connects to VPN.</td></tr><tr><td>Source</td><td>Under Address, select VPN(Client_IP_Range.
Under User, select vpnsaml .</td></tr><tr><td></td><td>The group under User is the SAML user group configured in the earlier steps. You need to add the single sign-on server you made into a user group and then add that user group to this policy.</td></tr><tr><td>Destination</td><td>DMZ subnet
Click Create if it is not already created. See Subnet for more information.</td></tr><tr><td>Service</td><td>ALL</td></tr></table>

d. Click OK. 

e. Because the IPsec tunnel is configured as a full-tunnel, create another policy to allow traffic from IPsec to Internet and to allow FortiClient to access Internet through IPsec tunnel. 

15. Configure the IPsec VPN profile on FortiClient: 

a. In FortiClient, go to Remote Access $>$ Configure VPN or Add a new connection. 

b. Configure the following settings to set up an IPsec IKEv2 profile on FortiClient: 

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>Connection Name</td><td>VPN-Tunnel</td></tr><tr><td>Remote Gateway</td><td>&lt;VPN Gateway FQDN&gt; or &lt;VPN Gateway IP&gt;</td></tr><tr><td>Authentication Method</td><td>Pre-shared key with Enable Single Sign On (SSO) for VPN Tunnel enabled.</td></tr><tr><td>Customize port</td><td>9443</td></tr><tr><td colspan="2">Advanced Settings &gt; VPN Settings</td></tr><tr><td>IKE</td><td>Version 2</td></tr><tr><td>Options</td><td>Mode Config</td></tr></table>

To explore additional custom options to configure IPsec VPN profile, see Configuring an IPsec VPN connection. 

16. After clicking Save, if you try to connect to the VPN, you now should be taken to your IdP's sign-in page. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/f963a924e543c150c408253df7e004f1d5a8f18bfb396d6471b00f1b6d51f7ff.jpg)


# Sign in

Use your Google Account 

Email or phone 

Forgot email? 

Learn more about using Guest mode 

Create account 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/8aa5d3a920e378c61f97424b17a1cd6943d3e8243ef8c8c6a052e3a6c49de963.jpg)


17. Log in, and you should be taken to the OTP page. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/eabefdce1f3908d56fee590f59054be33ee6ce28c0850c49445ac31150e7b0be.jpg)


18. Verify the token using the MFA method you selected when creating the user on FIC earlier. Now the end user should be able to log into the IPsec VPN through FortiClient, as shown in the following illustration. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/938555151bbf90a174a2d3811df4ed65fb6fc6fd196790aed9777a8b9d80a818.jpg)


VPN Name sslvpn 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/8594549ddce63d756e42ee2ad6641c305d311ba887cb5240c1069f6a5a4b16c6.jpg)


Duration 00:02:59 

Bytes Received 0 KB 

Bytes Sent 59.18 KB 

Disconnect 

# Example 6: ZTNA application gateway with SAML as SP

1. Complete the initial setup by following the instructions in Configure ZTNA HTTPS access proxy. 

2. Create a new SAML user/server on FortiGate GUI: 

a. On the FortiGate, click User & Authentication $>$ Single Sign-On. 

b. Click Create New. 

c. Set Address to webserver.ztnademo.com:9443. 

Note: The Entity ID, Assertion consumer service URL, and Single logout service URL will be updated. 

d. Take note of the aforementioned updates, for you will be prompted to enter them into FIC. 

e. Enable Certificate, and select the certificate used for the client. 

In this example, the ztna-wildcard certificate is a local certificate that is used to sign SAML messages that are exchanged between the client and the FortiGate SP. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/e9c3eddd49437599310e57e5e7396da12e8e39a928d2b5b648f16e668c5dc842.jpg)


f. Click Next. 

g. Use the settings from FIC to fill the custom Identity Provider Details. On FIC, go to Applications > SSO > Add SSO Application, and get the IdP Metadata details from the page: 

l Where the REMOTE_Cert_1 certificate is a remote certificate that is used to identify the IdP. You’ll want to use the certificate you get from after you create the FIC SSO application if you click the tool icon, select Details , and click to download the Signing Certificate. 

l In the meantime, on FIC fill out the SP Metadata section with the Entity ID, Assertion consumer service URL and Single logout service URL: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/1007ee7fd91c91fe5deda166255d8ae00b7b209bb79dd1ee5d867397696b1f31.jpg)


h. Set Attribute used to identify users to username. (Note: Attributes to identify users and groups are case-sensitive.) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/3d77a63506455c001b01ff40cc77ee94e80c88654e1072c761daa29d90939323.jpg)


i. Click Submit to save the settings. 

3. Create a user group for the SAML user object: 

a. Click User & Authentication $>$ User Groups $>$ Create New. 

b. Set Name to ztna-saml-users. 

c. Under Remote Groups, click Add. 

d. For Remote Server, select ZTNA-FAC-SAML. 

e. Click OK. 

f. Click OK again to save the settings. 

4. Apply the SAML sever to proxy authentication: 

a. Go to Policy & Objects $>$ Authentication Rules. 

b. Click Create New $>$ Authentication Scheme. 

c. Set Name to ZTNA-SAML-scheme. 

d. Set Method to SAML. 

e. Set SAML SSO server to ZTNA-FAC-SAML. 

f. Click OK. 

g. Go to Policy & Objects $>$ Authentication Rules. 

h. Click Create New $>$ Authentication Rule. 

i. Set Name to ZTNA-SAML-rule. 

j. Set Source Address to all. 

k. Set Incoming Interface to port3. 

l. Set Protocol to HTTP. 

m. Enable Authentication Scheme and select ZTNA-SAML-scheme. 

n. Set IP-based Authentication to Disable. 

o. Click OK. 

5. Configure the active authentication scheme and captive portal: 

a. Go to User Authentication $>$ Authentication Settings. 

b. Enable Authentication scheme. 

c. Select ZTNA-SAML-scheme. 

d. Set Captive portal type to FQDN. 

e. Enable Captive Portal. 

f. Select the firewall address webserver.ztnademo.com. (Note: Choose this firewall address if you have not already done so.) 

g. Click Apply to save the configuration. 

6. Configure a ZTNA application gateway to allow SAML authentication requests to the SP: 

a. Configure the ZTNA server: 

i. Go to Policy & Objects $>$ ZTNA $>$ ZTNA Servers $>$ Create New. 

ii. Configure the following: 

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>Name</td><td>ZTNA-access</td></tr><tr><td>Interface</td><td>Any</td></tr><tr><td>IP</td><td>10.0.3.10</td></tr><tr><td>Port</td><td>9443</td></tr><tr><td>SAML</td><td>Enabled</td></tr><tr><td>SAML SSO Server</td><td>ZTNA-FAC-SAML</td></tr><tr><td>Default certificate</td><td>ztna-wildcard</td></tr></table>

iii. Click OK. 

b. Define the full ZTNA policy to allow access tto the ZTNA server: 

i. Go to Policy & Objects $>$ Proxy policy $>$ Create New. 

ii. Configure the following: 

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>Name</td><td>ZTNA-Rule</td></tr><tr><td>Type</td><td>ZTNA</td></tr><tr><td>Incoming Interface</td><td>port3</td></tr><tr><td>Source (Address)</td><td>all</td></tr><tr><td>Source (User)</td><td>ztna-saml-users</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>ZTNA Server</td><td>ZTNA-access</td></tr><tr><td>Action</td><td>Accept</td></tr><tr><td>Log Allowed Traffic</td><td>All Sessions</td></tr></table>

iii. Click OK. 

Once all of the aforementioned configurations are completed on your FGT and the SAML application and User Source(s) are set up on FIC, end-users should be able to start going through the FIC SAML login process when trying to access web servers through ZTNA. 

# Example 7: Secure authentication for LDAP user source via ZTNA server

When a customer LDAP or Active Directory (AD) resides on premises, FIC requires a secure connection to access it for user authentication. This connection is established through a FortiGate (FGT) acting as a ZTNA Tunnel Server which provides a TLS-encrypted path between FIC and the customer’s internal LDAP/AD server. 

This section covers the following topics 

l Secure communication path on page 182 

l FortiGate configuration on page 183 

l FortiIdentity Cloud configuration on page 184 

l FortiGate as ZTNA server for LDAP user source on page 184 

l Configuring ZTNA server in FortiGate on page 185 

# Secure communication path

FIC App $>$ LDAP Client $>$ ZTNA Proxy $>$ FortiGate $>$ LDAP Server 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/8f92861d90894425868dffa13159883be16b454ab6566c6f963a20d6f42c0e67.jpg)


This setup provides a secure communication path that enables: 

l Secure LDAP authentication via LDAPS (port 636), LDAP $^ +$ StartTLS (port 389) or mTLS 

l Certificate-based authentication for tunnel establishment 

l Full encryption and policy control over the communication channel 

# FortiGate configuration

Step 1: Configuring the FortiGate as a ZTNA server. 

1. Configure on an external interface, making sure that it can reach FortiIdentity Cloud. 

2. Map the service on the public interface to forward TCP traffic on a required port (i.e., 389 or 636) to the internal LDAP server configured on the FortiGate. 

Step 2: Configuring an authentication rule. 

1. Apply the rule to the external interface. 

2. Use certificate-based authentication for security. 

3. Restrict access to FIC’s source WAN IPs only. 

Step 3: Configuring a firewall policy. 

1. Allow traffic from the FIC source IP to the ZTNA tunnel address. 

2. Ensure that the policy includes the required security profiles, if applicable. 

For more information, see Basic ZTNA configuration. 

# FortiIdentity Cloud configuration

1. Navigate to Authentication $>$ Tunnel. 

2. Create a ZTNA tunnel object. 

3. Click Save. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/9b5810a47431b8bd2071970263226c54e24a321092578bbe97ff9367dc88aa1c.jpg)


<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>Name</td><td>ZTNA tunnel name, e.g., ZTNA-LDAP-Tunnel</td></tr><tr><td>Server IP/FQDN</td><td>External/public-facing interface address of the FortiGate</td></tr><tr><td>Server Port</td><td>Port number configured on the ZTNA server.</td></tr><tr><td>Client Certificate</td><td>Public/private key pair used by FIC as tunnel client which the certificate uploads to the FIC portal under Settings.</td></tr><tr><td>Server CA Cert</td><td>Used to validate the FortiGate server certificate, e.g., Default.</td></tr></table>

Once configured, enable the ZTNA tunnel using the toggle button whenever LDAP traffic should be routed through the FortiGate. 

# FortiGate as ZTNA server for LDAP user source

When you logging into the FortiGate that is configured as the ZTNA server for LDAP authentication, it provides a TLS-encrypted connection between FIC and your internal LDAP/AD server. 

For initial configuration of the FortiGate, ensure that it is able to reach the FIC’s WAN IP addresses for your region: 

<table><tr><td>Region</td><td>IP addresses</td></tr><tr><td rowspan="2">North America</td><td>154.52.17.20</td></tr><tr><td>184.94.113.100</td></tr><tr><td rowspan="2">Europe</td><td>209.40.97.128</td></tr><tr><td>154.52.13.228</td></tr></table>

Once you've validated the connection, you can move on to configure the FortiGate as the ZTNA server. 

# Configuring ZTNA server in FortiGate

1. Log into the FortiGate. 

2. Validate the FIC’s WAN IP access via the FortiGate Web CLI. 

3. Upon successful validation, configure the LDAP server IP address in the FortiGate. 

```txt
FGVMULTM00000000(root) # config firewall address  
FGVMULTM00000000(address) # editldap-access  
set uuid 6bb8c362-eb2d-51f0-8655-xxxxxxxxxx set associated-interface "port1" set subnet 10.160.x.x 255.255.255.255 next end 
```

4. Once the LDAP server is configured, configure the authentication scheme. 

```txt
FGVMULTM00000000(root) # config authentication scheme  
FGVMULTM00000000 (scheme) # show  
config authentication scheme  
edit "ztna-101"  
set method cert  
set user-cert enable  
next  
end 
```

5. Configure the authentication rule. 

```txt
FGVMULTM00000000(root) # config authentication rule  
FGVMULTM00000000 (rule) # show  
config authentication rule  
edit "ztna-101"  
set srcintf "port1"  
set srcaddr "all"  
set ip-based disable  
set active-auth-method "ztna-101"  
next  
end 
```

6. Configure the authentication setting. 

```txt
FGVMULTM00000000 (setting) # show config authentication setting set update-time 2025-10-01 14:33:09 set user-cert-ca "Fortinet_Sub_CA" end 
```

7. Configure the user certificate. 

```txt
FGVMULTM00000000(root) # config user certificate  
FGVMULTM00000000 (certificate) # show  
config user certificate  
edit "ztna-101-ldapuser"  
set type single-certificates  
set common-name "fic.fortinet.com"  
next  
end 
```

8. Configure the firewall VIP. 

```txt
FGVMULTM00000000(root) # config firewallvip   
FGVMULTM00000000(vip)#show   
configfirewallvip edit"ztna-test" set uuid c8d7756c-9ee7-51f0-997b-xxxxxxxxxx set type access-proxy set server-type https setextip 10.160.xx.xxx setextinf "port1" setexport 8443 setssl-certificate "Fortinet_Factory" next   
end 
```

9. Configure the firewall access-proxy. 

```tcl
FGVMULTM00000000(root) # config firewall access-proxy  
FGVMULTM00000000 (access-proxy) # show  
config firewall access-proxy  
edit"ztna-test"  
setvip"ztna-test"  
config api-gateway  
edit2  
seturl-map "/tcp"  
set service tcp-forwarding  
config realservers  
edit1  
set address"ldap-access"  
setmappedport389 
```

```txt
next end next end next end end next end 
```

10. Configure the firewall proxy-policy. 

```txt
FGVMULTM00000000(root) # config firewall proxy-policy  
FGVMULTM00000000 (proxy-policy) # show  
config firewall proxy-policy  
edit 1  
set uuid d33d9df4-9f07-51f0-5a9d-xxxxxxxxxx  
set proxy access-proxy  
set access-proxy "ztna-test"  
set srcintf "port1"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set users "ztna-101-ldapuser"  
next  
end 
```

11. After the ZTNA server configuration in FortiGate is completed, log into the FIC portal and navigate to Authentication $>$ Tunnel. Configure the ZTNA tunnel on the portal with the FortiGate ZTNA Server's IP/FQDN, Server Port, Client Certificate, and Server CA Cert. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/d19f2723917c896f94cb9464d1bc3520d3ec081099c52112d8d8611cbb331f84.jpg)


12. Once the ZTNA tunnel is configured, validate the LDAP server access via the ZTNA server by providing the LDAP server IP & port (i.e., 389 or 636). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/946fc73881a9d698a5b1113cf0fa90b285df7bf17994d77936a393f8a754e771.jpg)


13. Now add the LDAP users to the FIC portal by navigating to User Management $>$ Users >Batch Add. 

14. Manually enter the user information that is configured in the LDAP user source, or use the Import tool to import all the users to the FIC portal. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/e551040284f53e02bd9694dfd8cdaefc26a654ff1b31cc8b51d3c8acf09e5c01.jpg)


For more information, see Onboarding users on page 105. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/8a636c632aeeb0a3dd7beab810ce9bd72e64cf7707d7642feb1dab2a2471bde6.jpg)


Once the users are added/imported into FIC, they can log into any SSO applications (such as End-user portal and FortiProducts) that the FIC admin has configured in the system. 

# Configuring per-SP authentication settings

The per-SP setting feature allows system administrators to configure and manage SSO application settings on a per-service provider basis. This granular control mechanism enables organizations to apply unique configurations, policies, and restrictions to individual applications other than what is set at the realm level. 

# Key benefits

l Granular control — Apply specific settings to individual service providers rather than using blanket configurations across the entire realm where the application is created. 

l Policy enforcement — Implement targeted security policies and compliance requirements per service provider. 

l Customized experience — Deliver tailored functionality and user interfaces to different service providers. 

# To enable per-SP settings:

1. Navigate to Applications $>$ SSO. 

2. Click Add SSO Application. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/c4d8cc210e113d1593f15bf5726393ccb9388f33f6d2ef3107ef2777adcfedce.jpg)


3. Under the Authentication tab, select the options for MFA Provider, IdP Proxy, and Local IdP. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/f0a636d62da691afc913d50f9e1a3aa36babd221c4f4e6254435fb613911fde6.jpg)


l By default, the application will inherit the MFA Provider, IdP Proxy, and Local IdP settings set in the realm. If a setting is updated under the Authentication tab of the SP, it will take precedence over the settings configured at the realm level. 

l The same applies to End-User Portal configuration as well. For each end-user portal, the authentication settings can be uniquely defined under the Authentication tab of the Add User Portal page (End-User Portals>Add User Portal). 

# Selecting SP-specifc authentication settings

The following are the authentication settings that can be controlled per SP: 

l MFA Provider — Select Allowed MFA Methods 

l IdP Proxy — Enable/Disable MFA 

l Local IdP — Select Authentication Scheme 

# An example use case

Normally, you can set a Password only authentication policy in the realm Authentication settings so that the users from the FIC’s Local IdP user source can log in without the need for MFA. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/dc7925c40191731aeb6d7f152ac332adb04f757bea086c35ea3c6d9b31129794.jpg)


However, if there is a critical finance application configured with FIC’s Local IdP in the same realm for which the compliance team has made MFA a mandatory requirement, you can set the Authentication Scheme to Password with Allowed MFA methodsfor the finance application without the need to change the setting for the entire realm. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/c395bfe73c9a18f72b9349ea77c152639eb120bd7800081aec48b7a53c9aec7d.jpg)


# OIDC Parameters

This topic defines the OpenID Connect (OIDC) parameters supported by FortiIdentity Cloud: 

l AMR/ARC Handling 

l Dynamic Prompt Handling 

l OAuth2 Standard Error Responses 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/07baf2baa9d7564ce089f3fb8cc8d71ef2a73529d7c830d7eff1096746bee523.jpg)


These are default parameters and cannot be configured. 

# AMR/ACR Handling

FIC processes Authentication Method Reference (AMR) and Authentication Context Class Reference (ACR) values from OIDC claims in order to determine the required authentication methods. 

When a client requests authentication with claims containing acr or amr in the id_token claim, FIC performs the following actions: 

1. FIC determines the authentication method from the requested ACR/AMR and cross-checks it against the authentication methods configured in FIC. 

2. The end-user can choose from the subset of the allowed methods. If there is no available subset of allowed methods, the authentication will fail. 

3. FIC then returns the appropriate ACR value in the ID token. 

# ACR Mapping

The following table shows the default ACR mapping per application: 

<table><tr><td>ACR</td><td>Mapped application</td></tr><tr><td>forti:mfa:any</td><td>SMS, Email, FTM, FTK, WebAuthn</td></tr><tr><td>forti:mfa:code</td><td>SMS, Email, FTM</td></tr><tr><td>forti:mfa:key</td><td>FTM, FTK</td></tr><tr><td>forti:webauthn</td><td>WebAuthn</td></tr></table>

# AMR Values

FIC supports standard AMR values and maps them to the following authentication methods: 

<table><tr><td>AMR</td><td>Mapped authentication methods</td></tr><tr><td>otp</td><td>SMS, Email, FTM</td></tr><tr><td>sms</td><td>SMS</td></tr><tr><td>swk</td><td>FTM (Soft token)</td></tr><tr><td>hwk</td><td>FTK (Hardware token)</td></tr><tr><td>fido</td><td>WebAuthn</td></tr><tr><td>pwd</td><td>Password</td></tr><tr><td>mfa</td><td>SMS, Email, FTM, WebAuthn</td></tr></table>

# Dynamic Prompt Handling

During the authorization flow, FIC processes the prompt parameter dynamically. 

# Supported Prompt Values

The following prompt parameters are supported in FIC: 

<table><tr><td>Supported Prompt Values</td><td>Details</td></tr><tr><td>login</td><td>Forces re-authentication.</td></tr><tr><td>none</td><td>Requires an existing valid session; returns login_required if not authenticated.</td></tr><tr><td>consent</td><td>Requests consent.</td></tr></table>

# Dynamic Prompt Behavior

l max_age processing: If max_age is provided and the authentication age exceeds it, FIC sets prompt $=$ login. 

l Microsoft Entra ID (EAM): For EAM applications without an existing session key, FIC sets prompt $=$ login. 

l Session validation: If prompt $=$ none and the user is not authenticated, FIC redirects with login_required. 

# OAuth2 Standard Error Responses

The authorization endpoint returns OAuth2-compliant error responses when authentication fails or invalid requests are detected. 

# Error Response Format

Errors are returned as redirects to the redirect_uri with the following query parameters: 

<table><tr><td>Query Parameters</td><td>Details</td></tr><tr><td>error</td><td>Error code</td></tr><tr><td>error_description</td><td>Human-readable description</td></tr><tr><td>state</td><td>Original state parameter (if provided)</td></tr></table>

# Supported Error Codes

FIC supports the following error codes: 

<table><tr><td>Error Codes</td><td>Details</td></tr><tr><td>login_required</td><td>Authentication required but not present (when prompt=none).</td></tr><tr><td>invalid_request_object</td><td>Invalid request parameters (e.g., invalid username).</td></tr><tr><td>access Denied</td><td>Access denied (e.g., invalid client credentials, invalid redirect URI).</td></tr><tr><td>invalid Granted</td><td>Invalid or expired authorization code.</td></tr></table>

# Adding user source

1. Click Authentication $>$ User Source. 

2. Click Add User Source. 

3. Under Source Information, make the following configurations and click Next. 

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>Name</td><td>Specify the user source name.</td></tr><tr><td>prefix</td><td>System-generated; no action is needed.</td></tr><tr><td>Username Attribute</td><td>Enter a specific attribute in the SAML application or user profile that is used in the username.</td></tr><tr><td>Login Hint</td><td>Enter a key that help the IdP to identify the user to authenticatem</td></tr><tr><td>Realm</td><td>Select a realm.</td></tr><tr><td>Interface</td><td>Select an interface.</td></tr><tr><td>Domain</td><td>Select a domain to add domain mapping, or click the + sign to add an new domain mapping.</td></tr></table>

4. Under Interface Detail, make the following configurations, and click Next. 

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>POST Binding</td><td>If enabled, SAML messages will be encoded and sent in the body of HTML POST requests.</td></tr><tr><td>Include Subject</td><td>If enabled, the &lt;Subject&gt; element that specifies the user expected in authentication assertions will include be included. This allows the IdP to bypass the username input on the login page.</td></tr><tr><td>Signing Certificate</td><td>Upload the signing certificate.</td></tr><tr><td>SP Metadata</td><td>• Entity ID — The Entity ID of the IdP Proxy.
• ACS URL — The Assertion Consumer Service URL automatically generated for your user source.
• SLO URL —The SingleLogout URL automatically generated for your user source.</td></tr><tr><td>IdP Metadata</td><td>• Entity ID — The Entity ID associated with your IdP.
• Login URL — The Login URL of your IdP.
•Logout URL — TheLogout URL if your IdP.</td></tr></table>

5. Under Attribute Mapping, enter your customized attribute, click the $^ +$ sign, add the mapped attribute, and click Save. 

For more information, see Using SSO applications on page 149. 

# Using Google social login as user source

The Google Social User Source enables users to authenticate to your applications using their Google accounts. This feature provides a seamless, secure login experience by leveraging Google's OpenID Connect (OIDC) authentication service. Users can sign in with their Google credentials without the need to create or remember separate account credentials for your system. 

# Configuring Google as user source

In FIC, Google Social User Source can be used in the configuration of SSO apps or end-user portals. In both cases, the authentication requirement is the same — designating Google as the user source of the application. You can choose Google as the user source when creating a new app or editing an existing one. For illustration purposes, the following instructions are based on the configuration of the authentication settings of a new SSO app. It is assumed that you have completed the other tasks required for creating the app. 

1. Launch the FIC admin portal. 

2. Navigate to Applications > SSO > Add SSO Application to create a new SSO application. 

3. Click the Authentication tab. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/1de34a9fc7b1b8a28289698ec4bb6342be7aa5f24198bba1f3173a6876478dfa.jpg)


4. For User Source, select Google from the drop-down. 

5. For Default User Source, select Google from the drop-down. (optional) 

6. Click Next. 

7. Complete the SSO app configuration, and click Save. 

8. Navigate to User Management >Users. 

9. Select Batch Add, and add the user whom you would like to give access to the SSO app. (Be sure to use the user's Gmail address as the Username and set Type to Remote User). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/2554c6a0c68ac4a3c067a284236664c262b673db46bda2c99c2bb17e4a9ffc58.jpg)


10. Click Save. 

11. Navigate to the application's login page. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/0896639925cb91e2bf0568a3dac9a651ed61b0b1588cad96f155fbe63458927a.jpg)


12. Click Sign in with Google. You should be redirected to Google's authentication page. Upon authenticating with Google, you should be redirected back to your application. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/2dba27121a41b3bb5038f7ee47e81df7c628bc9a6c664c9ba41a96a46418c2a3.jpg)


The screenshot above appears only when the application has both Google and other user sources configured. In this case, end users can click Sign in with Google to authenticate through Google or enter the email address used as their username to authenticate through that user source. 

# Support for LDAP/AD user source

FortiIdentity Cloud (FIC) supports LDAP/Active Directory as a user source, allowing organizations to synchronize users and groups directly from their existing directory services. This enhancement simplifies identity management, improves authentication consistency, and enables seamless integration between on-premises AD environments and FIC’s cloud-based identity platform. 

# Configuring FIC/LDAP user source

1. Log into the FIC admin portal, and select Authentication >User Source. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/3b3cf51e35706cc030cd469322022afae19602cec564c52578063186f6fe1678.jpg)


2. Click Add User Source. 

3. Under Source Information, make the required entries or selections. 

4. For Realm, select the desired realm 

5. For Interface, select LDAP. 

6. Click Next. The Interface Detail dialog opens. 

7. Enter the details of the LDAP server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/05ba00f78bc7084ad83a41b12306caf8a328dd8fe0d4a75024173a521234b8cd.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/d38ba15f7a1c71389eec13c356810cde1a8b9e1dfeb4d24e83c8d392f57d3b9c.jpg)


l Bind Credentials are required for Regular Bind authentication. 

l For Simple Bind, FIC may use a Public CA or Custom CA Certificate to validate the LDAP server. 

l Custom CA certificates can be uploaded if a public CA is not available. 

# LDAP/AD authentication methods

The following sections discuss the different LDAP/AD authentication methods for FIC/LDAP user source. 

l LDAP Regular Bind on page 198 

l LDAPS (LDAP over SSL/TLS) on page 199 

l LDAP with StartTLS on page 200 

l LDAP with mTLS (Mutual TLS) on page 201 

# LDAP Regular Bind

<table><tr><td>Description</td><td>The FIC admin configures the LDAP user source by binding to the LDAP server using a distinguished name (DN) and password. This binding allows FIC to retrieve user information and perform required LDAP operations The standard LDAP authentication uses a username (DN) and password. The connection can be over plain LDAP (port 389) or secured via TLS/SSL.</td></tr><tr><td>Use case</td><td>It is suitable for internal, trusted networks where encryption is optional.</td></tr><tr><td>Notes</td><td>If used without encryption, credentials are sent in plaintext. For secure transmission, consider using StartTLS or LDAPS instead.</td></tr></table>

The following table shows a sample configuration. 

<table><tr><td>Field</td><td>Description</td><td>Example</td></tr><tr><td>LDAP Server IP/FQDN</td><td>Target LDAP/AD server address</td><td>10.1.10.10</td></tr><tr><td>LDAP Server Port</td><td>TCP port for LDAP communication</td><td>389</td></tr><tr><td>Vendor Type</td><td>Directory server type</td><td>Active Directory / OpenLDAP</td></tr><tr><td>Common Name Identifier</td><td>Attribute used for login</td><td>uid or cn</td></tr><tr><td>Base Distinguished Name</td><td>Search base for users</td><td>ou=people, dc=example, dc=com</td></tr><tr><td>Bind Type</td><td>Authentication method</td><td>Regular/Simple</td></tr><tr><td>Bind DN</td><td>Service account used for lookup</td><td>cn=admin, dc=example, dc=com</td></tr><tr><td>Bind Credential</td><td>Password for Bind DN</td><td>**********</td></tr><tr><td>Secure Connection</td><td>Type of encryption</td><td>None (plain LDAP)</td></tr><tr><td>Custom CA Certificate</td><td>Certificate used to validate LDAP server</td><td>Not required</td></tr><tr><td>Connect via Tunnel</td><td>ZTNA tunnel ID used for connection</td><td>ZTNA-LDAP-Tunnel</td></tr><tr><td>Public CA Certificate</td><td>Not applicable — no TLS used</td><td></td></tr></table>

# LDAPS (LDAP over SSL/TLS)

<table><tr><td>Description</td><td>LDAP over SSL/TLS uses dedicated port 636. It provides encrypted communication for username/password authentication.</td></tr><tr><td>Notes:</td><td>The FIC admin configures the server to use the default port 636 or a custom port, installs the server certificate signed by CA, and binds using DN + password over secure channel.</td></tr><tr><td>Advantages:</td><td>It is simple to implement if using TLS certificates. The credentials are never sent in plaintext.</td></tr></table>

The following table shows a sample configuration. 

<table><tr><td>Field</td><td>Description</td><td>Example</td></tr><tr><td>LDAP Server IP/FQDN</td><td>Target LDAP/AD server address</td><td>10.1.10.10</td></tr><tr><td>LDAP Server Port</td><td>TCP port for LDAP communication</td><td>636</td></tr><tr><td>Vendor Type</td><td>Directory server type</td><td>Active Directory/OpenLDAP</td></tr><tr><td>Common Name Identifier</td><td>Attribute used for login</td><td>uid or cn</td></tr><tr><td>Base Distinguished Name</td><td>Search base for users</td><td>ou=people, dc=example, dc=com</td></tr><tr><td>Bind Type</td><td>Authentication method</td><td>Regular / Simple</td></tr><tr><td>Bind DN</td><td>Service account used for lookup</td><td>cn=admin,dc=example,dc=com</td></tr><tr><td>Bind Credential</td><td>Password for Bind DN</td><td>**********</td></tr><tr><td>Secure Connection</td><td>Type of encryption</td><td>LDAPS (SSL/TLS)</td></tr><tr><td>Custom CA Certificate</td><td>Certificate used to validate LDAP server</td><td>Upload CA if not public</td></tr><tr><td>Connect via Tunnel</td><td>ZTNA tunnel ID used for connection</td><td>ZTNA-LDAP-Tunnel</td></tr><tr><td>Public CA Certificate</td><td>No need to upload cert if signed by public CA</td><td></td></tr></table>

# LDAP with StartTLS

<table><tr><td>Description</td><td>Plain LDAP connection is upgraded to TLS using the StartTLS operation. It operates over the standard port 389.</td></tr><tr><td>Notes</td><td>The FIC admin configures in the LDAP user to connect the LDAP server on port 389, issues StartTLS command to initiate encryption, and binds with credentials securely over TLS.</td></tr><tr><td>Advantages</td><td>There us no need to run separate LDAPS port (636). It is flexible for environments where standard LDAP ports are used.</td></tr></table>

The following table shows a sample configuration. 

<table><tr><td>Field</td><td>Description</td><td>Example</td></tr><tr><td>LDAP Server IP/FQDN</td><td>Target LDAP/AD server address</td><td>10.1.10.10</td></tr><tr><td>LDAP Server Port</td><td>TCP port for LDAP communication</td><td>389</td></tr><tr><td>Vendor Type</td><td>Directory server type</td><td>Active Directory / OpenLDAP</td></tr><tr><td>Common Name Identifier</td><td>Attribute used for login</td><td>uid or cn</td></tr><tr><td>Base Distinguished Name</td><td>Search base for users</td><td>ou=people, dc=example, dc=com</td></tr><tr><td>Bind Type</td><td>Authentication method</td><td>Regular / Simple</td></tr><tr><td>Bind DN</td><td>Service account used for lookup</td><td>cn=admin, dc=example, dc=com</td></tr><tr><td>Bind Credential</td><td>Password for Bind DN</td><td>**********</td></tr><tr><td>Secure Connection</td><td>Type of encryption</td><td>StartTLS (upgrade to TLS)</td></tr><tr><td>Custom CA Certificate</td><td>Certificate used to validate LDAP server</td><td>Upload CA if not public</td></tr><tr><td>Connect via Tunnel</td><td>ZTNA tunnel ID used for connection</td><td>ZTNA-LDAP-Tunnel</td></tr><tr><td>Public CA Certificate</td><td>No need to upload cert if signed by public CA</td><td></td></tr></table>


LDAP with mTLS (Mutual TLS)


<table><tr><td>Description</td><td>Mutual TLS requires both client and server certificates. It provides two-way authentication in addition to password.</td></tr><tr><td>Use Case</td><td>It is used for high-security environments, and ensures both LDAP server and client identity verification.</td></tr><tr><td>Notes</td><td>The FIC admin performs the entire certificate configuration and on the LDAP server with trusted CA certificates, issues client certificate for authentication, and binds using DN + password and client certificate over TLS.</td></tr><tr><td>Advantages</td><td>It&#x27;s the strongest authentication mechanism that protects against unauthorized access and man-in-the-middle attacks.</td></tr></table>


The following table shows a sample configuration. 


<table><tr><td>Field</td><td>Description</td><td>Example</td></tr><tr><td>LDAP Server IP/FQDN</td><td>Target LDAP/AD server address</td><td>10.1.10.10</td></tr><tr><td>LDAP Server Port</td><td>TCP port for LDAP communication</td><td>636 (or 389 with StartTLS + mTLS)</td></tr><tr><td>Vendor Type</td><td>Directory server type</td><td>Active Directory / OpenLDAP</td></tr><tr><td>Common Name Identifier</td><td>Attribute used for login</td><td>uid or cn</td></tr><tr><td>Base Distinguished Name</td><td>Search base for users</td><td>ou=people, dc=example, dc=com</td></tr><tr><td>Bind Type</td><td>Authentication method</td><td>Regular / Simple</td></tr><tr><td>Bind DN</td><td>Service account used for lookup</td><td>cn=admin, dc=example, dc=com</td></tr><tr><td>Bind Credential</td><td>Password for Bind DN</td><td>**********</td></tr><tr><td>Secure Connection</td><td>Type of encryption</td><td>Mutual TLS (client + server certs)</td></tr><tr><td>Custom CA Certificate</td><td>Certificate used to validate LDAP server</td><td>Upload CA if not public</td></tr><tr><td>Client Certificate</td><td>Certificate used to authenticate client</td><td>Upload client cert + private key</td></tr><tr><td>Connect via Tunnel</td><td>ZTNA tunnel ID used for connection</td><td>ZTNA-LDAP-Tunnel</td></tr><tr><td>Public CA Certificate</td><td colspan="2">No need to upload server cert if signed by public CA. But, Client cert must still be uploaded manually</td></tr></table>

# ZTNA Tunnel support

All of the above methods are supported with or without ZTNA tunnel. 

<table><tr><td>With ZTNA Proxy Tunnel</td><td>Authentication and user synchronization traffic is encapsulated within a secure Zero Trust Network Access tunnel, adding an extra layer of protection and policy enforcement.</td></tr><tr><td>Without ZTNA</td><td>Methods operate directly over the network, relying solely on LDAP security mechanisms:
·TLS encryption (LDAPs, StartTLS, mTLS)
·Certificate validation
·Server configuration</td></tr></table>

# LDAP & AD authentication methods

<table><tr><td>Method</td><td>Port</td><td>Encryption</td><td>Use case</td></tr><tr><td>LDAP Regular Bind</td><td>389</td><td>Optional</td><td>Internal trusted network, flexible, may be plaintext</td></tr><tr><td>LDAPS (LDAP over SSL/TLS)</td><td>636</td><td>TLS</td><td>Secure authentication with dedicated SSL/TLS port</td></tr><tr><td>LDAP with StartTLS</td><td>389</td><td>TLS</td><td>Secure credentials without using LDAPS port</td></tr><tr><td>LDAP with mTLS</td><td>389/636</td><td>Mutual TLS</td><td>High-security environments, two-way authentication</td></tr></table>

# Application integration procedures

1. Configure the LDAP user source. 

2. Navigate to your SSO or application configuration. 

3. Associate the LDAP user source with the desired application. 

4. FIC uses this LDAP configuration for user validation. 

# Authentication flow

1. The end user initiates the login process via the integrated SSO application. 

2. FIC references the configured LDAP user source. 

3. FIC establishes a secure ZTNA tunnel through FortiGate if it is selected as the user source in FIC. 

4. Through this tunnel, FIC sends the LDAP bind request with user credentials. 

5. If ZTNA is not required, FIC can directly connect to the LDAP server using the configured method (LDAP, LDAPS, StartTLS, or mTLS). 

6. The LDAP server processes and responds to the request. 

7. Authentication result is relayed back to the user through FIC. 


Summary


<table><tr><td>Component</td><td>Function</td></tr><tr><td>FortiGate</td><td>Acts as a ZTNA Tunnel Server for secure LDAP/AD access.</td></tr><tr><td>ZTNA Tunnel</td><td>Provides a encrypted path between FIC and LDAP.</td></tr><tr><td>FIC</td><td>Authenticates users using LDAP/AD directory.</td></tr><tr><td>FIC/Application</td><td>Leverages LDAP user source for SSO authentication.</td></tr></table>

# Managing End-User Portal

End-user portals enable FIC end users to manage their own settings according to the permissions granted by their administrator. 

End-user portals are realm-specific and must be implemented by the administrator on a per-realm basis. Before starting to configure end-user portals on a realm, ensure that the realm has already had a functioning IdP user source configured on it. For information about IdP user source configurations, refer to Configuring IdP user source on page 205. Your end users in the IdP user source are able to authenticate and log into their end-user portals once you have enabled the End-user Portals function on the realm. 

Similar to SSO applications, the look and feel of end-user portals can be customized to align with your company's corporate theme and style. For more information, refer to Creating an End-User Portal branding theme on page 258and Applying custom branding theme to End-User Portal on page 259. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/219b4969fe4c7b3f802980309b17716da17d6e70fc5e88961117afb08b79741d.jpg)


End users' mobile phone numbers and email addresses are validated through verification codes when they are trying to log into their portals and then saved to the FIC database upon successful validation. After logging into their end-user portals, end users are able to update their mobile phone numbers if the administrator grants them the permission to do so when enabling the end-users portals. 

l Configuring End-User Portal on page 204 

l Configuring IdP user source on page 205 

l Keeping SSO applications off End-User Portal on page 206 

# Configuring End-User Portal

1. From the main menu, click Applications>End-User Portals. 

2. Click Add User Portal. 

3. Make the entries and/or selections as described in the following table. 

4. Click Save to enable the end-user portal. 

# Parameter

# Description

# General

l Name — Specify a name for the end-user portal to be created. 

l Subdomain — Enter your subdomain. This feature enables users of the End-user Portal to access the portal using your custom URL rather than the URL generated by FortiIdentity Cloud. After entering your subdomain, click the (!) icon to validate it. If the domain is available, the validation will succeed. Otherwise, choose another domain and try again. 

l Realm— Select the realm to which the end-user portal is to be added. 

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td></td><td>• Custom Branding — Click the down arrow to select a branding theme from the drop-down list or click the + (Add) to add a new one. For more information, see Creating an End-User Portal branding theme on page 258 and Applying custom branding theme to End-User Portal on page 259.
• Session Timeout— Set the length of time (in minutes) each portal session lasts before it times out. Note: This setting is not visible on end-user portals, and cannot be modified by end users.</td></tr><tr><td rowspan="2">User-Customizable Settings</td><td>When an end-user portal is created, all the end-users will inherit the existing settings of their realm. You can use the following radio buttons to allow/disallow the end users to customize their portal settings after they have logged into their end-user portals.</td></tr><tr><td>• Profile — Allow/Disallow end users to update their profiles.
• Passkey — Allow/Disallow end users to set or delete their passkeys.
• Token Renewal — Allow/Disallow end users to renew their FTM tokens.
• MFA Method — Allow/Disallow end users to change their MFA methods.</td></tr><tr><td>Authentication</td><td>• User Source — The IdP user source from the same realm. Users from the IdP user source will be able to log into the end user portals.
• Default User Source — If selected, this user source will be by default if multiple user sources are available.</td></tr></table>

# Configuring IdP user source

An end-user portal is automatically enabled and ready to use by the end users in the realm when it is created by the administrator. However, before starting to creating an end-user portal, you must ensure that the realm has already had an IdP user source configured on it. 

Following are examples of how to configure user sources for an end-user portal: 

l Example 1: Google SAML as IdP and FortiGate SSL VPN as SP 

l Example 2: Azure as SAML IdP and FortiGate as SP 

l Example 3: Google OIDC as IdP 

l Example 4: Azure OIDC as IdP 

# Keeping SSO applications off End-User Portal

SSO applications that are configured in the same realm where the end-user portals are enabled automatically show up under the Applications menu on the end-user portal. The end users can then launch the SSO apps directly from the portals by clicking the shortcuts to the apps after they have successfully logged into the portal. 

To prevent end users from accessing the SSO apps from the end-users portal, you must remove the login URLs of the SSO applications from the SSO application configurations on the FIC portal. 

# To keep the SSO app off the end-user portals:

1. From the main menu, click Applications>SSO Applications. 

2. Locate the SSO app, click the drop-down menu at the end of the row, and select Edit. 

3. In the General setting of the Edit Application page, locate the Login URL field, and remove the URL. 

4. Click Save. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/7faec8284ed8ccb92602b616a96f57721d1cf3a4fadc19313b6b9ba603820d0b.jpg)


l Once you have saved the change, the SSO application becomes inaccessible to the end users and will not show up as a shortcut on the end-users portal. 

l Removing the login URL in the configuration of an SSO application only removes end-users' direct access to it from the end-user portals, but has no impact on the function of the SSO application. 

l Repeat the steps mentioned above to remove all the login URLs 

# Configuring domain mapping

With domain mapping, end users are prompted to enter their username when trying to log into the SP. Upon inputting their username, they are automatically directed to the SP's sign-in page if the domain of their username matches the configuration. 

To configure domain mapping: 

1. Click Authentication $>$ Domain Mapping: 

2. Click Add Domain. 

3. Specify the domain name. 

4. Select the realm. 

5. Select the user source. 

6. Click Save. 

# Managing device ownership

The FortiProducts >Ownership >Devices page shows all devices under your management. 

<table><tr><td>Column</td><td>Description</td></tr><tr><td>SN</td><td>The serial number of the device.</td></tr><tr><td>CLUSTER ID</td><td>The ID of the HA cluster to which the device belongs.</td></tr><tr><td>OWNERSHIP STATUS</td><td>The status of the device ownership: 
·Consistent — The ownership of the device belongs to the current account. 
·Inconsistent — The ownership of the device does not belong to the current account and some data from the old account still remains on the device.</td></tr><tr><td>Tool</td><td>The slide-in toolbar provides the following tools: 
·Validate — Refresh the ownership status of the device. See Validating device ownership on page 209. 
·Delete — (1) Remove all user and application data that the preceding owner has left on the device. (2) Remove the device information from the Manage Device Ownership&gt;Devices table on both the preceding owner&#x27;s and the current owner&#x27;s sides. After the delete is completed, if the current owner wants to sync up the data for this device, they must execute the command exec fortiidentity-cloud update from the device, for example FortiGate. (Note: This option is available only when the ownership status of the device is &quot;Inconsistent&quot;). 
·Transfer — Start the device transfer task which will show up under the Tasks tab. (Note: This option is available only when the ownership status of the device is &quot;Inconsistent&quot;.) See Managing device transfer on page 211.</td></tr></table>

This section discusses the following topics: 

l Validating device ownership on page 209 

l Transferring devices on page 209 

l Transferring devices on FIC on page 210 

l Managing device transfer on page 211 

l Performing factory reset on page 212 

# Validating device ownership

FIC is able to handle device ownership transfer without human intervention, automatically cleaning up user data on the transferred device from the source account. 

Below are the use cases that show how FIC handles change of device ownership: 

l If you move a device (e.g., FortiGate) license and the FIC license to a new account, your FIC service will continue after the transfer. 

l If you move the FIC license to a new account but leave the device in the old account with no other FIC license, there will be no FIC service for the device. 

l If you move the device license to a new account where there is another (new) FIC license and leave the old FIC license in the old account, usage from that device now will count against the new FIC license (not the old one). 

l If you move the FIC license to a new account but leave the device in the old account, and then add a new FIC license to the old account, usage from that device will count against the new license (not the old one). 

# To validate the ownership of a device:

1. Click Applications $>$ FortiProducts $>$ Ownership. 

2. Under Devices, Identify the device. 

3. Click the tool icon, and select Validate. 

4. Click Yes. 

# Transferring devices

Device transfer must be handled through the FortiCare ticket system. 

You must have your FortiGate serial number ready and provide the source account email and the target account email. The FortiCare team will send out authorization email to the email recipients for approval. Once they have received the authorization email, the FortiCare team will start the transfer process and notify you when the device transfer has been completed. 

# Clean up user data from the source account

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/220bce5ca29f669a72285e663dd57def22263db8f17624e4a0a9a6a06a9fe639.jpg)


Clean-up of user data from the source account can be performed from the FIC portal only. See Transferring devices on FIC on page 210. 

1. Log into fic.fortinet.com using the source or target FC account. 

2. Click Applications $>$ FortiProducts> Ownership. 

3. Identify the device whose OWNERSHIP STATUS is marked Inconsistent. 

4. Click the tool icon, and selectValidate. 

5. Read the messages onscreen. 

6. Click the tool icon, and select Delete if you want to remove the users from the account. 

7. In the warning message. clickYes. 

Wait for a few minutes for the clean-up process to complete before clickingValidate. 

If you click the Validate button while the clean-up is in progress, you will see the message, “Data under this device is being deleted….” 

The clean-up process is completed if you see the "This device ownership info is up to date...." message after clicking Validate from the target account or the "Not allowed to check the device info." message when clicking Validate from the source account. 

# Transferring devices on FIC

You can transfer devices from one FIC account to another using the FIC portal. While the transfer is being processed, your end users should not notice any changes in their user experience. For example, if they have logged in through VPN, they can continue using VPN while the device is being transferred. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/d65dc3b50201c50c68c7656caa6c36d555a6c32147f9ba0303724c65ad418747.jpg)


FortiIdentity Cloud approves device transfer requests automatically if the source account has been removed or merged into another account in FortiCare. We strongly recommend clearing any sensitive user data off the device before removing it from the source account or merging it with another FortiCare account. 

# To transfer a device with data:

1. Submit a device ownership transfer ticket in FortiCare. 

2. Wait until after the ticket is processed and the ownership is transferred to the new owner in FortiCare. For example, Account A is the original owner and Account B is the new owner. 

3. Now the owner of either Account A or B can start the device transfer by selecting Applications > FortiProducts $>$ Ownership. 

4. Click Go to. 

5. Under Devices, locate the device whose OWNERSHIP STATUS is marked Inconsistent. 

6. Click the tool icon, and selectTransfer. 

7. If you are NOT the owner of the new account who has initiated the device ownership transfer, click Applications >FortiProducts>Ownership>Tasks, locate the transfer task, and click Approve. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/a9f383b10a49d4abc74a85e01c4f91f86ead8b695475aae85d7f153fcfa24620.jpg)


l Device ownership transfer tasks are viewable by both parties involved in the transfer process. 

l A device ownership transfer task cannot be initiated and approved by the same party. If you have initiated a device ownership transfer task, you must wait for the other party to approve it. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/3b0bd1095cbd1bebb7dbd2280b382c2c0bf18153419607d4d69747fd2d6fadbb.jpg)


8. Wait until the Progress column shows $100 \%$ and the Status column shows Complete. By then, the ownership of the device should have been transferred to the new owner, and any old data left on the device should have been wiped out. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/93c1a264bbda713a497c59b12fb7a2b025aa0241f1b583ee3dd0f85b50ab54b0.jpg)


Transfer tasks will remain on the page for 24 hours before being deleted automatically. 

# To transfer a device without data:

If all data related to the old account has been removed from the device, FIC can automatically transfer the device ownership to the new owner. However, the device will not appear in the new account. To establish a new connection between the FIC portal and the application (FortiGate for this case), you must log into the FortiGate device and run the CLI command "execute forttoken-cloud update". 

# Managing device transfer

The Applications>FortiProducts > Ownership>Tasks page provides tools for managing the transfer of devices. 

<table><tr><td>Cloumn</td><td>Description</td></tr><tr><td>Task ID</td><td>A system-generated identifier of the task.</td></tr><tr><td>Device List</td><td>The list of all devices in the transfer task.</td></tr><tr><td>Progress</td><td>The percentage of completion of the transfer task.</td></tr><tr><td>Status</td><td>The status of the transfer task, which could be one of the following: 
• Wait For Approve (non-clickable) 
• Complete (non-clickable) 
• In Progress (You can click to view the transfer result.) 
• Failed (You can click to view the transfer result.)</td></tr><tr><td>Keep Token</td><td>Shows either of the following : 
• True — all users will keep their token. If selected, the new owner of the device does not need to re-activate the end-users.</td></tr><tr><td></td><td>False — If selected, the new owner of the device must reactive the end-users.</td></tr><tr><td>Action</td><td>Shows the following options: 
Approve — Approve the transfer task (This option is disabled for the party who requests the device transfer.) 
Delete — Deny and remove the device transfer task.</td></tr></table>

# Performing factory reset

If you want to remove all data from a FortiGate device that uses FIC for MFA authentication before transferring or disposing the device, we strongly recommend doing the following: 

1. Before performing a factory reset, remove all data on the FortiGate by executing the CLI command "execute fortitoken-cloud sync" in the Global VDOM. 

2. After the factory reset, log in to the FIC portal and remove any data related to the device that still remains in the portal. 

For instructions on how to delete user-related data from the FIC portal, refer to Deleting users from FIC on page 111and Deleting a FortiProduct on page 116. 

# Managing HA clusters

The Applications >FortiProducts>Clusters page provides tools for managing HA cluster configuration using devices in your account. 

l Searching for a standalone device on page 213 

l Adding devices to a cluster on page 213 

l Moving devices between clusters on page 214 

l Removing devices from a cluster on page 214 

# Searching for a standalone device

On the top of the Standalone Devices panel is a Search by device's SN tool. It enables you to search for standalone devices by serial number (SN). It comes in handy when you want to locate a standalone device and add it to an existing cluster. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/08c2f1fd60af7898d8cf98b83d96b4954f155559586b084034441ee9b11d7133.jpg)


l You can search for a device by any part of its serial number (SN). However, the more specific your entry, the more accurate your search result. 

# To search for a standalone device:

1. In the Standalone panel. 

2. Type in any part of the name or serial number of the device. 

3. Click Search. 

The device or devices that match your entry now show up in the table. 

# Adding devices to a cluster

You can add any device in the Standalone Devices panel to any cluster in the Clusters panel. Once a standalone device is added to a cluster, it becomes part of the cluster and will be removed from the Standalone Devices panel. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/69f84c7a0ee0fe13a50ed7ea22013cd1213020b683a4280ae636080a108dfa90.jpg)


Before adding a standalone device to a cluster, make sure that the change you are going to make to the cluster is consistent with its actual configuration. 

1. In the Clusters panel, locate the cluster of interest. 

2. In the Standalone Devices panel, locate the standalone device of interest. See Searching for a standalone device on page 213. 

3. Select the device, and click Move in. 

4. When the Device Managementdialog pops up, be sure to read the message, and click OK. 

# Moving devices between clusters

You can also move devices between clusters in the Clusters panel. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/1e0f584811ef61679bfef74ab222ef9c278ac7f4e55492ecd29c728c70ef04fd.jpg)


Before moving a device from one cluster to another, you must make sure that the change you are going to make to the clusters is consistent with the actual configurations of your network. 

1. In the Clusters panel, locate the clusters of interest. 

2. Select the device of interest. 

3. Click Move out. The Device Management dialog opens. 

4. Read the message, click OK. 

# Removing devices from a cluster

You can remove a device from any cluster in the Clusters panel. Once a device is removed from a cluster, it becomes standalone and shows up in the Standalone Devices panel. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/2828be836ee36abee8ff5fb093ea1bdbb7ece53fc71b14928fb6a0aba768803c.jpg)


Before removing a device from a cluster, you must make sure that the change you are going to make to the cluster is consistent with its actual configuration. 

1. In the Clusters panel, locate the cluster of interest. 

2. Click the down arrow to view the devices in the cluster. 

3. Highlight the device of interest, and click Moved Out. 

4. Read the message, and click OK. 

The device is now removed from the cluster, and appears in the Standalone Devices panel. 

# Using mobile tokens

The term "mobile" refers to FortiToken Mobile (FTM) tokens for mobile devices. The Mobile Token page is readonly and shows all FTMs used by users in your account. 

You can access the page by clicking Security Devices >Mobile Token. 

<table><tr><td>Column</td><td>Description</td></tr><tr><td>SERIAL NUMBER</td><td>The serial number of an FTM.</td></tr><tr><td>USERNAME</td><td>The username of the FIC end-user to whom the FTM has been assigned.</td></tr><tr><td>REALM</td><td>The realm to which the end-user of the FTM has been assigned.
Note: The field shows &quot;default&quot; if the application associated with the end-user has not been assigned to any custom realm.</td></tr><tr><td>PLATFORM</td><td>The mobile platform of the FTM, which can be either of the following:
• Android
• iOS</td></tr><tr><td>ALGORITHM</td><td>The algorithm of time-based one-time password authentication used by the token:
• TOTP</td></tr><tr><td>REGISTRATION ID</td><td>The registration ID of the FTM.</td></tr></table>

# Using hardware tokens

The term "hardware" refers to FortiToken (FTK) which is the only hardware token that FIC currently supports. The Hardware page shows all FortiTokens used by end-users in your account. It also offers tools for adding and deleting FTKs. 

You can access the Hardware page by clicking Tokens $>$ Hardware on the main menu. The following table describes the information on the Hardware page. 

<table><tr><td>Column</td><td>Description</td></tr><tr><td>Checkbox</td><td>If checked, the corresponding hardware token becomes selected and the Delete button enabled. You can then click the button to delete that hard token. For more information, see Deleting hard tokens on page 218.
Note: You can also check the checkbox in the column header to select all the hard tokens and delete them all at once.</td></tr><tr><td>SERIAL NUMBER</td><td>The serial number of the hardware token.</td></tr><tr><td>MODEL</td><td>The model of the hardware token, which can be one of the following:
• FTK200, FTK200B, and FTK210</td></tr><tr><td>USERNAME</td><td>The username of the FIC user to whom a FortiToken has been assigned.
Note: If this field is blank, it means that the FortiToken has not been assigned to any user yet.</td></tr><tr><td>LAST UPDATE</td><td>The date and time of the most recent update of the hard token.</td></tr></table>

The Import Tokens button enables you to add hard tokens to your account. You can either manually add serial numbers of hard tokens one by one or batch-upload them by importing a .csv file which contains the serial numbers of the hard tokens you want to add to your account. See Batch-uploading hard tokens on page 217. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/efd3784e3b5ae16cad6c5f83ca288182183d693b389d194e92ca1e9f5bac589d.jpg)


FTK200CD and FTK200BCD (with the serial number prefix FTK211) are NOT supported. 

# Adding hard tokens manually

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/5e759787b58ab43755f0f7c6f6729022529d93fe755995662f3acca3330618ce.jpg)


If FTK is set as the default MFA method in the settings of a realm, you can select users on the Users page and let FIC automatically assign FTKs to them by clicking the Autoassign FTK button. See Managing users on page 103. 

# To add hard tokens manually:

1. Click Security Devices $>$ Hardware Tokens. 

2. Click the Import Tokens. 

3. Enter the serial number of the hardware token. 

4. Click the $^ +$ sign. 

5. Repeat Steps 2 through 3 above to add as many hard tokens as you have available. 

6. Click Save. 

The Import Hard Token dialog closes, and a message pops up in the upper-right corner of the Hardware page, informing you how many hard tokens have been successfully added and how many have failed (if any) to be added. You can either click OK to dismiss the message, or wait for a few seconds to let it automatically close itself. The serial numbers of the hardware tokens that are successfully added now appear on the Hardware Tokens page. 

# Batch-uploading hard tokens

You can also batch-upload all the hard tokens you want to add at once if you have access to a .csv file that contains the serial numbers of the hard tokens to be added. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/a9df4ee9719d9ddd0295d07bf0b22d42dfc7d4cddca1b399e2cfb12f2812fea3.jpg)


Be sure to have the .csv file ready before starting the following procedures. 

# To batch-upload hard tokens:

1. Click Security Devices $>$ Hardware Tokens. 

2. Click Import Tokens. 

3. In the upper-right corner of the dialog, click Upload CSV file. 

4. Locate the .csv file with information about the hardware tokens in your file system, and click Open. 

The Windows Upload File dialog closes, and all the serial numbers of the hard tokens in the .csv file are now added to the Import Hard Tokens dialog. 

5. Click OK. 

The Import Hard Token dialog closes, and a message pops up in the upper-right corner of the Hardware page, informing you how many hard tokens have been successfully added and how many have failed (if any) to be added. You can either click OK to dismiss the message, or wait for it to automatically close itself in a few seconds. The serial numbers of the hard tokens that are successfully added now appear on the Hardware page. 

# Assigning a hard token to a user

A hard token shown on the Hardware page without a username means that it has not been assigned to any enduser yet, and can be assigned to any end-user in your FIC account. 

# To assign a free hard token to a user:

1. Click User Management $>$ Users. 

2. Identify the user, click the tool icon, and select Edit. 

3. For Auth Method, select FTK. 

4. Click Apply. 

# Deleting hard tokens

The Hardware page provides tools to delete hard tokens that are no longer needed. You can delete one, multiple, or all the hard tokens at once. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/7239309d531079bccd41b4fa87c56b0f0451cb28b254dd3c0b26b0c5154ebe43.jpg)


Only unassigned FTK tokens can be deleted. 

# To delete a hardware tokens:

1. Click Security Devices $>$ Hardware Tokens. 

2. Identify the hardware token, and select it (with the checkbox). 

3. Click Delete. 

4. Click Yes. 

# Using passkeys

Support for passkeys has been implemented in FIC using WebAuthn. According to FIDO Alliance, Web Authentication (WebAuthn), a core component of FIDO Alliance’s FIDO2 set of specifications, is a web-based API that allows websites to update their login pages to add FIDO-based authentication on supported browsers and platforms. FIDO2 enables users to leverage common devices to easily authenticate to online services in both mobile and desktop environments. 

Passkeys are becoming the norm for enhanced protection in many sites. With passkey support, customers are able to meet higher security standards and protect their organizations from threats like phishing. 

# Use Case

For example, there are two users, John and Todd, in Company A. Bob is the FIC admin for the organization. The company wants to require all end-users in their company to use passkeys using either the FortiToken 410 USB key or their mobile phones. 

# To add the FortiToken 410 USB key as the passkey for John, Bob and John must do the following:

1. Bob sets up a PIN for the FortiToken 410 USB key. 

2. Bob launches FIC, navigates to User Management >Users, locates John, and clicks the tool icon and selects Manage Passkeys. 

3. Bod then adds the FortiToken 410 USB key to John's profile. 

4. John will get the registered FortiToken 410 USB key from Bob, and Bob will share the PIN with him. 

5. John can change the PIN for the FortiToken 410 through Security key management in his computer. 

6. John can now choose to use 'Login with Registered Passkey' for any SP configured with the FIC's IdP Proxy and use FortiToken 410 USB as Passkey. 

# To add a SmartPhone as passkey for Todd, the following must be done:

1. Todd needs to bring his phone to Bob 

2. Bob launches FIC, navigates to User Management >Users, locates Todd, and clicks the tool icon and selects Manage Passkeys. 

3. Bob choose Todd's iPhone or Android device to save the Passkey and a QR code is be generated. 

4. Todd then scans the QR code to his phone and adds the passkey to his device. 

5. If Todd is a new employee who gets a company provided phone, Bob can scan the QR code in Todd's company-provided phone. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/080e76cad19d63b7c700bdbd4f3c8d3ad3e9117301519bbcc53e2b81b4f24281.jpg)


Currently, end users are not able to provision their passkeys by themselves. It must be done by an FIC admin. To register their SmartPhones, end users must bring their phones to their FIC admin who can scan the QR code generated to their phones. 

# Registering FortiToken 410 USB key in Windows devices

Before registering a USB key, a PIN has to be set up for the key first. The following are the sample steps to set up the PIN for a FortiToken 410 key in Windows 11 machine. 

In the use case above, Bob , the FIC admin, needs to set a PIN for the FortiToken 410 USB key to be used by John, using the following steps: 

1. After inserting the FortiToken 410 key in a USB slot in the Windows machine, search for Setup Security Key in the Windows taskbar search. Then choose Security Key $>$ Sign in to apps with Security key $>$ Manage. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/475cdc1bec820c61a13a559105d8c196ff120b408bbdbc4eb8f34c2563a2ab25.jpg)


2. Choose Security Key PIN and set up a PIN for the key. 

# Registering a USB passkey for an end user

To add a FortiToken 410 USB key as passkey for John, Bob must do the following: 

1. Click User Management $>$ Users, and search for John (end user) in this example. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/544a368d700fb53ed3b819472a2b71a395a6e3251abb6c889e190b7de0b5bce3.jpg)


2. Click the tool icon, and select Manage Passkey. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/f535ba94b675f11ab02ba71a8774214a3042ed168ef9265f95f561f96121ed6a.jpg)


3. Provide a name for the passkey (e.g., ftk-410 in the example shown in the following screen shot). 

# Manage Passkey for john@ net

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/2ef3a87fec032b91154d98dc87ac06a5bfcf50d88e6fc22b1b3e5b3f4230a81f.jpg)


A security key allows john@[ Jnet to complete multi-factor authentication conveniently and more securely,when signing in to SAML Application.To get started, give the security key a name so you know which key(s) you registered at a later point in time. 

PassKey Name 

ftk-410 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/5de9ec729e49e394201e96ed69ac1c211eda140b8565c9970b84d72fd426d014.jpg)


4. Choose Security Key in the Wprompt, 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/762d0bc8c4ce018b24dbc66f11a8ac6433fea2ee69e8d85808f3fe0c7ac2dcc1.jpg)


5. Provide the PIN for the FortiToken 410 configured in the section Register FortiToken 410 USB key in Windows devices (at the beginning of this section). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/82c1fb144458212f4d83eb668c5c614781b776bbad63ec11c0227f86a5bb7a48.jpg)


6. Once the PIN is authenticated, the system will prompt Bob to press the security key. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/ccd83e48bf382bb811842dc6ade3062e9eb659f00219eb8acd2908017d11cf0f.jpg)


Windows Security 

# Continue setup

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/ffcd885207348cfd1882d16f0f3507caa1a2a2680aff9ed60bb6df41eac19282.jpg)


Touch your security key. 

Cancel 

7. Once the key is successfully registered, the key appears on the screen, as illustrated in the following image. 

Manage Passkey for john@l ].net 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/b522f41a89b5bd316582989fe03715ac1cef71ab3bb1601ae644e54483c76989.jpg)


A security key allows john@[ }.net to complete multi-factor authentication conveniently and more securely,when signing in to SAML Application. To get started, give the security key a name so you know which key(s) you registered at a later point in time. 

PassKey Name 

ftk-410 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/00a30d3abb526eeac67cba729b78ed9aa4afe1f9b596cb40813dd6902efc7c3c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/4d80f5c1ee5f66ad5fe44b0b8218dfd19657171e0c0813698b84e84fe1f25179.jpg)


ftk-410 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/ece118e49e1f4ebb5b2814d41ac44e05487f90995b0fe9990baa9d3962bdb48d.jpg)


# Authenticating with the USB passkey in IdP proxy

1. Before trying to authenticate with any SP, John will first change the PIN shared by Bob for the FortiToken 410 key. After inserting the FortiToken 410 key in a USB slot in the machine, John must search for Setup Security Key in the Windows taskbar search, choose Security Key $>$ Sign in to apps with Security key > Manage, provide the existing PIN that Bob has shared, and then update the PIN. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/25e4d5e657ed680d2afd92ee17789a0ca244489475f7449287c4b28158d570ad.jpg)


2. After successfully changing the PIN, John opens any SP configured with FIC's IDP proxy. 

3. After successful authentication with the external identity provider to access a service provider, John is presented with the auth.fortinet.com page from FIC for MFA. John then needs to choose Login with Registered Passkey. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/91ba6a66a819efeb08938568d7bdd510bae32a660c07ef7d7207815443a7553c.jpg)


4. John chooses Security key to use the FortiToken 410 USB passkey. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/e1f84ce566536cafc9c34f0d1ea0593805e305e2028760c2fadc96b9135cb49b.jpg)


5. John provides the PIN for the FortiToken 410 passkey. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/da1bf55a1106cad247af2d80d342f5cfde81f16c5be178464697cf2911fcc037.jpg)


6. After the PIN is validated, John must follow the instructions and touch the FortiToken 410 passkey. 


Login to Your Account


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/1b99329a66da8e98d737b0ef2da8c2fa6aa90120d33b62f9547309983f4575e2.jpg)


# Registering phone passkeys for an end user

For a phone to be added as passkey for Todd (end user), Bob must do the following: 

1. Click User Management $>$ Users, search for the user, "Todd", in the following example, and choose Manage Passkey from the tool menu. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/f59c3a6b06e272bdc3c226e9c9099959b2634ccdc32f98af1b43e73c98f9e313.jpg)


2. Provide a name for the passkey, 'android' in the following screenshot. 

# Manage Passkey for todd@[ .net

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/2272cb09636c162fabc0869ee0f2b1c67708c469fee46cba9bc3b975073801c4.jpg)


A security key allows todd@ ].net to complete multifactor authentication conveniently and more securely,when signing in to SAML Application.To get started, give the security key a name so you know which key(s) you registered at a later point in time. 

PassKey Name 

android 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/a01b31b949d0a6616204aa78537cb7fb34f56e4ecaa1a25c9b58a9a76cddd8df.jpg)


3. Select iPhone, iPad, or Android device from the prompt. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/9836836bdf61121ecca2c9596c7ab0a0b455334aa5712f3839fabf71e90619ac.jpg)


4. Ensure Bluetooth is enabled in both his computer and the phone and scan the QR code. In this case , Todd's phone will be used to scan the QR code. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/a58f27fb256d0c7da8025834088256b33ca28115beefdeb85167033f2ac41fc6.jpg)


Windows Security 

× 

# iPhone, iPad, or Android device

Scan this QR code to save a passkey for "fortinet.com" on your device. 

This request comes from the app "chrome.exe" by "Google LLC". 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/6e5718c151bb818ef971dcdc76d5f1d90aa5b4fa7bc80455fd7837a2b8d25eba.jpg)


Cancel 

5. The phone will automatically prompt to provide the screen lock or other protection mechanism configured in the phone. Follow the instructions on the phone to add the passkey. 

6. Once the passkey is successfully added, the following confirmation will appear on the FIC portal screen to admin Bob. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/ce836b30e0878af39bb17ca02d454a7f7fd0b2d07bf73c285fe01fbd56fe5d1b.jpg)


Windows Security 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/e76c37ffe507fbefcd5177cd41835f23c06d8d82b637a8e1135d52e3773a45d1.jpg)


# iPhone, iPad, or Android device

Scan this QR code to save a passkey for "fortinet.com"on your device. 

This request comes from the app "chrome.exe" by "Google LLC". 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/ddf91640841e27c4e768dc8356ec0743aa2c33fac4c3075d2f23c664fcda7237.jpg)


# Device connected! Continue on your device

Cancel 

7. Once the phone is successfully added, Bob will see the following confirmation on the FIC portal. 

# Manage Passkey for todd@l net

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/1ab5c090e65bf9b38ec256d0bb05b0b1a4ebcc2e4b440d42f408ab26c32dc73c.jpg)


A security keyallows todd@ net to complete multifactor authentication conveniently and more securely,when signing in to SAML Application. To get started, give the security key a name so you know which key(s) you registered at a later point in time. 

PassKey Name 

android 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/4c2dbdde0ecb4084e7cdc0e988fbc2d814e47189880844dd6d8ef9010d9aaaa6.jpg)


android 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/a8e8ed5281f09582af3c5c96f8c03b64f487f44deebb6322adb5a3c278c7e82e.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/b4938b7d34fcb86f3c5c2a38e10b3c4757f6606818b8ed7280d06d272f0dd807.jpg)


# Authenticating with a phone passkey in IdP proxy

1. After successful authentication with the external identity provider in his computer for a configured service provider, the user (Todd in this case) will be presented with the auth.fortinet.com page from FIC for MFA. Choose Login with Registered Passkey. 

# Login to Your Account

Username 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/97fe8fd69065303261f6c6f4f4dbe27048fdcd0ca85205173eb0d23814664b18.jpg)


Token 

OTP code 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/f74e080bb18bab07eaabec17cefa5095bad4a4c86e60d334970f399b27c2539c.jpg)


2. As the phone is used for the first time after provisioning, a QR code will pop up. Todd will scan the QR code. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/0e5716b188e527e2301599af24ca670699e7a639be0ea52b77e5def9f29792a8.jpg)


Windows Security 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/6123addde60d1d7afb7050ecae4fef26086df8bd5e6bbe8a40e075883fa44e23.jpg)


# iPhone, iPad,or Android device

Scan this QR code with the device that has the passkey for "fortinet.com". 

This request comes from the app “firefox.exe"by "Mozilla Corporation". 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/5079272994c1e0935038bd8a509a7d36f62139fc16d76a17e1c1cce42cca364b.jpg)


Cancel 

3. Follow the instruction on the phone to provide the screen lock or other authentication mechanisms in the phone. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/c9b456bd52e1442c49290b5843e56d37d46705da91419ce527065f97ccc4cd16.jpg)


4. After the phone is set up successfully, Todd will be able to log into the service provider. 

5. Now that the Android phone is registered with Todd's computer, when Todd tries to log in the next time, his phone will be listed as one of the choices (moto gstylus 5G (2022) in the following screenshot). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/5fb38714791450b57a9d2109db186afdfeca147495f8ea0ca4e8c808452bab56.jpg)


Windows Security 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/5f4f7e65874402f4594f2bdeca822b48c483876e85be9314d57e73b0a2a2db78.jpg)


# Sign in with your passkey

To sign in to "fortinet.com",choose a device with a saved passkey. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/ae2f20f97e2149d3d89cd93f909fe8ba39289292fbcb5241ff19eda5f9e57f50.jpg)


moto g stylus 5G (2022) 

More choices 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/4a9ca68606825bc650828b019d798e87294b3da54d65b28ea822eebabbd2b566.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/6133f6d9d3eae8eb065c4689032ec546ce7713cf0df3be26451ea1322cb00b7f.jpg)


moto g stylus 5G (2022) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/8102618e43ee167eb4726a6d68ec2073af7c53194a456d11b9dee62e81a1736b.jpg)


iPhone, iPad,or Android device 

Next 

Cancel 

6. Clicking on the phone will send a notification to the phone and the user will then have to provide the screen lock or other authentication mechanisms configured in the phone to authenticate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/3a9a62ebfe87d6694b799993cc26fd8190945c9d814f4524ce823badaaecbd9e.jpg)


Windows Security 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/5b520915bea230746730418431c9d9e8b8626615405b5c211f13f2017ca78f0a.jpg)


# Check your device

Sign in to "fortinet.com" with the passkey saved on "moto g stylus 5G (2022)". 

This request comes from the app "firefox.exe"by "Mozila Corporation". 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/bf14b57877cfe6756a23af57247cebb6d03df22af8e9b1c3b1357ac4a3d7a781.jpg)


Notification sent 

Cancel 

# Viewing logs for passkeys

# Management log:

1. Navigate to Log and Report $>$ Management Logs, click Filter, and select Passkey in the Resource field. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/040de8ad14ba3da9aa9c1cd3d4d6e47afe016cd3d24cf67bd31f50f5650cb1c5.jpg)


2. Click the Details icon to view log details. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/1353b3f87b7717d76075742201f12647f8577e94103eeaa387fbabf6fadda5f7.jpg)


# Authentication log:

1. Navigate to Log and Report $>$ Management Logs, click Filter, and select verify passkey auth response in the Action column to narrow down the search to passkey auth responses. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/1c53455c2e64a3e1d0c0a7d607b8087f68f3845e5fe1c64cf0fad38da4ab81ce.jpg)


# 2. Click the Details icon to view log details.

Application auth.fortinet.com 

Username todd@ ]net 

Realm default 

Action verify passkey auth response 

Status 200 

Result Success 

Request ID fas-req-94961880-1720-£ ed1 

IP Address 17 

Location N/A 

Response successfully authenticated with passkey 

# Deleting a passkey

There are two ways to delete passkeys. 

# User Management menu:

1. Navigate to User Management >Users, and locate the user, 

2. Click the tool icon, select Manage Passkey, and click the X sign. 

# Delete PassKey

Are you sure you want to remove "android"? This PassKey will not be available for access anymore. 

Cancel 

Yes 

3. Click Yes. 

# Manage Passkey for todd@ net

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/3afa877cf69f7b90409c8196b040c18941750349a74b324f0e6764ff89a48a63.jpg)


A security key allows todd@[ ]net to complete multifactor authentication conveniently and more securely,when signing in to SAMLApplication.To get started, give the security key a name so you know which key(s) you registered at a later point in time. 

PassKey Name 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/cc536edfe8f28965ce47b3d0d8fb66230d7067ff56cfe12eddede7c0467f3392.jpg)


# Security Devices menu:

1. Navigate to Security Devices $>$ Passkey, select the passkey, and click Delete. 

2. Click Yes. 

# Delete Passkeys

Are you sure you want to delete the following Passkeys 

· ftk-410 

Cancel 

Yes 

# Session monitor

The Monitor $>$ IdP Sessions page is a dedicated monitoring page for administrators to oversee and manage authenticated user sessions in real time. It provides visibility into active IdP and IdP proxy sessions. 

The session monitor applies to both direct IdP sessions and IdP proxy sessions managed by FortiIdentity Cloud, providing monitoring capabilities of authentication flows within the system. It presents a comprehensive table view of all active sessions, enabling administrators to quickly assess the authentication landscape. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/b24b9a9593ef82ada36290c0aa6f5203ab91027b65046aa5fab5eb16deec39b1.jpg)


The current implementation is for terminating IdP sessions on FortiIdentity Cloud only when FortiIdentity Cloud is configured as the IdP or the IdP proxy. When an IdP session is terminated by the admin, the end users will be prompted for authentication from FortiIdentity Cloud when the SP/RP session timeout expires. 

# Viewing basic session information

Each entry in the session monitoring table shows critical information of the sessions organized in a clear, accessible format. 

# To view basic session information:

1. On the FIC portal, navigate to Monitor $>$ IdP Sessions. 

The following shows the information on the IdP Sessions page. 

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>Username</td><td>The authenticated user identifier</td></tr><tr><td>User Source</td><td>The IdP user source to which the user belongs</td></tr><tr><td>UserID</td><td>Whether the user is from FIC&#x27;s local source or a remote user</td></tr><tr><td>Session Start Time</td><td>Timestamp indicating when the session was established</td></tr><tr><td>Session Expiry Time</td><td>Timestamp indicating when the session is scheduled to expire</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/6b56e8e8d2c41cc570c286fb6b47dd988f12c751933ccb8ad10e9eff7880f384.jpg)


By default, the IdP Sessions page only displays the latest 10 sessions. If a session is not listed in the latest 10 sessions, you can use the filter option to search for the session by username or realm. 

# Viewing detailed session information

You can select any session from the table to view its details, which include all the basic information plus the following additional insights: 

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>Session ID</td><td>Session ID of the session details displayed</td></tr><tr><td>Location &amp; Device</td><td>Location and details of the device from which the session originated</td></tr><tr><td>Timing</td><td>Session duration along with the start and expiration time of the session</td></tr><tr><td>User</td><td>Details of the user, such as username and email, from the user attributes</td></tr><tr><td>Authentication</td><td>IdP user source to which the user belongs</td></tr><tr><td>User Type</td><td>Local or Remote</td></tr><tr><td>Connected Services</td><td>The SSO application from which the user session originated</td></tr><tr><td>View User Attributes</td><td>Click the user attributes to display the attributes from the assertion, for example,Username and Email.</td></tr></table>

# Terminating a session

You can terminate IdP sessions using one of the following ways: 

l In the Monitor $>$ IdP Sessions page, identify the session, click the three vertical dots and select Terminate. A confirmation pops up with the username and session ID. The IdP session of the user will be terminated once you have confirmed it. 

l Select all the sessions to be deleted and click the Terminate button at the top to bulk-delete all the selected sessions. 

l In the details page of a session, click the Terminate Session button to terminate the session. 

# Search functionality

The Monitor $>$ IdP Sessions page enables you to quickly search for specific sessions by username or realm. The feature comes in handy for rapid investigation and troubleshooting in environments with many concurrent sessions. 

# Logs

Logs capture operational and administrative events that happened on FIC. Events can be performed by an FGT VDOM admin user or FIC itself. 

FIC has two types of logs: 

l Usage data on page 247 

l Authentication logs on page 247 

l Management logs on page 249 

l SMS logs on page 251 

l Order logs on page 252 

# Usage data

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/d2cf5ebcc4291fa5515fc24dc50566dbc6bd2e4edd8a52967fec4303f389af2e.jpg)


The usage graph shows the number of user quota/SMS credits consumed. If you want to view usage by user only, click to turn SMS usage data off, and vice verse. 

1. Click Log and Report $>$ Usage. 

2. Click the Realms drop-down, and select a realm of interest. 

3. On top of the page, select Daily, Monthly, or Current, 

4. Click in the From box, and set the start date or month of the year. 

5. Click in the To box, and set the end date or month of the year. 

6. Click Filter. 

7. If you've select Daily (in Step 2 above), click the Usage Type drop-down menu and select one of the viewing options. 

8. Click the legend at the bottom of the usage chart to show or hide usage data of your choice. 

9. Mouse over a bar to view the total number of user quota/SMS credits for the given time period. 

10. While in Daily view, click View Usage Details to view detailed daily usage data, or click Export CSV to export the usage data in a .csv file. 

# Authentication logs

Authentication logs capture authentication attempts that your FIC end-users have made. 

# Viewing authentication logs

1. Click Log and Report >Authentication Logs. 

2. Click Filters. 

3. Select the filter(s). 

4. Click OK. 

Each authentication log captures the following data: 

<table><tr><td>Column</td><td>Description</td></tr><tr><td>TIMESTAMP</td><td>The date and time of an authentication request. 
Note: FIC captures the time of an event in UTC time, and then converts it to the client browser&#x27;s local time zone, which is the time shown in the timestamp.</td></tr><tr><td>USERNAME</td><td>The username of the user who made the request.</td></tr><tr><td>APPLICATION</td><td>Shows either of the following: 
• The serial number and VDOM name if the application is an FGT device. 
• The source IP address if the application is a third-party device.</td></tr><tr><td>REALM</td><td>The realm ID of the realm from which the authentication request is attempted.</td></tr><tr><td>ACTION</td><td>The authentication action.</td></tr><tr><td>STATUS</td><td>The status of the authentication request expressed in standard HTTP status codes. See List of HTTP Status Codes.</td></tr><tr><td>RESULTS</td><td>The outcome of an authentication request, which can be either of the following: 
• Success 
• Failed</td></tr><tr><td>DETAILS</td><td>View log details.</td></tr></table>

# Filtering logs by date and time

This option enables you to display logs for the period of time you specify. 

1. In the upper-left corner of the page, choose the start date and time and the end date and time. 

2. Click Filter. 

# Filtering logs by user

This option enables you to filter the logs by username. 

1. In the upper-left corner of the page, below the Start date and End date filter, click user. 

2. From the drop-down menu, select a username. 

# Filtering logs by status

This option allows you to filter logs by HTML status code. 

1. In the upper-left corner of the page, below the Start date and End date filter, click status. 

2. From the drop-down menu, select an HTML status code. 

# Sorting the log table

You can sort the entries in the log table by clicking any of the column headers, namely: 

l Timestamp 

l Username 

l applications 

l Results 

# Management logs

Management logs show management activities that have occurred in your account. 

# Viewing management logs

1. Click Log and Report $>$ Management Logs. 

2. Click Filters. 

3. Select the filter(s). 

4. Click OK. 

A management log entry contains the following data: 

<table><tr><td>Column</td><td>Description</td></tr><tr><td>SOURCE</td><td>The source of the request, which can be either of the following:
• application
• FIC portal</td></tr><tr><td>TIMESTAMP</td><td>The date and time of the request.
Note: FIC captures the time of an event in UTC time, and then converts it to the client browser's local time zone, which is the time shown in the timestamp.</td></tr><tr><td>AMINISTRATOR</td><td>The authorized entity that made the request, which can be either of the following:
• The serial number of FGT if the request was made from FGT.
• The username of the FIC user if the request was made from the FIC</td></tr><tr><td></td><td>portal.</td></tr><tr><td>ACTION</td><td>The type of action.</td></tr><tr><td>RESOURCE</td><td>The t of an action. For example, who or what is changed?
Note: If the subject is an end user, it includes the account to which the user belongs.</td></tr><tr><td>STATUS</td><td>The status of a management event.</td></tr><tr><td>REALM</td><td>The realm involved in the event.</td></tr><tr><td>DETAILS</td><td>View log details.</td></tr></table>

# Filtering logs by date and time

This option enables you to display logs for the period of time you specify. 

1. In the upper-left corner of the page, choose the start date and time and the end date and time. 

2. Click Filter. 

# Filtering logs by user

This option enables you to filter the logs by username (email address). 

1. In the upper-left corner of the page, below the Start date and End date filter, click User. 

2. From the drop-down menu, select a username. 

# Filtering logs by action

This option allows you to filter logs by action. 

1. In the upper-left corner of the page, below the Start date and End date filter, click Action. 

2. From the drop-down menu, select an action. 

# Filtering logs by status

This option allows you to filter logs by status. 

1. In the upper-left corner of the page, below the Start date and End date filter, click Status. 

2. From the drop-down menu, select a status. 

# Filtering logs by realm

This option allows you to filter logs by realm ID. 

1. In the upper-left corner of the page, below the Start date and End date filter, click Realm. 

2. From the drop-down menu, select a realm ID. 

# Filtering logs by subject

This option allows you to filter logs by subject. 

1. In the upper-left corner of the page, below the Start date and End date filter, click Subject. 

2. From the drop-down menu, select a subject. 

# Filtering logs by subject ID

his option allows you to filter logs by subject ID. 

1. In the upper-left corner of the page, below the Start date and End date filter, click Subject ID. 

2. From the drop-down menu, select a subject ID. 

# Sorting the log table

You can sort the log entries in the table by clicking any of the column headers, namely: 

l Source 

l Timestamp 

l Administrator 

l Action 

l Subject 

# SMS logs

The SMS logs page shows all logs of your SMS usage. The following table shows the information about log entries. 

# Viewing SMS logs

1. Click Log and Report $>$ SMS Logs. 

2. Click Filters. 

3. Select the filter(s). 

4. Click OK. 

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>TIMESTAMP</td><td>The date and time the log entry was generated. 
Note: This is the timestamp of the web browser in which FIC is operated.</td></tr><tr><td>APPLICATION</td><td>The application that sent SMS message.</td></tr><tr><td>REALM</td><td>The realm to which the application is assigned.</td></tr><tr><td>ACTION</td><td>The action that FIC took.</td></tr><tr><td>USER</td><td>The end-user upon whom the action was performed.</td></tr><tr><td>COUNTRY</td><td>The country or region where the end-user&#x27;s phone number is registered.</td></tr><tr><td>RATE</td><td>The wireless phone rate.</td></tr></table>

# Filtering SMS logs

1. In the upper-left corner of the SMS page, click the Filters icon. 

2. Make the desired selections. 

3. Click ok. 

# Filtering logs by date

1. Click the From field and select a start date. 

2. Click the To field and select an end date. 

3. Click Filter. 

# Exporting SMS logs

1. In the upper-right corner of the SMS page, click the Export CSV button. 

2. In the Download pop-up, click Open file. 

3. Save the file on your computer or a location on your network. 

# Order logs

The Log and Report $>$ Orders page shows logs of all the purchase orders that you have placed in FIC. It shows the following information: 

<table><tr><td>Field</td><td>Description</td></tr><tr><td>ORDER NUMBER</td><td>Order number</td></tr><tr><td>DESCRIPTION</td><td>Description of the order</td></tr><tr><td>STATUS</td><td>Order status</td></tr><tr><td>DATE</td><td>Date the order was created</td></tr><tr><td>ACTION</td><td>View order details</td></tr></table>

# Viewing order details

Apart from viewing the general order information, you can also drill down to see the details of a specific order. 

# To view the details of an order:

1. Locate the order of interest. 

2. Click the ACTION button on the far right of the entry. 

<table><tr><td>QUANTITY</td><td>CONTRACT NUMBERS</td><td>SKUS</td><td>DESCRIPTIONS</td><td>POINTS</td><td>STATUS</td><td>START D...</td><td>END DATE</td></tr><tr><td rowspan="3">31</td><td>9236SG871928</td><td>FC1Z-15-IDCLD-444-02-00</td><td>Fortidentity Cloud Subscription for 25-499 users</td><td></td><td></td><td></td><td></td></tr><tr><td>2302PU828179</td><td>FC1Z-15-IDCLD-241-02-00</td><td>Premium Web Support Fortidentity Cloud Subscription for 25-499 users</td><td>93.99</td><td>fulfilled</td><td>02-01-2027</td><td>03-01-2027</td></tr><tr><td>3124WA306321</td><td>FC1Z-15-IDCLD-242-02-00</td><td>Premium Comprehensive Support Fortidentity Cloud Subscription for 25-499 users</td><td></td><td></td><td></td><td></td></tr></table>

# Using templates

FortiIdentity Cloud (FIC) templates are the message templates that FIC uses to send OTP and token activation or transfer notifications to its end users. FIC can notify its end users of such activities either by email or SMS, depending on your configuration. Not only can you choose from the default templates, but also create templates of your own. 

<table><tr><td>Column</td><td>Description</td></tr><tr><td>NAME</td><td>The name of the template.</td></tr><tr><td>METHOD</td><td>The way the template is used.</td></tr><tr><td>TYPE</td><td>The template type.</td></tr><tr><td>DEFAULT</td><td>Whether the template is a default one.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/f765c967160b36c819a74c39122c4406ba7e1af5e71f5f89a0767942c24905a0.jpg)


The default templates are read-only, and cannot be altered. 

l Creating a custom template on page 254 

l Editing a template on page 255 

l Using templates on page 255 

l Deleting a template on page 256 

# Creating a custom template

1. Click Customization>Templates. 

2. Click Add Template. 

3. For Method, select a notification method. 

Note: Method refers to the means that FIC uses to send OTP and token activation or transfer notifications to its end-users. To use email, you must provide a valid email address; to use SMS, you must provide a valid phone number with the correct country code for each and every end-user. 

4. For Type, select a desired message template. 

Note: FIC offers three types of template, and each template is for a specific purpose. Be sure to create all the three types of template to take full advantage of this feature. 

5. Click Confirm. 

6. Specify a unique template name. 

7. Make the required changes to the message subject. 

8. Make the desired changes to the message content, if you like. 

9. Click Preview to review the message. 

10. Click Save. 

# Editing a template

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/ff0f8c6911e17aa3fb7699364c929e418c482dc7eaa739a1a6cb0a94fe6ae7e6.jpg)


Only custom templates can be edited. Default templates are read-only and cannot be edited. 

# To edit a template:

1. Click Customization>Templates. 

2. Locate the custom template of interest. 

3. Click the tool icon and select Edit. 

4. Make the desired changes. 

5. Click Preview to review the changes. 

6. Click Save. 

# Using templates

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/bdf2037051554a7adedaf0dc022a1c4968f406b5bd0f8e5f8439324c264ea2b4.jpg)


All templates are applied at the realm level. 

# Applying a token activation/transfer notification template

1. Click User Management $>$ Realms. 

2. Locate the realm of interest. 

3. Click the tools icon and select Settings. 

4. Click the FTM tab. 

5. Select the desired template. 

6. Click Apply Changes. 

# Applying an email OTP template

1. Click User Management $>$ Realms. 

2. Locate the realm of interest. 

3. Click the tool icon and select Settings. 

4. Click the Email MFA tab. 

5. Select the desired template. 

6. Click Apply Changes. 

# Applying an SMS OTP template

1. Click User Management $>$ Realms. 

2. Locate the realm of interest. 

3. Click the tool menu, and select Settings. 

4. Click the SMS MFA Setting tab. 

5. Select the desired template. 

6. Click Apply Changes. 

# Deleting a template

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/0dbc831850fe4c0a471a2d9544fd42bc4ea3994674b5058de21b1165987fde22.jpg)


Only custom templates can be deleted. Default templates are read-only, and cannot be edited or deleted. 

# To delete a template:

1. Click Customization>Templates. 

2. Locate the template. 

3. Click Delete. 

4. Click Yes. 

# Alarms

The Alarms page enables you to configure alarm events to notify users when their consumption of user quota or SMS credits has reached the specified threshold. Alarms can be applied to your entire account or specific realms in your account. FIC sends out email messages to users specified in the alarm event configuration when the alarm is triggered. 

l Creating a user quota alarm on page 257 

l Creating an SMS credit balance alarm on page 257 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/9e32bd0af1508ad10ad7bfcf1e6ab8503de75bfe4e6862a86e654a88bc803001.jpg)


Configuration of an alarm event starts with the configuration of receivers and receiver groups. Receivers are users who receive alert notifications. See Configuring receiver groups on page 274 and Configuring receivers on page 274. 

# Creating a user quota alarm

1. Click Settings $>$ Alarm. 

2. Click Add Alarm. 

3. For Resources, select Users. 

4. For Level, select Realm or Global. (Note: If Global is selected, the alarm will be applied to your entire account; if Realm is selected, you must select the specific realm or realms from list of realms.) 

5. For Threshold, enter a value between 0 and 99 as a percentage. 

6. Enter a description of the alarm event. (Optional) 

7. For Groups, select the receiver group(s). See Configuring receiver groups on page 274. 

8. Click Save. 

# Creating an SMS credit balance alarm

1. Click Settings $>$ Alarm. 

2. Click Add Alarm. 

3. For Resources, select SMS. 

4. For Level, select Realm or Global. (Note: If Global is selected, the alarm will be applied to your entire account; if Realm is selected, you must select the specific realm or realms from the list of realms.) 

5. For Threshold, enter the numeric value to be used as the SMS credit threshold. 

6. Enter a description of the alarm event. (Optional) 

7. For Groups, select the receiver group(s). See Configuring receiver groups on page 274. 

8. Click Save. 

# Managing custom branding

The branding feature enables you to customize the look and feel of your SSO applications or end-user portals with your own branding theme. This includes background color, text color, and button color, etc. You can also use your own logos or tag lines. 

l Creating an SSO application branding theme on page 258 

l Creating an End-User Portal branding theme on page 258 

l Applying custom branding theme to SSO application on page 259 

l Applying custom branding theme to End-User Portal on page 259 

l Deleting a branding scheme configuration on page 260 

# Creating an SSO application branding theme

1. Click Customization $>$ Branding. 

2. Click Add Branding . 

3. Make the entries and selections as described in the following table. 

4. Click Save. 

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>Name</td><td>Enter a unique name for the SSO application branding theme configuration.</td></tr><tr><td>Site</td><td>Single Sign-On</td></tr><tr><td>Primary Color</td><td>Select the primary color of the SSO application branding theme.</td></tr><tr><td>Accent Color</td><td>Select the accent color of the SSO application branding theme.</td></tr><tr><td>Logo</td><td>Copy and paste the link to your logo image file here.</td></tr></table>

# Creating an End-User Portal branding theme

1. Click Customization $>$ Branding. 

2. Click Add Branding. 

3. Make the entries and selections as described in the following table. 

4. Click Save . 

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>Name</td><td>Enter a unique name for the end-user portal branding theme configuration.</td></tr><tr><td>Site</td><td>Select End-User Portal.</td></tr><tr><td>Button Background Color</td><td>Select the button background color.</td></tr><tr><td>Button Color</td><td>Select the button color.</td></tr><tr><td>Sidebar Menu Background Color</td><td>Select the sidebar menu background color.</td></tr><tr><td>Sidebar Menu Active Background Color</td><td>Select the menu active background color.</td></tr><tr><td>Sidebar Menu Font Color</td><td>Select the sidebar menu font color.</td></tr><tr><td>Landing Logo</td><td>Copy and paste the link to your landing logo image file here.</td></tr><tr><td>Logo</td><td>Copy and paste the link to your logo image file here.</td></tr><tr><td>Tagline</td><td>Enter your tagline.</td></tr><tr><td>Subtagline</td><td>Enter your subtagline.</td></tr></table>

# Applying custom branding theme to SSO application

1. Click Applications $>$ SSO Applications. 

2. Under General Information, select a Custom Branding theme. 

# Applying custom branding theme to End-User Portal

1. Click Applications $>$ End-User Portals. 

2. Click Add User Portal. 

3. Under General, select a Custom Branding theme. 

# Deleting a branding scheme configuration

1. Click Customization >Branding. 

2. Locate the branding scheme configuration. 

3. Click the tool button, and select Delete. 

4. Click Yes. 

# Managing global settings

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/df685d73cf6da23b9935199dd859c2320d5df6eb035715a90ce89b6fe8b039b6.jpg)


This feature is accessible to global admin users only. 

The Settings>Global menu enables the global admin to make system-wide changes that affect all realms in their account. It has the following options: 

l Multi-Realm Mode on page 261 

l Share-Quota Mode on page 262 

l Account Disable/Delete Notification on page 262 

l Auto-Create Application on page 262 

l Username Case & Accent Sensitive on page 262 

# Multi-Realm Mode

FortiIdentity Cloud comes with a default realm. By enabling Multi-Realm Mode, the global admin can create custom realms and associate them with applications to better allocate and manage applications and end-users. 

By design, Multi-Realm Mode is enabled for new FIC customers. When Multi-Realm Mode is disabled, new applications are assigned to the default realm; when multi-realm mode is enabled, new applications registered in FIC are automatically assigned to a new realm. 

While there is no need for new customers to enable Multi-Realm Mode, existing customers must enable it to take advantage of its benefits. When Multi-Realm Mode is enabled, you can create custom realms and assign applications to them. You must assign an application to a custom realm to add users to and sync users from it. Otherwise, it will be assigned to the default realm where you cannot assign users to or sync users from it. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/8ff20f3cb8e315fa41c6e09271dd1ac3aae0efd9fe53d54ab0231a167edb898c.jpg)


Even if your applications support the "pre-generated applications" feature and Multi-Realm Mode is enabled, you cannot add users to or sync users from pre-generated applications until/unless the global admin has associated them with a realm. 

# Enabling Multi-Realm Mode

If Multi-Realm Mode is disabled in your FIC global settings, you can enable it by taking the following steps: 

1. Click Settings>Global . 

2. Click Multi-Realm Mode. 

3. Click Apply Changes. 

4. Read the message. 

5. Click Apply. 

# Disabling Multi-Realm Mode

While Multi-Realm Mode is enabled, click Multi-Realm Mode to disable it. For more information on realms, see Managing realms on page 117. 

# Share-Quota Mode

By default, Share-Quota Mode is enabled. In that case, the remaining user quotas will be shared among all realms. When Share-Quota Mode is disabled, the remaining user quotas will not be shared among realms. 

# Account Disable/Delete Notification

Once your license has expired, FortiIdentity Cloud will periodically send notifications to your account, alerting you that your account will be disabled or closed if the license is not renewed in time. 

By default, Account Disable/Delete Notification is enabled. You can click the button to disable it. 

# Auto-Create Application

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/71448b06a78ef5fd4a4d36bd3cde1a3ef0b759b560417b005bdb6b5534c12fd9.jpg)


This feature applies to FortiGate/FortiOS VDOMs only. 

Normally, the FortiGate administrator can add a VDOM to FIC as an application by enabling the first user on the VDOM for FIC (if the VDOM has not already been assigned to a realm).  So when FIC receives a VDOM list from FortiOS with a new VDOM with a user enabled for FIC service, it automatically adds that VDOM as an application.  This may inadvertently allow unintended applications to consume your FIC quotas or credits. To prevent this from happening, FIC has introduced the Auto-create application option to make the "add-authclient-on-creation-of-first-user" feature optional in its global settings. 

By default, Auto-Create Application is enabled. You can click the button to disable it. 

# Username Case & Accent Sensitive

By default, the Username Case & Accent Sensitive option is enabled in both FortiOS and FIC, but you can disable it in FGT and FIC, respectively. To use this feature, you must ensure that they are set in the same way in both 

FortiOS and FIC, whether they are "enabled" or "disabled". If they are different, the setting in the FortiOS overrides the one in FIC. 

When Username Case & Accent Sensitive is disabled, FIC ignores case and accent variations in usernames when processing login requests; when enabled, FIC checks the case and accent conformity in a username and approves the login request only when it matches exactly what is in the database. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/bba28342c9734c455ad6dc62dd7679072cb4b3235f525bd7d41734234f76441b.jpg)


This feature only applies to individually imported LDAP users with set username-casesensitivity enable/disable; it does not apply to wildcard LDAP users. 

# Managing realm settings

The Settings $>$ Realm page provides tools for managing the settings of a selected realm. 

l General settings on page 264 

l Authentication scheme on page 266 

l FTM MFA settings on page 269 

l Email MFA settings on page 271 

l SMS MFA settings on page 271 

l Managing password policy on page 272 

l Managing user verification on page 272 

# General settings

To configure the General settings of a realm: 

1. Click Settings $>$ Realm. 

2. Select the realm. 

3. Click General. 

4. Set or update the parameters as described in the following table. 

5. Click Apply Changes. 

<table><tr><td>Parameter</td><td>Default value</td></tr><tr><td>Max Login Attempts Before Lockout</td><td>Click above the horizontal line and specify the number of failed login attempts allowed before lockout. Valid values range from 1 to 25. The default is 7. 
Note: FIC does not allow locked users to authenticate. Instead, it displays the message "Locked, please try again in &lt;锁定 interval&gt; minutes."</td></tr><tr><td>Lockout Period</td><td>Click above the horizontal line and specify a lockout period, which ranges from 60 to 7,200 seconds. The default is 60 seconds.</td></tr><tr><td>Enable Bypass</td><td>Enable or disable bypass. 
• Enable—End-users can bypass MFA. If enabled, you must also set the Bypass Expiration Time, as described below. 
• Disable (default)—End-users cannot bypass MFA. 
Note: If Enable Bypass is disabled on the Settings page, the admin user can not enable bypass for FIC end-users on the Users page. See Managing users on page 103.</td></tr><tr><td>Bypass Expiration Time</td><td>(Available only when Enable Bypass is enabled.) Specify the length of time in seconds that bypass remains in effect. Valid values range from 5 minutes to 72 hours. The default is 1 hour (3,600 seconds).</td></tr><tr><td>Auto-alias by Email</td><td>Enable or disable the Auto-alias by Email feature.
Note: The feature is disabled by default. For more information, see Enabling Auto-alias by Email on page 266.</td></tr><tr><td>Allow Rooted Device</td><td>This option is enabled by default. When it is disabled, FIC will remove all the tokens it has issued for rooted devices when end users are trying to activate new tokens using the devices. This will render the devices unusable with FIC.
When you re-enalde the option, rooted devices can be used to activate new tokens.</td></tr><tr><td>Remember Known Device</td><td>Enable or disable remembering known devices.
• Enable — Fortildentity Cloud can remember known devices. When users log in, they have the option to select a Remember this Device checkbox. On subsequent logins from the same device, they can bypass the multi-factor authentication step.
• Disable — Fortildentity Cloud does not remember known devices.
Note: Once you enable this option, you must configure both the Forget Device After and the Auth Interval time frame.</td></tr><tr><td>Forget Device</td><td>Enable this if you want to configure Forget Device After.
If disabled, the known device will never be forgotten.</td></tr><tr><td>Forget Device After</td><td>Specify how long a device remains in the known devices list (1 hour to 90 days).</td></tr><tr><td>Auth Interval</td><td>Specify how frequently a user must log in to maintain their known device status (5 minutes to 3 days).
Note: The time frame set for Auth Interval should not exceed the time frame configured in Forget Device After.</td></tr><tr><td>Replay Protection</td><td>HIGH (forbid all replays) — The authentication follows the current mechanism and does not allow any OTP replay.
MEDIUM (ignore FTM push replay) — The authentication counts OTP replays for manual input only. All the requests from push authentications are not counted and are not restricted by OTP replay protection.
LOW (ignore FTM/FTK auth replay) — OTP replay protection is disabled.
Note: For email and SMS, OTP replay are always rejected no matter what the setting is.</td></tr><tr><td>Adaptive Auth Profile</td><td>Select an adaptive auth profile.</td></tr><tr><td>Enable Mobile Number Self-Enrollment</td><td>Enable this option to allow end users to enroll their mobile numbers on the End-User Portal.</td></tr><tr><td></td><td>This option is available only when the Auth Method is set to SMS and the user does not have a phone number set.</td></tr><tr><td>Invitation Link Expiration</td><td>Select a user-onboarding email invitation link expiration time.</td></tr></table>

# Enabling Auto-alias by Email

Many FIC end-users have different usernames in different applications and domains.  By the same token, the same FIC end-user may have different usernames in different applications.  For example, a user by the name of John Doe II may have the following usernames: 

l user1 in VPN 

l user_one in a web app 

l u1 as a system admin 

l user1@company.com on an email server 

FIC allows for different usernames to be attributed to the same user so that only one token needs to be assigned to that user. It does this by providing an Auto-alias by Email option, which, once turned on, enables FIC to automatically put different usernames in an alias if they use the email address. 

By default, Auto-alias by Email is disabled, you can enable it using the following procedures: 

1. On the main menu, click Settings>Realm to open the settings page of the current realm. 

2. Scroll down the page until you see the Auto-alias by Email option. 

3. Click the Auto-alias by Email button to enable it. 

It is important to note that aliased users must be in the same realm. Usernames with the same email address are still set as unique users if they are in different realms, even when Auto-alias by Email is enabled. 

# Authentication scheme

This section defines the FIC-supported authentication schemes and how Multi-Factor Authentication (MFA) methods apply to each scheme. These schemes determine how users authenticate and what additional verification steps may be required to access the system. 

In its 26.1 release, FortiIdentity Cloud introduces an Authentication tab in realm configuration (Settings > Realm). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/3372824f6df5562a71494a652cd36ae7a66b57d55c9fea05b336898c0b7ae5bd.jpg)


The Settings $>$ Realm $>$ Authentication page has the following three authentication schemes: 

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td colspan="2">MFA Provider</td></tr><tr><td>Default MFA Method</td><td>The Default MFA Method that will be assigned by default to all users added in the realm. By default, when a realm is created, FTM is assigned by default as the default MFA method. 
Select one of the following as the default MFA method that your FIC uses to authenticate end users: 
• FTM (default)—FIC sends a unique one-time passcode (OTP) to the FortiToken Mobile app on end-users' smart phones. 
Note: This option requires that your end users must have the FortiToken Mobile app installed on their smart phones. 
• SMS—FIC sends an OTP via text message to your end-users' smart phones. Upon receiving the OTP, the end-user must enter it on the log-in page to gain access to the application. 
Note: To use this option, FIC must have the end users' valid smart phone numbers in its database. 
• Email—FIC sends a unique OTP to the end users' email addresses on file. The users then have to manually copy and past the OTP to FIC to gain access to the application (i.e., FGT or FAC). 
• FTK—FIC requires end-users to provide the OTP generated by their FortiToken (hardware token) for MFA. 
Note: To use this option, the FIC admin must first add the serial numbers of the FortiTokens to FIC, and assign them to the end-users. Upon receiving an end-user's username and password, FIC prompts the user for an OTP from the FortiToken device. The user must press the FortiToken to get the OTP, and then manually enters it. See Using hardware tokens on page 216. Also, when FTK is set as the MFA method for a realm, you can let FIC automatically assign FTKs to selected users by clicking the Auto-assign FTK button on the Users page. See Managing users on page 103.</td></tr><tr><td rowspan="3">Allowed MFA Methods</td><td>In addition to the Default MFA Method, the admin can set other MFA methods that the user can use to complete the authentication process. This option is applicable only for SSO applications.</td></tr><tr><td>·This feature enables end users of SSO applications to authenticate using MFA methods other than the default setting, based on the configuration made by the administrator.
·If the Default MFA Method is set to SMS, setting Email to be an allowed MFA method here will let FIC automatically switch to email authentication and send OTP codes by email if the end users are unable to use SMS.</td></tr><tr><td>The drop-down menu shows all the MFA methods that you may allow your end users to use. By default, all the options except Email are preselected. If you are satisfied with the default settings, do nothing; otherwise, you can use the tools here to customize your allowed MFA methods.
·All — Select all allowed options at once.
·Passkey (preselected) — Select Passkey.
·FTK (preselected) — Select FTK.
·FTM (preselected) — Select FTM.
·SMS(preselected) — Select SMS.
·Email — Select Email. Refer to the note above.</td></tr><tr><td>IdP Proxy</td><td></td></tr><tr><td>Enable MFA</td><td>Turning this toggle switch OFF will by default turn off MFA for all IdP Proxy SSO applications in the realm. The setting can be overridden per SSO application in the realm by using the same Enable MFA option in the Authentication tab of the SSO application. By default, the feature is enabled when a new realm is created.</td></tr><tr><td>Local IdP</td><td>This section applies only to SSO applications that use FIC's Local IdP as the user source. It has the following options:</td></tr><tr><td>Passwordless</td><td>Enables users to sign in without entering a password. The Allowed MFA Methods in MFA Provider section will be applied for Passwordless authentication. This option:
·Eliminates password-related risks such as password reuse or phishing.
·Relies fully on secure MFA alternatives.</td></tr><tr><td>Password Only</td><td>Users authenticate solely using a password, with no additional MFA factors required. Authentication success is determined solely by correct password entry. This option is
·Simplest authentication method.</td></tr><tr><td></td><td>· Least secure as it relies on a single factor.
· Appropriate only for low-risk environments.</td></tr><tr><td>Password with Allowed MFA Methods</td><td>Users authenticate using their password and a MFA method defined in the Allowed MFA Methods configuration. This option:
· Provides strong security by requiring both a knowledge factor (password) and a possession/biometric factor.
· Is recommended for moderate to high-risk environments.</td></tr></table>

# FTM MFA settings

To configure the FTM settings of a realm: 

1. Click Settings>Realm. 

2. Select the realm. 

3. Click FTM. 

4. Set or update the parameters as described in the following table. 

5. Click Apply Changes. 

<table><tr><td>Parameter</td><td>Default value</td></tr><tr><td colspan="2">Settings</td></tr><tr><td>Enable Push</td><td>Click the button to enable or disable push notification.</td></tr><tr><td>Notification Method</td><td>From the drop-down menu, select either of the following:
• Email—Token activation/transfer codes are sent to users' email addresses.
• SMS—Token activation/transfer codes are sent by SMS to users' mobile phone numbers.
Note: When Notification Method is set to SMS, make sure that the users' mobile phone numbers in the system are valid. Otherwise, you will get an error when requesting a new token for users on the Users page. See Managing users on page 103.
Note: FIC deducts one credit from your credit balance for every 250 SMS messages it sends to deliver OTPs. You may experience some problem sending OTPs by SMS when your credit balance is low, and you will get an error message when trying to send an OTP if there is no credit remaining on your account. In both cases, we strongly recommend that you purchase more credits before attempting to use this feature.</td></tr><tr><td>App PIN Required</td><td>Click the button to enable or disable this feature.
• Disabled (default)—No app PIN is required.
• Enable—If enabled, you must select a PIN Length and PIN Required Mode, as described below.</td></tr><tr><td>PIN Length</td><td>Click the down arrow and, from the drop-down menu, select one of the following:
• 4
• 6 (default)
• 8
Note: PIN length refers to the number of digits contained in an app PIN.</td></tr><tr><td>PIN Required Type</td><td>Click the down arrow and, from the drop-down menu, select either of the following:
• Anytime—App PIN is required all the time.
• Unlock—if selected, end-users must have a PIN either on their device or FTM app to access FIC. If an end-user has a PIN on the device, FIC won't ask for a PIN when using FTM; if an end-user does not have a PIN on the device, FIC will ask for a PIN to use FTM.</td></tr><tr><td>OTP Algorithm</td><td>• TOTP (default). No action is needed.</td></tr><tr><td>OTP Time Step</td><td>Click the down arrow and, from the drop-down menu, select either of the following:
• 30 (default)
• 60
Note:OTP Time Step refers to the frequency in which FTM token codes are updated. For example, FIC will update FTM token codes once every 30 seconds when OTP Time Step is set to 30.</td></tr><tr><td>OTP Validation Window</td><td>The number of time steps the validation server takes to validate OTPs. Upon receiving an OTP from a client, the validation server computes the OTP using the shared secret key and its current timestamp (not the one used by the client) and compares the OTPs: if the OTPs are generated within the same time step, they match and the validation is successful.</td></tr><tr><td>OTP Display Length</td><td>Click the down arrow and, from the drop-down menu, select either of the following:
• 6 (default)
• 8
Note: OTP Display Length refers to the number of digits contained in a token activation/transfer code.</td></tr><tr><td>Activation Expiration Time</td><td>Click above the horizontal line and specify the length of time token activation codes remain valid. Valid values range from 1 to 336 hours. The default is 72 hours.
Note: An FTM Token code must be activated within the set Activation Expiration Time. Otherwise, it will expire and you must request a new token.</td></tr><tr><td>Notification Templates</td><td></td></tr><tr><td>Token Activation Email</td><td>An email template for FIC to send token activation notifications to your end-users.</td></tr><tr><td>Token Transfer Email</td><td>An email template for FIC to send token transfer notifications to your end-users.</td></tr><tr><td>Token Activation SMS</td><td>An SMS template for FIC to send token activation notifications to your end-users.</td></tr><tr><td>Token Transfer SMS</td><td>An SMS template for FIC to send token transfer notifications to your end-users.</td></tr></table>

# Email MFA settings

When an end-user is enabled for MFA, FIC sends a unique OTP to the end-user's email address on file. The enduser must manually copy and past the OTP to FIC to gain access to the auth client (e.g., FGT or FAC). 

To configure the Email MFA settings of a realm: 

1. Click Settings>Realm. 

2. Select the realm. 

3. Click Email MFA. 

4. Set or update the parameters as described in the following table. 

5. Click Apply Changes. 

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>Settings</td><td></td></tr><tr><td>OTP Expiration Time</td><td>Click the down arrow to select an OTP expiration time.
Note: An OTP is valid only within the specified OTP expiration time, and expires beyond that. The default is 5 minutes.</td></tr><tr><td>OTP Display Length</td><td>Click the down arrow to select an OTP display length, which is the number of digits displayed. The default is 6.</td></tr><tr><td>Templates</td><td></td></tr><tr><td>OTP Template</td><td>Click the down arrow to select an OTP email template.
Note: You can view the content of the selected template by clicking the view button on the right.</td></tr></table>

# SMS MFA settings

Once an end-user is enabled for MFA, FIC sends an OTP via text message to the end-users' smart phone. Upon receiving the OTP, the end-user must enter it on the log-in page to gain access to the application. 

To configure the SMS MFA settings of a realm: 

1. Click Settings>Realm. 

2. Select the realm. 

3. Click SMS MFA. 

4. Set or update the parameters as described in the following table. 

5. Click Apply Changes. 

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>Settings</td><td></td></tr><tr><td>OTP Expiration Time</td><td>Click the down arrow to select an OTP expiration time.
Note: An OTP is valid only within the specified OTP expiration time, and expires beyond that. The default is 5 minutes.</td></tr><tr><td>OTP Display Length</td><td>Click the down arrow to select an OTP display length, which is the number of digits displayed. The default is 6.</td></tr><tr><td>Templates</td><td></td></tr><tr><td>OTP Template</td><td>Click the down arrow to select an OTP SMS template.
Note: You can view the content of the selected template by clicking the view button on the right.</td></tr></table>

# Managing password policy

The Password Policy enables to manage your password policies. 

To set the Password Policy of a realm: 

1. Click Settings $>$ Realm. 

2. Select the realm. 

3. Click Password Policy. 

4. Set the password policy. 

5. Click Apply Changes. 

# Managing user verification

In its 26.1 release, FortiIdentity Cloud adds a new Passkey tab in realm settings (Settings >Realm). It enables administrators to select user verification rules with passkeys to suit their organizations compliance needs. 

# To configure user verification rules of a realm:

1. Click Settings $>$ Realm and select the realm you want to configure. 

2. Click the Passkey tab. 

# 3. Select one of the following options:

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>Preferred</td><td>This is the default assigned method when a realm is created. It uses user verification when available, but allows the process to continue if it isn’t supported.</td></tr><tr><td>Discouraged</td><td>Authentication may not require a PIN or biometric check. It verifies passkey possession only and is not recommended for high-risk or passwordless login scenarios.</td></tr><tr><td>Required</td><td>This is the strictest method and the most restrictive. User verification is mandatory. The process will fail if the user cannot complete the verification.</td></tr></table>

# 4. Click Apply Changes.

# Alarm routing

Alarm routing enables you to create receiver groups so that the same alarm can be send to al receivers at once. 

l Configuring receivers on page 274 

l Configuring receiver groups on page 274 

# Configuring receiver groups

1. Click Settings>Alarm Routing >Groups. 

2. Click Add Group. 

3. Specify the group name. 

4. Enter a group description. (Optional). 

5. Select the receivers. 

6. Click Save. 

7. Repeat the above steps to add more receiver groups. 

# Configuring receivers

1. Click Settings>Alarm Routing>Receivers. 

2. Click Add Receiver. 

3. Specify the receiver name. 

4. Enter a description. (Optional) 

5. Enter the receiver's email address. 

6. Click Save. 

7. Repeat the above steps to add more receivers. 

# Adaptive authentication

Multi-factor authentication provides more security than password-only login, but it comes at the cost of inconvenience for end-users.  The adaptive authentication feature uses the available information regarding a login attempt (for example, time of day, geo-location, and so on) to evaluate the circumstantial risk of a given login attempt.  The second authentication factor is required only when that risk is higher than a predetermined threshold.  Furthermore, you might choose to block an authentication attempt entirely if the circumstantial risk is deemed high enough. 

FortiIdentity Cloud (FIC) allows end-users to bypass OTP verification of MFA under certain “safer” conditions and denies such attempts under certain otherwise “riskier” conditions. Upon receiving a request to bypass the OTP verification for MFA authentication, the FIC server assesses the situation and decides whether to deny the attempt to bypass the pre-configured OTP verification of MFA based on the following conditions: 

l Trusted subnet/geo-location 

l Time of day/day of week 

Token bypass is allowed if the end-user meets one of the following conditions: 

l End-user IP address is from a trusted subnet 

l End-user IP address is from a trusted geo-location 

l Time is within the expected schedule 

Token bypass is denied if the end-user meets one of the following conditions: 

l End-user IP address is NOT from a trusted subnet 

l End-user IP address is NOT from a trusted geo-location 

l Time is outside of the expected schedule 

This section covers the following topics: 

l Viewing adaptive authentication policies on page 276 

l Creating an adaptive authentication policy on page 276 

l Editing an adaptive auth policy on page 280 

l Deleting an adaptive auth policy on page 280 

l Viewing adaptive auth profiles on page 280 

l Creating an adaptive authentication profile on page 281 

l Applying adaptive authentication profiles on page 281 

l Editing an adaptive auth profile on page 282 

l Deleting an adaptive authentication profile on page 282 

l Creating a Bypass MFA policy on page 278 

l Creating an impossible-to-travel policy on page 279 

# Viewing adaptive authentication policies

You can view your adaptive authentication policies by navigating to Settings $>$ Adaptive Auth $>$ Policies. The Policies tab displays all the adaptive auth policies in your account. 

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>NAME</td><td>The name of the policy.</td></tr><tr><td>ACTION</td><td>The action specified in the policy, which can be one of the following: 
• Multi-factor Authentication (default) 
• Block 
• Bypass 
Note: The FIC server takes the specified action when an authentication request matches the policy.</td></tr><tr><td>PROFILE REFERENCES</td><td>The adaptive authentication profile that uses the policy.</td></tr><tr><td>LAST UPDATE</td><td>The date and time of the most recent update of the policy.</td></tr></table>

# Creating an adaptive authentication policy

1. Go to Settings $>$ Adaptive Auth $>$ Policies and click Add Policy. 

2. Configure the following fields: 

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td colspan="2">General</td></tr><tr><td>Name</td><td>Enter a unique name for the policy.</td></tr><tr><td>Action</td><td>Select one of the following: 
• Enforce MFA — By default, the FIC server will require login attempts from the specified source to use MFA. 
• Block — The FIC server will block login attempts from the specified source. 
• Bypass MFA — The FIC server will let the login attempts from the specified source or device bypass the MFA requirement. 
Note: The FIC server takes the specified action when an authentication request matches the policy settings.</td></tr><tr><td>Filters</td><td>Select the filter 
• Subnet Filter — See Subnet Filter below. 
• Location Filter — See Location Filter below. 
• Device Filter — See Device Filter below.</td></tr><tr><td></td><td>• No Source Filter — Select this option if you do not want to use any filter.</td></tr><tr><td>Schedule</td><td>Check the checkbox to enable scheduling. See Schedule below for details.</td></tr><tr><td>Subnet Filter</td><td>Create a filter for specified IP addresses or subnets.
This option is available only when Subnet Filter is selected in the Filters field.</td></tr><tr><td>Subnets</td><td>Specify the subnet in one of the following formats:
• IP address, e.g., 10.10.1.1
• IP range, e.g., 10.10.0.0 - 10.10.10.2
• CIDR notation, e.g., 10.10.1.0/24</td></tr><tr><td>No IP</td><td>This option is for devices that do not support subnet filtering. If enabled, the policy will be applied to auth requests that do not have IP information.</td></tr><tr><td>Last MFA</td><td>This option is available only when Action is set to Bypass MFA.
Enable to let end-users using a trusted IP or subnet bypass MFA within a specified time period.</td></tr><tr><td>MFA Interval</td><td>If the user logs in from the same subnet within the specified time interval, they can bypass the login process. Once the time interval elapses, the log in status expires.
The valid values range from 1 to 72 hours.</td></tr><tr><td>Location Filter</td><td>Create a filter for specified countries or regions.
This option is available only when Location Filter is selected in the Filters field.</td></tr><tr><td>Countries</td><td>Select the countries or regions of interest.</td></tr><tr><td>Unknown Country or Region</td><td>If the location is unknown, select this option.</td></tr><tr><td>Impossible Travel</td><td>Enable to block suspicious login attempts when Fortildentity Cloud detects an unusual login request from an unreasonable geographical location.
See Creating an impossible-to-travel policy on page 279.</td></tr><tr><td>Device Filter</td><td>Create a filter for specific devices.
This option is available only when Device Filter is selected in the Filters field.</td></tr><tr><td></td><td>Adaptive authentication is supported for devices running on the following FOS versions:
• FOS version v7.6.4build3510 (tested on US FIC)
• FOS v7.4.8 build2795 (Mature) (Tested on EU FIC)</td></tr><tr><td>Auth Interval</td><td>Specify how long the Auth Interval for bypassing MFA from a specific device remains in effect. As long as the user is active within that time interval, they can maintain their log in status and bypass authentication.</td></tr><tr><td></td><td>Configure an interval between 5 minutes to 3 days. The Auth Interval value must be less than the realm's Forget Device value (in hours).</td></tr><tr><td>Schedule</td><td>Set a schedule for the policy to take effect.
This option is available only when Schedule is selected.</td></tr><tr><td>All Days</td><td>Select if the schedule applies to all the days of the week.</td></tr><tr><td>Days</td><td>Select individual days of the week.</td></tr><tr><td>Timezone</td><td>Select the timezone, which is the timezone of the web browser by default. When an authentication request comes in, the FIC server uses the time of this timezone to match the request.</td></tr><tr><td>All day (default)</td><td>Configure a time range for the policy.
Select All day if you want the policy to apply all day, otherwise, select a specific Start Time and End Time.
Note: If the start time is less than or equal to the end time, then the time range would be start time - end time; otherwise, the time range would be 0:00 - end time, start time - 23:59.</td></tr></table>

3. When you are finished, click Apply. 

# Creating a Bypass MFA policy

FortiIdentity Cloud admins can configure adaptive authentication policies to let end-users using a trusted IP, subnet, or known device bypass MFA within a specified time period. This allows end-users using the trusted IP resource or device to authenticate more easily in their daily work. 

# To create a Bypass MFA policy for a specific subnet or IP:

1. Go to Settings $>$ Adaptive Auth $>$ Policies. 

2. Click Add Policy. 

3. Enter a name for the policy. 

4. For Action, select Bypass MFA. 

5. For Filters, select Subnet Filter. 

6. For Subnets, specify the IP or subnet. (Note: The IP and subnet must be supported by FortiProducts). 

7. Enable Last MFA and specify a reasonable MFA Interval. 

Note: The valid values range from 1 to 72 hours. If the user logs in from the same subnet within the specified time interval, they can bypass the login process. Once the time interval elapses, the log in status expires. 

8. For Schedule, select a schedule set. 

9. Click Apply. 

10. Add the new policy to a profile. 

11. Add the new profile to an application (i.e., FortiProducts, SSO apps, and web apps) and any realms whose users are going to use the specified trusted IPs or subnets. 

# To create a Bypass MFA policy for a known device:

1. Go to Settings $>$ Adaptive Auth $>$ Policies. 

2. Click Add Policy. 

3. Enter a name for the policy. 

4. For Action, select Bypass MFA. 

5. For Filters, select Device Filter. 

6. In Auth Interval, set an interval between 5 minutes to 3 days to specify how long bypassing MFA from a specific device remains in effect. Their log in status can be maintained as long as the user remains active from the same device. 

Note:The Auth Interval value must be less than the realm's Forget Device value (in hours). 

7. Click Apply. 

8. Add the policy to a profile. 

9. Add the new profile to any SSO applications whose users you want to bypass authentication. 

# Creating an impossible-to-travel policy

The Impossible Travel feature helps to improve the security level and blocks suspicious login attempts when FortiIdentity Cloud detects an unusual login request far away from a reasonable geographical location. For example, if after a user logs in from New york and there is another login attempt from San Francisco by the same user in a period of time that is impossible to travel from New York to San Francisco, it can be blocked. FIC is able to identify suspicious sign-in attempts based on distance and time elapsed between two subsequent user signin attempts. Bear in mind that the user IP must be supported by FortiProducts. 

# To enable the Impossible Travel feature in an adaptive authentication policy:

1. Click Adaptive Auth $>$ Policies. 

2. Select Add Policy. 

3. Specify the policy name. 

4. For Action, select Block. 

5. For Filters, select Location Filter. 

6. Select the Impossible Travel button to enable it. 

7. For Schedule, select a desired schedule set. 

8. Click Apply. 

9. Add the new policy into a profile, and be sure to select the Default action as Multi-factor Authentication. This will ensure that when the impossible travel policy is not met, the user will be prompted for multi-factor authentication and can proceed to log in. If the impossible travel condition is met, the user will be blocked based on the policy. 

10. Add the new profile into any application (including FortiProducts and web apps) and any realm whose users are going to log in from the specified locations. 

# Editing an adaptive auth policy

1. On the Adaptive Auth $>$ Policies. 

2. Identify the policy. 

3. Click the tool icon and select Edit. 

4. Make the desired changes. 

5. Click Apply. 

# Deleting an adaptive auth policy

1. Click Adaptive Auth $>$ Policies. 

2. Identify the policy. 

3. Click the tool icon, and select Delete. 

4. Click Yes. 

# Viewing adaptive auth profiles

You can view your adaptive authentication profiles by navigating to Settings $>$ Adaptive Auth $>$ Profiles. The Profiles tab displays all the adaptive auth policy profiles in your account. 

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>NAME</td><td>The name of the adaptive auth profile.</td></tr><tr><td>ACTION</td><td>The action specified in the policy, which can be one of the following: 
• Multi-factor Authentication (default) 
• Block 
• Bypass 
Note: The FIC server takes the specified action when an authentication request matches the profile.</td></tr><tr><td>REALM REFERENCE</td><td>The number of realm that are using the profile.</td></tr><tr><td>APPLICATION REFERENCES</td><td>The number of applications that are using this profile.</td></tr></table>

# Creating an adaptive authentication profile

To create an adaptive authentication profile: 

1. Click Adaptive Auth $>$ Profiles. 

2. Click Add Profile . 

3. Make the entries and/or selections as described in the following table. 

4. Click Apply. 

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>Name</td><td>Specify a unique profile name.</td></tr><tr><td>Default Action</td><td>Select a default action, which can be one of the following:Multi-factor Authentication (default)BlockBypass (Note: If an authentication did not fall into any policies, FIC will take this action on the authentication request.)</td></tr><tr><td>Policy Sequence</td><td>Select the priority of the policies to be selected below.Note: The two policy fields below could be empty (no selection). If no policy is selected, the FIC server takes the default action specified above. When two policies are selected, Policy 1 takes priority over Policy 2.</td></tr><tr><td>Policy 1</td><td>Select a policy as Policy 1. (Optional)</td></tr><tr><td>Policy 2</td><td>Select a policy as Policy 2. (Optional)</td></tr></table>

# Applying adaptive authentication profiles

Adaptive authentication profiles can be applied to applications and/or realms. A profile applied to applications has higher priority than a profile applied to realms. For example, an authentication from application C under Realm R. Client C has Profile A and Realm R has Profile B. In this case, Profile A is the one that is in effect. 

To apply an adaptive auth profile to Web application: 

1. Click Applications $>$ Web. 

2. Identify the Web app, 

3. Click the tool icon, and select Edit. 

4. Select the Adaptive Auth Profile. 

5. Click Save. 

To apply an adaptive auth profile to a realm: 

1. Click Settings $>$ Realm. 

2. Select the realm. 

3. Click General. 

4. Select the Adaptive Auth Profile. 

5. Click Apply Changes. 

# Editing an adaptive auth profile

1. Click Adaptive Auth $>$ Profiles. 

2. Locate the profile. 

3. Click the tool icon, and click Edit. 

4. Make the desired changes. 

5. Click Apply. 

# Deleting an adaptive authentication profile

To delete an adaptive authentication profile: 

1. Click Adaptive Auth $>$ Profiles. 

2. Identify the profile. 

3. Click the tool icon, and select Delete. 

4. Click Yes. 

# Managing certificates

The Certificates page enables you to upload Identity Provider (IdP) Signing Certificates. The certificates are used by the IdP Proxy to sign SAML assertions, ensuring that data exchanged between the IdP and Service Provider (SP) is secure and authentic. 

To upload a certificte: 

1. Click Settings $>$ Certificates. 

2. Click Add Certificate. 

3. Specify the certificate name. 

4. Upload the Certificate. 

5. Upload the Private Key. 

6. Click Save. 

# FortiOS CLI commands for FortiIdentity Cloud

This section discusses the FortiOS CLI commands that FIC supports. 

l Global system configuration on page 284 

l Accessing FIC management commands on page 285 

l Configuring admin users on page 285 

l Configuring local users on page 286 

l Configuring local LDAP users for FIC service on page 287 

l Configuring wildcard LDAP users for FIC service on page 287 

l Configuring local RADIUS users for FIC service on page 288 

l Diagnosing FortiIdentity Cloud on page 289 

l Showing user ldap on page 290 

# Global system configuration

FortiOS comes with a "config system global" command which enables the FortiGate admin to enable or disable FIC service on FortiGate. If FIC is disabled, all APIs to FIC will be disabled, except the "show" command under "execute fortitoken-cloud?". This provides a way to control the communication between the whole FortiGate device so that individual applications (VDOMs) will not be able to set up their connections or communicate with the remote FIC server. 

By default, FIC is enabled in FortiOS. If it is disabled, you will not have the option of FIC service as an MFA method when configuring a user. 

```txt
config system global  
set alias "FG101ETK00000000"  
set hostname "FG101ETK00000000"  
set fortitoken-cloud enable  
set switch-controller enable  
settimezone 04  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/72d7e86732d579d45e32583eb59a8451181ffee9dd20a77e342ab1dbb9215aab.jpg)


This global configuration does not invoke any FortiGate-FortiIdentity Cloud API. 

# Accessing FIC management commands

This global command enables you to access the following command options to manage FIC service on your FortiGate. 

```txt
FG101ETK00000000 # execute fortitoken-cloud ?   
new Send new activation code for a user. show Show service status of this FortiGate. sync Synchronize users to FortiIdentity Cloud. trial Activate free trial. update Update VDOM list to FortiToken Cloud.   
FG101ETK0000000 # execute fortitoken-cloud new ? <user name> User name for new token.   
FG101ETK0000000 # execute fortitoken-cloud sync ? <user type> {Enter <return> | all | local | remote} FG101ETK0000000 # execute fortitoken-cloud trial ? <Enter>   
FG101ETK0000000 # execute fortitoken-cloud update <Enter> 
```

The # execute fortitoken-cloud show command yields the FIC service status of the FortiGate, which can be one of the following: 

l Licensed—The FortiGate has a valid FIC service license. 

l Service ready—The FortiGate is ready for FIC service. 

l Service balance—The remaining FIC account balance in terms of credits, for example, 11474.40 credits. 

The execute fortitoken-cloud update command sends an updated list of VDOM names to FortiIdentity Cloud so that they can be assigned to realms on the FortiIdentity Cloud portal. 

# Configuring admin users

Use the following commands to add an admin user account. 

```txt
config system admin  
edit "admin1"  
set accprofile "super_admin"  
set vdom "root"  
set two-factor fortitoken-cloud  
set email-to "admin1@fortinet.com"  
set sms-phone "+"14150123456"  
set password ENC SH2w9IyuuKUMy+,xmpxksgsJ9CfAMIjG8Z0Vu8yGDk= 
```

```txt
next end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>config system admin</td><td>Starts the configuration of a system admin user.</td></tr><tr><td>edit &lt;username&gt;</td><td>Specify the admin username.</td></tr><tr><td>set accprofile</td><td>Specify the admin account profile name. For example, super_admin.</td></tr><tr><td>set vdom</td><td>Specify the VDOM name. For example, root.</td></tr><tr><td>set two-factor</td><td>Select an MFA method: 
• disable—No MFA.
• fortitoken—FortiToken (FTK) or FortiToken Mobile (FTM).
• email—Email.
• sms—Simple message service. This option requires an SMS server and SMS phones.
• fortitoken-cloud—Fortildentity Cloud. Note: Fortildentity Cloud is the default MFA method.</td></tr><tr><td>set email-to</td><td>Specify the email address to which FIC sends MFA activation codes.</td></tr><tr><td>set sms-phone</td><td>Specify the mobile phone number for receiving SMS messages.</td></tr><tr><td>set password</td><td>A system-generated password.</td></tr></table>

# Configuring local users

Use the following commands to add a local user. 

```txt
config user local
edit "user1"
set type password
set two-factor fortitoken-cloud
set email-to "user1@fortinet.com"
set sms-phone "+14080123456"
set passwd-time 2019-06-14 16:38:12
set passwd ENC EKhtmlTBU1hmHUokESNTkNjxV8mBQ+AgyRPlInw==
next
end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>config user local</td><td>Starts the configuration of a local user.</td></tr><tr><td>edit &lt;username&gt;</td><td>Create the username.</td></tr><tr><td>set type password</td><td>Set type to password (authentication).</td></tr><tr><td>set two-factor</td><td>Select the MFA method:</td></tr><tr><td></td><td>· disable-No MFA.
· fortitoken-FortiToken (FTK) or FortiToken Mobile (FTM).
· email-Email.
· sms-Simple message service. Note: This option requires an SMS server and SMS phones.
· fortitoken-cloud-Fortildentity Cloud. Note: FIC is the default MFA method.</td></tr><tr><td>set email-to &lt;email address&gt;</td><td>Specify the email address to which the authentication code is sent.</td></tr><tr><td>set sms-phone</td><td>Set the mobile phone number for receiving SMS messages.</td></tr><tr><td>set passwd-time</td><td>Set the time the password is created.</td></tr><tr><td>set passwd</td><td>Set the password.</td></tr></table>

# Configuring local LDAP users for FIC service

Your can use the following commands to configure FortiGate local LDAP users to use FortiIdentity Cloud for MFA. In this case, verification of the LDAP user passwords verification is done through the LDAP server EngLDAP, but the other settings are the same as those of a regular local user. 

```txt
config user local
edit "ldap-user1"
set type ldap
set two-factor fortitoken-cloud
set email-to "ldap-user1@fortinet.com"
set sms-phone "+14080123456"
set ldap-server "EngLDAP"
setpasswd ENC EKhm1TBU1hmHUokESNTkNjxV8mBQ+AgyRPlInw==
next
end 
```

# Configuring wildcard LDAP users for FIC service

Your can use the following commands to configure FortiGate wildcard LDAP users to use FortiIdentity Cloud for MFA. 

```txt
config user ldap edit "EngLDAP" set server "xx.xxx.xx.xx" set cnid "uid" set dn "dc=srv,dc=world" set type regular set two-factor fortitoken-cloud set username "cn=Manager,dc=srv,dc=world" set password ENC LWdyb+/k6e4TtSk070tODaCZAcbgEGKohA== 
```

next end 

Wildcard LDAP users are those of a remote LDAP server user group, whose user configuration is unknown to FortiGate. Each end-user should have the following attributes configured on the LDAP server: 

l mail: user_email_address (e.g., mail: user1@abc.com) 

l mobile: user_phone_number (e.g., mobile: +14080123456) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/790e84a1d339ad1834e1d34c1b4e29d04f81aa9b458c752ec793d799c0cb9b99.jpg)


l In FortiOS, the "mail" attribute is mandatory and required of each user, while the "mobile" attribute is optional. 

l FIC requires that the phone number be in the format of " +(country_code) (areacode_number)". 

During user configuration, the FortiGate-FIC user APIs are called for add-user, delete-user, modify-user with the following information in each API: 

l Username 

l VDOM name 

l FortiGate serial number (SN) 

l HA cluster membership information (if it's part of an HA configuration) 

If an API requires the user ID, e.g., the delete-user API, FortiOS must use the GET API to retrieve the user ID from FIC. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/ef65391b05f818f1c7366653183cc0d8a4b958c2aceddbca32e9cea6778085ec.jpg)


l Wildcard LDAP users are automatically synced from the remote AD/LDAP to FIC by FOS when FOS is configured to use FIC for remote wild card users on the remote AD/LDAP server. The frequency of this auto-sync for wildcard AD/LDAP users is once every 24 hours. 

l sAMAccountName as cnid is not supported before FOS 6.4.6. 

# Configuring local RADIUS users for FIC service

Your can use the following commands to configure FortiGate local RADIUS users to use FortiIdentity Cloud for MFA. In this case, verification of the RADIUS user passwords verification is done through the RADIUS server EngRadius, but the other settings are the same as those of a regular local user. 

```txt
config user local  
edit "radius-user1"  
set type radius  
set type password  
set two-factor fortitoken-cloud  
set email-to "radius_user1@anycompany.com"  
set sms-phone "+14081234567"  
set radius-server "EngRadius"  
set passwd-time 2020-02-18 16:00:59  
set passwd ENC M27kJaZ3I3VeHjQun8yqSHWvA 
```

```txt
next end 
```

# Diagnosing FortiIdentity Cloud

Use the following commands to diagnose and troubleshoot FIC issues. 

```txt
debug Enable/disable debug output.   
server IP address port number and https.   
show Display diagnostics information.   
delete Command to delete a user.   
clear Clear server connection settings for diagnostics.   
migrate-ftm Perform FTM license migration.   
set-http Set HTTP status return code for diagnostics only.   
sync Synchronize user information with FortiToken Cloud. 
```

# Examples

```txt
FG100D3G0000000 (global) # diag fortitoken-cloud debug {enable | disable} 
```

```txt
FG100D3G00000000 (global) # diag fortitoken-cloud server 
```

```txt
FG100D3G00000000 (global) # diag fortitoken-cloud show {server | realm | users | user <username> <VDOM>} 
```

```html
FG100D3G00000000 (global) # diag fortitoken-cloud delete <username> 
```

```txt
FG100D3G00000000 (global) # diag fortitoken-cloud set-http <number> 
```

```html
FG100D3G00000000 (global) # diag fortitoken-cloud clear <Enter> 
```

```txt
FG100D3G00000000 (global) # diag fortitoken-cloud sync { <Enter> | all | local | remote } 
```

The diag fortitoken-cloud sync command requires you to specify the type of user to sync to FortiIdentity Cloud: 

```txt
diagnose fortitoken-cloud sync ? <user type> {Enter <return> | all | local | remote} 
```

```txt
FGVM01TM0000000 (global) # diagnose fortitoken-cloud migrate-ftm <string> Enter command: show, start, abort, add-users, delete-users, ftm2ftc. FGVM01TM0000000 (global) # diagnose fortitoken-cloud migrate-ftm show <string> FTM license number.   
FGVM01TM0000000 (global) # diagnose fortitoken-cloud migrate-ftm start <string> FTM license number. 
```

```txt
FGVM01TM00000000 (global) # diagnose fortitoken-cloud migrate-ftm abort  
<string> FTM license number.  
FGVM01TM00000000 (global) # diagnose fortitoken-cloud migrate-ftm add-users  
<string> FTM license number.  
FGVM01TM00000000 (global) # diagnose fortitoken-cloud migrate-ftm delete-users  
<string> FTM license number.  
FGVM01TM00000000 (global) # diagnose fortitoken-cloud migrate-ftm ftm2ftc  
<string> FTM license number. 
```

The above diagnose CLI command shows FTM license migration status, start migration process, abort migration process, add-users into FIC and delete-users from FIC, and force to covert two-factor authentication from FortiToken to FortiIdentity Cloud during the migration. 

# Showing user ldap

Starting from FortiOS 7.2.1, the group-filter setting has been replaced with two-factor-filter, as shown in the following example command: 

```txt
FGVMULTM24003711(root) # show user ldap   
config user ldap edit "ad-136" set server "10.160.13.6" set cnid "sAMAccountName" set dn "DC=cloudsolutionsqa,DC=com" set type regular set two-factor fortitoken-cloud set two-factor-filter "&(objectClass=user)(memberOf=Cn=FIC- ops,ou=QA,dc=cloudsolutionsqa,dc=com))" set username "ldapadmin" set password ENC 
```

```txt
next end 
```

In this configuration, only users from group FIC-ops will be synched to FortiIdentity Cloud when running the execute fortitoken-cloud sync command. If the sync command is not run, only users from the configured group will be synched to FIC after the first login. 

# Licenses

The Licenses page shows all licenses in your account. The following table highlights the information on the Licenses page. 

<table><tr><td>Column</td><td>Description</td></tr><tr><td>CONTRACT NUMBER</td><td>The contract number of the license.</td></tr><tr><td>SERIAL NUMBER</td><td>The serial number of the license.</td></tr><tr><td>CATEGORY</td><td>The license category.</td></tr><tr><td>USERS</td><td>The maximum number of end-users that the license can support.</td></tr><tr><td>SMS BALANCE / TOTAL</td><td>The remaining SMS credits / total SMS credits of the license.</td></tr><tr><td>STATUS</td><td>The status of the license.</td></tr><tr><td>START DATE</td><td>The date on which the license is registered for use.</td></tr><tr><td>END DATE</td><td>The date on which the license expires.</td></tr></table>

# Licenses

The Licenses page shows all licenses in your account. The following table highlights the information on the Licenses page. 

<table><tr><td>Column</td><td>Description</td></tr><tr><td>CONTRACT NUMBER</td><td>The contract number of the license.</td></tr><tr><td>SERIAL NUMBER</td><td>The serial number of the license.</td></tr><tr><td>CATEGORY</td><td>The license category.</td></tr><tr><td>USERS</td><td>The maximum number of end-users that the license can support.</td></tr><tr><td>SMS BALANCE / TOTAL</td><td>The remaining SMS credits / total SMS credits of the license.</td></tr><tr><td>STATUS</td><td>The status of the license.</td></tr><tr><td>START DATE</td><td>The date on which the license is registered for use.</td></tr><tr><td>END DATE</td><td>The date on which the license expires.</td></tr></table>

# Purchasing licenses with FortiPoints

You can purchase FIC IDCLD licenses with FortiPoints directly from the FIC GUI. FIC licenses purchased with FortiPoints include Premium Web Support FortiIdentity Cloud Subscription, Premium Comprehensive Support FortiIdentity Cloud Subscription, and FortiIdentity Cloud Subscription, just like any FIC time-based licenses purchased through FortiCare. 

For more information about FortiPoints, see Using FortiPoints. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/57c8de57b5966b4c9b77b5c033b2bdc96b989d397003622a70b6e6c07ea947d2.jpg)


l Only the global administrator can make purchases with FortiPoints. For more information, see Admin accounts and realms on page 43. 

l Purchasing of SMS credits with FortiPoints is not supported. 

The Licenses page opens when you click the Licenses menu. The upper-right corner of the page shows your available FortiPoint balance. 

# To purchase an FIC license with FortiPoints:

1. From the main menu, click Licenses. 

2. Click Purchase. 

3. Make the required entries and/or selections as described in the following table. 

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>Serial Number</td><td>Your FIC serial number from your FortiCare account.</td></tr><tr><td></td><td>If you have more than one FIC serial number, be sure to select the serial number to which you want to assign the user quota to be purchased.</td></tr><tr><td>Start Date</td><td>Start date of the license.</td></tr><tr><td>Expiration Date</td><td>Expiration date of the license.</td></tr><tr><td></td><td>The expiration date of the new license cannot be earlier than the expiration date of your current license. FIC supports license purchases that include a time gap. For example, if your current license ends on December 31, 2025, you can still choose a start date of January 1, 2027.
Keep in mind that FIC applies back billing for purchases with a gap. If the selected start date is later than the expiration date of the current license, FIC will move the start date backward—up to a maximum of 6 months, or until it reaches the expiration date of the current license, whichever comes first.</td></tr><tr><td>License Type</td><td>Users</td></tr><tr><td rowspan="2">Quantity After Purchase</td><td>Choose the number of user quotas you'd like to purchase. The quantity will be the total number of IDCLD license users under the license. It does not include users of other licenses, such as TKCLD licenses. FIC will pre-fill the number of IDCLD license users currently in your account (excluding TKCLD license users).</td></tr><tr><td>The minimum number of user quotas for an FC account using the FIC service must be 25 or more.</td></tr><tr><td>Description</td><td>Enter a brief description.</td></tr><tr><td>End User Type</td><td>Select the end-user type.</td></tr></table>

4. Click Review Order. 

5. After reviewing the order, click Submit Order. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/a72978bb8aa64d3c9c74dee9c03a617ff6ea22ad793d5f6c67d60674dbff09dc.jpg)


e newly submitted order will show up on the Licenses page in Pending state. It will change to Complete ate when FC has completed processing the order. You may want to try again if the state changed to iled or contact cs@fortinet.com if the issue persists. 

# Impact of newly purchased licenses on current licenses

The following discusses the possible scenarios when new licenses are added to you account, depending on the type of license that you currently have. 

<table><tr><td>Current license type</td><td>What to do...</td></tr><tr><td>30-day trial or free three-user license</td><td>You must purchase a license that can support at least 25 users for 30 days or more.
After the purchase, your 30-day trial or free three-user license will expire automatically.</td></tr><tr><td>New IDCLD license</td><td>You can purchase additional IDCLD licenses using FortiPoints. On the Purchase page, the current number of users associated with your existing IDCLD license will be pre-filled.
For example, if your current license includes 100 users, the Quantity After Purchase field will automatically show 100. If you want to add 50 more users, you will need to update the value to 150.</td></tr><tr><td>IDCLD license and legacy TKCLD license</td><td>Unlike IDCLD licenses, TKCLD license are not included when calculating the user count during purchase. It is treated as a separate license type.</td></tr><tr><td></td><td>For example, if you currently have 100 users under a IDCLD license and 100 users under a TKCLD license and want to purchase a new license for 50 users with FortiPoints, you must enter 150 in the Quantity After Purchase field, instead of 250.</td></tr></table>

# Product documentation

The following are the FortiIdentity Cloud product documentation resources: 

l Release Notes 

l Admin Guide 

l REST API 

l FAQs 

l End-User Portal Guide 

l FortiAuthProxy Admin Guide 

l SSL VPN Configuration Guide 

l Local IdP in FortiIdentity Cloud 

l Migrating FTM tokens to FortiIdentity Cloud 

l Configure FortiGate & FortiIdentity Cloud with Terraform 

l SMS Rate Card 

l Purchasing Guide 

l Service Descriptions 

l Technical Support 

# Release history

This section highlights the major feature changes or updates in each of the releases of FortiIdentity Cloud since its GA release. For a complete list of product features, see Main features on page 35. 

# 26.1

Release date: January 15, 2026 

Patch release only. No new feature has been implemented in this release. 

# 25.4

Release date: December 7, 2025 

l Changing terms of FTM migration license to 90 days 

l Providing an option to give FIC Admin control over user verification settings for passkeys 

l Support for adding LDAP user source over ZTNA 

l OIDC authentication parameter handling 

l User-onboarding enhancement 

l Allowing FIC licenses to be purchased with FortiPoints from FIC Portal 

l Passwordless authentication support for local users 

l Monitoring IdP sessions 

l Bypassing MFA for known device 

l Options for enforcing secret rotation for SCIM/web/management applications 

l Local IdP support for Microsoft Entra Mandate 

l Per-SSO application settings 

l Built-in Google login user source 

l Decoupling FIC from FAC cloud 

# 25.3.c

Release date: August 22, 2025 

Patch release only. No new feature has been implemented in this release. 

# 25.3.b

Release date: August 4, 2025 

Product name change from "FortiToken Cloud" to "FortiIdentity Cloud". 

# 25.3.a

Release date: July 9, 2025 

Patch release only. No new feature has been implemented in this release. 

# 25.2.b

Release date: June 20, 2025 

Patch release only. No new feature has been implemented in this release. 

# 25.2.a

Release date: June 9, 2025 

l Revamp of FortiIdentity Cloud GUI 

l New terms for the free trial license 

l Allow Rooted Device in realm settings. 

l Support for OIDC OpenID Provider (OP) 

# 25.1.a

Release date: January 16, 2025 

l End-user Portals 

l Integration with Microsoft Entra ID 

l Allow additional MFA methods 

l Integration with FortiClient to provide MFA service for FortiSASE VPN users 

# 24.3.a

Release date: July 30, 2024 

l Simplification of FortiGate SP configuration 

l Default user source for IdP Proxy 

l Addition of location and IP address to Management logs 

l Limited access to Web application APIs and IdP-related APIs for trial customers 

l FIC Introduction page for potential customers 

# 24.2.a

Release date: May 3, 2024 

l IdP Proxy 

l Passkeys 

l SCIM 

l Batch-add users 

l User groups 

l FTM token migrations from FAC to FIC 

# 23.4.b

Release date: December 21, 2023 

l GUI revamping 

# 23.4.a

Release date: November 16, 2023 

l SMS rate update 

l Support for pagination 

l SMS restriction alert 

# 23.3.b

Release date: August 11, 2023 

FortiIdentity Cloud 23.3.b is a patch release only; no new feature or enhancement has been implemented in this release. 

# 23.3.a

Release date: July 28, 2023 

l Data migration enhancement—The Devices (HA) page has been updated to provide better user experience in managing transfer of device ownership. See Transferring devices on FIC on page 210. 

l Last Login—The Last Login column of the Users page now shows the timestamp of the user's most recent successful MFA login. See Managing users on page 103. 

l Welcome email—FIC now sends welcome email messages to customers when they start their free trial license or activate their paid license. See Purchasing Guide. 

l Replay protection—FIC now offers three levels of replay protection in realm setting configuration. See General settings on page 264. 

# 23.1.a

Release date: March 16, 2023 

l Delete users from FIC portal —FortiIdentity Cloud now allows you to delete users on the portal. (Note: Changes made on the portal will not automatically sync up with the applications.) 

l Process future licenses and update service notification—FortiIdentity Cloud will send email alerts to customers who don’t have enough user quota or whose licenses are to expire in the next 30 days. FortiIdentity Cloud supports and considers the purchased future co-term licenses when counting the expiration date. 

l OU login—OU login enables OU admins to manage resources of different customer IDs that join the same organization/OU. 

l Self-service device transfer with data—You can now transfer devices along with related data from one customer to another on the portal with the Validate Device Ownership button on the application $>$ Devices (HA) page. 

l Management client —FIC has introduced the new concept of management client as a special type of web app client. The management client is a solution for remote API access & management to selected or all customer’s resources such as realms, applications, users, and tokens, etc. 

l Customized alarm based on a specific resource usage—This feature enables you to configure alarm events to notify specified recipients when consumption of resources like user quota or SMS credits has reached the specified threshold. Alarms can be applied to your entire account or specific realms in your 

account. 

# 22.4.a

Release date: November 28, 2022 

FortiIdentity Cloud 22.4.a offers the following new feature: 

l Temporary tokens for activated users 

l Restricted access for disabled customers 

l FortiIdentity Cloud services status on the monitoring page 

l More information of realm/user quota usage on the Realms page 

l A new button on the Realms page to show whether share-quota mode is enabled 

l Last login 

l Impossible to travel 

# 22.3.a

Release date: July 19, 2022 

FortiIdentity Cloud 22.3.a is a patch release only; no new feature or enhancement has been implemented in this release. 

# 22.2.d

Release date: June 30, 2022 

FortiIdentity Cloud 22.2.d is a patch release; it also offers the following new feature: 

l Account Disable/Delete Notification 

# 22.2.c

Release date: June 1, 2022 

FortiIdentity Cloud 22.2.c is a patch release only; no new feature or enhancement has been implemented in this release. 

# 22.2.b

Release date: May 9, 2022 

FortiIdentity Cloud 22.2.b is a patch release only; no new feature or enhancement has been implemented in this release. 

# 22.2.a

Release date: May 4, 2022 

FortiIdentity Cloud 22.2.a offers the following new features and enhancements: 

l Location Filter by country/region on Adaptive Auth page 

l application hyperlink on Users page 

l FTM migration email notification enhancement 

l Email notification to notify customers of the upcoming closure or removal of their accounts 

l FortiTrust License support 

l SMS License support 

l User post/put API enhancement 

l FortiAuthenticator SMS notification API 

l SMS logs for time-based accounts on Logs page 

l SMS usage from count to credit for time-based accounts 

# 21.4.d

Release date: January 18, 2022 

l FTM token migration from FGT to FIC 

# 21.4.a

Release date: October 11, 2021 

FortiIdentity Cloud 21.4.a is a patch release only; no new feature or enhancement has been implemented in this release. 

# 21.3.d

FortiIdentity Cloud 21.3.d is a patch release, with the following new feature: 

l Enhancement to the Validate Device Ownership page 

# 21.3.c

l Adaptive authentication 

l Validation of device ownership 

l Username case and accent sensitivity (enable/disable) 

# 21.3.b

FortiIdentity Cloud 21.3.b is a patch release only; no new feature or enhancement has been implemented in this release. 

# 21.3.a

FortiIdentity Cloud 21.3.a is a patch release only; no new feature or enhancement has been implemented in this release. 

# 21.2.d

l Time-based license model—FortiIdentity Cloud (FIC) now features a new annual subscription model with license options for customers to choose from based on the number of FIC end-users on their account per year. The new license model allows for SMS messages in the amount of 100 multiplied by the total number of users your license can support for the year. (Applicable to the new time-based annual subscription only.) 

l Realm-based user quota—The administrator of a customer with time-based license now can allocate user quota to each realm to effectively manage their assets and end-users. (Applicable to the new time-based annual subscription only.) 

l Export of logs in .CSV—You can now export FIC authentication and management logs in .CSV format for record keeping and sharing. 

# 21.2.c

FortiIdentity Cloud 21.2.c is a patch release only; no new feature or enhancement has been implemented in this release. 

# 21.2.a

FortiIdentity Cloud 21.2.a offers the following new features and enhancements: 

l New API to query credit balance with single request. 

l Upgrade to FortiGuard access and authentication method. 

l Read and write access to all settings, regardless of realm 2FA method. 

l Custom OTP and token activation/transfer notification templates. 

l FortiCloud IAM support (including new APIs). 

l Dashboard Notification when free-trial credits are used. 

l Miscellaneous GUI updates. 

# 21.1.a

FortiIdentity Cloud 21.1.a is a patch release, with the following enhancements: 

l The word "point(s)" has been replaced with "credit(s)" in FortiIdentity Cloud and its documentation. 

l The Dashboard has been updated with the following changes: 

l The "Realms/Max Realms" meter has been relocated to the same row as the "Users/Max Users"and "Clients/Max Clients" meters. 

l The "Clients/Max Clients" meter has been renamed to "applications/Max applications" 

# 20.4.d

FortiIdentity Cloud 20.4.d is a patch release only; no new feature or enhancement has been implemented in this release. 

# 20.4.c

l Commercial API—Enables admin users to add web applications as FIC applications and serve their endusers. 

l API for generic applications—The applications page now shows application type, application name, user count, and realm name. 

l Revamped GUI—The applications page now has three sub-pages, with the FortiProducts sub-page showing application alias, application type, application name, user count, and realm name. 

l FortiIdentity Cloud RESTful API Specifications—The document, available in the Docs Library, provides detailed information of the APIs and instructions on how to use them. 

# 20.4.a

FortiIdentity Cloud 20.4.a is a patch release only; no new feature or enhancement has been implemented in this release. 

# 20.3.e

FortiIdentity Cloud 20.3.e is a patch release only; no new feature or enhancement has been implemented in this release. 

# 20.3.d

l Token management made easy—This release has added the Auth Devices menu to the main menu. It has two sub-menus: Mobile Devices and Hard Tokens. It consolidates soft tokens and hard tokens in one place, enabling the user to view and manage mobile devices and hard tokens more efficiently. 

l HA cluster management—A Devices menu has been added to the main menu. Not only can you view standalone devices and clusters of applications on the same page, but add devices to or remove them from a cluster as well. 

l User Alias—The Settings>Realms page now has an "Auto-alias by Email" option. When it is enabled, all usernames with the same email address and are in the same realm are automatically set as aliases under the same username (on the Users page). In this way, FIC only needs to assign one token to the same user. When "Auto-alias by Email" is enabled in a realm, you can use the Users page to manually create aliases, modify, merge, or delete aliases. 

l Auto-create application—The Settings>Global page now has added an "Auto-create application" option, which enables the global admin user to enable or disable (default) the auto-creation of applications. It 

applies to FortiGate VDOMs only, and offers global admin users an option to control over the auto-createauth-client function for FortiGate VDOMs to prevent unintended applications from consuming credits. 

l Administrators page enhancements—The Administrators page has gone through some enhancements. You are now able to select multiple realms to add to an admin group, and to view all accounts associated with a customer ID by clicking the Member Count in the Administrators page. 

l Export to CSV—The Usage page now has an option to enable you to export usage data in .csv file format. 

l Contact Support—The main menu now has an "Contact Support" menu, which enables you to contact Fortinet support team by email directly from the FIC portal. 

# 20.2.c

FortiIdentity Cloud 20.2.c is a patch release only; no new feature or enhancement is implemented in this release. 

# 20.1.b

l Differentiation of user data for local and remote application users. 

l Support for FTM Windows provisioning and activation. 

# 20.1.a

l Hard Tokens—FIC now supports FortiToken (FTK) which is a hardware token. See Using hardware tokens on page 216. 

l Global administrator and sub-admins—FIC now enables the global administrator to create sub-admins and allocate resources to them. See Managing admin groups on page 112. 

l Multi-realm support—FIC now allows the global admin to create realms. See Managing realms on page 117. 

l More MFA methods—This release adds support for e-mail, SMS, and FTK (FortiToken, which is a hardware token) as options for MFA. See . 

# 4.4.c

FortiIdentity Cloud 4.4.c is a patch release only; no new feature or enhancement is implemented in this release. 

# 4.4.b

l FortiAuthenticator as authentication client—FortiIdentity Cloud now supports FortiAuthenticator as an authentication client, in addition to FortiGate. 

l FortiIdentity Cloud enabled on FortiGate—FortiIdentity Cloud now is enabled on FortiGate by default. 

# 4.3.a

l Custom logo—Enables admin users to upload custom logo images to replace the default Fortinet logo at the bottom of the FTM app screen on end-users' devices. See for more information. 

l FTM token activation/transfer notification by SMS—Enables admin users to let end-users receive FTM token activation or transfer notifications by SMS. See for more information. 

l Access to all accounts by admin users—FIC admin users are able to access all FIC accounts belonging to their own organization. They can choose which of their accounts to open upon login, and switch to any of their other accounts during a session. 

# 4.2.d

FortiIdentity Cloud 4.2.d is a patch release in support of FortiCloud upgrade, along with some bug fixes; no new feature or enhancement is implemented in this release. 

# 4.2.c

FortiIdentity Cloud 4.2.c is a patch release only; no new feature or enhancement is implemented in this release. 

# 4.2.b

FortiIdentity Cloud 4.2.b is the FortiIdentity Cloud GA release, which offers many of the major features of the product. For more information, see Features and benefits. 

# Technical support

We, Fortinet, provide free technical support to all our customers with valid product licenses. 

# Preparing for technical support

In order for us to expedite your technical support request, be sure to have the following information ready when creating the support ticket: 

l Your FortiIdentity Cloud (FIC) account ID, the serial number and version number of your FortiProducts (e.g., FortiAuthenticator, FortiGate), including FortiClient version if using FortiClient. 

l A detailed description of your problem, including relevant background information. If the issue is about login authentication failure, be sure to provide your FIC username, token serial number, and the version number of the FortiIdentity mobile app. 

l Debug log(s), error messages, and/or screenshots, if available. 

l Your troubleshooting steps and the result. 

# Getting your Fortinet product serial number ready

Providing your Fortinet product serial number will help us expedite your service request. How you get your Fortinet product serial number depends on your license, as discussed in the following paragraphs. 

# Licensed customers

If you are using a time-based FIC license, follow the steps below to locate your Fortinet product serial number: 

1. Log into the FortiIdentity Cloud portal. 

2. On the left-side menu, select Licenses to open the Licenses page. 

3. Take note of the serial number for the contract which you are having trouble with. 

# Customers with FTM tokens migrated from FortiGate to FIC

If you have migrated your FTM tokens from FortiGate to FIC, take the following steps to get your serial number: 

# 1. Got to Services $>$ Asset Management.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/339fc19aae971708975689ce28e5c86ebf6ab380fc6c33e89fa723af8263b056.jpg)


# 2. Click Products $>$ Product List to get the serial number of your FortiGate.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/a82b9c7720d8878f737adb7075de174b131a105ad420cb79d8a8618f7cd2eb92.jpg)


# Creating a technical support ticket

# 1. From the top of the FIC GUI, select Support>Create a Ticket.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/13ad8688d9083b6ae1fc9cb04e017f5a18c0828c9683f3bcddf92b0cf80ec24e.jpg)


# 2. Select Technical Support Ticket, enter the serial number of your license, and click Submit Ticket.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/fa9d853fdba2aea71b93809caaea6c7883937f7ac298032116258f7fb70182fe.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/d3db88c3af4f99c1837fddf4e927b3a1eb32d81aed7c2b503dc547744684743a.jpg)


# Specify Request Ticket Type

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/773e95da0714276182edd9c5973d663e927a5f0b4734b4fde59b5bba8d6bf270.jpg)


Technical Support Ticket 

? 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/2b1cfde3beeb4d88a32b5e8718e34e56a701298179ca36d1cd32a0c18b88a687.jpg)


Submit Ticket 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/28e9206ca17f2916d15e176cfc64b7bc8320583809e262819f9cbcabe7c7e2f6.jpg)


Start Web Chat 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/2b282295056c14be55b2b852fd06ae668e1fe015ea33d4ccaa4b35d61bd2b6fd.jpg)


Search our Knowledge Base 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/c4c29d4b3fcb6da6ccbf22fbd3c438eb43187b81536cd930c81446fe325df61c.jpg)


Customer Service 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-26/67a39a08-70d3-4626-ba32-d6f2e843161d/91c0b55d55da7be11e25794a38307bfdd8da3c20cebf09fe77a07cebd26cc828.jpg)


The instructions above apply to paying customers with valid licenses only. If you are using a free trial version of FortiIdentity Cloud and have questions about contracts, licenses, and account management, please create a ‘Customer Service’ ticket instead. 

# Change log

<table><tr><td>Release Date</td><td>Product Version</td></tr><tr><td>February 2, 2026</td><td>Updated, adding Batch-adding users on page 107.</td></tr><tr><td>January 15, 2026</td><td>Initial release.</td></tr></table>