![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/94f51e86b71d797ca364143e998b8b8a1e6da8320e445b87a3eb2f961fb4817a.jpg)


h. Click OK. 

i. Select the trigger in the list and click Apply. 

3. Configure the automation stitch action: 

a. Click Add Action. 

b. Select FortiNAC Quarantine. 

c. Click Apply. 

d. Click OK. 

4. On a Linux PC accessible by the FortiGate, create a cURL request to trigger the automation stitch: 

```txt
root@pc56:~# curl -k -X POST -H 'Authorization: Bearer ckx7d9xdzzx14Nztd1Ncr701dpwwy9' --data
{'"srcip": "1.1.1.1", "mac":"00:0C:29:0B:A6:16", "fctuid':
"A8BA0B12DA694E47BA4ADF24F8358E2F"'}'
https://172.17.48.225:4431/api/v2/monitor/system/automation-stitch/webhook/auto_webhook 
```

5. In FortiOS, verify the automation stitch is triggered and the action is executed: 

a. Go to Log & Report $>$ System Events to confirm that the stitch was activated. 

b. Go to Security Fabric $>$ Automation to see the last time that the stitch was triggered. 

In FortiNAC, the Host View shows the status of the client PC. It is quarantined and its MAC address is disabled. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/12afe6243593c1a7afde4a02672aecc920058a5458c3cafb65e4151d52a7af41.jpg)


# To configure an automation stitch with a FortiNAC quarantine action in the CLI:

1. Create a new API user and generate the API key: 

```ruby
config system api-user edit "g-api-rw-user" set api-key \*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* set accprofile "super_admin" set vdom "root" config trusthost edit 1 set ipv4-trusthost 10.6.30.0 255.255.255.0 next end next end 
```

2. Configure the automation trigger: 

```txt
config system automation-trigger edit "auto_webhook" set event-type incoming-webhook next end 
```

3. Configure the automation action: 

```txt
config system automation-action edit "FortiNAC Quarantine" set action-type quarantine-fortinac next end 
```

4. Configure the automation stitch: 

```txt
config system automation-stitch edit "auto_webhook" set trigger "auto_webhook" 
```

```txt
config actions edit 1 set action "FortiNAC Quarantine" set required enable next end next end 
```

5. On a Linux PC accessible by the FortiGate, create a cURL request to trigger the automation stitch: 

```txt
root@pc56:~# curl -k -X POST -H 'Authorization: Bearer ckx7d9xdzzx14Nztd1Ncr701dpwyy9' --data
{' "srcip": "1.1.1.1", "mac":"00:0C:29:0B:A6:16", "fctuid": "A8BA0B12DA694E47BA4ADF24F8358E2F"'}'
https://172.17.48.225:4431/api/v2/monitor/system/automation-stitch/webhook/auto_webhook 
```

6. In FortiOS, verify that the automation stitch is triggered and the action is executed: 

# diagnose test application autod 2
csf: enabled root:yes
version:1592949233 sync time:Tue Jun 23 15:03:15 2020
total stitches activated: 1
stitch: auto_webhook
		destinations: all
	 trigger: auto_webhook
				(id:15)service $\equiv$ auto_webhook
			local hit: 1 relayed to: 0 relayed from: 0
			actions:
				FortiNAC Quarantine type:quarantine-fortinac interval:0
date $= 2020 - 06 - 23$ time $= 15:25:44$ logdesc="Internal Message" path="system" name="automation-
stitch" action="webhook" mkey="auto_webhook" srcip="1.1.1.1" mac="00:0C:29:0B:A6:16"
	fctuid="A8BA0B12DA694E47BA4ADF24F8358E2F" vdom="root" service="auto_webhook"
date $= 2020 - 06 - 23$ time $= 15:25:44$ logid="0100046600" type="event" subtype="system" level="notice"
	 vd="root" eventtime $= 1592951144401490054$ tz=-0700" logdesc="Automation stitch triggered"
stitch="auto_webhook" trigger="auto_webhook" stitchaction="FortiNAC Quarantine" from="log"
msg="stitch:auto_webhook is triggered."
		# 

# VMware NSX security tag action

If an endpoint instance in a VMware NSX environment is compromised, this action will assign the configured security tag to the compromised endpoint. 

This action is only available when the automation trigger is set to compromised host. 

To set up the NSX quarantine action, you need to: 

1. Configure a VMware NSX SDN connector 

2. Configure an NSX security tag automation stitch 

3. Configure FortiAnalyzer logging on the FortiGate 

# Configure a VMware NSX SDN connector

The FortiGate retrieves security tags from the VMware NSX server through the connector. 

# To configure a VMware NSX SDN connector in the GUI:

1. Go to Security Fabric $>$ External Connectors. 

2. Click Create New. 

3. Select VMware NSX. 

4. Configure the settings as needed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/63171a20fb75bafde25a20e251357155669e7f6d57e1694b6463268eb1a46065.jpg)


5. Click OK. 

# To configure a VMware NSX SDN connector in the CLI:

```txt
config system sdn-connector  
edit "nsx"  
set type nsx  
set server "172.18.64.32"  
set username "admin"  
set password xxxx xxxx xxxx xxxx  
next  
end 
```

# Configure an NSX security tag automation stitch

Security tags are retrieved from the VMware NSX server through the NSX SDN connector. 

# To configure an automation stitch with an NSX security tag in the GUI:

1. Go to Security Fabric $>$ Automation and click Create New. 

2. Enter the stitch name (pcui-test). 

3. Configure the trigger: 

a. Click Add Trigger. 

b. Select Compromised Host. 

c. Click Apply. 

4. Configure the VMware NSX Security Tag action: 

a. Click Add Action. 

b. Click Create and select VMware NSX Security Tag. 

c. Enter the following: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/9c34d42f8d28a3af04c05cc6c615ca0ee461aecf7faf5d021469781cc35a68f3.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/a613b3e19b64eabbea24ac353e0401f319337915a39bfe82ad20ac31b18f6524.jpg)


d. Click OK. 

e. Select the action in the list and click Apply. 

5. Click OK. 

# To configure an automation stitch with an NSX security tag in the CLI:

1. Create the automation trigger: 

```txt
config system automation-trigger edit "Compromised Host" next end 
```

2. Create the automation action: 

```txt
config system automation-action edit "pcui-test_quarantine-nsx" set action-type quarantine-nsx set security-tag "pcui-tag2" set sdn-connector "nsx" next end 
```

3. Create the automation stitch: 

```txt
config system automation-stitch  
edit "pcui-test"  
set trigger "Compromised Host"  
config actions  
edit 1  
set action "pcui-test_quarantine-nsx"  
set required enable  
next  
end  
next 
```

# Configure FortiAnalyzer logging on the FortiGate

The FortiAnalyzer is used to send endpoint compromise notification to the FortiGate. 

See Configuring FortiAnalyzer on page 3984 for more information. 

# To configure FortiAnalyzer logging in the GUI:

1. Go to Security Fabric $>$ Fabric Connectors and double-click the Logging & Analytics card. 

2. In the FortiAnalyzer tab, ensure the Status is Enabled, and configure the settings as needed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/380bdaca8cb8776d84bae70af35003da0b1fec38d9109d1eb7ac799df3792c29.jpg)


# 3. Click OK.

# To configure FortiAnalyzer logging in the CLI:

```txt
config log fortianalyzer setting  
set status enable  
set server "172.18.64.234"  
set serial "FL-8HFT000000000"  
set upload-option realtime  
set reliable enable  
end 
```

# When an endpoint instance is compromised

When an endpoint instance, such as pcui-ubuntu2, in the VMware NSX environment is compromised, the automation stitch is triggered. The FortiGate then assigns the configured security tag, pcui-tag2 in this example, to the compromised NSX endpoint instance. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/ecf4522696fe571cae312717b21f0a775d6a6c6a78a9074036129cbb94c80d9d.jpg)


# VMware NSX-T security tag action

VMware NSX SDN connectors' vCenter server and credentials can be configured so the FortiGate resolves NSX-T VMs. The FortiGate uses the VMWare NSX Security Tag automation action to assign a tag to the VM through an automation stitch. 

The FortiGate is notified of a compromised host on the NSX-T network by an incoming webhook or other means, such as FortiGuard IOC. An automation stitch can be configured to process this trigger and action it by assigning a VMware NSX security tag on the VM instance. 

# To configure an automation stitch to assign a security tag to NSX-T VMs in the GUI:

1. Configure the NSX SDN connector: 

a. Go to Security Fabric $>$ External Connectors and click Create New. 

b. Select VMware NSX. 

c. Configure the connector settings. 

d. Enable vCenter Settings and configure as needed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/c4724c144770f029358fbb0b22122d1adfca7a52c756a0b69355e25e38ce4d75.jpg)


e. Click OK. 

2. Configure the automation stitch trigger: 

a. Go to Security Fabric $>$ Automation and click Create New. 

b. Enter the stitch name (auto_webhook). 

c. Click Add Trigger. 

d. Click Create and select Incoming Webhook. 

e. Enter a name (auto_webhook). 

f. Click OK to close the Incoming Webhook URL prompt. 

g. Select the trigger in the list and click Apply. 

3. Configure the automation stitch action: 

a. Click Add Action. 

b. Click Create and select VMware NSX Security Tag. 

c. Enter the following: 

<table><tr><td>Name</td><td>auto_webhook_quarantine-nsx</td></tr><tr><td>Specify NSX server(s)</td><td>Enable and select the SDN connector</td></tr><tr><td>Security tag</td><td>Select an existing tag, or create a new one</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/22c58db4d00f3c211ba8ac57d64d019b6e85df7468a0c9653e3ad13b395d703a.jpg)


d. Click OK. 

e. Select the action in the list and click Apply. 

4. Click OK. 

5. In NSX-T, create a cURL request to trigger the automation stitch on the FortiGate: 

```txt
root@pc56:/home# curl -k -X POST -H 'Authorization: Bearer 3fdxNG08mgNg0fh4NQ51g1NQ1QHcxx' -- data '{ "srcip": "10.1.30.242"}' https://172.16.116.230/api/v2/monitor/system/automation-stitch/webhook/auto_webhook  
{ "http_method":"POST", "status":"success", "http_status":200, "serial":"FGVM08TM20000000", "version":"v6.4.0", "build":1608} 
```

The automation stitch is triggered and the configured tag is added to the NSX-T VM. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/389188f4c84c7408387cf965230e36cd2c65b3a84cc30cc923f51b27ba98ba5c.jpg)


In FortiOS, the Security Fabric $>$ Automation page shows the last trigger time. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/e04b4e9cc87551c07a556e50cbe26b2ae18727e2d25c47266e84a1edc4e3021d.jpg)


# To configure an automation stitch to assign a security tag to NSX-T VMs in the CLI:

1. Configure the NSX SDN connector: 

```txt
config system sdn-connector  
edit "nsx_t25"  
set type nsx  
set server "172.18.64.205"  
set username "admin"  
set password xxxxxxxxx  
set vcenter-server "172.18.64.201"  
set vcenter-username "administrator@vsphere.local"  
set vcenter-password xxxxxxxxxxxxx  
next  
end 
```

2. Configure the automation stitch: 

```txt
config system automation-trigger edit "auto_webhook" set trigger-type event-based set event-type incoming-webhook next end 
```

```txt
config system automation-action edit "auto_webhook_quarantine-nsx" set action-type quarantine-nsx set security-tag "automation_tag" set sdn-connector "nsx_t25" next end 
```

```txt
config system automation-stitch  
edit "auto_webhook"  
set trigger "auto_webhook"  
config actions  
edit 1  
set action "auto_webhook_quarantine-nsx" 
```

```txt
set required enable next end next end 
```

3. In NSX-T, create a cURL request to trigger the automation stitch on the FortiGate: 

```txt
root@pc56:/home# curl -k -X POST -H 'Authorization: Bearer 3fdxNG08mgNg0fh4NQ51g1NQ1QHcxx' -- data '{ "srcip": "10.1.30.242"}' https://172.16.116.230/api/v2/monitor/system Automation-stitch/webhook/auto_webhook  
{ "http_method":"POST", "status":"success", "http_status":200, "serial":"FGVM08TM20000000", "version":"v6.4.0", "build":1608} 
```

# To verify the automation stitch is triggered and the action is executed:

diagnose test application autod 2   
csf:enabled root:yes   
version:1586883541 sync time:Tue Apr 14 11:04:05 2020   
total stitches activated:1   
stitch:auto_webhook   
destinations:all   
trigger:auto_webhook   
(id:15)service $\equiv$ auto_webhook   
local hit:1 relayed to:0 relayed from:0 actions:   
auto_webhook_quarantine-nsx type:quarantine-nsx interval:0   
security tag:automation_tag   
sdn connector:   
nsx_t25; 

# Replacement messages for email alerts

Automation stitches with an Email action can leverage the formatting options provided by replacement messages to create branded email alerts. 

You can enable a replacement message and edit the message body or select a customized replacement message group when you configure the automation action. When the automation stitch is triggered, the FortiGate will send the email with the defined replacement message. 

In this example, a Security Rating report triggers an Email notification action. The email uses a customized replacement message group. 

# To configure the replacement message group in the GUI:

1. Go to System $>$ Replacement Message Groups and click Create New. 

2. Enter the following: 

<table><tr><td>Name</td><td>group-sec1</td></tr><tr><td>Group Type</td><td>Security</td></tr></table>

3. Click OK. 

4. Select the group in the list and click Edit. 

5. Select Automation Alert Email and click Edit. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/f1f32107b910fa629105f33748d63299a63d5a53445b5a05a193ded8ac2e3e66.jpg)


6. Edit the HTML code as needed, then click Save. 

# To configure the email action in the GUI:

1. Go to Security Fabric $>$ Automation and click Create New. 

2. Enter the stitch name. 

3. Configure the trigger: 

a. Click Add Trigger. 

b. Select Any Security Rating Notification. 

c. Click Apply. 

4. Configure the Email notification action: 

a. Click Add Action. 

b. Click Create and select Email. 

c. Enter the following: 

<table><tr><td>Name</td><td>email-group1</td></tr><tr><td>To</td><td>Enter an email address</td></tr><tr><td>Subject</td><td>CSF stitch alert group1</td></tr><tr><td>Replacement message</td><td>Enable</td></tr><tr><td>Customize messages</td><td>Enable and select group-sec1 from the dropdown</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/c063819611895cda6c48c0ef88502cc444706386ddbaa5cd4c3d86d23110d028.jpg)


d. Click OK. 

e. Select the action in the list and click Apply. 

5. Click OK. 

6. Right-click the automation stitch, and click Test Automation Stitch. 

After the Security Rating report is finished, the automation is triggered, and the email is delivered with the customized replacement message in the email body. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/9e1788356f206a1edd2cade621db040d11e9b6dd6f7355ce3286cd287b91a04a.jpg)


# To configure the replacement message group in the CLI:

```html
config system replacemsg-group edit "group-sec1" set comment "" set group-type utm config automation edit "automation-email" set buffer "...<h1> Security Fabric Automation rating trigger </h1>..." ... next end next end 
```

# To configure the email action in the CLI:

1. Configure the automation trigger: 

```txt
config system automation-trigger edit "Any Security Rating Notification" set event-type security-rating-summary set report-type any next end 
```

2. Configure the automation action: 

```txt
config system automation-action  
edit "email-group1"  
set action-type email  
set email-to "admin@fortinet.com"  
set email-subject "CSF stitch alert group1"  
set replacement-message enable  
set replacemsg-group "group-sec1"  
next  
end 
```

3. Configure the automation stitch: 

```tcl
config system automation-stitch  
edit "autorating"  
set trigger "Any Security Rating Notification"  
config actions  
edit 1  
set action "email-group1"  
set required enable  
next  
end  
next 
```

4. To view the automation stitch information after it is triggered: 

```txt
diagnose test application autod 3   
stitch: autorating local hit: 1 relayed to: 0 relayed from: 0 last trigger:Tue Mar 16 15:11:29 2021 last relay: actions: email-group1: done: 1 relayed to: 0 relayed from: 0 last trigger:Tue Mar 16 15:11:29 2021 last relay:   
logid2stitch mapping: id:52000 local hit: 1 relayed hits: 0 autoRating 
```

# Slack Notification action

To configure an automation stitch with a Slack Notification action, you first need to configure an incoming webhook in Slack. Then you can enter the webhook URL when you configure the Slack Notification action. 

This example uses the default Any Security Rating Notification trigger in the automation stitch with two Slack Notification actions with different notification messages. One message is a custom message, and the other is for the Security Rating Summary log with a 90 second delay. 

# To create an Incoming Webhook in Slack:

1. Go to the Slack website, and create a workspace. 

2. Create a Slack application for the workspace. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/71fee18a772b519808b37e3b9647ab1ad2b0b519f4c1af1f3ff740f26307c900.jpg)


3. Add an Incoming Webhook to a channel in the workspace (see Sending messages using Incoming Webhooks for more details). 

4. Activate the Incoming Webhook, and copy the Webhook URL to the clipboard. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/a257df3f7433bac84c10b19edf2f84ecc2d83d37ee3a4184f89feb1e095b006d.jpg)


# To configure an automation stitch with Slack Notification actions in the GUI:

1. Go to Security Fabric $>$ Automation and click Create New. 

2. Enter the stitch name. 

3. Configure the trigger: 

a. Click Add Trigger. 

b. Select Any Security Rating Notification. 

c. Click Apply. 

4. Configure the first Slack Notification action: 

a. Click Add Action. 

b. Click Create and select Slack Notification. 

c. Enter the following: 

<table><tr><td>Name</td><td>slack1</td></tr><tr><td>URL</td><td>Paste the webhook URL from the clipboard</td></tr><tr><td>Message</td><td>Text</td></tr><tr><td>Message text</td><td>This is test for slack notification.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/9b5dd0cb98bed650057da372e24904d20e5d486bba6cc5b099de45e43d206558.jpg)


d. Click OK. 

e. Select the action in the list and click Apply. 

5. Configure the second Slack Notification action: 

a. Click Add Action. 

b. Click Create and select Slack Notification. 

c. Enter the following: 

<table><tr><td>Name</td><td>slack2</td></tr><tr><td>URL</td><td>Paste the webhook URL from the clipboard</td></tr><tr><td>Message</td><td>Text</td></tr><tr><td>Message text</td><td>%%log%%</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/e269aa99fbb7e3b285a868e2b794730691b2b29b285ef912b5436dbc74b25a35.jpg)


d. Click OK. 

e. Select the action in the list and click Apply. 

f. Click the Add delay located between both actions. Enter 90 and click OK. 

Create New Automation Stitch 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/8ced89ea0ffa520dbcb1500bb34e6dbc545b556a884b3176134b0c9dfdf95d8f.jpg)


6. Click OK. 

7. Trigger the automation stitch: 

a. Right-click the automation stitch and select Test Automation Stitch. 

After the Security Rating report is finished, the automation is triggered and an event log is created by the FortiGate. The two notifications are sent to the Slack channel. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/e5af5d9c681599389d192bb3f15e143465030a964089e93828c897d25ba52c76.jpg)


# To configure an automation stitch with Slack Notification actions in the CLI:

1. Configure the automation trigger: 

```txt
config system automation-trigger edit "Any Security Rating Notification" set event-type security-rating-summary set report-type any next end 
```

2. Configure the automation actions: 

```txt
config system automation-action
edit "slack1"
set action-type slack-notification
set message "This is test for slack notification."
set-uri "hooks.slack.com/services/xxxxxxxxxx/xxxxxxxxxx/xxxxxxxxxx"
next
edit "slack2"
set action-type slack-notification
set-uri "hooks.slack.com/services/xxxxxxxxxx/xxxxxxxxxx/xxxxxxxxxx"
next
end 
```

3. Configure the automation stitch: 

```tcl
config system automation-stitch  
edit "autorating"  
set trigger "Any Security Rating Notification"  
config actions  
edit 1  
set action "slack1"  
set required enable  
next  
edit 2  
set action "slack2" 
```

```txt
set delay 90 set required enable next end next end 
```

4. Verify that the automation action was triggered: 

```txt
diagnose test application autod 3   
stitch: auto-rating local hit: 1 relayed to: 0 relayed from: 0 last trigger:Wed Feb 05 11:10:23 2020 last relay: actions: slack1: done: 1 relayed to: 0 relayed from: 0 last trigger:Wed Feb 11:10:23 2020 last relay: slack2: done: 1 relayed to: 0 relayed from: 0 last trigger:Wed Feb 05 11:10:23 2020 last relay: 
```

# Microsoft Teams Notification action

Microsoft Teams Notification actions can be configured to send notifications to channels in Microsoft Teams. To trigger the notifications, you need to add an Incoming Webhook connector to a channel in Microsoft Teams, then you can configure the automation stitch with the webhook URL. 

In the following example, you will configure an automation stitch with the default Any Security Rating Notification trigger and two Microsoft Teams Notification actions with different notification messages. One message is for the Security Rating Summary log, and the other is a custom message with a ten second delay. 

# To add the Incoming Webhook connector in a Microsoft Teams channel:

1. In Microsoft Teams, click the ... (More options) beside the channel name, and select Connectors. 

2. Search for Incoming Webhook and click Configure. 

3. Enter a name for the webhook, upload an image for the webhook, and click Create. 

4. Copy the webhook to the clipboard and save it. 

Connectors for"General" channel in "Alert-myself" team 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/82b7277627fc88f00a92a7b97feeb35f0a31401f265619777851d3daa67a33a4.jpg)


Upload Image 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/77e41ee199e2e6b88b6a981cb7c1c132d584f4e7f3116eef042e80b19c9bece6.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/fdd7cf9978aafba05d3f46e66a1cdd41847e00dfd8d607b3ba9863d5e66cf0f1.jpg)


5. Click Done. 

# To configure an automation stitch with Microsoft Teams Notification actions in the GUI:

1. Go to Security Fabric $>$ Automation and click Create New. 

2. Enter the stitch name. 

3. Configure the trigger: 

a. Click Add Trigger. 

b. Select Any Security Rating Notification. 

c. Click Apply. 

4. Configure the first Microsoft Teams Notification action: 

a. Click Add Action. 

b. Click Create and select Microsoft Teams Notification. 

c. Enter the following: 

<table><tr><td>Name</td><td>teams_1</td></tr><tr><td>URL</td><td>Paste the webhook URI from the clipboard</td></tr><tr><td>Message</td><td>Text</td></tr><tr><td>Message text</td><td>%%log%%</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/1f0330218935243e7865c0b6fe1eb104bc4d41b94afb074366fb4d49bc3c946e.jpg)


d. Click OK. 

e. Select the action in the list and click Apply. 

5. Configure the second Microsoft Teams Notification action: 

a. Click Add Action. 

b. Click Create and select Microsoft Teams Notification. 

c. Enter the following: 

<table><tr><td>Name</td><td>teams_2</td></tr><tr><td>URL</td><td>Paste the webhook URI from the clipboard</td></tr><tr><td>Message</td><td>Text</td></tr><tr><td>Message text</td><td>This is for test.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/4958e842642f62005f58cfed5badccf60171844b51119d91b0bf288650f5443a.jpg)


d. Click OK. 

e. Select the action in the list and click Apply. 

f. Click the Add delay located between both actions. Enter 10 and click OK. 

Create New Automation Stitch 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/4b588bbf57acb8fb291b86c7a051bb52b96f7a406e6e002b73e4503de727c26f.jpg)


6. Click OK. 

7. Trigger the automation stitch: 

a. Right-click the automation stitch and select Test Automation Stitch. 

After the Security Rating report is finished, the automation is triggered and an event log is created by the FortiGate. The two notifications are sent to the Microsoft Teams channel. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/60b0962e1f0a9c9235d27f5f443738ce1e4a3b3ab29a486b99cfdb4dee610a4e.jpg)


# To configure an automation stitch with Microsoft Teams Notification actions in the CLI:

1. Configure the automation trigger: 

```txt
config system automation-trigger edit "Any Security Rating Notification" set event-type security-rating-summary set report-type any next end 
```

2. Configure the automation actions: 

```txt
config system automation-action
edit "teams_1"
set action-type microsoft-teams-notification
set URI "outlook.office.com/webhook/xxxxxx-xxxx-xxxx-xxxxxx@xxxxxxx-
xxxx-xxxx-xxxx-xxxxxxxxxxxx-IncomingWebhook/xxxxxxxxxxxxxxxxxxxxxxxx-xxxx-
xxxx-xxxx-xxxxxxxxxxxx"
next
edit "teams_2"
set action-type microsoft-teams-notification
set message "This is for test."
set URI "outlook.office.com/webhook/xxxxxx-xxxx-xxxx-xxxx-xxxxxx@xxxxxxx-
xxxx-xxxx-xxxx-xxxxxxxxxxxx-IncomingWebhook/xxxxxxxxxxxxxxxxxx-xxxx-
xxxx-xxxx-xxxxxxxxxxxx"
next
end 
```

3. Configure the automation stitch: 

```tcl
config system automation-stitch  
edit "Teams_action"  
set trigger "Any Security Rating Notification"  
config actions  
edit 1  
set action "teams_1"  
set required enable  
next  
edit 2  
set action "teams_2"  
set delay 10  
set required enable  
next  
end  
next 
```

4. Verify that the automation action was triggered: 

```txt
diagnose test application autod 3   
stitch:Teams_action   
local hit:2 relayed to:0 relayed from:0 last trigger:Mon Nov 16 10:28:08 2020 last relay: actions: teams_1: done:2 relayed to:0 relayed from:0 last trigger:Mon Nov 16 10:28:08 2020 last relay: teams_2: done:2 relayed to:0 relayed from:0 last trigger:Mon Nov 16 10:28:08 2020 last relay: logid2stitch mapping: id:52000 local hit:22 relayed hits:0 Teams_action 
```

# AWS Lambda action

AWS Lambda functions can be called when an automation stitch is triggered. This example uses the default Any Security Rating Notification trigger in the automation stitch. 

# To configure an AWS Lambda function automation stitch in the GUI:

1. Go to Security Fabric $>$ Automation and click Create New. 

2. Enter the stitch name. 

3. Configure the trigger: 

a. Click Add Trigger. 

b. Select Any Security Rating Notification. 

c. Click Apply. 

4. Configure the AWS Lambda function action: 

a. Click Add Action. 

b. Click Create and select AWS Lambda. 

c. Enter the following: 

<table><tr><td>Name</td><td>aws-action-1</td></tr><tr><td>URL</td><td>Enter the request API URI</td></tr><tr><td>API key</td><td>Enter the API key</td></tr><tr><td>HTTP header</td><td>header2 : header2_value</td></tr></table>

d. Click OK. 

e. Select the action in the list and click Apply. 

5. Click OK. 

# To configure an AWS Lambda function automation stitch in the CLI:

1. Create the automation trigger: 

```txt
config system automation-trigger edit "Any Security Rating Notification" set event-type security-rating-summary set report-type any next end 
```

2. Create the automation action: 

```tcl
config system automation-action
edit "aws-action-1"
set action-type aws-lambda
set aws-api-key *******
set url "0100000000執行-api.us-east-2.amazon.com/default/xxxxx-autobatoon-XXX-
lambdaXXX"
config http-headers
edit 1
set key "header2"
set value "header2_value"
next
end
next
```

3. Create the automation stitch: 

```txt
config system automation-stitch  
edit "auto-aws"  
set trigger "Any Security Rating Notification"  
config actions  
edit 1  
set action "aws-action-1" 
```

```txt
set required enable next end next end 
```

When the automation stitch is triggered, the Security Fabric $>$ Automation page shows the stitch trigger time. In AWS, the log shows that the function was called, executed, and finished. 

# Azure Function action

Azure functions can be called when an automation stitch is triggered. This example uses the default Any Security Rating Notification trigger in the automation stitch. 

# To configure an Azure function automation stitch in the GUI:

1. Go to Security Fabric $>$ Automation and click Create New. 

2. Enter the stitch name. 

3. Configure the trigger: 

a. Click Add Trigger. 

b. Select Any Security Rating Notification. 

c. Click Apply. 

4. Configure the Azure Function action: 

a. Click Add Action. 

b. Click Create and select Azure Function. 

c. Enter the following: 

```txt
Name azure_function   
URL Enter the request API URI   
Authorization Function   
API key Enter the API key   
HTTP header header1 : value1 
```

d. Click OK. 

e. Select the action in the list and click Apply. 

5. Click OK. 

# To configure an Azure function automation stitch in the CLI:

1. Create an automation trigger: 

```txt
config system automation-trigger edit "Any Security Rating Notification" set event-type security-rating-summary set report-type any 
```

```txt
next end 
```


2. Create an automation action:


```tcl
config system automation-action
edit "azure_function"
set action-type azure-function
set azure-function-authorization function
set azure-api-key *******
set URI "xxxxx00-no-delete-xxxx.azurewebsites.net/api/headersResponse"
config http-headers
edit 1
set key "header1"
set value "value1"
next
end
next 
```


3. Create the automation stitch:


```tcl
config system automation-stitch  
edit "auto-azure"  
set trigger "Any Security Rating Notification"  
config actions  
edit 1  
set action "azure_function"  
set required enable  
next  
end  
next 
```

When the automation stitch is triggered, the Security Fabric $>$ Automation page shows the stitch trigger time. In Azure, the function log shows that the function was called, executed, and finished: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/e7b801fce3c26829cbf33f23c0f4dad5971d72c5b5d453aa94b72d885aaf6865.jpg)


# Google Cloud Function action

Google Cloud functions can be called when an automation stitch is triggered. This example uses the default Any Security Rating Notification trigger in the automation stitch. 

# To configure a Google Cloud function automation stitch in the GUI:

1. Go to Security Fabric $>$ Automation and click Create New. 

2. Enter the stitch name. 

3. Configure the trigger: 

a. Click Add Trigger. 

b. Select Any Security Rating Notification. 

c. Click Apply. 

4. Configure the Google Cloud Function action: 

a. Click Add Action. 

b. Click Create and select Google Cloud Function. 

c. Enter the following: 

```txt
Name google-echo  
URL Enter the request API URI  
HTTP header echo-header : echo-value 
```

d. Click OK. 

e. Select the action in the list and click Apply. 

5. Click OK. 

# To configure a Google Cloud function automation stitch in the CLI:

1. Create an automation trigger: 

```txt
config system automation-trigger edit "Any Security Rating Notification" set event-type security-rating-summary set report-type any next end 
```

2. Create an automation action: 

```shell
config system automation-action  
edit "google-echo"  
set action-type google-cloud-function  
set url "us-central1-xxx-xxxxxx-000-000000.cloudfunctions.net/xxxx-echo"  
config http-headers  
edit 1  
set key "echo-header"  
set value "echo-value"  
next 
```

```txt
end next end 
```


3. Create the automation stitch:


```txt
config system automation-stitch  
edit "auto-google1"  
set trigger "Any Security Rating Notification"  
config actions  
edit 1  
set action "google-echo"  
set required enable  
next  
end  
next 
```

When the automation stitch is triggered, the Security Fabric $>$ Automation page shows the stitch trigger time. In Google Cloud, go to Logs to see the function log showing that the configured function was called, executed, and finished: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/00c1eba08ad635edf4965264c72d526fff4777ad34a7eed30ac30f27623adb51.jpg)


# AliCloud Function action

AliCloud functions can be called when an automation stitch is triggered. This example uses the default Any Security Rating Notification trigger in the automation stitch. 

# To configure an AliCloud function automation stitch in the GUI:

1. Go to Security Fabric $>$ Automation and click Create New. 

2. Enter the stitch name. 

3. Configure the trigger: 

a. Click Add Trigger. 

b. Select Any Security Rating Notification. 

c. Click Apply. 

4. Configure the AliCloud Function action: 

a. Click Add Action. 

b. Click Create and select AliCloud Function. 

c. Enter the following: 

<table><tr><td>Name</td><td>Ali-Action-1</td></tr><tr><td>URL</td><td>Enter the request API URI</td></tr><tr><td>Authorization</td><td>Function</td></tr><tr><td>AccessKey ID</td><td>Enter the access key ID</td></tr><tr><td>AccessKey Secret</td><td>Enter the access key secret</td></tr></table>

d. Click OK. 

e. Select the action in the list and click Apply. 

5. Click OK. 

# To configure an AliCloud function automation stitch in the CLI:

1. Create an automation trigger: 

```txt
config system automation-trigger edit "Any Security Rating Notification" set event-type security-rating-summary set report-type any next end 
```

2. Create an automation action: 

```txt
config system automation-action  
edit "Ali-Action-1"  
set action-type alicloud-function  
set alicloud-function-authorization function  
set alicloud-access-key-id "XXXXXXXXXXXXXX"  
set alicloud-access-key-secret xxxxxx  
set URI "000000000000000.us-east-1.fc.aliyuncs.com/2099-99-99/proxy/test-function/echoBodyAuth/"  
next  
end 
```

3. Create the automation stitch: 

```txt
config system automation-stitch  
edit "auto-ali"  
set trigger "Any Security Rating Notification"  
config actions  
edit 1  
set action "Ali-Action-1"  
set required enable 
```

```txt
next end next end 
```

When the automation stitch is triggered, the Security Fabric $>$ Automation page shows the stitch trigger time. In AliCloud, the function log shows that the function was called, executed, and finished: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/d048e3ae837a6d54e24c2f2d738cbba7c9918cf0c90c39e2317800dffe400c4c.jpg)


# CLI script action

The CLI script action can run when an automation stitch is triggered. It executes a series of commands in the CLI, as defined by the administrator. The scripts commands can be entered manually, uploaded as a file, or recorded in the CLI console. The output of the script can be fed as a variable (%%results%%) into the next action in the stitch. This could then be sent as an email using the email action, for example. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/193cde3755faa95981079955768dc53ad0c315bbaee7cf86b9b27d4cc6e2f85f.jpg)


The CLI script action utilizes the auto-script feature to perform the execution of the script commands. The output size of the auto-script feature controls the size of the output for the script execution (10MB by default). This output is read into a buffer for use by the automation stitch action, and that buffer is limited to 192K characters for the email action. This means that the total allowable limit for CLI script output that is used in an email action is 192K characters. The buffer sizes for other actions may vary, for example the buffer to use the results in a webhook action could be a different size. 

```txt
config system automation-action edit <name> set action-type cli-script set minimum-interval <integer> set script <string> set output-size <integer> set timeout <integer> set execute-security-fabric {enable | disable} 
```

<table><tr><td colspan="2">set accprofile &lt;profile&gt; 
next 
end</td></tr><tr><td>minimum-interval &lt;integer&gt;</td><td>Limit execution to no more than once in this interval, in seconds (0 - 2592000, 0 = no minimum, default = 0).</td></tr><tr><td>script &lt;string&gt;</td><td>The commands to be run by this CLI script action.</td></tr><tr><td>output-size &lt;integer&gt;</td><td>Set the size to limit the script output, in megabytes (1 - 1024, default = 10).</td></tr><tr><td>timeout &lt;integer&gt;</td><td>Set the maximum running time for this script, in seconds (0 - 300, 0 = no timeout, default = 0).</td></tr><tr><td>execute-security-fabric 
{enable | disable}</td><td>Enable/disable execution of CLI script on all or only one FortiGate unit in the Security Fabric. 
• enable: the action will run on all fabric devices. 
• disable (default): the action will run only on the device where the action was triggered.</td></tr><tr><td>accprofile &lt;profile&gt;</td><td>Access profile for CLI script action to access FortiGate features.</td></tr><tr><td colspan="2">Certain diagnostic commands may not function as expected with CLI scripts and result in no output. For example, when used in a CLI script, the diagnostic command dia test application dnsproxy 6 fails to produce any output because the cli-script feature does not support daemon message() prints.</td></tr><tr><td colspan="2">Execute on Security Fabric (execute-security-fabric enable) can be used in a way where an event triggered on a device causes all devices to take the same action. Some actions, such as execute backup config ftp, when taken on multiple devices could cause an overwrite on the FTP server when multiple devices run the same action at the same time.</td></tr></table>

# Example

In this example, the script sets the idle timeout value to 479 minutes, and sends an email with the script output. 

# To configure a stitch with a CLI script action in the GUI:

1. Go to Security Fabric $>$ Automation and click Create New. 

2. Enter the stitch name (auto-cli-1). 

3. Configure the trigger: 

a. Click Add Trigger. 

b. Select Any Security Rating Notification. 

c. Click Apply. 

4. Configure the CLI Script action: 

a. Click Add Action. 

b. Click Create and select CLI Script. 

c. Enter the following: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/da0777577d3dfb8de8b30cd3f1d298d16bc8c4467a799b8620bbfaea3ed48596.jpg)


# Administrator profile

Select a profile 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/24c4f437e9963788f5d320e7e12365454600049730119ae0850bed756f21a55a.jpg)


d. Click OK. 

e. Select the action in the list and click Apply. 

5. Configure the Email notification action: 

a. Click Add Action. 

b. Click Create and select Email. 

c. Enter the following: 

<table><tr><td>Name</td><td>auto-cli-1_email</td></tr><tr><td>To</td><td>Enter an email address</td></tr><tr><td>Subject</td><td>CSF stitch alert</td></tr><tr><td>Body</td><td>%%results%%</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/2adab08e5a1d37cab74b5b99b6041fa1b8d7ca09e0d57304f8ce9034272ac2ed.jpg)


d. Click OK. 

e. Select the action in the list and click Apply. 

6. Click OK. 

# To configure a stitch with a CLI script action in the CLI:

1. Create the automation trigger: 

```txt
config system automation-trigger edit "Any Security Rating Notification" set event-type security-rating-summary set report-type any next end 
```

2. Create the automation actions: 

```tcl
config system automation-action  
edit "adminttimeout"  
set action-type cli-script  
set script "config system global set adminttimeout 479 end"  
set output-size 10  
set timeout 0  
set accprofile "super_admin"  
next  
edit "auto-cli-1_email"  
set action-type email  
set email-to "admin@fortinet.com"  
set email-subject "CSF stitch alert" 
```

```batch
set message"%%results%%" next end 
```


3. Create the automation stitch:


```tcl
config system automation-stitch  
edit "auto-cli-1"  
set trigger "Any Security Rating Notification"  
config actions  
edit 1  
set action "adminttimeout"  
set required enable  
next  
edit 2  
set action "auto-cli-1_email"  
set required enable  
next  
end  
next 
```

# Sample email

The email sent by the action will look similar to the following: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/8274be78ed20f5958cb911dcd8c5feb7c0132b5d189a0b54e1b161795adae9f0.jpg)


```txt
FGI[FG31E581900718] Automation Stitch:auto-cli-1 is triggered.  
******** script name: autod.o #********#\\n\n\(2019-02-05 11:19:09\)  
\)\backslash \backslash \backslash \backslash \backslash \backslash \backslash \backslash \backslash \backslash \backslash \backslash \backslash \backslash \backslash \backslash \backslash \backslash \backslash \backslash \backslash \backslash \backslash \backslash \backslash \backslash \backslash \backslash \backslash \backslash \backslash \backslash \backslash \backslash \)  
(global) & end n 
```

# Execute a CLI script based on memory and CPU thresholds

Automation stitches can be created to run a CLI script and send an email message when memory or CPU usage exceeds specified thresholds. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/0aaa67626e8b797e971d5390daa2e2840e0b455521d7906e50d34f5e328b390a.jpg)


CLI script action output that exceeds 64KB is sent as an attachment in the next email action. 


To define memory and CPU usage thresholds:


```html
config system global set cpu-use-threshold <percent> set memory-use-threshold-extreme <percent> set memory-use-threshold-green <percent> set memory-use-threshold-red <percent> end 
```

Where: 

<table><tr><td>cpu-use-threshold</td><td>Threshold at which CPU usage is reported, in percent of total possible CPU utilization (default = 90).</td></tr><tr><td>memory-use-threshold-extreme</td><td>Threshold at which memory usage is considered extreme, and new sessions are dropped, in percent of total RAM (default = 95).</td></tr><tr><td>memory-use-threshold-green</td><td>Threshold at which memory usage forces the FortiGate to exit conserve mode, in percent of total RAM (default = 82).</td></tr><tr><td>memory-use-threshold-red</td><td>Threshold at which memory usage forces the FortiGate to enter conserve mode, in percent of total RAM (default = 88).</td></tr></table>

# Configuring a high memory usage stitch

In this example, an automation stitch is created that runs a CLI script to collect debug information, and then email the results of the script to a specified email address when the memory usage causes the FortiGate to enter conserve mode. 

# To create an automation stitch for high memory usage in the GUI:

1. Go to Security Fabric $>$ Automation and click Create New. 

2. Enter the stitch name (auto_high_memory). 

3. Configure the trigger: 

a. Click Add Trigger. 

b. Select Conserve Mode. 

c. Click Apply. 

4. Configure the CLI Script action: 

a. Click Add Action. 

b. Click Create and select CLI Script. 

c. Enter the following: 

<table><tr><td>Name</td><td>high_memoryDebug</td></tr><tr><td>Script</td><td>diagnose sys top 5 20 3
diagnose sys session full-stat
get system performance status
diagnose sys session full-stat
diagnose hardware sysinfo shm
diagnose hardware sysinfo memory</td></tr><tr><td>Administrator profile</td><td>Select a profile</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/259a6badb4ddc0d03062f7146a720f86b7df44813dc2b2ecd6df48de937636b8.jpg)


d. Click OK. 

e. Select the action in the list and click Apply. 

5. Configure the Email notification action: 

a. Click Add Action. 

b. Click Create and select Email. 

c. Enter the following: 

<table><tr><td>Name</td><td>auto_high_memory_email</td></tr><tr><td>To</td><td>Enter an email address</td></tr><tr><td>Subject</td><td>CSF stitch alert: high_memory</td></tr><tr><td>Body</td><td>%%results%%</td></tr></table>

d. Click OK. 

e. Select the action in the list and click Apply. 

6. Click OK. 

# To create an automation stitch for high memory usage in the CLI:

1. Create the automation trigger: 

```txt
config system automation-trigger edit "Conserve Mode" set event-type low-memory next end 
```

2. Create the automation actions: 

```txt
config system automation-action edit "high_memoryDebug" set action-type cli-script 
```

```txt
set script "diagnose sys top 5 20 3   
diagnose sys session full-stat   
get system performance status   
diagnose sys session full-stat   
diagnose hardware sysinfo shm   
diagnose hardware sysinfo memory"   
set output-size 10   
set timeout 0   
set accprofile "super_admin"   
next   
edit "auto_high_memory_email"   
set action-type email   
set email-to "person@fortinet.com"   
set email-subject "CSF stitch alert: high_memory"   
set message "%results%%"   
next   
end 
```


3. Create the automation stitch:


```tcl
config system automation-stitch  
edit "auto_high_memory"  
set trigger "Conserve Mode"  
config actions  
edit 1  
set action "high_memoryDebug"  
set required enable  
next  
edit 2  
set action "auto_high_memory_email"  
set required enable  
next  
end  
next 
```

# Results

When the FortiGate enters conserve mode due to the memory-use-threshold-red being exceeded, the GUI displays a notice, and the auto_high_memory automation stitch is triggered. This causes the CLI script to run and the script results are emailed to the specified address. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/4935ef10671e6da4866146d727396f3dda9339d4e8cc98bbebf59a4b05af970c.jpg)


Here is sample text from the email message: 

```txt
CSF stitch alert: high_memory
DoNotReply@fortinet-notifications.com
Tue 05/16/2023 5:34 PM
****************# script name: autod.0****************#
****************# #1, 2023-05-16 17:34:17****************=
Client_Fgt $ diagnose sys top 5 20 3
Run Time: 0 days, 0 hours and 0 minutes 61U, 0N, 6S, 33I, 0WA, 0HI, 0SI, 0ST; 1356T, 129F
ipshelper 2601 S < 61.6 8.0 0
ipsengine 2745 S < 4.9 8.5 0
cmdbsvr 2528 S N 0.0 7.9 0
cmdbsvr 2529 S 0.0 5.0 0
scanunitd 2610 S < 0.0 3.8 0
miglogd 2603 S 0.0 3.6 0
cw_acd 2634 S 0.0 3.4 0
node 2574 S 0.0 3.3 0
forticron 2584 S 0.0 2.9 0
miglogd 2693 S 0.0 2.8 0
reportd 2604 S 0.0 2.5 0
httpsd 2573 S 0.0 2.4 0 
```

# Configuring a high CPU usage stitch

Similar to the previous example, an automation stitch can be created that runs a CLI script to collect debug information, and then email the results of the script to a specified email address when CPU usage threshold is exceeded (High CPU trigger). 

The following commands are recommended for collecting debug information, but they are not the only options. Other commands can be used. 

```txt
diagnose sys cmdb info  
diagnose sys vd list | grep fib  
diagnose sys top 5 20 2  
diagnose sys session full-stat  
diagnose sys session list | grep "<dirty\r>" -c 
```

get system performance status diagnose sys session full-stat diagnose hardware sysinfo memory diagnose sys cmdb info diagnose sys vd list | grep fib 

# Webhook action

The webhook automation stitch action makes HTTP and HTTPS requests to a specified server, with custom headers, bodies, ports, and methods. It can be used to leverage the ubiquity of HTML requests and APIs to integrate with other tools. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/aba8d5855d203714a8beb716963dcfa858d1059037dd578bb86d61f5047f89bb.jpg)


The URI and HTTP body can use parameters from logs or previous action results. Wrapping the parameter with $\%$ will replace the expression with the JSON value for the parameter, for example: %%results.source%% is the source property from the previous action. 

In this example, a specific log message (failed administrator log in attempt) triggers the FortiGate to send the contents of the log to a server. The server responds with a generic reply. This example assumes that the server is already configured and able to communicate with the FortiGate. 

# To configure the webhook automation stitch in the GUI:

1. Go to Security Fabric $>$ Automation and click Create New. 

2. Enter the stitch name (badLogin). 

3. Configure the trigger: 

a. Click Add Trigger. 

b. Click Create and select FortiOS Event Log. 

c. Enter the following: 

Name 

badLogin 

Event 

Admin login failed 

d. Click OK. 

e. Select the trigger in the list and click Apply. 

4. Configure the automation stitch action: 

a. Click Add Action. 

b. Click Create and select Webhook. 

c. Enter the following: 

Name 

Send Log To Server 

Protocol 

HTTP 

URL 

172.16.200.44 

Custom port 

Enable and enter 80 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/a5a6012047bb9763df1c54420d0a650b9c06f98680cdf0fcab4a6db5f73a292d.jpg)


d. Click OK. 

e. Select the action in the list and click Apply. 

5. Click OK. 

# To configure the webhook automation stitch in the CLI:

1. Create an automation trigger: 

```txt
config system automation-trigger edit "badLogin" set event-type event-log set logid 32002 next end 
```

2. Create the automation action: 

```txt
config system automation-action  
edit "Send Log To Server"  
set action-type webhook  
set url "172.16.200.44"  
set http-body "%log%"  
set port 80  
config http-headers  
edit 1  
set key "Header"  
set value "1st Action"  
next  
end 
```

```txt
next end 
```

3. Create the automation stitch: 

```tcl
config system automation-stitch  
edit "badLogin"  
set trigger "badLogin"  
config actions  
edit 1  
set action "Send Log To Server"  
set required enable  
next  
end  
next 
```

# To test the automation stitch:

1. Attempt to log in to the FortiGate with an incorrect username or password. 

2. On the server, check the log to see that its contents were sent by the FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/53b449cf160634021c2f792f25a4f14a125ed2abb127a3fb20d99367019fcf2f.jpg)


The body content is replaced with the log from the trigger. 

3. On the FortiGate, go to Log & Report $>$ System Events to confirm that the stitch was activated. 

4. Go to Security Fabric $>$ Automation to see the last time that the stitch was triggered. 

# Diagnose commands

# To enable log dumping:

```txt
# diagnose test application autod 1  
autod dumped total:1 logs, num of logids:1  
autod log dumping is enabled  
vdom:=root(0) logid:32002 len:408 log:  
date=2019-05-30 time=17:41:03 logid="0100032002" type="event" subtype="system" level="alert"  
vd="root" eventtime=1559263263858888451 tz=-0700" logdesc="Admin login failed" sn="0"  
user="admin" ui="http(10.6.30.254)" method="http" srcip=10.6.30.254 dstip=10.6.30.5 action="login"  
status="failed" reason="passwd INVALID" msg="Administrator admin login failed from http (10.6.30.254) because of invalid password"  
autod log dumping is disabled 
```

```txt
autod logs dumping summary:
    logid:32002 count:1
autod dumped total:1 logs, num of logids:1 
```


To show the automation settings:


diagnose test application autod 2   
csf: enabled root:yes   
total stitches activated: 2   
stitch: badLogin destinations: all trigger: badLogin local hit: 6 relayed to: 6 relayed from: 6 actions: Send Log To Server type:webhook interval:0 delay:0 required:no proto:0 method:0 port:80 ori: 172.16.200.44 http body: $\% \% \log \% \%$ headers: 0. Header:1st Action 


To show the automation statistics:


```txt
diagnose test application autod 3   
stitch: badLogin local hit: 1 relayed to: 1 relayed from: 1 last trigger:Wed Jul 10 12:14:14 2019 last relay:Wed Jul 10 12:14:14 2019 actions: Send Log To Server: done: 1 relayed to: 1 relayed from: 1 last trigger:Wed Jul 10 12:14:14 2019 last relay:Wed Jul 10 12:14:14 2019   
logid2stitch mapping: id:32002 local hit: 3 relayed to: 3 relayed from: 3 badLogin   
action runcfg&stats:   
total:55 cur:0 done:55 drop:0 email: flags:10 stats: total:4 cur:0 done:4 drop:0 fortixplorer-notification: 
```

```yaml
flags:1 stats: total:0 cur:0 done:0 drop:0 alert: flags:0 stats: total:0 cur:0 done:0 drop:0 disable-ssid: flags:7 stats: total:0 cur:0 done:0 drop:0 quarantine: flags:7 stats: total:0 cur:0 done:0 drop:0 quarantine-forticlient: flags:4 stats: total:0 cur:0 done:0 drop:0 quarantine-nsx: flags:4 stats: total:0 cur:0 done:0 drop:0 ban-ip: flags:7 stats: total:0 cur:0 done:0 drop:0 aws-lambda: flags:11 stats: total:21 cur:0 done:21 drop:0 webhook: flags:11 stats: total:6 cur:0 done:6 drop:0 cli-script: flags:10 stats: total:4 cur:0 done:4 drop:0 azure-function: flags:11 stats: total:0 cur:0 done:0 drop:0 google-cloud-function: flags:11 stats: total:0 cur:0 done:0 drop:0 alicloud-function: flags:11 stats: total:20 cur:0 done:20 drop:0 
```

# To enable debug output and turn on automation debug messages for about 30 minutes:

```python
# diagnose debug enable
# diagnose debug application autod -1
__auto_generate_generic_curl_request()-358: Generating generic automation CURL request for action (Send Log To Server).
__auto_generateeneric_curl_request()-406: Generic automation CURL request POST data for action (Send Log To Server):
date=2019-05-30 time=16:44:43 logid="0100032002" type="event" subtype="system" level="alert"
vd="root" eventtime=1559259884209355090 tz=-0700" logdesc="Admin login failed" sn="0"
user="admin" ui="http(10.6.30.254)" method="http" srcip=10.6.30.254 dstip=10.6.30.5 action="login"
status="failed" reason="passwd_INVALID" msg="Administrator admin login failed from http (10.6.30.254) because of invalid password" 
```

```txt
auto.Generic CURL_request_close()-512: Generic CURL request response body from http://172.16.200.44: { "UserID": 1, "id": 1, "title": "Test Response", "body": "ABCDEFGHIJKLMNOPQRSTUVWXYZ" } 
```

# Webhook action with Twilio for SMS text messages

The FortiGate automation stitch framework can be used to interact with third-party services with webhooks to perform various tasks. A webhook action to Twilio can be used to automate tasks that send alerts and information to administrators by SMS text messages. 

This topic includes two examples where the FortiGate uses webhooks to trigger Twilio to send SMS text messages to an administrator. 

l Example 1: using an SD-WAN health check to trigger a Twilio webhook action 

l Example 2: using an incoming webhook to trigger a Twilio webhook action 

# Prerequisites

l An active Twilio account with a virtual phone number that is able to send SMS text messages to the receiver in the desired region 

l A valid Twilio Account SID and Auth token for sending SMS text messages 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/90d48d73b912c24fb654c5099f7e432457c50f7d83486ee7c4bc178fb0ea1612.jpg)


These examples assume that the Twilio account is already configured. For more information, see Creating or Updating Resources with the POST Method in the Twilio documentation. 

# Example 1: using an SD-WAN health check to trigger a Twilio webhook action

In this example, an administrator wants to monitor the FortiGate’s SD-WAN health, particularly when a dead health check is reported. An automation stitch will trigger the alert based on an SD-WAN log event (log ID 0113022931, SD-WAN SLA information warning) and perform a webhook action to inform Twilio to send an SMS message. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/7b4f05993932690438e0d7eebde56f9456a3d304f5d7431ed5104cd811baa967.jpg)


# Sample SD-WAN log event

date=2023-01-13 time=10:39:26 eventtime=1673635167489361827 tz $=$ "-0800" logid="0113022931" type $=$ "event" subtype $=$ "sdwan" level $=$ "warning" vd="root" logdesc $=$ "SDWAN SLA information warning" eventtype $^ { \ast = }$ "Health Check" healthcheck $\mathbf { \varepsilon } =$ "Google" interface $=$ "VLAN1101" probeproto $=$ "ping" oldvalue $=$ "alive" newvalue="dead" msg $=$ "SD-WAN health-check member changed state." 

# To configure the automation stitch in the GUI:

1. Go to Security Fabric $>$ Automation and click Create New. 

2. Enter the stitch name (SD-WAN-HC-Down-SMS). 

3. Configure the FortiOS event log trigger: 

a. Click Add Trigger. 

b. Click Create and select FortiOS Event Log. 

c. Enter the following: 

<table><tr><td>Name</td><td>SD-WAN-HC-Down</td></tr><tr><td>Event</td><td>SDWAN SLA information warning</td></tr><tr><td>Field filter(s)</td><td>Set Field name to newvalue. 
Set Value to dead.</td></tr></table>

d. Click OK. 

e. Select the trigger in the list and click Apply. 

4. Configure the webhook action: 

a. Click Add Action. 

b. Click Create and select Webhook. 

c. Enter the following: 

<table><tr><td>Name</td><td>Twilio-SMS-HC</td></tr><tr><td>Protocol</td><td>HTTPS</td></tr><tr><td>URL</td><td>Enter the URL provided by Twilio for sending SMS messages using the POST method. The URL can be found in the cURL code sample in the following format: https://api.twilio.com/2010-04-01/Accounts/&lt;TwilioACCOUNT_SID&gt;/Messages.json.</td></tr><tr><td>Method</td><td>POST</td></tr><tr><td>HTTP body</td><td>Body=%log%%&amp;From=%2B1360x*****&amp;To=%2B1604*****This string for the body text includes the SD-WAN log message, and the Twilio from and to phone numbers.</td></tr><tr><td>HTTP header</td><td>Content-Type : application/x-www-form-urls-codedAuthorization : Basic &lt;Base64-encodedAuthentication_code&gt;</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/48f3eee7a3b810feca72f1c56c6c6e1ca4bb6e626165a58ba0d804a9114f552a.jpg)


d. Click OK. 

e. Select the action in the list and click Apply. 

5. Click OK to save the stitch. 

# To configure the automation stitch in the CLI:

1. Configure the automation trigger: 

```tcl
config system automation-trigger  
edit "SD-WAN-HC-Down"  
set event-type event-log  
set logid 22931  
config fields  
edit 1  
set name "newvalue"  
set value "dead"  
next  
end  
next 
```

2. Configure the automation action: 

```txt
config system automation-action  
edit "Twilio-SMS-HC"  
set action-type webhook  
set protocol https  
set url "api.twilio.com/2010-04- 
```

```txt
01/Accounts/*******/Messages.json" set http-body "Body=%log%&From=%2B1360*******&To=%2B1604*******" set port 443 config http-headers edit 1 set key "Content-Type" set value "application/x-ww-form-urls-encoded" next edit 2 set key "Authorization" set value "Basic****************" next end next end 
```

3. Configure the automation stitch: 

```txt
config system automation-stitch  
edit "SD-WAN-HC-Down-SMS"  
set trigger "SD-WAN-HC-Down"  
config actions  
edit 1  
set action "Twilio-SMS-HC"  
set required enable  
next  
end  
next 
```

# Verification:

1. Simulate an SD-WAN health check failure to trigger the automation stitch. 

2. Twilio sends an SMS message to the administrator. 

1360 10:51 a.m., Jan 13   
Sent from your Twilio trial account - date $= 2023$ -01-13 time $= 10$ :51:47 devis $=$ "FGVM04TM22000000" devise $\equiv$ "FGDocs" eventtime $= 1673635907719528539$ tz $=$ "-0800"logid $=$ "0113022931"type $=$ "event" subtype $=$ "sdwan" level $=$ "warning" vd $=$ "root" logdesc $=$ "SDWAN SLA information warning" eventtype $=$ "Health Check"healthcheck $=$ "Google" interface $=$ "VLAN1101" probeproto $=$ "ping" oldvalue $=$ "alive"newvalue $=$ "dead"msg $=$ "SD-WAN health-check member changed state." 

3. Go to Security Fabric $>$ Automation and locate the SD-WAN-HC-Down-SMS stitch. The Trigger Count value has increased by one. 

# System log after the stitch was triggered:

date=2023-01-13 time=10:51:47 eventtime=1673635907720476287 tz $=$ "-0800" logid="0100046600" type $=$ "event" subtype $=$ "system" level $\mathbf { \Psi } _ { \cdot } =$ "notice" vd="root" logdesc $=$ "Automation stitch triggered" stitch="SD-WAN-HC-Down-SMS" trigger $=$ "SD-WAN-HC-Down" stitchaction="Twilio-SMS-HC" from="log" msg="stitch:SD-WAN-HC-Down-SMS is triggered." 

# Example 2: using an incoming webhook to trigger a Twilio webhook action

In this example, an administrator wants to trigger an automation stitch remotely to retrieve the device uptime with an SMS text message. An incoming webhook will be used to send an HTTP POST request to trigger the event to occur. Subsequently, the FortiGate performs a CLI action followed by a webhook action to inform Twilio to send an SMS text message. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/06e53b2ac08cd8aff437741c115a04750605c0ccf4f4e04e288df0a87486d373.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/7dc3e1daca10b7a626c70c9e2e0b1ee7374384d29a268cfaa7b632b7a383a547.jpg)


A REST API administrator with write privileges must be configured to apply an API key to this incoming webhook. See REST API administrator on page 3430 for more information. 

# To configure the automation stitch in the GUI:

1. Go to Security Fabric $>$ Automation and click Create New. 

2. Enter the stitch name (Check-Uptime). 

3. Configure the incoming webhook trigger: 

a. Click Add Trigger. 

b. Click Create and select Incoming Webhook. 

c. Enter the trigger name (Check-Uptime-Webhook). 

d. Click OK. 

e. Select the trigger in the list and click Apply. 

4. Configure the CLI script action: 

a. Click Add Action. 

b. Click Create and select CLI Script. 

c. Enter the following: 

<table><tr><td>Name</td><td>Uptime</td></tr><tr><td>Script</td><td>get system performance status | grep Uptime</td></tr><tr><td>Administrator profile</td><td>Select a profile with REST API write privileges (prof_admin)</td></tr></table>

d. Click OK. 

e. Select the action in the list and click Apply. 

5. Configure the webhook action: 

a. Click Add Action. 

b. Click Create and select Webhook. 

c. Enter the following: 

<table><tr><td>Name</td><td>Twilio-SMS-Uptime</td></tr><tr><td>Protocol</td><td>HTTPS</td></tr><tr><td>URL</td><td>Enter the URL provided by Twilio for sending SMS messages using the POST method. The URL can be found in the cURL code sample in the following format: https://api.twilio.com/2010-04-01/Accounts/&lt;TwilioACCOUNT_SID&gt;/Messages.json.</td></tr><tr><td>Method</td><td>POST</td></tr><tr><td>HTTP body</td><td>Body=%results%&amp;From=%2B1360x*****&amp;To=%2B1604*****This string for the body text includes the results from the preceding CLI script action.</td></tr><tr><td>HTTP header</td><td>Content-Type: application/x-www-form-urls-encodedAuthorization: Basic&lt;Base64-encodedAuthentication_code&gt;</td></tr></table>

d. Click OK. 

e. Select the action in the list and click Apply. 

6. Click OK to save the stitch. 

# To configure the automation stitch in the CLI:

1. Configure the automation trigger: 

```powershell
config system automation-triggeredit "Check-Uptime-Webhook"set event-type incoming-webhooknextend 
```

2. Configure the automation actions: 

```txt
config system automation-action
edit "Uptime"
    set action-type cli-script
    set script "get system performance status | grep Uptime"
    set accprofile "prof_admin"
next
edit "Twilio-SMS-Uptime"
    set action-type webhook
    set protocol https
    set url "api.twilio.com/2010-04-
01/Accounts/*******/Messages.json"
    set http-body "Body=%results%&From=%2B1360*******&To=%2B1604*******"
    set port 443
    config http-headers 
```

```txt
edit 1 set key "Content-Type" set value "application/x-ww-form-urls-encoded" next edit 2 set key "Authorization" set value "Basic******************" next end next end 
```

3. Configure the automation stitch: 

```tcl
config system automation-stitch  
edit "Check-Uptime"  
set trigger "Check-Uptime-Webhook"  
config actions  
edit 1  
set action "Uptime"  
set required enable  
next  
edit 2  
set action "Twilio-SMS-Uptime"  
set required enable  
next  
end  
next 
```

# Verification:

1. From a command prompt, issue the sample cURL command as recommended by the Check-Uptime-Webhook incoming webhook: 

```shell
>curl -k -X POST -H "Authorization: Bearer <API_token>" --data {" 'srcip': '1.1.1.1', 'mac': '11:11:11:11:11:11', 'fctuid': ['**********']}" https://x.x.x.x/api/v2/monitor/system/automation-stitch/webhook/Check-Uptime-Webhook 
```

Response: 

```json
{
    "http_method":"POST",
    "status":"success",
    "http_status":200,
    "serial":"FGVM04TM20000000",
    "version":"v7.2.4",
    "build":1368
} 
```

2. This triggers the automation stitch on the FortiGate to send a HTTP POST request to Twilio. In response, Twilio sends an SMS text message to the recipient. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/a9eb2c67086a849cd9f62be3980e7c5f6f957e248c477a6aa914e39805b5957d.jpg)


3. From the Twilio dashboard, go to Messaging $>$ Overview and verify the Recent Messages section to confirm that the SMS text message was delivered. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/64d68a8bcf920c03644f4bc325f4a4c631327f8449767e2c3be86302312d5e57.jpg)


# To view automation stitch diagnostics:

```txt
diagnose debug enable   
# diagnose debug application autod -1 
```

```txt
2023-01-13 11:23:19 __actionCLI.script_open()-180: cli script action:Uptime is called. svc  
ctx:0x10b4d5c0  
accprof:prof_admin script:  
get system performance status | grep Uptime  
2023-01-13 11:23:19 0: get system performance status | grep Uptime  
2023-01-13 11:23:20 __cli.script_close()-115: cli script:  
autod.569  
output:  
****************# script name: autod.569CCCCCCCCCCCC  
=================================== #1, 2023-01-13 11:23:19=================================== 
```

```txt
FGDocs $ get system performance status | grep Uptime
Uptime: 49 days, 2 hours, 14 minutes
2023-01-13 11:23:20 0: config system auto-script
2023-01-13 11:23:20 0: delete "autod.569"
2023-01-13 11:23:20 0: end
2023-01-13 11:23:20 __action cli.script_close()-207: cli script action is done. script:
get system performance status | grep Uptime
output:
##### ###### # script name: autod.569 # #########
\( = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = =
FGDocs $ get system performance status | grep Uptime
Uptime: 49 days, 2 hours, 14 minutes
2023-01-13 11:23:20 auto_generate_generic curls_request()-443: Generating generic automation Curl
request for action (Twilio-SMS-Uptime).
2023-01-13 11:23:20 auto_generateeneric curls_request()-462: Formatting HTTP body with action
parameters.
2023-01-13 11:23:20 auto_generateeneric curls_request()-495: Generic automation Curl request POST
data for action (Twilio-SMS-Uptime):
Body=######### script name: autod.569 # ######### 
```

Although the final line in this debug output shows Failed to send curl request. http status code: 201, the HTTP status code 201 indicates that the request was successful and a response code was created. 

# Slack integration webhook

A webhook can be created to post messages and notifications to Slack. 

In this example, a configuration change triggers the FortiGate to post a message to Slack. 

# To create a webhook automation stitch for Slack integration in the GUI:

1. Create an incoming webhook in Slack. See Sending messages using Incoming Webhooks for more information. 

2. Go to Security Fabric $>$ Automation and click Create New. 

3. Enter the stitch name. 

4. Configure the trigger: 

a. Click Add Trigger. 

b. Select Configuration Change. 

c. Click Apply. 

5. Configure the action: 

a. Click Add Action. 

b. Click Create and select Webhook. 

c. Enter the following: 

<table><tr><td>Name</td><td>send to Slack</td></tr><tr><td>Protocol</td><td>HTTPS</td></tr><tr><td>URL</td><td>Enter the incoming webhook URL created in Slack</td></tr><tr><td>Custom port</td><td>Enable and enter 443</td></tr><tr><td>Method</td><td>POST</td></tr><tr><td>HTTP body</td><td>{&#x27;&quot;channel&quot;: &quot;#delivery&quot;, &quot;#username&quot;: &quot;#tleela&quot;, &quot;#text&quot;: &quot;#Configuration changed&quot;, &quot;#icon emoti&quot;: &quot;#:worried:&quot;</td></tr><tr><td>HTTP header</td><td>Content-type : application/json</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/54c33b764a4f96bdf22ccc17e1d904d74a9a5168e8d99b3ea7f3c83d0a972ff5.jpg)


d. Click OK. 

e. Select the action in the list and click Apply. 

6. Click OK. 

# To create a webhook automation stitch for Slack integration in the CLI:

1. Create an incoming webhook in Slack. See Sending messages using Incoming Webhooks for more information. 

2. Create the automation trigger: 

```txt
config system automation-triggeredit "Configuration Change"set event-type config-changenextend 
```

3. Create the automation action: 

```txt
config system automation-action
edit "send to Slack"
set action-type webhook
set protocol https
set url "hooks.slack.com/services/XXXXXX"
set http-body "#channel": "#delivery", "#username": "#tleela", "#text:"
	"Configuration changed", "#icon emoti": "#worried:"]
set port 443
config http-headers
edit 1
set key "Content-type"
set value "application/json"
next
end
next 
```

4. Create the automation stitch: 

```txt
config system automation-stitch  
edit "Slack"  
set trigger "Configuration Change"  
config actions  
edit 1  
set action "send to Slack"  
set required enable  
next  
end  
next 
```

# Microsoft Teams integration webhook

A webhook can be created to post messages and notifications to Microsoft Teams. 

In this example, a configuration change triggers the FortiGate to post a message to Teams. 

# To create a webhook automation stitch for Teams integration in the GUI:

1. Create an incoming webhook in Teams. See Create an incoming webhook for information. 

2. Go to Security Fabric $>$ Automation and click Create New. 

3. Enter the stitch name. 

4. Configure the trigger: 

a. Click Add Trigger. 

b. Select Configuration Change. 

c. Click Apply. 

5. Configure the action: 

a. Click Add Action. 

b. Click Create and select Webhook. 

c. Enter the following: 

<table><tr><td>Name</td><td>send to Teams</td></tr><tr><td>Protocol</td><td>HTTPS</td></tr><tr><td>URL</td><td>Enter the incoming webhook URL created in Teams</td></tr><tr><td>Custom port</td><td>Enable and enter 443</td></tr><tr><td>Method</td><td>POST</td></tr><tr><td>HTTP body</td><td>{{&quot;text&quot;: &quot;&quot; &lt;message to send&gt;}&quot;}</td></tr><tr><td>HTTP header</td><td>Content-type : application/json</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/477e89d1298de2c0ab6ab8c229a67e0536d179c45edc4931022ffc5fd0e116cc.jpg)


d. Click OK. 

e. Select the action in the list and click Apply. 

6. Click OK. 

# To create a webhook automation stitch for Teams integration in the CLI:

1. Create an incoming webhook in Teams. See Create an incoming webhook for information. 

2. Create the automation trigger: 

```txt
config system automation-trigger edit "Configuration Change" set event-type config-change next end 
```

3. Create the automation action: 

```tcl
config system automation-action
edit "send to Teams"
set action-type webhook
set protocol https
set url
"outlook.office.com/webhook/XXXXXXXXXX/IncomingWebhook/XXXXXXXXXX/XXXXXXXXXX"
set http-body "{\"text\":\"<message to send\"}"}
set port 443
config http-headers
edit 1
set key "Content-type"
set value "application/json"
next
end
next 
```

4. Create the automation stitch: 

```txt
config system automation-stitch  
edit "Teams"  
set trigger "Configuration Change"  
config actions  
edit 1  
set action "send to Teams"  
set required enable  
next  
end  
next 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/b05a513c310fec800a3093c08907df6aeaaaf4472a9448a6fe07e1911bad137b.jpg)


For information about more advanced messages that can be configured and sent to the Teams incoming webhook, see Sending messages to connectors and webhooks. 

# System actions

The system actions can be used to back up the configuration of the FortiGate, reboot the FortiGate, or shut down the FortiGate. 

These actions can occur even if the FortiGate is in conserve mode, and allows the automation stitch to bypass the CLI user confirmation prompts, which the CLI script action does not support. 

```txt
config system automation-action edit "Backup Config Disk" set action-type system-actions set system-action backup-config next edit "Reboot FortiGate" set action-type system-actions set system-action reboot next edit "Shutdown FortiGate" set action-type system-actions set system-action shutdown next end 
```

# Example

In this example, an automation stitch is created that uses the Conserve Mode trigger, a Backup Config Disk action to back up the configuration to the FortiGate's disk (see Configuration backups and reset on page 3952 for more details), and then a Reboot FortiGate action. There is a 120-second delay between the two actions. 

# To configure an automation stitch with system actions in the GUI:

1. Go to Security Fabric $>$ Automation, select the Stitch tab, and click Create New. 

2. Enter the name, system-action-stitch. 

3. Click Add Trigger. Select Conserve Mode and click Apply. 

4. Click Add Action. Select Backup Config Disk and click Apply. 

5. Click Add Action. Select Reboot FortiGate and click Apply. 

6. Click Add delay (between the actions). Enter 120 and click OK. 

Create New Automation Stitch 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/3090a7c090f7cc8603f834fade45a0e5546ffe8b7360058b7db9fe1900f53cad.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/14ac8bb5f140bfd439a623aceba5daebca12628c5acd9d653dc51952037e1789.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/3ea4f4b873803bb983e99dc1c3799991495e6285bc30be7b553c08b7aeec2740.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/19e14010f19ce58e422e918e5a96e7244cd8a128973ff64833e4e6b166ffde90.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/ce787777c8cc197a0ef08adff7897492a0e8b8b84fba8787d408a38d85c88df0.jpg)


Execute a CLI script based on CPU and memory thresholds £ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/29a25ebdee1b906a0226a5241f9ba0a01cd498894d5ee9d026fb6087854224ff.jpg)


Default automation stitches 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/7c0fc99f594b08c0791b58e59766c80d96094120482fa8bd8bef53fda202f24c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/68f53a98939c85d6d9dd04cceaf0ae87da6db79dd28c9cd5bc243a8d72be2afa.jpg)


Relevant Documentation 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/4e1caa2e38b6fad1642ad42468231113dc5de763484b4c06d240d424e36e3d5e.jpg)


Video Tutorials 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/f6c917e9e8196430706fddf575e56ba129acb70ff69399025756c767d238211e.jpg)


Automation for debug commands? 

See More 

# 7. Click OK.

# To configure an automation stitch with system actions in the CLI:

# 1. Configure the trigger:

```txt
config system automation-trigger edit "Conserve Mode" set event-type low-memory next end 
```

# 2. Configure the back up and reboot actions:

```txt
config system automation-action
edit "Backup Config Disk"
set description "Backup the configuration on disk."
set action-type system-actions
set system-action backup-config
next
edit "Reboot FortiGate"
set description "Reboot this FortiGate unit."
set action-type system-actions
set system-action reboot
set minimum-interval 300
next
end 
```

# 3. Configure the stitch:

```tcl
config system automation-stitch  
edit "system-action-stitch"  
set trigger "Conserve Mode"  
config actions  
edit 1  
set action "Backup Config Disk"  
set required enable  
next  
edit 2  
set action "Reboot FortiGate"  
set delay 120  
set required enable  
next  
end  
next 
```

# Verification

When the FortiGate enters conserve mode due to low memory, the automation stitch will be triggered and it will back up the configuration to the FortiGate disk, then reboot the FortiGate. 

# To confirm that the stitch was triggered in the GUI:

1. Go to Security Fabric $>$ Automation and select the Stitch tab. 

2. Verify the Last Triggered column. 

# To confirm that the stitch was triggered in the CLI:

```txt
# diagnose test application autod 3   
alert mail log count: 0   
stitch: system-action-stitch local hit: 1 relayed to: 0 relayed from: 0 last trigger:Thu Jun 23 11:31:25 2022 last relay: actions: Backup Config Disk: done: 1 relayed to: 0 relayed from: 0 last trigger:Thu Jun 23 11:31:25 2022 last relay: Reboot FortiGate: done: 0 relayed to: 0 relayed from: 0 last trigger:Thu Jun 23 11:31:25 2022 last relay:   
logid to stitch mapping: id:22011 local hit: 1 relayed hits: 0 system-action-stitch 
```

log category to stitch mapping: 

# To locate the backed up configuration in the GUI:

1. Click on the user name in the upper right-hand corner of the screen and select Configuration > Revisions. 

2. Click the $^ +$ in the table to expand and view more details. 

# To locate the backed up configuration in the CLI:

# execute revision list config 

Last Firmware Version: V0.0.0-build000-REL0 

1 2022-04-01 09:27:26 

daemon_admin 

V7.2.0-build1157-REL0 

Automatic backup (upgrade) 

2 2022-06-20 13:41:02 

daemon_admin 

V7.2.1-build1254-REL0 

Automatic backup (upgrade) 

3 2022-06-23 11:31:25 

daemon_admin 

V7.2.1-build1254-REL0 

Autod backup config by 

stitch: system-action-stitch 

# Public and private SDN connectors

Cloud SDN connectors provide integration and orchestration of Fortinet products with public and private cloud solutions. In a typical cloud environment, resources are dynamic and often provisioned and scaled on-demand. By using an SDN connector, you can ensure that changes to cloud environment attributes are automatically updated in the Security Fabric. 

To protect the East-West or North-South traffic in these environments, the FortiGate uses the SDN connector to sync the dynamic addresses that these volatile environments use. You can then configure the dynamic address objects as sources or destinations for firewall policies. When you make changes to cloud environment resources, such as moving them to a new location or assigning different IP addresses to them, you do not need to modify the policy in FortiOS, as the SDN connector syncs changes to the cloud address objects. 

These configurations consist of three primary steps: 

1. Configure the cloud SDN connector to connect your FortiGate and public or private cloud account. 

2. Create dynamic address objects to use the SDN connector. Use filters to sync only cloud address objects that you require. 

3. Apply the dynamic address objects to your firewall policy to protect your traffic. 

This chapter explores the steps in detail and describes how to connect to each currently supported cloud platform. This chapter does not discuss cloud account role-based or permission requirements. The respective cloud documents contain this information. 

The following external connectors are available in the Security Fabric: 

<table><tr><td>Category</td><td>Connector</td><td>Example configuration</td></tr><tr><td colspan="3">Public SDN</td></tr><tr><td></td><td>Amazon Web Services (AWS)</td><td>AWS SDN connector using access keys on page 4272</td></tr><tr><td></td><td>Microsoft Azure</td><td>Azure SDN connector using service principal on page 4277</td></tr><tr><td></td><td>Google Cloud Platform (GCP)</td><td>GCP SDN connector using service account on page 4292</td></tr><tr><td></td><td>Oracle Cloud Infrastructure (OCI)</td><td>OCI SDN connector using certificates on page 4323</td></tr><tr><td></td><td>IBM Cloud</td><td>IBM Cloud SDN connector using API keys on page 4294</td></tr><tr><td></td><td>AliCloud</td><td>AliCloud SDN connector using access key on page 4269</td></tr><tr><td colspan="3">Private SDN</td></tr><tr><td></td><td>Kubernetes</td><td>Kubernetes (K8s) SDN connectors on page 4297</td></tr><tr><td></td><td>VMware ESXi</td><td>VMware ESXi SDN connector using server credentials on page 4333</td></tr><tr><td></td><td>VMware NSX</td><td>VMware NSX-T Manager SDN connector using NSX-T Manager credentials on page 4335</td></tr><tr><td></td><td>OpenStack (Horizon)</td><td>OpenStack SDN connector using node credentials on page 4326</td></tr><tr><td></td><td>Application Centric Infrastructure (ACI)</td><td>Cisco ACI SDN connector using a standalone connector on page 4280</td></tr><tr><td></td><td>Nuage Virtualized Services Platform</td><td>Nuage SDN connector using server credentials on page 4318</td></tr><tr><td></td><td>Nutanix</td><td>Nutanix SDN connector using server credentials on page 4321</td></tr><tr><td></td><td>SAP</td><td>SAP SDN connector on page 4330</td></tr><tr><td colspan="3">Endpoint/Identity</td></tr><tr><td></td><td>FSSO Agent on Windows AD</td><td>Fortinet single sign-on agent on page 4347</td></tr><tr><td></td><td>Symantec Endpoint Protection</td><td>Symantec endpoint connector on page 4349</td></tr><tr><td></td><td>Poll Active Directory Server</td><td>Poll Active Directory server on page 4348</td></tr><tr><td></td><td>RADIUS Single Sign-On Agent</td><td>RADIUS single sign-on agent on page 4356</td></tr><tr><td></td><td>Exchange Server</td><td>Exchange Server connector on page 4360</td></tr><tr><td colspan="3">External Feeds</td></tr><tr><td></td><td>FortiGuard Category</td><td>External feeds on page 4364</td></tr><tr><td></td><td>IP Address</td><td>IP address external feed on page 4381</td></tr><tr><td></td><td>Domain Name</td><td>Domain name external feed on page 4384</td></tr><tr><td></td><td>MAC Address</td><td>MAC address external feed on page 4387</td></tr><tr><td></td><td>Malware Hash</td><td>Malware hash external feed on page 4389</td></tr><tr><td colspan="3">Generic Object Importer</td></tr><tr><td></td><td>Generic Address</td><td>Generic connector for importing addresses on page 4405</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/3fa895451e01d50447ae86091261314380bf2497855df28a08ede8d9f33da1d9.jpg)


If VDOMs are enabled, SDN and External Feeds connectors are in the global settings, and Endpoint/Identity connectors are per VDOM. 

# Getting started with public and private SDN connectors

You can use SDN connectors to connect your FortiGate to public and private cloud solutions. By using an SDN connector, you can ensure that changes to cloud environment attributes are automatically updated in the Security Fabric. You can use SDN connector address objects to create policies that provide dynamic access control based on cloud environment attribute changes. There is no need to manually reconfigure addresses and policies whenever changes to the cloud environment occur. 

There are four steps to creating and using an SDN connector: 

1. Gather the required information. The required information depends on which public or private cloud solution SDN connector you are configuring. 

2. Creating the SDN connector on page 4265 

3. Creating an SDN connector address on page 4266 

4. Adding the address to a firewall policy on page 4268 

The following provides general instructions for creating an SDN connector and using the dynamic address object in a firewall policy. For instructions for specific public and private cloud solutions, see the relevant topic in this guide. For advanced scenarios regarding SDN connectors, see the appropriate FortiOS 7.6 cloud platform guide. 

# Creating the SDN connector

# To create an SDN connector in the GUI:

1. Go to Security Fabric $>$ External Connectors. 

2. Click Create New. 

3. Click the desired public or private cloud. 

4. Enter the Name, Status, and Update Interval for the connector. 

5. Enter previously collected information for the connector as needed. 

6. Click OK. 

# To create an SDN connector in the CLI:

```txt
config system sdn-connector edit <name> set status {enable | disable} set type {connector type} ... set update-interval <integer> next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/985616cbc1e9b5a0e7744481fb7727e0530a79e8ecc51060347b09d2217e7909.jpg)


The available CLI commands vary depending on the selected SDN connector type. 

# Creating an SDN connector address

You can use an SDN connector address in the following ways: 

l As the source or destination address for firewall policies. 

l To automatically update changes to addresses in the public or private cloud environment, based on specified filters. 

l To automatically apply changes to firewall policies that use the address, based on specified filters. 

# To create an SDN connector address in the GUI:

1. Go to Policy & Objects $>$ Addresses and select Address. 

2. Click Create new. 

3. Configure the address: 

a. Set the Type to Dynamic. 

b. From the Sub Type dropdown list, select Fabric Connector Address. 

c. From the SDN Connector dropdown list, select the desired SDN connector. 

d. From the Filter dropdown list, configure the desired filter. The filters available depend on the selected SDN connector type. The SDN connector automatically populates and updates IP addresses only for instances that satisfy the filter requirements. In this example, the address will automatically populate and update IP addresses only for AliCloud instances that belong to the specified security group: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/ab654a19d63723a60cc3d9e4504bec427420059e6c50842ed6e703931b14221b.jpg)


You can set filtering conditions using multiple entries with AND ("&") or OR ("|"). When both AND and OR are specified, AND is interpreted first, then OR. 

e. Configure other settings as desired. 

f. Click OK. 

4. Ensure that the SDN connector resolves dynamic firewall IP addresses as configured: 

a. Go to Policy & Objects $>$ Addresses and select Address. 

b. Hover over the address that you created to see a list of IP addresses for instances that satisfy the filter that you configured. In this case, the IP addresses of instances that belong to the specified security group display: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/6ef97a67d1d5536759c7a738f356cd288756b7f8e9e21ed852e30b3f4c2fc2a5.jpg)


# To create an SDN connector address in the CLI:

1. Create the address: 

```txt
config firewall address
edit <name>
    set type dynamic
    set sdn <sdn connector>
    set visibility enable
    set associated-interface <interface_name>
    set color <integer>
    ...
    set comment <comment>
    config tagging
        edit <name>
            set category <string>
            set tags <strings>
        next 
```

```txt
end next end 
```

2. Ensure that the SDN connector resolves dynamic firewall IP addresses as configured by running show. The following shows example output: 

```txt
config firewall address  
edit"ali-address-security"  
set type dynamic  
config list  
edit "10.0.0.16"  
next  
edit "10.0.0.17"  
next  
edit "10.0.20.20"  
next  
end  
...  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/b45b6db3071c46cc6fb42dcce2b2958072e3f6e4f120cc5bfde19c694412cb1c.jpg)


The available CLI commands vary depending on the selected SDN connector type. 

# Adding the address to a firewall policy

You can use an SDN connector address as the source or destination address in a policy. 

# To add the address to a firewall policy in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Click Create New. 

3. Use the SDN connector address as the source or destination address. 

4. Configure the remaining settings as needed. 

5. Click OK. 

# To add the address to a firewall policy in the CLI:

```tcl
config firewall policy  
edit0  
set name <name>  
set srcintf <port_name>  
set dstintf <port_name>  
set srcaddr <firewall_address>  
set dstaddr <firewall_address>  
set action accept 
```

```txt
set schedule <schedule> set service <service> next end 
```

# Connector tooltips

In Security Fabric $>$ External Connectors, hover over an SDN connector to view a tooltip that shows basic configuration information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/cd43a0c5e1ddbaa7dbaaa6ef6dca09727eaa0e54bf4e94ed75e0e6cfff6dcd83.jpg)


Three buttons provide additional information: 

<table><tr><td>Button</td><td>Information</td></tr><tr><td>View Connector Objects</td><td>Connector&#x27;s dynamic objects, such as filters and instances.</td></tr><tr><td>View Policies</td><td>List of policies that use the dynamic addresses from the connector.</td></tr><tr><td>View Automation Rules</td><td>List of automation actions that use the connector.</td></tr></table>

# AliCloud SDN connector using access key

FortiOS automatically updates dynamic addresses for AliCloud using an AliCloud SDN connector, including mapping the following attributes from AliCloud instances to dynamic address groups in FortiOS: 

l ImageId 

l InstanceId 

l SecurityGroupId 

l VpcId 

l VSwitchId 

l TagKey 

l TagValue 

# To configure AliCloud SDN connector using the GUI:

1. Configure the AliCloud SDN connector: 

a. Go to Security Fabric $>$ External Connectors. 

b. Click Create New, and select AliCloud. 

c. Configure as shown, substituting the access key, secret, and region ID for your deployment. The update interval is in seconds. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/0f7448e0e9d34937bff80c4e1baec4f6a35a99eb7ecc572bf1e99a7b717a2dfb.jpg)


2. Create a dynamic firewall address for the configured AliCloud SDN connector: 

a. Go to Policy & Objects $>$ Addresses and select Address. 

b. Click Create new. 

c. Configure the address as shown, selecting the desired filter in the Filter dropdown list. In this example, the address will automatically populate and update IP addresses only for AliCloud instances that belong to the specified security group: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/cf834505ffd531e84d0f042b45db1757623df8c67fce5d3a2ebb420fec657ab0.jpg)


3. Ensure that the AliCloud SDN connector resolves dynamic firewall IP addresses: 

a. Go to Policy & Objects $>$ Addresses and select Address. 

b. Hover over the address created in step 2 to see a list of IP addresses for instances that belong to the security group configured in step 2: 

<table><tr><td colspan="3">Create New Edit Clone Delete Search</td></tr><tr><td>Name</td><td colspan="2">Type</td></tr><tr><td>FIREWALL_AUTH</td><td>ali-address-security resolves to:</td><td></td></tr><tr><td rowspan="2">SSLVPN_TUNNEL</td><td>10.0.0.16</td><td></td></tr><tr><td>10.0.0.17</td><td></td></tr><tr><td>ali-address-OR</td><td>10.0.0.20</td><td>nector Address (ACS)</td></tr><tr><td>ali-address-security</td><td colspan="2">Fabric Connector Address (ACS)</td></tr></table>

# To configure AliCloud SDN connector using CLI commands:

# 1. Configure the AliCloud SDN connector:

```txt
config system sdn-connector  
edit "ali1"  
set type acs  
set access-key "LTAIKmERWEuEOChg"  
set secret-key xxxxxx  
set region "us-west-1"  
set update-interval 30  
next  
end 
```

2. Create a dynamic firewall address for the configured AliCloud SDN connector with the supported AliCloud filter. In this example, the AliCloud SDN Connector will automatically populate and update IP addresses only for instances that belong to the specified security group: 

config firewalladdress edit"ali-address-security" set type dynamic set sdn "ali1" set filter"SecuritygroupId $\equiv$ sg-rj9bp5ax5kwy3gqdizqb" next   
end 

3. Confirm that the AliCloud SDN connector resolves dynamic firewall IP addresses using the configured filter: 

config firewalladdress edit"ali-address-security" set type dynamic set sdn "ali1" set filter"SecuritygroupId $\equiv$ sg-rj9bp5ax5kwy3gqdizqb" config list edit "10.0.0.16" next edit "10.0.0.17" next edit "10.0.0.20" next end 

```txt
next end 
```

# AWS SDN connector using access keys

FortiOS automatically updates dynamic addresses for AWS using an AWS SDN connector, including mapping attributes from AWS instances to dynamic address groups in FortiOS. 

Configuring the SDN connector using the GUI, then checking the configuration using the CLI is recommended. 

# To configure an AWS SDN connector using the GUI:

1. Configure the AWS SDN connector: 

a. Go to Security Fabric $>$ External Connectors. 

b. Click Create New, and select Amazon Web Services (AWS). 

c. In the Access key ID field, enter the key created in the AWS management portal. 

d. In the Secret access key field, enter the secret access key accompanying the above access key. 

e. In the Region name field, enter the region name. Refer to AWS service endpoints for the desired region name. 

f. If desired, enable VPC ID. In the VPC ID field, enter the VPC ID within the specified region you desire to cover with the SDN connector. 

g. Click OK. 

2. Check the configuration using the CLI: 

```shell
config system sdn-connector
edit "&lt;connector-name&gt;"
show 
```

The output resembles the following: 

```txt
config system sdn-connector edit "&lt;connector-name&gt;" set access-key"&lt;&lt;example-access-key&gt;" set secret-key ENC&lt;&lt;example-secret-key&gt; set region"us-west-2" set vpc-id "vpc-e1e4b587" set update-interval 1 next end 
```

If you see that the SDN connector is disabled in Security Fabric $>$ External Connectors in the GUI, run the following commands to enable the SDN connector: 

```txt
diagnose debug application awsd -1  
diagnose debug enable 
```

The output may display an error like the following: 

```txt
FGT # awsd sdn connector AWS_SDN prepare to update  
awsd sdn connector AWS_SDN start updating  
aws curl response err, 403  
&lt;/?xml version="1.0" encoding="UTF-8"?&gt;  
&lt;/Response&gt; &lt;/Errors&gt; &lt;/Error&gt; &lt;/Code&gt; UnauthorizedOperation&gt; /Code&gt; &lt;/M  
message&gt; You are not authorized to perform this  
operation.&lt;/Message&gt; &lt;/Error&gt; &lt;/Errors&gt; &lt;/RequestID&gt; 8403cc11-b185-41da-  
ad6d-23bb4db7d00a&lt;/RequestID&gt; &lt;/Response&gt;  
awsd curl failed 403  
awsd sdn connector AWS_SDN failed to get instance list  
aws curl response err, 403  
{"Message":"User: arn:aws:iam::956224459807:user/jcarcavallo is not authorized to perform:  
eks:ListClusters on resource: arn:aws:eks:us-east-1:956224459807:cluster/*"}  
awsd sdn connector AWS_SDN get EKS cluster list failed  
awsd sdn connector AWS_SDN list EKS cluster failed  
awsd sdn connector AWS_SDN start updating IP addresses  
awsd sdn connector AWS_SDN finish updating IP addresses  
awsd reap child pid: 569 
```

In this case, you must configure power user access for the current administrator in the AWS management console: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/944590d80790a3aa5df2442836c7e968c80ba3b44d7ef7f1b257db8e9c709bd2.jpg)


After configuring power user access, run the following commands: 

```txt
diagnose debug application awsd -1  
diagnose debug enable 
```

The output should display without error, as follows: 

```txt
FGT # AWSD: update sdn connector AWS_SDN status to enabled  
awsd sdn connector AWS_SDN prepare to update  
awsd sdn connector AWS_SDN start updating  
awsd get ec2 instance info successfully  
awsd sdn connector AWS_SDN start updating IP addresses  
awsd sdn connector AWS_SDN finish updating IP addresses  
awsd reap child pid: 893 
```

The AWS connector is now enabled. 

3. Create a dynamic firewall address for the configured AWS SDN connector: 

a. Go to Policy & Objects $>$ Addresses. 

b. Click Create New, then select Address. 

c. From the Type dropdown list, select Dynamic. 

d. From the Sub Type dropdown list, select Fabric Connector Address. 

e. From the SDN Connector dropdown list, select the AWS connector that you created. 

f. In the Filter field, add the desired filters. The following filters are supported: 

<table><tr><td>Description</td><td>Key</td><td>Example value</td></tr><tr><td>Architecture</td><td>architecture</td><td>x86</td></tr><tr><td>Autoscaling group</td><td>AutoScaleGroup</td><td>10703c-4f731e90-fortigate-payg-auto-scaling-group</td></tr><tr><td>AZ</td><td>placementavailabilityzone</td><td>us-east-1a</td></tr><tr><td>Endpoint DNS name</td><td>EndpointDNSName</td><td>vpce-06795...This filter spports the following ENI IP address types:API gateway private endpointVPC endpoint for data API for AuroraAWS PrivateLink for S3VPC endpoints for Lamdba</td></tr><tr><td>Group name</td><td>placement.groupname</td><td></td></tr><tr><td>Image ID</td><td>imageld</td><td>ami-123456</td></tr><tr><td>Instance ID</td><td>instanceld</td><td>i-12345678</td></tr><tr><td>Instance type</td><td>instanceType</td><td>t2.micro</td></tr><tr><td>Key name</td><td>keyName</td><td></td></tr><tr><td>Kubernetes (K8s) cluster</td><td>k8s_cluster</td><td></td></tr><tr><td>K8s label and its name</td><td>k8s_label.Name</td><td></td></tr><tr><td>K8s namespace</td><td>k8s namespace</td><td></td></tr><tr><td>K8s node name</td><td>k8s_nodename</td><td></td></tr><tr><td>K8s pod name</td><td>k8s podname</td><td></td></tr><tr><td>K8s region</td><td>k8s_region</td><td></td></tr><tr><td>K8s service name</td><td>k8s服务水平name</td><td></td></tr><tr><td>K8s zone</td><td>k8s-zone</td><td></td></tr><tr><td>Private DNS name</td><td>privateDnsName</td><td>ip-172-31-10-211.us-west-2compute(internal</td></tr><tr><td>Public DNS name</td><td>publicDnsName</td><td>ec2-54-202-168-254.us-west-2.compute.amazon.com</td></tr><tr><td>Security group ID</td><td>SecurityGroupId</td><td></td></tr><tr><td>Subnet ID</td><td>subnetId</td><td>sub-123456</td></tr><tr><td>Tag and its name. This key supports a maximum of eight tags.</td><td>tag.Name</td><td></td></tr><tr><td>Tenancy placement</td><td>placement. tenancy</td><td></td></tr><tr><td>VPC ID</td><td>Vpclid</td><td></td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/4d0e70c9d905db5cdb17a04f60a5482f3ee24df36821ee369a2449658b5f5ebf.jpg)


4. Ensure that the AWS SDN connector resolves dynamic firewall IP addresses: 

a. Go to Policy & Objects $>$ Addresses. 

b. Hover over the address that you created to see a list of IP addresses for instances that belong to the configured security group. The following is an example for a public SDN address type: 

<table><tr><td colspan="2">Name</td><td>Type</td><td>Details</td><td>Interface</td><td>Visibility</td><td>Ref.</td></tr><tr><td colspan="2">FABRIC_DEVICE</td><td>Subnet</td><td>0.0.0.0/0</td><td></td><td>Visible</td><td>0</td></tr><tr><td>FiWARE</td><td>aws-ec2 resolves to:</td><td>RESS</td><td>0.0.0.0/0</td><td></td><td>Hidden</td><td>0</td></tr><tr><td rowspan="2">SSLVPN</td><td>34.222.246.198</td><td rowspan="2">IP Range</td><td rowspan="2">10.212.134.200 - 10.212.134.210</td><td rowspan="2">SSL-VPN tunnel interface (ssl.root)</td><td rowspan="2">Visible</td><td rowspan="2">2</td></tr><tr><td>54.188.139.177</td></tr><tr><td>all</td><td>54.218.229.229</td><td>Subnet</td><td>0.0.0.0/0</td><td></td><td>Visible</td><td>0</td></tr><tr><td colspan="2">aws-ec2</td><td>Fabric Connector Address (AWS)</td><td></td><td></td><td>Visible</td><td>1</td></tr></table>

The following is an example for a private SDN address type: 

<table><tr><td colspan="2">Name</td><td>Type</td><td>Details</td><td>Interface</td><td>Visibility</td><td>Ref.</td></tr><tr><td colspan="2">FABRIC_DEVICE</td><td>Subnet</td><td>0.0.0.0/0</td><td></td><td>Visible</td><td>0</td></tr><tr><td rowspan="2">FIREWA</td><td>aws-eks1 resolves to:</td><td>Subnet</td><td>0.0.0.0/0</td><td></td><td>Hidden</td><td>0</td></tr><tr><td>ESS</td><td rowspan="3">IP Range</td><td rowspan="3">10.212.134.200 - 10.212.134.210</td><td rowspan="3">SSL-VPN tunnel interface (ssl.root)</td><td rowspan="3">Visible</td><td rowspan="3">2</td></tr><tr><td rowspan="2">SSLVPN</td><td>192.168.114.197</td></tr><tr><td>192.168.167.20</td></tr><tr><td rowspan="2">all</td><td>192.168.180.72</td><td rowspan="2">Subnet</td><td rowspan="2">0.0.0.0/0</td><td rowspan="2"></td><td rowspan="2">Visible</td><td rowspan="2">0</td></tr><tr><td>192.168.181.186</td></tr><tr><td>aws-ec2</td><td>192.168.210.107</td><td>Fabric Connector Address (AWS)</td><td></td><td></td><td>Visible</td><td>1</td></tr><tr><td colspan="2">aws-eks1</td><td>Fabric Connector Address (AWS)</td><td></td><td></td><td>Visible</td><td>1</td></tr></table>

# To configure AWS SDN connector using CLI commands:

1. Configure the AWS connector: 

```txt
config system sdn-connector edit "&lt;connector-name&gt;" set access-key "&lt;example-access-key&gt;" set secret-key ENC &lt;example-secret-key&gt; set region "us-west-2" set vpc-id "vpc-e1e4b587" set update-interval 1 next end 
```

2. Create a dynamic firewall address for the configured AWS SDN connector with the supported filter: 

config firewalladdress edit"aws-ec2" set type dynamic set sdn"&lt;connector-name&gt;" set filter"SecuritygroupId $\equiv$ sg-05f4749cf84267548" set sdn-addr-type public next edit"aws-eks1" set type dynamic set sdn"&lt;connector-name&gt;" set filter "K8S Region $\equiv$ us-west-2" next end 

3. Confirm that the AWS SDN connector resolves dynamic firewall IP addresses using the configured filter: 

config firewalladdress   
edit"aws-ec2"   
set type dynamic   
set sdn"&lt;connector-name&gt;   
set filter"SecurityGroupId $\equiv$ sg-05f4749cf84267548"   
set sdn-addr-type public   
config list edit "34.222.246.198" next edit "54.188.139.177" next edit "54.218.229.229" next end   
next   
edit"aws-eks1"   
set type dynamic   
set sdn"&lt;connector-name&gt;   
set filter"K8S Region $\equiv$ us-west-2" config list 

```txt
edit "192.168.114.197"  
next  
edit "192.168.167.20"  
next  
edit "192.168.180.72"  
next  
edit "192.168.181.186"  
next  
edit "192.168.210.107"  
next  
end  
next  
end 
```

# To add an EC2 instance to test automatic address population:

1. Assume that you want to boot up another instance with an IP address of 34.222.246.178, which is currently stopped. This instance belongs to the security group that the aws-ec2 address is filtering for. In the AWS management portal, start the instance. 

2. Verify that the instance is running. 

3. At this point, running show again shows the SDN connector has automatically populated and added the 34.222.246.178 instance: 

config firewalladdress edit"aws-ec2" set type dynamic set sdn"&lt;connector-name&gt;" set filter"SecurityGroupId $\equiv$ sg-05f4749cf84267548" set sdn-addr-type public config list edit "34.222.246.198" next edit "54.188.139.177" next edit "54.218.229.229" next edit "34.222.246.178" next end next end 

Therefore, administrators do not need to add this instance to the address manually. When you apply a firewall policy to this address, the policy automatically covers 34.222.246.178. 

# Azure SDN connector using service principal

FortiOS automatically updates dynamic addresses for Azure using Azure SDN connector, including mapping attributes from Azure instances to dynamic address groups in FortiOS. 

# To configure the Azure SDN connector using service principal:

# 1. Create an Azure SDN connector:

a. Go to Security Fabric $>$ External Connectors and click Create New. 

b. Select Microsoft Azure. 

c. Configure the connector. See Azure SDN connector service principal configuration requirements: 

New External Connector 

Public SDN 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/a9fbdfa6ff464d187f60364ad1323bbfe4ae5e97732c2f0b49304577670a8217.jpg)


Microsoft Azure 

Connector Settings 

Name 

Status 

Update interval 

azure1 

Enabled 

Use Default 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/ffa414cdfcbd2ecf1b4237d5736af22a2ee47bbd49d5d5614bf290d459480731.jpg)


Disabled 

ItSpecify 

Azure Connector 

Server region 

Directory D ③ 

Application ID ① 

Client secret 

Global 

Cancel 

d. Click OK. 

# 2. Create a dynamic firewall address for the Azure connector.

a. Go to Policy & Objects $>$ Addresses and select Address. 

b. Click Create new. 

c. From the Type dropdown list, select Dynamic. 

d. From the Sub Type dropdown list, select Fabric Connector Address. 

e. From the SDN Connector dropdown list, select the Azure SDN connector. 

f. In the Filter field, add filters as desired. The Azure SDN connector supports the following filters: 

l $v m = < V M$ name> 

l securitygroup=<nsg id> 

l vnet=<VNet id> 

l subnet=<subnet id> 

l vms $S = < V M$ scale set> 

l tag.<key> $=$ <value> 

l servicetag=<value> 

l tag.<key> $=$ <value> 

# g. Click OK.

h. Hover the cursor over the address name to see the dynamic IP addresses that the connector resolves. 

# Configuring SDN connector proxy via FortiManager

FortiOS Azure SDN connector API calls can be relayed through a FortiManager proxy. FortiManager 7.6 supports this feature. This is recommended for large-scale deployments. 

# To configure Azure SDN connector relay through FortiManager support:

1. Configure the FortiManager: 

a. Provision an FMG_VM64_AZURE 7.6 instance in Azure. See Creating a FortiManager-VM. 

b. License the FortiManager instance. See Connecting to FortiManager. 

c. In FortiManager, go to System Settings $>$ Administrators. 

d. Create a new administrator or edit an existing one. 

e. For JSON API Access, select Read-Write. 

f. Configure other fields as desired, then click OK. 

2. Provision a FGT_VM64_AZURE pay as you go instance in Azure. 

3. Configure the FortiManager proxy in the CLI: 

```txt
config system sdn-proxy edit "FMGproxy" set type fortimanager set server "fmg.labs.ca" set server-port 443 set username "admin" set password "--=redacted=-" next end 
```

4. Configure two SDN connectors: 

```txt
config system sdn-connector  
edit "FMG-proxy"  
set type azure  
set proxy "FMG-proxy"  
set use-metadata-iam disable  
set tenant-id "<tenant ID>"  
set client-id "<client ID>"  
set client-secret "--=redacted=-"  
set subscription-id "<subscription ID>"  
set resource-group "<resource group>"  
next  
end  
config firewall address  
edit "FMG-proxy"  
set type dynamic  
set sdn "FMG-proxy"  
set filter "Vnet=VNET0"  
set sdn-addr-type all  
next  
end 
```

```txt
config system sdn-connector  
edit "AZURE"  
set type azure  
set use-metadata-iam disable  
set tenant-id "<tenant ID>"  
set client-id "<client ID>"  
set client-secret "--=redacted=-"  
set subscription-id "<subscription ID>"  
set resource-group "<resource group>"  
next  
end  
config firewall address  
edit "AZURE"  
set type dynamic  
set sdn "AZURE"  
set filter "Vnet=VNET0"  
set sdn-addr-type all  
next  
end 
```

5. Go to Security Fabric $>$ External Connectors and confirm that the connectors were created. 

6. Compare the resolved IP address list between the FMG_proxy and AZURE connectors and verify that the list is complete. 

# Cisco ACI SDN connector using a standalone connector

You can use Cisco ACI (Application Centric Infrastructure) SDN connectors in dynamic firewall addresses. 

The Fortinet SDN Connector for Cisco ACI and Nuage Networks is a standalone connector that connects to SDN controllers within Cisco ACI and Nuage Networks. You must configure a connection to the Fortinet SDN connector in FortiOS to query the dynamic addresses. 

# To configure a Cisco ACI connector in the GUI:

1. Create the Cisco ACI SDN connector: 

a. Go to Security Fabric $>$ External Connectors and click Create New. 

b. In the Private SDN section, click Application Centric Infrastructure (ACI). 

c. In the Cisco ACI Connector section, for Type, select FortiSDN Connector and configure the remaining settings as needed. 

# d. Click OK.

New External Connector 

Private SDN 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/db43177bc8760a0b64202b947d58af6ef62bfedbfc528db9e81f7acf8b8ead79.jpg)


Application 

Centric 

Infrastructure 

(ACI) 

Connector Settings 

Name 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/b38664a7b467798b884c80263c1f14abc342a8a893ba264d83531b4b0145f610.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/7dff95f81429a52de36e633775ec03ad9ab4e896d109f9b2aef04c1e60b95839.jpg)


Status 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/6c91dc36c8139e637cdfaeb2cdff45dcf1d96248e68501bff7cd430e5d512c76.jpg)


Disabled 

Cisco ACl Connector 

Type 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/e4692c3e067deb08491b7ff9515c0446284c36de4ead8d349db4edb2f5e02b12.jpg)


Direct Connection 

IP 

172.18.64.31 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/86307251a47f98e8bfd6e06778f06879f7728aa26490844bbcef059985ec9f93.jpg)


Port 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/b9ada42f6aa5efd90b42cf73433b0df03af903b9e7502cae297e208171badf57.jpg)


Specify 

Username 

admin 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/27de61f7d4a80e46af0d1c86bf9d43a6b8c08de04f06ab59b3a1eadaf44436b2.jpg)


OK 

Cancel 

2. Create the dynamic firewall address for the connector: 

a. Go to Policy & Objects $>$ Addresses and select Address. 

b. Click Create new. 

c. Configure the following settings: 

i. For Type, select Dynamic. 

ii. For Sub Type, select Fabric Connector Address. 

iii. For SDN Connector, select the first ACI connector. 

iv. Configure the remaining settings as needed. 

# d. Click OK.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/c4f5f0feec34f540a9a92da76ce19ef4ee5e9bbe30bb511af67906a6b1519b35.jpg)


# To verify the dynamic firewall IPs are resolved by the SDN connector in the GUI:

1. Go to Policy & Objects $>$ Addresses and select Address. 

2. In the address table, hover over the address to view which IPs it resolves to. 

# To configure a Cisco ACI connector in the CLI:

1. Create the SDN connector: 

```txt
config system sdn-connector  
edit "aci1"  
set type aci  
set server "172.18.64.31"  
set username "admin"  
set password xxxx xxxx  
next  
end 
```

2. Create the dynamic firewall address for the connector: 

```txt
config firewalladdress edit"aci-address1" set type dynamic set sdn "aci1" set color 17 set tenant"Wqdai-ten" set epg-name"EPG-in" set sdn-tag"fffff" next end 
```

# To verify the dynamic firewall IPs are resolved by the SDN connector in the CLI:

```txt
diagnose firewalldynamictlist   
Listalldynamicaddresses: aci1.aci.wqdai-ten.EPG-in.fffff:ID(171) ADDR(192.168.100.20) 
```

# Import IPv6 addresses from an APIC controller

IPv6 addresses can be imported from an APIC controller. The ACI direct connection SDN connectors support the Tenant, Application, Epg, Tag, and Esg filters. 

In the following example, an APIC controller with IPv6 addresses is configured. The IPv6 addresses are then imported to the FortiGate through an ACI direct connection SDN connector. 

# To import IPv6 addresses from an APIC controller in the CLI:

1. Configure the external APIC controller with IPv6 addresses configured in the subnets. 

2. In the FortiGate, configure the ACI direct connection SDN connector to connector to the APIC controller: 

```txt
config system sdn-connector  
edit "aci_direct_van"  
set type aci-direct  
set verify-certificate disable  
set server-list "10.10.8.35"  
set username "admin"  
set password xxxxxx  
next  
end 
```

3. Confirm that the SDN connector status is up: 

```txt
diagnose sys sdn status aci_direct_van  
SDN Connector Type Status  
aci_direct_van aci-direct Up 
```

4. Create an IPv6 dynamic firewall address associated with the SDN connector and define specific filters to filter out needed addresses: 

config firewall address6 edit"aci_direct_v6_epg_1" set type dynamic set sdn "aci_direct_van" set filter"Epg $\coloneqq$ *lzou\*" next edit"aci_direct_v6_tenant_1" set type dynamic set sdn "aci_direct_van" set filter"Tenant=1zou-v6" next edit"aci_direct_v6_app_1" set type dynamic set sdn "aci_direct_van" set filter"Application $\coloneqq$ *ap\*" next edit"aci_direct_v6_tag_1" set type dynamic set sdn "aci_direct_van" set filter"tag.lzou-app-key=1zou-app-val" next edit"aci_direct_v6-esg_1" set type dynamic set sdn "aci_direct_van" set filter"Esg=1zou-esg\*" 

```txt
next end 
```

5. Review the resolved IPv6 addresses that were saved in the IPv6 firewall address configuration: 

show firewalladdress6   
configfirewalladdress6   
...... edit"aci_direct_v6_epg_1" set type dynamic set sdn "aci_direct_van" set filter "Epg $\equiv$ *1zou*" config list edit "fd00:0:0:1::111" next edit "fd00:0:0:2::222" next end next edit "aci_direct_v6_tenant_1" set type dynamic set sdn "aci_direct_van" set filter "Tenant=1zou-v6" config list edit "fd00:0:0:1::111" next edit "fd00:0:0:2::222" next end next edit "aci_direct_v6_app_1" set type dynamic set sdn "aci_direct_van" set filter "Application $\equiv$ *ap*" config list edit "2001:db8:3333:4444:cccc:dddd:eeee:ffff" next edit "2001:db8:85a3::8a2e:370:1122" next end next edit "aci_direct_v6_tag_1" set type dynamic set sdn "aci_direct_van" set filter "tag.lzou-app-key=1zou-app-val" config list edit "fd00:0:0:1::111" next end next edit "aci_direct_v6-esg_1" set type dynamic 

```txt
set sdn "aci_direct_van"  
set filter "Esg=1zou-esg*"  
config list  
edit "fd00:0:0:1::111"  
next  
end  
next 
```

# To import IPv6 addresses from an APIC controller in the GUI:

1. Configure the external APIC controller with IPv6 addresses configured in the subnets. 

2. In the FortiGate, configure the ACI direct connection SDN connector to connector to the APIC controller: 

a. Go to Security Fabric $>$ External Connectors. 

b. Click Create New. 

c. Select the SDN type. 

d. Enter a Name. 

e. Set the Type to Direct Connection. 

f. Enter the IP address. 

g. Configure other fields, as needed. 

h. Click OK. 

New External Connector 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/226143164bc547b998d91a6ed2529cecf197a254ae63f47900d2990954289b85.jpg)


3. Confirm that the SDN connector status is up in the CLI: 

```txt
diagnose sys sdn status aci_direct_van  
SDN Connector Type Status  
aci-direct-van aci-direct Up 
```

4. Create an IPv6 dynamic firewall address associated with the SDN connector: 

a. Go to Policy & Objects $>$ Addresses. 

b. Select the IPv6 Address tab. 

c. Click Create New. 

d. Enter a Name. 

e. Set the Type to IPv6 Fabric Connector Address. 

f. Select the SDN Connector previously created. 

g. Set the Filter selection to filter out needed addresses. 

h. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/e8617112daa500ea31727732232969a87e77bf58ed58ad5662bcd729d3fddd60.jpg)


5. Review the resolved IPv6 addresses that were saved in the IPv6 firewall address configuration: 

a. Go to Policy & Objects $>$ Addresses. 

b. Select the IPv6 Address tab. 

c. Edit the new address. 

d. Click View Matched Addresses. A list is displayed of resolved IPv6 addresses. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/8fcbe4367535fdf1ee06c291f65172ff4761fc0adea1a7071aa30ebfb2c2cc2e.jpg)


# Retrieve IPv6 dynamic addresses from Cisco ACI SDN connector

IPv6 dynamic addresses can be retrieved from Cisco ACI SDN connectors. IPv6 addresses imported from Cisco ACI to the Fortinet SDN Connector VM can be imported into the FortiGate as IPv6 dynamic addresses. The Fortinet SDN Connector VM must be running version 1.1.10 or later. 

```txt
config firewall1address6 edit <name> set type dynamic set sdn <ACIconnector> next   
end 
```

The following example assumes the Fortinet SDN Connector VM has already connected to Cisco ACI and learned the IPv6 addresses. See Configuring the SDN Connector in the Cisco ACI Administration Guide for more information. The Dynamic Address List values for the DN with the filter tn-Fortinet/ap-ApplicationProfile/epg-App1 is used in this example. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/3e79292f57c67342db446a9d43fb53a0f7807cebd2cc74c6bba32cd2c173114a.jpg)


# To configure the Cisco ACI connector and dynamic address:

1. Configure the Cisco ACI SDN connector: 

```txt
config system sdn-connector  
edit "aci_64.115_115"  
set type aci  
set server-list "10.6.30.115"  
set server-port 5671  
set username "admin"  
set password xxxx xxxx  
next  
end 
```

2. Verify that the SDN connector status is up: 

```txt
diagnose sys sdn status "aci_64.115_115" SDN Connector Type Status aci_64.115_115 aci Up 
```

3. Configure the IPv6 dynamic firewall address (filters for tenant and endpoint group are used in this example): 

```txt
config firewall1address6 edit"aci-add6-App1" set type dynamic set sdn "aci_64.115_115" set color 17 set tenant "Fortinet" set epg-name "App1" next   
end 
```

4. Verify the list of resolved IPv6 addresses: 

```txt
diagnose firewall dynamic6 list "aci-add6-App1"  
aci_64.115_115.aci.Fortinet.App1.*: ID(220)  
ADDR(2001:cafe:654e:7d1:df4a:5f7c:3ab2:361a)  
ADDR(2001:cafe:da3:69c3:4136:eb69:90ea:9481)  
ADDR(2001:cafe:b9a7:793a:abc4:9c29:385b:6e11)  
ADDR(2001:cafe:1880:e8d5:21af:4837:854:603c)  
ADDR(2001:cafe:f00f:8d5b:f4f9:ab2c:98fe:32c0) 
```

# ClearPass endpoint connector via FortiManager

ClearPass Policy Manager (CPPM) is a network access system that can send information about authenticated users to third party systems, such as a FortiGate or FortiManager. 

In this example, communications are established between CPPM and FortiManager, and then the FortiManager forwards information to a managed FortiGate. On the FortiGate, the user information can be used in firewall policies and added to FSSO dynamic addresses. 

# Configure the FortiManager

Establish communications between FortiManager and CPPM so that FortiManager can synchronize CPPM user groups. See Creating a ClearPass connector in the FortiManager Administration Guide. 

# Edit ClearPass Connector

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/e921423bd6821a4cb2408fbb877bac9788d76f45af7478e7f9833745140faa14.jpg)


Apply & Refresh 

FortiManager forwards the group information to managed FortiGates. 

# Adding CPPM FSSO user groups to a local user group

# To add CPPM user groups to a local user group in the GUI:

1. On the FortiGate, go to User & Authentication $>$ User Groups. 

2. Click Create New. 

3. Enter a name for the group and set Type to Fortinet Single Sign-On (FSSO). 

4. Click the Members field, and add one or more FSSO groups. 

FSSO groups can come from multiple sources; CPPM FSSO groups are prefixed with cp_ and are listed under the FortiManager heading. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/719d8b164c7806574dff7b0dccb66b54d60cf2ca06bea85ffa9f6a8786945442.jpg)


5. Click OK. 

# To add CPPM user groups to a local user group in the CLI:

```ruby
config user group
edit fsso-group
set group-type fsso-service
set member "cp_test_[Employee]" "cp_test_FSSORULE"
next
end 
```

# Using the local FSSO user group in a firewall policy

# To add the local FSSO user group to a firewall policy in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Create a new policy, or edit an existing one. 

3. Click in the Source field and add the fsso-group user group. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/842c62a316c84b38d7deb99721078d60912f8f583e48980dbad0bde152ac6794.jpg)


CPPM user groups can also be added directly to the policy. 

4. Click OK. 

# To add the local FSSO user group to a firewall policy in the CLI:

```tcl
config firewall policy  
edit 1  
set name "pol1"  
set srcintf "port2"  
set dstintf "port3"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set logtraffic all  
set groups "fsso-group" 
```

```txt
set nat enable next end 
```

# Verification

To verify that a user was added to the FSSO list on the FortiGate: 

1. Log on to the client and authenticate with CPPM. 

After successful authentication, the user is added to the FSSO list on the FortiGate. 

2. On the FortiGate, go to Dashboard $>$ Assets & Identities and look at the Firewall Users widget to verify that the user was added. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/cad93b60ff177f7c46fe09d702e53ba764e6479e4aeb86e6116a8b0b2d7b5eff.jpg)


The user group cp_test_FSSOROLE is listed separately because the user is a member of that group on the CPPM. 

# To verify that traffic can pass the firewall:

1. Log on to the client and browse to an external website. 

2. On the FortiGate, go to Dashboard $>$ FortiView Sources. 

3. Double-click on the user and select the Destinations tab to verify that traffic is being passed by the firewall. 

# To verify the user address groups:

```tcl
show user adgrp
config user adgrp
edit "cp_test_FSSOROLE"
set server-name "FortiManager"
next
edit "cp_test_[AirGroup v1]"
set server-name "FortiManager"
next
edit "cp_test_[AirGroup v2"]
set server-name "FortiManager"
next
edit "cp_test_[Aruba TACACS read-only Admin]"
set server-name "FortiManager"
next
edit "cp_test_[Aruba TACACS root Admin]"
set server-name "FortiManager"
next
edit "cp_test_[BYOD Operator]"
set server-name "FortiManager"
next
edit "cp_test_[Contractor]"
set server-name "FortiManager" 
```

```txt
set server-name "FortiManager"  
next  
edit "cp_test_[Device Registration]"  
set server-name "FortiManager"  
next  
...  
edit "CN=group1,OU=Testing,DC=Fortinet-FSSO,DC=COM"  
set server-name "Local FSSO Agent" <------ !!!>  
next  
end 
```

# GCP SDN connector using service account

FortiOS automatically updates dynamic addresses for GCP using a GCP SDN connector, including mapping attributes from GCP instances to dynamic address groups in FortiOS. 

# To configure GCP connector using the GUI:

1. In FortiOS, go to Security Fabric $>$ External Connectors. 

2. Click Create New, and select Google Cloud Platform (GCP). 

Note you can create only one SDN Connector per connector type. For example, you can create one entry for GCP. 

3. Configure the connector as follows: 

a. Project name: Enter the name of the GCP project. The VMs whose IP addresses you want to populate should be running within this project. 

b. Service account email: Enter the email address associated with the service account that will call APIs to the GCP project specified above. 

c. Private key: Enter the private key statement as shown in the text box. For details, see Creating a GCP service account. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/eafe2d1befd1e56b527e4c62e2e95dba448992c83c571947ce8c77c5d193b182.jpg)


Once the connector is successfully configured, a green indicator appears at the bottom right corner. If the indicator is red, the connector is not working. See Troubleshooting GCP SDN Connector. 

4. Create a dynamic firewall address for the configured GCP SDN connector: 

a. Go to Policy & Objects $>$ Addresses and select Address. 

b. Click Create new. 

c. Configure the address: 

i. Name: Enter the desired name. 

ii. Type: Select Dynamic. 

iii. Fabric Connector Type: Select Google Cloud Platform (GCP). 

iv. Filter: The SDN connector automatically populates and updates only instances that match this filtering condition. Currently GCP supports the following filters: 

l id=<instance id> : This matches an VM instance ID. 

l name $=$ <instance name> : This matches a VM instance name. 

l zone=<gcp zones> : This matches a zone name. 

l network $=$ <gcp network name> : This matches a network name. 

l subnet=<gcp subnet name> : This matches a subnet name. 

l tag=<gcp network tags> : This matches a network tag. 

l label.<gcp label key>=<gcp label value> : This matches a free form GCP label key and its value. 

In the example, the filter is set as 'network $\mathbf { \varepsilon } =$ default & zone=us-central-1f’. This configuration populates all IP addresses that belong to the default network in the zone uscentral-1f. 

You can set filtering conditions using multiple entries with AND ("&") or OR ("|"). When both AND and OR are specified, AND is interpreted first, then OR. 

Note that wildcards (such as the asterisk) are not allowed in filter values. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/6b80670194efed4500531f2b8b1cb6abe6459b87e9b75044120cbd180a48d0be.jpg)


# v. Click OK.

The address has been created. Wait for a few minutes before the setting takes effect. You will know that the address is in effect when the exclamation mark disappears from the address entry. When you hover over the address, you can see the list of populated IP addresses. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/ff7041f4e93260b0004c07044c3e29a1b333d6ba635bea2f6d060aa3c0cce303.jpg)


If the exclamation mark does not disappear, check the address settings. 

# IBM Cloud SDN connector using API keys

FortiOS can automatically update dynamic addresses for IBM Cloud using an SDN connector. For information on creating and managing the API key, see the IBM Cloud documentation. 

In 7.6.6, you do not need to specify the generation of IBM Compute Generation. 

# To configure an IBM Cloud SDN connector using the GUI:

1. Create an SDN connector: 

a. Go to Security Fabric $>$ External Connectors. 

b. Click Create New, then select IBM Cloud. 

c. In the Name field, enter the desired connector name. 

d. For Status, select Enabled. 

e. For Update interval, configure the desired update interval for dynamic object updates. 

f. From the Region dropdown list, select the IBM Cloud region. 

g. In the API key field, enter the IBM Cloud API key. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/cb8f7e026622834850d64e337541d898afe1d47fd290367a1b4976711034fe55.jpg)


h. Click OK. 

2. Create dynamic firewall addresses for the configured connector: 

a. Go to Policy & Objects $>$ Addresses and select Address. 

b. Click Create new. 

c. From the Type dropdown list, select Dynamic. 

d. From the Sub Type dropdown list, select Fabric Connector Address. 

e. From the SDN Connector dropdown list, select the IBM SDN connector. 

f. In the Filter field, add the desired filters. The following filters are supported: 

```txt
- <Instanceld>
- <InstanceName>
- <Imageld>
- <ImageName>
- <Architecture>
- <Profile>
- <Vpc>
- <Zone>
- <Subnet>
- <ResourceGroup> 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/dcee7821e019dce845b1d2655efdb4d6440c335e51bd7e6b32b2ce154c6e1a2d.jpg)


g. Click OK. 

3. Ensure that the connector resolves dynamic firewall IP addresses: 

a. Go to Policy & Objects $>$ Addresses. 

b. Hover over the addresses created in step 2 to see a list of IP addresses that the connector has resolved: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/82d23352b866596484e648d53cc754717ebf56d2b1c5a18196364feef9068b6b.jpg)


# To configure an IBM Cloud SDN connector using the CLI:

1. Create SDN connector: 

```txt
config system sdn-connector  
edit "ibm"  
set status enable  
set type ibm  
set api-key xxxxxx  
set ibm-region us-south  
set update-interval 60  
next  
end 
```

2. Create dynamic firewall addresses for the configured connector: 

config firewalladdress edit"ibm_add" set type dynamic set sdn "ibm" set color 19 set filter "Vpc $\equiv$ alex-vpc1" next   
end 

3. Ensure that the connector resolves dynamic firewall IP addresses: 

```txt
show firewalladdressibm_add   
configfirewalladdress edit"ibm_gen1_add" set uuid 586841c4-7f46-51ea-dc66-dbf840af03d3 
```

set type dynamic   
set sdn "ibm"   
set color 19   
set filter "Vpc $\equiv$ alex-vpc1"   
config list edit "10.240.0.49" next edit "10.240.0.75" next edit "169.61.227.88" next edit "52.117.170.31" next end   
next   
end 

# Kubernetes (K8s) SDN connectors

The following topics provide information about configuring Kubernetes SDN connectors: 

l AliCloud Kubernetes SDN connector using access key on page 4297 

l EKS SDN connector using access key on page 4300 

l Azure Kubernetes (AKS) SDN connector using client secret on page 4302 

l GCP Kubernetes (GKE) SDN connector using service account on page 4305 

l Oracle Kubernetes (OKE) SDN connector using certificates on page 4308 

l Private cloud K8s SDN connector using secret token on page 4311 

l Multus CNI for Kubernetes connectors on page 4314 

# AliCloud Kubernetes SDN connector using access key

When an AliCloud SDN connector is configured, dynamic address objects can support Kubernetes filters based on cluster, service, node, pod, and more. 

The following address filters can be applied: 

l K8S_Cluster 

l K8S_Namespace 

l K8S_ServiceName 

l K8S_NodeName 

l K8S_PodName 

l K8S_Region 

l K8S_Zone 

l K8S_Label 

# To configure an AliCloud SDN connector with a Kubernetes filter in the GUI:

1. Configure the AliCloud SDN connector: 

a. Go to Security Fabric $>$ External Connectors. 

b. Click Create New, and select AliCloud. 

c. Configure the settings as needed and click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/eed99511c293018a46793876db1c7c644f8636d20fd9e9bc4171fdd3ec416719.jpg)


2. Create a dynamic firewall address with the supported Kubernetes filter: 

a. Go to Policy & Objects $>$ Addresses and select Address. 

b. Click Create new and enter a name. 

c. Configure the following settings: 

i. For Type, select Dynamic. 

ii. For Sub Type, select Fabric Connector Address. 

iii. For SDN Connector, select the connector created in step 1. 

iv. For SDN address type, select Private. 

v. For Filter, select K8S_Cluster=zhmcluster. 

d. Click OK. 

The corresponding IP addresses are dynamically updated and resolved after applying the Kubernetes filter. 

3. Confirm that the AliCloud SDN connector resolves dynamic firewall IP addresses using the configured filter: 

a. Go to Policy & Objects $>$ Addresses and select Address. 

b. In the address table, hover over the address created in step 2 to view which IPs it resolves to: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/a175898e80018cb9c136e40d15b94c5c93e290071d3b1c05de7f9585e3227a22.jpg)


# To configure an AliCloud SDN connector with a Kubernetes filter in the CLI:

1. Configure the AliCloud SDN connector: 

```txt
config system sdn-connector  
edit "ali1"  
set type alicloud  
set access-key "***********"  
set secret-key xxxxxxxx  
set region "us-west-1"  
next  
end 
```

2. Create a dynamic firewall address with the supported Kubernetes filter: 

```txt
config firewalladdress edit"ali_add1" set type dynamic set sdn "ali1" set color 10 set filter "K8S_Cluster=zhmcluster1" next end 
```

3. Confirm that the AliCloud SDN connector resolves dynamic firewall IP addresses using the configured filter: 

```txt
config firewalladdress edit"ali_add1" show configfirewall address edit"ali_add1" set uuid c48e4f00-5435-51eb-0547-aced5cf80f1f set type dynamic 
```

```batch
set sdn "ali1"   
set color 10   
set filter "K8S_Cluster=zhmcluster1"   
config list edit "10.0.0.28" next edit "10.0.0.29" next edit "10.0.0.30" next end next end next next 
```

# EKS SDN connector using access key

AWS SDN connectors support dynamic address groups based on AWS Kubernetes (EKS) filters. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/1644c9b48b2ce7a1acbdf51e3abcbe570ba52100f419131872d2e0d0b0f9f104.jpg)


If there is an authorization issue with the dynamic address resolution of Kubernetes (K8s) IP addresses and/or the K8s dynamic addresses fail to display, confirm that you have set the correct Identity & Access Management permissions or role assignments. For more information, see How do I provide access to other IAM users and roles after cluster creation in Amazon EKS?. 

# To enable an AWS SDN connector to fetch IP addresses from EKS:

1. Go to Security Fabric $>$ External Connectors. Click Create New, then select Amazon Web Services (AWS). Configure the SDN connector as desired. See AWS SDN connector using access keys on page 4272. 

Edit External Connector 

Public SDN 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/90c027decaaae140d28fe4fa02d700286c582848fbbc06aa31b18434798aba42.jpg)


Name 

AWS access key ID 

AWS secret access key 

AWS region name 

AWS VPC ID 

Update interval 

Status 

AKIAIJNKE75ANVN5AEQA 

us-west-2 

Use Default 

Change 

2. Go to Policies & Objects $>$ Addresses and select Address. 

3. Click Create new to create a dynamic firewall address for the configured SDN connector using the supported K8s filter. 

4. From the Type dropdown list, select Dynamic. 

5. From the Sub Type dropdown list, select Fabric Connector Address. 

6. From the SDN Connector dropdown list, select the desired SDN connector. 

7. In the Filter field, add the desired filters. The following filters are supported: 

<table><tr><td>Filter</td><td>Description</td></tr><tr><td>k8s_cluster</td><td>Name of K8s cluster.</td></tr><tr><td>k8s namespace</td><td>Namespace of a K8s service or pod.</td></tr><tr><td>k8s_svcname</td><td>Name of a K8s service.</td></tr><tr><td>k8s_nodename</td><td>Name of a K8s node.</td></tr><tr><td>k8s-zone</td><td>Zone of a K8s node.</td></tr><tr><td>k8s_region</td><td>Region of a Kubernetes node.</td></tr><tr><td>k8s podname</td><td>Name of a Kubernetes pod.</td></tr><tr><td>k8s_label.xxx</td><td>Name of label of a Kubernetes resource (cluster/service/node/pod).</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/d90529a1e2ea090eabc5af86b90678704f490de8351f32d82dfb37802af9cda2.jpg)


8. Configure the rest of the settings, then click OK. 

9. Ensure that the SDN connector resolves the dynamic firewall address IP addresses by going to Policy & Objects $>$ Addresses and hovering over the newly created address. 

<table><tr><td colspan="2">+ Create New ▼ Edit ▼ Clone ▼ Delete ▼ Search</td><td></td></tr><tr><td>Name</td><td>Type</td><td></td></tr><tr><td>aws-k8s-and</td><td>Fabric Connector Address (AWS)</td><td></td></tr><tr><td>aws-k8s-or</td><td>Fabric Connector Address (AWS)</td><td></td></tr><tr><td>aws-label</td><td>Fabric Connector Address (AWS)</td><td></td></tr><tr><td>aws-nan</td><td rowspan="3">aws-pod resolves to: 
· 192.168.114.197</td><td>Fabric Connector Address (AWS)</td></tr><tr><td>aws-nod</td><td>Fabric Connector Address (AWS)</td></tr><tr><td>aws-pod</td><td>Fabric Connector Address (AWS)</td></tr></table>

# To configure an EKS SDN connector through the CLI:

1. Configure the SDN connector: 

```txt
config system sdn-connector  
edit "aws1"  
set type aws  
set access-key "AKIAIJNKE75ANVN5AEQA"  
set secret-key xxxxxx  
set region "us-west-2"  
set update-interval 30  
next  
end 
```

2. Create a dynamic firewall address for the SDN connector with a supported Kubernetes filter: 

config firewalladdress edit"aws-pod" set type dynamic set sdn "aws1" set filter "K8S_PodName $\equiv$ aws-node-g6zhx" next   
end 

The SDN connector resolves the dynamic firewall address IP address: 

config firewalladdress edit"aws-pod" set type dynamic set sdn "aws1" set filter "K8S_PodName $\equiv$ aws-node-g6zhx" config list edit"192.168.114.197" next end next   
end 

# Azure Kubernetes (AKS) SDN connector using client secret

Azure SDN connectors support dynamic address groups based on Azure Kubernetes (AKS) filters. 

# To enable an Azure SDN connector to fetch IP addresses from Azure Kubernetes:

1. Configure the Azure SDN connector: 

a. Go to Security Fabric $>$ External Connectors. 

b. Click Create New, and select Azure. 

c. Configure as shown substituting the region, tenant and client IDs, and client secret for your deployment. See Azure SDN connector service principal configuration requirements. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/9055d93d04d86fa8b2c515e67bd47aedc3c0ad4f51fa810a1cb1a9f665ef30a8.jpg)


2. Create a dynamic firewall address for the configured K8s SDN connector: 

a. Go to Policy & Objects $>$ Addresses and select Address. 

b. Click Create new. 

c. From the Type dropdown list, select Dynamic. 

d. From the Sub Type dropdown list, select Fabric Connector Address. 

e. From the SDN Connector dropdown list, select the desired SDN connector. 

f. In the Filter field, add the desired filter. The following filters are supported: 

<table><tr><td>Filter</td><td>Description</td></tr><tr><td>k8s_cluster</td><td>Name of Kubernetes cluster.</td></tr><tr><td>k8s namespace</td><td>Namespace of a Kubernetes service or pod.</td></tr><tr><td>k8s_svcname</td><td>Name of a Kubernetes service.</td></tr><tr><td>k8s_nodename</td><td>Name of a Kubernetes node.</td></tr><tr><td>k8s-zone</td><td>Zone of a Kubernetes node.</td></tr><tr><td>k8s_region</td><td>Region of a Kubernetes node.</td></tr><tr><td>k8s_podname</td><td>Name of a Kubernetes pod.</td></tr><tr><td>k8s_label.xxx</td><td>Name of label of a Kubernetes resource (cluster/service/node/pod).</td></tr></table>

In this example, the address is configured to automatically populate and update IP addresses only for instances that belong to the zhmKC cluster: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/accaaa1d4381dbcc988d1514aeba2ece4a0c70780eb56e8d7e36b0e2d9806853.jpg)


3. Ensure that the K8s SDN connector resolves dynamic firewall IP addresses: 

a. Go to Policy & Objects $>$ Addresses. 

b. Hover over the address created in step 2 to see a list of IP addresses for instances that belong to the zhmKC cluster as configured in step 2: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/17ec4e6abe998f7afe7bb0583e0d132ce14d8b67f6f87bd5fe4d2ca0995d8ed2.jpg)


# To configure an Azure Kubernetes SDN connector through the CLI:

1. Configure the SDN connector: 

```txt
config system sdn-connector  
edit "azure1"  
set type azure  
set tenant-id "942b80cd-1b14-42a1-8DCF-4b21dece61ba"  
set client-id "14dbd5c5-307e-4ea4-8133-68738141feb1"  
set client-secret xxxxxx  
set update-interval 30  
next  
end 
```

2. Create a dynamic firewall address for the SDN connector with a supported Kubernetes filter. In this example, the address will automatically populate and update IP addresses only for instances that belong to the zhmKC cluster: 

config firewall1address edit"az-k8s-cluster" set type dynamic set sdn "azure1" set filter "K8S_Cluster $\equiv$ zhmKC" next   
end 

3. Confirm that the Azure SDN connector resolves dynamic firewall IP addresses using the configured filter: 

config firewalladdress edit"az-k8s-cluster" set type dynamic set sdn "azure1" set filter "K8S_Cluster $\equiv$ zhmKC" config list edit "10.240.0.4" next edit "10.240.0.5" next edit "10.244.0.10" next end next end 

# GCP Kubernetes (GKE) SDN connector using service account

Google Cloud Platform (GCP) SDN connectors support dynamic address groups based on GCP Kubernetes Engine (GKE) filters. 

# To enable a GCP SDN connector to fetch IP addresses from GKE:

1. Go to Security Fabric $>$ External Connectors, and configure an SDN connector for GCP. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/56c9df73a7e98a66975ad67e683583c090409a8100ab739113bae480db04cef1.jpg)


2. Go to Policies & Objects $>$ Addresses and create a dynamic firewall address for the configured SDN connector using the supported Kubernetes filter. 

3. To filter out the Kubernetes IP addresses, select the address filter or filters. The following filters are supported: 

<table><tr><td>Filter</td><td>Description</td></tr><tr><td>k8s_cluster</td><td>Name of Kubernetes cluster.</td></tr><tr><td>k8s namespace</td><td>Namespace of a Kubernetes service or pod.</td></tr><tr><td>k8s_svcname</td><td>Name of a Kubernetes service.</td></tr><tr><td>k8s_nodename</td><td>Name of a Kubernetes node.</td></tr><tr><td>k8s-zone</td><td>Zone of a Kubernetes node.</td></tr><tr><td>k8s_region</td><td>Region of a Kubernetes node.</td></tr><tr><td>k8s_podname</td><td>Name of a Kubernetes pod.</td></tr><tr><td>k8s_label.xxx</td><td>Name of label of a Kubernetes resource (cluster/service/node/Pod).</td></tr></table>

In this example, the GCP SDN connector will automatically populate and update IP addresses only for instances that belong to the zhm-kc3 cluster: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/f572d6523365b83486e58ef9aa4a75cfc7653eadff139592456bd23ed7eb89a1.jpg)


4. Configure the rest of the settings, then click OK. 

The dynamic firewall address IP is resolved by the SDN connector. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/70a0313847d93131326016a47b07c6c0a40742eaadfd54136306acb74d0e72df.jpg)


# To configure a GCP Kubernetes SDN connector through the CLI:

1. Configure an SDN connector for Kubernetes: 

```txt
config system sdn-connector  
edit "gcp1"  
set type gcp  
set gcp-project "dev-project-001-166400"  
set service-account "966517025500-compute@developer.gserviceaccount.com"  
set update-interval 30  
next  
end 
```

2. Create a dynamic firewall address for the SDN connector with a supported Kubernetes filter: 

config firewall1address edit"gcc-k8s-cluster" set type dynamic set sdn "gcp1" set filter "K8S_Cluster $\equiv$ zhm-kc3" next   
end 

The dynamic firewall address IP is resolved by the SDN connector: 

config firewall1address edit"gcc-k8s-cluster" set type dynamic set sdn "gcp1" set filter "K8S_Cluster $\equiv$ zhm-kc3" config list edit "10.0.2.4" next edit "10.0.2.7" next edit "10.28.0.13" next end next end 

# Oracle Kubernetes (OKE) SDN connector using certificates

OCI SDN connectors support dynamic address groups based on Oracle Kubernetes (OKE) filters. 

# To enable an OCI SDN connector to fetch IP addresses from Oracle Kubernetes:

1. Configure the OCI SDN connector: 

a. Go to Security Fabric $>$ External Connectors. 

b. Click Create New, and select Oracle Cloud Infrastructure (OCI). 

c. Configure as shown substituting the region, tenant and client IDs, and client secret for your deployment. The update interval is in seconds. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/673a0fe619915271e7ae803e27b3d8d3e32db899e5ecbc9b5f18c742b36c027b.jpg)


2. Create dynamic firewall addresses for the configured SDN connector with supported Kubernetes filter: 

a. Go to Policy & Objects $>$ Addresses and select Address. 

b. Click Create new. 

c. In the Filter field, select the desired filters. The following filters are supported: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/ba03d0338915c736d878493a7ca333a9176ce04db1be6199c221326d4ef8672f.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/debaa39bd7bad5e9b16393995e4a6b395909142610fef731c4db75573fda25fd.jpg)


3. Confirm that the SDN connector resolves dynamic firewall IP addresses: 

a. Go to Policy & Objects $>$ Addresses. 

b. Hover over the address created in step 2 to see a list of IP addresses for instances: 

<table><tr><td colspan="2">Name</td><td>Type</td><td>Details</td><td>Interface</td><td>Visibility</td><td>Ref</td></tr><tr><td colspan="2">SSLVPN,TUNNEL_ADDR1</td><td>IP Range</td><td>10.212.134.200 - 10.212.134.210</td><td>SSL-VPN tunnel interface (ssl.root)</td><td>Visible</td><td>1</td></tr><tr><td colspan="2">all-address-security</td><td>Fabric Connector Address (ALICLOUD)</td><td></td><td></td><td>Visible</td><td>0</td></tr><tr><td colspan="2">all-address-vpc</td><td>Fabric Connector Address (ALICLOUD)</td><td></td><td></td><td>Visible</td><td>0</td></tr><tr><td colspan="2">all</td><td>Subnet</td><td>0.0.0.0/0</td><td></td><td>Visible</td><td>0</td></tr><tr><td colspan="2">gmail.com</td><td>FQDN</td><td>gmail.com</td><td></td><td>Visible</td><td>0</td></tr><tr><td colspan="2">k8s_and</td><td>Fabric Connector Address (OCI)</td><td></td><td></td><td>Visible</td><td>0</td></tr><tr><td>k8s_cluster</td><td>k8s_nodename resolves to:</td><td>FPC Connector Address (OCI)</td><td></td><td></td><td>Visible</td><td>0</td></tr><tr><td rowspan="2">k8s_compartm</td><td>• 10.0.32.2</td><td rowspan="2">FPC Connector Address (OCI)</td><td rowspan="2"></td><td rowspan="2"></td><td rowspan="2">Visible</td><td rowspan="2">0</td></tr><tr><td>• 10.244.2.2</td></tr><tr><td rowspan="2">k8s_label</td><td>• 10.244.2.3</td><td rowspan="2">FPC Connector Address (OCI)</td><td rowspan="2"></td><td rowspan="2"></td><td rowspan="2">Visible</td><td rowspan="2">0</td></tr><tr><td>• 10.244.2.4</td></tr><tr><td>k8s_namepac</td><td>• 10.244.2.5</td><td>FPC Connector Address (OCI)</td><td></td><td></td><td>Visible</td><td>0</td></tr><tr><td colspan="2">k8s_nodename</td><td>Fabric Connector Address (OCI)</td><td></td><td></td><td>Visible</td><td>0</td></tr><tr><td colspan="2">k8s_or</td><td>Fabric Connector Address (OCI)</td><td></td><td></td><td>Visible</td><td>0</td></tr><tr><td colspan="2">k8s_podname</td><td>Fabric Connector Address (OCI)</td><td></td><td></td><td>Visible</td><td>0</td></tr><tr><td colspan="2">k8s_region</td><td>Fabric Connector Address (OCI)</td><td></td><td></td><td>Visible</td><td>0</td></tr><tr><td colspan="2">k8s服务水平</td><td>Fabric Connector Address (OCI)</td><td></td><td></td><td>Visible</td><td>0</td></tr><tr><td colspan="2">k8s-zone</td><td>Fabric Connector Address (OCI)</td><td></td><td></td><td>Visible</td><td>0</td></tr><tr><td colspan="2">login.microsoft.com</td><td>FQDN</td><td>login.microsoft.com</td><td></td><td>Visible</td><td>0</td></tr><tr><td colspan="2">login.microsoftonline.com</td><td>FQDN</td><td>login.microsoftonline.com</td><td></td><td>Visible</td><td>0</td></tr><tr><td colspan="2">login.windows.net</td><td>FQDN</td><td>login.windows.net</td><td></td><td>Visible</td><td>0</td></tr></table>

# To configure an SDN connector through the CLI:

1. Configure the OCI SDN connector: 

```txt
config system sdn-connector  
edit "oci1"  
set type oci  
set tenant-id  
"ocid1.tenancy.oc1..aaaaaaaambr3uzztoyhweohbzqqdo775h7d3t54zpmzkp4b2cf35vs55cxx"  
set user-id  
"ocid1.user.oc1..aaaaaaaq2lfspeo3uetzbzpriv2pqvzzevozccnys347stwssvizqlatifxxx"  
set compartment-id  
"ocid1.compartment.oc1..aaaaaaaelxxxdjazqo7nzczpgypyiqcgkmytjry6nfq5345vw7eavpwnmxxx"  
set oci-region ashburn  
set oci-cert "cert-sha2"  
set update-interval 30  
next  
end 
```

2. Create dynamic firewall addresses for the configured SDN connector with supported Kubernetes filter: 

config firewalladdress edit"k8s_nodename" set type dynamic set sdn "oci1" set filter "K8S_NodeName $\equiv$ 129.213.120.172" next   
end 

3. Confirm that the SDN connector resolves dynamic firewall IP addresses: 

config firewalladdress edit"k8s_nodename" set type dynamic set sdn "oci1" set filter"K8S_NodeName $\equiv$ 129.213.120.172" config list edit "10.0.32.2" next edit "10.244.2.2" next edit "10.244.2.3" next edit "10.244.2.4" next edit "10.244.2.5" next end next end 

# Private cloud K8s SDN connector using secret token

FortiOS automatically updates dynamic and cluster IP addresses for Kubernetes (K8s) by using a K8s SDN connector, enabling FortiOS to manage K8s pods as global address objects, as with other connectors. This includes mapping the following attributes from K8s instances to dynamic address groups in FortiOS: 

<table><tr><td>Filter</td><td>Description</td></tr><tr><td>Namespace</td><td>Filter service IP addresses in a given namespace.</td></tr><tr><td>ServiceName</td><td>Filter service IP addresses by the given service name.</td></tr><tr><td>NodeName</td><td>Filter node IP addresses by the given node name.</td></tr><tr><td>PodName</td><td>Filter IP addresses by the pod name.</td></tr><tr><td>Label.XXX</td><td>Filter service or node IP addresses with the given label XXX. For example: K8S_Label.app=nginx.</td></tr></table>

FortiOS 6.2.3 and later collect cluster IP addresses in addition to external IP addresses for exposed K8s services. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/e67221ffa26627048e5bd7e6894565400841cd889e4641edbd240bbad4fe4232.jpg)


There is no maximum limit for the number of IP addresses populated with the filters. 

# To configure K8s SDN connector using the GUI:

1. Configure the K8s SDN connector: 

a. Go to Security Fabric $>$ External Connectors and click Create New. 

b. Select Kubernetes. 

c. Enter a name for the connector. 

d. In the $I P$ field, enter the IP address that you obtained in Obtaining the IP address, port, and secret token in Kubernetes. 

e. In the Port field, select Specify, then enter the port that you obtained in Obtaining the IP address, port, and secret token in Kubernetes. 

f. In the Secret token field, enter the token that you obtained in Obtaining the IP address, port, and secret token in Kubernetes. 

g. Configure the remaining fields as needed. 

2. Create a dynamic firewall address for the configured K8s SDN connector: 

a. Go to Policy & Objects $>$ Addresses and, on the Address tab, click Create new. 

b. Set the address name, and configure the interface. 

c. Set Type to Dynamic and Sub Type to Fabric Connector Address. 

d. Select the required filter from the Filter dropdown list. In this example, the K8s SDN connector will automatically populate and update IP addresses only for node instances that match the specified node name: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/7963e90abfa42e3f3a47f19f34df499d690125f08f9b0992751af80502b5bcf7.jpg)


3. Ensure that the K8s SDN connector resolves dynamic firewall IP addresses: 

a. Go to Policy & Objects $>$ Addresses. 

b. Hover over the just created address and click View Matched Addresses in the pop up to see a list of IP addresses for node instances that match the node name: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/950277e68e78b5e5387101c92d2dbe246ea7604bc2e2d447922d62e4d3dda445.jpg)


# To configure K8s SDN connector using CLI commands:

1. Configure the K8s SDN connector: 

See Obtaining the IP address, port, and secret token in Kubernetes. 

```txt
config system sdn-connector edit "kubernetes1" set type kubernetes set server <IP address> set server-port <port> set secret-token <secret token> set update-interval 30 next end 
```

2. Create a dynamic firewall address for the configured K8s SDN connector with the supported K8s filter. In this example, the K8s SDN connector will automatically populate and update IP addresses only for node instances that match the specified node name: 

config firewall1address edit"k8s_nodename" set type dynamic set sdn "kubernetes1" set filter "K8S_NodeName $\equiv$ van-201669-pc1" next   
end 

3. Confirm that the K8s SDN connector resolves dynamic firewall IP addresses using the configured filter: 

config firewalladdress edit"k8s_nodename" set type dynamic set sdn "kubernetes1" set filter "K8S_NodeName $\equiv$ van-201669-pc1" config list edit"172.16.65.227" next end next   
end 

# To troubleshoot the connection:

1. In FortiOS, run the following commands: 

```txt
diagnose deb application kubed -1  
diagnose debug enable 
```

2. Reset the connection on the web UI to generate logs and troubleshoot the issue. The following shows the output in the case of a failure: 

```txt
fortigate # diagnose deb application kubed -1   
Debug messages will be on for 30 minutes.   
fortigate # diagnose debug enable   
fortigate # k8s: update sdn connector kubernetes1 status to enabled k8s: update sdn connector kubernetes2 status to disabled kubed sdn connector kubernetes1 prepare to update getting token kubed sdn connector kubernetes1 start updating kube url: https://172.17.215.10:6443:/api/v1/services kube host: 172.17.215.10:6443:172.17.215.10 "kind":"Status","apiVersion":"v1","metadata"::},{,"status":"Failure","message":"s services is forbidden: User \\"system':serviceaccount:default:fortigateconnector\" cannot list resource \\"services\" in API group\"\" at the cluster scope","reason":"Forbidden","details":"kind":"services"},{"code":"403}\n\nkubed failed to list kubernetes services. kubed failed to get IPs from kubedrnetes services. kubed failed to get ip addr list kubed reap child pid: 1226 
```

The following shows the output in the case of a success: 

```csv
kube-system  
k8s pod ip: 10.180.1.2, podname: metrics-server-v0.3.6-64655c969-djt8s, namespace: kube-system  
k8s pod ip: 10.138.0.6, podname: netd-4qvn, namespace: kube-system  
k8s pod ip: 10.138.0.5, podname: netd-756ch, namespace: kube-system  
k8s pod ip: 10.138.0.4, podname: netd-hr75d, namespace: kube-system  
k8s pod ip: 10.138.0.6, podname: prometheus-to-sd-59trp, namespace: kube-system  
k8s pod ip: 10.138.0.4, podname: prometheus-to-sd-q6qv5, namespace: kube-system  
k8s pod ip: 10.138.0.5, podname: prometheus-to-sd-rq2zm, namespace: kube-system  
k8s pod ip: 10.180.1.3, podname: stackdriver-metadata-agent-cluster-level-6c4f64  
f8cc-zgnp5, namespace: kube-system  
k8s pod ip: 10.180.0.3, podname: nginx-deployment-c68885ccb-sf6f5, namespace: ng  
inx  
k8s pod ip: 10.180.1.4, podname: nginx-deployment-c68885ccb-w5w2b, namespace: ng  
inx  
kubed get IP address list from Kubernetes:  
kubed sdn connector kubernetes2 start updating IP addresses  
kubed checking firewall address object gcp-address, vd 0  
address num change 0/3, new ip list:  
10.180.0.3  
10.180.1.4  
10.184.0.1  
kubed sdn connector kubernetes2 finish updating IP addresses  
kubed reap child pid: 1252 
```

# Multus CNI for Kubernetes connectors

FortiGate now supports Multus CNI (container network interface) for Kubernetes connectors, ensuring that all IP addresses, including those configured at runtime, are accurately retrieved and added to Firewall address dynamic objects, enhancing network security integration. 

# Prerequisites

To enable FortiGate to integrate with a Kubernetes cluster using Multus CNI, the following prerequisites must be met: 

# Kubernetes cluster setup:

l A Kubernetes cluster must be deployed and operational. 

l The cluster must have Multus CNI configured to support multiple network interfaces per pod. 

# Pod deployment with required annotations:

A pod must be deployed with the appropriate Multus CNI annotations to expose both IPv4 and IPv6 addresses. Ensure the following: 

1. k8s.v1.cni.cncf.io/network-status 

This annotation must include a default network interface: 

l IPv4 address: 10.244.0.11 

l Interface name: such as eth0 

2. k8s.v1.cni.cncf.io/network-extra-info 

This annotation must define two additional networks: 

l Network 1: 

l default/bridge-net-static 

l IPv4 address: 10.244.1.111 

l IPv6 address: 2001:0db8:85a3:0000:0000:8a2e:0370:0033 

l Network 2: 

l default/bridge-net-static-2 

l IPv4 address: 10.244.2.122 

l IPv6 address: 2001:db8:85a3::8a2e:370:7334 

# FortiGate configuration

# To configure a Kubernetes SDN connector in the GUI:

1. Go to Security Fabric $>$ External Connectors and click Create New. 

2. Select Kubernetes. 

3. Set IP to 172.19.137.22. 

4. Set Port to Specify, then enter the port number 6443. 

5. In the Secret token field, enter the token. 

New External Connector 

Private SDN 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/83700930c145db2bb48e7c640447cf4e008d532cafbc6ef6961910849357098b.jpg)


Kubernetes 

Connector Settings 

Name 

Status 

Update interval 

Verify certificat 

kuber_multus_cni 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/223f90cb84d2672b4d85fcf05021fa6ba0770a474a2a1be2a69ba81450810017.jpg)


Use Default Specify 

Kubernetes Connector 

IP 

Port 

Secret token 

172.19.137.22 

Use Default 

Specify 

6443 

OK 

Cancel 

For more information, see Private cloud K8s SDN connector using secret token on page 4311 and Obtaining the IP address, port, and secret token in Kubernetes. 

6. Configure the other fields as needed, then click OK. 

7. Hover over the connector and ensure that the Status is Up. 

# To create dynamic firewall addresses associated with the SDN connector in the GUI:

1. Go to Policy & Objects $>$ Addresses, and on the Standard tab, select Address then click Create New. 

2. Configure the address: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/5ded78d32cbed70cd4ef0e80532264d3362ab33a0a97695517dbf6df44ffb8b3.jpg)


<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>kuberMULTUS_cni_address</td></tr><tr><td>Interface</td><td>any</td></tr><tr><td>Type</td><td>Dynamic</td></tr><tr><td>Sub Type</td><td>Fabric Connector Address</td></tr><tr><td>SDN Connector</td><td>kuber-multi_cni</td></tr><tr><td>Addresses to collect</td><td>Private</td></tr><tr><td>Filter</td><td>K8S_PodName=virt-launcher-testvm3-7q5gl</td></tr></table>

3. Click OK. 

IPv6 dynamic addresses can only be configure in the CLI. 

# To ensure that the connector resolves dynamic firewall IP addresses in the GUI:

1. Go to Policy & Objects $>$ Addresses. 

2. Hover over the kuber_multus_cni_address address and click View Matched Addresses in the pop-up. The resolved addresses are shown. They are the same as the IP addresses configured in the Kubernetes cluster. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/3da61ff25cabe4ea1e046fe684c263bc27a76f7d6ac6a48f0ce6bf025065fd29.jpg)


You can also view the matched addresses by edit the addresses and clicking View Matched Addresses in the right side bar. 

# To configure a Kubernetes SDN connector in the CLI:

```txt
config system sdn-connector  
edit "kuberMULTUS_cni"  
set type kubernetes  
set verify-certificate disable  
set server "172.19.137.22"  
set server-port 6443  
set secret-token xxxxxx  
next  
end 
```

Confirm that the connector is up: 

```txt
diagnose sys sdn status "kuberMULTUS_cni" SDN Connector Type Status kuberMULTUS_cni kubernetes Up 
```

# To create dynamic firewall addresses associated with the SDN connector in the CLI:

config firewalladdress edit"kuberMULTUS_cni_address" set type dynamic set sdn "kuberMULTUS_cni" set filter "K8S_PodName $\equiv$ virt-launcher-testvm3-7q5gl" next   
end 

```txt
config firewall1address6 edit"kuberMULTUS_cni_address6" set type dynamic set sdn "kuberMULTUS_cni" 
```

```batch
set filter "K8S_PodName=virt-launcher-testvm3-7q5gl" next end 
```


To ensure that the connector resolves dynamic firewall IP addresses:


show firewalladdress"kuberMULTUS_cni_address"   
configfirewalladdress edit"kuberMULTUS_cni_address" setuuid78cff8c2-53a7-51f0-ced2-eec27f839f7b set type dynamic set sdn "kuberMULTUS_cni" set color 19 set filter"K8S_P新闻发布 $\equiv$ virt-launcher-testvm3-7q5gl" config list edit"10.244.0.11" next edit"10.244.1.111" next edit"10.244.2.122" next end next end

show firewalladdress6"kuberMULTUS_cni_address6"   
configfirewalladdress6 edit"kuberMULTUS_cni_address6" set uuid 40f105f0-53ab-51f0-d04d-21cbd699b4d9 set type dynamic set sdn "kuberMULTUS_cni" set filter "K8S_PodName $\equiv$ virt-launcher-testvm3-7q5gl" config list edit"2001:db8:85a3::8a2e:370:33" next edit"2001:db8:85a3::8a2e:370:7334" next end next end 

# Nuage SDN connector using server credentials

You can use Nuage SDN connectors in dynamic firewall addresses. 

The Fortinet SDN Connector for Cisco ACI and Nuage Networks is a standalone connector that connects to SDN controllers within Cisco ACI and Nuage Networks. You must configure a connection to the Fortinet SDN connector in FortiOS to query the dynamic addresses. 

# To configure a Nuage connector in the GUI:

# 1. Create the Nuage SDN connector:

a. Go to Security Fabric $>$ External Connectors and click Create New. 

b. In the Private SDN section, click Nuage Virtualized Services Platform. 

c. Configure the settings as needed. 

d. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/2899b9df0b5e6a8251d2e2bc7a56c32689b9588933a13000da70629f6137a48f.jpg)


2. Create the dynamic firewall address for the connector: 

a. Go to Policy & Objects $>$ Addresses and select Address. 

b. Click Create new. 

c. Configure the following settings: 

i. For Type, select Dynamic. 

ii. For Sub Type, select Fabric Connector Address. 

iii. For SDN Connector, select the Nuage connector. 

iv. Configure the remaining settings as needed. 

d. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/a6845ba121cb20fdab4e6280af32fcd3338fc013d2019edc1ac5cfeb2d24df69.jpg)


# To verify the SDN connector resolves the dynamic firewall IP addresses in the GUI:

1. Go to Policy & Objects $>$ Addresses. 

2. In the address table, hover over an address to view which IP addresses it resolves to. 

# To configure a Nuage connector in the CLI:

1. Create the SDN connector: 

```txt
config system sdn-connector  
edit "nuage1"  
set type nuage  
set server "172.18.64.27"  
set server-port 5671  
set username "admin"  
set password xxxx xxxx  
next  
end 
```

2. Create the dynamic firewall address for the connector: 

```txt
config firewalladdress edit"nuage-address1" set type dynamic set sdn "nuage1" set color 19 set organization "nuage/L3" set subnet-name "Subnet20" next end 
```

# To verify the SDN connector resolves the dynamic firewall IP addresses in the CLI:

```markdown
# diagnose firewalldynamictlist 
```

```txt
List all dynamic addresses:  
nuage1.nuage.nuage/L3.Subnet20.*: ID(196)  
ADDR(192.168.20.92)  
ADDR(192.168.20.240) 
```

# Nutanix SDN connector using server credentials

FortiOS automatically updates dynamic addresses for Nutanix using an Nutanix SDN connector, including mapping the following attributes from Nutanix instances to dynamic address groups in FortiOS: 

l Cluster name 

l Cluster UUID 

l Description 

l Host name 

l Host UUID 

l Hypervisor type 

l Image name 

l Image UUID 

l Subnet name 

l Subnet UUID 

l VM name 

l VM UUID 

# To configure a Nutanix connector using the GUI:

1. Configure the Nutanix SDN connector: 

a. Go to Security Fabric $>$ External Connectors. 

b. Select Nutanix. 

c. In the IP address field, enter the IP address for your Nutanix environment. 

d. In the Port field, enter the desired port. 

e. In the Username and Password fields, enter the credentials for your Nutanix environment. 

f. Click OK. 

2. Create a dynamic firewall address for the configured Nutanix SDN connector: 

a. Go to Policy & Objects $>$ Addresses and select Address. 

b. Click Create new. 

c. From the Type dropdown list, select Dynamic. 

d. From the Sub Type dropdown list, select Fabric Connector Address. 

e. From the SDN Connector dropdown list, select the Nutanix connector. 

f. From the Filter dropdown list, select the desired filters. 

g. Click OK. 

3. Ensure that the Nutanix SDN connector resolves dynamic firewall IP addresses: 

a. Go to Policy & Objects $>$ Addresses. 

b. Hover over the address created in step 2 to see a list of IP addresses for instances that satisfy the filter requirements configured in step 2. In this example, the configured filter is "ClusterName=Fortinet-Lab": 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/8c6769ed2cb94ca5f56fa29edf5c814403c54da91a2294d1ca86f3ae22bfc944.jpg)


# To configure a Nutanix connector using the CLI:

1. Configure the Nutanix SDN connector: 

```txt
config system sdn-connector  
edit "nutanix Connector"  
set status disable  
set type nutanix  
set server "172.18.33.59"  
set server-port 9440  
set username "admin"  
set password ***  
set update-interval 60  
next  
end 
```

2. Create a dynamic firewall address for the configured Nutanix SDN connector: 

config firewalladdress edit"nutanix-addr" set uuid 382ceafe-8e72-51eb-7300-0807ee907946 set type dynamic set sdn "nutanix Connector" set color 2 set filter"ClustarName $\equiv$ Fortinet-Lab" next   
end 

3. Ensure that the Nutanix SDN connector resolves dynamic firewall IP addresses: 

```txt
config firewalladdress edit"nutanix-addr" set uuid 382ceafe-8e72-51eb-7300-0807ee907946 
```

```batch
set type dynamic   
set sdn "nutanix Connector"   
set color 2   
set filter "ClusterName=Fortinet-Lab"   
config list edit "192.168.10.15" next edit "192.168.10.16" next edit "192.168.11.15" next edit "192.168.11.16" next end next end 
```

# OCI SDN connector using certificates

You can configure SDN connector integration with Oracle Cloud Infrastructure (OCI). 

# To configure an OCI SDN connector in the GUI:

1. Go to Security Fabric $>$ External Connectors and click Create New. 

2. In the Public SDN section, select Oracle Cloud Infrastructure (OCI). 

3. Configure the connector as desired: 

a. User ID: Enter the OCID of the OCI user who belongs to the administrator group. See Certificatebased SDN connector requirements. 

b. For the OCI Certificate field, you must select a certificate that satisfies OCI key size limits. The minimum size is 2048 bits. Do one of the following: 

i. Select the built-in default certificate called Fortinet_Factory. 

ii. Follow steps 1-2 in Using custom certificates to configure a custom certificate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/f3b2fe0d44aeac532af672cfc683327b2b44c938a3baeb31085c28f9e5979b0b.jpg)


4. Click OK. 

5. At this stage, you must register the certificate's fingerprint to the specified OCI user. 

a. Go to the OCI user, then API Keys $>$ Add Public Key. 

b. If you selected the Fortinet_Factory certificate in step 2f, do the following: 

i. In FortiOS, go to System $>$ Certificate. Select Fortinet_Factory, then click Download. 

ii. You now have the Fortinet_Factory.cer file. Create a public key file in PEM format from it, using a freely available tool of your choice such as OpenSSL. 

c. Copy and paste the content of the certificate PEM key file in the Add Public Key window in OCI. Click Add. 

d. You now see the fingerprint. 

API Keys 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/ff4717459f70b9bdb4c40ee3c1bac4c0e5bc90c199ecf0d0f2ad9219a50af5e2.jpg)


You can configure the following for the fingerprint: 

1. Update Interval: The default value is 60 seconds. You can change the value to between 1 and 3600 seconds. 

2. Status: Green means that the connector is enabled. You can disable it at any time by toggling the switch. 

e. Click OK. 

6. Go to Policy & Objects $>$ Addresses and select Address. 

7. Click Create new. 

8. Configure the address as needed, selecting the OCI connector in the SDN Connector field. The following filters are supported: 

'vm_name=<vm name>': matches VM instance name. 

'instance_id=<instance id>': matches instance OCID. 

'tag.<key> $=$ <value>': matches freeform tag key and its value. 

'definedtag.<namespace>.<key> $=$ <value>': matches a tag namespace, tag key, and its value. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/b5aaada21220d0a6e4eb8759c54fe98bbdfe7b33017f70d9072b7d2d1b2cb149.jpg)


9. Click OK. 

# To configure an OCI SDN connector in the CLI:

1. Configure an SDN connector: 

```txt
config system sdn-connector  
edit "oci1"  
set status enable  
set type oci  
set tenant-id  
"ocid1.tenancy.oc1..aaaaaaaaa3aaaaaaaaaaa77xxxxxx54bbbbbb4xxxx35xx55xxxx"  
set user-id  
"ocid1.user.oc1..aaaaaaaaa2laaaaaa3aaaaaaaaaabbbbbbbbcccc3ccccccccccccxxx"  
set compartment-id  
"ocid1.compartment.oc1..aaaaaaaaaaaaaaa7bbbbbbbbbccccccc6xx53xxxx7xxxxxxxxxx"  
set oci-region "us-ashburn-1"  
set oci-region-type commercial  
set oci-cert "cert-sha2"  
set update-interval 30  
next  
end 
```

2. Create a dynamic firewall address for the SDN connector with a supported filter: 

config firewalladdressedit"oci-address-1"set type dynamicset sdn"oci1"set filter"CompartmentName $\equiv$ DevelopmentEngineering"nextend 

# To confirm that dynamic firewall addresses are resolved by the SDN connector:

1. In the CLI, check that the addresses are listed: 

```txt
config firewalladdressedit"oci-address-1"set type dynamic 
```

```txt
set sdn "oci1"  
set filter "CompartmentName=DevelopmentEngineering"  
config list  
edit "10.0.0.11"  
next  
edit "10.0.0.118"  
next  
...  
next  
end  
next  
end 
```

2. In the GUI, go to Policy & Objects $>$ Addresses and hover the cursor over the address name. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/5b058d5ddd04e22c97a206f4514684245712585cabd118552fb83e4dc7eb3284.jpg)


# OpenStack SDN connector using node credentials

# To configure OpenStack SDN connector using node credentials:

1. Go to Security Fabric $>$ External Connectors. 

2. Click Create New, then select OpenStack (Horizon). 

3. Configure the fields as follows: 

a. Name: Name the connector as desired. 

b. IP: Enter the OpenStack management component's IP address. Generally you can find it in the OpenStack identity. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/0e643d31cb5da43cf027276f805cd3db63df7e51165402184a3f6958a1b1ab55.jpg)


c. User name: Enter the specified node's administrator name. 

d. Password: Enter the administrator password. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/da1d0d6288df988c2528aa39954abcb3ba137ce1ceb9ba33bfe83eda4915a16a.jpg)


4. Click OK. The SDN connector is now configured. 

# To configure a dynamic firewall address:

The next step is to create an address that will be used as an address group or single address that acts as the source/destination for firewall policies. The address is based on IP addresses and contains VM instances' IP addresses. 

No matter what changes occur to the instances, the SDN connector populates and updates the changes automatically based on the specified filtering condition so that administrators do not need to reconfigure the address content manually. Appropriate firewall policies using the address are applied to instances that are members of the address. 

1. Go to Policy & Objects $>$ Address. Click Create New, then select Address. 

2. Configure the address as follows: 

a. Name: Name the address as desired. 

b. Type: Select Dynamic. 

c. Sub Type: Select Fabric Connector Address. 

d. SDN Connector: Select openstack. 

e. Filter: The SDN connector automatically populates and updates only IP addresses belonging to the specified filter that matches the condition. OpenStack Horizon connectors support the following filters: 

i. id=<instance id>: This matches a VM instance ID. 

ii. name $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ <instance name>: This matches a VM instance name. 

iii. flavor $: =$ <instance flavor name>: This matches an instance flavor name. 

iv. keypair $^ { \prime } =$ <key pair name>: This matches a key pair name. 

v. network $=$ <net name>: This matches a network name. 

vi. project ${ } = { }$ <project name>: This matches a project name. 

vii. availabilityzone $^ { \ast = }$ <zone name>: This matches an availability zone name. 

viii. servergroup $^ { 1 = }$ <group name>: This matches a server group name. 

ix. securitygroup $=$ <security group name>: This matches a security group name. 

x. metadata.<key> $= \cdot$ <value>: This matches metadata with its key and value pair. 

You can set filtering conditions using multiple entries with AND ("&") or OR ("|"). When both AND and OR are specified, AND is interpreted first, then OR. 

For example, you could enter flavor=m1.nano&project $=$ admin. In this case, IP addresses of instances that match both the flavor name and project name are populated. Wildcards (asterisks) are not allowed in values. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/86b041933273875d3c482038dbc4b26021d3d969f0a537e64e9a5c239e80528e.jpg)


In this example, let's use project $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ admin, assuming the project name is admin. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/62eb2cb41bb1047b68d6f25fd259fd012a4e90255900cf334197d65ecf209db5.jpg)


3. Click OK after completing all required fields. 

4. Ensure that the address was created. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/a4f91815d04b4ee9717453bc7db92a17c6376dfe7ccf116a95be47f273544353.jpg)


5. After a few minutes, the new address takes effect. Hover your cursor on the address to see a list of IP addresses and instances with the project name "admin". 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/54d73286c3793aa83a4941acc6e5fc1c04ca6077cf9d57f24a89d034419362ce.jpg)


# SAP SDN connector

The SAP external Fabric connector allows the FortiGate to connect to an SAP instance to synchronize dynamic address objects and ports for SAP workloads. These address objects can be used in firewall policies to grant access control to dynamic SAP workloads. 

# To configure an SAP connector in the GUI:

1. Configure the SAP SDN connector: 

a. Go to Security Fabric $>$ External Connectors and click Create New. 

b. In the Private SDN section, select SAP. 

c. Enter a Name (sap-s4-docker). 

d. Enter the $I P$ for the SAP instance. 

e. Enter the Username and Password. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/2e1c16d52a84c83207ee835c0d3484e98200606b1276356a305a4285cd618034.jpg)


f. Click OK. 

2. Configure a network service associated with the configured SAP SDN connector: 

a. Go to Policy & Objects $>$ Internet Service Database, select the Network Services tab, and click Create New. 

b. Enter a Name (sap-instance1). 

c. Set SDN connector to sap-s4-docker. 

d. Select a filter, such as InstanceNumber=1. The available filters are for HostName, InstanceNumber, and ServiceName. 

New Network Service 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/a932065df1064852be809e575420fea5db995a5c4fb6a54d2bd1a1a7108fb73a.jpg)


e. Click OK. 

3. Ensure that the SAP SDN connector resolves dynamic network services: 

a. Go to Policy & Objects $>$ Internet Service Database, select the Network Services tab. 

b. Hover over the sap-instance1 and click View Resolved Entries. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/735f411f3950fd3ddbb4cf7a596a4be68bf36e66c085fc25149600127fb82884.jpg)


A list of resolved internet services is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/462e7e95696d610545ed4a4660c19f900003d71afb3491eb9369b72b14f82f9a.jpg)


Click OK to close the list. 

4. Configure a firewall policy with the resolved dynamic network service as the destination: 

a. Go to Policy & Objects >Firewall Policy and click Create New. 

b. Set the Destination to the sap-instance1 network service. 

c. Configure the other settings as needed. 

d. Click OK. 

# To configure an SAP connector in the CLI:

1. Configure the SAP SDN connector: 

```txt
config system sdn-connector  
edit "sap-s4-docker"  
set type sap  
set verify-certificate disable 
```

```tcl
set server "20.124.134.109"  
set server-port 50014  
set username "a4hadm"  
set password ***  
next  
end 
```

2. Configure a network service associated with the configured SAP SDN connector (available filters are HostName, InstanceNumber, and ServiceName): 

config firewall network-service-dynamicedit"sap-instance1"set sdn"sap-s4-docker"set filter"InstanceNumber $\equiv 1$ "nextend 

3. Ensure that the SAP SDN connector resolves dynamic network services: 

diagnose firewall network-service-dynamic list "sap-instance1"   
List internet service in kernel(custom):   
name=sap-instance1 id=4294770689 reputation $\coloneqq 0$ (null) singularity $= 0$ flags $= 0x0$ protocol $= 6$ port $= 8101 - 8101$ addr ip range(1): 172.17.0.2-172.17.0.2   
name=sap-instance1 id=4294770689 reputation $= 0$ (null) singularity $= 0$ flags $= 0x0$ protocol $= 6$ port $= 50114 - 50114$ addr ip range(1): 172.17.0.2-172.17.0.2   
name=sap-instance1 id=4294770689 reputation $= 0$ (null) singularity $= 0$ flags $= 0x0$ protocol $= 6$ port $= 50113 - 50113$ addr ip range(1): 172.17.0.2-172.17.0.2   
name=sap-instance1 id=4294770689 reputation $= 0$ (null) singularity $= 0$ flags $= 0x0$ protocol $= 6$ port $= 3901 - 3901$ addr ip range(1): 172.17.0.2-172.17.0.2   
name=sap-instance1 id=4294770689 reputation $= 0$ (null) singularity $= 0$ flags $= 0x0$ protocol $= 6$ port $= 3601 - 3601$ addr ip range(1): 172.17.0.2-172.17.0.2   
name=sap-instance1 id=4294770689 reputation $= 0$ (null) singularity $= 0$ flags $= 0x0$ protocol $= 6$ port $= 3201 - 3201$ addr ip range(1): 172.17.0.2-172.17.0.2 

4. Configure a firewall policy with the resolved dynamic network service as the destination: 

```txt
config firewall policy edit 2 set name"FGT97-service-dynamic" set srcintf "port3" set dstintf "port10" set action accept set srcaddr "all" set internet-service enable set network-service-dynamic"sap-instance1" set schedule"always" 
```

```txt
set nat enable next end 
```

# VMware ESXi SDN connector using server credentials

Dynamic addresses for VMware ESXi and vCenter servers can be automatically updated by using a VMware ESXi SDN connector, including mapping the following attributes from VMware ESXi and vCenter objects to dynamic address groups in FortiOS: 

l vmid 

l host 

l name 

l uuid 

l vmuuid 

l vmnetwork 

l guestid 

l guestname 

l annotation 

l datacenter 

l tag 

# To configure VMware ESXi SDN connector using the GUI:

1. Configure the VMware ESXi SDN connector: 

a. Go to Security Fabric $>$ External Connectors. 

b. Click Create New, and select VMware ESXi. 

c. Configure as shown, substituting the server IP address, username, and password for your deployment. 

The update interval is in seconds. The password cannot contain single or double quotes. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/73850af63ba6cc343848d0c6c3d318af2a678b25ca45be507b2b2976064cbcb4.jpg)


2. Create a dynamic firewall address for the configured VMware ESXi SDN connector: 

a. Go to Policy & Objects $>$ Addresses and select Address. 

b. Click Create new. 

c. Configure the address as shown, selecting the desired filter in the Filter dropdown list. In this example, the VMware ESXi fabric connector will automatically populate and update IP addresses only for instances that belong to VLAN80: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/38b4a4d932a8a52f525ad2d1ae5786d566b50d14cfd5e5838014701525e5108e.jpg)


3. Ensure that the VMware ESXi SDN connector resolves dynamic firewall IP addresses: 

a. Go to Policy & Objects $>$ Addresses. 

b. Hover over the address created in step 2 to see a list of IP addresses for instances that belong to VLAN80 as configured in step 2: 

# To configure VMware ESXi SDN connector using CLI commands:

1. Configure the VMware ESXi SDN connector: 

```txt
config system sdn-connector  
edit "vmware1"  
set type vmware  
set server "172.17.48.222"  
set username "example_username"  
set password xxxxxx  
set update-interval 30  
next  
end 
```

2. Create a dynamic firewall address for the configured VMware ESXi SDN connector with the supported VMware ESXi filter. In this example, the VMware ESXi SDN connector will automatically populate and update IP addresses only for instances that belong to the specified VLAN: 

config firewalladdress edit"vmware-network" set type dynamic set sdn "vmware1" set filter"vmnetwork $\equiv$ VLAN80" next   
end 

3. Confirm that the VMware ESXi SDN connector resolves dynamic firewall IP addresses using the configured filter: 

```txt
config firewalladdressedit"vmware-network"settypedynamic 
```

```txt
set sdn "vmware1"  
set filter "vmnetwork=VLAN80"  
config list  
edit "192.168.8.240"  
next  
end  
next 
```

# VMware NSX-T Manager SDN connector using NSX-T Manager credentials

This feature provides SDN connector configuration for VMware NSX-T manager. You can import specific groups, or all groups from the NSX-T Manager. 

# To configure SDN connector for NSX-T Manager in the GUI:

1. Go to Security Fabric $>$ External Connectors and click Create New. 

2. In the Private SDN section, click VMware NSX. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/c69286ff7b962bc727daef90662c274024fa2ea42572957da4f18a4e9388f1cc.jpg)


3. Configure the settings and click OK. 

# To configure SDN connector for NSX-T Manager in the CLI:

```txt
config system sdn-connector  
edit "nsx_t24"  
set type nsx  
set server "172.18.64.205"  
set username "admin"  
set password xxxxxx  
next  
end 
```

# To import a specific group from the NSX-T Manager:

```txt
execute nsx group import nsx_t24 root csf_ns_group  
[1] 336914ba-0660-4840-b0f1-9320f5c5ca5e csf_ns_group: Name:csf_ns_group  
Address:1.1.1.0  
Address:1.1.1.1  
Address:172.16.10.104  
Address:172.16.20.104  
Address:172.16.30.104  
Address:2.2.2.0  
Address:2.2.2.2  
Address:4.4.4.0  
Address:5.5.5.0  
Address:6.6.6.6  
Address:7.7.7.7 
```

# To import all groups from NSX-T Manager:

```txt
execute nsx group import nsx_t24 root  
[1] 663a7686-b9a3-4659-b06f-b45c908349a0 ServiceInsertion_NSGroup:  
Name:ServiceInsertion_NSGroup  
Address:10.0.0.2  
[2] 336914ba-0660-4840-b0f1-9320f5c5ca5e csf_ns_group:  
Name:csf_ns_group  
Address:1.1.1.0  
Address:1.1.1.1  
Address:172.16.10.104  
Address:172.16.20.104  
Address:172.16.30.104  
Address:2.2.2.0  
Address:2.2.2.2  
Address:4.4.4.0  
Address:5.5.5.0  
Address:6.6.6.6  
Address:7.7.7.7  
[3] c462ec4d-d526-4ceb-aeb5-3f168cecd89d charlie_test:  
Name:charlie_test  
Address:1.1.1.1  
Address:2.2.2.2  
Address:6.6.6.6  
Address:7.7.7.7  
[4] ff4dcb08-53cf-46bd-bef4-f7aeda9c0ad9 fgt:  
Name:fgt  
Address:172.16.10.101  
Address:172.16.10.102  
Address:172.16.20.102  
Address:172.16.30.103  
[5] 3dd7df0d-2baa-44e0-b88f-bd21a92eb2e5 yongyu_test:  
Name:yongyu_test  
Address:1.1.1.0  
Address:2.2.2.0 
```

Address:4.4.4.0 

Address:5.5.5.0 

# To view the dynamic firewall IP addresses that are resolved by the SDN connector in the GUI:

1. Go to Policy & Objects $>$ Addresses to view the IP addresses resolved by an SDN connector. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/2365c9234974afd7c7b483479edf090c8834ee10ec1ef1c377f2a6909e0828f3.jpg)


# To view the dynamic firewall IP addresses that are resolved by the SDN connector in the CLI:

```txt
show firewalladdresscsf_ns_group   
configfirewalladdress edit"csf_ns_group" set uuid ee4a2696-bacd-51e9-f828-59457565b880 set type dynamic set sdn "nsx_t24" set obj-id "336914ba-0660-4840-b0f1-9320f5c5ca5e" config list edit"1.1.1.0" next edit "1.1.1.1" next edit "172.16.10.104" next edit "172.16.20.104" next edit "172.16.30.104" next edit "2.2.2.0" next edit "2.2.2.2" next edit "4.4.4.0" next 
```

```txt
edit "5.5.5.0"   
next   
edit "6.6.6.6"   
next   
edit "7.7.7.7"   
next   
end   
next   
end 
```

# Multiple concurrent SDN connectors

This guide shows how to configure SDN connectors and resolve dynamic firewall addresses through the configured SDN connector in FortiOS. 

FortiOS supports multiple SDN connectors including public connectors (AWS, Azure, GCP, OCI, AliCloud) and private connectors (Kubernetes, VMware ESXi, VMware NSX, OpenStack, Cisco ACI, Nuage). FortiOS also supports multiple instances for each type of SDN connector. 

This guide uses an Azure SDN connector as an example. The configuration procedure for all supported SDN connectors is the same. In the following topology, the FortiGate accesses the Azure public cloud through the Internet: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/35e3101a8d42013e934a17ec42408d2eb0d58af1034b4ae0a74bb5c8e93cc473.jpg)


This process consists of the following: 

1. Configure the interface. 

2. Configure a static route to connect to the Internet. 

3. Configure two Azure SDN connectors with different client IDs. 

4. Check the configured SDN connectors. 

5. Create two firewall addresses. 

6. Check the resolved firewall addresses after the update interval. 

7. Run diagnose commands. 

# To configure the interface:

1. In FortiOS, go to Network $>$ Interfaces. 

2. Edit port1: 

a. From the Role dropdown list, select WAN. 

b. In the IP/Network Mask field, enter 10.6.30.4/255.255.255.0 for the interface connected to the Internet. 

# To configure a static route to connect to the Internet:

1. Go to Network $>$ Static Routes. Click Create New. 

2. In the Destination field, enter 0.0.0.0/0.0.0.0. 

3. From the Interface dropdown list, select port1. 

4. In the Gateway Address field, enter 10.60.30.254. 

# To configure two Azure SDN connectors with different client IDs:

1. Go to Security Fabric $>$ External Connectors. 

2. Click Create New. Configure the first SDN connector: 

a. Select Microsoft Azure. 

b. In the Name field, enter azure1. 

c. In the Status field, select Enabled. 

d. From the Server region dropdown list, select Global. 

e. In the Directory ID field, enter the directory ID. In this example, it is 942b80cd-1b14-42a1-8dcf-4b21dece61ba. 

f. In the Application ID field, enter the application ID. In this example, it is 14dbd5c5-307e-4ea4-8133- 68738141feb1. 

g. In the Client secret field, enter the client secret. 

h. Leave the Resource path disabled. 

i. Click OK. 

New External Connector 

Public SDN 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/8100a7036be4c94cc80c0e393743b8e740981696bbd7bc3db5ff6006941a8fce.jpg)


Microsoft Azure 

Connector Settings 

Name 

Status 

Update interval 

azure1 

O Enabled 

UseDefault 

Disabled 

Specify 

Azure Connector 

Server region 

Directory ID ③ 

Application ID ① 

Client secret 

Global bal 

Cancel Cancel 

3. Click Create New. Configure the second SDN connector: 

a. Select Microsoft Azure. 

b. In the Name field, enter azure2. 

c. In the Status field, select Enabled. 

d. From the Server region dropdown list, select Global. 

e. In the Directory ID field, enter the directory ID. In this example, it is 942b80cd-1b14-42a1-8dcf-4b21dece61ba. 

f. In the Application ID field, enter the application ID. In this example, it is 3baf0a6c-44ff-4f94-b292- 07f7a2c36be6. 

g. In the Client secret field, enter the client secret. 

h. Leave the Resource path disabled. 

i. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/54c73ea5c8fe2f84d4403f9c021b57b1949052459c4ba9678b2d10f7e488a7ac.jpg)


# To check the configured SDN connectors:

1. Go to Security Fabric $>$ External Connectors. 

2. Click the Refresh icon in the upper right corner of each configured SDN connector. A green up arrow appears in the lower right corner, meaning that both SDN connectors are connected to the Azure cloud using different client IDs. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/ac27cfeb0b230ae41f9cf384d39726f7de2d26a8c1c5a4b429352ff7a7dfa078.jpg)


# To create two firewall addresses:

This process creates two SDN connector firewall addresses to associate with the configured SDN connectors. 

1. Go to Policy & Objects $>$ Addresses and select Address. 

2. Click Create new. Configure the first SDN connector firewall address: 

a. In the Name field, enter azure-address-1. 

b. From the Type dropdown list, select Dynamic. 

c. From the Sub Type dropdown list, select Fabric Connector address. 

d. From the SDN Connector dropdown list, select azure1. 

e. For SDN address type, select Private. 

f. From the Filter dropdown list, select the desired filter. 

g. For Interface, select any. 

h. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/5d5f85c7240000fa4bc1d65e8fed414f037fa736b7ae012f72dca315cf284126.jpg)


3. Click Create new. Configure the second SDN connector firewall address: 

a. In the Name field, enter azure-address-1. 

b. From the Type dropdown list, select Dynamic. 

c. From the Sub Type dropdown list, select Fabric Connector address. 

d. From the SDN Connector dropdown list, select azure2. 

e. For SDN address type, select Private. 

f. From the Filter dropdown list, select the desired filter. 

g. For Interface, select any. 

h. Click OK. 

# To check the resolved firewall addresses after the update interval:

By default, the update interval is 60 seconds. 

1. Go to Policy & Objects $>$ Addresses and select Address. 

2. Hover over the created addresses. The firewall address that the configured SDN connectors resolved display. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/b364dcafca5c1d0637e3945656af880ea1862953602d88c8f21a7689ad817802.jpg)


# To run diagnose commands:

Run the show sdn connector status command. Both SDN connectors should appear with a status of connected. 

Run the diagnose debug application azd -1 command. The output should look like the following: 

```txt
Level2-downstream-D # diagnose debug application azd -1  
...  
azd sdn connector azure1 start updating IP addresses  
azd checking firewall1 address object azure-address-1, vd 0  
IP address change, new list:  
10.18.0.4  
... 
```

To restart the Azure SDN connector daemon, run the diagnose test application azd 99 command. 

# Filter lookup in SDN connectors

When configuring dynamic address mappings for filters in SDN connectors for Azure, GCP, OpenStack, Kubernetes, and AliCloud, FortiGate can query the filters automatically. 

# To use the filter lookup:

1. Navigate to Policy & Objects $>$ Addresses. 

2. Create or edit an SDN connector type dynamic IP address. 

Supported SDN connector types include: AWS, Azure, GCP, OpenStack, Kubernetes, and AliCloud. The example below is for an Azure SDN connector. 

3. In the address Filter field, you can perform the following actions: 

l List all available filters. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/007fcfa916f36165eebaf2ea9380b01d97f294c44ca80bbd87edab720aff8952.jpg)


# l Search the available filters.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/9c0b71a7088965c6a32aad045562b8ec71c5b368d00fcf7d98ed1c450693da83.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/940aa7fee2338df4149e3bc2bd460b2d962402618f01b2852e5c08bdf625b2ed.jpg)


# l Create custom filters.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/cd0730a886f1c5bf4de9ddc760cfb082eb4070fbd76c568a931f7ce11a6b1fae.jpg)


l Set filter logic [and|or]. 

Edit Address 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/b43715c3a68cd21b54b4be7e6dc81dad423dd55cf53c1f3947706dc1cfa214a1.jpg)


# Support for wildcard SDN connectors in filter configurations

Wildcards are supported for SDN connectors when configuring dynamic address filters. 

The following SDN connector types are currently supported: 

l AWS 

l Azure 

l Google Cloud Platform 

l Kubernetes 

l OpenStack 

l Oracle Cloud Infrastructure 

l VMware ESXi 

# To configure a dynamic address filter for AWS in the GUI:

1. Create the SDN connector: 

a. Go to Security Fabric $>$ External Connectors. 

b. Click Create New. 

c. In the Public SDN section, click Amazon Web Services (AWS). 

d. Configure the settings as needed. 

e. Click OK. 

2. Create the dynamic firewall address: 

a. Go to Policy & Objects $>$ Addresses and select Address. 

b. Click Create new. 

c. Enter a name for the address, then configure the following settings: 

l Set Type to Dynamic. 

l Set Sub Type to Fabric Connector Address. 

l Set SDN Connector to aws1. 

l Set SDN address type to Private. 

l For Filter, click Create, enter Tag.Name=aws*, the click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/36997cf362c003cdc517f09ad9563959885b558204eb1e952bd294ee72b64a8b.jpg)


d. Click OK. 

3. In the address table, hover over the address to view what IPs it resolves to. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/fe83b74ed9015a67053169ec6c7604348d9c18da55ac281011bc36b45dfa8b8f.jpg)


4. In AWS, verify to confirm the IP addresses match. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/e1e16f07f60d8101930855f73310dfd48624417bdbb7d6b92de4abb78713c132.jpg)


# To configure a dynamic address filter for AWS in the CLI:

1. Configure the SDN connector: 

```txt
config firewalladdress edit"aws-address-1" set type dynamic set sdn "aws1" set filter"Tag.Name=aws\* " set sdn-addr-type public next   
end 
```

2. Create the dynamic firewall address and verify where the IP addresses resolve to: 

```txt
config firewalladdress edit"aws-address-1" set type dynamic set sdn "aws1" set filter"Tag.Name=aws\* " set sdn-addr-type public config list edit"18.234.167.123" next edit"3.81.41.167" next edit"52.87.157.127" next end next end 
```

3. In AWS, verify that the IP addresses match. 

# Endpoint/Identity connectors

SSO fabric connectors integrate SSO authentication into the network. This allows users to enter their credentials only once, and have those credentials reused when accessing other network resources through the FortiGate. 

The following fabric connectors are available: 

l Fortinet single sign-on agent on page 4347 

l Poll Active Directory server on page 4348 

l Symantec endpoint connector on page 4349 

l RADIUS single sign-on agent on page 4356 

l Exchange Server connector on page 4360 

# Fortinet single sign-on agent

# To create an FSSO agent connector in the GUI:

1. Go to Security Fabric $>$ External Connectors. 

2. Click Create New. 

3. In the Endpoint/Identity section, click FSSO Agent on Windows AD. 

New External Connector 

Endpoint/ldentity 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/538163a4a85d0b95b79b28ec75c629a9df955a300b0ff179e414bfdce8baec42.jpg)


FSSO Agent on Windows AD 

Connector Setings 

Name 

Primary FSSO agent 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/3bc9b573d91064185312005adaed902d0c10b2c57761f12186ed0f2bc01ca854.jpg)


Collector AgentLocal 

Trusted SSL certificate 

User group source 

Users/Groups 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/3e4261b951eb419951d310cd69ad3f25e03c14b289ffa61d4c61ae85d62c1862.jpg)


0 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/f5bfc17a6c4dcfc6ac58f85f09c104c45e696b2e21e4d34ef4d05db2c269e76b.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/088f1cbf4309321169b545a7c157ee6ee4ca6d28fadac4ba4bb24b1916b30440.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/3ed531e33fcd3067ab6d5719d3012c2a2fc1e809a130045169b895cd46659b4a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/77cc7c7f89f32c98933b0e1d266da1df3dbbfc25d173358f14494e1846972207.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/6fcbad32dfe8e2863bf807e5cedde662fae9976e0430b22e3046e10b09c574ff.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/2d13aa2baaa4480e289c41772a3f1e13cc1d85fe192870a834be7f40921dfc19.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/aab83353937a57b2d51fbec254e39bf460d8bfbd9881f5bbbbd7b49a7e743efc.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/3e94bc7ebf7c4ce9d12163702d4f277872b446cea0846ed02a53b058c48348bc.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/a944f3f9b84b6c3a735204e0481e0e312dbbdcab2cc81cb4f75723ed805db6d8.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/4e11083955a38aa1836b9a3c2f49ed5877e88ed91a9bef6818ac9e32304e7aa6.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/99f16c3e7e3c88abb54f8ebe1de18749a240a184276cf08589635eb40feec83e.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/be3ec52d9857b29923d2c496cf4d8b8e89bf9aa8d5130f4a7ccf1f4452d5e7aa.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/acbb67e164821fc550b297605877e317e224b0afb5b8afaec643d7cd1bc78d44.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/9a212f3ab737fa68ce4d94f31249c64a9d9a49eac2e9ab458744c69f6314da5f.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/f4efe9e42d48efdf84850f5b9bc46786e81328c012923302de2914977c80d2d2.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/46d4fc8b9f30cce02593034e087ee2580d6df4251ad2c32190c1e62736f8fd42.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/e085f04ab0abd7c24866784d6920f82c4831d6e11954e88224d190885344c2c4.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/730b25380c1637bd65ca25c50ec2cdb3c49c72c426175e8566a91fb324a2b822.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/672b68715682808d0bab0d0bb8180af838e1f6a4ce67c75e6f94a00accded714.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/44c09faccc42ce81bfe82e713b8f97896f3ca5f175ece3054621a872a27272e3.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/b8dca7aa276c08c97d6158f2078dacff88d56179134c16be2c5fe344e91cce1b.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/7bb5f17a27645320b3f60be310b2a9fc31fa559601c7dc73fad68b1c8eee0126.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/c86887898eeec63f1715d7b088d030a2e19832f20c0bef1dac27c1fa1371aee3.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/2ac966d43493d5ff7cf3778301eac08500d75c4bdd1797ca0a02bb146dbdd551.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/0631d2a0b013bb757e513f92aea7d87603e5764cc4ce29c2e1d46f143e71681e.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/019032a403461152174fc1b633b48ac9dc691dc79726441934c067a1b74e8172.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/5e8128caca92e7023e4c968e2481cd2fc997acdedae69e80d4a22c80243988f6.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/f62fde0c14674758be61d8ff8723cb7fa1d6148c357dae552f17eca88f28f6c5.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/660a35386e104268b1733cc57c14afc7a8249600cfcf58c5b375d7c8520a766e.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/7bffa184640923a6af85b8ef1bf3d6c614f4c46885aec82f7497dd9f647660b1.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/1ecaa6fc574e1cdc8b62ecd7e10dd8449d630484f5708da8c377a3f1c0653b6d.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/192f9db1234f86bda58f1da0dac6159335da1d7f3b2b4d844f955ec85c9bdf6a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/cd85d1294ce78490b0afb71d153a3d99dd5bb4366c94858650e487d7e4417685.jpg)


# irectory server

The FortiGate unit can authenticate users and allow them network access based on groups membership in Windows Active Directory (AD). 

# To create an AD server connector in the GUI:

1. Go to Security Fabric $>$ External Connectors. 

2. Click Create New. 

3. In the Endpoint/Identity section, click Poll Active Directory Server. 

New External Connector 

Endpoint/ldentity 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/c815f132a96bce4bbf7fbb30eba2aa59f245fd3667b455ffa9ec01cc2197ad4b.jpg)


Poll Active Directory Server 

Connector Settings 

Server IP/Name 

User 

Password 

LDAP server 

Enable pollingO 

API Preview 

aw Amazon Web Services 

Google Cloud Platform 

Microsoft Azure 

m Oracle Cloud Infrastructure 

Cisco Application Centric Infrastructure 

Nuage Virtualized Services Platform £ 

OpenStack Connector 

N5x VMware NSX 

Online Help 

Video Tutorials 

OK 

Cancel 

4. Fill in the Server IP/Name, User, and Password for the AD server. 

5. Select the LDAP server from the list. 

6. If necessary, disable Enable Polling. This can be used to temporarily stop the FortiGate from polling security event logs on the Windows logon server, for troubleshooting purposes. 

7. Click OK. 

# Symantec endpoint connector

With the Fabric connector for Symantec Endpoint Protection Manager (SEPM), you can use the client IP information from SEPM to assign to dynamic IP addresses on FortiOS. 

When communication between FortiGate and SEPM is established, FortiGate polls every minute for updates via TLS over port 8446. You can use the CLI to change the default one minute polling interval. 

For example, you can create a dynamic Fabric Connector IP address subtype and use it in firewall policies as the source address. The dynamic IP address contains all IP addresses sent by SEPM. 

This example shows a dynamic IP address with SEPM and one client PC managed by SEPM using FortiGate as the default gateway. 

# To configure SEPM on a managed client PC:

1. In SEPM, create client packages for client hosts and group them into SEPM groups. 

You can install packages locally on clients or download them directly from SEPM. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/e902dd6c654bc79b57ebb7462e7ca1954d84cdb440c45734c8548ff0778c61d0.jpg)


2. When a package is installed on the client host, the host is considered managed by SEPM. Even if the host has multiple interfaces, only one IP per host is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/133eab44f67a8426d1c78b182ffc50f04b42b5c806d3bde20e34321ab8ef3879.jpg)


# To configure Symantec endpoint connector on FortiGate in the GUI:

1. Go to Security Fabric $>$ External Connectors and click Create New: 

a. In the Endpoint/Identity section, click Symantec Endpoint Protection. 

b. Fill in the Name, and set the Status and Update Interval. 

c. Set Server to the SEPM IP address. 

d. Enter the Username and Password for the server. 

e. To limit the domain or group that is monitored, enter them in the requisite fields. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/f8352aa2c1517057760001bbf7d97c15795f1f43148645b02dc3627be0c54253.jpg)


f. Click OK. 

When the connection is established, you can see a green up arrow in the bottom right of the card. You might need to refresh your browser to see the established connection. 

2. Go to Policy & Objects $>$ Addresses and select Address. 

3. Click Create new: 

a. Fill in the address Name. 

b. Set Type to Dynamic. 

c. Set Sub Type to Fabric Connector Address. 

d. Set SDN Connector to the fabric connector that you just created. 

e. Add Filters as needed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/6f397a605bd34244fc90afed9de6adecb5f806f3c417c24db446b528f41ef734.jpg)


f. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/af9e7e236c9189a5ede5c0820c820da3e32292553bb6bbaf3844239187ef6d44.jpg)


Filter options are only available for active computers that are configured and registered in SEPM. Free-form filters can be created manually by clicking Create and entering the filter, in the format: filter_type $=$ value. 

Possible manual filter types are: GroupName, GroupID, ComputerName, ComputerUUID, and OSName. For example: GroupName=MyGroup. 

4. Go to Policy & Objects $>$ Addresses and hover the cursor over the name of the new address to see the resolved IP addresses of the host. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/da474d0d0790f6066f10ce731f7165d137f4f29268091ddeca69460935b5b8ea.jpg)


5. Go to Policy & Objects $>$ Firewall Policy, click Create New, and add a policy that uses the dynamic IP address. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/3a1239da378d9f86a2c929513dacd7fee4898f624d5bfe8dcb7aa14880e9815c.jpg)


# To verify the configuration:

1. On the client PC, check that it is managed by SEPM to access the Internet. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/5de5da0dc70731ab28af3ae89eb08b8d36d4c072a517e98a9a510b33ef05e59a.jpg)


2. On the FortiGate, you can check in Dashboard $>$ FortiView Sources and Log & Report $>$ Forward Traffic. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/ad95ec878fc66905ae887dd39739a318d1bf0d65a96007fd7dffe210032501f0.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/e3ca11c341487578a0a868479d8b032f70f614d47d65e4b1ee430841846c122e.jpg)


Because this traffic is not authenticated traffic but is based on source IP address only, it is not shown in the GUI firewall monitor or in the diagnose firewall auth list CLI command. 

# To configure Symantec endpoint connector on FortiGate in the CLI:

1. Create the fabric connector: 

```txt
config system sdn-connector  
edit "sepm-217"  
set type sepm  
set server "172.18.60.217"  
set username "admin"  
set password ***  
set status enable  
next  
end 
```

2. Create the dynamic IP address: 

config firewall address  
edit"sepm-ip"  
set type dynamic  
set sdn "sepm-217"  
set filter"ComputerName $\equiv$ win10-1"  
config list  
edit"10.1.100.187" 

```txt
next edit "10.6.30.187" next edit "172.16.200.187" next end next end 
```

3. Add the dynamic IP address to the firewall policy: 

```txt
config firewall policy edit 1 set name "pol1" set srcintf "port2" set dstintf "port1" set srcaddr "sepm-ip" set dstaddr "all" set action accept set schedule "always" set service "ALL" set utm-status enable set ssl-ssh-profile "certificate-inspection" set av-profile "default" set logtraffic all set fsso disable set nat enable next end 
```

# To troubleshoot Symantec SD connector in the CLI:

# diagnose debug application sepmd -1 

Output is sent every minute (default). All IPv4 learned from SEPM. IPv6 also sent but not yet supported. 

```csv
2019-09-09 12:01:09 sepmd sdn connector sepm-217 start updating IP addresses  
2019-09-09 12:01:09 sepmd checking firewall address object sepm-ip, vd 0  
2019-09-09 12:01:09 sepmd sdn connector sepm-217 finish updating IP addresses  
2019-09-09 12:01:09 sepmd reap child pid: 18079  
2019-09-09 12:02:09 sepmd sdn connector sepm-217 prepare to update  
2019-09-09 12:02:09 sepmd sdn connector sepm-217 start updating  
2019-09-09 12:02:09 sepm-217 sdn connector will retrieve token after 9526 secs  
2019-09-09 12:02:09 sym_new_ip_addr ComputerName win10-1  
ComputerUuid AC894D56-BD86-A786-7DDB-7FD98B718AE0, OsName Windows 10  
IP 172.16.200.187  
GroupName My Company\Windows-devtops, GroupId E61FDEA2AC10C80E46D0B31BB58D7CB3  
DomainName Default, DomainId 6C507580AC10C80E5F3CAED5B1711A8E  
2019-09-09 12:02:09 sym_new_ip_addr ComputerName win10-1  
ComputerUuid AC894D56-BD86-A786-7DDB-7FD98B718AE0, OsName Windows 10  
IP 10.6.30.187 
```

```csv
GroupName My Company\Windows-desktops, GroupId E61FDEA2AC10C80E46D0B31BB58D7CB3  
DomainName Default, DomainId 6C507580AC10C80E5F3CAED5B1711A8E  
2019-09-09 12:02:09 sym_new_ip_addr ComputerName win10-1  
ComputerUuid AC894D56-BD86-A786-7DDB-7FD98B718AE0, OsName Windows 10  
IP 10.1.100.187  
GroupName My Company\Windows-desktops, GroupId E61FDEA2AC10C80E46D0B31BB58D7CB3  
DomainName Default, DomainId 6C507580AC10C80E5F3CAED5B1711A8E  
2019-09-09 12:02:09 2001:0000:0000:0000:0000:0000:0000:0187 is not in IPv4 presentation format  
2019-09-09 12:02:09 sepmd sdn connector sepm-217 start updating IP addresses  
2019-09-09 12:02:09 sepmd checking firewall address object sepm-ip, vd 0  
2019-09-09 12:02:09 sepmd sdn connector sepm-217 finish updating IP addresses  
2019-09-09 12:02:09 sepmd reap child pid: 18089  
2019-09-09 12:03:09 sepmd sdn connector sepm-217 prepare to update  
2019-09-09 12:03:09 sepmd sdn connector sepm-217 start updating  
2019-09-09 12:03:09 sepmd sdn connector will retrieve token after 9466 secs  
2019-09-09 12:03:09 sym_new_ip_addr ComputerName win10-1  
ComputerUuid AC894D56-BD86-A786-7DDB-7FD98B718AE0, OsName Windows 10  
IP 172.16.200.187  
GroupName My Company\Windows-desktops, GroupId E61FDEA2AC10C80E46D0B31BB58D7CB3  
DomainName Default, DomainId 6C507580AC10C80E5F3CAED5B1711A8E  
2019-09-09 12:3:33 sym_new_ip_addr ComputerName win10-1  
ComputerUuid AC894D56-BD86-A786-7DDB-7FD98B718AE0, OsName Windows 10  
IP 10.6.30.187  
GroupName My Company\Windows-desktops, GroupId E61FDEA2AC10C80E46D0B31BB58D7CB3  
DomainName Default, DomainId 6C50758OAC1OCE8OE3CAED5B1711A8E  
2019-09-09 12:3:33 sym_new_ip_addr ComputerName win1o-1  
ComputerUuid AC894D56-BD86-A786-7DDB-7FD98B718AEO, OsName Windows 1O  
IP 1O.1.1Oo.187  
GroupName My Company\Windows-desktops, GroupId E61FDEA2AC1OCE8OE46DOB31BB58D7CB3  
DomainName Default, DomainId 6C5O758OACIOC8OE3CAED5B171IA8E  
2O19-oo-oo 12:33:33 oon new ip addr ComputerName wino-1 
```

# To list the SEPM daemon SDN connectors:

```yaml
diagnose test application sepmd 1  
sepm SDN connector list:  
    name: sepm-217, status: enabled, updater_interval: 60 
```

# To list the SEPM daemon SDN filters:

```yaml
diagnose test application sepmd 2  
sepm SDN connector sepm-217 filter list:  
    name: sepm-ip, vd 0, filter 'ComputerName=win10-1' 
```

# Using a self-signed certificate

Users can explicitly specify a certificate or series of certificates for FortiGate to trust during the connection to the Symantec Endpoint Protection Manager (SEPM) server. For example, a self-signed certificate without proper SAN. 

The following new options are added in SEPM sdn-connector: 

<table><tr><td>Option</td><td>Description</td></tr><tr><td>server-cert</td><td>Trust servers that contain this certificate only.</td></tr><tr><td>server-ca-cert</td><td>Trust only those servers whose certificate is directly or indirectly signed by this certificate.</td></tr></table>

When these options are enabled, only the specified certificate or series of certificates will be allowed for SEPM server connection ensuring some level of security by blocking off all unspecified certificates. 

# To specify SEPM certificates:

```tcl
config system sdn-connector  
edit "sepm-217"  
set type sepm  
set server "172.18.60.217"  
set username "admin"  
set password ******  
set status enable  
set server-cert "REMOTE_Cert_1"  
set server-ca-cert "REMOTE_Cert_2"  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/67f5aa7a881ad6271ab946491e8332196fffcf216241a8de580c9b118e368558.jpg)


The server-cert and server-ca-cert options are independent of each other and can be set separately. However, when both options are set, both constraints are applied. 

# RADIUS single sign-on agent

With RADIUS single sign-on (RSSO), a FortiGate can authenticate users who have authenticated on a remote RADIUS server. Based on which user group the user belongs to, the security policy applies the appropriate UTM profiles. 

The FortiGate does not interact with the remote RADIUS server; it only monitors RADIUS accounting records that the server forwards (originating from the RADIUS client). These records include the user IP address and user group. The remote RADIUS server sends the following accounting messages to the FortiGate: 

<table><tr><td>Message</td><td>Action</td></tr><tr><td>Start</td><td>If the information in the start message matches the RSSO configuration on the FortiGate, the user is added to the local list of authenticated firewall users.</td></tr><tr><td>Stop</td><td>The user is removed from the local list of authenticated firewall users because the user session no longer exists on the RADIUS server.</td></tr></table>

You can configure an RSSO agent connector using the FortiOS GUI; however, in most cases, you will need to use the CLI. There are some default options you may need to modify that can only be done in the CLI. 

```typescript
config user radius edit <name> set rsso enable set rsso-radius-response enable set rsso-secret <password> set rsso-endpoint-attribute <attribute> set sso-attribute <attribute> set delimiter {plus | comma} next end 
```

# To configure an RSSO agent connector:

# 1. Create the new connector:

a. Go to Security Fabric $>$ External Connectors. 

b. Click Create New. 

c. In the Endpoint/Identity section, click RADIUS Single Sign-On Agent. The New Fabric Connector pane opens. 

d. Enter the connector name. 

e. Enable Use RADIUS Shared Secret. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/43e49ed82028a18d3abd6eeb261c085164e6b8f33e43629ca78f0d189515777e.jpg)


The value entered in Use RADIUS Shared Secret must be identical to what the remote RADIUS server uses to authenticate when it sends RADIUS accounting messages to the FortiGate. 

# f. Enable Send RADIUS Responses.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/9373099923f2d86b4f72cea5fe3d3a0c9e2d89686c230435e5abda97e4cd3d25.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/7646622d5cad7160a6a372b1d3d02cc20cf6d8001fee0d3b62bb83c8f70210f8.jpg)


You should enable Send RADIUS Responses because some RADIUS servers continue to send the same RADIUS accounting message several times if there is no response. 

g. Click OK. 

2. Edit the network interface: 

a. Go to Network $>$ Interfaces. 

b. Double-click the interface that will receive the RADIUS accounting messages. The Edit Interface pane opens. 

c. In the Administrative Access section, select the RADIUS Accounting checkbox. This will open listening for port 1813 on this interface. The FortiGate will then be ready to receive RADIUS accounting messages. 

d. Click OK. 

3. Create a local RSSO user group: 

a. Go to User & Authentication $>$ User Groups. 

b. Click Create New. 

c. Enter the group name. 

d. For the Type field, click RADIUS Single-Sign-ON (RSSO). 

e. Enter a value for RADIUS Attribute Value. 

This value by default is the class attribute. The FortiGate uses the content of this attribute in RADIUS accounting start messages to map a user to a FortiGate group, which then can be used in firewall policies. 

In this example configuration, the FortiGate will only add a remote RADIUS user to the local firewall user list if the class attribute in the RADIUS accounting START message contains the value group1. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/c8f7fb411ddfbd999b89c82cb236f178ae62493cd43d4aa6e4d69705adff882a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/2bb02f853d1b7787a7ef11d88dbcb1d0bfa8e9ab35108373801e94275a942abc.jpg)


If your users are in multiple groups, you will need to add multiple local RSSO user group. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/77767cb2431373ba1ed0561078e8b55408077871f5f2a65f2348c3b99ab1a9ac.jpg)


If the RADIUS attribute value used to map users to a local RSSO group is different than the RADIUS attribute in the RADIUS accounting messages forwarded by the server, you must change it in the CLI. 

f. Click OK. 

4. Edit the local RSSO agent to modify default options using the CLI. 

For example, the default value for rsso-endpoint-attribute might work in common remote access scenarios where users are identified by their unique Calling-Station-Id, but in other scenarios the user name might be in a different attribute. 

```txt
config user radius edit "Local RSSO Agent" set rsso-endpoint-attribute <attribute> set sso-attribute <attribute> next end 
```

5. Add the local RSSO user group to a firewall policy. 

# Verifying the RSSO configuration

Verification requires a working remote RADIUS server configured for RADIUS accounting forwarding and wireless or wired clients that use RADIUS for user authentication. 

For a quick test, you can use one of the publicly available RADIUS test tools to send RADIUS accounting start and stop messages to the FortiGate. You can also use radclient. 

# To verify the RSSO configuration:

1. In radclient, enter the RADIUS attributes. These attributes are then executed with the FortiGate IP parameters (sends accounting messages to port 1813) and shared password you configured. -x is used for verbose output: 

root@ControlPC:~# echo "Acct-Status-Type =Start, Framed-Ip-Address=10.1.100.185, User-Name=test2, Acct-Session-Id=0211a4ef, Class=group1, Calling-Station-Id=00-0c-29-44-BE-B8" | radclient -x 10.1.100.1 acct 123456   
Sending Accounting-Request of id 180 to 10.1.100.1 port 1813 Acct-Status-Type = Start Framed-IP-Address = 10.1.100.185 User-Name = "test2" Acct-Session-Id = "0211a4ef" Class $=$ 0x67726f757031 Calling-Station-Id $=$ "00-0c-29-44-BE-B8"   
rad_recv: Accounting-Response packet from host 10.1.100.1 port 1813, id=180, length=20 root@ControlPC:~# 

2. Verify that the user is in the local firewall user list with the correct type (rsso) and local firewall group (rsso-group1): 

```txt
diagnose firewallauth1   
10.1.100.185，test2 type:rsso,id:0,duration:5,idled:5 flag(10):radius server:vdom1 packets:in0out0,bytes:in0out0 group_id:3 group_name:rsso-group-1   
-----1listed,0filtered------ 
```

# Exchange Server connector

FortiGate can collect additional information about authenticated users from corporate Microsoft Exchange Servers. After a user logs in, the additional information can be viewed in various parts of the GUI. 

The Exchange connector must be mapped to the LDAP server that is used for authentication. 

The following attributes are retrieved: 

<table><tr><td>USER_INFO_FULL_NAME</td><td>USER_INFOCOMPANY</td><td>USER_INFO_CITY</td></tr><tr><td>USER_INFO_FIRST_NAME</td><td>USER_INFODEPARTMENT</td><td>USER_INFO_STATE</td></tr><tr><td>USER_INFO_LAST_NAME</td><td>USER_INFOGROUP</td><td>USER_INFO_POSTAL_CODE</td></tr><tr><td>USER_INFO_LOGON_NAME</td><td>USER_INFOTITLE</td><td>USER_INFO_COUNTRY</td></tr><tr><td>USER_INFO_telePHONE</td><td>USER_INFOMANAGER</td><td>USER_INFOACCOUNT_EXPIRES</td></tr><tr><td>USER_INFO_EMAIL</td><td>USER_INFO_STREET</td><td></td></tr><tr><td>USER_INFO_USER PHOTO</td><td>USER_INFO_POSTOFFICEBOX</td><td></td></tr></table>

Kerberos Key Distribution Center (KDC) automatic discovery is enabled by default. The FortiGate must be able to use DNS to resolve the KDC IP addresses, otherwise the FortiGate will be unable to retrieve additional user information from the Exchange Server. 

KDC automatic discovery can be disabled, and one or more internal IP addresses that the FortiGate can reach can be configured for KDC. 

The Override server IP address is enabled when the IP address of the Exchange server cannot be resolved by DNS and must be entered manually. 

# To configure an Exchange connector in the GUI:

1. Go to Security Fabric $>$ External Connectors and click Create New. 

2. In the Endpoint/Identity section, click Exchange Server. 

3. Set Name to exchange140. 

4. Set Exchange account to Administrator@W2K8-SERV1.FORTINET-FSSO.COM. 

Administrator is the username, W2K8-SERV1 is the exchange server name, and FORTINET-FSSO.COM is the domain name. 

5. Set Password to the password. 

6. Enable Override server IP address and set it to 10.1.100.140. 

7. Ensure that Auto-discover KDC is enabled. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/6774e857018212aeba8905849949384a20f02ba63949d9df9abcc8ac8af72c8a.jpg)


If Auto-discover KDC is disabled, one or more KDC IP addresses can be manually entered. 

8. Click OK. 

# To link the connector to the LDAP server in the GUI:

1. Go to User & Authentication $>$ LDAP Servers. 

2. Edit an existing LDAP server, or click Create New to create a new one. 

3. Enable Exchange server, and select the connector from the list. 

4. Configure the remaining settings as required. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/62579c4430cdce8ab0d61dceefd6c90625371952c39da6f79aed5227f9397e12.jpg)


5. Click OK. 

# To configure an Exchange connector with automatic KDC discovery in the CLI:

```batch
config user exchange  
edit "exchange140"  
set server-name "W2K8-SERV1"  
set domain-name "FORTINET-FSSO.COM"  
set username "Administrator"  
set password ***  
set ip 10.1.100.140  
set auto-discover-kdc enable  
next  
end 
```


To link the connector to the LDAP server in the CLI:


```fortran
config user ldap
edit "openldap"
set server "172.18.60.213"
set cnid "cn"
set dn "dc=fortinet-fsso,dc=com"
set type regular
set username "cn=Manager,dc=fortinet-fsso,dc=com"
set password*****
set group-member-check group-object
set group-object-filter "&(objectclass=groupofnames)(member=*))"
set member-attr "member"
set user-info-exchange-server "exchange140"
next
end 
```

# Verification


To verify that KDC auto-discovery is working:


```txt
# diagnose wad debug enable category all
# diagnose wad debug enable level verbose
# diagnose debug enable
# diagnose wad user exchange test-auto-discover 
```

wad_diag_session.acceptor(3115): diag socket 20 accepted. _wad_fmem_open(557): fmem $= 0$ x12490bd8, fmem_name $\equiv$ 'cmem 9188 bucket', elm sz $= 9188$ , block sz $= 73728$ overhead $= 0$ , type $=$ advanced   
Starting auto-discover test for all configured user-exchanges. [NOTE]: If any errors are returned, try manually configuring IPs for the reported errors.   
wad_rpc_nspi_test_autodiscover_kdc(1835): Starting DNS SRV request forsrv(0x7f938e052050) query(_ kerberos._udp.FORTINET-FSSO.COM)   
wad_dns_send_srv_query(705): 1:0: sending DNS SRV request for remote peer _kerberos._udp.FORTINETFSSO.COM id $= 0$ 1: DNS response received for remote host _kerberos._udp.FORTINET-FSSO.COM req-id $= 0$ wad_dns_scan_srv_resp(409): _kerberos._udp.FORTINET-FSSO.COM: resp_type(SUCCESSION) svr[0]: name(w2k12-serv1.fortinet-fsso.com) port(88) priority(0) weight(100) addr[0]: 10.1.100.131 addr[1]: 10.6.30.131 addr[2]: 172.16.200.131 addr[3]: 2003::131 addr[4]: 2001::131 svr[1]: name(fsso-core-DC.Fortinet-FSSO.COM) port(88) priority(0) weight(100) addr[0]: 10.6.30.16 addr[1]: 172.16.200.16 svr[2]: name(w2k12-serv1.Fortinet-FSSO.COM) port(88) priority(0) weight(100) addr[0]: 10.1.100.131 addr[1]: 172.16.200.131 

```txt
addr[2]: 10.6.30.131  
addr[3]: 2001::131  
addr[4]: 2003::131  
wad_rpc_nspi_dns_onDiscover_kdc_done(1787): Received response for DNS autodiscover req (0x7f938dfe8050) query(_kerberos._udp.FORTINET-FSSO.COM) n_rsp(3)  
Completed auto-discover test for all configured user-exchanges. 
```

# To check the collected information after the user has been authenticated:

1. In the GUI, go to Dashboard $>$ Assets & Identities, expand the Firewall Users widget, and hover over the user name. 

2. In the CLI, run the following diagnose command: 

```txt
# diagnose wad user info 20 test1
'username' = 'test1'
'sourceip' = '10.1.100.185'
'vdom' = 'root'
'cn' = 'test1'
'givenName' = 'test1'
'sn' = 'test101'
'userPrincipalName' = 'test1@Fortinet-FSSO.COM'
'telephoneNumber' = '604-123456'
'mail' = 'test1@fortinet-fsso.com'
'thumbnailPhoto' = '/tmp/wad/user_info/76665fff62FFFFFF75ff68FFFFFFfa'
'company' = 'Fortinet'
'department' = 'Release QA'
'memberOf' = 'CN=group321,OU=Testing,DC=Fortinet-FSSO,DC=COM'
'memberOf' = 'CN=g1,OU=Testing,DC=Fortinet-FSSO,DC=COM'
'memberOf' = 'CN=group21,OU=Testing,DC=Fortinet-FSSO,DC=COM'
'memberOf' = 'CN=group1,OU=Testing,DC=Fortinet-FSSO,DC=COM'
'manager' = 'CN=test6,OU=Testing,DC=Fortinet-FSSO,DC=COM'
'streetAddress' = 'One Backend Street 1901'
'l' = 'Burnaby'
'st' = 'BC'
'postalCode' = '4711'
'co' = 'Canada'
'accountExpires' = '9223372036854 
```

If the results are not as expected, verify what information FortiGate can collect from the Exchanger Server: 

```txt
diagnose test application wad 2500  
# diagnose test application wad 162 
```

# External feeds

The FortiGate dynamically imports an external list from an HTTP/HTTPS server in the form of a plain text file. The imported list is then available as an external feed, which can be used to enforce special security requirements, such as long-term policies to always allow or block access to certain websites, or short-term requirements to block access to known compromised locations. The external feeds are dynamically synchronized and are updated periodically so that any changes are immediately imported by FortiOS. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/445cc908e4c346c85aab2c43948acb660ccede73d3624c1be6056d743d6139be.jpg)


If the FortiGate loses connectivity with the external server, the external feed will continue to function despite the Connection Status error or reboot. However, the external feed will not be updated and no new entries will be added until the connection is re-established. 

FortiOS also supports STIX/TAXII format. See STIX format for external feeds on page 4395 for more information. 

There are five types of external feeds: 

<table><tr><td>FortiGuard Category</td><td>The FortiGate dynamically imports a text file from an external server, which contains one URL per line. See FortiGuard category external feed on page 4378 for more information.</td></tr><tr><td>IP Address</td><td>The FortiGate dynamically imports a text file from an external server, which contains one IP/IP range/subnet per line. See IP address external feed on page 4381 for more information.</td></tr><tr><td>Domain Name</td><td>The FortiGate dynamically imports a text file from an external server, which contains one domain per line. Simple wildcards are supported. See Domain name external feed on page 4384 for more information.</td></tr><tr><td>MAC Address</td><td>The FortiGate dynamically imports a text file from an external server, which contains one MAC address, MAC range, or MAC OUI per line. See MAC address external feed on page 4387 for more information.</td></tr><tr><td>Malware Hash</td><td>The FortiGate dynamically imports a text file from an external server, which contains one hash per line in the format &lt;hex hash&gt; [optional hash description]. Each line supports MD5, SHA1, and SHA256 hex hashes. See Malware hash external feed on page 4389 for more information.</td></tr></table>

Additionally, the EMS external feed is integrated with FortiClient EMS, but it is not configured in the same way as the preceding feeds: 

# EMS External Feed

A FortiGate can pull malware external feeds from FortiClient EMS, which in turn receives malware hashes detected by FortiClient. The malware hash can be used in an antivirus profile when AV scanning is enabled with block or monitor actions. See Malware external feed from EMS on page 2113 for an example. 

FortiManager can host external feeds. See External resources in the FortiManager Administration Guide. 

# External resources file format

File format requirements for a HTTP/HTTPS external resources file: 

l The file is in plain text format with each URL list, IP address, domain name, or malware hash occupying one line. 

Comments can be added by using the number sign, for example: # This is a test. 

l The file is limited to a maximum size and entry limit, based on the device model; see External resource entry limit on page 4366. 

l The external resources update period can be set to 1 minute, hourly, daily, weekly, or monthly (43200 min, 30 days). 

l The external resources type as category (URL list) and domain (domain name list) share the category number range 192 to 221 (total of 30 categories). 

l There is no duplicated entry validation for the external resources file (entry inside each file or inside different files). 

l If the number of entries exceed the limit, a warning is displayed. Additional entries beyond the threshold will not be loaded. 

For URL list (type $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ category): 

l The scheme is optional, and will be truncated if found; https:// and http:// are not required. 

l Wildcards are allowed at the beginning or end or the URL, for example: *.domain.com or domain.com.*. 

l IDN and UTF encoding URL are supported . 

l The URL can be an IPv4 or IPv6 address. An IPv6 URL must be in [ ] format. 

l If using an IP address, it cannot be a private IP address. 

For IP address list (type $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ address): 

l The IP address can be a single IP address, subnet address, or address range. For example, 192.168.1.1, 192.168.10.0/24, or 192.168.100.1-192.168.100.254. 

l The address can be an IPv4 or IPv6 address. An IPv6 address does not need to be in [ ] format. 

For domain name list (type $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ domain): 

l Simple wildcards are allowed in the domain name list, for example: *.test.com. 

l IDN (international domain name) is supported. 

For MAC address list (type $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ mac-address): 

l The MAC address can be a single MAC address, MAC OUI, or MAC range. For example, 01:01:01:01:01:01, 8c:aa:b5, or 01:01:01:01:01:01-01:01:02:50:20:ff. 

l The hexadecimal digits in MAC address must only be separated by colons. 

For malware hash list (type $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ malware): 

l The malware hash list follows a strict format in order for its contents to be valid. Malware hash signature entries must be separated into each line. A valid signature must follow this format: 

```txt
MD5 Entry with hash description  
aa67243f746e5d76f68ec809355ec234 md5_sample1  
# SHA1 Entry with hash description 
```

```txt
a57983cb39e25ab80d7d3dc05695dd0ee0e49766 sha1_sample2   
#SHA256 Entry with hash description ae9bc0b4c5639d977d720e4271da06b50f7c60d1e2070e9c75cc59ab30e49379 sha256_sample1   
#Entry without hash description 0289b0d967cb7b1fb1451339c7b9818a621903090e0020366ab415c549212521   
#Invalid entries 7688499dc71b932feb126347289c0b8a_md5_sample2 7614e98badca10b5e2d08f8664c519b7a906fdb5180ea5d04a82fce9796a4b87sha256_sample3 
```

# To determine the external resource table size limit for your device:

```txt
print tablesize   
...   
system external -resource: 0 256 512 0   
... 
```

In this example, a FortiGate 60E has a global limit of 512 and a per-VDOM limit of 256. A FortiGate 60E can configure up to 512 feeds. The total number of feeds is limited by the available memory on the device. 

# External resource entry limit

The external resource entry limit is global, and file size restrictions change according to the device model. If VDOMs are enabled, global entries are counted first, then VDOM entries in alphabetical order based on the VDOMs' names. 

If more than the maximum number of entries are added, the most recently added entries are truncated unless the order is manually changed. The entry order can be changed using the move CLI command. For example: 

```ruby
config system external-resource
move "entry2" before "entry1"
end 
```

The maximum number of each type of entry and the file size limit for each model range are as follows: 

<table><tr><td></td><td>High-End (Data Center)</td><td>Mid-Range (Campus)</td><td>Entry-Level (Branch)</td></tr><tr><td>Category</td><td>2 000 000</td><td>300 000</td><td>150 000</td></tr><tr><td>IP address</td><td>5 000 000</td><td>1 000 000</td><td>300 000</td></tr><tr><td>Domain</td><td>5 000 000</td><td>3 000 000</td><td>1 000 000</td></tr><tr><td>MAC</td><td>1 000 000</td><td>1 000 000</td><td>1 000 000</td></tr><tr><td>File size limit (MB)</td><td>128</td><td>64</td><td>32</td></tr></table>

For example, a FortiGate 601E, a mid-range device, is configured as follows: 

l global VDOM: One external feed, g-category-push, with one entry. 

l root VDOM: One external feed, r-category-push, with one entry. 

l vd1 VDOM: Two external feeds, v-category-300000 with 300000 entries first, and v-category-push with one entry second. 

l vd2 VDOM: One external feed, z-category-push, with one entry. 

There are more than 300000 entries, so some of the entries will be truncated. 

l The global VDOM is counted first, so its entry is kept: 

```txt
FGT (global)# diagnose sys external-resource stats  
name: g-category-push; uuid_idx: 606; type: category; update_method: push; total lines: 1;  
valid lines: 1; error lines: 0; used: no; buildable: 1; total in count file: 1; 
```

l The root VDOM is alphabetically before the vd1 and vd2 VDOMs, so its entry is kept: 

```txt
FGT(root)# diagnose sys external-resource stats  
name: g-category-push; uuididx: 606; type: category; update_method: push; total lines: 1;  
valid lines: 1; error lines: 0; used: no; buildable: 1; total in count file: 1;  
name: r-category-push; uuididx: 746; type: category; update_method: push; total lines: 1;  
valid lines: 1; error lines: 0; used: no; buildable: 1; total in count file: 1; 
```

l The vd1 VDOM is next alphabetically. The maximum number of entries is 300000, so 299998 entries from the v-category-3000000 external feed are kept, and no entries from the v-category-push feed: 

```txt
FGT (vd1)# diagnose sys external-resource stats  
name: g-category-push; uuididx: 606; type: category; update_method: push; total lines: 1;  
valid lines: 1; error lines: 0; used: no; buildable: 1; total in count file: 1;  
name: v-category-300000; uuididx: 863; type: category; update_method: feed; truncated total  
lines: 300000; valid lines: 299999; error lines: 1; used: no; buildable: 299998; total in  
count file: 300000;  
name: v-category-push; uuididx: 868; type: category; update_method: push; total lines: 1;  
valid lines: 1; error lines: 0; used: yes; buildable: 0; total in count file: 1; 
```

l The vd2 VDOM is last alphabetically and the maximum number of entries has already been reached, so all of its entries are truncated: 

```txt
FGT (vd2)# diagnose sys external-resource stats  
name: g-category-push; uuididx: 606; type: category; update_method: push; total lines: 1;  
valid lines: 1; error lines: 0; used: no; buildable: 1; total in count file: 1;  
name: z-category-push; uuididx: 989; type: category; update_method: push; total lines: 1;  
valid lines: 1; error lines: 0; used: no; buildable: 0; total in count file: 1; 
```

# Configuring an external feed

An external feed can be configured on the Security Fabric $>$ External Connectors page. After clicking Create New, there are five external feed options available: FortiGuard Category, IP Address, Domain Name, MAC Address, and Malware Hash. When configuring the external feed settings, the Update method can be either a pull method (External Feed) or a push method (PUSH API). 

This topic includes example external feed configurations: 

l Configuring an external feed with an external feed update 

l Configuring external feed authentication 

l Configuring an external feed with a push API update 

l Configuring mTLS client certification on page 4376 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/f31ead4347c158a3f08ab950ad6a1123fba11ea794b520fc27ae39a058dd1758.jpg)


When multi-VDOM mode is enabled, external feed connectors can be defined in the global VDOM or within a VDOM. See External feed connectors per VDOM on page 4391 for example configurations. 

# Configuring an external feed with an external feed update

The external feed will periodically fetch entries from the URI using HTTP or HTTPS. 

# To configure the external feed in the GUI:

1. Go Security Fabric $>$ External Connectors and click Create New. 

2. In the External Feeds section, select the required feed type. 

3. Configure the connector settings: 

<table><tr><td>Status</td><td>Enable/disable the connector.</td></tr><tr><td>Name</td><td>Enter a name for the external feed connector.</td></tr><tr><td>Update method</td><td>Select External Feed.</td></tr><tr><td>URL of external resource</td><td>Enter the link to the external resource file. HTTP, HTTPS, and STIX protocols are supported.</td></tr><tr><td>HTTP basic authentication</td><td>Enable/disable basic HTTP authentication. When enabled, enter the username and password in the requisite fields. See Configuring external feed authentication for more information.</td></tr><tr><td>Refresh Rate</td><td>The time interval to refresh the external resource, in minutes (1 - 43200, default = 5).The applicable external feed will be triggered to refresh between 0 minutes and the configured value. When the refresh is triggered, if another task is being processed be the schedule worker, the refresh task will be added to the queue.</td></tr><tr><td>Comments</td><td>Optionally, enter a description of the connector.</td></tr></table>

4. Click OK. 

# To configure the external feed in the CLI:

```tcl
config system external-resource  
edit <name>  
    set status {enable | disable}  
    set type {category | address | domain | malware}  
    set update-method {feed | push} 
```

```tcl
set category <integer, 192-221>   
set username <string>   
set password <string>   
set client-cert-auth {enable | disable}   
set comments <string>   
\*set resource <resource-uri>   
set user-agent <string>   
set server-identity-check {none | basic | full}   
\*set refresh-rate <integer>   
set source-ip <ip address>   
set source-ip-interface <string>   
set interface-select-method {auto | sdwan | specify}   
next   
end 
```

The parameter marked with an asterisk $( ^ { * } )$ is mandatory and must be filled in. The category parameter must be set when the type is either category or domain. Other parameters have either default values or are optional. 

To improve the security of the connection, it is recommended to enable server certificate validation (server-identity-check) either in basic or full mode. 

# Configuring external feed authentication

External feed connectors support username and password authentication. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/05545f5c8133f31d350da6d7d1bc1e85003d14c2f43bb4dee38d7a546f417a94.jpg)


The HTTP basic authentication field is only visible when the Update method is set to External Feed. 

# To enable username and password authentication in an external feed connector:

1. Go Security Fabric $>$ External Connectors. 

2. Click Create New, or edit an existing external feed connector. 

3. Enable HTTP basic authentication. 

4. Enter the Username and Password. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/95448598a05e0c167c19e1ebfc1d43b425e2e114bdf0fec1cb626603aaa69075.jpg)


# 5. Click OK.

# HTTP header

Additional headers can be included in the user-agent field. Use \r\n to separate the URL headers, for example: 

# set user-agent "Firefox\r\nheader1: test1\r\nheader2: test2" 

Sample request: 

```txt
HTTP request: http  
GET /filetypes/test.tar.gz HTTP/1.1  
Host: 172.17.219.10  
User-Agent: Firefox  
header1: test1  
header2: test2  
Accept: */*  
Connection: close 
```

External feed connectors use this functionality to support authentication using an API key. The API key authentication can only be configured in the CLI with the set user-agent command. The API key must be appended with user-agent in the following format: “user-agent\r\nAPI-Key:SecretAPIkey”. API keys are typically used for programmatic access to the resource by an authorized requester. See What Is an API Key in the Fortinet Cyber Glossary for more information. 

# To enable API key authentication in an external feed connector:

1. Configure the external feed. See Configuring an external feed with an external feed update on page 4368. 

2. Configure the user-agent with an API key: 

```txt
config system external resources edit <name> set user-agent "Firefox\r\nAPI-Key:abcdef12345" next end 
```

See Using the AusCERT malicious URL feed with an API key on page 4397 for an example. 

# Configuring an external feed with a push API update

The external feed receives entry updates from webhook requests to the FortiGate REST API. This method provides the code samples needed to perform add, remove, and snapshot operations. 

In the following example, a FortiGuard Category external feed is used to show the different API push options. A FortiGuard license is required when using a FortiGuard Category external feed in a web filter profile in a policy in NGFW profile or policy mode. 

# To configure the external feed in the GUI:

1. Go to Security Fabric $>$ External Connectors and click Create New. 

2. In the External Feeds section, click FortiGuard Category. 

3. Enter a name. 

4. Set the Update method to Push API. 

5. Click OK. The External Feed Push API Information pane opens that contains the following fields: 

l URL: the FortiGate's API URL to call in order to perform the update. 

l API admin key: when an API administrator user is configured on the FortiGate, an API admin key will be associated with the API administrator. Input the API key to see the final cURL request. 

l Push command: select one of three push methods. 

l Add: add the specified entries to the external feed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/588410204bc2bc58362ff5354cc0c7f84005d4cd2f11317569359707a0389d4d.jpg)


l Remove: remove the specified entries from the external feed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/4c478b3bb3a7e4ee67b80f3bc92de7b83c610317bf10003ebc9da7410c83ff4a.jpg)


l Snapshot: replace the external feed with all specified entries. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/27e8b4b4b4c5d4967c663f65e799a53d06f34108d60931c5b648108d63594637.jpg)


l Entries: enter the entries separated by a comma (,) to be applied to the FortiGuard Category external feed list. 

l Sample cURL request: copy this cURL command to perform the push API update on the FortiGate against the list (cccccccc). 

See REST API administrator on page 3430 for more information. 

6. Copy the content in the Sample cURL request field (Add is used in this example). 

7. Click OK. 

8. On a client, generate the API request for the external feed. 

# To configure the external feed in the CLI:

```txt
config system external-resource edit "cccccc" set update-method push set category 201 
```

```txt
next end 
```

# To use the API in the CLI:

```markdown
# diagnose system external-resource {push-add | push-remove | push-snapshot} <ext_name> <entry> 
```

# To use the API with a JSON file:

```txt
diagnose sys external-resource push-api-jscript-monnds   
{ "commands":[ <Array:Mandatory> {<Object:Mandatory> name":String:Mandatory,Example:"AWS_MALWAREFEED"> "command":String:mandatory,Options:"add", "remove", "snapshot"> , entries": [ Array:Mandatory> String:Mandatory,Example:"10.100.1.1"> ] } 1 
```

# Sample:

```txt
# diagnose sys external-resource push-api-jason Commands '{"commands": 
[{"name":"test","command":"add","entries":[10.10.10.1","10.10.10.2]}\}, 
{ "name":"test","command":"whatever","entries":[10.10.10.3","10.10.10.4]}\}
command returned:EXT_RESOURCE_PUSH_CMD_RETURN_OK
Returned json:
{
    "name":"test",
    "command":"add",
    "status":"success",
};
{
    "name":"test",
    "command":"whatever",
    "error":"Invalid command.,
    "status":"error"
} 
```

# To use the API with a Postman REST client:

1. Create an API administrator in FortiOS with write access. 

2. Ensure the API token is generated. 

3. Configure the external resource list as needed. 

4. In the Postman client, create a new request, set the HTTP method to POST, enter the URL. 

5. Configure the access token using one of the following methods: 

l To use the bearer token: click the Authorization tab, set the Type to Bearer, and enter the REST API administrator token. 

l To use the access_token parameter: click the Params tab and enter the access_token key-value pair (access_token and <key>). 

6. Click the Body tab and configure the following: 

a. Select raw and set the input type to JSON. 

b. Insert the JSON data payload. 

7. Click Send to send the POST request. If there is a response, the response body appears. For example, 

```txt
POST https://172.18.52.153/api/v2/monitor/system/external-resource/dynamic?access_token=g1mnfs8bzxk5hf8Qwcz4kx7yn3jHmG&vdom=vd1  
Content-Type: application/json  
User-Agent: PostmanRuntime/7.29.2  
Accept: */*  
Postman-Token: 04e10736-190e-4119-92e1-04e91bf99c10  
Host: 172.18.52.153  
Accept-Encoding: gzip, deflate, br  
Connection: keep-alive  
Content-Length: 485  
{  
    "commands": [  
        {  
            "name":"ip",  
            "command":"add",  
            "entries": [  
                "10.10.10.1",  
                "10.10.10.2"  
            ]  
        },  
    {  
        "name":"fqdn",  
        "command":"remove",  
        "entries": [  
            "10.10.10.1",  
            "10.10.10.2"  
        ]  
    },  
    {  
        "name":"fortiguard",  
        "command":"snapshot",  
        "entries": [  
            "10.10.10.1",  
            "10.10.10.2"  
        ]  
    }  
} 
```

```txt
date: Fri, 22 Jul 2022 21:10:39 GMT  
x-frame-options: SAMEORIGIN  
content-security-policy: frame-ancestors 'self'  
x-xss-protection: 1; mode=block  
cache-control: no-cache, must-revalidate  
content-length: 480  
content-type: application/json  
Connection: keep-alive  
{  
    "http_method":"POST",  
    "results": [  
        {  
            "name":"ip",  
            "command":"add",  
            "status":"success" },  
        {  
            "name":"fqdn",  
            "command":"remove",  
            "status":"success" },  
        {  
            "name":"fortiguard",  
            "command":"snapshot",  
            "status":"success" },  
    ],  
    "vdom":"vd1",  
    "path":"system",  
    "name":"external-resource",  
    "action":"dynamic",  
    "status":"success",  
    "serial":"FG6H1E5819900000",  
    "version":"v7.2.1",  
    "build":1254 
```

# Viewing the update history

To review the update history of an external feed, go to Security Fabric $>$ External Connectors, select a feed, and click Edit. The Last Update field shows the date and time that the feed was last updated. 

Click View Entries to view the current entries in the list. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/601d08c1a15542e676628636f26475b58a47453c2908a337d5cf5f9ce7d7445e.jpg)


# Configuring mTLS client certification

Administrators can configure and define a trusted client certificate for mutual TLS (mTLS) authentication in the CLI. This enhances security for the external feed server when connecting to an HTTPS external resource. 

During configuration of external resources, a client certificate can be configured that is signed and trusted by a remote mTLS server. When the server asks for client certification upon connection, FortiOS will use the configured client certificate in the TLS handshake process and pass the mTLS authentication. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/3dcce66e141cb3cd26df33c57f0e218a7f238e9edc40798c777af0bf00668221.jpg)


If FortiOS cannot provide the correct certificate, the server may choose to deny or accept the connection based on its authentication protocol. Therefore, it is crucial to specify client certificate authentication when connecting to an mTLS server. This requirement does not apply if the server is not using mTLS. 

# To configure client certification mTLS in the CLI:

```txt
config system external-resource  
edit "mTLS"  
set type address  
set client-cert-auth enable  
set client-cert <mTLS_client>  
set resource <HTTPS external resource>  
next  
end 
```

# To configure client certification mTLS in the GUI:

1. Go to Security Fabric $>$ External Connectors. 

2. Click Create New. 

3. Select External Feeds > IP Address. 

4. Set the Status to Enabled. 

5. Enable Client certificate authentication and select the mTLS client certificate from the dropdown list. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/f3c2c3233bf863bb2974c0499f3303823a024ff551e35b421c042181896c0a4a.jpg)


If the mTLS client certificate has not yet been created, click Create and proceed with the configuration. 

# 6. Configure other settings, as needed.

New External Connector 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/afddf1228790f701e465e06b042b90428a757769b62bc5f6238e6add4f3b3dcb.jpg)


IP Address 

Connector Settings 

Status 

Name 

Update method 

URL of external resource 

HTTP basic authentication 

Client certificate authentication 

Refresh rate 

Comments 

Enabled 

mTLS 

Externalfeed 

Disabled 

Push API 

10.10/ext/513-IP.txt 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/ed868d95350242b79008fde893b70eff84c41c36eb52098e0e60a8bb08094dcf.jpg)


mTLS_client mTLS_client 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/e9e9db191a4a1cf29743fe06f9884a8d9a1814de66fe317f6790653fa9ea32d3.jpg)


OK 

Cancel 

# 7. Click OK.

Logs related to the mTLS client certificate authentication can be found in Log & Report $>$ System Events > Logs. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/35b594535930bced5e4c1097b3d8fa647d514a819f4d7e20f5b0b975c7bc004d.jpg)


# FortiGuard category external feed

A FortiGuard category external feed is a dynamic list that contains URLs and is periodically updated from an external server. The list is stored in text file format on an external server. After the FortiGate imports this list, it becomes available as a category in the Remote Categories group of web filter profiles that can be used to block or monitor URLs matching this category. A category external feed can also be used solely or grouped with other categories to be used for exemptions within an SSL/SSH profile that performs full SSL inspection. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/116a30569baa763640fd458af370f66b80bd8fccf97748524a3477d6f0e421c0.jpg)


A FortiGuard license is required when using a FortiGuard Category external feed in a web filter profile in a policy in NGFW profile or policy mode. 

Multiple custom categories can be defined by creating a FortiGuard category external feed for each category. 

Text file example: 

```txt
http://example/com.url  
https://example.com/url  
http://example.com:8080/url 
```

The file contains one URL per line. See External resources file format for more information about the URL list formatting style. 

# Example configuration

In this example, a list of URLs is imported using the FortiGuard category external feed. The newly created external feed is set to block in the web filter profile, and the web filter profile is applied to a firewall policy. Any traffic that passes through the FortiGate and matches the URLs in the external feed list will be dropped. 

# To configure a FortiGuard category external feed in the GUI:

1. Go to Security Fabric $>$ External Connectors and click Create New. 

2. In the External Feeds section, click FortiGuard Category. 

3. Set the Name to Custom-Remote-FGD. 

4. Set the Update method to External Feed. 

5. Set the URL of external resource to https://192.168.10.13/Override_URLs.txt. 

6. Configure the remaining settings as needed, then click OK. 

7. Edit the connector, then click View Entries to view the URL in the feed, which is https://www.facebook.com. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/a95830b1f4136189cd4e069db3f336ce405cf26ade98f90b250cb5a5a33c0b86.jpg)


# To configure a FortiGuard category external feed in the CLI:

```txt
config system external-resource  
edit "Custom-Remote-FGD"  
set type category  
set category 192  
set resource "https://192.168.10.13/Override URLs.txt"  
set server-identity-check {none | basic | full}  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/2d8d81aea73f37983a2c549e9167ad8b6e40bf49112b4832a996bd7358b084b8.jpg)


To improve the security of the connection, it is recommended to enable server certificate validation (server-identity-check) either in basic or full mode. By default, it is set to none. 

# To apply a FortiGuard category external feed in a web filter profile:

1. Go to Security Profiles $>$ Web Filter and create a new web filter profile, or edit an existing one. 

2. Enable FortiGuard Category Based Filter. 

3. In the Remote Categories group, set the action for the Custom-Remote-FGD category to Block. 

4. Configure the remaining settings as needed, then click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/b43939b8ee8c079b032a0e0880fb363eb27355d77454e5a0e1236048ec29f9bc.jpg)


Selecting the Allow action for the FortiGuard Category Based Filter does not actually allow the category. It merely implies that no filter has been applied. We recommend avoid using the Allow action for remote categories, as it will not override the original action specified in the FortiGuard Category Based Filter. The Monitor and Block actions for remote categories can override the original action specified in the FortiGuard Category Based Filter. 

# To apply the web filter profile in a firewall policy:

1. Go to Policy & Objects $>$ Firewall Policy and create a new policy, or edit an existing one. 

2. Configure the policy fields as required. 

3. Under Security Profiles, enable Web Filter and select the profile used in the previous procedure. 

4. Enable Log Allowed Traffic. 

5. Click OK. 

URLs that match the FortiGuard category external feed list are rated as the FortiGuard category external feed, overriding their original domain rating. Use the FortiGuard Web Filter Lookup to check the original category of a URL. 

# To view the web filer logs:

1. Go to Log & Report $>$ Security Events and select Web Filter. 

2. View the log details in the GUI, or download the log file: 

```csv
1: date=2023-02-06 time=09:31:04 eventtime=1675704664795395841 tz=-0800" logid="0316013056"
type="utm" subtype="webfilter" eventtype="ftgd_blk" level="warning" vd="root" policyid=1
poluuid="e8b310ba-914f-51ed-9014-7b2a116f29ad" policytype="policy" sessionid=509983
srcip=172.20.120.13 srcport=54645 srccountry="Reserved" srcintf="port2"
srcintfrole="undefined" srcuuid="3342cb44-9140-51ed-5dbe-8e0787bedec" dstip=157.240.3.35
dstport=443 dstcountry="United States" dstintf="port3" dstintfrole="wan" dstuuid="3342cb44-
9140-51ed-5dbe-8e0787bedec" proto=6 httpmethod="GET" service="HTTPS"
hostname="www.facebook.com" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64)
AppleWebKit/537.36 (KHTML, like Gecko) Chrome/64.0.3282.140 Safari/537.36 Edge/18.17763"
profile="default" action="blocked" reqty="referral" url="https://www.facebook.com/" 
referralurl="https://www.google.com/url?url=https://www.facebook.com/?q=facebook&Rct=j&sa=X&so
urce=suggest&ct=res&oi=suggest_nav&usg=AOVvaw3XzIKieZE-CH5KqZaBe775&oq=facebook&gs_1=heirloom-
hp..0.5j0i512i433i131i1013j0i512i433i1013j0i512i433i131i1012j0i512i433i10.1716.3397.0.5824.8.8
.0.0.0.0.85.609.8.8.0....0...1ac.1.34.heirloom-hp..0.8.608.798UUEJkbN0" sentbyte=527
rcvdbyte=0 direction="outgoing" msg="URL belongs to a denied category in policy"
ratemethod="domain" cat=192 catdesc="Custom-Remote-FGD" 
```

Note that facebook.com, which was originally in the Social Networking category with a default action set to allow in the FortiGuard Category Based Filter, has been overridden by the block action of the remote category. 

# Applying a FortiGuard category external feed in an SSL/SSH profile

A FortiGuard category external feed can be applied in an SSL/SSH profile where full SSL inspection mode is used. The external feed category can be selected in the exempt category list. HTTPS requests that match the URLs in the external feed list will be exempted from SSL deep inspection. This example uses the Custom-Remote-FGD external feed configured in the previous example. 

# To configure the SSL/SSH profile:

1. Go to Security Profiles $>$ SSL/SSH Inspection and create a new profile, or edit an existing one. 

2. Set the Inspection method to Full SSL Inspection. 

3. In the Exempt from SSL Inspection section, locate Web categories. Click the $^ +$ and add Custom-Remote-FGD in the FORTIGUARD CATEGORY EXTERNAL FEED section. 

4. Enable Log SSL exemptions. 

5. Click OK. 

# To apply the SSL/SSH inspection profile in a firewall policy:

1. Go to Policy & Objects $>$ Firewall Policy and create a new policy, or edit an existing one. 

2. Configure the policy fields as required. 

3. Under Security Profiles, set SSL Inspection to the profile used in the previous procedure. 

4. Enable Log Allowed Traffic. 

5. Click OK. 

URLs that match the FortiGuard category external feed list are rated as the FortiGuard category external feed, overriding their original domain rating. Use the FortiGuard Web Filter Lookup to check the original category of a URL. 

# To view the SSL logs:

1. Go to Log & Report $>$ Security Events and select SSL. 

2. View the log details in the GUI, or download the log file: 

```txt
1: date=2023-02-06 time=11:23:54 eventtime=1675711434094550877 tz=-0800" logid="1701062009"
type="utm" subtype="ssl" eventtype="ssl-exempt" level="notice" vd="root" action="exempt"
policyid=1 poluuid="e8b310ba-914f-51ed-9014-7b2a116f29ad" policytype="policy" sessionid=531331
service="SSL" profile="custom-deep-inspection" srcip=172.20.120.13 srcport=52805
srccountry="Reserved" dstip=157.240.3.35 dstport=443 dstcountry="United States"
srcintf="port2" srcintfrole="undefined" dstintf="port3" dstintfrole="wan" srcuuid="3342cb44-
9140-51ed-5dbe-8e0787bedec" dstuuid="3342cb44-9140-51ed-5dbe-8e0787bedec" proto=17
tlsver="tls1.3" sni="www.facebook.com" cipher="0x1301" authalgo="ecDSA" kxproto="ecdhe"
eventsubtype="user-category" cat=192 catdesc="Custom-Remote-FGD" hostname="www.facebook.com"
msg="SSL connection is exempted based on user category rating." 
```

# IP address external feed

An IP address external feed is a dynamic list that contains IPv4 and IPv6 addresses, address ranges, and subnets. The list is periodically updated from an external server and stored in text file format on an external server. After the FortiGate imports this list, it can be used as a source or destination in firewall policies, proxy policies, local-in policies, and ZTNA rules. It can also be used as an external IP block list in DNS filter profiles. 

Text file example: 

192.168.2.100 

172.200.1.4/16 

172.16.1.2/24 

172.16.8.1-172.16.8.100 

2001:0db8::eade:27ff:fe04:9a01/120 

2001:0db8::eade:27ff:fe04:aa01-2001:0db8::eade:27ff:fe04:ab01 

The file contains one IPv4 or IPv6 address, address range, or subnet per line. See External resources file format for more information about the IP list formatting style. 

# Example configuration

In this example, a list of destination IP addresses is imported using the IP address external feed. The newly created external feed is then used as a destination in a firewall policy with the action set to deny. Any traffic that passes through the FortiGate and matches the defined firewall policy will be dropped. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/2dd5c7bbf4573f571ebc017a297cc4ae0cd12d85934c9780f26da98ea9f2a798.jpg)


Please note that the URI provided in the example is solely for demonstration purposes and does not represent a reliable list of well-maintained IP addresses. It is recommended that you utilize a URI of a reputable external IP list that is regularly updated. 

# To configure an IP address external feed in the GUI:

1. Go to Security Fabric $>$ External Connectors and click Create New. 

2. In the External Feeds section, click IP Address. 

3. Set the Name to AWS_IP_Blocklist. 

4. Set the Update method to External Feed. 

5. Set the URL of external resource to https://blocklist-example.com/ip-blocklist/ip.txt. 

6. Configure the remaining settings as required, then click OK. 

7. Edit the connector, then click View Entries to view the IP addresses in the feed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/30a9f9d4c2b65640a96182eb834b76db51a71e58d6d00a2dc0609599c306b20e.jpg)


# To configure an IP address external feed in the CLI:

```txt
config system external-resource  
edit "AWS_IPBLOCKlist"  
set type address  
set resource "https://blocklist-example.com/ip-blocklist/ip.txt"  
set server-identity-check {none | basic | full}  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/2a00a64c51a32cd051099194c1e98596e769240d931757ee1e1732e9bb6db257.jpg)


To improve the security of the connection, it is recommended to enable server certificate validation (server-identity-check) either in basic or full mode. By default, it is set to none. 

# To apply an IP address external feed in a firewall policy:

1. Go to Policy & Objects $>$ Firewall Policy and create a new policy, or edit an existing one. 

2. Configure the policy fields as required. 

3. In the Destination field, click the $^ +$ and select AWS_IP_Blocklist from the list (in the IP ADDRESS FEED section). 

4. Set Action to DENY. 

5. Enable Log Allowed Traffic. 

6. Click OK. 

# Applying an IP address external feed as an external IP block list in a DNS filter profile

An IP address external feed can be applied by enabling External IP Block Lists in a DNS filter profile. Any DNS query that passes through the FortiGate and resolves to any of the IP addresses in the external feed list will be dropped. 

# To configure the DNS filter profile:

1. Go to Security Profiles $>$ DNS Filter and create a new profile, or edit an existing one. 

2. Enable External IP Block Lists. 

3. Click the $^ +$ and select AWS_IP_Blocklist from the list. 

4. Click OK. 

# To apply the DNS filter profile in a firewall policy:

1. Go to Policy & Objects $>$ Firewall Policy and create a new policy, or edit an existing one. 

2. Configure the policy fields as required. 

3. Under Security Profiles, enable DNS Filter and select the profile used in the previous procedure. 

4. Enable Log Allowed Traffic. 

5. Click OK. 

IP addresses that match the IP address external feed list will be blocked. 

# To view the DNS query logs:

1. Go to Log & Report $>$ Security Events and select DNS Query. 

2. View the log details in the GUI, or download the log file: 

```html
1: date=2023-02-06 time=15:06:50 eventtime=1675724810452621179 tz=-0800" logid="1501054400" type="utm" subtype="dns" eventtype="dns-response" level="warning" vd="root" policyid=0 sessionid=555999 srcip=172.20.120.13 srcport=59602 srccountry="Reserved" srcintf="port2" srcintfrole="undefined" dstip=172.20.120.12 dstport=53 dstcountry="Reserved" dstintf="root" dstintfrole="undefined" proto=17 profile="default" xid=24532 qname="dns.google" qtype="A" qtypeval=1 qclass="IN" ipaddr="208.91.112.55" msg="Domain was blocked because it is in the domain-filter list" action="redirect" domainfilteridx=0 domainfilterlist="AWS_IP_DBlock_list" 
```

# Applying an IP address external feed in a local-in policy

An IP address external feed can be applied as a source or destination in a local-in policy. 

In this example, a previously created IP address external feed named AWS_IP_Blocklist is used as a source address in a local-in-policy. Any traffic originating from any of the IP addresses in the external feed list and destined for the FortiGate will be dropped. 

# To apply an IP address external feed in a local-in policy:

```txt
config firewalllocal-in-policy edit1 setintf"any" setsrcaddr"AWS_IPBLOCKlist" setdstaddr"all" setservice"ALL" setschedule"always" next   
end 
```

# To test the configuration:

1. From one of the IP addresses listed in IP address external feed (in this case 172.16.200.2), start a continuous ping to port1: 

```batch
ping 172.16.200.1 -t 
```

2. On the FortiGate, enable debug flow: 

```python
diagnose debug flow filter addr 172.16.200.2  
# diagnose debug flow filter proto 1  
# diagnose debug enable  
# diagnose debug flow trace start 10 
```

3. The output of the debug flow shows that traffic is dropped by local-in policy 1: 

```txt
id=65308 trace_id=11 func=print_pkt_detail line=5939 msg="vd-root:0 received a packet(proto=1, 172.16.200.2:0->172.16.200.1:2048) tun_id=0.0.0.0 from port1. type=8, code=0, id=0, seq=0."  
id=65308 trace_id=11 func=init_ip_session_common line=6121 msg="allocate a new session-0002f318, tun_id=0.0.0.0"  
id=65308 trace_id=11 func=_vf_ip-route_input_rcu line=2012 msg="find a route: flag=8000000 gw-0.0.0.0 via root"  
id=65308 trace_id=11 func=fw_local_inhandler line=545 msg="iprope_in_check() check failed on policy 1, drop" 
```

# Domain name external feed

A domain name external feed is a dynamic list that contains domains and periodically updates from an external server. The list is stored in a text file format on an external server. After the FortiGate imports this 

list, it becomes available as a category in the Remote Categories group of DNS filter profiles that can be used to block or monitor domains matching this category. Multiple custom categories can be defined by creating a domain name external feed for each category. 

Text file example: 

```batch
mail.*.example.com  
*-special.example.com  
www.*.example.com  
example.com 
```

The file contains one domain name per line. See External resources file format for more information about the domain list formatting style. 

# Example configuration

In this example, a list of domain names is imported using the domain name external feed. The newly created external feed is set to monitor in the DNS filter profile, and the DNS filter profile is applied to a firewall policy. Any traffic that passes through the FortiGate and matches any of the domain names in the external feed list will be monitored. 

# To configure a domain name external feed in the GUI:

1. Go to Security Fabric $>$ External Connectors and click Create New. 

2. In the External Feeds section, click Domain Name. 

3. Set the Name to Domain_monitor_list. 

4. Set the Update method to External Feed. 

5. Set the URL of external resource to https://192.168.10.13/external_domain_list.txt. 

6. Configure the remaining settings as required, then click OK. 

7. Edit the connector, then click View Entries to view the domain names in the feed (fortinet.com and example.com). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/538f2d6b1f121d7cbcab42099a98471826ca6b56b0b3219bf0d78f4a27545cb4.jpg)


# To configure a domain name external feed in the CLI:

```tcl
config system external-resource  
edit "Domain_monitor_list"  
set type domain  
set category 194  
set resource "http://192.168.10.13/external_domain_list.txt"  
set server-identity-check {none | basic | full}  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/71652ffdce0c0cb90301a25cbf8595e2934a3dcc8d9ecfd9886eea77181985ef.jpg)


To improve the security of the connection, it is recommended to enable server certificate validation (server-identity-check) either in basic or full mode. By default, it is set to none. 

# To apply a domain name external feed in a DNS filter profile:

1. Go to Security Profiles $>$ DNS Filter and create a new DNS filter profile, or edit an existing one. 

2. Enable FortiGuard Category Based Filter. 

3. In the Remote Categories group, set the action for the Domain_monitor_list category to Monitor. 

4. Configure the remaining settings as needed, then click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/3b9cde5b2300099b9210c1ed062627c33c5ac98d92415a85df9a542dddd80452.jpg)


Selecting the Allow action for the FortiGuard Category Based Filter does not actually allow the category. It merely implies that no filter has been applied. 

We recommend avoid using the Allow action for remote categories, as it will not override the original action specified in the FortiGuard Category Based Filter. 

The Monitor and Block actions for remote categories can override the original action specified in the FortiGuard Category Based Filter. 

# To apply the DNS filter profile in a firewall policy:

1. Go to Policy & Objects $>$ Firewall Policy and create a new policy, or edit an existing one. 

2. Configure the policy fields as required. 

3. Under Security Profiles, enable DNS Filter and select the profile used in the previous procedure. 

4. Enable Log Allowed Traffic. 

5. Click OK. 

Domains that match the domain external feed list are rated as domain external feed, overriding their original domain rating. Use the FortiGuard Secure DNS Service to check the original category of a domain name. 

# To view the DNS query logs:

1. Go to Log & Report $>$ Security Events and select DNS Query. 

2. View the log details in the GUI, or download the log file: 

1: date=2023-02-03 time=10:44:16 eventtime=1675449856658521042 tz="-0800" logid="1501054802" type="utm" subtype $=$ "dns" eventtype $=$ "dns-response" level $=$ "notice" vd="root" policyid=0 

```html
sessionid=265870 srcip=172.20.120.13 srcport=59662 srccountry="Reserved" srcintf="port2" srcintfrole="undefined" dstip=172.20.120.12 dstport=53 dstcountry="Reserved" dstintf="root" dstintfrole="undefined" proto=17 profile="default" xid=35624 qname="example.com" qtype="A" qtypeval=1 qclass="IN" ipaddr="93.184.216.34" msg="Domain is monitored" action="pass" cat=194 catdesc="Domain_monitor_list" 
```

```txt
2: date=2023-02-03 time=10:44:08 eventtime=1675449848683418535 tz=-0800" logid="1501054802"
type="utm" subtype="dns" eventtype="dns-response" level="notice" vd="root" policyid=0
sessionid=265537 srcip=172.20.120.13 srcport=57434 srccountry="Reserved" srcintf="port2"
srcintfrole="undefined" dstip=172.20.120.12 dstport=53 dstcountry="Reserved" dstintf="root"
dstintfrole="undefined" proto=17 profile="default" xid=31194 qname="fortinet.com" qtype="A"
qtypeval=1 qclass="IN" ipaddr="3.1.92.70, 52.220.222.172" msg="Domain is monitored"
action="pass" cat=194 catdesc="Domain_monitor_list" 
```

Note that fortinet.com, which was originally in the Information Technology category with a default action set to allow in the FortiGuard Category Based Filter, has been overridden by the monitor action of the remote category. 

# MAC address external feed

A MAC address external feed is a dynamic list that contains MAC addresses, MAC ranges, and MAC OUIs. The list is periodically updated from an external server and stored in text file format on an external server. After the FortiGate imports this list, it can be used as a source in firewall policies, proxy policies, and ZTNA rules. For policies in transparent mode or virtual wire pair policies, the MAC address external feed can be used as a source or destination address. 

Text file example: 

```txt
01:01:01:01:01:01  
01:01:01:01:01:01-01:01:02:50:20:ff  
8c:aa:b5 
```

The file contains one MAC address, MAC range, or MAC OUI per line. See External resources file format for more information about the MAC list formatting style. 

# Example configuration

In this example, a list of MAC addresses is imported using the MAC address external feed. The newly created external feed is then used as a source in a firewall policy with the action set to accept. Any traffic from the client MAC addresses that match the defined firewall policy will be allowed. 

# To configure a MAC address external feed in the GUI:

1. Go to Security Fabric $>$ External Connectors and click Create New. 

2. In the External Feeds section, click MAC Address. 

3. Set the Name to MAC_List. 

4. Set the Update method to External Feed. 

5. Set the URL of external resource to http://172.16.200.55/external-resources/Ext-Resource-Type-as-Address-mac-1.txt. 

6. Configure the remaining settings as required, then click OK. 

7. Edit the connector, then click View Entries to view the MAC addresses in the feed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/79d0567d3b7d6ea80c60137fccec4ae5db59eef5a929722fad5a822afd27eec5.jpg)


# To configure a MAC address external feed in the CLI:

```tcl
config system external-resource  
edit "MAC_List"  
set type mac-address  
set resource "http://172.16.200.55/external-resources/Ext-Resource-Type-as-Address-mac-1.txt"  
set server-identity-check {none | basic | full}  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/9b015d4acdb5665a76a279f40086c34c71606baa54319638debbb2d43e7fff8d.jpg)


To improve the security of the connection, it is recommended to enable server certificate validation (server-identity-check) either in basic or full mode. By default, it is set to none. 

# To apply a MAC address external feed in a firewall policy in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy and create a new policy, or edit an existing one. 

2. Configure the policy fields as required. 

3. In the Source field, click the $^ +$ and select MAC_List from the list (in the MAC ADDRESS FEED section). 

4. Set Action to ACCEPT. 

5. Click OK. 

# To apply a MAC address external feed in a firewall policy in the CLI:

```tcl
config firewall policy  
edit 1  
set name"MAC-traffic"  
set srcintf "port2"  
set dstintf "port1" 
```

```txt
set action accept  
set srcaddr "MAC_List"  
set dstaddr "all"  
set srcaddr6 "all"  
set dstaddr6 "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set profile-protocol-options "protocol"  
set nat enable  
next  
end 
```

# To verify the MAC addresses used in the firewall policy:

```txt
diagnose sys external-mac-resource list MAC_List  
MAC ranges of uuid-idx 574 (num=1)  
be:d1:6b:0d:20:61-be:d1:6b:0d:20:61 
```

# Malware hash external feed

A malware hash external feed is a dynamic list that contains malware hashes and periodically updates from an external server. The list is stored in text file format on an external server. After the FortiGate imports this list, it is automatically used for virus outbreak prevention on antivirus profiles when Use external malware block list is enabled. Similar to FortiGuard outbreak prevention, the malware hash external feed is not supported in AV quick scan mode. 

Text file example: 

```txt
292b2e6bb027cd4ff4d24e338f5c48de  
dda37961870ce079defbf185eeeeef905 Trojan-Ransom.Win32.Locky.abfl  
3fa86717650a17d075d856a41b3874265f8e9eab Trojan-Ransom.Win32.Locky.abfl  
c35f705df9e475305c0984b05991d444450809c35dd1d96106bb8e7128b9082f Trojan-Ransom.Win32.Locky.abfl 
```

The file contains one malware hash per line. See External resources file format for more information about the malware hash list formatting style. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/ce23eb9ce345089d216120b45749578d0f4499f5699ec0bff64714c3a6d687f0.jpg)


For optimal performance, do not mix different hashes in the list. Only use one MD5, SHA1, or SHA256. 

# Example configuration

In this example, a list of malware hashes is imported using the malware external feed. The newly created external feed is applied to an antivirus profile, and the antivirus profile is applied to a firewall policy. Any traffic that passes through the FortiGate and matches the malware hashes in the external feed list will be dropped. 

# To configure a malware hash external feed in the GUI:

1. Go to Security Fabric $>$ External Connectors and click Create New. 

2. In the External Feeds section, click Malware Hash. 

3. Set the Name to AWS_Malware_Hash. 

4. Set the Update method to External Feed. 

5. Set the URL of external resource to https://s3.us-west-2.amazonaws.com/malware.txt. 

6. Configure the remaining settings as required, then click OK. 

7. Edit the connector, then click View Entries to view the hash list. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/cb7c3679a4cd19a6e5e8ac49281c0b85b5b066f1726d935afe2a110861b40d30.jpg)


# To configure a malware hash external feed in the CLI:

```txt
config system external-resource  
edit "AWS_MalwareHASH"  
set type malware  
set resource "https://s3.us-west-2.amazon.com/malware.txt"  
set server-identity-check {none | basic | full}  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/1c5db29ec9eadfcd266264e960d51e3c05c48859428a150b47cafee6494589a8.jpg)


To improve the security of the connection, it is recommended to enable server certificate validation (server-identity-check) either in basic or full mode. By default, it is set to none. 

# To apply a malware hash external feed in an antivirus profile:

1. Go to Security Profiles $>$ AntiVirus and create a new web filter profile, or edit an existing one. 

2. Enable Use external malware block list. 

3. Click the $^ +$ and select AWS_Malware_Hash from the list. 

4. Configure the remaining settings as needed, then click OK. 

# To apply the antivirus profile in a firewall policy:

1. Go to Policy & Objects $>$ Firewall Policy and create a new policy, or edit an existing one. 

2. Configure the policy fields as required. 

3. Under Security Profiles, enable AntiVirus and select the profile used in the previous procedure. 

4. Set SSL Inspection to deep-inspection to inspect HTTPS traffic. 

5. Enable Log Allowed Traffic. 

6. Click OK. 

# To view the antivirus logs:

1. Go to Log & Report $>$ Security Events and select AntiVirus. 

2. View the log details in the GUI, or download the log file: 

```html
1: date=2023-02-03 time=15:42:41 eventtime=1675467761491047388 tz=-0800" logid="0207008212" type="utm" subtype="virus" eventtype="malware-list" level="warning" vd="root" policyid=1 poluuid="e8b310ba-914f-51ed-9014-7b2a116f29ad" policytype="policy" msg="Blocked by local malware list." action="blocked" service="HTTP" sessionid=293915 srcip=172.20.120.13 dstip=192.168.10.13 srcport=53515 dstport=80 srccountry="Reserved" dstcountry="Reserved" srcintf="port2" srcintfrole="undefined" dstintf="port3" dstintfrole="wan" srcuuid="3342cb44-9140-51ed-5dbe-8e0787bedec" dstuuid="3342cb44-9140-51ed-5dbe-8e0787bedec" proto=6 direction="incoming" filename="test.jpg" quarskip="Quarantine-disabled" virus="a1a74a39788854b75d454dc9c83c612b" viruscat="File Hash" dtype="external-blocklist" filehash="a1a74a39788854b75d454dc9c83c612b" filehashsrc="AWS_MalwareHASH" url="http://192.168.10.13/test.jpg" profile="default" agent="curl/7.55.1" httpmethod="GET" analyticssubmit="false" crscore=10 craction=2 crlevel="medium" 
```

# To verify the scanunit daemon:

```txt
# diagnose sys scanunit file hash list  
malware 'a1a74a39788854b75d454dc9c83c612b' vf_id 0 uuid 15752 profile 'AWS_Malware_Usage'  
description '' 
```

The list of external hashes has been updated. 

# External feed connectors per VDOM

When multi-VDOM mode is enabled, an external feed connector can be defined in global or within a VDOM. Global external feeds can be used in any VDOM, but cannot be edited within the VDOM. FortiGuard category and domain name-based external feeds have an added category number field to identify the external feed. The external feed name in global must start with g-. External feed names in VDOMs cannot start with g-. 

FortiGuard category and domain name-based external feed entries must have a number assigned to them that ranges from 192 to 221. This number can be assigned to both external feed types. However, when a category number is used under a global entry, such as 192 with the name g-cat-192, this category number cannot be used in any other global or VDOM entries. If a category is used under a VDOM entry, such as 192 under VDOM1 with the name cat-192, the category 192 can be used in another VDOM or root with the name cat-192. 

An external feed connector can only be used in profiles in the VDOM that it was created in. Global connectors can be used in all VDOMs. 

Each VDOM can have a maximum of 256 external feed entries. But in total, a FortiGate can only have 511 external feed entries. 

To improve the security of the connection, it is recommended to enable server certificate validation (server-identity-check) either in basic or full mode. 

# To configure a FortiGuard category external feed connector under global in the GUI:

1. Go to Security Fabric $>$ External Connectors and click Create New. 

2. In the External Feeds section, click FortiGuard Category. 

3. Enter a name that begins with g-. 

4. Configure the other settings as needed. 

5. Click OK. 

# To configure a FortiGuard category external feed connector under global in the CLI:

```txt
config global
config system external-resource
edit "g-category"
set status enable
set type category
set category 192
set comments "
set resource "http://172.16.200.55/external-resource-test/513-FDGCategory.txt"
set server-identity-check {none | basic | full}
set refresh-rate 5
next
end
end 
```

# To configure a domain name external feed connector under a VDOM in the GUI:

1. Go to Security Fabric $>$ External Connectors and click Create New. 

2. In the External Feeds section, click Domain Name. 

3. Enter a name that does not begin with g-. 

4. Configure the other settings as needed. 

5. Click OK. The external feed connector created under global also appears, but it is not editable. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/aee6f126bcf116fefb21642b5261778169ab9f60747275da7221d85f65bd838f.jpg)


# To configure a domain name external feed connector under a VDOM in the CLI:

```tcl
config vdom  
edit vd1  
config system external-resource  
edit "vd1-domain"  
set status enable  
set type domain  
set category 193  
set comments ''  
set resource "http://172.16.200.55/external-resource-test/513-Domain.txt"  
set server-identity-check {none | basic | full}  
set refresh-rate 5  
next  
end  
next 
```

# To use an IP address external feed in a policy in the GUI:

1. Configure an IP address connector in global: 

a. Go to Security Fabric $>$ External Connectors and click Create New. 

b. In the External Feeds section, click IP Address. 

c. Enter a name that begins with g-. 

d. Configure the other settings as needed. 

e. Click OK. 

2. Configure an IP address connector in the VDOM (vd1): 

a. Go to Security Fabric $>$ External Connectors and click Create New. 

b. In the External Feeds section, click IP Address. 

c. Enter a name that does not begin with ${ \bf g - }$ 

d. Configure the other settings as needed. 

e. Click OK. The external feed connectors created under global also appear, but they are not editable. 

# External Feeds

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/18835d5a211bcb55a7d428f44ce163529bfec3a3eeefced91d74e26efdefd97e.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/b9a4c16d4f60bee80381fd3e473ff63dd7c2dcc99b8a09f7dc6fc8733b3592e5.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/c82a9b99bb6521e2cf4aa956d90521a1041c85c90cde1717556c3ef676dfdfbb.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/fa64c79e53799cdf7c3a9d413cea08f9140705eb1dd63f2bf24f4afd9b7693ee.jpg)


3. Configure the firewall policy in the VDOM (vd1): 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

b. For Destination, select vd1-address. Since this policy is configured under vd1, $g$ -address can also be set as the destination. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/2f4c1463ffa1f4bb99e92ab76b5ddd2bd7d5a3a267b802a4231048cfadefaa7a.jpg)


c. Configure the other settings as needed. 

d. Click OK. 

# To use an IP address external feed in a policy in the CLI:

1. Configure the IP address connectors: 

```lua
config global
config system external-resource
edit "g-address"
set status enable
set type address
set username "
set comments "
set resource "http://172.16.200.55/external-resource-test/513-IP.txt"
set server-identity-check {none | basic | full}
set refresh-rate 5
next
end
end 
```

```tcl
config vdom  
edit vd1  
config system external-resource  
edit "vd1-address"  
set status enable  
set type address  
set comments ''  
set resource "http://172.16.200.55/external-resource-test/513-IP.txt"  
set user-agent "curl/7.58.0"  
set server-identity-check {none | basic | full}  
set refresh-rate 5  
next  
end  
next 
```

2. In the VDOM, configure a firewall policy with the external address as the destination address: 

```txt
config vdom  
edit vd1  
config firewall policy  
edit 1  
set name "test"  
set srcintf "port10"  
set dstintf "port9"  
set srcaddr "all"  
set dstaddr "vd1-address"  
set action accept  
set schedule "always"  
set service "ALL"  
set profile-protocol-options "protocol"  
set nat enable  
next  
end  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/8a89519e059363781ac8da76fec609a629b55ba886768dcd839079a58e0f17c0.jpg)


Since this firewall policy is configured under vd1, g-address can also be set as the dstaddr. 

# STIX format for external feeds

The FortiGate's external feeds support feeds that are in the STIX/TAXII format. Use the stix:// prefix in the URI to denote the protocol. 

All external feeds support the STIX format. In this example, a FortiGuard Category external feed in the STIX format is configured. 

# To configure a FortiGuard Category external feed in the STIX format in the GUI:

1. Go to Security Fabric $>$ External Connectors and click Create New. 

2. Select FortiGuard Category from the External Feeds section. 

3. Configure the connector: 

l Name: category-taxii 

l Update method: External Feed 

l URL of external resource: stix://limo.anomali.com/api/v1/taxii2/feeds/collections/200/objects/ 

l HTTP basic authentication: Enable and enter the username and password, such as guest and guest. 

New External Connector 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/9cddff6ef7d10b04eb7ffda4437a2c03c07bd33aeab828929856a90f24e7570a.jpg)


# 4. Click OK.

5. Edit the connector, and click View Entries in the right side bar to view the retrieved entries. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/0618558033490b3eef7722ede9fb712b4635e059afbaea01230f4d149368b85b.jpg)


To configure a FortiGuard Category external feed in the STIX format in the CLI: 

```tcl
config system external-resource  
edit "category-taxii"  
set category 194  
set username "guest"  
set password guest  
set resource "stix://limo.anomali.com/api/v1/taxii2/feedss/collections/200/objects/"  
set server-identity-check {none|basic|full} 
```

```txt
setupdate-methodfeed next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/675eab368f59e434c42b417fdb6efd5f266dbb950c8568f55a7559b95c4439c8.jpg)


To improve the security of the connection, it is recommended to enable server certificate validation (server-identity-check) either in basic or full mode. By default, server-identity-check is set to none. 

If the connector is used in webfilter that blocks category 194, the traffic that matches the retrieved URLs, such as rsiuk.co.uk, is blocked: 

```txt
1: date=2021-10-06 time=18:07:46 eventtime=1633568867163763708 tz=-0700" logid="0316013056"
type="utm" subtype="webfilter" eventtype="ftgd_blk" level="warning" vd="vd1" policyid=1
sessionid=174974 srcip=10.1.100.12 srcport=48284 srcintf="port2" srcintfrole="undefined"
srcuuid="c6753ba2-231b-51ec-1675-090f2b5f1384" dstip=78.129.255.151 dstport=443 dstintf="port1"
dstintfrole="undefined" dstuuid="c6753ba2-231b-51ec-1675-090f2b5f1384" proto=6 service="HTTPS"
hostname="rsiuk.co.uk" profile="test" action="blocked" reqtype="direct" url="https://rsiuk.co.uk/" sentbyte=75 rcvbyte=0 direction="outgoing" msg="URL belongs to a denied category in policy"
method="domain" cat=194 catdesc="category-taxii" 
```

# Using the AusCERT malicious URL feed with an API key

In this example, a list of malicious URLs is imported from AUSCERT, an Australian not for profit organization. See AUSCERT for more information. 

The FortiGuard external feed is used to import the malicious URL feed by appending the API key to the useragent. See HTTP header on page 4370 for more information. The newly created external feed is set to block in the web filter profile, and the web filter profile is applied to a firewall policy. Any traffic that passes through the FortiGate and matches the URLs in the external feed list will be dropped, and a replacement message will be shown. 

# To configure the FortiGuard category external feed in the GUI:

1. Go Security Fabric $>$ External Connectors and click Create New. 

2. In the External Feeds section, select FortiGuard Category. 

3. Configure the following settings: 

<table><tr><td>Status</td><td>Enabled</td></tr><tr><td>Name</td><td>AusCERT_Feed</td></tr><tr><td>Update method</td><td>External Feed</td></tr><tr><td>URL of external resource</td><td>https://www.auscert.org.au/api/v1/malurl/combo-7-text/</td></tr></table>

4. Click OK. 

5. In the CLI, enter the following: 

```ruby
config system external-resource edit"AusCERT_Feed" set user-agent "Firefox\r\nAPI-Key:SECRETAPIKEY" next   
end 
```

6. In the GUI, edit the connector and configure the remaining settings as needed, then click OK. 

7. Edit the connector again, and click View Entries in the right pane to view the URL list. 

# To configure the FortiGuard category external feed in the CLI:

```txt
config system external-resource  
edit "AusCERT_Feed"  
set category 194  
set resource "https://www.auscert.org.au/api/v1/malurl/combo-7-text/"  
set user-agent "Firefox\r\nAPI-Key:SECRETAPIKEY"  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/92946436a43298c054c424a6b0cfdce059268fbcda86d64dd912b9d70ddc7280.jpg)


When configuring a FortiGuard category external feed in the GUI, the category is set automatically. When configuring an external feed in the CLI, the category must be set manually. The category must be unique and in the range of 192 - 221. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/a6e4c280d5c2aff58737e749963d49bd6c8ec41286505ced80a62d84d9e77bd1.jpg)


To improve the security of the connection, it is recommended to enable server certificate validation (server-identity-check) in either basic or full mode. By default, it is set to none. 

# To apply the FortiGuard category external feed to a web filter profile:

1. Go to Security Profiles $>$ Web Filter and create a new web filter profile, or edit an existing one. 

2. Enable FortiGuard category based filter. 

3. In the Remote Categories group, set the action for the AusCERT_Feed category to Block. 

4. Configure the remaining settings as needed, then click OK. 

# To apply the web filter profile in a firewall policy:

1. Go to Policy & Objects $>$ Firewall Policy and create a new policy, or edit an existing one. 

2. Configure the policy fields as required. 

3. Under Security Profiles, enable Web Filter and select the profile used in the previous procedure. 

4. Enable Log Allowed Traffic. 

5. Click OK. 

URLs that match the FortiGuard category external feed list are rated as the category matching the corresponding FortiGuard category external feed, overriding their original domain rating. 

# To verify that FortiGate is blocking URLs from the AusCERT feed list:

1. Visit one of the URLs from the AusCERT_Feed list. 

A replacement message should be shown. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/e342921bf50a1e17cfabd64fb36a005521f888b37a4a70367fd652eb8e2084ec.jpg)


FortiGuard Intrusion Prevention - Access Blocked 

Web Page Blocked 

To have the rating of this web page re-evaluated please click here 

2. Go to Log & Report $>$ Security Events and select Web Filter. 

3. View the log details in the GUI, or download the log file: 

```txt
1: date=2023-04-11 time=14:18:02 eventtime=1681247882561766251 tz=-0700" logid="0316013056"
type="utm" subtype="webfilter" eventtype="ftgd_blk" level="warning" vd="root" policyid=1
poluuid="26540ed0-ae54-51ed-80eb-89af8af4d53f" policytype="policy" sessionid=3275
srcip=172.20.120.13 srcport=64151 srccountry="Reserved" srcintf="port2"
srcintfrole="undefined" srcuuid="3342cb44-9140-51ed-5dbe-8e0787bedec" dstip=114.142.162.65
dstport=80 dstcountry="Australia" dstintf="port3" dstintfrole="wan" dstuuid="3342cb44-9140-
51ed-5dbe-8e0787bedec" proto=6 httpmethod="GET" service="HTTP" hostname="pcmach.co.nz"
agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)
Chrome/112.0.0.0 Safari/537.36" profile="default" action="blocked" reqty="direct"
url="http://pcmach.co.nz/" sentbyte=427 rcvbyte=0 direction="outgoing" msg="URL belongs to a
denied category in policy" ratemethod="domain" cat=194 catdesc="AusbCERT_Feed" 
```

# Troubleshooting an external feed

In this example, the user entered the URL of external resource without the trailing slash. The following commands can be used to troubleshoot connectivity issues between a FortiGate and external resource: 

```txt
diagnose debug app dnsproxy -1  
diagnose debug app forticron -1  
diagnose debug enable 
```

This output shows that the DNS resolution is successful, indicating that the FortiGate has connectivity to the external server: 

```ini
#diagnose debug app dnsproxy -1
[worker 0] dns_localLOOKUP(-2476: vfid=0, real_vfid=0, qname=www.auscert.org.au, qtype=1, qclass=1, offset=36, map#=4 max_sz=512
[worker 0] dnsLOOKUP_aa-zone(-608: vfid=0, fqdn=www.auscert.org.au
[worker 0] dns_send_request(-1398
[worker 0] dns_send_resol_request(-1234: orig id: 0xa002 local id: 0xa002
domain=www.auscert.org.au 
```

```txt
[worker 0] dns_find_best_server()-595: found server: 96.45.46.46  
...  
id:0xa002 domain=www.auscert.org.au active 
```

This output shows that the requested resource was missing a trailing slash: 

```txt
diagnose debug app forticron -1  
fcron_timer_func()-23: Timer ext_upd fired  
6745-before-init: fd=-1 name='ext-root.AusCERT_Feed' http_1=0 loc=0 state=send.body info=0-DNS  
fail chunk=0 content-0=0 etag=0 csum=0 done=0 closed=0  
sync-0(len=0 note=0 err=0) buf-1(sz=8192 data=179 free=8013 pos=0 end=179 max=10485760)  
6745-init-as: fd=-1 name='ext-root.AusCERT_Feed' http_1=0 loc=0 state=send.body info=0-None  
chunk=0 content-0=0 etag=0 csum=0 done=0 closed=0  
sync-0(len=0 note=0 err=0) buf-1(sz=8192 data=0 free=8192 pos=0 end=0 max=10485760)  
http_request.make()-2066: HTTP request: https  
GET /api/v1/malurl/combo-7-text HTTP/1.1  
Host: www.auscert.org.au  
User-Agent: Firefox  
API-Key: <obfuscated>  
Accept: */*  
Connection: close  
http_request.make()-2101: fcron_get_addr(www.auscert.org.au)  
__update_ext()-187: Updating EXT 'AuscERT_Feed' with HTTP  
fcron_update_extFUNC()-611: update ver: 0  
fcron_timer_func()-32: Timer ext_upd done  
fcron_epoll_before_handle()-297: BEFORE READ fd 11 handle event 0x01 read 0xc55a40 epoll events 0x01  
dns_parserResp()-102: DNS www.auscert.org.au -> 54.253.78.74  
dns_parserResp()-102: DNS www.auscert.org.au -> 13.54.251.23  
...  
HTTP/1.1 301 Moved Permanently  
...  
Location: /api/v1/malurl/combo-7.txt/ 
```

After adding a trailing slash to the external resource URL, the connection is now working: 

```txt
diagnose debug app forticron -1  
fcron_timer_func()-23: Timer ext_upd fired  
2832-before-init: fd=-1 name='ext-root.AusCERT_Feed' http_1=0 loc=0 state=sendHEADER info=0-None  
chunk=0 content-0=0 etag=0 csum=0 done=0 closed=0  
sync-0(len=0 note=0 err=0) buf-0(sz=0 data=0 free=0 pos=0 end=0 max=10485760)  
2832-init-as: fd=-1 name='ext-root.AusCERT_Feed' http_1=0 loc=0 state=sendHEADER info=0-None  
chunk=0 content-0=0 etag=0 csum=0 done=0 closed=0  
sync-0(len=0 note=0 err=0) buf-1(sz=8192 data=0 free=8192 pos=0 end=0 max=10485760)  
http_request.make()-2066: HTTP request: https  
GET /api/v1/malurl/combo-7-txt/ HTTP/1.1  
Host: www.auscert.org.au  
User-Agent: Firefox  
API-Key: <obfuscated>  
Accept: */*  
Connection: close 
```

… 

HTTP/1.1 200 OK 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/a46dbb5e118d1653db2da7c97e00f9cfa1df8e347a19c853ab7de7edbea51028.jpg)


These troubleshooting commands can be used to resolve a variety of issues. they are not limited to this specific use case. 

# Apply external feed connectors as source addresses in central SNAT

FortiOS allows an IP address external feed to be applied as a source address in central SNAT. This enhancement allows for more dynamic and responsive network security configuration. 

The IP address external feed can be applied in the GUI and the CLI: 

l In the GUI, select an external feed object from the Address External Feed section when creating and editing a policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/56d09192be09575d4796092aec61ec0a3440898b2967e4b67922755b637b5f53.jpg)


l In the CLI, the IP address external feed connector can be applied when configuring the central-snatmap. 

# Example

In the following example, an external IP list external feed object will be created and used in a central SNAT map as the source address. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/66019b5c30dedcc1bf900f4e9ec77c76e7a9bb3e3e03b940ccc5f6f39e41955b.jpg)


# To apply an external feed connector in central SNAT:

1. Create an external feed IP list object: 

```txt
config system external-resource edit "External-iplist-central-snat" set type address set resource "http://172.16.200.55/ip_list_test/test-external-iplist-central-snat.txt" next end 
```

The external feed list is as follows: 

```txt
10.1.100.22  
10.1.100.41  
2000:10:1:100::22  
2000:10:1:100::41 
```

See IP address external feed on page 4381 for more information. 

2. Apply the external feed connector in a central SNAT map as the source address: 

```txt
config firewall1 central-snat-map edit 1 set type ipv6 set srcintf "port2" set dstintf "port1" set orig-addr6 "External-iplist-central-snat" set dst-addr6 "all" next edit 2 set srcintf "port2" set dstintf "port1" set orig-addr "External-iplist-central-snat" set dst-addr "all" next end 
```

3. Verify that the external feed connector has been applied and taken effect: 

```txt
# diagnose firewall iprope list 10000d  
policy index=2 uuid_idx=8391 action=accept  
flag (8041100): nat sport use_src pol.stats  
flag3 (80): best-route  
flag4 (200): port-preserve  
schedule()  
cos_fwd=0 cos_rev=0  
group=0010000d av=0000000 au=0000000 split=0000000  
host=0 chk_client_info=0x0 app_list=0 ips_view=0  
misc=0  
zone(1): 8 -> zone(1): 7  
dest(1): 0.0.0.0-255.255.255.255, uuid_idx=8031,  
source external ip pool(1): 8390  
service(1): 
```

[ [0:0x0:0/(0,65535) -> (0,65535)] ] flags:0 helper:auto   
# diagnose firewall iprobe6 list 10000d   
policy id:1,group:0010000d,uuid_idx $= 8163$ action:accept,schedule: cos_fwd $= 0$ cos_rev $= 0$ flag(08041100):nat sport use_src pol.stats flag3(00000080):best-route shapers:/per_ip= sub_groups:av 00000000 auth 0000000 split 0000000 misc 00000000 app_list:O ips_view:O   
vdom_id:O   
zone_from(1):8   
zone_to(1):7   
address.dst(1): all uuid_idx $= 8045$ source external ip pool(1): 8390 service(1): $[0:0\times 0:0 / (0,65535)\rightarrow (0,65535)]$ helper:auto   
nat(0):   
nat_64(0): 

The source external IP pool is attached. 

```txt
# diagnose sys external-address-resource list
List of external address resources:
name:External-iplist-central-snat, uuid-idx:8390, num of ipv4/ipv6 ranges:2/2, used:yes
# diagnose sys external-address-resource list External-iplist-central-snat
IPv4 ranges of uuid-idx 8390 (num=2)
10.1.100.22-10.1.100.22
10.1.100.41-10.1.100.41
IPv6 ranges of uuid-idx 8390 (num=2)
2000:10:1:100::22-2000:10:1:100::22
2000:10:1:100::41-2000:10:1:100::41 
```

The external IP list UUID index matches. 

4. Verify that sending packets from IP addresses included in the IP list will hit the central SNAT map and that SNAT will take effect: 

a. Send packets from an IPv4 address that is included in the IP list. In this example, the packets are sent from 10.1.100.41. 

```txt
# diagnose sniffer packet any icmp 4
interfaces=[any]
filters=[icmp]
7.269689 port2 in 10.1.100.41 -> 172.16.200.55: icmp: echo request
7.269727 port1 out 172.16.200.6 -> 172.16.200.55: icmp: echo request
7.269850 port1 in 172.16.200.55 -> 172.16.200.6: icmp: echo reply
7.269861 port2 out 172.16.200.55 -> 10.1.100.41: icmp: echo reply
... 
```

```txt
8 packets received by filter  
0 packets dropped by kernel 
```

SNAT will take effect. The outgoing packet is SNAT'd to the IP address of the port1 interface. 

b. Send packets from an IPv4 address that is not included in the IP list. In this example, the packets are sent from 10.1.100.11. 

```txt
diagnose sniffer packet any icmp 4 interfaces=[any] filters=[icmp] 2.323329 port2 in 10.1.100.11 -> 172.16.200.55: icmp: echo request 2.323362 port1 out 10.1.100.11 -> 172.16.200.55: icmp: echo request ... 4 packets received by filter 0 packets dropped by kernel 
```

SNAT will not take effect. 

c. Send packets from an IPv6 address that is included in the IP list. In this example, the packets are sent from 2000:10:1:100::41. 

```txt
diagnose sniffer packet any icmp6 4   
interfaces=[any]   
filters=[icmp6]   
2.105798 port2 in 2000:10:1:100::41 -> 2000:172:16:200::55: icmp6: echo request seq 1 [flowlabel 0x204d4]   
2.105844 port1 out 2000:172:16:200::6 -> 2000:172:16:200::55: icmp6: echo request seq 1 [flowlabel 0x204d4]   
2.105959 port1 in 2000:172:16:200::55 -> 2000:172:16:200::6: icmp6: echo reply seq 1 [flowlabel 0xebd44]   
2.105971 port2 out 2000:172:16:200::55 -> 2000:10:1:100::41: icmp6: echo reply seq 1 [flowlabel 0xebd44]   
...   
8 packets received by filter   
0 packets dropped by kernel 
```

SNAT will take effect. The outgoing packet is SNAT'd to the IPv6 address of the port1 interface. 

d. Send packets from an IPv6 address that is not included in the IP list. In this example, the packets are sent from 2000:10:1:100::11. 

```txt
# diagnose sniffer packet any icmp6 4
interfaces=[any]
filters=[icmp6]
1.917946 port2 in 2000:10:1:100::11 -> 2000:172:16:200::55: icmp6: echo request seq 1
1.917979 port1 out 2000:10:1:100::11 -> 2000:172:16:200::55: icmp6: echo request seq 1
...
8 packets received by filter
0 packets dropped by kernel 
```

SNAT will not take effect. 

# Generic connector for importing addresses

This features allows for seamless integration with any third-party database using a JSON based REST API. Each JSON entry is converted into an address object on the FortiGate, which can be used in policies like any other address. 

Each dynamic firewall address can parse up to 100,000 IP addresses and 3,000 MAC addresses. IPv6 addresses are not supported. 

When VDOMs are enabled, a generic connector that is created in the Global VDOM must have g- prepended to it's name. The connector and imported addresses are synchronized to all VDOMs. A generic connector that is created in a specific VDOM is not synchronized to other VDOMs, and the address objects are only imported to that VDOM. 

When VDOMs are not enabled, generic connectors cannot use the g- prefix in their name. 

# External feed update method example

In this example, the FortiGate pulls updates from an external resource: a REST API interface created using JSONBIN.io. 

# To create the REST API interface:

1. Go to JSONBIN.io and click Quick Create JSON. 

2. Enter a name for the JSON file and select when it expires. 

3. Copy in the following JSON then click Create Bin: 

```json
{
    "addresses": [ 
        "name": "ip_address",
        "value": [ 
            "172.16.200.1-172.16.200.254",
            "192.168.4.1-192.168.4.254"
        ],
        "description": "generic object IP Address"
    ],
    {
        "name": "mac_address",
        "value": [ 
            "00:0c:29:1b:40:c9",
            "00:0c:29:f6:0d:49",
            "00:0c:29:63:40:09"
        ],
        "description": "generic object MAC Address"
    }
} 
```

4. Copy the generated Access URL. 

# To create and test a generic connector that uses the external feed update method in the GUI:

1. On the FortiGate, go to Security Fabric $>$ External Connectors and click Create New. 

2. Enter a name for the connector, such as gen_obj_range. 

3. Set Update method to External feed. 

4. Set the URL of external resource to the Access URL copied from JSONBIN.io. 

5. In the JSON Mapping, change the Path to address object to record.addresses. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/ead2f4f9633f6db944881b82e72768b050613231f5d2890f3be66a83174e6a40.jpg)


6. Click OK. 

The connector imports the IP and MAC addresses and automatically creates address objects on the FortiGate. The address object names are a combination of the connector name and the name of the content, for example gen_obj_range_ip_address. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/967a0980d901600e4bdb634afa0ef7498ffb75a1ffa62ebe400ae1d5c445c4b8.jpg)


7. Edit the address object then select View Matched Addresses from the right side bar, or hover over the object name then select View Matched Addresses in the popup message. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/0d1958d1292507cfe6df53619dfacf415613045096a57a2bce7df4f7cf543014.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/24f13f265bc91de4682665aa44dcf3e1b951c1e6c982b5cbc10790c4957f6565.jpg)


To create a generic connector that uses the external feed update method in the CLI: 

1. Create the generic connector: 

```shell
config system external-resource  
edit "gen_obj_range"  
set type generic-address  
set namespace "gen_obj_range"  
set object-array-path "$.record_addresses"  
set resource "https://api.jsonbin.io/v3/qs/6748a04dacd3cb34a8b09811"  
next  
end 
```

2. Check the matched IP addresses: 

```txt
show firewalladdressgen_obj_range_ip_address   
configfirewalladdress edit"gen_obj_range_ip_address" set uuid 711443a0-a6cc-51ef-9a0c-0db7194a28d7 set type dynamic set sub-type external-resource setcomment"genericobjectIPAddress" set obj-tag "ip_address" set tag-type "classification" next   
end   
#diagnosefirewalldynamiclistgen_obj_range_ip_address CMDBname:gen_obj_range_ip_address gen_obj_range_ip_address:ID(88) 
```

```txt
RANGE(172.16.200.1-172.16.200.254)  
RANGE(192.168.4.1-192.168.4.254)  
Total IP dynamic range blocks: 2.  
Total IP dynamic addresses: 508. 
```

3. Check the matched MAC addresses: 

```txt
show firewalladdressgen_obj_range_mac_address   
configfirewalladdress edit"gen_obj_range_mac_address" set uuid 7114802c-a6cc-51ef-c4d3-c98a769ccf33 set type dynamic set sub-type external-resource set comment "generic object MAC Address" set obj-tag "mac_address" set obj-type mac set tag-type "classification" next   
end   
#diagnose firewallldynamiclistgen_obj_range_mac_address CMDB name:gen_obj_range_mac_address gen_obj_range_mac_address:ID(220) MAC(00:0c:29:1b:40:c9) MAC(00:0c:29:f6:0d:49) MAC(00:0c:29:63:40:09) TotalMACdynamicaddresses:3. 
```

# Push API update method example

In this example, an external resource update is pushed to the FortiGate through the FortiGate's REST API. A Linux PC is connected to the FortiGate and used as the external resource. 

# To create and test a generic connector that uses the push API update method in the GUI:

1. On the FortiGate, go to Security Fabric $>$ External Connectors and click Create New. 

2. Enter a name for the connector, such as gen_push_range. 

3. Set Update method to Push API. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/59e2ded39eb4f6f09823dd1a8b90bafce1357377e1b7be706659c26ec680ad4d.jpg)


# 4. Click OK.

The External Feed Push API Information pane opens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/b6ad084944509ed158a5c0d2784f02f3480c355850c0d4da8b01f7fc6499e7c0.jpg)


5. Copy the Sample cURL request and edit the entries, such as API key, IP Address, and son on. In this example, the cURL request is: 

```batch
curl -k -X POST -H 'Authorization: Bearer xxxxxxxxxx' --data '{"mkey": "gen.push_range", "data": {"addresses": ["name":"ip_address","value": ["172.16.200.1- 
```

```txt
172.16.200.254", "192.168.4.1-192.168.4.254"], "description": "generic object IP Address"},
{"name":"mac_address","value":{
"00:0c:29:1b:40:c9","00:0c:29:f6:0d:49","00:0c:29:63:40:09"], "description":"generic object MAC Address{}\}]}}' "https://172.16.116.210:48182/api/v2/monitor/system/external-resource/generic-address" 
```

6. Send the JSON request to the FortiGate through the Linux PC. 

The connector imports the IP and MAC addresses and automatically creates address objects on the FortiGate. The address object names are a combination of the connector name and the name of the content, for example gen_obj_push_ip_address. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/ccf1e78ecde200a2a4d4de6fed8a2dbe05ce19135baa211fc90019bf1ae88d5b.jpg)


7. Edit the address object then select View Matched Addresses from the right side bar, or hover over the object name then select View Matched Addresses in the popup message. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/78fc7a193f9729238bb2a2db9d66f5e7c60e474a4e103159779d102f9fcd68ea.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/defe1dcd126eb9d6b90d6dedeb0d99883b3136499712b22d444bb2f7d684eb57.jpg)


# To create and test a generic connector that uses the push API update method in the CLI:

1. Create the generic connector: 

```txt
config system external-resource edit "gen.push_range" 
```

```txt
set type generic-address set namespace "gen.push_range" set update-method push set comments "test gen.push_range" next end 
```

2. Send the JSON request to the FortiGate through the Linux client used in this example. 

```txt
curl -k -X POST -H 'Authorization: Bearer xxxxxxxxxx' --data '{"mkey": "gen.push_range", "data": {"addresses": ["name":"ip_address","value":[172.16.200.1- 172.16.200.254","192.168.4.1-192.168.4.254"], "description":"generic object IP Address"}, {"name":"mac_address","value": ["00:0c:29:1b:40:c9","00:0c:29:f6:0d:49","00:0c:29:63:40:09"], "description":"generic object MAC Address"}]}}' "https://172.16.116.210:48182/api/v2/monitor/system/externalresource/generic-address" 
```

3. Check the matched IP addresses: 

```txt
show firewalladdressgen.push_range_ip_address   
configfirewalladdress edit"gen.push_range_ip_address" set uuid b2012094-ac5e-51ef-354d-cd13120322c4 set type dynamic set sub-type external-resource setcomment"genericobjectIPAddress" set obj-tag "ip_address" set tag-type "classification" next   
end   
#diagnosefirewalldynamiclistgen.push_range_ip_address CMDB name:gen.push_range_ip_address gen.push_range_ip_address:ID(254) RANGE(172.16.200.1-172.16.200.254) RANGE(192.168.4.1-192.168.4.254)   
Total IP dynamic range blocks:2.   
Total IP dynamic addresses:508. 
```

4. Check the matched MAC addresses: 

```ruby
show firewalladdressgen.push_range_mac_address   
configfirewalladdress edit"gen.push_range_mac_address" setuuidb2015c62-ac5e-51ef-75ef-8bc7586e5238 set type dynamic set sub-type external-resource setcomment"genericobjectMACAddress" set obj-tag"mac_address" set obj-type mac set tag-type "classification" next   
end 
```

```txt
diagnose firewalldynamictiagen.push_rangeMac_address CMDBname:gen.push_rangeMac_address gen.push_rangeMac_address:ID(98) MAC(00:0c:29:1b:40:c9) MAC(00:0c:29:f6:0d:49) MAC(00:0c:29:63:40:09) TotalMACdynamicaddresses:3. 
```

# Troubleshooting

The following topics provide troubleshooting information for the Fortinet Security Fabric: 

l Viewing a summary of all connected FortiGates in a Security Fabric on page 4412 

l Diagnosing automation stitches on page 4415 

# Viewing a summary of all connected FortiGates in a Security Fabric

In downstream FortiGates, the diagnose sys csf global command shows a summary of all of the connected FortiGates in the Security Fabric. 


To view a Security Fabric summary on a downstream FortiGate:


```python
# diagnose sys csf global
Current vision:
{
    "path":"FGVM01TM19000001",
    "mgmt_ip_str":"104.196.102.183",
    "mgmt_port":"10403",
    "sync_mode":1,
    "saml_role":"identity-provider",
    "admin_port":443,
    "serial":"FGVM01TM19000001",
    "host_name":"admin-root",
    "firmware_versionmajor":6,
    "firmware_versionminor":2,
    "firmware_versionpatch":0,
    "firmware_version_build":1010,
    "subtree_membership":[
        {"serial":"FGVM01TM19000002"},
        {"serial":"FGVM01TM19000003"} 
```

```jsonl
}, { "serial":"FGVM01TM19000004" }, { "serial":"FGVM01TM19000005" } ] }, { "path":"FGVM01TM1900001:FGVM01TM1900002", "mgmt_ip_str":"104.196.102.183", "mgmt_port":10423, "sync_mode":1, "saml-role":"service-provider", "admin_port":443, "serial":"FGVM01TM1900002", "host_name":"Branch_Office_01", "firmware_versionmajor":6, "firmware_versionminor":2, "firmware_versionpatch":0, "firmware_version_build":1010, "upstream_intf":"Branch-HQ-A", "upstreamSerializable":"FGVM01TM1900001", "parentserial":"FGVM01TM1900001", "parent hostname":"admin-root", "upstream_status":"Authorized", "upstream_ip":22569994, "upstream_ip_str":"10.100.88.1", "subtree_membership":[ ], "is_discovered":true, "ip_str":"10.0.10.2", "downstream_intf":"To-HQ-A", "idx":1 }, { "path":"FGVM01TM1900001:FGVM01TM1900003", "mgmt_ip_str":"104.196.102.183", "mgmt_port":10407, "sync_mode":1, "samlrole":"service-provider", "admin_port":443, "serial":"FGVM01TM1900003", "host_name":"Enterprise_Seond_Floor", "firmware_versionmajor":6, "firmware_versionminor":2, "firmware_versionpatch":0, "firmware_version_build":1010, "upstream_intf":"port3", "upstreamSerializable":"FGVM01TM19000001", "parentserial":"FGVM01TM19000001", 
```

```python
"parent_hostname":"admin-root", "upstream_status":"Authorized", "upstream_ip":22569994, "upstream_ip_str":"10.100.88.1", "subtree_membership":[ ], "is_discovered":true, "ip_str":"10.100.88.102", "downstream_intf":"port1", "idx":2 }, { "path":"FGVM01TM19000001:FGVM01TM19000004", "mgmt_ip_str":"104.196.102.183", "mgmt_port":"10424, "sync_mode":1, "samlrole":"service-provider", "admin_port":"443, "serial":"FGVM01TM1900004", "host_name":"Branch_Office_02", "firmware_versionmajor":6, "firmware_versionminor":2, "firmware_versionpatch":0, "firmware_version_build":1010, "upstream_intf":"HQ-MPLS", "upstreamSerializable":"FGVM01TM19000001", "parentserial":"FGVM01TM19000001", "parent hostname":"admin-root", "upstream_status":"Authorized", "upstream_ip":"22569994, "upstream_ip_str":"10.100.88.1", "subtree_membership":[ ], "is_discovered":true, "ip_str":"10.0.12.3", "downstream_intf":"To-HQ-MPLS", "idx":3 }, { "path":"FGVM01TM19000001:FGVM01TM19000005", "mgmt_ip_str":"104.196.102.183", "mgmt_port":"10404, "sync_mode":1, "samlrole":"service-provider", "admin_port":"443, "serial":"FGVM01TM19000005", "host_name":"Enterprise_First_Floor", "firmware_versionmajor":6, "firmware_versionminor":2, "firmware_versionpatch":0, "firmware_version_build":1010, "upstream_intf":"port3", 
```

```txt
"upstream_serial":"FGVM01TM19000001", "parent_serial":"FGVM01TM19000001", "parent_hostname":"admin-root", "upstream_status":"Authorized", "upstream_ip":22569994, "upstream_ip_str":"10.100.88.1", "subtree_membership":[ ], "is_discovered":true, "ip_str":"10.100.88.101", "downstream_intf":"port1", "idx":4 } ] 
```

# Diagnosing automation stitches

Diagnose commands are available to: 

l Test an automation stitch 

l Enable or disable log dumping for automation stitches 

l Display the settings of every automation stitch 

l Display statistics on every automation stitch 

# To test an automation stitch:

```html
diagnose automation test <automation-stitch-name> 
```

Example: 

```txt
diagnose automation test HA-failover automation test is done. stitch:HA-failover 
```

# To toggle log dumping:

```txt
diagnose test application autod 1 
```

Examples: 

```txt
diagnose test application autod 1 autod log dumping is enabled 
```

```txt
diagnose test application autod 1  
autod log dumping is disabled  
autod logs dumping summary:  
autod dumped total:7 logs, num of logids:4 
```

# To display the settings for all of the automation stitches:

diagnose test application autod 2 

# Example:

```yaml
# diagnose test application autod 2
csv: enabled root:yes
total stitches activated: 3
stitch: Compromised-IP-Banned
		destinations: all
		 trigger: Compromised-IP-Banned
		 local hit: 0 relayed to: 0 relayed from: 0
			 actions:
					Compromised-IP-Banned_ban-ip type:ban-ip interval:0
stitch: HA-failover
		destinations: HA-failover_ha-cluster_25;
	 trigger: HA-failover
		.local hit: 0 relayed to: 0 relayed from: 0
			 actions:
					HA-failover_email type@email interval:0
				 subject: HA Failover
				 mailto:admin@example.com;
stitch: reboot
		destinations: all
	 trigger: reboot
		.local hit: 0 relayed to: 0 relayed from: 0
			 actions:
					paction1 type:alicloud-function interval:0
							pdelay:1 required:yes
							Account ID: id
						 Region: region
							Function domain: fc.aliyuncs.com
							Version: versoin
						 Service name: serv
							Function name: funcy
							headers: 
```

# To display statistic on all of the automation stitches:

diagnose test application autod 3 

# Example:

stitch: Compromised-IP-Banned local hit: 0 relayed to: 0 relayed from: 0 

```txt
last trigger:Wed Dec 31 20:00:00 1969   
last relay:Wed Dec 31 20:00:00 1969   
actions: Compromised-IP-Banned_ban-ip: done: 1 relayed to: 0 relayed from: 0 last trigger:Wed Dec 31 20:00:00 1969 last relay:   
stitch: HA-failover local hit: 0 relayed to: 0 relayed from: 0 last trigger:Thu May 24 11:35:22 2018 last relay:Thu May 24 11:35:22 2018 actions: HA-failover_email: done: 1 relayed to: 1 relayed from: 1 last trigger:Thu May 24 11:35:22 2018 last relay:Thu May 24 11:35:22 2018   
stitch: reboot local hit: 2 relayed to: 1 relayed from: 1 last trigger:Fri May 3 13:30:56 2019 last relay:Fri May 3 13:30:23 2019 actions: action1 done: 1 relayed to: 0 relayed from: 0 last trigger:Fri May 3 13:30:56 2019 last relay:   
logid2stitch mapping: id:20103 local hit: 0 relayed to: 0 relayed from: 0 License Expiry lambada   
id:32138 local hit: 2 relayed to: 1 relayed from: 1 Compromised-IP-Banned HA-failover reboot   
action runcfg&stats:   
total:2 cur:0 done:1 drop:1 email: flags:10 stats: total:1 cur:0 done:1 drop:0 fortixplorer-notification: flags:1 stats: total:0 cur:0 done:0 drop:0 alert: flags:0 stats: total:0 cur:0 done:0 drop:0 disable-ssid: flags:7 stats: total:0 cur:0 done:0 drop:0 
```

```yaml
quarantine: flags:7 stats: total:0 cur:0 done:0 drop:0   
quarantine-forticlient: flags:4 stats: total:0 cur:0 done:0 drop:0   
quarantine-nsx: flags:4 stats: total:0 cur:0 done:0 drop:0   
ban-ip: flags:7 stats: total:0 cur:0 done:0 drop:0   
aws-lambda: flags:11 stats: total:0 cur:0 done:0 drop:0   
webhook: flags:11 stats: total:0 cur:0 done:0 drop:0   
cli-script: flags:10 stats: total:0 cur:0 done:0 drop:0   
azure-function: flags:11 stats: total:1 cur:0 done:0 drop:1   
google-cloud-function: flags:11 stats: total:0 cur:0 done:0 drop:0   
alicloud-function: flags:11 stats: total:0 cur:0 done:0 drop:0 
```

# Log and Report

Logging and reporting are useful components to help you understand what is happening on your network, and to inform you about certain network activities, such as the detection of a virus, a visit to an invalid website, an intrusion, a failed log in attempt, and myriad others. 

Logging records the traffic that passes through, starts from, or ends on the FortiGate, and records the actions the FortiGate took during the traffic scanning process. After this information is recorded in a log message, it is stored in a log file that is stored on a log device (a central storage location for log messages). FortiGate supports sending all log types to several log devices, including FortiAnalyzer, FortiAnalyzer Cloud, FortiGate Cloud, and syslog servers. Approximately $5 \%$ of memory is used for buffering logs sent to FortiAnalyzer. The FortiGate system memory and local disk can also be configured to store logs, so it is also considered a log device. See Log settings and targets on page 4434 for more information. 

Reports show the recorded activity in a more readable format. A report gathers all the log information that it needs, then presents it in a graphical format with a customizable design and automatically generated charts showing what is happening on the network. Reports can be generated on FortiGate devices with disk logging and on FortiAnalyzer devices. 

FortiView is a more comprehensive network reporting and monitoring tool. It integrates real-time and historical data into a single view in FortiOS. For more information, see FortiView monitors on page 167. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/ba148f8ce35c3693a9311e54f6ddc9e341b88aa5bb20994cd7741f38e15dd658.jpg)


Performance statistics are not logged to disk. Performance statistics can be received by a syslog server or by FortiAnalyzer. 

The following topics provide information about logging and reporting: 

l Viewing event logs on page 4419 

l System Events log page on page 4422 

l Security Events log page on page 4427 

l Reports page on page 4431 

l Log settings and targets on page 4434 

l Logging to FortiAnalyzer on page 4440 

l Advanced and specialized logging on page 4452 

l Sample logs by log type on page 4490 

l Troubleshooting on page 4514 

# Viewing event logs

Event log subtypes are available on the Log & Report $>$ System Events page. Not all of the event log subtypes are available by default. See System Events log page on page 4422 for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/d057f0d4ccabc6887ac7869f0292f0720ebccb3d47faa0a996d41511ddd10bca.jpg)


When viewing event logs in the Logs tab, use the event log subtype dropdown list on the to navigate between event log types. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/ce5ba50b51fae3a913eb53ff0f185ea8e9c4b388d8b5b3f13c1a15b825871040.jpg)


<table><tr><td>System Events</td><td>Always available.</td></tr><tr><td>Router Events</td><td>Always available.</td></tr><tr><td>VPN Events</td><td>Available when VPN is enabled in System &gt;Feature Visibility.</td></tr><tr><td>SD-WAN Events</td><td>Always available.</td></tr><tr><td>User Events</td><td>Always available.</td></tr><tr><td>Endpoint Events</td><td>Available when Endpoint Control is enabled in System &gt; Feature Visibility.</td></tr><tr><td>HA Events</td><td>Always available.</td></tr><tr><td>Security Rating Events</td><td>Always available, but logs are only generated when a Surface Attack Security Rating License is registered.</td></tr><tr><td>WAN Opt. &amp; Cache Events</td><td>Available on devices with two hard disks by default. On devices with one hard disk, the disk usage must be set to wanopt and then WAN Opt. &amp; Cache must be enabled in System &gt; Feature Visibility.</td></tr><tr><td>WiFi Events</td><td>Available on hardware devices when WiFi Controller is enabled in System &gt; Feature Visibility.</td></tr><tr><td>FortiExtender Events</td><td>Available when FortiExtender is enabled in System &gt; Feature Visibility.</td></tr><tr><td>SDN Connector Events</td><td>Always available.</td></tr><tr><td>FortiSwitch Events</td><td>Available when Switch Controller is enabled in System &gt; Feature Visibility.</td></tr><tr><td>CIFS Events</td><td>Always available.</td></tr><tr><td>REST API Events</td><td>Always available.</td></tr></table>

Logs can be filtered by date and time in the Log & Report $>$ System Events page. The log viewer can be filtered with a custom range or with specific time frames. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/e8239035699eac36d284654f8b5d50ce8b52ac926ff57de0cc2d5761fdb6368b.jpg)


UTM logs can also be filtered by date and time in Log & Report $>$ Security Events. See Security Events log page on page 4427. 

The time frame available is dependent on the source: 

l Logs sourced from FortiAnalyzer, FortiGate Cloud, and FortiAnalyzer Cloud have the same time frame options as FortiView (5 minutes, 1 hour, 24 hours, or 7 days). 

<table><tr><td colspan="8">Summary Logs</td></tr><tr><td colspan="8">Search</td></tr><tr><td rowspan="4">Date/Time</td><td rowspan="4"></td><td rowspan="4">Source</td><td rowspan="4">Destination</td><td rowspan="4">Application Name</td><td rowspan="4">Action</td><td rowspan="4">Application</td><td>5 minutes</td></tr><tr><td>1 hour</td></tr><tr><td>24 hours</td></tr><tr><td>7 days</td></tr><tr><td>2022/07/29 13:06:44</td><td></td><td>10.100.94.6</td><td>216.232.132.102 (2.debian.pool.ntp.org)</td><td>NTP</td><td>Pass</td><td></td><td></td></tr><tr><td>2022/07/29 13:06:44</td><td></td><td>10.200.1.13</td><td>206.108.0.131 (1.debian.pool.ntp.org)</td><td>NTP</td><td>Pass</td><td></td><td></td></tr></table>

l Logs sourced from the Disk have the time frame options of 5 minutes, 1 hour, 24 hours, 7 days, or None. 

<table><tr><td colspan="8">Summary Logs</td></tr><tr><td colspan="4">↓</td><td>Application Control</td><td>Disk</td><td>5 minutes</td><td>Details</td></tr><tr><td colspan="6">Search</td><td>5 minutes</td><td></td></tr><tr><td>Date/Time</td><td></td><td>Source</td><td>Destination</td><td>Application Name</td><td>Action</td><td>App</td><td>1 hour
24 hours</td></tr><tr><td>2022/07/29 13:09:40</td><td></td><td>10.200.1.3</td><td rowspan="2">142.4.213.77 (3.debian,pool,ntp.org)</td><td>NTP</td><td>Pass</td><td rowspan="2">7 days
None</td><td rowspan="2">Application De</td></tr><tr><td>2022/07/29 13:09:40</td><td></td><td>10.200.1.3</td><td>NTP</td><td>Pass</td></tr></table>

l Logs source from Memory do not have time frame filters. 

A custom time frame can be applied using the Date/Time filter. If the Date/Time filter is applied, the time frame will be disabled and set to custom. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/c188ff3a0315af4a71ca9cf07ddf5e9e614e30301986949c3dea0fab373e1ad4.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/70c781e2332cacd3ef6839fb88ff7db124ca9ea145af832962f09c4c6d14e56f.jpg)


Time frame settings for each Log & Report page are independent of each other. For example, if you change the time frame on the System Events page, the time frame will be different than that of the Security Events page unless it is also changed to match. 

# System Events log page

The Log & Report $>$ System Events page includes: 

l A Summary tab that displays the top five most frequent events in each type of event log and a line chart to show aggregated events by each severity level. Clicking on a peak in the line chart will display the specific event count for the selected severity level. 

l A Logs tab that displays individual, detailed log views for event type. 

The Summary tab includes the following: 

l Event list footers show a count of the events that relate to the type. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/f66797d9877b5a4f5828aea9b2bc06564f7011d2e7d7146c1ef6d911641e967b.jpg)


l A count of the total events is shown at the top of the Summary. Hovering over the count shows the number of events with a time stamp. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/9bfdbf6e45962b49f115ebda408858813b4c3f21accd5bc997ac17b6ef796ac0.jpg)


l Hovering over the Total Events By Level shows the shows the number of events with a time stamp. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/d9e0feb8a73c1140220593339dece7e24411415db58b1948114eeef449c2cfa9.jpg)


l Clicking on any event type title opens the Logs page for that event type filtered by the selected time span. 

For example, clicking VPN Events opens the following page: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/a3c5d085db5d24f5ea79c1806a931fb35a8f770d06abecf8bf209a42ca613519.jpg)


l Clicking on any event entry opens the Logs page for that event type filtered by the selected time span and log description. 

For example, in the General System Events box, clicking Admin logout successful opens the following page: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/52127cbcd8fee69866ebab91315b51c5546acee64516f140b81ac31adf0cd432.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/2ba5eb0532ac1b17ee2b5c483aa4b85ace8cf51794c7d3912d1eea5aa2217ffe.jpg)


Disk logging and historical FortiView must be enabled for the Summary tab to display valid data. See Log settings and targets on page 4434 for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/74528063944036fcbd7309a81e4cf3fd455e47e6de284cc64103d6805990f4e1.jpg)


A FortiOS Event Log trigger can be created using the shortcut on any Logs tab. Select a log, then right-click and select Create Automation Trigger. See System Events page shortcut on page 4186 for more information. 

A time frame can be selected from the dropdown. 

209 Events 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/2b4f083d78306a6e57c4d4ae6162434e33233254b9d657383e4cdb0cb54d2345.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/cffb0f671349e9c264141ad872969a1b0678a640936eb10cd0c2f69ea13c0ec6.jpg)


Disk 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/7c20c6ef49d0a73b8e427fc083659cc64879e5dd587f4af7f8841c7dc2f58e48.jpg)


①1hour 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/f6aa0db89f45f1201832a84dda18a6f08a4667d0e796ae638f5a9e9fb7918d73.jpg)


minutes 

Total Events 

?1hour 

Emerge 

①24 hours 

Alert Critie 

Error 

Warning 

Notice 

Information ion 

Debug 

The line chart will display all of the system events, and the non-empty event cards will list up to five Top Event entries within the time frame set. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/31ada796a1b473b6c6e3233baba276c9386306e9edf315d2e7a7d35f9fdceae2.jpg)


Data is retrieved from FortiView with the 5 minutes range updated first. When selecting either the 1 hour or 24 hours time range, there may be a delay to update Top Event entries. 

Up to 100 Top Event entries can be listed in the CLI using the diagnose fortiview result event-log command. 

# To view filtered log information:

1. Go to Log & Report $>$ System Events. 

2. Select the Logs tab. 

3. Hover over the leftmost column and click the gear icon. A list of column you can filter is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/81b469c465ade847e7eab483285bd87550e207eb9e51d3482d0f927fc4a1fe97.jpg)


4. Select the columns you want displayed. 

5. Click Apply. The selected columns are displayed. 

6. Click the filter icon for the column you want to filter. The filter dialog is displayed and the number of logs for each filter type is listed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/5a70e48af43b31aa9d21dcdd616dca184f1e86bb39443dc48aca2a27dc7704b1.jpg)


7. Select the filters you want and click Apply. The logs that match the set filters are displayed and the filter is listed in the search bar. 

8. Select the log you want to see more information on. 

9. Click Details. The Log Details pane is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/4690d473f2f6929f4cf688dae1854cfa33e260abea69d11bd3c8f9248f6847dd.jpg)


# To list system events in the CLI:

# diagnose fortiview result event-log 

data(1646760000-1646846401): 

0). subtype-ha | eventname-HA device interface failed | level-warning | count-1 | 

1). subtype-system | eventname-DHCP statistics | level-information | count-40 | 

2). subtype-system | eventname-Super admin left VDOM | level-information | count-13 | 

3). subtype-system | eventname-Admin performed an action from GUI | level-warning | count-5 | 

4). subtype-system | eventname-Super admin entered VDOM | level-information | count-4 | 

5). subtype-system | eventname-Global setting changed | level-notice | count-3 | 

6). subtype-system | eventname-Attribute configured | level-information | count-2 | 

7). subtype-system | eventname-Clear active sessions | level-warning | count-2 | 

8). subtype-system | eventname-Disk log rolled | level-notice | count-2 | 

9). subtype-system | eventname-Log rotation requested by FortiCron | level-notice | count-1 | 

10). subtype-system | eventname-Report generated successfully | level-notice | count-1 | 

11). subtype-system | eventname-Test | level-warning | count-1 | 

12). subtype-system | eventname-VDOM added | level-notice | count-1 | 

13). subtype-user | eventname-Authentication failed | level-notice | count-1 | 

14). subtype-user | eventname-Authentication lockout | level-warning | count-1 | 

15). subtype-user | eventname-FortiGuard override failed | level-warning | count-1 | 

The data is collected from FortiView for the last 24 hours by default. To specify a specific time range, customize the time filter using the diagnose fortiview time command. 

# To filter the time range of system events in the CLI:

# diagnose fortiview time <arg1> <arg2> 

Where <arg1> is the start time in YYYY-MM-DD HH:MM:SS and <arg2> is the end time in YYYY-MM-DD HH:MM:SS. 

# Security Events log page

The Log & Report $>$ Security Events log page includes: 

l A Summary tab that displays the five most frequent events for all of the enabled UTM security events. 

l A Logs tab that displays individual, detailed logs for each UTM type. 

The Summary tab includes the following: 

l Event list footers show a count of the events that relate to the type. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/2c512b648b34cab531e5261ab9b6eaf2337424ea51630a2a65a2645980de2358.jpg)


l A count of the total events is shown at the top of the Summary. Hovering over the count shows the number of events with a time stamp. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/5f6b1884c254663b544fb6adbd8858bed4e2348e0a388d8d12ec8b9418dc38df.jpg)


l Clicking on any event type title opens the Logs page for that event type filtered by the selected time span. 

For example, clicking Application Control opens the following page: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/49925d6ed94aeef1c3b762c2f2ab3d1461b2c4dadf39e1239be0927c1fe4619a.jpg)


The security event type can be changed in the top-right dropdown list. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/1874ae4188c5a739c94e377cfc8e206db28627140f9acdcf2aff9061a33df80a.jpg)


l Clicking on any event entry opens the Logs page for that event type filtered by the selected time span and log description. 

For example, in the Application Control box, clicking Network.Service opens the following page: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/eec441ec4ed1e02a04d6da7cca6395cb4449fc32f61b669cb99d45305cae95ba.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/68bac4ddd7c7f8feb01432dfc2652e2d3f70d6f3d30e61edd7796a6409c30e30.jpg)


Disk logging and historical FortiView must be enabled for the Summary tab to display valid data. See Log settings and targets on page 4434 for more information. 

A time frame can be selected from the dropdown. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/ab32dadb9ccfc63372305aa6c43931cbf2d1abcc0ffd5ad3bb432b719d0027fe.jpg)


The non-empty security event cards will list up to five top entries within the time range set. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/b92c54085f4d932ac698b425beafc60e9c9c47b3ccb7c930aac6ea7a72501991.jpg)


Data is retrieved from FortiView with the 5 minutes range updated first. When selecting either the 1 hour or 24 hours time range, there may be a delay to update top security event entries. Logs sourced from the Disk have different time frames available for filtering. See Viewing event logs on page 4419. 

Up to 100 top security event entries can be listed in the CLI using the diagnose fortiview result security-log command. 

# To list security events in the CLI:

```txt
diagnose fortiview result security-log [<filters>] 
```

# To list security events in the CLI with no filters applied:

```txt
# diagnose fortiview result security-log data(1646862300-1646948701): 0). logcat-2 | logcatname-virus | logid-0211008192 | eventname-EICAR_TEST_FILE | eventname_ field-virus | action-blocked | count-1 | 1). logcat-2 | logcatname-virus | logid-0211008192 | eventname-virus_test3 | eventname_field- virus | action-passthrough | count-1 | 2). logcat-2 | logcatname-virus | logid-0212008448 | eventname-filename | eventname_field- virus | action-passthrough | count-1 | 3). logcat-3 | logcatname-webfilter | logid-0318012800 | eventname- | eventname_field-catdesc | action-blocked | count-2 | 4). logcat-3 | logcatname-webfilter | logid-0316013056 | eventname-Information Technology | eventname_field-catdesc | action-blocked | count-1 | 5). logcat-3 | logcatname-webfilter | logid-0316013056 | eventname-Malicious Websites | eventname_field-catdesc | action-blocked | count-1 | 6). logcat-4 | logcatname-ips | logid-0419016384 | eventname-Eicar.Virus.Test.File | eventname_field-attack | action-dropped | count-3 | 7). logcat-4 | logcatname-ips | logid-0422016400 | eventname-test.Botnet | eventname_field- attack | action-detected | count-1 | 8). logcat-7 | logcatname-anomaly | logid-0720018432 | eventname-tcp_syn_flood | eventname_ field-attack | action-clear_session | count-1 
```

```txt
9). logcat-10 | logcatname-app-ctrl | logid-1059028704 | eventname-Storage.Backup | eventname_field-appcat | action-pass | count-9 |
10). logcat-10 | logcatname-app-ctrl | logid-1059028704 | eventname-Video/Audio | eventname_field-appcat | action-pass | count-3 |
11). logcat-10 | logcatname-app-ctrl | logid-1059028672 | eventname-im | eventname_field-appcat | action-pass | count-1 |
12). logcat-10 | logcatname-app-ctrl | logid-1059028704 | eventname-P2P | eventname_field-appcat | action-pass | count-1 |
13). logcat-15 | logcatname-dns | logid-1501054400 | eventname-Domain blocked because it is in the domain-filter list | eventname_field-logid | action-block | count-1 |
14). logcat-17 | logcatname-ssl | logid-1700062300 | eventname-SSL connection is blocked due to the server certificate is blocklisted | eventname_field-logid | action-blocked | count-1 |
15). logcat-16 | logcatname-ssh | logid-1600061002 | eventname-SSH shell command is detected | eventname_field-logid | action-passthrough | count-1 |
16). logcat-16 | logcatname-ssh | logid-1601061010 | eventname-SSH channel is blocked | eventname_field-logid | action-blocked | count-1 |
17). logcat-12 | logcatname-waf | logid-1200030248 | eventname-Web application firewall blocked application by signature | eventname_field-logid | action-blocked | count-1 |
18). logcat-8 | logcatname-voip | logid-0814044032 | eventname-Logid_44032 | eventname_field-logid | action-permit | count-1 |
19). logcat-5 | logcatname-emailfilter | logid-0513020480 | eventname-SPAM notification | eventname_field-logid | action-blocked | count-1 
```


To list blocked security events in the CLI:


```txt
# diagnose fortiview result security-log action=blocked data(1646862600-1646949001): 0). logcat-2 | logcatname-virus | logid-0211008192 | eventname-EICAR_TEST_FILE | eventname_ field-virus | action-blocked | count-1 | 1). logcat-3 | logcatname-webfilter | logid-0318012800 | eventname- | eventname_field-catdesc | action-blocked | count-2 | 2). logcat-3 | logcatname-webfilter | logid-0316013056 | eventname-Information Technology | eventname_field-catdesc | action-blocked | count-1 | 3). logcat-3 | logcatname-webfilter | logid-0316013056 | eventname-Malicious Websites | eventname_field-catdesc | action-blocked | count-1 | 4). logcat-17 | logcatname-ssl | logid-1700062300 | eventname-SSL connection is blocked due to the server certificate is blocklisted | eventname_field-logid | action-blocked | count-1 | 5). logcat-16 | logcatname-ssh | logid-1601061010 | eventname-SSH channel is blocked | eventname_field-logid | action-blocked | count-1 | 6). logcat-12 | logcatname-waf | logid-1200030248 | eventname-Web application firewall blocked application by signature | eventname_field-logid | action-blocked | count-1 | 7). logcat-5 | logcatname-emailfilter | logid-0513020480 | eventname-SPAM notification | eventname_field-logid | action-blocked | count-1 
```

# Reports page

The Log & Report $>$ Reports page consolidates FortiAnalyzer, FortiGate Cloud, and Local log reports. Administrators can generate, delete, and edit report schedules, and view and download generated reports. The Reports page is organized into dedicated tabs: 

l FortiAnalyzer on page 4431 

l FortiGate Cloud on page 4433 

l Local on page 4433 

# FortiAnalyzer

FortiAnalyzer reports can be viewed in the FortiAnalyzer tab. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/578eb5d7c4a54364f459a1bf47d5a6bb286b6b29772e58836a0fb847511a666c.jpg)


FortiAnalyzer must be configured in FortiOS. If the FortiGate is unauthorized on FortiAnalyzer, or the connection to FortiAnalyzer is down, the FortiAnalyzer tab loads with No results. 

When the Security Fabric is enabled, only the root FortiGate can run, edit, and delete FortiAnalyzer reports. Downstream FortiGates can only view the generated reports. 

# To edit a report schedule:

1. Go to Log & Report $>$ Reports and select the FortiAnalyzer tab. 

2. Select Scheduled. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/403e52885099d5b6bf2ce3e946ebac576ef387e78423939f17b98024f17bf682.jpg)


3. Select a report and click Edit Schedule. The Edit Schedule pane opens. In this example, the schedule for the Bandwidth and Applications report is changed to run from every week to every two weeks. 

4. In the Schedule section, set the values for Generate report every to 2 week(s). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/d802a6f6077b2811181e422b19bf07376be8435fcadf0c7a27f7224fad2bc671.jpg)


# 5. Click OK.

The schedule is also updated automatically in FortiAnalyzer for the same report (go to Reports $>$ Report Definitions $>$ All Reports and edit the report to view the settings). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/da09930aeb4c198f48c36d18853978f07d371830f065d25c747cb9e390131989.jpg)


# To view and download reports:

# 1. Go to Log & Report $>$ Reports and select the FortiAnalyzer tab.

A pie chart displays the total count of FortiAnalyzer reports, categorized by report title. Generated reports are listed below and arranged by title, which includes reports from all VDOMs. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/84d8752fec188834465d8c008a183f2ce7b669829873c4210c01633469c5ec0f.jpg)


# 2. In the pie chart, click the a segment to filter reports.

# 3. In the filtered results, select the report. Right-click and select Download.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/0861b7d4bf386ee112b7bd4a473553b2f6c149afac0bfb78418c77538bcd559b.jpg)


4. Select a file format. The report is saved to the default download location. 

# FortiGate Cloud

Reports can be viewed and downloaded from the FortiGate Cloud tab. Select Refresh to regenerate the available reports. 

<table><tr><td colspan="4">FortiAnalyzer FortiGate Cloud Local</td></tr><tr><td colspan="4">Refresh Download View Launch Portal</td></tr><tr><td colspan="4">Name Start Time End Time Schedule</td></tr><tr><td>360 Degree Activities Report</td><td>2022/11/20 00:00:00</td><td>2022/11/27 00:00:00</td><td>Weekly</td></tr><tr><td>360 Degree Activities Report</td><td>2022/11/13 00:00:00</td><td>2022/11/20 00:00:00</td><td>Weekly</td></tr><tr><td>360 Degree Activities Report</td><td>2022/11/13 10:52:00</td><td>2022/11/14 10:52:00</td><td>Once</td></tr></table>

# To download a report:

1. Go to Log & Report $>$ Reports and select the FortiGate Cloud tab. 

2. Select the report. 

3. Click Download. The report is saved to the default download location. 

# To view a report:

1. Go to Log & Report $>$ Reports and select the FortiGate Cloud tab. 

2. Select the report. 

3. Click View. The report is displayed. 

You can launch the FortiGate Cloud portal from the FortiGate Cloud tab. 

# To launch the FortiGate Cloud portal:

1. Go to Log & Report $>$ Reports and select the FortiGate Cloud tab. 

2. Select Launch Portal. The FortiGate Cloud landing page opens. 

# Local

Reports can be generated, scheduled, viewed, and downloaded in the Local tab. 

# To generate a report:

1. Go to Log & Report $>$ Reports and select the Local tab. 

2. Select Generate Now. The Confirm pane opens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/0f27997d88d259851f34803e4092ccd8ee72913a71dbb914921b5725880861c9.jpg)


# 3. Click OK.

# To view a report:

1. Go to Log & Report $>$ Reports and select the Local tab. 

2. Select the report. 

3. Click View. The report is displayed. 

# To download a report:

1. Go to Log & Report $>$ Reports and select the Local tab. 

2. Select the report. 

3. Click Download. The report is saved to the default download location. 

# To schedule reports:

1. Go to Log & Report $>$ Reports and select the Local tab. 

2. Click Report Schedule. The Report Schedule pane opens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/53d90ccfb2c8a00239e76d1a6437bfeb5beeed8564d899bd9264320aa6b55373.jpg)


3. Set the schedule details. 

4. Click OK. 

# Log settings and targets

Log settings determine what information is recorded in logs, where the logs are stored, and how often storage occurs. Log settings can be configured in the GUI and CLI. In the GUI, Log & Report $>$ Log Settings provides the settings for local and remote logging. 

Log & Report $>$ Log Settings is organized into tabs: 

l Global Settings on page 4435 

l Local Logs on page 4436 

l Threat Weight on page 4436 

# Global Settings

Settings available in the Global Settings tab include: 

<table><tr><td colspan="2">UUIDs in Traffic Log</td></tr><tr><td>Policy</td><td>Define the use of policy UUIDs in traffic logs: 
· Enable: Policy UUIDs are stored in traffic logs. UUIDs can be matched for each source and destination that match a policy in the traffic log. 
See Source and destination UUID logging on page 4456 for more information. 
· Disable: Policy UUIDs are excluded from the traffic logs.</td></tr><tr><td>Address</td><td>Define the use of address UUIDs in traffic logs: 
· Enable: Address UUIDs are stored in traffic logs. When viewing Forward Traffic logs, a filter is automatically set based on UUID. 
· Disable: Address UUIDs are excluded from traffic logs.</td></tr><tr><td colspan="2">Log Settings</td></tr><tr><td>Event Logging</td><td>Define the allowed set of event logs to be recorded: 
· All: All event logs will be recorded. 
· Customize: Select specific event log types to be recorded. Deselect all options to disable event logging.</td></tr><tr><td>Local Traffic Logging</td><td>Define the allowed set of traffic logs to be recorded: 
· All: All traffic logs to and from the FortiGate will be recorded. 
· Specify: Select specific traffic logs to be recorded. Deselect all options to disable traffic logging. Local traffic logging is disabled by default due to the high volume of logs generated. 
Enable Log local-in traffic to log local traffic for local-in policies globally or per policy. See Local-in policy on page 1729.</td></tr><tr><td colspan="2">Preferences</td></tr><tr><td>Resolve Hostnames</td><td>Define the translation of IP addresses to host names: 
· Enable: Two options are available: 
· On log creation: use hostnames that are resolved on log creation. This option enables the following CLI setting: 
config log gui-display 
set resolve-ip enable 
end 
· When viewed: IP addresses are translated to host names using reverse DNS lookup while the entries are fetched and viewed. If the DNS server is not available or is slow to reply, requests may time out. This option enables the following CLI setting: 
config log gui-display</td></tr><tr><td></td><td>set resolve-hosts enable
end
• If both options are enabled in the CLI, then resolve-ip is preferred.
• Disable: IP addresses are not translated to host names. Both CLI options are disabled.</td></tr><tr><td>Resolve Unknown Applications</td><td>Define the resolution of unknown applications:
• Enable: Unknown applications are resolved using the Internet Service Database.
• Disable: Unknown applications are not resolved.</td></tr></table>

# Local Logs

Settings available in the Local Logs tab include: 

<table><tr><td colspan="2">Local Logs</td></tr><tr><td>Disk logging</td><td>Define local log storage on the FortiGate: 
• Enable: Logs will be stored on a local disk. Local disk logging is not available in the GUI if the Security Fabric is enabled. When the Security Fabric is enabled, disk logging can still be configured on the root FortiGate in the CLI but is not available for downstream FortiGates. 
• Disable: Logs will be stored remotely to FortiAnalyzer/FortiManager or to a Cloud logging device.</td></tr><tr><td>Local Reports</td><td>Define log reporting on the FortiGate: 
• Enable: Local reports will be available on the FortiGate. Reports can be reviewed in Log &amp; Report &gt; Reports in the Local tab. 
• Disable: Local reports will not be available on the FortiGate.</td></tr><tr><td>Historical FortiView</td><td>Define the presentation of log information on FortiView: 
• Enable: Historical log data will be available on a FortiView monitor. By default, logs older than seven days are deleted. Disk logging must be enabled. 
• Disable: Historical log data will not be available on FortiView.</td></tr><tr><td>Disk Usage</td><td>Presents the disk space used and the total disk space available on the disk.</td></tr></table>

# Threat Weight

Threat weight helps aggregate and score threats based on user-defined severity levels. It adds several fields such as threat level (crlevel), threat score (crscore), and threat type (craction) to traffic logs. 

Threat weight logging is enabled by default and the settings can be customized. Threats can be viewed from the Top Threats FortiView dashboard. 

# To configure threat weight settings:

1. Go to Log & Report $>$ Log Settings and select the Threat Weight tab. 

2. Adjust the settings as needed, such as individual weights per threat type and risk level values. 

3. Click Apply. 

# To add the Top Threats monitor to the dashboard:

1. In the tree menu, click Dashboard and in the FortiView section, click the $^ +$ sign (Add Monitor). 

2. In the Security section, enable Show More and click Top Threats. 

3. Configure the settings as needed. 

4. Click Add Monitor. 

5. Go to Dashboard $>$ Top Threats. The Top Threats monitor displays threats based on the scores in the traffic logs. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/ca745e6e52368566d1f94b4bf7572d4376c958d167653c26b987a722f4e5760b.jpg)


6. Double-click a threat to view the summary. 

7. Click Sources, Destinations, Countries/Regions, or Sessions to view more information. Double-click an entry to view the log details. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/ec7f80bb93b1a4b64f1eeaef7a05dc7850c6a2476f92e2bd3cd61bea3bc1f601.jpg)


# Configuring logs in the CLI

The FortiGate can store logs locally to its system memory or a local disk. Logs can also be stored externally on a storage device, such as FortiAnalyzer, FortiAnalyzer Cloud, FortiGate Cloud, or a syslog server. 

# Disk logging

Disk logging must be enabled for logs to be stored locally on the FortiGate. By default, logs older than seven days are deleted from the disk. Log age can be configured in the CLI. Approximately $75 \%$ of disk space is available for log storage. Log storage space can be determined using the diagnose sys logdisk usage command. 

# To configure local disk logging:

```txt
config log disk setting set status enable set maximum-log-age <integer> set max-log-file-size <integer> end 
```

# Remote logging

The process to configure FortiGate to send logs to FortiAnalyzer or FortiManager is identical. Remote logging to FortiAnalyzer and FortiManager can be configured using both the GUI and CLI. When using the CLI, use the config log fortianalyzer setting command for both FortiAnalyzer and FortiManager. 

If VDOMs are configured on the FortiGate, multiple FortiAnalyzers and syslog servers can be added globally. See Configuring multiple FortiAnalyzers (or syslog servers) per VDOM on page 4443 and Configuring multiple FortiAnalyzers on a FortiGate in multi-VDOM mode on page 4445 for more information. 

# To configure remote logging to FortiAnalyzer:

```txt
config log fortianalyzer setting set status enable set server <server_IP> set upload option {store-and-upload | realtime | 1-minute | 5-minute} end 
```

Remote logging can also be configured to FortiCloud, FortiSIEM, and syslog servers. Up to four syslog servers or FortiSIEM devices can be configured using the config log syslogd command and can send logs to syslog in CSV and CEF formats. 

# To configure remote logging to FortiCloud:

```txt
config log fortiguard setting set status enable 
```

```txt
set source-ip <source IP used to connect FortiCloud> end 
```


To configure remote logging to a syslog server:


```txt
config log syslogd setting set status enable set server <syslog_IP> set format {default | csv | cef |/rfc5424 | json} end 
```

# Log filters

Log filter settings can be configured to determine which logs are recorded to the FortiAnalyzer, FortiManager, and syslog servers. This allows certain logging levels and types of logs to be directed to specific log devices. 


To configure log filters for FortiAnalyzer:


```txt
config log fortianalyzer filter set severity <level> set forward-traffic {enable | disable} set local-traffic {enable | disable} set multicast-traffic {enable | disable} set sniffer-traffic {enable | disable} end 
```


To configure log filters for a syslog server:


```txt
config log syslogd filter set severity <level> set forward-traffic {enable | disable} set local-traffic {enable | disable} set multicast-traffic {enable | disable} set sniffer-traffic {enable | disable} end 
```

# Email alerts

FortiGate events can be monitored at all times using email alerts. Email alerts send notifications to up to three recipients and can be triggered based on log event and severity level. Email alerts will be sent every five minutes by default but this can be configured in the CLI. 

# To configure email alerts:

```tcl
config alertemail setting
set username <name>
set mailto1 <email>
set filter-mode {category | threshold}
set email-interval <integer>
set IPS-logs {enable | disable}
set HA-logs {enable | disable}
set antivirus-logs {enable | disable}
set webfilter-logs {enable | disable}
set log-disk-usage-warning {enable | disable} 
```

# FortiTelemetry events

When enabled, the following events for FortiTelemetry are captured in the FortiOS system event log: 

l FortiTelemetry agent discovered, online, or offline 

l FortiTelemetry agent authorized, unauthorized, rejected, or deleted 

l FortiGate connected to or disconnected from FortiTelemetry cloud server 

l Telemetry tasks pushed to FortiTelemetry agents 

# To enable telemetry event logging:

```txt
config log eventfilter set telemetry enable end 
```

# Logging to FortiAnalyzer

The following topics provide instructions on logging to FortiAnalyzer: 

l FortiAnalyzer log caching on page 4440 

l Configuring multiple FortiAnalyzers (or syslog servers) per VDOM on page 4443 

l Configuring multiple FortiAnalyzers on a FortiGate in multi-VDOM mode on page 4445 

l Switching to an alternate FortiAnalyzer if the main FortiAnalyzer is unavailable on page 4448 

# FortiAnalyzer log caching

Reliable logging to FortiAnalyzer prevents lost logs when the connection between FortiOS and FortiAnalyzer is disrupted. When reliable mode is enabled: 

1. Logs are cached in a FortiOS memory queue. 

2. FortiOS sends logs to FortiAnalyzer, and FortiAnalyzer uses seq_no to track received logs. 

3. After FortiOS sends logs to FortiAnalyzer, logs are moved to a confirm queue in FortiOS. 

4. FortiOS periodically queries FortiAnalyzer for the latest seq_no of the last log received, and clears logs from the confirm queue up to the seq_no. 

5. If the connection between FortiOS and FortiAnalyzer is disrupted, FortiOS resends the logs in the confirm queue to FortiAnalyzer when the connection is reestablished. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/61d9aeb3946307b1d7a691324a28a1202cc8915407639b68de5506d6775e4a12.jpg)


FortiAnalyzer 7.2.0 and later is required. 

# To enable reliable mode:

```txt
config log fortianalyzer setting set reliable enable end 
```

# To view the memory and confirm queues:

1. Verify that log synchronization is enabled for FortiAnalyzer: 

```python
# diagnose test application fgtlogd 1  
vdom-admin=0  
mgmt=root  
fortilog:  
faz: global, enabled  
server=172.16.200.251, realtime=1, ssl=1, state=connected  
server_log_status=Log is allowed.,  
src=, mgmt_name=FGh_Log_root_172.16.200.251, reliable=1, sni_prefix_type=none, required_entitlement=none, region=ca-west-1,,  
logsync-enabled:1, logsyncconn_id:65535, seq_no:790 
```

2. When a network disruption disconnects FortiOS from FortiAnalyzer and FortiOS continues to generate logs, the logs are cached in the memory queue. 

l View the number of logs in the cache and queue: 

```txt
# diagnose test application fgtlogd 41  
cache maximum: 189516595(180MB) objects: 40 used: 27051(0MB) allocated: 29568(0MB)  
VDOM:root  
Memory queue for: global-faz  
queue:  
    num:9 size:6976(0MB) total size:26068(0MB) max:189516595(180MB) logs:28  
Confirm queue for: global-faz 
```

```yaml
queue: num:29 size:19092(0MB) total size:27051(0MB) max:189516595(180MB) logs:7 
```

```python
# diagnose test application fgtlogd 30  
VDOM:root  
Memory queue for: global-faz  
queue:  
    num:9 size:6976(0MB) total size:26068(0MB) max:189516595(180MB)  
    type:3, cat=1, log_count=1, seq_no=0, data len=359 size:435  
    type:3, cat=1, log_count=1, seq_no=0, data len=307 size:383  
    ....…  
    type:3, cat=0, log_count=4, seq_no=0, data len=1347 size:1423  
    type:3, cat=4, log_count=1, seq_no=0, data len=653 size:729  
    'total log count':28, 'total data len':6292  
Confirm queue for: global-faz  
queue:  
    num:29 size:19092(0MB) total size:26068(0MB) max:189516595(180MB)  
    type:3, cat=1, log_count=1, seq_no=1, data len=290 size:366  
    type:3, cat=1, log_count=1, seq_no=2, data len=233 size:309  
    ....…  
    type:3, cat=0, log_count=1, seq_no=28, data len=524 size:600  
    type:3, cat=1, log_count=1, seq_no=29, data len=307 size:383  
    'total log count':76, 'total data len':16888 
```

There are nine OFTP items cached to the memory queue, and 29 OFTP items to send from FortiOS to FortiAnalyzer that are waiting for confirmation from FortiAnalyzer. 

l Go to Log & Report $>$ Log Settings to view the queue in the GUI: 

Log Settings 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/97670e6a0ebf745b5d5a588b0bddf19a3ff0f341319c96409fb16cc10134a08d.jpg)


3. Re-establish the connection between FortiOS and FortiAnalyzer and confirm that the queue has cleared by checking the seq_no, which indicates the latest confirmation log from FortiAnalyzer: 

```txt
diagnose test application fgtlogd 30   
VDOM:root   
Memory queue for: global-faz queue: num:0 size:0(0MB) total size:0(0MB) max:189516595(180MB) 'total log count':0, 'total data len':0   
Confirm queue for: global-faz queue: num:0 size:0(0MB) total size:0(0MB) max:189516595(180MB) 'total log count':0, 'total data len':0 
```

The queue has been cleared, meaning that FortiOS received confirmation from FortiAnalyzer and cleared the confirm queue. 

```ini
# diagnose test application fgtlogd 1  
vdom-admin=0  
mgmt=root  
fortilog:  
faz: global, enabled  
server=172.16.200.251, realtime=1, ssl=1, state=connected  
server_log_status=Log is allowed.,  
src=, mgmt_name=FGh_Log_root_172.16.200.251, reliable=1, sni_prefix_type=none, required entitlement=none, region=ca-west-1,  
logsync-enabled:1, logsyncconn_id:65535, seq_no:67  
status: ver=6, used_disk=0, total_disk=0, global=0, vfid=0 conn_verified=Y  
SNs: last sn update:38 seconds ago.  
Sn list:  
(FAZ-VMTM21000000,age=38s)  
queue: qlen=0. 
```

OFTP items with a seq_no lower than 67 have been sent to FortiAnalyzer and were confirmed. 

# Configuring multiple FortiAnalyzers (or syslog servers) per VDOM

In a VDOM, multiple FortiAnalyzer and syslog servers can be configured as follows: 

l Up to three override FortiAnalyzer servers 

l Up to four override syslog servers 

If the VDOM faz-override and/or syslog-override setting is enabled or disabled (default) before upgrading, the setting remains the same after upgrading. 

If the override setting is disabled, the GUI displays the global FortiAnalyzer1 or syslog1 setting. If the override setting is enabled, the GUI displays the VDOM override FortiAnalyzer1 or syslog1 setting. 

You can only use CLI to enable the override to support multiple log servers. 

# To enable FortiAnalyzer and syslog server override under VDOM:

```txt
config log setting set faz-override enable set syslog-override enable end 
```

When faz-override and/or syslog-override is enabled, the following CLI commands are available for configuring VDOM override: 

# To configure VDOM override for FortiAnalyzer:

1. Configure the FortiAnalyzer override settings: 

```ruby
config log fortianalyzer/fortianalyzer2/fortianalyzer3 override-setting set status enable set server "123.12.123.123" set reliable enable   
end 
```

2. Configure the override filters: 

```txt
config log fortianalyzer/fortianalyzer2/fortianalyzer3 override-filter  
set severity information  
set forward-traffic enable  
set local-traffic enable  
set multicast-traffic enable  
set sniffer-traffic enable  
set anomaly enable  
set voip enable  
set dlp-archive enable  
set dns enable  
set ssh enable  
set ssl enable  
end 
```

# To configure VDOM override for a syslog server:

1. Configure the syslog override settings: 

```txt
config log syslogd/syslogd2/syslogd3/syslogd4 override-setting set status enable set server "123.12.123.12" set facility local1   
end 
```

2. Configure the override filters: 

```txt
config log syslogd/syslogd2/syslogd3/syslogd4 override-filter  
set severity information  
set forward-traffic enable  
set local-traffic enable 
```

```txt
set multicast-traffic enable  
set sniffer-traffic enable  
set anomaly enable  
set voip enable  
set dns enable  
set ssh enable  
set ssl enable  
end 
```

# Configuring multiple FortiAnalyzers on a FortiGate in multi-VDOM mode

This topic shows a sample configuration of multiple FortiAnalyzers on a FortiGate in multi-VDOM mode. 

In this example: 

l The FortiGate has three VDOMs: 

l Root (management VDOM) 

l VDOM1 

l VDOM2 

l There are four FortiAnalyzers. 

These IP addresses are used as examples in the instructions below. 

l FAZ1: 172.16.200.55 

l FAZ2: 172.18.60.25 

l FAZ3: 192.168.1.253 

l FAZ4: 192.168.1.254 

l Set up FAZ1 and FAZ2 under global. 

l These two collect logs from the root VDOM and VDOM2. 

l FAZ1 and FAZ2 must be accessible from management VDOM root. 

l Set up FAZ3 and FAZ4 under VDOM1. 

l These two collect logs from VDOM1. 

l FAZ3 and FAZ4 must be accessible from VDOM1. 

# To set up FAZ1 as global FortiAnalyzer 1 from the GUI:

Prerequisite: FAZ1 must be reachable from the management root VDOM. 

1. Go to Global > Log & Report $>$ Log Settings. 

2. Enable Send logs to FortiAnalyzer/FortiManager. 

3. Enter the FortiAnalyzer IP. 

In this example: 172.16.200.55. 

4. For Upload option, select Real Time. 

5. Click Apply. 

# To set up FAZ2 as global FortiAnalyzer 2 from the CLI:

Prerequisite: FAZ2 must be reachable from the management root VDOM. 

```txt
config log fortianalyzer2 setting set status enable set server "172.18.60.25" set upload-option realtime end 
```

# To set up FAZ3 and FAZ4 as VDOM1 FortiAnalyzer 1 and FortiAnalyzer 2:

Prerequisite: FAZ3 and FAZ4 must be reachable from VDOM1. 

```txt
config log setting set faz-override enable   
end   
config log fortianalyzer override-setting set status enable set server "192.168.1.253" set upload-option realtime   
end   
config log fortianalyzer2 override-setting set status enable set server "192.168.1.254" set upload-option realtime   
end 
```

# Checking FortiAnalyzer connectivity

# To use the diagnose command to check FortiAnalyzer connectivity:

1. Check the global FortiAnalyzer status: 

```ini
FGTA(global) # diagnose test application fgtlogd 1  
vdom-admin=1  
mgmt=root  
faz: global, enabled  
server=172.16.200.55, realtime=1, ssl=1, state=connected  
server_log_status=Log is allowed.,  
src=, mgmt_name=F Gh_Log_root_172.16.200.55, reliable=0, sni_prefix_type=none, required_entitlement=none, region=ca-west-1,  
logsync-enabled:1, logsyncconn_id:65535, seq_no:0  
status: ver=6, used_disk=0, total_disk=0, global=0, vfid=0 conn_verified=Y  
SNs: last sn update:383 seconds ago.  
Sn list: (FAZ-VMTM2200****,age=383s)  
queue: qlen=0.  
filter: severity=6, sz Exclude_list=0 
```

traffic virus webfilter ips emailfilter anomaly voip dlp app-ctrl waf dns ssh ssl file-filter icap sctp-filter   
subcategory: traffic: forward local multicast sniffer ztna anomaly:all subcategories are enabled. server: global, id $= 0$ ready $= 1$ name $= 172.16.200.55$ addr $= 172.16.200.55:514$ oftp-state $\equiv$ connected   
faz2: global, enabled server $= 172.18.60.25$ , realtime $= 3$ ,ssl $= 1$ ,state $\equiv$ connected server_log_status $\equiv$ Log is allowed., src $=$ , mgmt_name $\equiv$ FGh_Log_root_172.18.60.25,reliable $= 0$ ,sni_prefix_type $\equiv$ none, required entitlement $\equiv$ none, region $\equiv$ ca-west-1, logsync-enabled:1, logsync conn_id:131071, seq_no:0 status: ver $= 6$ , used_disk $= 0$ total_disk $= 0$ global $= 0$ , vfid $= 0$ connverified $\equiv$ Y SNs: last sn update:383 seconds ago.. Sn list: (FAZ-VMTM2201\*\*\*,age $= 383s)$ queue: qlen $= 0$ filter: severity $= 6$ , sz Exclude_list $= 0$ traffic virus webfilter ips emailfilter anomaly voip dlp app-ctrl waf dns ssh ssl file-filter icap sctp-filter   
subcategory: traffic: forward local multicast sniffer ztna anomaly:all subcategories are enabled. server: global, id $= 1$ , ready $= 1$ ,name $= 172.18.60.25$ addr $= 172.18.60.25:514$ oftp-state $\equiv$ connected 

# 2. Check the VDOM1 override FortiAnalyzer status:

```txt
FGTA(global) # diagnose test application fgtlogd 3101  
vdom VDOM1: id=3  
event filter:  
    event  
system vpn user router wireless wanopt endpoint ha security-rating fortiextender connector  
sdwan cqis-auth-fail switch-controller rest-api webproxy  
faz: vdom, enabled, override  
    server=192.168.1.253, realtime=3, ssl=1, state=connected  
    server_log_status=Log is allowed.,  
    src=, mgmt_name=FGh_Log_VDOM1_192.168.1.253, reliable=0, sni_prefix_type=none,  
    required_entitlement=none, region=ca-west-1,  
    logsync-enabled:1, logsync_connect_id:3, seq_no:0  
    status: ver=6, used_disk=0, total_disk=0, global=0, vfid=0 conn_verified=Y  
    SNs: last sn update:16 seconds ago.  
    Sn list:  
        (FAZ-VMTM2200****,age=16s)  
    queue: qlen=0.  
filter: severity=6, sz Exclude_list=0  
    traffic virus webfilter ips emailfilter anomaly voip dlp app-ctrl waf dns ssh ssl  
file-filter icap sctp-filter  
subcategory:  
    traffic: forward local multicast sniffer ztna  
anomaly: all subcategories are enabled. 
```

server: vdom, id=0, ready=1, name=192.168.1.253 addr=192.168.1.253:514 oftp-state=connected   
faz2: vdom, enabled, override server=192.168.1.254, realtime $= 3$ , ssl $= 1$ , state $\equiv$ connected server_log_status $\equiv$ Log is allowed., src $=$ , mgmt_name $\equiv$ FGh_Log_VDOM1_192.168.1.254, reliable $= 0$ , sni_prefix_type $\equiv$ none, required entitlement $\equiv$ none, region $\equiv$ ca-west-1, logsync-enabled:1, logsync conn_id:65539, seq_no:0 status: ver $= 6$ , used_disk $= 0$ total_disk $= 0$ global $= 0$ , vfid $= 0$ connverified $\equiv$ Y SNs: last sn update:16 seconds ago.. Sn list: (FAZ-VMTM2201****,age $= 16s$ queue: qlen $= 0$ filter: severity $= 6$ , sz Exclude_list $= 0$ traffic virus webfilter ips emailfilter anomaly voip dlp app-ctrl waf dns ssh ssl file-filter icap sctp-filter   
subcategory: traffic: forward local multicast sniffer ztna anomaly:all subcategories are enabled. server: vdom, id $= 1$ , ready $= 1$ , name $= 192.168.1.254$ addr $= 192.168.1.254:514$ oftp-state $\equiv$ connected   
faz3: vdom, disabled, override 

# Switching to an alternate FortiAnalyzer if the main FortiAnalyzer is unavailable

FortiOS supports switching to an alternate FortiAnalyzer if the main FortiAnalyzer is unavailable. Once the connectivity is restored, it will automatically fall back to the primary FortiAnalyzer. 

The FortiAnalyzer units are required to operate in geo-redundant HA mode. See Geo-redundant HA for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/e18fece9719776b9a7c2630c71e80eb60780aba2682a1368820c48e327753fff.jpg)


This feature can be used in multi-VDOM mode when FortiAnalyzer override settings are configured. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/2e37f6c8fbe426de9e4a51722d5ba1e37b72d0a18f3e88e49480ab3fa365ec6f.jpg)


# To configure switching to an alternate FortiAnalyzer when the main FortiAnalyzer is unavailable:

1. Ensure the FortiAnalyzer units are operating in geo-redundant HA mode. See Geo-redundant HA for more information. 

2. Configure primary and alternate FortiAnalyzer servers: 

```txt
config log fortianalyzer setting set status enable set server "172.16.200.250" set alt-server "172.16.200.251" set fallback-to-primary enable set serial "FAZ-VMTM22000000" "FAZ-VMTM23000003" end 
```

3. Verify the primary and alternate FortiAnalyzer server IPs: 

```ini
# diagnose test application fgtlogd 1  
vdom-admin=1  
mgmt=vdom1  
fortilog:  
faz: global, enabled  
server=172.16.200.250, alt-server=172.16.200.251, active-server=172.16.200.250,  
realtime=3, ssl=1, state=connected  
server_log_status=Log is allowed.,  
src=, mgmt_name=FGh_Log_vdom1_172.16.200.250, reliable=0, sni_prefix_type=none,  
required_entitlement=none, region=ca-west-1,  
logsync-enabled:1, logsyncconn_id:65535, seq_no:0  
disconnect_jiffies:0  
status: ver=6, used_disk=0, total_disk=0, global=0, vfid=0 conn_verified=Y  
SNs: last sn update:11 seconds ago.  
Sn list:  
(FAZ-VMTM22000000,age=11s) (FAZ-VMTM23000003,age=12s)  
queue: qlen=0.  
filter: severity=6, sz Exclude_list=0  
traffic virus webfilter ips emailfilter anomaly voip dlp app-ctrl waf dns ssh ssl  
file-filter icap sctp-filter virtual-patch  
subcategory:  
traffic: forward local multicast sniffer ztna  
virus: all subcategories are enabled.  
webfilter: all subcategories are enabled.  
ips: all subcategories are enabled.  
emailfilter: all subcategories are enabled.  
anomaly: all subcategories are enabled.  
voip: all subcategories are enabled.  
dlp: all subcategories are enabled.  
app-ctrl: all subcategories are enabled.  
waf: all subcategories are enabled.  
dns: all subcategories are enabled.  
ssh: all subcategories are enabled.  
ssl: all subcategories are enabled.  
file-filter: all subcategories are enabled. 
```

```txt
icap:all subcategories are enabled.  
sctp-filter:all subcategories are enabled.  
virtual-patch:all subcategories are enabled.  
server: global, id=0, ready=1, name=172.16.200.250 addr=172.16.200.250:514 oftp-state=connected  
primary oftp status null  
probe oftp status:null, 442 
```

The 172.16.200.250 server is currently active and acting as the primary FortiAnalyzer. 

4. Make the primary FortiAnalyzer server go down. The FortiGate will automatically connect to the alternate FortiAnalyzer server. 

5. Verify the FortiAnalyzer server status information: 

```ini
# diagnose test application fgtlogd 1  
vdom-admin=1  
mgmt=vdom1  
fortilog:  
faz: global, enabled  
server=172.16.200.250, alt-server=172.16.200.251, active-server=172.16.200.251,  
realtime=3, ssl=1, state=connected  
server_log_status=Log is allowed.,  
src=, mgmt_name=F Gh_Log_vdom1_172.16.200.250, reliable=0, sni_prefix_type=none,  
required_entitlement=none, region=ca-west-1,  
logsync-enabled:1, logsyncconn_id:65535, seq_no:0  
disconnect_jiffies:0  
status: ver=6, used_disk=0, total_disk=0, global=0, vfid=0 conn_verified=Y  
SNs: last sn update:30 seconds ago.  
Sn list:  
(FAZ-VMTM22000000,age=30s) (FAZ-VMTM23000003,age=31s)  
queue: qlen=0.  
filter: severity=6, sz Exclude_list=0  
traffic virus webfilter ips emailfilter anomaly voip dlp app-ctrl waf dns ssh ssl  
file-filter icap sctp-filter virtual-patch  
subcategory:  
traffic: forward local multicast sniffer ztna  
virus: all subcategories are enabled.  
webfilter: all subcategories are enabled.  
ips: all subcategories are enabled.  
emailfilter: all subcategories are enabled.  
anomaly: all subcategories are enabled.  
voip: all subcategories are enabled.  
dlp: all subcategories are enabled.  
app-ctrl: all subcategories are enabled.  
waf: all subcategories are enabled.  
dns: all subcategories are enabled.  
ssh: all subcategories are enabled.  
ssl: all subcategories are enabled.  
file-filter: all subcategories are enabled.  
icap: all subcategories are enabled. 
```

scp-filter:all subcategories are enabled.   
virtual-patch:all subcategories are enabled.   
server: global, id=0, ready $= 1$ ,name $\equiv$ 172.16.200.250 addr $= 172$ .16.200.250:514 oftp-state $\equiv$ connected   
probe oftp status:null,38 

The 172.16.200.251 server is currently active and acting as the primary FortiAnalyzer. 

6. Restore the connection to the 172.16.200.250 server. The FortiGate will automatically reconnect to this FortiAnalyzer server. 

7. Verify the FortiAnalyzer server status information: 

```ini
# diagnose test application fgtlogd 1  
vdom-admin=1  
mgmt=vdom1  
fortilog:  
faz: global, enabled  
server=172.16.200.250, alt-server=172.16.200.251, active-server=172.16.200.250,  
realtime=3, ssl=1, state=connected  
server_log_status=Log is allowed.,  
src=, mgmt_name=FGh_Log_vdom1_172.16.200.250, reliable=0, sni_prefix_type=none,  
required_entitlement=none, region=ca-west-1,  
logsync-enabled:1, logsyncconn_id:65535, seq_no:0  
disconnect_jiffies:0  
status: ver=6, used_disk=0, total_disk=0, global=0, vfid=0 conn_verified=Y  
SNs: last sn update:11 seconds ago.  
Sn list:  
(FAZ-VMTM22000000,age=58s) (FAZ-VMTM23000003,age=59s)  
queue: qlen=0.  
filter: severity=6, sz Exclude_list=0  
traffic virus webfilter ips emailfilter anomaly voip dlp app-ctrl waf dns ssh ssl  
file-filter icap sctp-filter virtual-patch  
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
virtual-patch:all subcategories are enabled. 
```

```txt
server: global, id=0, ready=1, name=172.16.200.250 addr=172.16.200.250:514  
oftp-state=connected  
primary oftp status null  
probe oftp status null, 530 
```

The 172.16.200.250 server is currently active and acting as the primary FortiAnalyzer again. 

To manually switch from the primary to alternate FortiAnalyzer (and vice-versa): 

```txt
execute log {fortianalyzer | fortianalyzer2 | fortianalyzer3} manual-failover 
```

If the primary server is still up, the behavior resulting from running this command is based on the fallbackto-primary setting configured in the global FortiAnalyzer log settings. 

l If fallback-to-primary is enabled (default), running execute log fortianalyzer manual-failover will switch to the alternate FortiAnalyzer, but it will switch back to the primary since it is not actually down. 

l If fallback-to-primary is disabled, running execute log fortianalyzer manual-failover will switch to the alternate FortiAnalyzer, and it will not switch back to the primary. 

# Advanced and specialized logging

The following topics provide information on advanced and specialized logging: 

l Logs for the execution of CLI commands on page 4453 

l Log buffer on FortiGates with an SSD disk on page 4454 

l Source and destination UUID logging on page 4456 

l Configuring and debugging the free-style filter on page 4458 

l Logging the signal-to-noise ratio and signal strength per client on page 4460 

l RSSO information for authenticated destination users in logs on page 4463 

l Destination user information in UTM logs on page 4466 

l Message ID in UTM logs on page 4470 

l Log fields for long-live sessions on page 4471 

l Generate unique user name for anonymized logs on page 4473 

l Configuring syslog overrides for VDOMs on page 4476 

l Logging MAC address flapping events on page 4479 

l Incorporating endpoint device data in the web filter UTM logs on page 4480 

l Logging detection of duplicate IPv4 addresses on page 4481 

l Including zone information fields in logs on page 4486 

l Local in and local out logging on page 4489 

# Logs for the execution of CLI commands

The cli-audit-log option records the execution of CLI commands in system event logs (log ID 44548). In addition to execute and config commands, show, get, and diagnose commands are recorded in the system event logs. 

The cli-audit-log data can be recorded on memory or disk, and can be uploaded to FortiAnalyzer, FortiGate Cloud, or a syslog server. 

# To enable the CLI audit log option:

```txt
config system global set cli-audit-log enable end 
```

# To view system event logs in the GUI:

1. Run the command in the CLI (# show log fortianalyzer setting). 

2. Go to Log & Report $>$ System Events. 

3. Select General System Events. 

4. Select the log entry and click Details. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/75f7d82008efd58f7553a593552c2cc5a2170e59d563518480cfefb906656b3f.jpg)


# To display the logs:

```txt
execute log filter device disk 
```

```txt
execute log filter category event 
```

```txt
execute log filter field subtype system 
```

```txt
execute log filter field logid 0100044548 
```

```txt
execute log display 
```

# Sample log:

```txt
1: date=2020-11-16 time=10:43:00 eventtime=1605552179970875703 tz=-0800" logid="0100044548"
type="event" subtype="system" level="information" vd="root" logdesc="Action performed"
user="admin" ui="jsconsole(2.0.225.112)" action="Show" msg="show log fortianalyzer setting" 
```

```txt
2: date=2020-11-16 time=10:42:43 eventtime=1605552163502003054 tz=-0800" logid="0100044548"
type="event" subtype="system" level="information" vd="root" logdesc="Action performed"
user="admin" ui="jsconsole(2.0.225.112)" action="Get" msg="get sys status" 
```

```html
3: date=2020-11-16 time=09:47:04 eventtime=1605548824762387718 tz=-0800" logid="0100044548" type="event" subtype="system" level="information" vd="root" logdesc="Action performed" user="admin" ui="jsconsole(2.0.228.202)" action="Diagnose" msg="diagnose log test" 
```

# Log buffer on FortiGates with an SSD disk

FortiGates with an SSD disk have a configurable log buffer. When the connection to FortiAnalyzer is unreachable, the FortiGate is able to buffer logs on disk if the memory log buffer is full. The logs queued on the disk buffer can be sent successfully once the connection to FortiAnalyzer is restored. 

The queued logs are buffered to the memory first and then disk. If the total buffer is full, new logs will overwrite the old logs. 

# To configure the log buffer:

1. Allocate disk space (MB) to temporarily store logs to FortiAnalyzer: 

```txt
config system global set faz-disk-buffer-size 200 end 
```

2. Check the fgtlogd statistics. The 200 MB disk buffer has been set, and there are currently no logs buffered in memory or on disk when FortiAnalyzer is reachable: 

```txt
# diagnose test application fgtlogd 41  
cache maximum: 19569745(18MB) objects: 0 used: 0(0MB) allocated: 0(0MB)  
VDOM:root  
Memory queue for: global-faz  
queue:  
    num:0 size:0(0MB) total size:0(0MB) max:15375441(14MB) logs:0  
    queue disk total size:0MB, max size:200MB  
    total items:0  
        devid:-1-13-0-0  
        buffer path:/var/log/log/qbuf/13.0/0  
        saved size:0MB, lost files: 0 
```

```txt
save roll:0 restore roll:0 Confirm queue for: global-faz queue: num:0 size:0(0MB) total size:0(0MB) max:15375441(14MB) logs:0 
```

3. Disable the connection between the FortiGate and FortiAnalyzer. For example, delete the FortiGate from the FortiAnalyzer authorized device list. 

Assuming a massive number of logs (~ 300000) are recorded during this downtime, the logs will be queued in the memory buffer first. If the memory buffer is full, then the remaining logs will be queued on the disk buffer. 

4. Recheck the fgtlogd statistics. Currently, there are logs buffered in both memory and disk: 

```txt
# diagnose test application fgtlogd 41  
cache maximum: 19569745(18MB) objects: 14391 used: 10450754(9MB) allocated: 12089088(11MB)  
VDOM:root  
Memory queue for: global-faz  
queue:  
    num:14245 size:9306505(8MB) total size:10450754(9MB) max:15375441(14MB)  
logs:14245  
queue disk total size:199MB, max size:200MB  
total items:321085  
    devid:-1-13-0-0  
    buffer path:/var/log/log/qbuf/13.0/0  
    saved size:199MB, lost files: 10  
    save roll:60 restore roll:10  
Confirm queue for: global-faz  
queue:  
    num:0 size:0(0MB) total size:10450754(9MB) max:15375441(14MB) logs:0 
```

The overall fgtlogd statistics shows the total cached logs is the sum of the logs buffered in memory and on disk: 

```txt
# diagnose test application fgtlogd 4
Queues in all miglogds: cur:1 total-so-far:727973
global log dev statistics:
faz=399411, faz_cloud=0, fds_log=399411
faz 0: sent=0, failed=0, cached=335480, dropped=0
Num of REST URLs: 0 
```

5. Enable the connection between FortiAnalyzer and the FortiGate. 

6. After a while, check the fgtlogd statistics to confirm that all buffered logs are being sent to FortiAnalyzer successfully: 

```python
# diagnose test application fgtlogd 4
Queues in all miglogds: cur:1 total-so-far:727973
global log dev statistics:
faz=399411, faz_cloud=0, fds_log=399411
faz 0: sent=335487, failed=0, cached=0, dropped=0
Num of REST URLs: 0 
```

```txt
# diagnose test application fgtlogd 41  
cache maximum: 19569745(18MB) objects: 0 used: 0(0MB) allocated: 0(0MB)  
VDOM:root  
Memory queue for: global-faz  
queue:  
    num:0 size:0(0MB) total size:0(0MB) max:15375441(14MB) logs:0  
    queue disk total size:0MB, max size:200MB  
    total items:0  
        devid:-1-13-0-0  
        buffer path:/var/log/log/qbuf/13.0/0  
        saved size:0MB, lost files: 10  
        save roll:60 restore roll:60  
Confirm queue for: global-faz  
queue:  
    num:0 size:0(0MB) total size:0(0MB) max:15375441(14MB) logs:0 
```

# Source and destination UUID logging

The traffic log setting includes three UUID fields: Source UUID (srcuuid), Destination UUID (dstuuid), and Policy UUID (poluuid). It also includes two internet-service name fields: Source Internet Service (srcinetsvc) and Destination Internet Service (dstinetsvc). 

# Log UUIDs

All policy types have a UUID field that is auto-generated by FortiOS when the policy is created, and can be viewed in the CLI using the show command. For example: 

```txt
show firewallpolicy1   
configfirewall policy edit1 setname"client_yt_v4" setuuidf4fe48a4-938c-51ee-8856-3e84e3b24af4 ... next   
end 
```

UUIDs can be matched for each source and destination that match a policy that is added to the traffic log. This allows the address objects to be referenced in log analysis and reporting. 

As this may consume a significant amount of storage space, this feature is optional. By default, address UUID insertion is disabled. 

# To enable address UUID insertion in traffic logs in the GUI:

1. Go to Log & Report $>$ Log Settings. 

2. Under UUIDs in Traffic Log, enable Address. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/de5ec0f62fd4c87dfb8e23aa70a2f4c8eacbcb12204ef312adc18f156e95d3c9.jpg)


# 3. Click Apply.

# To enable address UUID insertion in traffic logs in the CLI:

```txt
config system global set log-uuid-address enable end 
```

# Sample log

```txt
date=2019-01-25 time=11:32:55 logid="0000000013" type="traffic" subtype="forward" level="notice" vd="vdom1" eventtime=1528223575srcip=192.168.1.183 srcname="PC24" srcport=33709 srcintf="lan" srcintfrole="lan" dstip=192.168.70.184 dstport=80 dstintf="wan1" dstintfrole="wan" srcuuid="27dd503e 883c 51e7-ade1-7e015d46494f" dstuuid="27dd503e-883c-51e7-ade1-7e015d46494f" poluuid="9e0fe24c-1808-51e8-1257-68ce4245572c" sessionid=5181 proto=6 action="client-rst" policyid=4 policytype="policy" service="HTTP" trandisp="snat" transip=192.168.70.228 transport=33709 appid=38783 app="Wget" appcat="General. Interest" apprisk="low"clistip="default" duration=5 sentbyte=450 rcvbyte=2305 sentpkt=6 wanin=368 wanout=130 lanin=130 lanout=130 utmaction="block" countav=2 countapp=1 crscore=50 c fraction=2 devtype="Linux PC" devcategory="None" osname="Linux" mastersrcmac="00:0c:29:36:5c:c3" srcmac="00:0c:29:36:5c:c3" srcserver=0 utmref=65523-1018 
```

# Internet service name fields

Traffic logs for internet-service include two fields: Source Internet Service and Destination Internet Service. 

# To view the internet service fields using the GUI:

1. Go to Log & Report $>$ Forward Traffic. 

2. Double-click on an entry to view the Log Details. The Source Internet Service and Destination Internet Service fields are visible in the Log Details pane. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/9cfc9de147ddc97c47f73cf26b3b27cff95e51d2f82dadc514971e6cf9619ed8.jpg)


# Sample log

```ini
date=2019-01-25 time=14:17:04 logid="0000000013" type="traffic" subtype="forward" level="notice" vd="vdom1" eventtime=1548454622  
srcip=10.1.100.11 srcport=51112 srcintf="port3" srcintfrole="undefined" dstip=172.217.14.228  
dstport=80 dstintf="port1" dstintfrole="undefined" poluuid="af519380-2094-51e9-391c-b78e8edbddfc"  
srcinetsvc="isdb-875099" dstinetsvc="Google.Gmail" sessionid=6930 proto=6 action="close"  
policyid=2 policytype="policy" service="HTTP" dstcountry="United States" srccountry="Reserved"  
trandisp="snat" transip=172.16.200.2 transport=51112 duration=11 sentbyte=398 rcvbyte=756  
sentpkt=6 rcvpkt=4 appcat="unscanned" devtype="Router/NAT Device" devcategory="Fortinet Device"  
mastersrcmac="90:6c:ac:41:7a:24" srcmac="90:6c:ac:41:7a:24" srcserver=0 dstdevtype="Unknown"  
dstdevcategory="Fortinet Device" masterdstmac="08:5b:0e:1f:ed:ed" dstmac="08:5b:0e:1f:ed:ed"  
dstserver=0 
```

# Configuring and debugging the free-style filter

Free-style filters allow users to define a filter for logs that are captured to each individual logging device type. Filters can include log categories and specific log fields. The filters can be created as an inclusive list or exclusive list. 

Free-style filters can also be used to filter logs that have been captured on logging devices already to narrow down the list of logs to view. 

```txt
config log syslogd filter
config free-style
edit <id>
set category <option>
set filter <string> 
```

```txt
set filter-type {include | exclude}  
next  
end  
end 
```

Use the following commands to view the results when multiple fields are used: 

```cmake
# execute log filter free-style "logid <id> <id>"  
# execute log filter free-style "srcip <IP_address> <IP_address>"  
# execute log filter free-style "(logid <id>) or (srcip <IP_address> <IP_address>")  
# execute log filter free-style "(srcip <IP_address>) and (dstip <IP_address>") 
```

In this example, the free-style filter is set to filter log IDs 0102043039 and 0102043040. The source IPs, 192.168.2.5 and 192.168.2.205, are also checked. 

# To configure the syslogd free-style filter with multiple values:

```txt
config log syslogd filter
config free-style
edit 1
set category event
set filter "logid 0102043039 0102043040"
next
end
end 
```

# To view the syslogd free-style filter results:

```yaml
# execute log filter free-style "logid 0102043039 0102043040"
# execute log filter dump
category: event
device: disk
start-line: 1
view-lines: 10
max-checklines: 0
HA member:
log search mode: on-demand
pre-fetch-pages: 2 
```

```txt
Filter: logid 0102043039 0102043040
Oftp search string: (and (or logid=="0102043039" not-exact logid=="0102043040" not-exact)) 
```

```txt
# execute log filter free-style "(logid 0102043039) or (srcip 192.168.2.5 192.168.2.205)"  
# execute log filter dump  
category: event  
device: disk  
start-line: 1  
view-lines: 10  
max-checklines: 0  
HA member:  
log search mode: on-demand  
pre FETCH-pages: 2  
Filter: (logid 0102043039) or (srcip 192.168.2.5 192.168.2.205)  
Oftp search string: (or (or (srcip==192.168.2.5) (or srcip==192.168.2.205)) (or  
    logid=="0102043039" not-exact)) 
```

# Logging the signal-to-noise ratio and signal strength per client

The signal-to-noise ratio (snr) and signal strength (signal) are logged per client in the WiFi event and traffic logs. 

When a WiFi client connects to a tunnel or local-bridge mode SSID on an FortiAP that is managed by a FortiGate, signal-to-noise ratio and signal strength details are included in WiFi event logs for local-bridge traffic statistics and authentication, and in forward traffic logs for tunnel traffic. This allows you to store and view clients' historical signal strength and signal-to-noise ratio information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/f997aa147feab05691ed4a027c1c0bc20c4575686ae5d260b6e8721b8f1a842c.jpg)


# To verify when a client is connecting to an SSID:

1. Go to Log & Report $>$ System Events and select WiFi Events. 

The Signal and Signal/Noise columns show the signal strength and signal-to-noise ratio for each applicable client. 

<table><tr><td>Date/Time</td><td>Level</td><td>Action</td><td>Message</td><td>SSID</td><td>Channel</td><td>Signal</td><td>Signal/Noise</td></tr><tr><td>2020/05/29 10:00:16</td><td>fake-ap-on-air</td><td>Fake AP On-air starr-ssid.fap.02 90:6cac:8a:69:41 chan 44 live ...</td><td>starr-ssid.fap.02</td><td>44</td><td>-34</td><td></td><td></td></tr><tr><td>2020/05/29 10:00:15</td><td>DHCP-ACK</td><td>DHCP ACK for IP 11.10.80.2 from server 11.10.80.1 for client 4...</td><td>FOS_QA_ Starr_140E_Guest-11</td><td></td><td></td><td></td><td></td></tr><tr><td>2020/05/29 10:00:15</td><td>DHCP-REQUEST</td><td>DHCP REQUEST for IP 11.10.80.2 offered by server 11.10.80.1 ...</td><td>FOS_QA_ Starr_140E_Guest-11</td><td></td><td></td><td></td><td></td></tr><tr><td>2020/05/29 10:00:15</td><td>DHCP-OFFER</td><td>DHCP OFFER of IP 11.10.80.2 from server 11.10.80.1 for client ...</td><td>FOS_QA_ Starr_140E_Guest-11</td><td></td><td></td><td></td><td></td></tr><tr><td>2020/05/29 10:00:14</td><td>client-ip-detected</td><td>Client 48:ee:0c:23:43:d1 had an IP address detected (by DHCP ...</td><td>FOS_QA_ Starr_140E_Guest-11</td><td>6</td><td>-45</td><td>50</td><td></td></tr><tr><td>2020/05/29 10:00:14</td><td>DHCP-DISCOVER</td><td>DHCP DISCOVER from client 48:ee:0c:23:43:d1</td><td>FOS_QA_ Starr_140E_Guest-11</td><td></td><td></td><td></td><td></td></tr><tr><td>2020/05/29 10:00:04</td><td>client-authentication</td><td>Client 48:ee:0c:23:43:d1 authenticated.</td><td>FOS_QA_ Starr_140E_Guest-11</td><td>6</td><td>-45</td><td>50</td><td></td></tr><tr><td>2020/05/29 10:00:04</td><td>WPA-4/4-keymsg</td><td>AP received 4/4 message of 4-way handshake from client 48:ee:0c:23...</td><td>FOS_QA_ Starr_140E_Guest-11</td><td>6</td><td></td><td></td><td></td></tr><tr><td>2020/05/29 10:00:04</td><td>WPA-3/4-keymsg</td><td>AP sent 3/4 message of 4-way handshake to client 48:ee:0c:23...</td><td>FOS_QA_ Starr_140E_Guest-11</td><td>6</td><td></td><td></td><td></td></tr><tr><td>2020/05/29 10:00:04</td><td>WPA-2/4-keymsg</td><td>AP received 2/4 message of 4-way handshake from client 48:ee:0c:23...</td><td>FOS_QA_ Starr_140E_Guest-11</td><td>6</td><td></td><td></td><td></td></tr><tr><td>2020/05/29 10:00:04</td><td>WPA-1/4-keymsg</td><td>AP sent 1/4 message of 4-way handshake to client 48:ee:0c:23...</td><td>FOS_QA_ Starr_140E_Guest-11</td><td>6</td><td></td><td></td><td></td></tr><tr><td>2020/05/29 10:00:04</td><td>assoc-resp</td><td>AP sent association response frame to client 48:ee:0c:23:43:d1</td><td>FOS_QA_ Starr_140E_Guest-11</td><td>6</td><td></td><td></td><td></td></tr><tr><td>2020/05/29 10:00:04</td><td>assoc-resq</td><td>AP received association request frame from client 48:ee:0c:23:43...</td><td>FOS_QA_ Starr_140E_Guest-11</td><td>6</td><td></td><td></td><td></td></tr><tr><td>2020/05/29 10:00:04</td><td>auth-resp</td><td>AP sent authentication response frame to client 48:ee:0c:23:43...</td><td>FOS_QA_ Starr_140E_Guest-11</td><td>6</td><td></td><td></td><td></td></tr><tr><td>2020/05/29 10:00:04</td><td>auth-resq</td><td>AP received authentication request frame from client 48:ee:0c:23...</td><td>FOS_QA_ Starr_140E_Guest-11</td><td>6</td><td></td><td></td><td></td></tr><tr><td>2020/05/29 09:59:30</td><td>oper-txpower</td><td>AP FP231ETF20000455 radio 1 opertxpower is changed to 26 ...</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>2020/05/29 09:59:28</td><td>oper-txpower</td><td>AP FP231ETF20000455 radio 1 opertxpower is changed to 4 d...</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>2020/05/29 09:59:24</td><td>config-txpower</td><td>AP FP231ETF20000455 radio 1 cfg txpower is changed to 27 d...</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>2020/05/29 09:58:46</td><td>fake-ap-on-air</td><td>Fake AP On-air starr-ssid.fap.02 90:6cac:8a:69:41 chan 44 live ...</td><td>starr-ssid.fap.02</td><td>44</td><td>-34</td><td></td><td></td></tr><tr><td>2020/05/29 09:57:16</td><td>fake-ap-on-air</td><td>Fake AP On-air starr-ssid.fap.02 90:6cac:8a:69:41 chan 44 live ...</td><td>starr-ssid.fap.02</td><td>44</td><td>-34</td><td></td><td></td></tr><tr><td>2020/05/29 09:55:46</td><td>fake-ap-on-air</td><td>Fake AP On-air starr-ssid.fap.02 90:6cac:8a:69:41 chan 44 live ...</td><td>starr-ssid.fap.02</td><td>44</td><td>-34</td><td>0% 108</td><td></td></tr></table>

# 2. WiFi event log messages include the signal and snr values:

```html
date=2020-05-27 time=11:26:28 logid="0104043579" type="event" subtype="wireless" level="notice" vd="vdom1" eventtime=1590603988877156921 tz=-0700" logdesc="Wireless client IP assigned" sn="FP231ETF20000455" ap="FP231ETF20000455" vap="stability3" ssid="FOS_QA_Starr_140E_Guest-11" radioid=1 user="N/A" group="N/A" stomac="1c:87:2c:b6:a8:49" srcip=11.10.80.2 channel=6 radioband="802.11n,g-only" signal=-45 snr=50 security="WPA2 Personal" encryption="AES" action="client-ip-detected" reason="Reserved 0" mpsk="N/A" msg="Client 1c:87:2c:b6:a8:49 had an IP address detected (by DHCP packets)." 
```

```html
date=2020-05-27 time=11:26:11 logid="0104043573" type="event" subtype="wireless" level="notice" vd="vdom1" eventtime=1590603970962702892 tz=-0700" logdesc="Wireless client authenticated" sn="FP231ETF20000455" ap="FP231ETF20000455" vap="stability3" ssid="FOS_QA_ Starr_140E_Guest-11" radioid=1 user="N/A" group="N/A" stamac="1c:87:2c:b6:a8:49" srcip=0.0.0.0 channel=6 radioband="802.11n,g-only" signal=-45 snr=50 security="WPA2 Personal" encryption="AES" action="client-authentication" reason="Reserved 0" mpsk="N/A" msg="Client 1c:87:2c:b6:a8:49 authenticated." 
```

# To verify tunnel traffic when a client is connecting to a tunnel mode SSID:

# 1. Go to Log & Report $>$ Forward Traffic.

The Signal and Signal/Noise columns show the signal strength and signal-to-noise ratio for each applicable client. 

<table><tr><td>Date/Time</td><td>%</td><td>Source</td><td>Device</td><td>Destination</td><td>Application Name</td><td>Result</td><td>Policy ID</td><td>Signal</td><td>Signal/Nois</td></tr><tr><td>2020/05/29 10:19:04</td><td>11.10.80.3</td><td>00:0e5dfb1:63</td><td>108.175.12.139 (img2.westca.com)</td><td></td><td>HTTPS BrowSER</td><td>✔ 938 B/389 B</td><td>wmm(13)</td><td>-32</td><td>62</td></tr><tr><td>2020/05/29 10:19:04</td><td>11.10.80.3</td><td>00:0e5dfb1:63</td><td>108.175.12.139 (img2.westca.com)</td><td></td><td>HTTPS BrowSER</td><td>✔ 938 B/389 B</td><td>wmm(13)</td><td>-32</td><td>63</td></tr><tr><td>2020/05/29 10:19:02</td><td>11.10.80.6</td><td>Δ WIF23</td><td>142.232.230.11 (www.bctc.ca)</td><td></td><td>SSL TLSv1.2</td><td>✔ 3.67 kB / 97.47 kB</td><td>wmm(13)</td><td>-30</td><td>64</td></tr><tr><td>2020/05/29 10:18:58</td><td>11.10.80.3</td><td>00:0e5dfb1:63</td><td>108.175.12.139 (img2.westca.com)</td><td></td><td>HTTPS BrowSER</td><td>✔ 938 B/389 B</td><td>wmm(13)</td><td>-32</td><td>62</td></tr><tr><td>2020/05/29 10:18:51</td><td>11.10.80.3</td><td>00:0e5dfb1:63</td><td>149.7.32.209 (widgetdata-backup.tradingview.com)</td><td></td><td>SSL TLSv1.2</td><td>✔ 255.25 kB / 903.92 kB</td><td>wmm(13)</td><td>-32</td><td>62</td></tr><tr><td>2020/05/29 10:18:46</td><td>11.10.80.3</td><td>00:0e5dfb1:63</td><td>108.175.12.139 (img2.westca.com)</td><td></td><td>HTTPS BrowSER</td><td>✔ 938 B/389 B</td><td>wmm(13)</td><td>-34</td><td>60</td></tr><tr><td>2020/05/29 10:18:46</td><td>11.10.80.6</td><td>Δ WIF23</td><td>172.18.56.163</td><td></td><td>HTTP BrowSER</td><td>✔ 397 B/669 B</td><td>wmm(13)</td><td>-30</td><td>64</td></tr><tr><td>2020/05/29 10:18:35</td><td>11.10.80.3</td><td>00:0e5dfb1:63</td><td>172.16.100.100</td><td></td><td>DNS</td><td>✔ 59 B/292 B</td><td>wmm(13)</td><td>-34</td><td>60</td></tr><tr><td>2020/05/29 10:18:35</td><td>11.10.80.3</td><td>00:0e5dfb1:63</td><td>172.16.100.100</td><td></td><td>DNS</td><td>✔ 63 B/240 B</td><td>wmm(13)</td><td>-34</td><td>60</td></tr><tr><td>2020/05/29 10:18:35</td><td>11.10.80.3</td><td>00:0e5dfb1:63</td><td>172.16.100.100</td><td></td><td>DNS</td><td>✔ 59 B/166 B</td><td>wmm(13)</td><td>-34</td><td>60</td></tr><tr><td>2020/05/29 10:18:35</td><td>11.10.80.3</td><td>00:0e5dfb1:63</td><td>172.16.100.100</td><td></td><td>DNS</td><td>✔ 59 B/292 B</td><td>wmm(13)</td><td>-34</td><td>60</td></tr><tr><td>2020/05 /29 10:18:35</td><td>11.10.80.3</td><td>00:0e5dfb1:63</td><td>172.16.100.100</td><td></td><td>DNS</td><td>✔ 59 B/292 B</td><td>wmm(13)</td><td>-34</td><td>60</td></tr><tr><td>2020/05/29 10:18:30</td><td>11.10.80.3</td><td>00:0e5dfb1:63</td><td>65.39.243.196 (www.everforex.ca)</td><td></td><td>HTTPS BrowSER</td><td>✔ 596.72 kB / 2.97 MB</td><td>wmm(13)</td><td>-34</td><td>60</td></tr><tr><td>2020/05/29 10:18:34</td><td>11.10.80.3</td><td>00:0e5dfb1:63</td><td>108.175.12.139 (img2.westca.com)</td><td></td><td>HTTPS BrowSER</td><td>✔ 936 B/429 B</td><td>wmm(13)</td><td>-34</td><td>60</td></tr><tr><td>2020/05/29 10:18:32</td><td>11.10.80.3</td><td>00:0e5dfb1:63</td><td>172.16.100.100</td><td></td><td>DNS</td><td>✔ 79 B/243 B</td><td>wmm(13)</td><td>-34</td><td>60</td></tr><tr><td>2020/05/29 10:18:32</td><td>11.10.80.3</td><td>00:0e5dfb1:63</td><td>172.16.100.100</td><td></td><td>DNS</td><td>✔ 79 B/243 B</td><td>wmm(13)</td><td>-24</td><td>60</td></tr><tr><td>2020/05/29 10:18:32</td><td>11.10.80.3</td><td>00:0e5dfb1:63</td><td>172.16.100.100</td><td></td><td>DNS</td><td>✔ 59 B/267 B</td><td>wmm(13)</td><td>-34</td><td>60</td></tr><tr><td>2020/05/29 10:18:32</td><td>11.10.80.3</td><td>00:0e5dfb1:63</td><td>172.16.100.100</td><td></td><td>DNS</td><td>✔ 59 B/157 B</td><td>wmm(13)</td><td>-34</td><td>60</td></tr><tr><td>2020/05/29 10:18:31</td><td>11.10.80.3</td><td>00:0e5dfb1:63</td><td>172.16.100.100</td><td></td><td>DNS</td><td>✔ 59 B/267 B</td><td>wmm(13)</td><td>-34</td><td>60</td></tr><tr><td>2020/05/29 10:18:31</td><td>11.10.80.3</td><td>00:0e5dfb1:63</td><td>172.16.100.100</td><td></td><td>DNS</td><td>✔ 59 B/267 B</td><td>wmm(13)</td><td>34</td><td>60</td></tr></table>

2. Forward traffic log messages include the signal and snr values: 

```txt
date=2020-05-27 time=11:30:26 logid="0000000013" type="traffic" subtype="forward" level="notice" vd="vdom1" eventtime=1590604226533016978 tz=-0700" srcip=11.10.80.2  
srcname="WIFI23" srcport=53926 srcintf="stability3" srcintfrole="lan" srcssid="FOS_QA_Starr_140E_Guest-11" apsn="FP231ETF20000455" ap="FP231ETF20000455" channel=6 radioband="802.11n,g-only" signal=-31 snr=64 dstip=91.189.91.157 dstport=123 dstintf="wan1" dstintfrole="wan"  
srccountry="United States" dstcountry="United States" sessionid=322069 proto=17  
action="accept" policyid=13 policytype="policy" poluuid="7c14770c-1456-51e9-4c57-806e9c499782"  
policyname="wmm" service="NTP" trandisp="snat" transip=172.16.200.111 transport=53926  
appid=16270 app="NTP" appcat="Network Service" apprisk="elevated" applist="g-default"  
duration=180 sentbyte=76 rcvbyte=76 sentpkt=1 rcvdpkt=1 utmaction="allow" countapp=1  
osname="Linux" mastersrcmac="1c:87:2c:b6:a8:49" srcmac="1c:87:2c:b6:a8:49" srcserver=0  
utmref=65534-66 
```

# To verify local-bridge traffic statistics when a client is connecting to a local-bridge mode SSID:

1. Go to Log & Report $>$ System Events and select WiFi Events. 

The Signal and Signal/Noise columns show the signal strength and signal-to-noise ratio for each applicable client. 

<table><tr><td>Date/Time</td><td>Level</td><td>Action</td><td>Message</td><td>SSID</td><td>Channel</td><td>Signal</td><td>Signal/Noise</td></tr><tr><td>2020/05/29 10:44:44</td><td>■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■●■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■±1.0</td><td rowspan="3">Traffic stats for bridge ssid client 00:1e5:dfb:1:63</td><td>FOS_QA_Starr-140E-LB</td><td></td><td>-53</td><td>51</td><td></td></tr><tr><td>2020/05/29 10:39:44</td><td>■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■±1.0</td><td>FOS_QA_Starr-140E-LB</td><td></td><td>-54</td><td>50</td><td></td></tr><tr><td>2020/05/29 10:34:44</td><td>■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■±1.0</td><td>FOS_QA_Starr-10E-LB</td><td></td><td>-54</td><td>51</td><td></td></tr><tr><td>2020/05/29 10:29:44</td><td>■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■±1.0</td><td>Traffic stats for bridge ssid client 00:1e5:dfb:1:63</td><td>FOS_QA_Starr-140E-LB</td><td></td><td>-52</td><td>52</td><td></td></tr></table>

2. WiFi event log messages include the signal and snr values: 

```txt
date=2020-05-26 time=17:48:57 logid="0104043687" type="event" subtype="wireless"
level="information" vd="vdom1" eventtime=1590540537841497433 tz=-0700" logdesc="Traffic stats
for station with bridge wlan" sn="FP231ETF20000455" ap="FP231ETF20000455" vap="wifi.fap.01"
ssid="FOS_QA_Starr-140E-LB-cap-2" srcip=10.128.100.4 user="N/A" stamac="00:1e:e5:df:b1:63"
signal=-53 snr=52 sentbyte=8970016 rcvbyte=985910 nextstat=300 action="sta-w1-bridge-traffic-
stats" msg="Traffic stats for bridge ssid client 00:1e:e5:df:b1:63" 
```

# RSSO information for authenticated destination users in logs

FortiGate can use RSSO accounting information from authenticated RSSO users to populate destination users and groups, along with source users and groups. 

RSSO user login information can be forwarded by the RADIUS server to the FortiGate that is listening for incoming RADIUS accounting start messages on the RADIUS accounting port. Accounting start messages usually contain the IP address, user name, and user group information. FortiGate uses this information in traffic logs, which include dstuser and dstgroup fields for user and group destination information . 

For instructions on configuring RSSO, see RADIUS single sign-on agent on page 4356. 

The three following scenarios show traffic between pc1 and the internet, and pc1 and pc2. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/cb6cc5c5dc8e35057923f1f857590a00a579f13efb1480b081acee3fa99350ae.jpg)


# Scenario 1

In this scenario, RSSO user test2 in group rsso-grp1 is authenticated on pc1. Traffic flows from pc1 to the internet. 

# Expected result:

In the logs, user test2 is shown as the source user in the rsso-grp1 group. 

# To verify the results:

1. In the GUI, go to Log & Report $>$ Forward Traffic and view the details of an entry with test2 as the source. 

2. In the Source section, User is test2 and Group is the rsso-grp1. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/87b8afa8e614e3c60a64d68fbc929b3401df82b1897b7ac57e1ccccef7b3cce4.jpg)


3. The log message shows the user and group: 

```ini
10: date=2020-05-25 time=15:34:43 logid="000000013" type="traffic" subtype="forward"
level="notice" vd="vdom1" eventtime=1590446083718007055 tz=-0700" srcip=10.1.100.188
srcname="win7-2-A.Fortinet-FSSO.COM" srcport=56982 srcinf="port10" srcintfrole="undefined"
dstip=172.217.3.195 dstport=443 dstinf="port9" dstintfrole="undefined" srccountry="Reserved"
dstcountry="United States" sessionid=120651 proto=17 action="accept" policyid=1
policytype="policy" poluuid="d130f886-9ec6-51ea-206e-8c561c5244c6" policymname="pol1"
user="test2" group="rsso-grp1" authserver="vdom1" service="udp/443" trandisp="snat"
transip=172.16.200.1 transport=56982 duration=181 sentbyte=2001 rcvddbte=1820 sentpkt=6
rcvdpkt=4 appcat="unscanned" sentdelta=0 rcvddelta=0 srchwvendor="VMware" osname="Windows"
srcswversion="7" mastersrcmac="00:0c:29:44:be:b9" srcmac="00:0c:29:44:be:b9" srcserver=0 
```

# Scenario 2

In this scenario, RSSO user test2 is authenticated on pc1. Traffic is initialized on pc2 (172.16.200.185) going to pc1 (10.1.100.188). 

# Expected result:

In the logs, user test2 is shown as the destination user (dstuser). No destination group (dstgroup) is logged because no RSSO user is logged in on pc2, so the traffic from pc2 is unauthenticated. 

# To verify the results:

1. In the GUI, go to Log & Report $>$ Forward Traffic and view the details of an entry with 172.16.200.185 (pc2) as the source. 

2. In the Other section, Destination User is test2 and no destination group is shown. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/0560a9d3ea5e0d62ac100a559551702d6fa117881c9df167e7a936bee9e956d5.jpg)


3. The log message shows the destination user: 

```txt
1: date=2020-05-22 time=07:38:06 logid="000000020" type="traffic" subtype="forward"
level="notice" vd="root" eventtime=1590158286585506922 tz=-0700" srcip=172.16.200.185
identifier=1 srcintf="port9" srcintfrole="undefined" dstip=10.1.100.188 dstintf="port10"
dstintfrole="undefined" srccountry="Reserved" dstcountry="Reserved" sessionid=4395 proto=1
action="accept" policyid=3 policytype="policy" poluuid="d4f18e1e-9c36-51ea-6ec0-3a354d5910ee"
policename="pol2" dstuser="test2" dstauthserver="root" service="PING" trandisp="snat"
transip=10.1.100.1 transport=0 duration=128 sentbyte=7620 rcvddbte=5220 sentpkt=127 rcvdpkt=87
appcat="unscanned" sentdelta=7620 rcvddelta=5220 
```

# Scenario 3

In this scenario, RSSO user test2 in group rsso-grp1 is authenticated on pc1, and user test3 in group rssogrp2 is authenticated on pc2. Traffic flows from pc2 to pc1. 

# Expected result:

In the logs, user test3 is shown as the source user in the rsso-grp1 group. User test2 is shown as destination user (dstuser) in the rsso-grp1 destination group (dstgroup). The destination group is logged because an RSSO user is logged in to pc2. 

# To verify the results:

1. In the GUI, go to Log & Report $>$ Forward Traffic and view the details of an entry with 172.16.200.185 (pc2) as the source. 

2. In the Source section, User is test3 and Group is the rsso-grp2. In the Other section, Destination User is test2 and Destination Group is rsso-grp1. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/b868c408804977244b456c08e9b6c5671d741c4d1c635c7428f108922340133a.jpg)


3. The log message shows both the source and the destination users and groups: 

```ini
8: date=2020-05-25 time=14:23:07 logid="0000000013" type="traffic" subtype="forward"
level="notice" vd="vdom1" eventtime=1590441786958007914 tz=-0700" srcip=172.16.200.185
srcport=64096 srcintf="port9" srcintfrole="undefined" dstip=10.1.100.188 dstport=80
dstintf="port10" dstintfrole="undefined" srccountry="Reserved" dstcountry="Reserved"
sessionid=112445 proto=6 action="close" policyid=3 policytype="policy" poluuid="5894c368-9eca-51ea-fb4c-ec5a6c1d5043" policymname="pol2" user="test3" group="rsso-grp2" authserver="vdom1"
dstuser="test2" dstgroup="rsso-grp1" dstauthserver="vdom1" service="HTTP" trandisp="snat"
transip=10.1.100.1 transport=64096 duration=1 sentbyte=328 rcvbyte=563 sentpkt=6 rcvdpkt=5
appcat="unscanned" dsthwvendor="VMware" dstosname="Windows" dstswversion="7"
masterdstmac="00:0c:29:44:be:b9" dstmac="00:0c:29:44:be:b9" dstserver=0 
```

# Destination user information in UTM logs

The dstuser field in UTM logs records the username of a destination device when that user has been authenticated on the FortiGate. 

In the following example topology, the user, bob, is authenticated on a client computer. The user, guest, is authenticated on the server. Log are collected for AV and IPS in flow inspection mode. Logs are collected for application control and web filter in proxy mode. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/a05e6c8a8f9e23dc228832da19d5070c6edec1dd9cd1ecd66985053526220234.jpg)


# To configure the RADIUS user and user groups:

1. Configure the RADIUS server: 

```txt
config user radius edit "Ubuntu_docker" set server "172.16.200.240" set secret \*\*\*\*\*\*\*\*\* next end 
```

2. Configure the local user: 

```txt
config user local
edit "guest"
set type password
setpasswd******************
next
end 
```

3. Configure the RADIUS user groups: 

```txt
config user group edit "RADIUS 用户 Group" set member "Ubuntu_docker" next edit "Local_User" set member "guest" next end
```

# Flow inspection mode

# To verify AV and IPS logs in flow mode:

1. Configure the firewall policies: 

```tcl
config firewall policy  
edit 1  
set name"WAN_out"  
set srcintf "dmz"  
set dstintf "wan1"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set ssl-ssh-profile "deep-inspection"  
set av-profile "g-default"  
set ips-sensor "sensor-11" 
```

```txt
set nat enable  
set groups "RADIUS 用户 Group" "Local 用户"  
next  
edit 3  
set name "WAN_in"  
set srcintf "wan1"  
set dstintf "dmz"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set logtraffic all  
set nat enable  
set groups "RADIUS 用户 Group" "Local 用户"  
next  
end
```

# 2. Verify the AV log:

```txt
date=2021-09-14 time=16:37:25 eventtime=1631662646131356720 tz=-0700" logid="0211008192" type="utm" subtype="virus" eventtype="infected" level="warning" vd="vdom1" policyid=1 msg="File is infected." action="blocked" service="HTTP" sessionid=4613 srcip=10.1.100.72 dstip=172.16.200.75 srcport=60086 dstport=80 srcintf="dmz" srcintfrole="undefined" dstintf="wan1" dstintfrole="undefined" srcuuid="877d43a4-c2f9-51eb-f78f-e09794924d8a" dstuuid="877d43a4-c2f9-51eb-f78f-e09794924d8a" proto=6 direction="incoming" filename="eicar.com" quarskip="Quarantine-disabled" virus="EICAR_TEST_FILE" viruscat="Virus" dtype="av-engine" ref="http://www.fortinet.com/ve?vn=EICAR_TEST_FILE" virucid=2172 url="http://172.16.200.75/eicar.com" profile="g-default" user="bob" group="RADIUS 用户_Group" authserver="Ubuntu_dockerer" dstuser="guest" agent="Wget/1.17.1" analyticscksum="275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f" analyticsssubmit="false" crscore=50 craction=2 crlevel="critical"
```

# 3. Verify the IPS log:

```html
date=2021-09-14 time=16:56:06 eventtime=1631663765992499880 tz=-0700" logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="vdom1" severity="info" srcip=10.1.100.72 srccountry="Reserved" dstip=172.16.200.75 srcintf="dmz" srcintfrole="undefined" dstintf="wan1" dstintfrole="undefined" sessionid=7881 action="dropped" proto=6 service="HTTP" policyid=1 attack="Eicar.Virus.Test.File" srcport=60092 dstport=80 direction="incoming" attackid=29844 profile="sensor-11" ref="http://www.fortinet.com/ids/VID29844" user="bob" group="RADIUS 用户_Group" authserver="Ubuntu_dockerer" dstuser="guest" incidentserialno=17825794 attackcontextid="2/2" attackcontext="dGVudC1MZW5ndGg6IDY4DqplZwVwLUFsaXZlOiB0aW1lb3V0PTUsIG1heD0xMDANCKNvbm5lY3Rpb24 6IEtZXAtQWxpdmUNCKNvbnRlbnQtVHlwZTogYXBwbGljYXRpb24veC1tc2Rvcy1wcm9ncmFtDQoNClg1TyFQJUBBUFs0xF FBawDUKFBeKdTdQyk3fSRFSUNBUi1TVEFOREFSRC1BT1RJvklSVVMtVEVTVC1GSUxFISRIQgPC9QQUNLRVQ+"
```

# Proxy inspection mode

To verify application control and web filter logs in proxy mode: 

1. Configure the firewall policies: 

```txt
config firewall policy  
edit 1  
set name"WAN_out"  
set srcintf"dmz"  
set dstintf"wan1"  
set action accept  
set srcaddr"all"  
set dstaddr"all"  
set schedule"always"  
set service"ALL"  
set utm-status enable  
set inspection-mode proxy  
set ssl-ssh-profile "deep-inspection"  
set av-profile "g-default"  
set application-list "g-default"  
set webfilter-profile "1"  
set nat enable  
set groups"RADIUS 用户_Group" "Local 用户"  
next  
edit 3  
set name"WAN_in"  
set srcintf"wan1"  
set dstintf"dmz"  
set action accept  
set srcaddr"All"  
set dstaddr"All"  
set schedule"always"  
set service"ALL"  
set inspection-mode proxy  
set logtraffic all  
set nat enable  
set groups"RADIUS 用户_Group" "Local 用户"  
next  
end
```

2. Verify the application control log: 

```html
date=2021-09-14 time=17:05:45 eventtime=1631664345570951500 tz=-0700" logid="1059028704"  
type="utm" subtype="app-ctrl" eventtype="signature" level="information" vd="vdom1" appid=38783  
user="bob" group="RADIUS 用户 Group" authserver="Ubuntu_docker" dstuser="guest"  
srcip=10.1.100.72 dstip=172.16.200.75 srcport=60098 dstport=80 srcintf="dmz"  
srcintfrole="undefined" dstintf="wan1" dstintfrole="undefined" proto=6 service="HTTP"  
direction="outgoing" policyid=1 sessionid=10871 applist="g-default" action="pass"  
appcat="General.Interest" app="Wget" hostname="172.16.200.75" incidentserialno=17825796  
url="/eicar.com" msg="General.Interest: Wget," apprisk="low"
```

# 3. Verify the web filter log:

```html
date=2021-09-14 time=17:14:46 eventtime=1631664886585770420 tz=-0700" logid="0315012546" type="utm" subtype="webfilter" eventtype="urlfilter" level="information" vd="vdom1" urlfilteridx=1 urlfilterlist="Auto-webfilterurlfilter_caex0ojl5" policyid=1 sessionid=15251 user="bob" group="RADIUS 用户 Group" authserver="Ubuntu_docker" dstuser="guest" srcip=10.1.100.72 srcport=60106 srcintf="dmz" srcintfrole="undefined" srcuuid="877d43a4-c2f9-51eb-f78f-e09794924d8a" dstip=172.16.200.75 dstport=80 dstintf="wan1" dstintfrole="undefined" dstuuid="877d43a4-c2f9-51eb-f78f-e09794924d8a" proto=6 service="HTTP" hostname="172.16.200.75" profile="1" action="passthrough" requtype="direct" url="http://172.16.200.75/eicar.com" sentbyte=149 rcvbyte=0 direction="outgoing" msg="URL was allowed because it is in the URL filter list"
```

# Message ID in UTM logs

FortiOS logs the message ID (messageid) field in UTM logs under the email filter, file filter, and DLP subtypes. The message ID can be used with FortiMail to locate an undesired email. The message ID can also be used with FortiAnalyzer to trace the email and locate the device that sent the undesired traffic. 

# To view the message ID:

1. Go to Log & Report $>$ Security Events and select Logs. 

2. Set the filters to display the email filter, file filter, or DLP subtypes. In this example, the Anti-Spam and Disk filters are set to display an entry with the Message ID field. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/deeaf4c044360fc5a0d430ad6b015d5f1ca4fcf5b998c77c819221b5d9605dd4.jpg)


3. Select the log, and click Details. The Message ID field is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/ddd6645f2f8dbf8446eb4cd974c60cb46f123ac863ca45ad6dafdbbb707a7259.jpg)


Following are examples of the message ID (messageid) field in email filter, file filter, and DLP logs: 

# l Email filter logs:

```html
1: date=2024-05-27 time=15:20:30 eventtime=1716848430551966694 tz=-0700" logid="0512020481" type="utm" subtype="emailfilter" eventtype="email" level="information" vd="vdom1" policyid=1 poluuid="12c1682e-18a5-51ef-dc3d-459a4231c9e6" policytype="policy" sessionid=162 srcip=10.1.100.22 srcport=41344 srccountry="Reserved" srcinf="port21" srcintfrole="undefined" srcuuid="f29a920a-18a4-51ef-4fca-8c6dc5db9e26" dstip=172.16.200.55 dstport=25 dstcountry="Reserved" dstinf="port17" dstintfrole="undefined" dstuuid="f29a920a-18a4-51ef-4fca-8c6dc5db9e26" proto=6 service="SMTP" profile="730866" action="log-only" from="testpc3@qa.fortinet.com" to="testpc3@qa.fortinet.com" sender="testpc3@qa.fortinet.com" recipient="testpc3@qa.fortinet.com" messageid=<20240527222030.000384@spam_pc1>" direction="outgoing" msg="general email log" subject="testcase215001" size="246" attachment="no" 
```

# l File filter logs:

```txt
1: date=2024-05-27 time=18:52:21 eventtime=1716861141191537397 tz=-0700" logid="1900064001"
type="utm" subtype="file-filter" eventtype="file-filter" level="notice" vd="vdom1" policyid=1
poluuid="12c1682e-18a5-51ef-dc3d-459a4231c9e6" policytype="policy" sessionid=536
srcip=10.1.100.22 srcport=55966 srccountry="Reserved" srcinf="port21" srcintfrole="undefined"
srcuuid="f29a920a-18a4-51ef-4fca-8c6dc5db9e26" dstip=172.16.200.55 dstport=25
dstcountry="Reserved" dstinf="port17" dstintfrole="undefined" dstuuid="f29a920a-18a4-51ef-
4fca-8c6dc5db9e26" proto=6 service="SMTP" profile="msgId_test" direction="outgoing"
action="log-only" from="testpc3@qq.fortinet.com" to="testpc3@qq.fortinet.com"
sender="testpc3@qq.fortinet.com" recipient="testpc3@qq.fortinet.com"
messageid=<20240528015221.001679@spam_pc1>" subject="703400" attachment="no"
filename="bannedFiles" filesize=105749 filetype="jpeg" msg="File was detected by file filter." 
```

# l DLP logs:

```txt
1: date=2024-05-28 time=11:59:50 eventtime=1716922790136310107 tz=-0700" logid="0954024576" type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="vdom1" ruleid=1 rulename="test_exe" dlpxtra="Sensor 'test' matching any: ('Test-Dictionary'=1) >= 1; match."  
filtertype="sensor" filtercat="message" severity="medium" policyid=1 poluuid="12c1682e-18a5-51ef-dc3d-459a4231c9e6" policytype="policy" sessionid=1976 epoch=1523674618 eventid=2  
srcip=10.1.100.22 srcport=52998 srccountry="Reserved" srcinf="port21" srcinfrole="undefined" srcuuid="f29a920a-18a4-51ef-4fca-8c6dc5db9e26" dstip=172.16.200.55 dstport=25  
dstcountry="Reserved" dstinf="port17" dstinfrole="undefined" dstuuid="f29a920a-18a4-51ef-4fca-8c6dc5db9e26" proto=6 service="SMTP" filetype="N/A" direction="outgoing" action="block" from="testpc3@qq.fortinet.com" to="testpc3@qq.fortinet.com" sender="testpc3@qq.fortinet.com" recipient="testpc3@qq.fortinet.com" messageid=<20240528185950.007871@spam_pc1>"  
subject="731047" attachment="no" profile="testing" 
```

# Log fields for long-live sessions

Logging of long-live session statistics can be enabled or disabled in traffic logs. 

```txt
config log setting set long-live-session-stat {enable | disable} end 
```

When enabled, traffic logs include the following fields of statistics for long-live sessions: 

<table><tr><td>Duration delta (durationdelta)</td><td>Displays the time in seconds between the last session log and the current session log.</td></tr><tr><td>Sent packet delta (sentpktdelta)</td><td>Displays the number of sent packets.
When the number of packets reported in the sentpktdelta field matches the number of bytes reported in the sentpkt field, it shows no missing logs.</td></tr><tr><td>Received packet delta (rcvdpktdelta)</td><td>Displays the number of received packets.
When the number of packets reported in the rcvdpktdelta field matches the number of bytes reported in the rcvdpkt field, it shows no missing logs.</td></tr></table>

The long-live session fields enhance the granularity and accuracy of traffic longs to aid troubleshooting and analysis. 

# Example

In this example, logging is enabled for long-live session statistics. Log ID 20 includes the new fields for long-live sessions. 

# To log long-live session statistics:

1. Enable logging of long-live session statistics: 

```txt
config log setting set long-live-session-stat enable end 
```

2. View information in the logs: 

In the following example, log fields are filtered for log ID 0000000020 to displays the new fields of data. 

The sentpkt field displays 205 bytes, and the rcvdpkt field displays 1130 bytes. The new fields (sentpktdelta $_ { 1 = 2 0 5 }$ and rcvdpktdelta=1130) display the same number of packets, which shows no logs have been lost. The durationdelta shows 120 seconds between the last session log and the current session log. 

```txt
execute log filter device Disk   
# execute log filter category 0   
# execute log filter field subtype forward   
# execute log filter field logid 000000020   
# execute log display   
1 logs found.   
1 logs returned. 
```

```txt
1: date=2023-12-07 time=14:19:59 eventtime=1701987599439429340 tz=-0800" logid="000000020"
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.22 srcport=53540
srcintf="wan2" srcintfrole="undefined" dstip=172.16.200.55 dstport=80 dstintf="wan1"
dstintfrole="undefined" srccountry="Reserved" dstcountry="Reserved" sessionid=296 proto=6
action="accept" policyid=1 policytype="policy" poluuid="e538d622-53eb-51ee-8adc-f8fbb0f22fdd"
policyname="B-out" service="HTTP" trandisp="snat" transip=172.16.200.2 transport=53540
duration=120 sentbyte=10855 rcvbyte=1397640 sentpkt=205 rcvdpkt=1130 appcat="unscanned"
sentdelta=10855 rcvdelta=1397640 durationdelta=120 sentpktdelta=205 rcvdpktdelta=1130 
```

# Generate unique user name for anonymized logs

With the anonymization-hash option, user fields in logs can be anonymized by generating a hash based on the user name and salt value. The hash for the same user will generate the same hash value, allowing the anonymized user to be correlated between logs. 

```txt
config log setting set user-anonymize enable set anonymization-has <salt string> end 
```

# Example

In this example, user names are encrypted in traffic and event logs using the anonymization-hash option. 

# To encrypt the user name for logs in the GUI:

1. Configure the hash anonymization in the CLI: 

```txt
config log setting set user-anonymize enable set anonymization-has "random" end 
```

2. Configure a firewall policy with a user as a source: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

b. For Source, select a user. 

c. In the Security Profiles section, enable AntiVirus and select a profile. 

d. Configure the other settings as needed. 

e. Click OK. 

3. Verify the forward traffic log: 

a. Go to Log & Report $>$ Forward Traffic. 

b. Select an entry and double-click to view the log details. 

The user name has a hashed value of e8557d12f6551b2d. 

4. Verify the antivirus traffic log: 

a. Go to Log & Report $>$ AntiVirus. 

b. Select an entry and double-click to view the log details. 

The user name has the same hashed value. Hovering over the user name displays a No user information tooltip. 

5. Verify the event log: 

a. Go to Log & Report $>$ Events $>$ System Events. 

b. Select an entry and double-click to view the log details. 

The administrative user has a hashed value of 6a4d668735f5517a. 

# To encrypt the user name for logs in the CLI:

1. Configure the hash anonymization: 

```txt
config log setting set user-anonymize enable set anonymization-has "random" end 
```

2. Configure a firewall policy with a user as a source: 

```tcl
config firewall policy  
edit 1  
set name"WAN_out"  
set srcintf"dmz"  
set dstintf"wan1"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set srcaddr6 "all"  
set dstaddr6 "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set inspection-mode proxy  
set ssl-ssh-profile "deep-inspection"  
set av-profile "g-default"  
set nat enable  
set users "bob"  
next  
end 
```

3. Verify the forward traffic log. The user name has a hashed value of e8557d12f6551b2d: 

```html
date=2021-09-09 time=15:24:52 eventtime=1631226292981803646 tz=-0700" logid="0000000013" type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.72 srcport=33250 srcintf="dmz" srcintfrole="undefined" dstip=172.16.200.75 dstport=80 dstintf="wan1" dstintfrole="undefined" srccountry="Reserved" dstcountry="Reserved" sessionid=383 proto=6 action="client-rst" policyid=1 policytype="policy" poluuid="12f6f924-c2fb-51eb-6e06-3b997d55d5f4" policymname="WAN_out" user="e8557d12f6551b2d" dstuser="e8557d12f6551b2d" service="HTTP" trandisp="snat" transip=172.16.200.7 transport=33250 duration=1 sentbyte=469 rcvdbyte=6331 sentpkt=6 rcvdpkt=8 appcat="unscanned" wanin=369 wanout=149 lanin=149 lanout=149 
```

```txt
utmaction="block" countav=1 crscore=50 caction=2 srchvwendor="VMware" osname="Linux" mastersrcmac="**:**:**:**:**:**" srcmac="**:**:**:**:**:" srcserver=0 dsthwendor="VMware" dstosname="Linux" masterdstmac="**:**:**:**:**:**:" dstmac="**:**:**:**:**:" dstserver=0 utmref=0-28 
```

4. Verify the antivirus traffic log. The user name has the same hashed value: 

```html
date=2021-09-09 time=15:24:51 eventtime=1631226291945007723 tz=-0700" logid="0211008192" type="utm" subtype="virus" eventtype="infected" level="warning" vd="vdom1" policyid=1 msg="File is infected." action="blocked" service="HTTP" sessionid=383 srcip=10.1.100.72 dstip=172.16.200.75 srcport=33250 dstport=80 srcintf="dmz" srcintfrole="undefined" dstintf="wan1" dstintfrole="undefined" srcuuid="877d43a4-c2f9-51eb-f78f-e09794924d8a" dstuuid="877d43a4-c2f9-51eb-f78f-e09794924d8a" proto=6 direction="incoming" filename="eicar.com" quarskip="File-was-not-quarantined" virus="EICAR_TEST_FILE" virucat="Virus" dtype="av-engine" ref="http://www.fortinet.com/ve?vn=EICAR_TEST_FILE" virsid=2172 url="http://172.16.200.75/eicar.com" profile="g-default" user="e8557d12f6551b2d" dstuser="e8557d12f6551b2d" agent="Wget/1.17.1" analyticssubmit="false" crscore=50 craction=2 crlevel="critical" 
```

5. Verify the event log. The administrative user has a hashed value of 6a4d668735f5517a: 

```txt
date=2021-09-09 time=09:59:09 eventtime=1631206750109938510 tz=-0700" logid="0100032001" type="event" subtype="system" level="information" vd="vdom1" logdesc="Admin login successful" sn="**********" user="6a4d668735f5517a" ui="https(10.6.30.254)" method="https" srcip=10.6.30.254 dstip=10.6.30.107 action="login" status="success" reason="none" profile="super_admin" msg="Administrator 6a4d668735f5517a logged in successfully from https (10.6.30.254)" 
```

If user-anonymize is enabled in the log settings and anonymization-hash is left blank, the user name is displayed as anonymous in the logs. 

# Sample traffic log:

```txt
date=2021-09-09 time=11:27:44 eventtime=1631212064444723180 tz=-0700" logid="0000000013" type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.72 srcport=33246 srcintf="dmz" srcintfrole="undefined" dstip=172.16.200.75 dstport=80 dstintf="wan1" dstintfrole="undefined" srccountry="Reserved" dstcountry="Reserved" sessionid=1337 proto=6 action="client-rst" policyid=1 policytype="policy" poluuid="12f6f924-c2fb-51eb-6e06-3b997d55d5f4" policymname="WAN_out" user="anonymous" dstuser="anonymous" service="HTTP" trandisp="snat" transip=172.16.200.7 transport=33246 duration=1 sentbyte=469 rcvbyte=6331 sentpkt=6 rcvdpkt=8 appcat="unscanned" wanin=369 wanout=149 lanin=149 lanout=149 utmaction="block" countav=1 crscore=50 craction=2 srchwvendor="VMware" osname="Linux" mastersrcmac="**:**:**:**:":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":":"
srcmac="**:**:**:**:**:**:**:"
masterdstmac="**:**:**:**:**:**:**:"
dstmac="**:**:**:**:**:"
dstserver=0 utmref=0-14 
```

# Sample UTM log:

```txt
date=2021-09-09 time=11:27:43 eventtime=1631212063400129220 tz=-0700" logid="0211008192"
type="utm" subtype="virus" eventtype="infected" level="warning" vd="vdom1" policyid=1 msg="File is infected."
action="blocked" service="HTTP" sessionid=1337 srcip=10.1.100.72 dstip=172.16.200.75
srcport=33246 dstport=80 srcintf="dmz" srcintfrole="undefined" dstintf="wan1" 
```

```html
dstintfrole="undefined" srcuid="877d43a4-c2f9-51eb-f78f-e09794924d8a" dstuid="877d43a4-c2f9-51eb-f78f-e09794924d8a" proto=6 direction="incoming" filename="eicar.com" quarskip="File-was-not-quarantined" virus="EICAR_TEST_FILE" viruscat="Virus" dtype="av-engine" ref="http://www.fortinet.com/ve?vn=EICAR_TEST_FILE" virsid=2172  
url="http://172.16.200.75/eicar.com" profile="g-default" user="anonymous" dstuser="anonymous" agent="Wget/1.17.1" analyticsssubmit="false" crscore=50 craction=2 crlevel="critical" 
```

# Sample event log:

```txt
date=2021-09-09 time=11:27:26 eventtime=1631212046861637260 tz=-0700" logid="0100032102" type="event" subtype="system" level="alert" vd="vdom1" logdesc="Configuration changed" user="anonymous" ui="jsconsole" msg="Configuration is changed in the anonymous session" 
```

# Configuring syslog overrides for VDOMs

Logs can be sent from non-management VDOMs to both global and VDOM-override syslog servers. 

```txt
config log syslogd override-setting set use-management-vdom {enable | disable} end 
```

# Command

# Description

use-management-vdom {enable disable} 

Enable/disable use of management VDOM as source VDOM for logs sent to syslog server. 

l enable: Send logs through the management VDOM. 

l disable: Do not send logs through the management VDOM. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/45d77049ac36bcc1f008b764c6c7bf8c9eadbb565a6ba52c8d89daa65405ec81.jpg)


When use-management-vdom is enabled under non-management VDOM, only the management VDOM is used to forward logs to configured syslog servers. Nonmanagement VDOM override syslog servers must be reachable through the management VDOM. 

# Example

This example covers the following scenarios: 

l Non-management VDOM with use-management-vdom disabled on page 4477 

l Non-management VDOM with use-management-vdom enabled on page 4477 

l Non-management VDOM with mix of use-management-vdom enabled and disabled on page 4478 

All scenarios use the following IP addresses: 

l Global syslog server: 10.6.30.22 

l Root VDOM gateway: 192.168.5.254 

l Management VDOM (vdom1) gateway: 172.16.200.254 

# Non-management VDOM with use-management-vdom disabled

In this example, a global syslog server is enabled. For the root VDOM, an override syslog server is enabled with use-management-vdom disabled. For the management VDOM, an override syslog server is enabled. With this configuration, logs are sent to the following locations: 

l All VDOMs, except the root and management VDOMs, send logs to the global syslog server (10.6.30.22). 

l The root VDOM sends logs to its override syslog server at 192.168.5.44. 

l The management VDOM sends logs to its override syslog server at 172.16.200.55. 

# To configure syslog servers:

1. Enable the global syslog server: 

```txt
config log syslogd setting set status enable set server "10.6.30.22" set facility local6 end 
```

2. For the root VDOM, enable an override syslog server and disable use-management-vdom: 

```txt
config log syslogd override-setting  
set status enable  
set server "192.168.5.44"  
set use-management-vdom disable  
set facility local6  
end 
```

3. For the management VDOM (vdom1), enable an override syslog server: 

```txt
config log syslogd override-setting  
set status enable  
set server "172.16.200.55"  
set facility local6  
end 
```

# Non-management VDOM with use-management-vdom enabled

In this example, a global syslog server is enabled. For the root VDOM, an override syslog server and usemanagement-vdom are enabled. For the management VDOM, two override syslog servers are enabled. With this configuration, logs are sent to the following locations: 

l All VDOMs, except root and management VDOMs, send logs to the global syslog server (10.6.30.22). 

l The root VDOM cannot send logs to syslog servers because the servers are not reachable through the management VDOM. 

To send logs to 192.168.5.44, set use-management-vdom to disable for the root VDOM. Alternately, configure the root VDOM to use an override syslog server that is reachable through the management VDOM. 

l The management VDOM sends logs to the override syslog server at 172.16.200.55. 

# To configure syslog servers:

1. Enable the global syslog server: 

```txt
config log syslogd setting set status enable set server "10.6.30.22" set facility local6 end 
```

2. For the root VDOM, enable an override syslog server and enable use-management-vdom: 

```txt
config log syslogd override-setting  
set status enable  
set server "192.168.5.44"  
set use-management-vdom enable  
set facility local6  
end 
```

3. For the management VDOM, enable an override syslog server: 

```txt
config log syslogd override-setting  
set status enable  
set server "172.16.200.55"  
set facility local6  
end 
```

# Non-management VDOM with mix of use-management-vdom enabled and disabled

In this example, a global syslog server is enabled. For the root VDOM, three override syslog servers are enabled with a mix of use-management-vdom set to enabled and disabled. For the management VDOM, an override syslog server is enabled. With this configuration, logs are sent from non-management VDOMs to both global and VDOM-override syslog servers. The logs are sent to the following locations: 

l All VDOMs, except the root and management VDOMs, send logs to the global syslog server (10.6.30.22). 

l The root VDOM sends logs to the following syslog servers: 

l For syslogd, logs are sent to the root VDOM override server at 192.168.5.44 because usemanagement-vdom is disabled. 

l For syslogd2, logs are sent through the management VDOM to the root VDOM override server at 172.16.200.55 and to the syslog server reachable by the management VDOM because usemanagement-vdom is enabled. 

l For syslogd3, logs are sent through the management VDOM to the root VDOM override syslog server at 10.6.30.22 and to the syslog server reachable by the management VDOM because usemanagement-vdom is enabled. 

l The management VDOM (vdom1) sends logs to the override syslog server at 172.16.200.55. 

# To configure syslog servers:

1. Enable the global syslog server: 

```txt
config log syslogd setting set status enable set server "10.6.30.22" set facility local6 end 
```

2. For root, configure three override syslog servers: 

a. For syslogd, enable an override syslog server and disable use-management-vdom: 

```txt
config log syslogd override-setting  
set status enable  
set server "192.168.5.44"  
set use-management-vdom disable  
set facility local6  
end 
```

b. For syslog2, enable an override syslog server and enable use-management-vdom: 

```txt
config log syslogd2 override-setting  
set status enable  
set server "172.16.200.55"  
set use-management-vdom enable  
set facility local6  
end 
```

c. For syslog3, enable an override syslog server and enable use-management-vdom: 

```txt
config log syslogd3 override-setting  
set status enable  
set server "10.6.30.22"  
set use-management-vdom enable  
end 
```

3. For the management VDOM, configure an override syslog server: 

```txt
config log syslogd override-setting  
set status enable  
set server "172.16.200.55"  
set facility local6  
end 
```

# Logging MAC address flapping events

FortiOS logs MAC address flapping events when a device’s MAC address is learned on different interfaces within the MAC address table in transparent mode. The log provides comprehensive details about the event, such as the specific MAC address involved, the ports where the flapping occurred, and the exact 

time of the event. This enhancement assists network administrators in quickly identifying and addressing related issues, thereby enhancing network stability and performance. 

# Example

In this example, the end user initiates internet traffic from PC1, which has an authentic MAC address. Subsequently, the user generates internet traffic from PC2 using a packet manipulation tool, such as Scapy, but with the spoofed MAC address of PC1. This event is successfully identified and logged by FortiGate running in transparent (TP) mode. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/62b08669bd96ed3655537efe278edd909941ef7dece2b7c6689c5f80dc805522.jpg)


# To view the logs:

```txt
execute log filter category 1  
# execute log filter start-line 1  
# execute log display 
```

```txt
36 logs found.  
10 logs returned.  
1: date=2024-03-26 time=14:05:33 eventtime=1711487133347757075 tz=-0700" logid="0100022970"  
type="event" subtype="system" level="information" vd="vdom1" logdesc="MAC flapping"  
service="kernel" mac="00:0c:29:90:21:c3" src_int="port1" msg="The incoming port of MAC address 00:0c:29:90:21:c3 has been switched from port2 to port1" 
```

# Incorporating endpoint device data in the web filter UTM logs

Endpoint device data, including hostname and MAC address, have been incorporated in the web filter UTM logs. Endpoint device data can be incorporated in the logs using the following: 

```txt
config log setting set extended-utm-log {enable | disable} end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/15623e2aaf6b577eceff9f9943c1b2dcba83e2e29111dafd744b2cc0cd56df3a.jpg)


To incorporate endpoint device data in the web filter UTM logs, ensure a firewall policy with a web filter profile is configured and Device detection is configured on the interfaces. Device detection can be configured in Network $>$ Interfaces and the CLI. 

When this command is enabled, the srcmac and srcname fields are included in the web filter UTM logs: 

```txt
1: date=2024-04-04 time=09:34:31 eventtime=1712248470720798942 tz=-0700" logid="0316013056"
type="utm" subtype="webfilter" eventtype="ftgd_blk" level="warning" vd="vdom1" policyid=1
poluuid="9f550138-ed67-51ee-b593-e4c9c3cd549f" policytype="policy" sessionid=20910
srcip=10.1.100.123 srcport=59705 srccountry="Reserved" srcinf="port2" srcintfrole="undefined"
srcuuid="04df25b6-ed67-51ee-3006-8c2d12813f90" srcmac="00:0c:29:06:7e:5b" srcname="AVPC3"
dstip=52.201.199.27 dstport=443 dstcountry="United States" dstinf="port1" dstintfrole="undefined"
dstuuid="04df25b6-ed67-51ee-3006-8c2d12813f90" proto=6 httpmethod="GET" service="HTTPS"
hostname="www.httpbin.org" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KH" profile="webfilter" action="blocked" reqty="referral"
url="https://www.httpbin.org/favicon.ico" referralsurl="https://www.httpbin.org/" sentbyte=2088
rcvbyte=5709 direction="outgoing" msg="URL belongs to a denied category in policy"
ratemethod="domain" cat=52 catdesc="Information Technology" 
```

Likewise, the Device column is populated with the endpoint hostname information in the Log & Report > Security Events $>$ Logs table: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/71bf4ba0d84014ca9d380ff8f09a762af18ff02c3bfd50200753bcc317922598.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/be0b38e4f410f56a84e9d9c1c0fe9813858c29cda1dfe8bc954e8ca8a1b00eae.jpg)


When this command is disabled, the new fields are excluded from the web filter UTM logs and the Device column does not display the client hostname information. The command is disabled by default. 

# Logging detection of duplicate IPv4 addresses

FortiOS can log each detection of duplicate IPv4 addresses on physical interfaces and VLAN interfaces in the event log under the new log ID 32701. 

```txt
config system global
    set ip-conflict-detection {enable | disable}
end 
```

# Command

# Description

```css
ip-conflict-detection {enable | disable} 
```

Enable/disable logging of IPv4 address conflict detection. 

FortiOS uses the following methods to detect duplicate IPv4 addresses, and can generate a log for each detection: 

<table><tr><td>Detection method</td><td>Description</td></tr><tr><td>Active</td><td>Detection of duplicate physical and VLAN IPv4 addresses on FortiGate is triggered when:</td></tr><tr><td></td><td>· FortiOS starts
· The miglogd daemon restarts
· A new physical interface is created
· A physical interface status changes to up
· A physical interface configuration changes
· The diagnose test app miglogd 55 command is run</td></tr><tr><td>Passive</td><td>Detection of duplicate IPv4 address on a client is triggered when a device connected to FortiGate attempts to use an IPv4 address that is already in use.
FortiOS identifies duplicate IPv4 addresses by monitoring the Gratisuous ARP packet. When the source IP in the Gratisuous ARP packet is duplicated in the cache, but the source MAC address is different, then the IP address is considered a duplicate.
In addition to physical interfaces, passive detection is also valid for VLAN.</td></tr></table>

In addition, a packet can be sent to the SNMP host when the SNMP event is set to interface. 

The config system snmp community command includes a new interface event: 

```tcl
config system snmp community  
edit 1  
set name "test"  
config hosts  
edit 1  
set ip 172.18.71.107 255.255.255.0  
next  
end  
config hosts6  
edit 1  
next  
end  
set events {interface}  
next  
end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>events {interface}</td><td>Send a trap for interface events.</td></tr></table>

The following new debug commands are also available: 

<table><tr><td>diagnose test application
miglogd 54</td><td>Shows the cache for IPv4 address conflict detection.</td></tr><tr><td>diagnose test application
miglogd 55</td><td>Executes an IPv4 address conflict detection.</td></tr></table>

# To enable logging of IPv4 address conflicts:

```txt
config system global set ip-conflict-detection enable end 
```

# To trigger an active detection and log of IPv4 conflicts:

1. In FortiOS, go to Network $>$ Interfaces, and double-click an interface, such as wan1, to open it for editing. 

2. In the IP/Netmask box, change the IP address from 172.16.200.2/24 to 172.16.200.55/24. The following warning is displayed: This IP address is already in use by device <MAC address>. 

Edit Interface 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/afedd658f2c7b2f75af64d9de5a8714b74c1a2623717bebfd29e9109e5a2d83c.jpg)


3. Go to Log & Report $>$ System Events. A Duplicate IP address log entry is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/afef217b0716c4d7c32d754a891032711bd10e3cbfc45b9b7f947397cef0b2fb.jpg)


The same information is visible in the raw log 

date=2024-04-30 time=18:08:56 eventtime=1714525736800388800 tz="-0700" logid="0100032701" type="event" subtype $^ { \ast = }$ "system" level $\mathbf { \Psi } _ { \cdot } =$ "error" vd="vdom1" logdesc $=$ "Detected IP conflicts on FGT interfaces." msg="Duplicate IP address 172.16.200.55 of MAC 02:42:ac:10:c8:37 was detected on interface wan1, also in use by wan1 (e8:1c:ba:f2:65:b6)" 

# To trigger a passive detection and log of IPv4 conflicts:

1. On a client, change the interface. For example, change the interface from 192.168.5.44 to 192.168.5.100/24. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/180a8d7e8b7714e4c1e6a878f77e0a5b2f029043bd7403e3b1acbf2973752a20.jpg)


2. Go to Log & Report $>$ System Events. A Duplicate IP address log entry is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/54bd712ba0f693612e5c236b0dff5e40ed7909189011fb6b85dcc06cda12b96f.jpg)


The same information is visible in the raw log 

```html
date=2024-04-30 time=18:00:08 eventtime=1714525207888886460 tz=-0700" logid="0100032701" type="event" subtype="system" level="error" vd="vdom1" logdesc="Detected IP conflicts on FGT interfaces." msg="Duplicate IP address 192.168.5.100 of MAC 00:0c:29:d3:30:4e was detected on interface dmz, also in use by dmzVLAN (e8:1c:ba:f2:65:b4)" 
```

# To configure SNMP traps for interfaces:

1. Configure an SNMP host and set up an event trap for interface. 

```txt
config system snmp community  
edit 1  
set name "test"  
config hosts  
edit 1  
set ip 172.16.200.55 255.255.255.0  
next  
end  
set events interface  
next  
end 
```

# To show the IPv4 address conflict detection cache:

```txt
diagnose test application miglogd 54  
index IPv4 address MAC dev vlanid  
50 10.10.100.2 00:00:00:00:00:00 Loopback2  
58 192.168.5.44 e8:1c:ba:f2:65:b4 dmzVLAN 50  
48 10.255.1.1 00:00:00:00:00:00 fortilink  
51 10.1.10.3 00:00:00:00:00:00 Loopback3  
8 10.1.100.2 e8:1c:ba:f2:65:b7 wan2  
49 10.10.10.2 00:00:00:00:00:00 loopback  
6 10.6.30.107 e8:1c:ba:f2:65:b5 mgmt  
52 192.168.100.99 e8:1c:ba:f2:65:bb lan 
```

```txt
23 10.2.2.2 e8:1c:ba:f2:65:c6 x1  
7 172.16.200.2 e8:1c:ba:f2:65:b6 wan1 
```


To execute an IPv4 address conflict detection:


```txt
diagnose test application miglogd 55   
Sending probe for 10.10.100.2 via Loopback2.   
Sending probe for 192.168.5.44 via dmzVLAN.   
Sending probe for 10.255.1.1 via fortilink.   
Sending probe for 10.1.10.3 via Loopback3.   
Sending probe for 10.1.100.2 via wan2.   
Sending probe for 10.10.10.2 via loopback.   
Sending probe for 10.6.30.107 via mgmt.   
Sending probe for 192.168.100.99 via lan.   
Sending probe for 10.2.2.2 via x1.   
Sending probe for 172.16.200.2 via wan1. 
```


To verify the trap has been sent:


```txt
# diagnose debug application snmp -1  
# diagnose debug enable  
snmpd: queue is 2 entries long.  
snmpd: queueing trap 800800000000000@4295121097 (4295121097)  
snmpd: queue is 3 entries long.  
snmpd: dequeuing trap 800800000000000@4295121097 (4295121097)  
snmpd: sending to hosts: interface(1601)  
snmpd: attempting v1 trap: interface(1601)  
snmpd: trap from (172.16.200.1 -> 172.16.200.55)  
snmpd: trap send(172.16.200.1:162 -> 172.16.200.55:162) bytes sent=264 total=264  
snmpd: attempting v2c trap: interface(1601)  
snmpd: get : system.3.0 -> () -> 0  
snmpd: trap send(172.16.200.1:162 -> 172.16.200.55:162) bytes sent=288 total=288 
```

# Including zone information fields in logs

Source and destination zone fields can be enabled for logs to enhance scalability and efficiency in log management. This reduces the need to search logs by individual interfaces within zones. 

# CLI syntax

The srczone and dstzone fields can be enabled in logs using the following command: 

```txt
config log setting set zone-name {enable | disable} end 
```

# Example

The following example demonstrates configuring zone information in a firewall policy and enabling it so that this information is displayed in the logs. 

# To enable zone information fields in the logs:

1. Enable the inclusion of the zone fields in logs: 

```txt
config log setting set zone-name enable end 
```

2. Configure the zones: 

```txt
config system zone edit "zone-1" set interface "port1" "port15" next edit "zone-2" set interface "port2" "port16" next end 
```

3. Apply the zones in a firewall policy: 

```txt
config firewall policy  
edit 1  
set name "out"  
set srcintf "zone-1"  
set dstintf "zone-2"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set srcaddr6 "all"  
set dstaddr6 "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set av-profile "av"  
set logtraffic all  
set nat enable  
next  
end 
```

4. Review the traffic logs: 

```html
execute log display  
date=2025-05-29 time=11:51:21 eventtime=1748544681417779289 tz=-0700" logid="0000000013"  
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.22 srcport=45970  
srcintf="port1" srcintfrole="undefined" srczone="zone-1" dstip=172.16.200.44 dstport=22  
dstintf="port2" dstintfrole="undefined" dstzone="zone-2" srccountry="Reserved" 
```

dstcountry="Reserved" sessionid=2754 proto ${ } = 6$ action $=$ "close" policyid $^ { = 1 }$ policytype $^ { \prime = }$ "policy" poluuid $=$ "e12d3e48-3cb4-51f0-3e20-28d63a9401de" policyname $=$ "out" service $=$ "SSH" trandisp $=$ "snat" transip=172.16.200.2 transport=45970 appcat $=$ "unscanned" duration $^ { = 4 }$ sentbyte=2621 rcvdbyte=2437 sentpkt $= \mathtt { 1 7 }$ rcvdpkt $= \mathtt { 1 4 }$ 

date=2025-05-29 time=11:52:15 eventtime $^ { \ast = }$ 1748544734697773392 tz $\mathbf { \equiv }$ "-0700" logid="0000000013" type="traffic" subtype $=$ "forward" level $\mathbf { \Psi } _ { \cdot } =$ "notice" vd="vdom1" srcip=10.1.100.22 srcport=35680 srcintf="port1" srcintfrole="undefined" srczone="zone-1" dstip=172.16.200.55 dstport $\mathtt { \_ 8 0 }$ dstintf="port2" dstintfrole="undefined" dstzone $^ { 1 = }$ "zone-2" srccountry="Reserved" dstcountry="Reserved" sessioni $\mathtt { d } = 2 7 5 6$ proto ${ } = 6$ action $=$ "close" policyid $^ { = 1 }$ policytype $=$ "policy" poluuid $=$ "e12d3e48-3cb4-51f0-3e20-28d63a9401de" policyname $=$ "out" service $^ { \ast = }$ "HTTP" trandisp="snat" transip=172.16.200.2 transport $\mathtt { \Lambda } = 3 5 6 8 \theta$ appcat $=$ "unscanned" duration $= 3 0$ sentbyte $^ { \prime = 1 7 3 2 }$ rcvdbyt $\scriptstyle \mathtt  \mathtt  \mathtt  \mathtt  \mathtt  \mathtt  \mathtt \mathtt  \mathtt \mathtt  \mathtt \mathtt  \mathtt \mathtt  \mathtt \mathtt \mathtt  \mathtt \mathtt \mathtt  \mathtt \mathtt \mathtt  \mathtt \mathtt \mathtt \mathtt  \mathtt \mathtt \mathtt \mathtt \mathtt  \mathtt \mathtt \mathtt \mathtt \mathtt  \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt  \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt  \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt  \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt  \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt  \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \Lambda \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \{ \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \delta \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \delta \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \delta \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \delta \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \delta \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \delta \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \delta \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \delta \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \delta \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \delta \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \delta \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \delta \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \delta \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \delta \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \delta \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \delta \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \delta \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \delta \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \delta \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt \mathtt$ sentpkt $= 3 0$ rcvdpkt $^ { = 8 }$ utmaction $=$ "block" countav $^ { = 1 }$ crscore $\mathtt { \Omega } = 5 \mathtt { \Omega }$ craction $^ { \circ 2 }$ utmref=65528-28 

# 5. Review the UTM logs:

#execute log display date=2025-05-29 time=11:51:45 eventtime $^ { \ast = }$ 1748544704623697175 tz="-0700" logid="0211008192" type $^ { \ast = }$ "utm" subtype $=$ "virus" eventtype $^ { \ast = }$ "infected" level="warning" vd $=$ "vdom1" policyid=1 poluuid="e12d3e48-3cb4-51f0-3e20-28d63a9401de" policytype $=$ "policy" msg $=$ "File is infected." action="blocked" service $^ { \ast = }$ "HTTP" sessionid=2756 srcip=10.1.100.22 dstip=172.16.200.55 srcport=35680 dstport $\mathtt { \_ 8 0 }$ srccountry $=$ "Reserved" dstcountry="Reserved" srcintf="port1" srcintfrole $=$ "undefined" srczone="zone-1" dstintf="port2" dstintfrole $=$ "undefined" dstzone="zone-2" srcuuid="85bf1200-90ae-51ef-7a00-759244bb35e4" dstuuid="85bf1200-90ae-51ef-7a00-759244bb35e4" proto ${ \boldsymbol { \mathbf { \mathit { \sigma } } } } _ { = 6 }$ direction $=$ "incoming" filename $=$ "eicar.com" checksum $=$ "6851cf3c" quarskip="No-skip" virus $=$ "EICAR_TEST_FILE" viruscat $=$ "Virus" dtype="av-engine" itype $^ { \ast = }$ "infected" ref="https://fortiguard.com/encyclopedia/virus/2172" virusid=2172 url $\mathbf { \Psi } _ { \cdot } =$ "http://172.16.200.55/virus/eicar.com" profile="av" agent="curl/7.68.0" httpmethod $=$ "GET" analyticscksum $\mid =$ "275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f" analyticssubmit $=$ "false" crscore $\mathtt { \Omega } = 5 \mathtt { \Omega }$ craction $^ { = 2 }$ crlevel="critical" 

# 6. Review the interface cache for zone information:

# diagnose test application miglogd 18 Network interface cache (version ${ = } 6$ ): $I D = 5 \theta$ , name=fortilink, phy=, role $=$ undefined, vfi ${ \sf d } = \theta$ type $^ { = 2 }$ detail ${ \tt = } \theta$ $\mathtt { I D } { = } 4$ , name=ha, phy $=$ , role $=$ undefined, vfid ${ } = 0$ type ${ } = 0$ detai $\therefore \angle 1 = 9$ $I D = 4 0$ , name=l2t.root, phy $\mathbf { \equiv } =$ , role $=$ undefined, vfid ${ } = 0$ type $^ { = 3 }$ detail ${ \tt = } \theta$ $I D { = } 4 4$ , name=l2t.vdom1, phy $=$ , role $=$ undefined, vfid $^ { = 1 }$ type $^ { = 3 }$ detail ${ } = 0$ $I D = 4 8$ , name=l2t.vdom2, phy $=$ , role $=$ undefined, vfid $^ { = 2 }$ type $^ { = 3 }$ detail ${ \tt = } \theta$ $I D = 3$ , name $=$ mgmt, phy=, role $^ { 1 = }$ lan, vfid=1 type ${ \boldsymbol { \mathbf { \mathit { \sigma } } } } = \theta $ detai $\mathtt { \Pi } = \mathtt { \partial } \mathtt { \partial }$ $I D = 3 7$ , name $=$ modem, phy $=$ , role $=$ undefined, vfid=0 type ${ } = 0$ detail ${ \tt = } \theta$ $I D = 3 9$ , name $=$ naf.root, phy $\mathbf { \equiv } =$ , role $=$ undefined, vfid ${ } = 0$ type $^ { = 3 }$ detail ${ } = 0$ $I D = 4 3$ , name $=$ naf.vdom1, phy $=$ , role $=$ undefined, vfid $^ { = 1 }$ type $^ { = 3 }$ detail ${ } = 0$ $\mathtt { I D } { = } 4 7$ , name $=$ naf.vdom2, phy $=$ , role $=$ undefined, vfid $^ { = 2 }$ type $^ { = 3 }$ detail ${ \tt = } \theta$ $I D = 3 5$ , name $=$ npu0_vlink0, phy=, role $^ { \ast = }$ undefined, vfid ${ } = 0$ type ${ } = 0$ detail ${ } = 0$ $I D = 3 6$ , name $=$ npu0_vlink1, phy $^ { \prime } =$ , role $^ { \ast = }$ undefined, vfid ${ } = 0$ type ${ } = 0$ detail ${ } = 0$ $\mathbf { T D } { = } 7$ , name=port1, phy=, role $=$ undefined, vfid=1 type $\mathtt { \mathtt { = } } \mathtt { \mathtt { 0 } }$ detail $\mathtt { \mathtt { = } } \mathtt { \mathtt { 0 } }$ , zone-name: zone-1, zone_id:1, zone:zone-1 $\tt I D = 8$ , name=port2, phy=, role $^ { 1 = }$ undefined, vfid=1 type $\mathtt { \mathtt { = } } \mathtt { \mathtt { 0 } }$ detail $\mathtt { \mathtt { = } } \mathtt { \mathtt { 0 } }$ , zone-name: zone-2, zone_id:2, zone:zone-2 

```txt
ID=9, name=port3, phy=, role=undefined, vfid=0 type=0 detail=0  
ID=10, name=port4, phy=, role=undefined, vfid=0 type=0 detail=0  
ID=11, name=port5, phy=, role=undefined, vfid=2 type=0 detail=0  
ID=12, name=port6, phy=, role=undefined, vfid=0 type=0 detail=0  
ID=13, name=port7, phy=, role=undefined, vfid=0 type=0 detail=0  
ID=14, name=port8, phy=, role=undefined, vfid=0 type=0 detail=0  
ID=15, name=port9, phy=, role=undefined, vfid=0 type=0 detail=0  
ID=16, name=port10, phy=, role=undefined, vfid=0 type=0 detail=0  
ID=17, name=port11, phy=, role=undefined, vfid=0 type=0 detail=0  
ID=18, name=port12, phy=, role=undefined, vfid=0 type=0 detail=0  
ID=19, name=port13, phy=, role=undefined, vfid=0 type=0 detail=0  
ID=20, name=port14, phy=, role=undefined, vfid=0 type=0 detail=0  
ID=21, name=port15, phy=, role=undefined, vfid=1 type=0 detail=0, zone-name: zone-1, zone_id:1, zone:zone-1  
ID=22, name=port16, phy=, role=undefined, vfid=1 type=0 detail=0, zone-name: zone-2, zone_id:2, zone:zone-2 
```

# Local in and local out logging

Traffic generated by the FortiGate (local out) or traffic destined for the FortiGate (local in) is not handled by the same policies as forward traffic (traffic that is intended to pass through the FortiGate). 

While forward traffic is handled by the policies found in firewall policies, local in traffic is controlled using interface configuration, such as enabling or disabling Administrative access traffic (HTTPS, PING, SSH, and so on), as well as the local in policy. By default, local in policies exist to allow traffic enabled by interface settings and FortiGate services such as IPsec and central management. See Firewall policy on page 1686 and Local-in policy on page 1729. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/769acadc-a9f1-40af-bb1f-a7d37bbcdc2e/f1551e73b241cd211b27676429fb83275cc4186a764de838c87122398e3a5638.jpg)


Default local in policies do not have a policy ID and their logs will show policyid $\mathtt { \Pi } = \mathtt { \mathtt { 0 } }$ . This is not the same as the forward traffic firewall policies, where policyid ${ } = 0$ is the implicit deny. 

User-defined local in policies will include a policy ID. 

Local out logs are not filtered by the FortiGate and by default rely on routing table lookups to determine the egress interface that is used to initiate the connection. See Local out traffic on page 1380. 

To enable local traffic logging and to review a sample local traffic log, see Traffic Logs $>$ Local Traffic on page 4491. 

# Logging local traffic per local-in policy

Starting in 7.6.0, local traffic logging can be configured for each local-in policy. This enables more precise and targeted logging by focusing on specific local-in policies that are most relevant to your needs. 

Logging can be configured per local-in policy in the Log & Report $>$ Log Settings page or by using the following commands: 

```txt
config log setting set local-in-policy-log {enable | disable}   
end   
config firewall1local-in-policy edit id> set logtraffic{enable| disable} next   
end   
config firewall1local-in-policy6 edit id> set logtraffic{enable| disable} next   
end 
```

For more information, see Logging local traffic per local-in policy on page 1739. 

# Sample logs by log type

This topic provides a sample raw log for each subtype and the configuration requirements. 

# Traffic Logs $>$ Forward Traffic

# Log configuration requirements

```txt
config firewall policy edit 1 set srcintf"port12" set dstintf"port11" set srcaddr"all" set dstaddr"all" set action accept set schedule"always" set service "ALL" set utm-status enable set logtraffic all set application-list "g-default" set ssl-ssh-profile "certificate-inspection" set nat enable next end 
```

# Sample log

```html
date=2019-05-10 time=11:37:47 logid="0000000013" type="traffic" subtype="forward" level="notice"  
vd="vdom1" eventtime=1557513467369913239 srcip=10.1.100.11 srcport=58012 srcintf="port12"  
srcintfrole="undefined" dstip=23.59.154.35 dstport=80 dstintf="port11" dstintfrole="undefined" 
```

```txt
srcuuid="ae28f494-5735-51e9-f247-d1d2ce663f4b" dstuuid="ae28f494-5735-51e9-f247-d1d2ce663f4b"  
poluuid="ccb269e0-5735-51e9-a218-a397dd08b7eb" sessionid=105048 proto=6 action="close" policyid=1  
policvtype="policy" service="HTTP" dstcountry="Canada" srccountry="Reserved" trandisp="snat"  
transip=172.16.200.2 transport=58012 appid=34050 app="HTTP.BROWSER_Firefox" appcat="Web Client"  
apprisk="elevated" applist="g-default" duration=116 sentbyte=1188 rcvbyte=1224 sentpkt=17  
rcvdpkt=16 utmaction="allow" countapp=1 osname="Ubuntu" mastersrcmac="a2:e9:00:ec:40:01"  
srcmac="a2:e9:00:ec:40:01" srcserver=0 utmref=65500-742 
```

# Traffic Logs $>$ Local Traffic

# Log configuration requirements

```txt
config log setting set local-in-allow enable set local-in-deny-unicast enable set local-in-deny-broadcast enable set local-out enable   
end 
```

# Sample log

```html
date=2019-05-10 time=11:50:48 logid="0001000014" type="traffic" subtype="local" level="notice" vd="vdom1" eventtime=1557514248379911176 srcip=172.16.200.254 srcport=62024 srcintf="port11" srcintfrole="undefined" dstip=172.16.200.2 dstport=443 dstintf="vdom1" dstintfrole="undefined" sessionid=107478 proto=6 action="server-rst" policyid=0 policytype="local-in-policy" service="HTTPS" dstcountry="Reserved" srccountry="Reserved" trandisp="noop" app="Web Management (HTTPS)" duration=5 sentbyte=1247 rcvbyte=1719 sentpkt=5 rcvdpkt=6 appcat="unscanned" 
```

# Traffic Logs $>$ Multicast Traffic

# Log configuration requirements

```txt
config firewallmulticast-policy edit1 setdstaddr230-1-0-0 setdstintfport3 setsrcaddr172-16-200-0 set srcintfport25 setactionaccept set logtraffic all next   
end 
```

```txt
config system setting set multicast-forward enable end 
```

# Sample log

```txt
date=2019-03-31 time=06:42:54 logid="0002000012" type="traffic" subtype="multicast" level="notice"  
vd="vdom1" eventtime=1554039772 srcip=172.16.200.55 srcport=60660 srcintf="port25"  
srcintfrole="undefined" dstip=230.1.1.2 dstport=7878 dstintf="port3" dstintfrole="undefined"  
sessionid=1162 proto=17 action="accept" policyid=1 policytype="multicast-policy"  
service="udp/7878" dstcountry="Reserved" srccountry="Reserved" trandisp="noop" duration=22  
sentbyte=5940 rcvbyte=0 sentpkt=11 rcvpkt=0 appcat="unscanned" 
```

# Traffic Logs $>$ Sniffer Traffic

# Log configuration requirements

```txt
config firewallsniffer edit3 set logtraffic all setinterface"port1" setips-sensor-status enable setips-sensor"sniffer-profile" next end 
```

# Sample log

```txt
date=2019-05-10 time=14:18:54 logid="0004000017" type="traffic" subtype="sniffer" level="notice"  
vd="root" eventtime=1557523134021045897 srcip=208.91.114.4 srcport=50463 srcintf="port1"  
srcintfrole="undefined" dstip=104.80.88.154 dstport=443 dstintf="port1" dstintfrole="undefined"  
sessionid=2193276 proto=6 action="accept" policyid=3 policytype="sniffer" service="HTTPS"  
dstcountry="United States" srccountry="Canada" trandisp="sat" transip=0.0.0.0 transport=0  
duration=10 sentbyte=0 rcvbyte=0 sentpkt=0 rcvpkt=0 appcat="unscanned" utmaction="allow"  
countips=1 crscore=5 craction=32768 sentdelta=0 rcvdelta=0 utmref=65162-7772 
```

```txt
config system global set log-uuid-address enable end 
```

```txt
config firewall sniffer edit 1 set logtraffic all set ipv6 enable set interface "port3" set ip-threatfeed-status enable set ip-threatfeed "g-source" next end 
```

# Sample log

```ini
1: date=2021-01-26 time=15:51:37 eventtime=1611705097880421908 tz=-0800" logid="0004000017"
type="traffic" subtype="sniffer" level="notice" vd="vd1" srcip=10.1.100.12 srcport=34604
srcintf="port3" srcintfrole="undefined" dstip=172.16.200.55 dstport=80 dstintf="port3"
dstintfrole="undefined" srcthreatfeed="g-source" srccountry="Reserved" dstcountry="Reserved"
sessionid=30384 proto=6 action="accept" policyid=1 policytype="sniffer" service="HTTP"
trandisp="snat" transip=0.0.0.0 transport=0 duration=0 sentbyte=0 rcvbyte=0 sentpkt=0 rcvpkt=0
appcat="unscanned" 
```

# Event Logs $>$ SD-WAN Events

# Log configuration requirements

```txt
config log eventfilter set event enable set sdwan enable end 
```

# Sample log

```html
date=2020-03-29 time=16:41:30 logid="0113022923" type="event" subtype="sdwan" level="notice"  
vd="root" eventtime=1585525290513555981 tz=-0700" logdesc="Virtual WAN Link status"  
eventtype="Health Check" healthcheck="ping1" slatargetid=1 oldvalue="1" newvalue="2" msg="Number of pass member changed." 
```

```html
date=2020-03-29 time=16:51:27 logid="0113022925" type="event" subtype="sdwan" level="notice" vd="root" eventtime=1585525888177637570 tz=-0700" logdesc="Virtual WAN Link SLA information" eventtype="SLA" healthcheck="ping1" slatargetid=1 interface="R150" status="up" latency="0.013" jitter="0.001" packetloss="100.000%" inbandwidth="0kbps" outbandwidth="0kbps" bibandwidth="0kbps" slamap="0x0" metric="packetloss" msg="Health Check SLA status. SLA failed due to being over the performance metric threshold." 
```

# Event Logs $>$ System Events

# Log configuration requirements

```txt
config log eventfilter set event enable set system enable end 
```

# Sample log

```html
date=2019-05-13 time=11:20:54 logid="0100032001" type="event" subtype="system" level="information"  
vd="vdom1" eventtime=1557771654587081441 logdesc="Admin login successful" sn="1557771654"  
user="admin" ui="ssh(172.16.200.254)" method="ssh" srcip=172.16.200.254 dstip=172.16.200.2 
```

```txt
action="login" status="success" reason="none" profile="super_admin" msg="Administrator admin logged in successfully from ssh(172.16.200.254)" 
```

# Event Logs $>$ Router Events


Log configuration requirements


```txt
config log eventfilter set event enable set router enable end 
```

```txt
config router bgp set log-neighbour-changes enable end 
```

```txt
config router ospf set log-neighbor-changes enable end 
```


Sample log


```html
date=2019-05-13 time=14:12:26 logid="0103020301" type="event" subtype="router" level="warning"  
vd="root" eventtime=1557781946677737955 logdesc="Routing log" msg="OSPF: RECV[Hello]: From 31.1.1.1 via port9:172.16.200.1: Invalid Area ID 0.0.0.0" 
```

# Event Logs $>$ VPN Events


Log configuration requirements


```txt
config log eventfilter set event enable set vpn enable end 
```


Sample log


```html
date=2019-05-13 time=14:21:42 logid="0101037127" type="event" subtype="vpn" level="notice"  
vd="root" eventtime=1557782502722231889 logdesc="Progress IPsec phase 1" msg="progress IPsec phase 1" action="negotiate" remip=50.1.1.101 locip=50.1.1.100 remport=500 locport=500 outintf="port14"  
cookies="9091f4d4837ea71c/000000000000000" user="N/A" group="N/A" xauthuser="N/A"  
xauthgroup="N/A" assignip=N/A vpn tunnel="test" status="success" init="local" mode="main"  
dir="outbound" stage=1 role="initiator" result="OK" 
```

# Event Logs $>$ User Events

# Log configuration requirements

```txt
config log eventfilter set event enable set user enable end 
```

# Sample log

```batch
date=2019-05-13 time=15:55:56 logid="0102043008" type="event" subtype="user" level="notice"
vd="root" eventtime=1557788156913809277 logdesc="Authentication success" srcip=10.1.100.11
dstip=172.16.200.55 policyid=1 interface="port10" user="bob" group="local-group1"
authproto="TELNET(10.1.100.11)" action="authentication" status="success" reason="N/A" msg="User
bob succeeded in authentication" 
```

# Event Logs $>$ Endpoint Events

# Log configuration requirements

```txt
config log eventfilter set event enable set endpoint enable end 
```

# Sample log

```txt
date=2019-05-14 time=08:32:13 logid="0107045057" type="event" subtype="endpoint"  
level="information" vd="root" eventtime=1557847933900764210 logdesc="FortiClient connection added"  
action="add" status="success" license_limit="unlimited" used_for_type=4 connection_type="sslvpn"  
count=1 user="skubas" ip=172.18.64.250 name="VAN-200957-PC"  
fctuid="52C66FE08F724FE0B116DAD5062C96CD" msg="Add a FortiClient Connection." 
```

```txt
date=2019-05-14 time=08:19:38 logid="0107045058" type="event" subtype="endpoint" level="information" vd="root" eventtime=1557847179037488154 logdesc="FortiClient connection closed" action="close" status="success" license_limit="unlimited" used_for_type=5 connection_type="sslvpn" count=1 user="skubas" ip=172.18.64.250 name="VAN-200957-PC" fctuid="52C66FE08F724FE0B116DAD5062C96CD" msg="Close a FortiClient Connection." 
```

# Event Logs $>$ HA Events

# Log configuration requirements

```txt
config log eventfilter set event enable 
```

```txt
setha enable end 
```

# Sample log

```html
date=2019-05-10 time=09:53:18 logid="0108037894" type="event" subtype="ha" level="critical" vd="root" eventtime=1557507199208575235 logdesc="Virtual cluster member joined" msg="Virtual cluster detected member join" vcluster=1 ha_group=0 sn="FG2K5E3916900286" 
```

# Event Logs $>$ Security Rating Events

# Log configuration requirements

```txt
config log eventfilter set event enable set security-rating enable end 
```

# Sample log

```html
date=2019-05-13 time=14:40:59 logid="0110052000" type="event" subtype="security-rating" level="notice" vd="root" eventtime=1557783659536252389 logdesc="Security Rating summary" auditid=1557783648 audittime=1557783659 auditscore="5.0" criticalcount=1 highcount=6 mediumcount=8 lowcount=0 passedcount=38 
```

# Event Logs $>$ WAN Opt & Cache Events

# Log configuration requirements

```txt
config log eventfilter set event enable set wan-opt enable end 
```

# Sample log

```html
date=2019-05-14 time=09:37:46 logid="0105048039" type="event" subtype="wad" level="error"  
vd="root" eventtime=1557851867382676560 logdesc="SSL fatal alert sent" session_id=0 policyid=0  
srcip=0.0.0.0 srcport=0 dstip=208.91.113.83 dstport=636 action="send" alert="2" desc="certificate unknown" msg="SSL Alert sent" 
```

```txt
date=2019-05-10 time=15:48:31 logid="0105048038" type="event" subtype="wad" level="error"  
vd="root" eventtime=1557528511221374615 logdesc="SSL Fatal Alert received" session_id=5f88ddd1  
policyid=0 srcip=172.18.70.15 srcport=59880 dstip=91.189.89.223 dstport=443 action="receive"  
alert="2" desc="unknown ca" msg="SSL Alert received" 
```

# Event Logs $>$ Wireless


Log configuration requirements


```txt
config log eventfilter set event enable set wireless-activity enable end 
```

```txt
config wireless-controller log set status enable end 
```

# Sample log

```html
date=2019-05-13 time=11:30:08 logid="0104043568" type="event" subtype="wireless" level="warning" vd="vdom1" eventtime=1557772208134721423 logdesc="Fake AP on air" ssid="fortinet" bssid="90:6c:ac:89:e1:fa" aptype=0 rate=130 radioband="802.11n" channel=6 action="fake-ap-on-air" manuf="Fortinet, Inc." security="WPA2 Personal" encryption="AES" signal=-93 noise=-95 live=353938 age=505 onwire="no" detectionmethod="N/A" stamac="N/A" apscan="N/A" sndetected="N/A" radioiddetected=0 stacount=0 snclosest="FP320C3X17001909" radioidclosest=0 apstatus=0 msg="Fake AP On-air fortinet 90:6c:ac:89:e1:fa chan 6 live 353938 age 505" 
```

# Event Logs $>$ SDN Connector


Log configuration requirements


```txt
config log eventfilter set event enable set connector enable end 
```

# Sample log

```html
date=2019-05-13 time=16:09:43 logid="0112053200" type="event" subtype="connector" level="information" vd="root" eventtime=1557788982 logdesc="IP address added"cfgobj="aws1" action="object-add" addr="54.210.36.196" cldobjid="i-0fe5a1ef16bb94796" netid="vpc-97e81cee" msg="connector object discovered in addr-object aws1, 54.210.36.196" 
```

```html
date=2019-05-13 time=16:09:43 logid="0112053201" type="event" subtype="connector" level="information" vd="root" eventtime=1557788982 logdesc="IP address removed"cfgobj="aws1" action="object-remove" addr="172.31.31.101" cldobjid="i-0fe5a1ef16bb94796" netid="vpc-97e81cee" msg="connector object removed in addr-obj aws1, 172.31.31.101" 
```

# Event Logs > FortiExtender Events

# Log configuration requirements

```txt
config log eventfilter set event enable set fortiextender enable end 
```

# Sample log

```txt
date=2019-02-20 time=09:57:22 logid="0111046400" type="event" subtype="fortiEXTender" level="notice" vd="root" eventtime=1550685442 logdesc="FortiEXTender system activity" action="FortiEXTender Authorized" msg="ext SN:FX04DN4N16002352 authorized" 
```

```batch
date=2019-02-20 time=09:51:42 logid="0111046401" type="event" subtype="fortiextension" level="notice" vd="root" eventtime=1550685102 logdesc="FortiExtension controller activity" sn="FX04DN4N16002352" ip=11.11.11.2 action="ext session-deauthed" msg="ext SN:FX04DN4N16002352 deauthorized" 
```

```txt
date=2019-02-20 time=10:02:26 logid="0111046409" type="event" subtype="fortiextender" level="information" vd="root" eventtime=1550685746 logdesc="Remote FortiExtender info activity" sn="FX04DN4N16002352" ip=11.11.11.2 action="Cellular Connected" imei="359376060442770" imsi="302720502331361" iccid="89302720403038146410" phonenumber="+16045067526" carrier="Rogers" plan="Rogers-plan" apn="N/A" service="LTE" msg="FX04DN4N16002352" STATE: sim with imsi:302720502331361 in slot:2 on carrier:Rogers connected" 
```

```html
date=2019-02-20 time=10:33:57 logid="0111046407" type="event" subtype="fortiextender" level="warning" vd="root" eventtime=1550687636 logdesc="Remote FortiExtender warning activity" sn="FX04DN4N16002352" ip=11.11.11.2 action="Cellular Disconnected" imei="359376060442770" ims i=N/A" iccid="N/A" phonenumber="N/A" carrier="N/A" plan="N/A" apn="N/A" service="LTE" msg="FX04DN4N16002352 STATE: sim with ims: in slot:2 on carrier:N/A disconnected" 
```

```html
date=2019-02-20 time=10:02:24 logid="0111046409" type="event" subtype="fortiextender" level="information" vd="root" eventtime=1550685744 logdesc="Remote FortiExtender info activity" sn="FX04DN4N16002352" ip=11.11.11.2 action="Cellular Connecting" imei="359376060442770" imsi="302720502331361" iccid="89302720403038146410" phonenumber="+16045067526" carrier="Rogers" plan="Rogers-plan" apn="N/A" service="N/A" msg="FX04DN4N16002352" STATE: sim with imsi:302720502331361 in slot:2 on carrier:Rogers connecting 
```

```html
date=2019-02-20 time=10:47:19 logid="0111046407" type="event" subtype="fortiextender"
level="warning" vd="root" eventtime=1550688438 logdesc="Remote FortiExtender warning activity"
sn="FX04DN4N16002352" ip=11.11.11.2 action="SIM Change" imei="N/A" slot=2 msg="FX04DN4N16002352"
SIM: SIM2 is inserted" 
```

```txt
date=2019-02-20 time=10:57:50 logid="0111046407" type="event" subtype="fortiEXTender"
level="warning" vd="root" eventtime=1550689069 logdesc="Remote FortiExtender warning activity"
sn="FX04DN4N16002352" ip=11.11.11.2 action="SIM Change" imei="359376060442770" slot=1
msg="FX04DN4N16002352 SIM: SIM2 is plucked out" 
```

```txt
date=2019-02-20 time=12:02:24 logid="0111046407" type="event" subtype="fortiextender"
level="warning" vd="root" eventtime=1550692942 logdesc="Remote FortiExtender warning activity"
sn="FX04DN4N16002352" ip=11.11.11.2 action="SIM Switch" imei="359376060442770" reason="sim-switch"
can't take effect due to unavailability of 2 sim cards" msg="FX04DN4N16002352 SIM: sim-switch"
can't take effect due to unavailability of 2 sim cards" 
```

```javascript
date=2019-02-19 time=18:08:46 logid="0111046409" type="event" subtype="fortiextender" level="information" vd="root" eventtime=1550628524 logdesc="Remote FortiExtender info activity" sn="FX04DN4N16002352" ip=11.11.11.2 action="Cellular Signal Statistics" imei="359376060442770" imsi="302720502331361" iccid="89302720403038146410" phonenumber="+16045067526" carrier="Rogers" plan="Rogers-plan" service="LTE" sinr="7.0 dB" rsrvr=-89 dBm" rsrvq=-16 dB" signalstrength="92 dBm" rssi=-54" temperature="40 C" apn="N/A" msg="FX04DN4N16002352 INFO: LTE RSSI=-54dBm,RSRP=-89dBm,RSRQ=-16dB,SINR=7.0dB,BAND=B2,CELLID=061C700F,BW=15MHz,RXCH=1025,TXCH=19025,TAC=8AAC,TEMPERATURE=40 C" 
```

```txt
date=2019-02-19 time=18:09:46 logid="0111046409" type="event" subtype="fortiextender" level="information" vd="root" eventtime=1550628585 logdesc="Remote FortiExtender info activity" sn="FX04DN4N16002352" ip=11.11.11.2 action="Cellular Data Statistics" imei="359376060442770" ims="302720502331361" iccid="89302720403038146410" phonenumber="+16045067526" carrier="Rogers" plan="Rogers-plan" service="LTE" rcvbyte=7760 sentbyte=3315 msg="FX04DN4N16002352 INFO: SIM2 LTE, rx=7760, tx=3315, rx_diff=2538, tx_diff=567" 
```

# Event Logs $>$ FortiSwitch Events

# Log configuration requirements

```txt
config log eventfilter set event enable set switch-controller enable end 
```

# Sample log

```html
date=2020-09-28 time=15:37:02 eventtime=1601332622257714795 tz=-0700" logid="0114032695" type="event" subtype="switch-controller" level="notice" vd="vdom1" logdesc="FortiSwitch link" user="Fortilink" sn="S248EPTF18001384" name="S248EPTF18001384" msg="port51 Module re-initialized to recover from ERROR state." 
```

```html
date=2020-09-28 time=15:37:02 eventtime=1601332622255619520 tz=-0700" logid="0114032697" type="event" subtype="switch-controller" level="warning" vd="vdom1" logdesc="FortiSwitch switch" user="Fortilink" sn="S248EPTF18001384" name="S248EPTF18001384" msg="FortiLink: internal echo reply timed out" 
```

```txt
date=2020-09-28 time=15:37:01 eventtime=1601332621664809633 tz=-0700" logid="0114032605"
type="event" subtype="switch-controller" level="information" vd="vdom1" logdesc="Switch-Controler"
Tunnel Up" user="Switch-Controler" ui="cu_acd" sn="S248EPTF18001384" name="S248EPTF18001384"
msg="CAPWAP Tunnel Up (169.254.1.3)" 
```

```html
date=2020-09-28 time=15:36:59 eventtime=1601332619501461995 tz=-0700" logid="0114022904" type="event" subtype="switch-controller" level="notice" vd="vdom1" logdesc="CAPUTP session status notification" user="Switch-Controler" ui="cu_acd" sn="S248EPTF18001384" name="S248EPTF18001384" msg="S248EPTF18001384 Connected via session join" action="session-join" srcip=169.254.1.3 
```

```html
date=2020-09-28 time=15:36:26 eventtime=1601332560434649361 tz=-0700" logid="0114032601" type="event" subtype="switch-controller" level="information" vd="vdom1" logdesc="Switch-Controlled discovered" user="daemon_admin" ui="cmdbsvr" sn="S524DN4K16000116" name="S524DN4K16000116" msg="S524DN4K16000116 Discovered" 
```

```html
date=2020-09-28 time=15:36:26 eventtime=1601332560405228924 tz=-0700" logid="0114032601" type="event" subtype="switch-controller" level="information" vd="vdom1" logdesc="Switch-Controlled discovered" user="daemon_admin" ui="cmdbsvr" sn="S248EPTF18001827" name="S248EPTF18001827" msg="S248EPTF18001827 Discovered" 
```

```html
date=2020-09-28 time=15:36:26 eventtime=1601332560336851635 tz=-0700" logid="0114032601" type="event" subtype="switch-controller" level="information" vd="vdom1" logdesc="Switch-Controlled discovered" user="daemon_admin" ui="cmdbsvr" sn="S248EPTF18001384" name="S248EPTF18001384" msg="S248EPTF18001384 Discovered" 
```

# Event Logs $>$ REST API Events

# Log configuration requirements

```txt
config log setting set rest-api-set enable set rest-api-get enable end 
```

# Sample log

```shell
date=2022-02-02 time=15:52:09 eventtime=1643845930263415066 tz=-0800" logid="0116047301"
type="event" subtype="rest-api" level="information" vd="root" logdesc="REST API request success"
user="admin" ui="GUI(192.168.1.69)" method="GET" path="systemusb-log" status="200"
url="/api/v2/monitor/system/usb-log?vdom=root" 
```

```txt
date=2022-02-02 time=15:52:06 eventtime=1643845926774931021 tz=-0800" logid="0116047301"
type="event" subtype="rest-api" level="information" vd="root" logdesc="REST API request success"
user="admin" ui="GUI(192.168.1.69)" method="GET" path="license.status" status="200"
url="/api/v2/monitor/license/status?vdom=root" 
```

```txt
date=2022-02-02 time=15:52:06 eventtime=1643845926764579729 tz=-0800" logid="0116047301"
type="event" subtype="rest-api" level="information" vd="root" logdesc="REST API request success"
user="admin" ui="GUI(192.168.1.69)" method="GET" path="log.fortianalyzer.setting" status="200"
url="/api/v2/cmdb/log.fortianalyzer/setting?vdom=root" 
```

```html
date=2022-02-02 time=15:52:06 eventtime=1643845926762372766 tz=-0800" logid="0116047301" type="event" subtype="rest-api" level="information" vd="root" logdesc="REST API request success" 
```