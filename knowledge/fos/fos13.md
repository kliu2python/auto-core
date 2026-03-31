# To run a sniffer trace on the primary unit to view the traffic flow:

# diagnose sniffer packet any 'net 169.254.0.0/24' 4 0 l 

# Unicast HA heartbeat

In virtual machine (VM) and cloud environments that do not support heartbeat communication with Layer 2 Ethernet frames (see HA heartbeat interface on page 3591), you can set up a Layer 3 unicast HA heartbeat when configuring HA. This consists of enabling the feature and adding a peer IP address. The peer IP address is the IP address of the HA heartbeat interface of the other FortiGate VM in the HA cluster. 

Unicast HA is only supported between two FortiGate VMs in active-passive (A-P) mode. The heartbeat interfaces must be connected to the same network, and the IP addresses must be added to these interfaces. 

In the following example, unicast HA heartbeat is enabled over the port3 interface. 

# To enable unicast HA heartbeat in the GUI:

1. Go to System $> H A$ . 

2. Enable Unicast Heartbeat and enter the Peer IP, such as 172.30.3.12. 

3. Click OK. 

# To enable unicast HA heartbeat in the CLI:

```txt
config system ha  
set hbdev port3 50  
set unicast-hb enable  
set unicast-hb-peerip 172.30.3.12  
end 
```

# HA active-passive cluster setup

An HA Active-Passive (A-P) cluster can be set up using the GUI or CLI. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/482d6e73bcbe90ccf470632568529c88569b68a3116d27d76c2504333eb9a8ca.jpg)


FortiGate A-P HA cluster supports sharing a single FortiGuard service license for both cluster units. See Single FortiGuard license for FortiGate A-P HA cluster on page 3604. 

This example uses the following network topology: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/35d177dbf9bb9515dbfd074b8c8c8ff045681467e11169288cd310cef8cf5d40.jpg)


# To set up an HA A-P cluster using the GUI:

1. Make all the necessary connections as shown in the topology diagram. 

2. Log into one of the FortiGates. 

3. Go to System $> H A$ and set the following options: 

<table><tr><td>Mode</td><td>Active-Passive</td></tr><tr><td>Device priority</td><td>128 or higher</td></tr><tr><td>Group ID</td><td>1</td></tr><tr><td></td><td>The group ID must be the same in all HA members in order to form a cluster. The group ID can impact the definition of the virtual MAC addresses of interfaces. See Determining VMAC addresses for more details.</td></tr><tr><td>Group name</td><td>Example_cluster</td></tr><tr><td>Password</td><td>**********</td></tr><tr><td>Heartbeat interfaces</td><td>ha1 and ha2</td></tr></table>

Except for the device priority, these settings must be the same on all FortiGates in the cluster. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/141151a4ce1366014d3a06bea537fde289d44e80038ae175759b5bcd76512b76.jpg)


4. Leave the remaining settings as their default values. They can be changed after the cluster is in operation. 

5. Click OK. 

The FortiGate negotiates to establish an HA cluster. Connectivity with the FortiGate may be temporarily lost as the HA cluster negotiates and the FGCP changes the MAC addresses of the FortiGate's interfaces. 

6. Factory reset the other FortiGate that will be in the cluster, configure GUI access, then repeat steps 1 to 5, omitting setting the device priority, to join the cluster. 

# To set up an HA A-P cluster using the CLI:

1. Make all the necessary connections as shown in the topology diagram. 

2. Log into one of the FortiGates. 

3. Change the hostname of the FortiGate: 

```txt
config system global set hostname Example1_host end 
```

Changing the host name makes it easier to identify individual cluster units in the cluster operations. 

4. Enable HA: 

```txt
config system ha
set mode a-p
set group-id 1
set group-name Example_cluster 
```

```batch
set password \*\*\*\*\*\* set hbdev ha1 10 ha2 20 end 
```

5. Leave the remaining settings as their default values. They can be changed after the cluster is in operation. 

6. Repeat steps 1 to 5 on the other FortiGate devices to join the cluster, giving each device a unique hostname. 

# Single FortiGuard license for FortiGate A-P HA cluster

FortiGate A-P HA cluster supports sharing a single FortiGuard service license for both cluster units for the following models: 

l 40F and variants 

l 60F and variants 

l 70F and variants 

l 80F and variants 

l 100F and variants 

When a customer purchases two units with the HA SKU (such as 2 x FG-40F-HA), they can further purchase a single order of the following subscriptions: 

l Enterprise Protection 

l Unified Threat Protection (UTP) 

l Advanced Threat Protection (ATP) 

The two FortiGate serial numbers will be associated together on FortiCare to create one virtual serial number (vSN). If multiple pairs of devices are ordered, each pair will be together in its own box to help identify the associated devices. The aforementioned services will then be registered to the vSN. A la carte SKUs are not supported, and cannot be registered to the vSN. 

Deploying the FortiGates in HA to support vSN requires two steps: 

1. Register the FortiGate and associated service contract 

2. Provision the FortiGate HA configurations either through FortiGate Cloud or manually 

For information about RMAing the HA cluster, see Replacing a failed cluster unit on page 3608. 

# To register the FortiGates and associated contract:

1. Log in to the FortiCloud support portal. 

2. In the Dashboard, click Register Now to register a device and contract. 

3. In the Registration field, enter the one of the FortiGate's serial numbers. Do not enter the service contract registration code, license certificate number, or asset transfer token. 

4. Set the end user type, then click Next. 

5. Enter the FortiCloud key from the FortiGate in the FortiCloud Key field, and the Registration Code from the service entitlement document in the Contract field. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/e47fcc2e70cc8b1bf8526921b57fbc128bc6d478beddb4653f9869d354d6eee9.jpg)


6. Configure the remaining settings as needed then click Next. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/91178d509f05b4e2680a0f5035b661e65e1ac7ea42ceaa8e6aab177068c165bc.jpg)


7. Check the HA vSN and the serial number of the second device, then click Next. 

8. Review the configuration, then click Done to complete the registration. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/95d75fe40e44747f32eb32caec63cf87c15cf028c86a184c75e5129fe9d9dc30.jpg)


The vSN is registered in Asset Management with service entitlement. The individual FortiGates cannot be managed. 

# To configure the FortiGates in HA using FortiGate Cloud:

1. In the FortiGate Cloud portal, provision the FortiGate: 

a. In the FortiCloud support portal, go to Services $>$ FortiGate Cloud to open the portal. 

b. Go to Assets $>$ Asset list and click Add FortiGate. 

c. Select the FortiGate vSN from the inventory table and click Provision $>$ Provision to FortiGate Cloud. 

2. Unpack the boxes and connect the HA interfaces back to back using the highest physical port number that is not a fabric port (portA and portB) as indicated: 

<table><tr><td>Model</td><td>HA interface</td></tr><tr><td>FortiGate 40F series</td><td>port3</td></tr><tr><td>FortiGate 60F series</td><td>port5</td></tr><tr><td>FortiGate 70F series</td><td>port4 and/or 5</td></tr><tr><td>FortiGate 80F series</td><td>port5 and/or 6</td></tr><tr><td>FortiGate 100F series</td><td>ha1 and/or ha2</td></tr></table>

Some models have 2 HA interfaces. In these cases, both interfaces will be provisioned by FortiGate Cloud as heartbeat interfaces, but one or both of the interfaces can be connected. It is recommended to connect 2 heartbeat interfaces whenever possible for redundancy. 

3. Connect the WAN interface to an upstream gateway that is providing DHCP service. 

4. Connect internal interfaces to an internal switch as required. 

5. Power on both FortiGates. 

Shortly after, the boxes will receive the vSN and their HA configuration from FortiGate Cloud, as follows: 

```txt
config system ha  
set group-id <id>  
set group-name <group-name>  
set mode a-p  
set password *****  
set hbdev <HA interface 1> <priority 1> [HA interface 2] [priority 2]  
set override disable  
set logical-sn enable  
end 
```

# To configure the FortiGates in HA manually using the CLI:

1. Unpack the two boxes, and connect to each unit through the CLI or the default management interface. 

2. Configure the following basic HA settings on each unit: 

```tcl
config system ha  
set mode a-p  
set group-id <id>  
set group-name <group-name>  
set password ***  
set hbdev <HA interface 1> <priority 1> [HA interface 2] [priority 2] 
```

```txt
set logical-sn enable end 
```

3. Connect the HA interfaces back to back using your preferred interfaces. 

4. Power on both FortiGates. 

Shortly after, the boxes will receive the vSN. 

# To verify the HA status and vSN (or Logical Serial) after the HA cluster registration is complete:

1. In the GUI, go to the System > HA page. 

2. In the CLI use these commands: 

get system ha status   
HA Health Status: OK   
Model: FortiGate-80F   
Mode: HA A-P   
Group Name: Branch1-HA   
Group ID: 100   
Debug: 0   
Cluster Uptime: 0 days 2h:33m:2s   
Cluster state change time: 2024-11-19 13:57:31   
Primary selected using: <2024/11/19 13:57:31> vcluster-1: FGT80FTK22023xxx is selected as the primary because its override priority is larger than peer member FGT80FTK20000xxx. <2024/11/19 11:26:06> vcluster-1: FGT80FTK22023xxx is selected as the primary because it's the only member in the cluster.   
ses_pickup: enable, ses_pickup_delay=disable   
override: enable   
Configuration Status: FGT80FTK22023xxx(updated 1 seconds ago): in-sync FGT80FTK22023xxx chksum dump: 0e 4c b5 56 80 be bf 20 8e e5 ad d5 59 ea 5d b3 FGT80FTK20000xxx(updated 0 seconds ago): out-of-sync FGT80FTK20000xxx chksum dump: d1 31 59 fc 0b 91 12 ca 92 69 62 d2 9f b7 a3 c3   
System Usage stats: FGT80FTK22023xxx(updated 1 seconds ago): sessions=18, average-cpu-user/nice/system/idle $= 0\% /0\% /0\% /100\%$ , memory $= 26\%$ FGT80FTK20000xxx(updated 0 seconds ago): sessions=4, average-cpu-user/nice/system/idle $= 6\% /0\% /6\% /87\%$ , memory $= 24\%$ HBDEV stats: FGT80FTK22023xxx(updated 1 seconds ago): internal3: physical/1000auto, up, rx-bytes/packets/dropped errors $= 1492065 / 22100 / 0 / 0$ . tx=20442845/47022/0/0 FGT80FTK20000xxx(updated 0 seconds ago): internal3: physical/1000auto, up, rx-bytes/packets/dropped/errors $= 24954361 / 57802 / 0 / 0$ . tx=1804396/27277/0/0   
number of member: 2   
80FASAAA , FGT80FTK22023xxx, HA cluster index = 0   
FGT-D , FGT80FTK20000xxx, HA cluster index = 1   
number of vcluster: 1   
vcluster 1: work 169.254.0.1   
Primary: FGT80FTK22023xxx, HA operating index $= 0$ 

```txt
Secondary: FGT80FTK20000xxx, HA operating index = 1  
Logical Serial Number: FGT80FHA24090xxx 
```

```txt
# diagnose system ha dump-by debug-zone  
HA information.  
ismanage_primary=1, manage_vd=root, ip=169.254.0.1, num=2, nvcluster=1, jiffies=938038.  
logical serial number is FGT80FHA24090xxx,  
local serial number is FGT80FTK22023xxx,  
member's serial number is FGT80FTK20000xxx 
```

3. Furthermore, the service contract will be associated with the vSN and can be viewed on the System > FortiGuard page. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/ce23a16e3be85588d5e0bbf1f133cec9b66ca9028d9be82d3d500872071cfade.jpg)


Do not change the HA mode from A-P to A-A when logical-sn is enabled. This will result in the FortiGate losing its vSN. Disabling logical-sn will also result in losing the vSN. As a result, service entitlements will no longer be registered to the HA cluster. 

# Replacing a failed cluster unit

This procedure describes how to safely remove a failed unit from a FortiGate HA cluster and integrate a replacement (or a repaired) unit. These steps ensure the cluster remains stable and the new unit does not inadvertently take over as the primary unit before it is ready. This process does not interrupt cluster operations unless network cabling changes are required to accommodate the new hardware. 

# Prerequisites for the replacement unit

The replacement or repaired unit must meet these strict criteria to successfully join the cluster: 

l Hardware consistency: You must maintain identical hardware configurations across all cluster members, including the same model, generation, RAM, and number of hard disks/SSDs. 

l Firmware build: The replacement must run the exact same firmware build as the active cluster. 

l Licensing: All units must have the same level of licensing. 

l Operating mode: The unit must be in the same mode (NAT or Transparent) as the cluster. 

l VDOM mode: The unit must be in single VDOM mode initially. 

l Certificates: You may install third-party certificates on the primary unit before forming the cluster; these will synchronize to the replacement unit once it joins. 

# Step 1: Prepare for removal (failover check)

Before physically disconnecting the failed unit, you must confirm the status of the cluster: 

l Check cluster health: Ensure the remaining unit is healthy and has taken over all traffic. 

l Manual failover: If the "failed" unit is still partially responsive or acting as the primary unit, manually trigger a failover (by adjusting HA priority or disconnecting its heartbeat interface) to ensure the healthy unit is the primary before you remove the hardware. This prevents traffic drops during the physical swap. 

l Physical disconnection: Once the healthy unit is confirmed as primary, disconnect the failed unit from both the cluster heartbeat and the network. 

# Step 2: RMA transfer and registration

If you are replacing a unit through RMA, you must transfer the registration and services so the new unit can access the correct licenses. 

1. Log in to the FortiCloud Support portal. 

2. Go to Products $>$ Product List and select the Serial Number (or HA vSN) of the failed unit. 

3. In the Registration widget, click RMA Transfer. 

4. Enter the serial number of the new replacement unit and complete the wizard. 

5. Register and apply any specific license keys to the replacement unit to match the cluster's licensing level. 

# Step 3: Configure the replacement unit (ensure secondary status)

To prevent the new unit from accidentally becoming the primary unit and over-writing your production config with a blank one, follow this safety-first configuration: 

1. Isolate the unit: Perform the initial configuration using the Console or Management port while the unit is not connected to the network. 

2. Set low priority: Set the HA priority of the replacement unit to a value significantly lower than the existing primary. (For example, set the primary to 200 and the replacement to 100.) 

3. Match HA Settings: Configure the HA group ID, group name, and password to match the existing cluster. 

4. Override disabled: Ensure set override disable is configured in the HA settings. This ensures the unit with the longest uptime (the existing primary) remains the leader. 

5. Mode sync: If the cluster is in transparent mode, you must switch the replacement unit to transparent mode using the CLI/GUI before connecting it to the cluster to avoid broadcast loops or traffic interruptions. 

# Step 4: Connect the replacement

1. Cabling: Connect the heartbeat (HA) interfaces first. 

2. Power on: Turn on the replacement unit. 

3. Monitor synchronization: Use the command get system ha status on the primary to see the new unit join. 

4. Data cables: Once the units are in sync (the Configuration Status shows as in-sync), connect the remaining data/network cables. The cluster will automatically synchronize the configuration from the primary to the replacement unit. 

# HA active-active cluster setup

An HA Active-Active (A-A) cluster can be set up using the GUI or CLI. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/f03114d4d291536b8e2eb9823d3d8bcf390251f1a5b65608c61633deb6c43b31.jpg)


An A-A cluster supports interfaces in DHCP mode, but not interfaces in PPPoE mode. If an interface is in PPPoE mode, then the Active-Active option will not appear in the Mode selection. 

FGCP in Active-Active mode cannot load balance any sessions that traverse NPU VDOM links or regular VDOM links. If Active-Active session load balancing between VDOMs is required, use an external router to handle the inter-VDOM routing. 

This example uses the following network topology: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/b19c8b0b0e8b320b08e44ab1c5c0d9b262ecef600aa7903f7e068f0b9bf0ef7a.jpg)


# To set up an HA A-A cluster using the GUI:

1. Make all the necessary connections as shown in the topology diagram. 

2. Log into one of the FortiGates. 

3. Go to System $> H A$ and set the following options: 

<table><tr><td>Mode</td><td>Active-Active</td></tr><tr><td>Device priority</td><td>128 or higher</td></tr><tr><td>Group ID</td><td>1</td></tr><tr><td></td><td>The group ID must be the same in all HA members in order to form a cluster. The group ID can impact the definition of the virtual MAC addresses of interfaces. See Determining VMAC addresses for more details.</td></tr><tr><td>Group name</td><td>Example_cluster</td></tr><tr><td>Password</td><td>**********</td></tr><tr><td>Heartbeat interfaces</td><td>ha1 and ha2</td></tr></table>

Except for the device priority, these settings must be the same on all FortiGates in the cluster. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/a6b16c7889b2909ebfb360966c25ad7a53c7b08a4b625a0fce9a2d1cf89d8a53.jpg)


4. Leave the remaining settings as their default values. They can be changed after the cluster is in operation. 

5. Click OK. 

The FortiGate negotiates to establish an HA cluster. Connectivity with the FortiGate may be temporarily lost as the HA cluster negotiates and the FGCP changes the MAC addresses of the FortiGate's interfaces. 

6. Factory reset the other FortiGate that will be in the cluster, configure GUI access, then repeat steps 1 to 5, omitting setting the device priority, to join the cluster. 

# To set up an HA A-A cluster using the CLI:

1. Make all the necessary connections as shown in the topology diagram. 

2. Log into one of the FortiGates. 

3. Change the hostname of the FortiGate: 

```txt
config system global set hostname Example1_host end 
```

Changing the host name makes it easier to identify individual cluster units in the cluster operations. 

4. Enable HA: 

```txt
config system ha
set mode a-a
set group-id 1
set group-name Example_cluster 
```

```txt
set password ***  
set hbdev ha1 10 ha2 20  
end 
```

5. Leave the remaining settings as their default values. They can be changed after the cluster is in operation. 

6. Repeat steps 1 to 5 on the other FortiGate devices to join the cluster. 

# HA and load balancing

FGCP active-active HA uses a technique similar to unicast load balancing where the primary unit is associated with the cluster HA virtual MAC addresses and cluster IP addresses. The primary unit is the only cluster unit that receives packets sent to the cluster. The primary unit uses a load balancing schedule to distribute sessions to all cluster units (including the primary unit). Subordinate unit interfaces retain their actual MAC addresses, and the primary unit communicates with the subordinate units using these MAC addresses. Packets exiting the subordinate units proceed directly to their destination and do not pass through the primary unit. 

By default, active-active HA load balancing distributes proxy-based security profile processing to all cluster units. Proxy-based security profile processing is CPU and memory-intensive, so FGCP load balancing may result in higher throughput because resource-intensive processing is distributed among all cluster units. 

The following proxy-based security profile processing is load balanced: 

l Virus scanning 

l Web filtering 

l Email filtering 

l Data Loss prevention (DLP) of HTTP, FTP, IMAP, IMAPS, POP3, POP3S, SMTP, SMTPS, IM, and NNTP sessions accepted by firewall policies 

Other features enabled in firewall policies such as endpoint security, traffic shaping, and authentication have no effect on active-active load balancing. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/950f77936dbcee855caf54f3e5a0b4441ab89847520740b9e099867979fe731b.jpg)


Active-active HA load balancing does not support software switches. See Software switch on page 253. 

The load-balance-all option can be enabled to have the primary unit load balance all TCP sessions. Load balancing TCP sessions increases overhead and may actually reduce performance. This setting is disabled by default. 

# To configure TCP session load balancing:

```txt
config system ha set load-balance-all {enable | disable} end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/6525d3d6b55b60784abea55b2adbc71027d35787505d7419292a79007a252a66.jpg)


NP6 and NP7 processors can offload and accelerate load balancing. See NP session offloading in HA active-active configuration for more information. 

During active-active HA load balancing, the primary unit uses the configured load balancing schedule to determine which cluster unit will process a session. The primary unit stores the load balancing information for each load balanced session in the cluster load balancing session table. Using the information in this table, the primary unit can then forward all of the remaining packets in each session to the appropriate cluster unit. The load balancing session table is synchronized among all cluster units. 

ICMP, multicast, and broadcast sessions are never load balanced and are always processed by the primary unit. The following sessions are only processed by the primary unit: 

l IPS 

l Application control 

l Flow-based virus scanning 

l Flow-based web filtering 

l Flow-based DLP 

l Flow-based email filtering 

l VoIP 

l IM 

l P2P 

l IPsec VPN 

l Agentless VPN 

l HTTP multiplexing 

l SSL offloading 

l WAN optimization 

l Explicit web proxy 

l WCCP 

In addition to load balancing, active-active HA provides the same session, device, and link failover protection as active-passive HA. If the primary unit fails, a subordinate unit becomes the primary unit and resumes operating the cluster. Active-active HA maintains as many load balanced sessions as possible after a failover by continuing to process the load balanced sessions that were being processed by the cluster units that are still operating. 

# Load balancing schedules

The load balancing schedule controls how the primary unit distributes packets to all cluster units. 

# To configure the load balancing schedule:

```txt
config system ha
set schedule {none | leastconnection | round-robin | weight-round-robin | random | ip | ipport}
end 
```

The following table outlines the load balancing schedule options. 

```txt
Schedule Description None Use no load balancing. Select this option when the cluster interfaces are connected to load balancing switches. 
```

<table><tr><td>Schedule</td><td>Description</td></tr><tr><td></td><td>The primary unit does not load balance traffic, and the subordinate units process incoming traffic that does not come from the primary unit. For all other load balancing schedules, all traffic is received first by the primary unit and then forwarded to the subordinate units. The subordinate units only receive and process packets sent from the primary unit.</td></tr><tr><td>Least connection</td><td>Distribute network traffic to the cluster unit currently processing the fewest connections.</td></tr><tr><td>Round robin</td><td>Distribute network traffic to the next available cluster unit.</td></tr><tr><td>Weighted round robin</td><td>This is similar to round robin, but weighted values are assigned to each cluster unit based on their capacity and how many connections they are currently processing.
For example, the primary unit should have a lower weighted value because it handles scheduling and forwards traffic. Weighted round robin distributes traffic more evenly because units that are not processing traffic will be more likely to receive new connections than units that are very busy.</td></tr><tr><td>Random</td><td>Randomly distribute traffic to cluster units.</td></tr><tr><td>IP</td><td>Distribute traffic to cluster units based on the source and destination IP of the packet.</td></tr><tr><td>IP port</td><td>Distribute traffic to cluster units based on based on the source IP, source port, destination IP, and destination port of the packet.</td></tr></table>

Once a packet has been propagated to a subordinate unit, all packets are part of that same communication session are propagated to that same subordinate unit. Traffic is distributed according to the communication session, not just an individual packet. 

Any subordinate unit that receives a forwarded packet processes it without applying load balancing. Note that subordinate units are still considered to be active because they perform routing, virus scanning, and other tasks on their share of the traffic. Active subordinate units share their session and link status information with all cluster units. Active subordinate units do not make load balancing decisions. 

The primary unit is responsible for the load balancing process, and still performs other FortiGate tasks. Depending on the load balancing schedule used, the primary unit may assign itself a smaller share of the total load. 

# Active-active failover

If a subordinate unit fails, the primary unit redistributes the sessions that the subordinate was processing among the remaining active cluster members. If the primary unit fails, the subordinate units negotiate to select a new primary unit. The new primary unit continues to distribute packets among the remaining active cluster units. 

Failover works in a similar way if the cluster consists of only two units. If the primary unit fails, the subordinate unit negotiates and becomes the new primary unit. If the subordinate unit fails, the primary unit 

processes all traffic. In both cases, the single remaining unit continues to function as a primary unit, maintaining the HA virtual MAC address for all of its interfaces. 

# HTTPS sessions and active-active load balancing

In proxy inspection mode, active-active HA does not load balance HTTPS sessions that have SSL deep packet scanning or certificate inspection enabled. For example, when proxy inspection is triggered for HTTPS traffic in web or AV filtering, the traffic must be processed by the primary HA unti in proxy inspection mode. 

FortiGate identifies HTTPS sessions as all sessions received on the HTTPS TCP port. The default HTTPS port is 443. If the HTTPS port is changed in the SSL/SSH inspection profile applied in the firewall policy, FGCP stops load balancing all sessions that use the custom HTTPS port. 

HTTPS traffic passing through a firewall policy that does not meet the proxy inspection mode criteria can still be load balanced when load-balance-all is enabled. HTTPS traffic passing through flow-based inspection does not have this limitation. 

# HA virtual cluster setup

Virtual clustering is an extension of FGCP HA to allow multiple clusters to be formed between your HA members. In effect, each cluster consists of the same HA members, with the option to prioritize different members as the primary unit. Each cluster operates as its on active-passive FGCP HA cluster, with different virtual domains residing in the virtual cluster. The following custom settings can be configured per cluster: 

```txt
config system ha   
set vcluster-status enable   
config vcluster edit id> set override {enable | disable} set priority integer> set vdom <vdom_1>, ... [vdom_n] set monitor <interface_1>, ... [interface_n] set pingserver-monitor-interface <interface_1>, ... [interface_n] next end end   
override {enable | disable} Enable/disable override and increase the priority of the unit that should always be the primary.   
priority <integer> Increase the priority to select the primary unit (0 - 255, default = 128).   
vdom <vdom_1>, ... [vdom_n] Set the virtual domains in the virtual cluster.   
monitor <interface_1>, ... [interface_n] Set the interfaces to check for port monitoring (or link failure).   
pingserver-monitor-interface <interface_1>, ... [interface_n] Set the interfaces to check for remote IP monitoring. 
```

Active-passive virtual clustering uses VDOM partitioning to send traffic for some VDOMs to the primary FortiGate and traffic for other VDOMs to the secondary FortiGates. Traffic distribution between FortiGates can potentially improve throughput. If a failure occurs and only one FortiGate continues to operate, all traffic fails over to that FortiGate, similar to normal HA. If the failed FortiGates rejoin the cluster, the configured traffic distribution is restored. 

In an active-passive virtual cluster of two FortiGates, the first and second FortiGates share traffic processing according to the VDOM partitioning configuration. The following is an example of two virtual clusters, with each member acting as primary for different vclusters. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/4e4bc172748539291d37add866e1ad014b65ff426e9b990b8ebe834a75d811b6.jpg)


If you add a third or fourth FortiGate, the first and second FortiGates process all traffic and the other one or two FortiGates operate in standby mode. If the first or second FortiGate fails, one of the other FortiGates becomes the new primary or secondary FortiGate and begins processing traffic. 

For better load balancing, it is recommended to have as many vclusters as there are HA members. This way, each HA member can be a primary unit for each cluster, thereby processing traffic while standing by for the other vcluster as secondary. The following is an example of four FortiGates in an FGCP cluster, with four vclusters and four VDOMs. Each FortiGate is the primary unit for a vcluster and actively processes traffic as the primary member. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/d4493bca99ff339bd2f0893d1ec34777876d395a1c7776575fbed465e25995a4.jpg)


# Virtual clustering and heartbeat interfaces

The HA heartbeat provides the same HA services in a virtual clustering configuration as in a standard HA configuration. One set of HA heartbeat interfaces provides HA heartbeat services for all of the VDOMs in the cluster. You do not have to add a heartbeat interface for each VDOM. 

# Special considerations for NPU-based VLANs in a virtual cluster

In an FGCP cluster, the primary FortiGate uses virtual MAC addresses when forwarding traffic, and the secondary uses the physical MAC addresses when forwarding traffic. In a virtual cluster, packets are sent with the cluster’s virtual MAC addresses. However, in the case of NPU offloading on a non-root VDOM, traffic that leaves an NPU-based VLAN will use the physical MAC address of its parent interface rather than the virtual MAC address. If this behavior is not desired, disable auto-asic-offload in the firewall policy where the VLAN interface is used. 

# Support up to 30 virtual clusters

FortiOS supports up to 30 virtual clusters, which allows more VDOMs to be spread across different virtual clusters without overlapping. Each virtual cluster supports its own failover conditions. Prior to 7.2.0, only two virtual clusters were supported. 

When configuring virtual clusters, the group-id is limited to a value from 0 to 7. If the HA group-id is greater than 7, use the command line first to change the group-id before enabling virtual clusters. 

```txt
config system ha set group-id <integer> end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/0834405c91f8ad4ae98817d8f5c648a4b1713febebd49c6206c7957eb39d4d53.jpg)


When upgrading from 7.0 or earlier, old virtual clusters will be lost if the group-id is larger than 7. 

# Basic configuration

This example shows a virtual cluster configuration consisting of two FortiGates. The virtual cluster has two VDOMs, root and eng_vdm. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/3981f10960d2b143adaaab56174818ed4e5f3f59537d266fef48d76b3a482d3d.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/15bc668470db80bb86db3e4203e053f7064fb603b8f7bfe050b53c8ca8b92ce3.jpg)


The root VDOM can only be associated with virtual cluster 1. 

The VDOM that is assigned as the management VDOM can also only be associated with virtual cluster 1. 

# To set up an HA virtual cluster using the GUI:

1. Make all the necessary connections as shown in the topology diagram. 

2. Configure a regular A-P cluster: 

a. Log in to one of the FortiGates. 

b. Go to System $> H A$ and set the following options: 

<table><tr><td>Mode</td><td>Active-Passive</td></tr><tr><td>Device priority</td><td>128 or higher</td></tr><tr><td>Group name</td><td>Example_cluster</td></tr><tr><td>Heartbeat interfaces</td><td>ha1 and ha2</td></tr></table>

Except for the device priority, these settings must be the same on all FortiGates in the cluster. 

c. Leave the remaining settings as their default values. They can be changed after the cluster is in operation. 

d. Click OK. 

The FortiGate negotiates to establish an HA cluster. Connectivity with the FortiGate may be temporarily lost as the HA cluster negotiates and the FGCP changes the MAC addresses of the FortiGate's interfaces. 

e. Factory reset the other FortiGate that will be in the cluster, configure GUI access, then repeat step 2 (omitting setting the device priority) to join the cluster. 

3. On the primary FortiGate, go to System $>$ Settings and enable Virtual Domains. 

4. Click Apply. You will be logged out of the FortiGate. 

5. Log back in to the FortiGate, and ensure that you are in the global VDOM. 

6. Create the eng_vdm VDOM: 

a. Go to System $>$ VDOM and click Create New. The New Virtual Domain pane opens. 

b. Enter the name in the Virtual Domain field, then click OK. 

7. Implement a virtual cluster by moving the new VDOM to virtual cluster 2: 

a. Go to System > HA and enable VDOM Partitioning. 

b. In the table, click Create New. The New Virtual Cluster pane opens. 

c. Click the $^ +$ and add the eng_vdm VDOM. 

d. Click OK to save the virtual cluster. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/9f2ee6290c00add1406babb1700c751893d1c5a6ef1d113e0df2cee4859cc276.jpg)


e. Click OK to save the HA configuration. 

# To set up an HA virtual cluster using the CLI:

1. Make all the necessary connections as shown in the topology diagram. 

2. Configure a regular A-P cluster. See HA active-passive cluster setup on page 3601. 

3. Enable VDOMs: 

```txt
config system global set vdom-mode multi-vdom end 
```

You will be logged out of the FortiGate. 

4. Create the eng_vdm VDOM: 

```txt
config vdom edit eng_vdm next end 
```

5. Reconfigure the HA settings to be a virtual cluster: 

```txt
config system ha  
set vcluster-status enable  
config vcluster  
edit 1  
set vdom root  
set override disable  
next  
edit 2 
```

```txt
set vdom eng_vdm set override disable next end end 
```

# Configuration with 30 virtual clusters

In this example, there are 30 customers managed by an MSSP on an HA cluster, and each customer VDOM needs to failover independently of other customer VDOMs. Each customer is assigned to a different virtual cluster with its own virtual cluster configurations. This may include different monitored interfaces, ping servers, and priority for the primary and secondary cluster members. Each virtual cluster will fail over according to their own virtual cluster configurations. 

This example assumes an A-P cluster and VDOMs have already been configured. See HA active-passive cluster setup on page 3601 and Virtual Domains on page 3542 for more information. 

For each virtual cluster, this example assumes that unit 1 has an HA priority of 200, while unit 2 has an HA priority of 100. By default, unit 1 will be the primary cluster member of all the virtual clusters. 

# To configure multiple virtual clusters in the GUI:

1. Go to System > HA and enable VDOM Partitioning. 

2. Create a virtual cluster: 

a. In the table, click Create New. The New Virtual Cluster pane opens. 

b. Set the Device priority to 200. 

c. Click the $^ +$ and add the Virtual domains. 

d. Optionally, click the $^ +$ and add the Monitor interfaces. 

e. Click OK. 

3. Repeat step 2 to create the remaining virtual clusters. 

4. Click OK to save the HA configuration. The HA page summary displays the multiple virtual clusters, each with a Primary and Secondary HA member. 

5. Edit the priority settings for the secondary members to be 100: 

a. Select the Secondary member in the table, and click Edit. 

b. Set the Priority to 100. 

c. Click OK. 

6. Repeat step 5 for the remaining secondary members. 

# To configure multiple virtual clusters in the CLI:

1. Configure the primary FortiGate: 

```tcl
config system ha  
set vcluster-status enable  
config vcluster  
edit 1  
set override disable  
set priority 200 
```

```txt
set vdom "vdom1"   
next   
edit 2 set override disable set priority 200 set vdom "vdom2"   
next ... edit 30 set override disable set priority 200 set vdom "vdom30"   
next end   
end 
```

2. Configure the secondary FortiGate: 

```txt
config system ha  
set vcluster-status enable  
config vcluster  
edit 1  
    set override disable  
    set priority 100  
    set vdom "vdom1"  
next  
edit 2  
    set override disable  
    set priority 100  
    set vdom "vdom2"  
next  
...  
edit 30  
    set override disable  
    set priority 100  
    set vdom "vdom30"  
next  
end  
end 
```

# HA primary unit selection criteria

In a FGCP HA setup, cluster members must negotiate to determine who will become the primary unit upon connecting to the HA cluster. Once a primary unit is identified, all other members become subordinate (or secondary) members. 

# When does primary unit selection occur?

Primary unit selection occurs whenever a new unit joins the HA cluster or the primary unit leaves the HA cluster. It also occurs whenever a monitored interface status changes. 

This can occur when: 

l Two or more units initially form a new HA cluster. 

l A new unit joins an existing HA cluster. 

l A device failover takes place, where the primary unit fails due to a device failure. 

l A link failover takes place, where a monitored interface on any unit either fails or is restored. 

# Relevant configurations

Configurations that can impact the HA primary unit section are listed below: 

<table><tr><td>Priority</td><td>A value between 0-255 assigned to this unit. A higher number indicates higher priority. By default, priority is 128. 
Priority value does not get synchronized to other HA members.</td></tr><tr><td>Monitor</td><td>Interface(s) to check for a physical link failure.</td></tr><tr><td>Override</td><td>Enable to prioritize priority value over uptime in HA primary unit selection. Disable to prioritize uptime over priority value. 
This setting is disabled by default. 
To ensure optimal performance and consistent behavior in your FortiGate HA cluster, it is strongly recommended that you standardize the override configuration across all cluster members. Specifically, override should be either uniformly enabled or disabled on all cluster units. Mixed configurations can lead to conflicts and unpredictable primary unit elections, which may impact cluster stability and manageability.</td></tr></table>

# From CLI:

```txt
config system ha set priority <integer> set monitor <interface list> set override {enable | disable} end 
```

# From GUI:

On the System > HA page: 

High Availability 

Mode 

Device priority 

Active-Active 

128 

Increase priority effect 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/afd4516464fa939271bfed4a143f773ce4d90c8e17936bdcdc8bbc5f8700a469.jpg)


The unit with the highest priority is even more likely to become the primary unit. See documentation for details. 

Cluster Settings 

Group ID 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/6ca7bdefeeea816f9867506c5b4ae1cd8752bd13aeebb4f019fb0de1a50949d6.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/f7c0abbabf2aae13a8430db70d874f78848f94c4bc16f577ba0078da9b58cc9b.jpg)


200 

Group name 

Password 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/371c3fcc293383e6b6b581a7243bca3f2aab8905ced5daa0c9db4d1f41cb5647.jpg)


Change 

Session pickup 

Monitor interfaces 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/3fd942453aee76b6cc03bae490d5ae35eeae3735b440cb453e90446395d076a8.jpg)


port1 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/4d9437adf1cee4a975961f8ba73db9f88307ae2e5db695a62989252790f3ba3e.jpg)


Heartbeat interfaces 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/27ec6f9f1a467a9a29f3d011f312149833d35fb9c27c7e02c0d5dd755359fec7.jpg)


port3 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/adf2183a72c923a38d83c1966616958b4d2fa2ed3249981500def2d0067d2397.jpg)


port8 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/c82af75721c5477ef6a0f55d3e4f77d98b2c899cc0a337c749a87314805b456c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/190427170376280a015411ac6f31fdab500f2137730129e8d7e4db00a4b33f5b.jpg)


# Primary unit selection criteria

If the HA override setting is disabled on all cluster members, the primary unit will be selected based on the following order: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/744520d091bec004c44c38f2fc0380eaa9497db5426386451e0b923177223d54.jpg)


If the HA override setting is enabled on all cluster members, the primary unit will be selected based on the following order: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/cf1a0d8d663b449cd2f10925299adc6b71800fc03e89a47a8b57e37a3c7cfbfe.jpg)


For each criteria, if the value is the same, then it is considered a tie, and the next criteria is evaluated. 

For the HA uptime criteria: 

l If the difference between HA uptime is more than five (5) minutes (300 seconds), the cluster unit that is operating longer becomes the primary unit. 

l If the difference between HA uptime is less than five (5) minutes (300 seconds), then the criteria is considered a tie. 

l If a monitored interface fails on a HA unit, its HA uptime is reset to zero (0). 

l If a cluster member restarts, the HA uptime is reset to zero (0). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/142166348ddaaf308b19794ddbbbcabe61a96135b34aa422842579de1e3f3c0b.jpg)


In some documents, the terms MUPS and MPUS, which are based on the first letters of each criteria, are used to describe the order in which the criteria are considered during the HA primary unit selection process. 

# Viewing the role of the unit

After HA primary unit selection has completed, you can view the HA role of each unit in various ways. 

l In the GUI, go to System > HA to view the members in the cluster and the role for each member. 

l From the CLI, run get system ha status. The role of each unit is displayed: 

get system ha status   
Primary: FG101FTK19xxxxx7, HA operating index $= 0$ Secondary: FG101FTK19xxxxx8, HA operating index $= 1$ 

l Similarly, from the CLI, run diagnose sys ha status. The role of each unit is displayed. 

# Viewing how the primary unit was selected

You can use the get system ha status command to see how the primary unit was selected. The output of this command contains a section called Primary selected using that shows a history of how the primary unit was selected. 

```txt
get system ha status   
HA Health Status: WARNING: FG101FTK19xxxxx7 has hbdev down; WARNING: FG101FTK19xxxxx8 has hbdev down;   
Model: FortiGate-101F   
Mode: HA A-A   
Group Name: FGT_HA   
Group ID: 0   
Debug: 0   
Cluster Uptime: 5 days 8h:30m:57s   
Cluster state change time: 2024-04-12 02:25:05   
Primary selected using: <2024/04/12 02:25:05> vcluster-1: FG101FTK19xxxxx7 is selected as the primary because its override priority is larger than peer member FG101FTK19xxxxx8. <2024/04/12 02:25:04> vcluster-1: FG101FTK19xxxxx7 is selected as the primary because it's the only member in the cluster. <2024/04/12 02:13:34> vcluster-1: FG101FTK19xxxxx7 is selected as the primary because its override priority is larger than peer member FG101FTK19xxxxx8. <2024/04/12 02:09:28> vcluster-1: FG101FTK19xxxxx7 is selected as the primary because it's the only member in the cluster. 
```

# Comparing the HA uptime between cluster members

You can use the CLI command diagnose sys ha dump-by group to display the age difference of the units in a cluster. This command also displays information about a number of HA related parameters for each cluster unit. 

For example, consider a cluster of two FortiGate units. Entering the diagnose sys ha dump-by group command from the primary unit CLI displays information similar to the following: 

```python
# diagnose sys ha dump-by group
...
vcluster_NR=1
vcluster-1: start_time=1712913904(2024-04-12 02:25:04), state/o/chg_time=2(work)/2
work)/1712913904(2024-04-12 02:25:04)
pingsvrflip_timeout/expire=3600s/0s
'FG101FTK19xxxxx8': ha_prio/o=1/1, linkfailure=0, pingsvr Failure=0, flag=0x00000000,
mem_failover=0, uptime/reset_cnt=0/2
'FG101FTK19xxxxx7': ha_prio/o=0/0, linkfailure=0, pingsvr failure=0, flag=0x0000001,
mem_failover=0, uptime/reset_cnt=189/2 
```

The last two lines of the output display status information about each cluster unit including the uptime. The uptime is the age difference in seconds between the two units in the cluster. 

In the example, the age of the subordinate unit is 189 seconds more than the age of the primary unit. The age difference is less than five (5) minutes (less than 300 seconds), so age has no effect on primary unit selection. 

# Changing the cluster age difference margin

You can change the cluster age difference margin using the following command: 

```txt
config system ha setha-uptime-diff-margin<margin> end 
```

Where the <margin> can be from 1 to 65535 seconds (default = 300). 

# Resetting the uptime of a unit

For debugging purpose, you may want to reset the HA member’s uptime without restarting the unit or changing the status of a monitored interface. 

# To manually change the uptime:

```txt
diagnose sys ha reset-uptime 
```

The command resets the HA age internally and does not affect the up time displayed for cluster units using the diagnose sys ha dump-by all-vcluster or diagnose sys ha dump-by all-vcluster command. It also does not affect the time displayed on the Dashboard or cluster members list. 

# Check HA synchronization status

The HA synchronization status can be viewed in the GUI through either a widget on the Dashboard or on the System > HA page. It can also be confirmed through the CLI. When a cluster is out of synchronization, administrators should correct the issue as soon as possible as it affects the configuration integrity and can cause issues to occur. 

When units are out of synchronization in an HA cluster, the GUI will compare the HA checksums and display the tables that caused HA to be out of synchronization. This can be visualized on the HA monitor page and in the HA status widget. 

# HA synchronization status in the GUI

Following HA setup, the HA Status widget can be added to the Dashboard that shows the HA synchronization statuses of the members. 

A green checkmark is shown next to each member that is in synchronization. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/9bf68e00467c76d177daa550ac201701dfa6765f40a74aa708313dd4f2652d0e.jpg)


A member that is out of synchronization is highlighted in red. Hover the cursor over the unsynchronized device to see the tables that are out of synchronization and the checksum values. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/3e249b66ccde35e5e370549b2be5b6ae73b1c848e43bf5bfd36216270ac407ea.jpg)


You can also go to System > HA to see the synchronization statuses of the members. A member that is out of synchronization will have a red icon next to its name. Hover the cursor over the unsynchronized device to see the tables that are out of synchronization and the checksum values. 

# Synchronized:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/8ff2b841c66aba435acc977cb31c2287ca91ffe8f4e2254d105de45265be2829.jpg)


# Unsynchronized:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/f74a0947ddb4c66e3ed9c5fc4011b50dc9cc172d3bd3421b83e3591140c72952.jpg)


# HA synchronization status in the CLI

In the CLI, run the get system ha status command to see if the cluster is in synchronization . The synchronization status is reported under Configuration Status. 

When both members are in synchronization: 

```txt
get system ha status   
HA Health Status: OK   
Model: FortiGate-VM64   
Mode: HA A-P   
Group Name: docs   
Group ID: 0   
Debug: 0   
Cluster Uptime: 0 days 0:52:39   
Cluster state change time: 2021-04-29 13:17:03   
Primary selected using: <2021/04/29 13:17:03> FGVMEV000000002 is selected as the primary because its uptime is larger than peer member FGVMEV700000005. <2021/04/29 12:37:17> FGVMEV000000002 is selected as the primary because it's the only member in the cluster.   
ses_pickup: disable   
override: disable 
```

Configuration Status: FGVMEV000000002(updated 3 seconds ago): in-sync FGVMEV700000005(updated 2 seconds ago): in-sync   
System Usage stats: FGVMEV000000002(updated 3 seconds ago): sessions $= 9$ , average-cpu-user/nice/system/idle $= 1\% /0\% /0\% /99\%$ , memory $= 66\%$ FGVMEV70000005(updated 2 seconds ago): sessions $= 0$ , average-cpu-user/nice/system/idle $= 0\% /0\% /0\% /100\%$ , memory $= 65\%$ HBDEV stats: FGVMEV000000002(updated 3 seconds ago): port2: physical/1000auto, up, rx-bytes/packets/dropped errors $= 7698164 / 22719 / 0 / 0$ . tx $= 7815947 / 23756 / 0 / 0$ port4: physical/1000auto, up, rx-bytes/packets/dropped errors $= 714501 / 1749 / 0 / 0$ . tx $= 724254 / 1763 / 0 / 0$ FGVMEV700000005(updated 2 seconds ago): port2: physical/1000auto, up, rx-bytes/packets/dropped errors $= 7819515 / 23764 / 0 / 0$ . tx $= 7697305 / 22724 / 0 / 0$ port4: physical/1000auto, up, rx-bytes/packets/dropped errors $= 726500 / 1766 / 0 / 0$ . tx $= 714129 / 1751 / 0 / 0$ MONDEV stats: FGVMEVYKXTDJN932(updated 3 seconds ago): port3: physical/1000auto, up, rx-bytes/packets/dropped/errors $= 4610 / 15 / 0 / 0$ , tx $= 1224 / 21 / 0 / 0$ FGVMEV700000005(updated 2 seconds ago): port3: physical/1000auto, up, rx-bytes/packets/dropped/errors $= 1200 / 20 / 0 / 0$ , tx $= 630 / 10 / 0 / 0$ Primary : FGDocs-P , FGVMEV000000002, HA cluster index = O Secondary : FGDocs-S , FGVMEV700000005, HA cluster index = 1 number of vcluster: 1 vcluster 1: work 169.254.0.1 Primary: FGVMEV00000002, HA operating index = O Secondary: FGVMEV700000005, HA operating index = 1 

When one of the members is out of synchronization: 

```txt
get system ha status   
HA Health Status: OK   
Model: FortiGate-VM64   
Mode: HA A-P   
Group Name: docs   
Group ID: 0   
Debug: 0   
Cluster Uptime: 0 days 2:24:46   
Cluster state change time: 2021-04-29 13:17:03   
Primary selected using: <2021/04/29 13:17:03> FGVMEV0000000002 is selected as the primary because its uptime is larger than peer member FGVMEV700000005. <2021/04/29 12:37:17> FGVMEV0000000002 is selected as the primary because it's the only member in the cluster.   
ses_pickup: disable   
override: disable   
Configuration Status: FGVMEV000000002(updated 0 seconds ago): in-sync FGVMEV700000005(updated 3 seconds ago): out-of-sync   
System Usage stats: 
```

```txt
FGVMEV000000002(updated 0 seconds ago): sessions=11, average-cpu-user/nice/system/idle=1%/0%/0%/99%, memory=67% FGVMEV700000005(updated 3 seconds ago): sessions=0, average-cpu-user/nice/system/idle=0%/0%/0%/100%, memory=65% HBDEV stats: FGVMEV000000002(updated 0 seconds ago): port2: physical/1000auto, up, rx-bytes/packets/dropped errors=22257271/64684/0/0, tx=24404848/69893/0/0 port4: physical/1000auto, up, rx-bytes/packets/dropped errors=12026623/29407/0/0, tx=12200664/29417/0/0 FGVMEV700000005(updated 3 seconds ago): port2: physical/1000auto, up, rx-bytes/packets/dropped errors=24401109/69877/0/0, tx=22245634/64666/0/0 port4: physical/1000auto, up, rx-bytes/packets/dropped errors=12195025/29401/0/0, tx=12018480/29390/0/0 MONDEV stats: FGVMEV000000002(updated 0 seconds ago): port3: physical/1000auto, up, rx-bytes/packets/dropped errors=4610/15/0/0, tx=1224/21/0/0 FGVMEV700000005(updated 3 seconds ago): port3: physical/1000auto, up, rx-bytes/packets/dropped errors=1200/20/0/0, tx=630/10/0/0 Primary : FGDocs-P , FGVMEV000000002, HA cluster index = 0 Secondary : FGDocs-S , FGVMEV700000005, HA cluster index = 1 number of vcluster: 1 vcluster 1: work 169.254.0.1 Primary: FGVMEV00000002, HA operating index = 0 Secondary: FGVMEV70000005, HA operating index = 1 
```

# Filtering the synchronization status by virtual cluster ID

The HA status information can be filtered for a specific virtual cluster in the CLI. The following example HA configuration has 10 virtual clusters, and the status information is filtered for virtual cluster 8. 

# To view the HA synchronization status of the entire cluster:

```txt
get system ha status   
HA Health Status: WARNING: FG101FTK19000007 has hbdev down; WARNING: FG101FTK19000009 has hbdev down;   
Model: FortiGate-101F   
Mode: HA A-P   
Group Name: FGDocs   
Group ID: 5   
Debug: 0   
Cluster Uptime: 0 days 0:8:29   
Cluster state change time: 2023-05-24 15:00:56   
Primary selected using: virtual cluster 1: <2023/05/24 14:53:11> vcluster-1: FG101FTK19000007 is selected as the primary because its override priority is larger than peer member FG101FTK19000009. virtual cluster 2: <2023/05/24 14:58:49> vcluster-2: FG101FTK19000007 is selected as the primary because its override 
```

priority is larger than peer member FG101FTK19000009.  
virtual cluster 3:  
<2023/05/24 14:58:49> vcluster-3: FG101FTK1900007 is selected as the primary because its override priority is larger than peer member FG101FTK1900009.  
...  
virtual cluster 10:  
<2023/05/24 15:00:56> vcluster-10: FG101FTK1900009 is selected as the primary because its override priority is larger than peer member FG101FTK1900007.  
<2023/05/24 15:00:55> vcluster-10: FG101FTK1900007 is selected as the primary because its override priority is larger than peer member FG101FTK1900009.  
ses_pickup: disable  
override:  
vcluster_1 disable  
vcluster_2 disable  
vcluster_3 disable  
...  
vcluster_10 disable  
Configuration Status:  
FG101FTK1900007(updated 2 seconds ago): in-sync  
FG101FTK1900007 chksum dump: bb 79 03 7c bf 28 16 dc 14 99 23 9f 53 94 1a f0  
FG101FTK1900009(updated 1 seconds ago): out-of-sync  
FG101FTK1900009 chksum dump: 92 24 8c 43 db ed a3 f2 6f 6c cc 06 56 f5 0f 76  
System Usage stats:  
FG101FTK1900007(updated 2 seconds ago):  
    sessions=11, average-cpu-user/nice/system/idle= $0\% / 0\% / 0\% / 99\%$ , memory=33%  
FG101FTK1900009(updated 1 seconds ago):  
    sessions=0, average-cpu-user/nice/system/idle= $0\% / 0\% / 0\% / 99\%$ , memory=32%  
HBDEV stats:  
FG101FTK1900007(updated 2 seconds ago):  
    ha1: physical/1000auto, up, rx-bytes/packets/dropped errors=8490968/16615/0/0,  
tx=3116622/7352/0/0  
ha2: physical/0, down, rx-bytes/packets/dropped errors=0/0/0/0, tx=0/0/0/0  
FG101FTK1900009(updated 1 seconds ago):  
    ha1: physical/1000auto, up, rx-bytes/packets/dropped errors=7359328/16036/0/0,  
tx=4369340/8183/0/0  
ha2: physical/0, down, rx-bytes/packets/dropped errors=0/0/0/0, tx=0/0/0/0  
Primary : FortiGate-101F , FG101FTK1900007, HA cluster index = 0  
Secondary : FortiGate-101F , FG101FTK1900009, HA cluster index = 1  
number of vcluster: 10  
vcluster 1: work 169.254.0.1  
Primary: FG101FTK1900007, HA operating index = 0  
Secondary: FG101FTK1900009, HA operating index = 1  
vcluster 2: work 169.254.0.1  
Primary: FG101FTK1900007, HA operating index = 0  
Secondary: FG101FTK1900009, HA operating index = 1  
vcluster 3: work 169.254.0.1  
Primary: FG101FTK1900007, HA operating index = 0  
Secondary: FG101FTK1900009, HA operating index = 1  
...  
vcluster 1O: standby 169.254. O.2  
Secondary: FG1OITKl9OoOOo7, HA operating index = 1  
Primary: FGIOITKl9OoOOo9, HA operating index = O 


To view the HA synchronization status of virtual cluster 8:


get system ha status 8   
HA Health Status: WARNING: FG101FTK1900007 has hbdev down; WARNING: FG101FTK1900009 has hbdev down;   
Model: FortiGate-101F   
Mode: HA A-P   
Group Name: FGDocs   
Group ID: 5   
Debug: 0   
Cluster Uptime: 0 days 0:8:48   
Cluster state change time: 2023-05-24 15:00:56   
Primary selected using: virtual cluster 8: <2023/05/24 15:00:55> vcluster-8: FG101FTK1900007 is selected as the primary because its override priority is larger than peer member FG101FTK1900009.   
ses_pickup: disable   
override: vcluster_8 disable   
Configuration Status: FG101FTK1900007(updated 2 seconds ago): in-sync FG101FTK1900007 chksum dump: bb 79 03 7c bf 28 16 dc 14 99 23 9f 53 94 1a f0 FG101FTK1900009(updated 1 seconds ago): out-of-sync FG101FTK1900009 chksum dump: 92 24 8c 43 db ed a3 f2 6f 6c cc 06 56 f5 0f 76 System Usage stats: FG101FTK1900007(updated 2 seconds ago): sessions=11, average-cpu-user/nice/system/idle $= 0\% /0\% /0\% /99\%$ , memory $= 33\%$ FG101FTK1900009(updated 1 seconds ago): sessions $= \theta$ , average-cpu-user/nice/system/idle $= 0\% /0\% /0\% /99\%$ , memory $= 32\%$ HBDEV stats: FG101FTK1900007(updated 2 seconds ago): ha1: physical/1000auto, up, rx-bytes/packets/dropped errors $= 8721683 / 17144 / 0 / 0$ . tx=3214512/7536/0/0 ha2: physical/oo, down, rx-bytes/packets/dropped/errors $= 0 / 0 / 0 / 0$ , tx $= 0 / 0 / 0 / 0$ FG101FTK1900009(updated 1 seconds ago): ha1: physical/1oOoauto, up, rx-bytes/packets/dropped/errors $= 7616471 / 16547 / 0 / 0$ . tx=444O283/8383/0/0 ha2: physical/oo, down, rx-bytes/packets/dropped/errors $= 0 / 0 / 0 / 0$ , tx $= 0 / 0 / 0 / 0$ Primary : FortiGate-1o1F , FG1O1FTK19OOOO7, HA cluster index = O Secondary : FortiGate-1o1F , FG1O1FTK19OOOO9, HA cluster index = 1 number of vcluster: 1O vcluster 8: work 169.254.0.1   
Primary: FG1O1FTK19OOOO7, HA operating index $= \emptyset$ Secondary: FG1O1FTK19OOOO9, HA operating index $= 1$ 

# Out-of-band management with reserved management interfaces

As part of an HA configuration, you can reserve up to four management interfaces to provide direct management access to all cluster units. For each reserved management interface, you can configure a different IP address, administrative access, and other interface settings, for each cluster unit. By 

connecting these interfaces to your network, you can separately manage each cluster unit from different IP addresses. 

l Reserved management interfaces provide direct management access to each cluster unit, and give each cluster unit a different identity on your network. This simplifies using external services, such as SNMP, to monitor separate cluster units. 

l Reserved management interfaces are not assigned HA virtual MAC addresses. They retain the permanent hardware address of the physical interface, unless you manually change it using the config system interface command. 

l Reserved management interfaces and their IP addresses should not be used for managing a cluster using FortiManager. To manage a FortiGate HA cluster with FortiManager, use the IP address of one of the cluster unit interfaces. 

l Configuration changes to a reserved management interface are not synchronized to other cluster units. Other configuration changes are automatically synchronized to all cluster units. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/b35d9b23c47fc5c1c7a1687e0cfc02cd8ef113fd776cd8d008add9a81e03f57c.jpg)


You can configure an in-band management interface for a cluster unit. See In-band management on page 3638 for information. In-band management does not reserve the interface exclusively for HA management. 

# Management interface

Enable HTTPS or HTTP administrative access on the reserved management interfaces to connect to the GUI of each cluster unit. On secondary units, the GUI has the same features as the primary unit, except for unit specific information, for example: 

l The System Information widget on the Status dashboard shows the secondary unit's serial number. 

l In the cluster members list at System > HA, you can change the HA configuration of the unit that you are logged into. You can only change the host name and device priority of the primary and other secondary units. 

l The system events logs show logs for the device that you are logged into. Use the HA device drop down to view the log messages for other cluster units, including the primary unit. 

Enable SSH administrative access on the reserved management interfaces to connect to the CLI of each cluster unit. The CLI prompt includes the host of the cluster unit that you are connected to. Use the execute ha manage command to connect to other cluster unit CLIs. 

Enable SNMP administrative access on a reserved management interface to use SNMP to monitor each cluster unit using the interface's IP address. Direct management of cluster members must also be enabled, see Configuration examples on page 3633. 

Reserved management interfaces are available in both NAT and transparent mode, and when the cluster is operating with multiple VDOMs. 

# FortiCloud, FortiSandbox, and other management services

By default, management services such as FortiCloud, FortiSandbox, SNMP, remote logging, and remote authentication, use a cluster interface. This means that communication from each cluster unit will come from a cluster interface of the primary unit, and not from the individual cluster unit's interface. 

You can configure HA reserved management interfaces to be used for communication with management services by enabling the ha-direct option. This separates management traffic for each cluster unit, and 

allows each unit to be individually managed. This is especially useful when cluster units are in different physical locations. 

The following management features will then use the HA reserved management interface: 

l SSH, HTTP, HTTPS administration 

l Remote logging, including syslog, FortiAnalyzer, and FortiCloud 

l SNMP queries and traps 

l Remote authentication and certificate verification using LDAP, RADIUS, and TACACS+ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/4f367346f45f04b0d92708efd58e294292a5ca77f243cd24fefba2796e2773c1.jpg)


Remote authentication and certificate verification using LDAP, RADIUS, and TACACS+ follow specific routing behaviors based on configuration. The interface-selection option (specify/sdwan) takes the highest priority and overrides ha-direct. Meanwhile, setting a source-ip disables ha-direct, but source-ip and interface-selection operate independently without overriding or interacting with each other. On an HA secondary unit, if either source-ip or interface-selection is configured, traffic is routed through the HA primary unit, and ha-direct is ignored. 

l Communication with FortiSandbox 

l NetFlow and sflow, see Routing NetFlow data over the HA management interface on page 3654 for information. 

Any other management function not explicitly listed above is not supported, such as Security Fabric connectivity and new device registration. 

Syntax for HA reserved management interfaces is as follows: 

```txt
config system ha  
set ha-mgmt-status enable  
config ha-mgmt-interfaces  
edit 1  
    set interface <interface>  
    set dst <destination IP>  
    set gateway <IPv4 gateway>  
    set gateway6 <IPv6 gateway>  
    next  
end  
set ha-direct enable  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/8dede2919203231146bd171901ca7758e0322fc4fbd9ef5f57be8f691880d691.jpg)


The ha-direct option is a pre-requisite for allowing communication on each HA reserved management interface for various management services listed above. Once enabled, all source-ip settings will be unset from log related, netflow and sflow management services. 

SNMP requires ha-direct to be configured under SNMP settings only. See below for more configuration options. 

# Configuration examples

The configuration examples below will use the following topology: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/200b0f6c520a839c6b90caf53bfbfa6c64fbfdee5864d8b414d714a09e092137.jpg)


Two FortiGate units are already operating in a cluster. On each unit, port8 is connected to the internal network through a switch and configured as an out-of-band reserved management interface. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/b428dcbd53d5b0eb01bce8092301127631db04516066e6880d8923f10581d689.jpg)


Configuration changes to the reserved management interface are not synchronized to other cluster units. 

# Administrative access and default route for HA management interface

To configure the primary unit's reserved management interface, configure an IP address and management access on port8. Then, configure the necessary HA settings to enable the HA reserved management interface and its route. To configure the secondary unit's reserved management interface, access the unit's CLI through the primary unit, and configure an IP address, management access on port8, and the necessary HA settings. Configuration changes to the reserved management interface are not synchronized to other cluster units. 

# To configure the primary unit reserved management interface to allow HTTPS, SSH, and ICMP access:

1. From a computer on the internal network, connect to the CLI at 10.11.101.100 on port2. 

2. Change the port8 IP address and management access: 

```txt
config system interface edit port8 set ip 10.11.101.101/24 set allowaccess https ping ssh next end 
```

3. Configure the HA settings for the HA reserved management interface by defining a default route to route to the gateway 10.11.101.2: 

```tcl
config system ha  
set ha-mgmt-status enable  
config ha-mgmt-interfaces  
edit 1  
set interface port8  
set gateway 10.11.101.2 
```

```txt
next end end 
```

You can now log into the primary unit's GUI by browsing to https://10.11.101.101. You can also log into the primary unit's CLI by using an SSH client to connect to 10.11.101.101. 

# To configure secondary unit reserved management interfaces to allow HTTPS, SSH, and ICMP access:

1. From a computer on the internal network, connect to the primary unit's CLI. 

2. Connect to the secondary unit with the following command: 

```txt
execute ha manage <unit id> <username> <password> 
```

3. Change the port8 IP address and management access: 

```txt
config system interface  
edit port8  
set ip 10.11.101.102/24  
set allowaccess https ping ssh  
next  
end 
```

```txt
exit 
```

4. Configure the HA settings for the HA reserved management interface by defining a default route to route to the gateway 10.11.101.2: 

```txt
config system ha  
set ha-mgmt-status enable  
config ha-mgmt-interfaces  
edit 1  
set interface port8  
set gateway 10.11.101.2  
next  
end  
end 
```

You can now log into the secondary unit's GUI by browsing to https://10.11.101.102. You can also log into the secondary unit's CLI by using an SSH client to connect to 10.11.101.102. 

# SNMP monitoring

The SNMP server can get status information from the cluster members. To use the reserved management interfaces, you must add at least one HA direct management host to an SNMP community. If the SNMP configuration includes SNMP users with user names and passwords, HA direct management must be enabled for the users. 

# To configure the cluster for SNMP management using the reserved management interfaces in the CLI:

1. Allow SNMP on port8 on both primary and secondary units: 

```txt
config system interface edit port8 append allowaccess snmp next end 
```

2. Add an SNMP community with a host for the reserved management interface of each cluster member. The host includes the IP address of the SNMP server. 

```tcl
config system snmp community  
edit 1  
set name "Community"  
config hosts  
edit 1  
set ip 10.11.101.20 255.255.255.255  
set ha-direct enable  
next  
end  
next 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/38da6b404c7d9cfd79e40fefe5708291ba6d6005700cb2e0de0123821f1ab4f1.jpg)


Enabling ha-direct in a non-HA environment will make SNMP unusable. 

3. Add an SNMP user for the reserved management interface: 

```txt
config system snmp user  
edit "1"  
set notify-hosts 10.11.101.20  
set ha-direct enable  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/cf9fe93cb94ca12adb922ed20d33acd45c65c7a6f8a202b1aebe51e350836edf.jpg)


The SNMP configuration is synchronized to all cluster units. 

# To get CPU, memory, and network usage information from the SNMP manager for each cluster unit using the reserved management IP addresses:

1. Connect to the SNMP manager CLI. 

2. Get resource usage information for the primary unit using the MIB fields: 

```txt
snmpget -v2c -c Community 10.11.101.101 fgHaStatsCpuUsage  
snmpget -v2c -c Community 10.11.101.101 fgHaStatsMemUsage  
snmpget -v2c -c Community 10.11.101.101 fgHaStatsNetUsage 
```

3. Get resource usage information for the primary unit using the OIDs: 

```shell
snmpget -v2c -c Community 10.11.101.101 1.3.6.1.4.1.12356.101.13.2.1.1.3.1  
snmpget -v2c -c Community 10.11.101.101 1.3.6.1.4.1.12356.101.13.2.1.1.4.1  
snmpget -v2c -c Community 10.11.101.101 1.3.6.1.4.1.12356.101.13.2.1.1.5.1 
```

4. Get resource usage information for the secondary unit using the MIB fields: 

```txt
snmpget -v2c -c Community 10.11.101.102 fgHaStatsCpuUsage  
snmpget -v2c -c Community 10.11.101.102 fgHaStatsMemUsage  
snmpget -v2c -c Community 10.11.101.102 fgHaStatsNetUsage 
```

5. Get resource usage information for the primary unit using the OIDs: 

```shell
snmpget -v2c -c Community 10.11.101.102 1.3.6.1.4.1.12356.101.13.2.1.1.3.1  
snmpget -v2c -c Community 10.11.101.102 1.3.6.1.4.1.12356.101.13.2.1.1.4.1  
snmpget -v2c -c Community 10.11.101.102 1.3.6.1.4.1.12356.101.13.2.1.1.5.1 
```

# Firewall local-in policies for the reserved management interface

Enabling ha-mgmt-intf-only applies the local-in policy only to the VDOM that contains the reserved management interface. The incoming interface is set to match any interface in the VDOM. 

# To add local-in policies for the reserved management interface:

```txt
config firewalllocal-in-policy edit0 setha-mgmt-intf-onlyenable setintfany setsrcaddrinternal-net setdstaddrmgmt-int setactionaccept setserviceHTTPS set schedule weekdays next   
end 
```

# NTP over reserved management interfaces

When NTP is enabled in an HA cluster, the primary unit will always be the unit to contact the NTP server and synchronize system time to the secondary units over the HA heartbeat interface. However, in the event that the primary should contact the NTP server over the HA reserved management interface, then the ha-direct option should be enabled under the config system ha settings. 

```txt
config system interface edit port5 set ip 172.16.79.46 255.255.255.0 
```

```txt
next end 
```

```tcl
config system ha  
set group-name FGT-HA  
set mode a-p  
set password******************  
set ha-mgmt-status enable  
config ha-mgmt-interfaces  
edit 1  
set interface port5  
set gateway 172.16.79.1  
next  
end  
set ha-direct enable  
end 
```

```txt
config system ntp set ntpsync enable set syncinterval 5 end 
```

# In-band management

In-band management IP addresses are an alternative to reserved HA management interfaces, and do not require reserving an interface exclusively for management access. They can be added to multiple interfaces on each cluster unit. 

The in-band management IP address is accessible from the network that the cluster interface is connected to. It should be in the same subnet as the interface that you are adding it to. It cannot be in the same subnet as other interface IP addresses. 

In-band management interfaces support ping, HTTP, HTTPS, and SNMP administrative access options. 

Primary and secondary units can respond on the management IP to traffic from different networks by using the routing table. The secondary unit uses the kernel routing table synchronized from the primary to route the traffic. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/c3c043578e4037e86a06395d9934b53e462c02635b392884ac290b13d8709aa9.jpg)


In-band management IP address configuration is not synchronized to other cluster units. 

To add an in-band management IP address to port23 with HTTPS, SSH, and SNMP access: 

```txt
config system interface  
edit port23  
set ip 172.25.12.1/24  
set management-ip 172.25.12.5/24  
set allowaccess https ssh snmp 
```

next end 

# Upgrading FortiGates in an HA cluster

You can upgrade the firmware on an HA cluster in the same way as on a standalone FortiGate. During a firmware upgrade, the cluster upgrades the primary unit and all of the subordinate units to the new firmware image. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/8aa2eba384df6b6a669b1a3e4a0b271ead009aa51cba73b486dffd22652e1c03.jpg)


Before upgrading a cluster, back up your configuration (Configuration backups and reset on page 3952), schedule a maintenance window, and make sure that you are using a supported upgrade path (https://docs.fortinet.com/upgrade-tool). 

# Uninterrupted upgrade

An uninterrupted upgrade occurs without interrupting communication in the physical or virtual cluster. 

To upgrade the cluster firmware without interrupting communication, use the following steps. These steps are transparent to the user and the network, and might result in the cluster selecting a new primary unit. 

1. The administrator uploads a new firmware image using the GUI or CLI. See Upgrading individual devices on page 3466 for details. 

2. The firmware is upgraded on all of the subordinate units. 

3. A new primary unit is selected from the upgraded subordinates. 

4. The firmware is upgraded on the former primary unit. 

5. Primary unit selection occurs, according to the standard primary unit selection process. 

If all of the subordinate units crash or otherwise stop responding during the upgrade process, the primary unit will continue to operate normally, and will not be upgraded until at least one subordinate rejoins the cluster. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/478b96a0b8803fa3544ba7fa30c110626ab2e63d0106c79f2d7f34efde8668aa.jpg)


Uninterrupted upgrade does not guarantee that reboots will stagger after changes to CLI settings that require a reboot. Changing settings in the CLI that require a reboot will typically display a warning, such as: 

The configuration will take effect after system reboot. Do you want to continue? (y/n) 

This can result in all of the cluster units rebooting at the same time. 

# Interrupted upgrade

An interrupted upgrade upgrades all cluster members at the same time. This takes less time than an uninterrupted upgrade, but it interrupts communication in the cluster. Interrupted upgrade is disabled by default. 

# To enable interrupted upgrade:

```batch
config system haset upgrade-mode simultaneousend 
```

# Distributed HA clusters

FGCP HA supports cluster units installed in different physical locations to achieve geo-redundancy. This may be desirable in large enterprises that deploy multiple data centers and network infrastructure to prevent interruptions caused by downtime in one location or region. Distributed clusters (or geographically distributed clusters) can have cluster units in different rooms in the same building, different buildings in the same location, or different geographical regions (cities, countries, or continents). When disruption is detected in one location, traffic can be routed to another location and failed over to the HA unit in the same cluster to prevent major downtime. 

Just like any FGCP HA cluster, distributed clusters require heartbeat communication between cluster units over a Layer 2 network. In a distributed cluster, this heartbeat communication can take place over a dedicated lease-line, MPLS, or other L2 WAN solutions. Most Data Center Interconnect (DCI) or MPLSbased solutions that support Layer 2 extensions between the remote data centers should also support HA heartbeat communication between the FortiGates in the distributed locations. 

For more information about FGCP HA heartbeats, see HA heartbeat interface on page 3591. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/fbe4f8cb9d87a0f42da8d1b44144d92057426cae35e7edd36e3a5b45953577ae.jpg)


Because of the possible distance between the cluster members, it may take longer for heartbeat packets to be transmitted between cluster units. If the time it takes and the possible latency and packet losses cause the configured heartbeat lost threshold to be exceeded, then a split brain scenario can occur (see Split brain scenario). 

To avoid this, you can increase the heartbeat interval (the time between the sending of heartbeat packets) so that the cluster expects extra time between heartbeat packets. A general rule is to configure the failover time to be longer than the maximum latency. You could also increase the hb-lost-threshold, which is the number of lost heartbeats to signal a failure, in order to tolerate losing more heartbeat packets if the network connection is less reliable. 

# To configure the heartbeat interval and lost threshold:

```txt
config system ha
    set hb-interval <integer>
    set hb-lost-threshold <integer>
end 
```

A longer interval and threshold can lead to slower failover time, and a shorter interval and threshold may lead to false positives. Therefore, these settings should be fine-tuned based on individual network scenarios. Additional options include: 

l Using multiple heartbeat interfaces and different link paths for heartbeat packets to optimize HA heartbeat communication. 

l Configuring QoS on the links used for HA heartbeat traffic to make sure heartbeat communication has the highest priority. 

For information about changing the heartbeat interval and other heartbeat related settings, see Modifying heartbeat timing. 

# HA between remote sites over managed FortiSwitches

In a multi-site FortiGate HA topology that uses managed FortiSwitches in a multi-chassis link aggregation group (MCLAG) to connect between sites, HA heartbeat signals can be sent through the switch layer of the FortiSwitches, instead of through back-to-back links between the heartbeat interfaces. This means that two fiber connections can be used, instead of four (two back-to-back heartbeat fiber connections and two connections for the FortiSwitches). The FortiSwitches can be different models, but must all support MCLAG and be running version 6.4.2 or later. 

This example shows how to configure heartbeat VLANs to assign to the access ports that the heartbeat interfaces connect to, passing over the trunk between the FortiSwitches on the two sites. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/56cfa4e10ecd29ea3b502e3550e5014797a92a8ce9c8150a6e1f9be3db8d6023.jpg)


FortiGate HA is with two FortiGates in separate locations and the switch layer connection between the FortiSwitches is used for the heartbeat signal. 

# To configure the example:

1. Disconnect the physical connections between Site 1 and Site 2: 

l Disconnect the cable on Site 1 FSW-1 port 12. 

l Disconnect the cable on Site 1 FSW-2 port 10. 

2. Configure Site 1: 

a. On the FortiGate, go to WiFi & Switch Controller $>$ FortiLink Interface and configure FortiLink: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/bc6137f6844c09d0b2d3ddaf525da74a10fdf7d6cec222166c48cc93313ba9c7.jpg)


b. Go to System > HA and configure HA: 

i. Set the heartbeat ports to the ports that are connected to FortiSwitch. 

ii. Adjust the priority and enable override so that this FortiGate becomes the primary. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/96dacbcd9e58eae276600db91d52bc4430b4aba93e9033473245f64e804afbd5.jpg)


c. Go to WiFi & Switch Controller $>$ FortiSwitch VLANs and create switch VLANs that are dedicated to each FortiGate HA heartbeat interface between the two FortiGates: Heartbeat VLAN 1000 and Heartbeat VLAN 1100. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/435d9fa1e9e8e19d5b270665efc9f0ec3ffed39b2a562cab18388b83a8a52ae2.jpg)


d. Assign the native VLAN of the switch ports that are connected to the heartbeat ports to the created VLAN. Each HA heartbeat should be in its own VLAN. 

i. Go to WiFi & Switch Controller $>$ FortiSwitch Ports. 

ii. In the Native VLAN column for the heartbeat port that is connected to FSW-1, click the edit icon and select the Heartbeat VLAN. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/5fd47c12c01ea3bfa9e59aec01c6481a2686872abda25aa256df8d453d60ac83.jpg)


iii. In the Native VLAN column for the heartbeat port that is connected to FSW-2, click the edit icon and select the Heartbeat2 VLAN. 

e. On each FortiSwitch, enable MCLAG-ICL on the trunk port: 

```txt
config switch trunk edit D243Z17000032-0 set mclag-icl enable next end 
```

3. Configure Site 2 the same as Site 1, except set the HA priority so that the FortiGate becomes the secondary. 

4. Disconnect the physical connections for FortiGate HA and FortiLink interfaces on Site 2: 

l Disconnect the cable on Site 2 FSW-1 ports 47 and 48. 

l Disconnect the cable on Site 2 FSW-2 ports 47 and 48. 

5. Connect cables between the FortiSwitch MCLAG in Site 1 and Site 2: 

l Connect a cable from Site 1 FSW-1 port 12 to Site 2 FSW-1 port 22. 

l Connect a cable from Site 1 FSW-2 port 10 to Site 2 FSW-2 port 20. 

6. On all of the FortiSwitches, configure the auto-isl-port-group. The group must match on both sides. 

a. Site 1 FSW-1: 

Set members to the port that is connected to Site 2 FSW-1: 

```txt
config switch auto-isl-port-group edit 1 set members port12 next end 
```

b.  Site 1 FSW-2: 

Set members to the port that is connected to Site 1 FSW-1: 

```txt
config switch auto-isl-port-group edit 1 set members port22 next end 
```

c.  Site 2 FSW-1: 

Set members to the port that is connected to Site 2 FSW-2: 

```txt
config switch auto-isl-port-group edit 1 set members port10 next end 
```

d.  Site 2 FSW-2: 

Set members to the port that is connected to Site 1 FSW-2: 

```txt
config switch auto-isl-port-group edit 1 set members port20 next end 
```

7. Connect the FortiGate HA and FortiLink interface connections on Site 2. 

8. Configure a firewall policy and route for traffic so that the client can reach the internet. 

9. Wait for HA to finish synchronizing and for all of the FortiSwitches to come online, then on FortiGate-1, go to WiFi & Switch Controller $>$ Managed FortiSwitches and select the Topology view from the dropdown on the right. 

The page should look similar to the following: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/f09d0fb54beef7936ef86f54d899b43e2f57b0ec8c95ca4f0955ffa22f2f8d6c.jpg)



Topology-


# To test the configuration to confirm what happens when there is a failover:

1. On both PC-1 and PC-2, access the internet and monitor traffic. The traffic should be going through the primary FortiGate. 

2. Perform a continuous ping to an outside IP address, then reboot any one of the FortiSwitches. 

Traffic from both Site 1 and Site 2 to the internet should be recovered in approximately five seconds. 

3. Perform a continuous ping to an outside IP address, then force an HA failover (see Force HA failover for testing and demonstrations on page 3656). 

Traffic from both Site 1 and Site 2 to the internet should be recovered in approximately five seconds. 

4. After an HA failover, on the new primary FortiGate, go to WiFi & Switch Controller $>$ Managed FortiSwitch. 

The switch layer tiering will be changed so that the directly connected FortiSwitches are at the top of the topology. 

# HA using a hardware switch to replace a physical switch

An HA cluster can be deployed without physical switches connecting the traffic interfaces on the primary and secondary members. This setup may be desirable in certain environments where the network infrastructure must be kept to a bare minimum. 

Generally, using a hardware switch to replace a physical switch is not recommended, as it offers no redundancy or interface monitoring. If one FortiGate loses power, all of the clients connected to that FortiGate device cannot go to another device until that FortiGate recovers. A hardware switch cannot be used as a monitor interface in HA. Any incoming or outgoing link failures on hardware member interfaces will not trigger failover; this can affect traffic. Therefore, assess your environment thoroughly before applying this solution. 

# Examples

The examples use the following topology: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/c70ea50a908041cc01485fe9224eb20be673409459b6402d1266c2fd32cf60d2.jpg)


# Traffic between hardware switches

When using Hardware switch in HA environment, a client device connected to the hardware switch on the primary FortiGate can communicate with client devices connected to the hardware switch on secondary FortiGates as long as there is a direct connection between the two switches. 

# To configure the FortiGate devices:

1. Connect the LAN side of the FortiGate cluster as shown in the topology diagram. 

2. On each FortiGate, configure HA: 

```txt
config system ha  
set mode a-a  
set group-name Example_cluster  
set password ***  
set hbdev ha1 10 ha2 20  
end 
```

3. On the primary FortiGate, configure the hardware switch: 

```txt
config system virtual-switch  
edit Hardware-SW  
set physical-switch sw0  
config port  
edit port3  
next  
edit port4  
next  
end  
next 
```

4. On each FortiGate, configure the IP addresses on the hardware switches: 

```txt
config system interface  
edit Hardware-SW  
set ip 192.168.10.1 255.255.255.0  
set allowaccess ping ssh http https  
next  
end 
```

After configuring the hardware switches, PC1 and PC2 can now communicate with each other. 

# Traffic passes through FortiGate

If client device needs to send traffic through the FortiGate, additional firewall configuration on the FortiGate is required. 

All traffic from the hardware switches on either the primary or secondary FortiGate reaches the primary FortiGate first. The traffic is then directed according to the HA mode and firewall configuration. 

On the WAN side, in order for both HA members to reach the upstream router without connecting to a switch, a hardware switch must be configured with a direct connection between the cluster members. 

# To configure the FortiGate devices:

1. Connect the WAN side of the FortiGate cluster as shown in the topology diagram. 

2. On the primary FortiGate, configure another hardware switch for the WAN connection: 

```txt
config system virtual-switch  
edit Hardware-SW2  
set physical-switch sw0  
config port  
edit port1  
next  
edit port2  
next  
end  
next 
```

3. On each FortiGate, configure the IP addresses on the hardware switch: 

```txt
config system interface  
edit Hardware-SW2  
set ip 172.16.200.1 255.255.255.0  
set allowaccess ping ssh http https  
next  
end 
```

4. On each FortiGate, configure a firewall policy: 

```tcl
config firewall policy  
edit 1  
set srcintf Hardware-SW  
set dstintf Hardware-SW2  
set srcaddr all  
set dstaddr all  
set service ALL  
set action accept  
set schedule always  
set nat enable  
next  
end 
```

5. On each FortiGate, configure a static route: 

```txt
config router static  
edit 1  
set device Hardware-SW2  
set gateway 172.16.200.254  
next  
end 
```

Traffic from PC1 and PC2 can now reach destinations outside of the FortiGate cluster. 

# VDOM exceptions

VDOM exceptions are settings that can be selected for specific VDOMs or all VDOMs that are not synchronized to other HA members. This can be required when cluster members are not in the same physical location, subnets, or availability zones in a cloud environment. 

Some examples of possible use cases include: 

l You use different source IP addresses for FortiAnalyzer logging from each cluster member. See Override FortiAnalyzer and syslog server settings on page 3650 for more information. 

l You need to keep management interfaces that have specific VIPs or local subnets that cannot transfer from being synchronized. 

l In a unicast HA cluster in the cloud, you use NAT with different IP pools in different subnets, so IP pools must be exempt. 

l In a unicast HA cluster in the cloud, when HA members have different interface IPs, the local gateway (local-gw) used to define the local end of the VPN tunnel may need to be specified individually for IPsec tunnel failover to occur. 

When a VDOM exception is configured, the object will not be synchronized between the primary and secondary devices when the HA forms. Different options can be configured for every object. 

When VDOM mode is disabled, the configured object is excluded for the entire device. To define a scope, VDOM mode must be enabled and the object must be configurable in a VDOM. 

VDOM exceptions are synchronized to other HA cluster members. 

# To configure VDOM exceptions:

```txt
config global
    config system vdom-exception
    edit 1
        set object <object name>
        set scope {all* | inclusive | exclusive}
        set vdom <vdom name>
    next
end
end 
```

```txt
object The name of the configuration object that can be configured independently for some or all of the VDOMs. See Objects on page 3649 for a list of available settings and resources. scope Determine if the specified object is configured independently for all VDOMs or a subset of VDOMs. 
```

l all: Configure the object independently on all VDOMs. 

l inclusive: Configure the object independently only on the specified VDOMs. 

l exclusive: Configure the object independently on all of the VDOMs that are not specified. 

vdom The names of the VDOMs that are included or excluded. 

# Objects

The following settings and resources can be exempt from synchronization in an HA cluster: 

log.fortianalyzer.setting 

user.radius 

log.fortianalyzer.override-setting systeminterface\*   
log.fortianalyzer2.settinging vpn.ipsec.phase1-interface\*   
log.fortianalyzer2.override-setting vpn.ipsec.phase2-interface\*   
log.fortianalyzer3.settinging router.bgp\*   
log.fortianalyzer3.override-setting router-route-map\*   
log.fortianalyzer-cloud.settinging router_prefix-list\*   
log.fortianalyzer-cloud.override-setting firewall.ippool\*   
log.syslogd.settinging firewall.ippool6\*   
log.syslogd.override-setting router-static\*   
log.syslogd2.settinging router(static) $6^{*}$ log.syslogd2.override-setting firewall.vip\*   
log.syslogd3.settinging firewall.vip6\*   
log.syslogd3.override-setting system.sdwan\*   
log.syslogd4.settinging system.sami\*   
log.syslogd4.override-setting router.policy\*   
system.central-management router-policy6\*   
system.csv 

* This setting can only be configured on cloud VMs. 

# Override FortiAnalyzer and syslog server settings

In an HA cluster, secondary devices can be configured to use different FortiAnalyzer devices and syslog servers than the primary device. VDOMs can also override global syslog server settings. 

# Configure a different syslog server on a secondary HA device

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/6a53a6eaa6eb6cc39371d0c1c2673d9be2a378930b98684d9bd86591df880cb9.jpg)


# To configure the primary HA device:

1. Configure a global syslog server: 

```txt
config global  
    config log syslog setting  
    set status enable  
    set server 172.16.200.44  
    set facility local6  
    set format default  
    end  
end 
```

2. Set up a VDOM exception to enable setting the global syslog server on the secondary HA device: 

```txt
config global
    config system vdom-exception
    edit 1
    set object log.syslogd.setting
    next
    end
end 
```

# To configure the secondary HA device:

1. Configure a global syslog server: 

```txt
config global  
    config log syslogd setting  
    set status enable  
    set server 172.16.200.55  
    set facility local5  
    end  
end 
```

2. After the primary and secondary device synchronize, generate logs on the secondary device. 

# To confirm that logs are been sent to the syslog server configured on the secondary device:

1. On the primary device, retrieve the following packet capture from the secondary device's syslog server: 

```txt
diagnose sniffer packet any "host 172.16.200.55" 6   
interfaces=[any]   
filters=[host 172.16.200.55]   
266.859494 port2 out 172.16.200.2.7434 -> 172.16.200.55.514: udp 278   
0x0000 0000 0000 0000 0009 0f09 0004 0800 4500 .2....@..... E.   
0x0010 0132 f3c7 0000 4011 9d98 ac10 c802 ac10 .7.....K.<174>d   
0x0020 c837 1d0a 0202 011e 4b05 3c31 3734 3e64 ate=2020-03-14.t   
0x0030 6174 653d 3230 3230 2d30 332d 3134 2074 ime=12:00:05.dev   
0x0040 696d 653d 3132 3a30 303a 3035 2064 6576 ime=12:00:05.dev   
0x0050 6e61 6d65 3d22 466f 7274 6947 6174 652d name="FGT-81E-Sl 
```

<table><tr><td>0x0060</td><td>3831</td><td>455f</td><td>4122</td><td>2064</td><td>6576</td><td>6964</td><td>3d22</td><td>4647</td><td>ave-A&quot;.devid=&quot;FG</td></tr><tr><td>0x0070</td><td>5438</td><td>3145</td><td>3451</td><td>3136</td><td>3030</td><td>3030</td><td>3438</td><td>2220</td><td>T81E4Q16000048&quot;.</td></tr><tr><td>0x0080</td><td>6c6f</td><td>6769</td><td>643d</td><td>2230</td><td>3130</td><td>3030</td><td>3230</td><td>3032</td><td>logid=&quot;010002002</td></tr><tr><td>0x0090</td><td>3722</td><td>2074</td><td>7970</td><td>653d</td><td>2265</td><td>7665</td><td>6e74</td><td>2220</td><td>7&quot;.type=&quot;event&quot;.</td></tr><tr><td>0x00a0</td><td>7375</td><td>6274</td><td>7970</td><td>653d</td><td>2273</td><td>7973</td><td>7465</td><td>6d22</td><td>subtype=&quot;system&quot;</td></tr><tr><td>0x00b0</td><td>206c</td><td>6576</td><td>656c</td><td>3d22</td><td>696e</td><td>666f</td><td>726d</td><td>6174</td><td>.level=&quot;informat</td></tr><tr><td>0x00c0</td><td>696f</td><td>6e22</td><td>2076</td><td>643d</td><td>2276</td><td>646f</td><td>6d31</td><td>2220</td><td>ion&quot;.vd=&quot;vdom1&quot;.</td></tr><tr><td>0x00d0</td><td>6576</td><td>656e</td><td>7474</td><td>696d</td><td>653d</td><td>3135</td><td>3834</td><td>3231</td><td>eventtime=158421</td></tr><tr><td>0x00e0</td><td>3234</td><td>3035</td><td>3835</td><td>3938</td><td>3335</td><td>3639</td><td>3120</td><td>747a</td><td>2405859835691.tz</td></tr><tr><td>0x00f0</td><td>3d22</td><td>2d30</td><td>3730</td><td>3022</td><td>206c</td><td>6f67</td><td>6465</td><td>7363</td><td>=-0700&quot;.logdesc</td></tr><tr><td>0x0100</td><td>3d22</td><td>4f75</td><td>7464</td><td>6174</td><td>6564</td><td>2072</td><td>6570</td><td>6f72</td><td>=&quot;Outdated.report&quot;</td></tr><tr><td>0x0110</td><td>7420</td><td>6669</td><td>6c65</td><td>7320</td><td>6465</td><td>6c65</td><td>7465</td><td>6422</td><td>t.filesdeleted&quot;</td></tr><tr><td>0x0120</td><td>206d</td><td>7367</td><td>3d22</td><td>4465</td><td>6c65</td><td>7465</td><td>2031</td><td>206f</td><td>.msg=&quot;Delete.1.o</td></tr><tr><td>0x0130</td><td>6c64</td><td>2072</td><td>6570</td><td>6f72</td><td>7420</td><td>6669</td><td>6c65</td><td>7322</td><td>ld.report.files&quot;</td></tr></table>

# Configure a different syslog server in the root VDOM on a secondary HA device

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/a6c49adc10efd99d97f2e6805059906aeb73f7ba97463fa9eb5ec3987f12f980.jpg)



Secondary FortiGate


# To configure the primary HA device:

1. Configure a global syslog server: 

```txt
config global  
    config log syslog setting  
    set status enable  
    set server 172.16.200.44  
    set facility local6  
    set format default  
    end  
end 
```

2. Set up a VDOM exception to enable syslog-override in the secondary HA device root VDOM: 

```txt
config global
    config system vdom-exception
    edit 1
    set object log.syslogd.override-setting
    set scope inclusive
    set vdom root
    next
    end
end 
```

3. In the VDOM, enable syslog-override in the log settings, and set up the override syslog server: 

```ruby
config root  
    config log setting  
    set syslog-override enable  
    end  
    config log syslog override-setting  
    set status enable  
    set server 172.16.200.44  
    set facility local6  
    set format default  
    end  
end 
```

After syslog-override is enabled, an override syslog server must be configured, as logs will not be sent to the global syslog server. 

# To configure the secondary HA device:

1. Configure an override syslog server in the root VDOM: 

```txt
config root  
    config log syslogd override-setting  
    set status enable  
    set server 172.16.200.55  
    set facility local5  
    set format default  
    end  
end 
```

2. After the primary and secondary device synchronize, generate logs in the root VDOM on the secondary device. 

# To confirm that logs are been sent to the syslog server configured for the root VDOM on the secondary device:

1. On the primary device, retrieve the following packet capture from the syslog server configured in the root VDOM on the secondary device: 

```txt
diagnose sniffer packet any "host 172.16.200.55" 6 interfaces=[any] filters=[host 172.16.200.55] 
```

```asm
156.759696 port2 out 172.16.200.2.1165 -> 172.16.200.55.514: udp 277  
0x0000 0000 0000 0000 0009 0f09 0004 0800 4500  
0x0010 0131 f398 0000 4011 9dc8 ac10 c802 ac10  
0x0020 c837 048d 0202 011d af5f 3c31 3734 3e64  
0x0030 6174 653d 3230 3230 2d30 332d 3134 2074  
0x0040 696d 653d 3131 3a33 353a 3035 2064 6576  
0x0050 6e61 6d65 3d22 466f 7274 6947 6174 652d  
0x0060 3831 455f 4122 2064 6576 6964 3d22 4647  
0x0070 5438 3145 3451 3136 3030 3030 3438 2220  
0x0080 6c6f 6769 643d 2230 3130 3030 3230 3032  
0x0090 3722 2074 7970 653d 2265 7665 6e74 2220  
0x00a0 7375 6274 7970 653d 2273 7973 7465 6d22  
0x00b0 206c 6576 656c 3d22 696e 666f 726d 6174  
0x00c0 696f 6e22 2076 643d 2272 6f6f 7422 2065  
0x00d0 7665 6e74 7469 6d65 3d31 3538 3432 3130  
0x00e0 3930 3537 3539 3334 3132 3632 2074 7a3d  
0x00f0 222d 3037 3030 2220 6c6f 6764 6573 633d  
0x0100 224f 7574 6461 7465 6420 7265 706f 7274  
0x0110 2066 696c 6573 2064 656c 6574 6564 2220  
0x0120 6d73 673d 2244 656c 6574 6520 3220 6f6c  
0x0130 642o 7265 7o6f 7274 2O66 696c 
```

# Routing NetFlow data over the HA management interface

In an HA environment, the ha-direct option allows data from services such as syslog, FortiAnalyzer, SNMP, and NetFlow to be routed over the outgoing interface. 

The following example shows how NetFlow data can be routed over the HA management interface mgmt1. 

# To route NetFlow data over the HA management interface:

1. On the primary unit (FortiGate A), configure the HA and mgmt1 interface settings: 

```tcl
(global) # config system ha  
set group-name "test-ha"  
set mode a-p  
set password******************  
set hbdev "port6" 50  
set hb-interval 4  
set hb-lost-threshold 10  
set session-pickup enable  
set ha-mgmt-status enable  
config ha-mgmt-interfaces  
edit 1  
set interface "mgmt1"  
next  
end  
set override enable  
set priority 200 
```

```txt
setha-direct enable end 
```

```txt
(global) # config system interface  
edit "mgmt1"  
set ip 10.6.30.111 255.255.255.0  
set allowaccess ping https ssh http telnet fgfm  
set type physical  
set dedicated-to management  
set role lan  
set snmp-index 1  
next  
end 
```

2. On the secondary unit (FortiGate B), configure the HA and mgmt1 interface settings: 

```txt
(global) # config system ha  
set group-name "test-ha"  
set mode a-p  
set password******************  
set hbdev "port6" 50  
set hb-interval 4  
set hb-lost-threshold 10  
set session-pickup enable  
set ha-mgmt-status enable  
config ha-mgmt-interfaces  
edit 1  
set interface "mgmt1"  
next  
end  
set override enable  
set priority 100  
set ha-direct enable  
end 
```

```txt
(global) # config system interface  
edit "mgmt1"  
set ip 10.6.30.112 255.255.255.0  
set allowaccess ping https ssh http telnet fgfm  
set type physical  
set dedicated-to management  
set role lan  
set snmp-index 1  
next  
end 
```

3. On the primary unit (FortiGate A), configure the NetFlow setting: 

```txt
(global) # config system netflow set collector-ip 10.6.30.59 end 
```

4. Verify that NetFlow uses the mgmt1 IP: 

```txt
(global) # diagnose test application sflowd 3 
```

5. Verify that the NetFlow packets are being sent by the mgmt1 IP: 

```txt
(vdom1) # diagnose sniffer packet any 'udp and port 2055' 4 interfaces=[any] filters=[udp and port 2055]  
8.397265 mgmt1 out 10.6.30.111.1992 -> 10.6.30.59.2055: udp 60  
23.392175 mgmt1 out 10.6.30.111.1992 -> 10.6.30.59.2055: udp 188  
23.392189 mgmt1 out 10.6.30.111.1992 -> 10.6.30.59.2055: udp 60  
...  
3 packets received by filter  
0 packets dropped by kernel 
```

6. On the secondary device (FortiGate B), change the priority so that it becomes the primary: 

```txt
(global) # config system has set priority 250 end 
```

7. Verify the NetFlow status on FortiGate A, which is using the new primary's mgmt1 IP: 

```txt
(global) # diagnose test application sflowd 3 
```

8. Verify that the NetFlow packets use the new source IP on FortiGate B: 

```txt
(vdom1) # diagnose sniffer packet any 'udp and port 2055' 4 interfaces=[any] filters=[udp and port 2055] 7.579574 mgt1 out 10.6.30.112.3579 -> 10.6.30.59.2055: udp 60 22.581830 mgt1 out 10.6.30.112.3579 -> 10.6.30.59.2055: udp 60 29.038336 mgt1 out 10.6.30.112.3579 -> 10.6.30.59.2055: udp 1140 ^C 3 packets received by filter 0 packets dropped by kernel 
```

# Force HA failover for testing and demonstrations

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/14eaa4e58d503b6352c2b4edd257fecd66c1ad6b6e9e626bdae98c00c9eb76e8.jpg)


This command should only be used for testing, troubleshooting, maintenance, and demonstrations. 

Do not use it in a live production environment outside of an active maintenance window. 

HA failover can be forced on an HA primary device. The device will stay in a failover state (secondary) regardless of the conditions. The only way to remove the failover status is by manually turning it off. 

# Syntax

```txt
execute ha failover set <cluster_id> execute ha failover unset <cluster_id> 
```

# Variable

# Description

<cluster_id> 

The cluster ID is 1 for any cluster that is not in virtual cluster mode, and can be 1 or 2 if virtual cluster mode is enabled. 

# Example

# To manually force an HA failover:

execute ha failover set 1   
Caution: This command will trigger an HA failover.   
It is intended for testing purposes..   
Do you want to continue? $(y / n)y$ 

# To view the failover status:

```txt
execute ha failover status failover status: set 
```

# To view the system status of a device in forced HA failover:

get system ha status   
HA Health Status: OK   
Model: FortiGate-300D   
Group Name:   
Group ID: 240   
Debug: 0   
Cluster Uptime: 0 days 2:11:46   
Cluster state change time: 2020-03-12 17:38:04   
Primary selected using: <2020/03/12 17:38:04> FGT3HD3914800153 is selected as the primary because EXE_FAIL_OVER flag is set on peer member FGT3HD3914800069. <2020/03/12 15:27:26> FGT3HD3914800069 is selected as the primary because it has the largest value of override priority.   
ses_pickup: disable   
override: enable   
Configuration Status: FGT3HD3914800069(updated 4 seconds ago): in-sync FGT3HD3914800153(updated 3 seconds ago): in-sync   
System Usage stats: FGT3HD3914800069(updated 4 seconds ago): sessions=5, average-cpu-user/nice/system/idle $= 0\% /0\% /0\% /100\%$ , memory $= 30\%$ FGT3HD3914800153(updated 3 seconds ago): sessions=41, average-cpu-user/nice/system/idle $= 0\% /0\% /0\% /99\%$ , memory $= 30\%$ HBDEV stats: FGT3HD3914800069(updated 4 seconds ago): port3: physical/1000auto, up, rx-bytes/packets/dropped errors=15914162/42929/0/0, tx=15681840/39505/0/0 port5: physical/1000auto, up, rx-bytes/packets/dropped/issues=17670346/52854/0/0, tx=20198409/54692/0/0 

```typescript
FGT3HD3914800153(updated 3 seconds ago): port3: physical/1000auto, up, rx-bytes/packets/dropped/errors=16636700/45544/0/0, tx=15529791/39512/0/0 port5: physical/1000auto, up, rx-bytes/packets/dropped/errors=20199928/54699/0/0, tx=17672146/52862/0/0 Secondary: FortiGate-300D , FGT3HD3914800069, HA cluster index = 1 Primary: FortiGate-300D , FGT3HD3914800153, HA cluster index = 0 number of vcluster: 1 vcluster 1: standby 169.254.0.1 Secondary: FGT3HD3914800069, HA operating index = 1 Primary: FGT3HD3914800153, HA operating index = 0 
```

# To stop the failover status:

execute ha failover unset 1   
Caution: This command may trigger an HA failover.   
It is intended for testing purposes.   
Do you want to continue? $(y / n)y$ 

# To view the system status of a device after forced HA failover is disabled:

get system ha status   
HA Health Status: OK   
Model: FortiGate-300D   
Mode: HA A-P   
Group Name:   
Group ID: 240   
Debug: 0   
Cluster Uptime: 0 days 2:14:55   
Cluster state change time: 2020-03-12 17:42:17   
Primary selected using: <2020/03/12 17:42:17> FGT3HD3914800069 is selected as the primary because it has the largest value of override priority. <2020/03/12 17:38:04> FGT3HD3914800153 is selected as the primary because EXE_FAIL_OVER flag is set on peer member FGT3HD3914800069. <2020/03/12 15:27:26> FGT3HD3914800069 is selected as the primary because it has the largest value of override priority.   
ses_pickup: disable   
override: enable   
Configuration Status: FGT3HD3914800069(updated 3 seconds ago): in-sync FGT3HD3914800153(updated 2 seconds ago): in-sync   
System Usage stats: FGT3HD3914800069(updated 3 seconds ago): sessions=0, average-cpu-user/nice/system/idle $= 0\% /0\% /0\% /100\%$ , memory $= 30\%$ FGT3HD3914800153(updated 2 seconds ago): sessions=38, average-cpu-user/nice/system/idle $= 0\% /0\% /0\% /100\%$ , memory $= 30\%$ HBDEV stats: FGT3HD3914800069(updated 3 seconds ago): port3: physical/1000auto, up, rx-bytes/packets/dropped errors=16302442/43964/0/0, tx=16053848/40454/0/0 

```txt
port5: physical/1000auto, up, rx-bytes/packets/dropped errors=18161941/54088/0/0, tx=20615650/55877/0/0 FGT3HD3914800153(updated 2 seconds ago): port3: physical/1000auto, up, rx-bytes/packets/dropped errors=17033009/46641/0/0, tx=15907891/40462/0/0 port5: physical/1000auto, up, rx-bytes/packets/dropped errors=20617180/55881/0/0, tx=18163135/54091/0/0 Primary: FortiGate-300D , FGT3HD3914800069, HA cluster index = 1 Secondary: FortiGate-300D , FGT3HD3914800153, HA cluster index = 0 number of vcluster: 1 vcluster 1: work 169.254.0.2 Primary: FGT3HD3914800069, HA operating index = 0 Secondary: FGT3HD3914800153, HA operating index = 1 
```

# Disabling stateful SCTP inspection

There is an option in FortiOS to disable stateful SCTP inspection. This option is useful when FortiGates are deployed in a high availability (HA) cluster that uses the FortiGate Clustering Protocol (FGCP) and virtual clustering in a multihoming topology. In this configuration, the primary stream control transmission protocol (SCTP) path traverses the primary FortiGate node by using its active VDOM (for example, VDOM1), and the backup SCTP path traverses the other passive FortiGate node by using its active VDOM (for example, VDOM2). 

When stateful SCTP inspection is enabled, SCTP heartbeat traffic fails by means of the backup path because the primary path goes through a different platform and VDOM. Since there is no state sharing between VDOMs, the passive FortiGate is unaware of the original SCTP session and drops the heartbeats because of no associated sessions. When stateful SCTP inspection is disabled, the passive node permits the SCTP heartbeats to pass. 

When set to enable, SCTP session creation without SCTP INIT is enabled. When set to disable, SCTP session creation without SCTP INIT is disabled (this is the default setting): 

```txt
config system settings
    set sctp-session-without-init {enable | disable}
end 
```

The following is an example topology and scenario: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/c48a1118b79936a2ab4e1bc775ebf62a31c2b5067daa372ed63a3cf1c92dccfc.jpg)


In this example, FGT_A and FGT_B are in HA a-p mode with two virtual clusters. Two primaries exist on different FortiGate units. PC1 eth1 can access PC5 eth1 through VDOM1, and PC1 eth2 can access PC5 eth2 through VDOM2. 

On PC5, to listen for an SCTP connection: 

```batch
sctp_darn -H 172.16.200.55 -B 172.17.200.55 -P 2500 -l 
```

On PC1, to start an SCTP connection: 

```batch
sctp_darn -H 10.1.100.11 -B 20.1.100.11 -P 2600 -c 172.16.200.55 -c 172.17.200.55 -p 2500 -s 
```

An SCTP four-way handshake is on one VDOM, and a session is created on that VDOM. With the default configuration, there is no session on any other VDOM, and the heartbeat on another path (another VDOM) is dropped. After enabling sctp-session-without-init, the other VDOM creates the session when it receives the heartbeat, and the heartbeat is forwarded: 

```txt
config system settings set sctp-session-without-init enable end 
```

# Resume IPS scanning of ICCP traffic after HA failover

After HA failover occurs, the IPS engine will resume processing ICCP sessions and keep the traffic going on the new primary unit. session-pickup must be enabled in an active-passive cluster to pick up the ICCP sessions. 

# Example

The following example uses an active-passive cluster. See HA active-passive cluster setup on page 3601 for more information. 

# To configure HA:

```txt
config system ha  
set group-name "HA-APP"  
set mode a-p  
set password ***  
set hbdev "port3" 100  
set session-pickup enable  
set override enable  
end 
```

# Session states before failover

When HA is working, the ICCP session information is stored in the HA session cache on the secondary FortiGate. 

# To verify the HA session cache on the secondary FortiGate:

diagnose ips share list   
HA Session Cache client=10.1.100.178:57218 server=172.16.200.177:102 service $= 39$ ,ignore_app_after $\coloneqq 0$ ,last_app $= 76919$ ,buffer_len $= 32$ stock tags: nr $= 981$ ,hash $\equiv$ e68dc8120970448 custom tags: nr $= 0$ ,hash $=$ 1a49b996b6a42aa2 tags [count $= 2]$ :s-737,s-828, 

The ICCP session information can be found in the IPS session list and the session table on the primary FortiGate. 

# To verify the IPS session information on the primary FortiGate:

```txt
# diagnose ips session list   
SESSION id:1 serial:35487 proto:6 group:6 age:134 idle:1 flag:0x800012a6 feature:0x4 encap:0 ignore:0,0 ignore_after:204800,0 tunnel:0 children:0 flag:.s.----. C-10.1.100.178:57218,S-172.16.200.177:102 state:C-ESTABLISHED/13749/0/0/0/0,S-ESTABLISHED/48951/0/0/0/0 pause:0,paws:O expire: 3599 app: unknown:0 last:44684 unknown-size:0 cnfm:cotp set:cotp asm:cotp 
```

# To verify the system information on the primary FortiGate:

```txt
# diagnose sys session list  
session info: proto=6 proto_state=11 duration=209 expire=3585 timeout=3600 flags=00000000  
socktype=0 sockport=0 avidx=0 use=5  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255  
state=log may_dirty ndr npu syn_sees app_valid  
statistic(bytes/packets/allow_err): org=11980/104/1 reply=57028/164/1 tuples=3  
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0  
orgin->sink: org pre->post, reply pre->post dev=10->9/9->10 gwy=172.16.200.177/10.1.100.178  
hook=post dir=org act=snat 10.1.100.178:57218->172.16.200.177:102(172.16.200.4:57218)  
hook=pre dir-reply act=dnat 172.16.200.177:102->172.16.200.4:57218(10.1.100.178:57218)  
hook=post dir-reply act=noop 172.16.200.177:102->10.1.100.178:57218(0.0.0.0:0)  
pos/(before,after) 0/(0,0), 0/(0,0)  
misc=0 policy_id=2 auth_info=0 chk_client_info=0 vd=1  
serial=00008a9f tos=ff/ff app_list=2003 app=44684 url_cat=0  
sdwan_mbr_seq=0 sdwan_service_id=0  
rpdb_link_id=00000000 rpdb_svc_id=0 ngfwid=n/a  
npu_state=0x003c94 ips_offload  
npu info: flag=0x81/0x81, offload=8/8, ips_offload=1/1, epid=71/71, ipid=134/132, 
```

```txt
vlan=0x0000/0x0000
vlifid=134/132, vtag_in=0x0000/0x0000 in_npu=1/1, out_npu=1/1, fwd_en=0/0, qid=10/10 
```

# Sample log on current primary FortiGate:

```txt
execute log display  
304 logs found.  
10 logs returned.  
28.8% of logs has been searched. 
```

```html
1: date=2021-06-04 time=16:54:40 eventtime=1622850881110547135 tz=-0700" logid="1059028704"
type="utm" subtype="app-ctrl" eventtype="signature" level="information" vd="vd1" appid=44684
srcip=10.1.100.178 dstip=172.16.200.177 srcport=57218 dstport=102 srcintf="port2"
srcintfrole="undefined" dstintf="port1" dstintfrole="undefined" proto=6 service="tcp/102"
direction="incoming" policyid=2 sessionid=35487 applist="test" action="pass" appeCat="Industrial"
app="ICCP_Transfer.Reporting" incidentserialno=61868187 msg="Industrial: ICCP_Transfer.Reporting," apprisk="elevated" 
```

# Session states after failover

After HA failover, the IPS engine on the new primary picks up the related ICCP sessions and continues passing the traffic. The HA session cache disappears on the new primary. The ICCP session now appears on the IPS session list and session table on the new primary. 

# To verify the IPS session information on the new primary FortiGate:

```txt
diagnose ips session list   
SESSION id:1 serial:35487 proto:6 group:6 age:90 idle:2 flag:0x820012a3 feature:0x4 encap:0 ignore:1,0 ignore_after:204800,0 tunnel:0 children:0 flag:....-.i. C-10.1.100.178:57218,S-172.16.200.177:102 state:C-ESTABLISHED/9114/0/0/0/0,S-ESTABLISHED/0/0/0/0/pause:0,paws:0 expire:28 app:unknown:0 last:44684 unknown-size:0 
```

The server and client IPs, ports, and protocols remain the same. 

# To verify the system information on the primary FortiGate:

```txt
# diagnose sys session list  
session info: proto=6 proto_state=11 duration=569 expire=3577 timeout=3600 flags=00000000  
socktype=0 sockport=0 avidx=0 use=5  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255  
state=log may_dirty ndr npu syn_sees app_valid  
statistic(bytes/packets/allow_err): org=38629/308/1 reply=160484/483/1 tuples=3  
tx speed(Bps/kbps): 158/1 rx speed(Bps/kbps): 1139/9  
orgin->sink: org pre->post, reply pre->post dev=10->9/9->10 gwy=172.16.200.177/10.1.100.178 
```

```txt
hook=post dir=org act=snat 10.1.100.178:57218->172.16.200.177:102(172.16.200.4:57218)  
hook=pre dir=reply act=dnat 172.16.200.177:102->172.16.200.4:57218(10.1.100.178:57218)  
hook=post dir=reply act=noop 172.16.200.177:102->10.1.100.178:57218(0.0.0.0:0)  
pos/(before,after) 0/(0,0), 0/(0,0)  
misc=0 policy_id=2 auth_info=0 chk_client_info=0 vd=1  
serial=00008a9f tos=ff/ff app_list=2003 app=44684 url_cat=0  
sdwan_mbr_seq=0 sdwan_service_id=0  
rpdb_link_id=0000000 rpdb_svc_id=0 ngfwid=n/a  
npu_state=0x003c94 ips_offload  
npu info: flag=0x81/0x81, offload=8/8, ips_offload=1/1, epid=71/71, ipid=134/132, vlan=0x0000/0x0000  
vlifid=134/132, vtag_in=0x0000/0x0000 in_npu=1/1, out_npu=1/1, fwd_en=0/0, qid=10/10 
```

The server and client IPs, ports, and NPU state remain the same. 

# Sample log on new primary FortiGate:

# execute log display 

653 logs found. 

10 logs returned. 

$6 5 . 8 \%$ of logs has been searched. 

```txt
1: date=2021-06-04 time=17:05:20 eventtime=1622851521364635480 tz=-0700" logid="1059028704"
type="utm" subtype="app-ctrl" eventtype="signature" level="information" vd="vd1" appid=44684
srcip=10.1.100.178 dstip=172.16.200.177 srcport=57218 dstport=102 srcintf="port2"
srcintfrole="undefined" dstintf="port1" dstintfrole="undefined" proto=6 service="tcp/102"
direction="incoming" policyid=2 sessionid=35487 applist="test" action="pass" appcat="Industrial"
app="ICCP_Transfer.Reporting" incidentserialno=198181218 msg="Industrial: ICCP_
Transfer.Reporting," apprisk="elevated" 
```

# Querying autoscale clusters for FortiGate VM

When a FortiGate VM secondary device is added to a cluster, the new secondary member can query the cluster about its autoscale environment. FortiManager can then run this query on the new secondary member to update its autoscale record. 

# To view cluster information from a secondary member:

# diagnose sys ha checksum autoscale-cluster 

# Cluster information sample

# Sample cloud topology:

FGT_BYOL; primary; 10.0.0.6; FGVM04TM00000066 

FGT_BYOL; secondary; 10.0.0.7; FGVM00000000056 

FGT_PAYG; secondary; 10.0.0.4; FGTAZ000000000CD 

FGT_PAYG; secondary; 10.0.0.5; FGTAZ0000000003D 

From the secondary device, you can see cluster checksums and the primary device: 

```tcl
# diagnose sys ha checksum autoscale-cluster  
\(= = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = is_autoscale/master() \(= 0\)   
debugzone  
global:5649b302f2b75b82ec2d c21aff808c79  
root:bf18cf831e04c3044c e466bc38fe3a dc  
all:7706d0896e06c086179853723385ae ff  
checksum  
global:5649b302f2b75b82ec2d c21aff808c79  
root:bf18cf831e04c3044c e466bc38fe3a dc  
all:7706d0896e06c086179853723385ae ff  
\(= \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \cdot\) FGVM04TM00000066 \(= \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv\) is_autoscale/master() \(= 1\)   
debugzone  
global:5649b302f2b75b82ec2d c21aff808c79  
root:bf18cf831e04c3044c e466bc38fe3a dc  
all:7706d0896e06c086179853723385aeff  
checksum  
global:5649b302f2b75b82ec2d c21aff808c79  
root:bf18cf831e04c3044c e466bc38fe3a dc  
all:7706d0896e06c086179853723385aeff  
\(= \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv\) FGVM0000000056 \(= \equiv \equiv \equiv \equiv \equiv \equiv \equiv \equiv\)   
is_autoscale/master() \(= 0\)   
debugzone  
global:5649b302f2b75b82ec2d c21aff808c79  
root:bf18cf831e04c3044c e466bc38fe3a dc  
all:7706d0896e06c0861798 53723385ae ff  
checksum  
global:5649b302f2b75b82ec2d c21aff808c79  
root:bf18cf831e04c3044c e466bc38fe3a dc  
all:7706d0896e06c0861798 53723385ae ff  
\(= -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\in\) FGTAZ000000003D \(= -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\infty -\mathrm{~}\) is_autoscale/master() \(= 0\)   
debugzone  
global:5649b302f2b75b82ec2d c21aff808c79  
root:bf18cf831e04c3044c e466bc38fe3a dc  
all:7706d0896e06c086179 85 53 72 33 85 ae ff  
checksum  
global:5649b302f2b75b82ec2d c21aff80 8c 79  
root:bf18cf831e04c3044c e466bc38fe3a dc  
all:7706d0896e06c086179 85 53 72 33 85 ae ff 
```

# To get ha sync information from the secondary device:

```txt
get test hasync 50  
autoscale_count=69. current_jiffies=41235125  
10.0.0.6, timeo=31430, serial_no=FGVM04TM19001766  
10.0.0.7, timeo=31430, serial_no=FGVM04TM19008156  
10.0.0.5, timeo=31430, serial_no=FGTAZR7UZRKKNR3D 
```

# Cluster virtual MAC addresses

In a cluster, each primary device interface requires a virtual MAC (VMAC) address. HA uses VMAC addresses during failover. If a failover occurs, the new primary device interfaces will have the same VMAC addresses and IP addresses as the failed primary device. As a result, most network equipment will identify the new primary device as the same device as the failed primary device and continue to communicate with the cluster. 

The following methods are available to assign VMAC addresses to interfaces: 

l Manual assignment 

l Automatic assignment based on MAC address 

l Automatic assignment based on vcluster ID, group ID, and physical index 

See Determining VMAC addresses on page 3666 for more information. 

If a cluster is operating in NAT mode with an automatic VMAC assignment method, FGCP assigns a different VMAC address to each primary device interface. VLAN subinterfaces are assigned the same VMAC address as the physical interface that the VLAN subinterface is added to. Redundant or 802.3ad aggregate interfaces are assigned the VMAC address of the first interface in the redundant or aggregate list. 

If a cluster is operating in transparent mode with an automatic VMAC assignment method, FGCP assigns a VMAC address to the primary device's management IP address. Since you can connect to the management IP address from any interface, all FortiGate interfaces appear to have the same VMAC address. 

The MAC address of a reserved management interface does not change to a VMAC address; it keeps its original MAC address. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/68b39b40e878a5796813a03fc4d3f51679e8fc9208b25f2138b4cb85636d80f8.jpg)


Subordinate device MAC addresses do not change. Use diagnose hardware deviceinfo nic <interface> on the subordinate device to display the MAC addresses of each interface. 

A MAC address conflict can occur when two clusters are operating on the same network using the same group ID (see Diagnosing packet loss). It is recommended that each cluster in the same network and broadcast domain uses a unique group 

# Failover

When the new primary device is selected after a failover, the primary device sends gratuitous ARP packets to update the devices connected to the cluster interfaces (usually layer 2 switches) with the VMAC addresses. This is sometimes called using gratuitous ARP packets (or GARP packets) to train the network. The gratuitous ARP packets sent from the primary unit are intended to make sure that the layer 2 switch forwarding databases (FDBs) are updated as quickly as possible. 

Sending gratuitous ARP packets is not a requirement because connected devices will eventually learn of the new ports to forward the packets to. However, many network switches will update their FDBs more quickly after a failover if the new primary device sends gratuitous ARP packets. 

# Configuring ARP packet settings

The following settings can be configured. 

config system ha set arps <integer> set arps-interval <integer> set gratuitous-arps {enable | disable} set link-failed-signal {enable | disable} end   
arps <integer> Set the number of gratuitous ARPs; lower the value to reduce traffic, and increase the value to reduce failover time (1 - 60, default = 5).   
arps-interval <integer> Set the time between gratuitous ARPs; lower the value to reduce failover time, and increase the value to reduce traffic, in seconds (1 - 20, default $= 8$ ).   
 gratuitous-arps {enable | disable} Enable/disable gratuitous ARPs (default = enable).   
link-failed-signal {enable | disable} Enable/disable shutting down all interfaces for one second after a failover. Use if gratuitous ARPs do not update the network (default $=$ disable). 

If you disable sending gratuitous ARP packets, it is recommended to enable the link-failed-signal setting. The linked-fail-signal alerts the connected switches of a failed link, which triggers them to react immediately to the changes. 

For more information about gratuitous ARP packets see RFC 826 and RFC 3927. 

# Determining VMAC addresses

The following methods are available to assign virtual MAC addresses to interfaces, and they are listed in order of highest to lowest priority: 

l Manual VMAC assignment on page 3666 

l Automatic VMAC assignment based on hardware MAC address on page 3667 

l Automatic VMAC assignment based on vcluster ID, group ID, and physical index on page 3668 

# Manual VMAC assignment

You can manually assign virtual MAC addresses to each interface, including physical, EMAC, or FortiExtender interfaces. Manual virtual MAC assignments override other virtual MAC address assignments on the interface. 

```txt
config system interface edit <interface> set virtual-mac <mac_address> next end 
```

To manually assign a virtual MAC address to an interface: 

```txt
config system interface edit "wan1" 
```

```txt
set ip 172.16.200.1 255.255.255.0  
set allowaccess ping https ssh snmp http telnet  
set virtual-mac 06:d5:90:04:f8:9c  
set type physical  
set snmp-index 3  
config ipv6  
    set ip6-address 2000:172:16:200::1/64  
    set ip6-allowaccess ping https ssh snmp http telnet  
end  
next  
end 
```

# Automatic VMAC assignment based on hardware MAC address

FGCP can automatically assign virtual MAC addresses to physical interfaces based on hardware MAC address of the primary device with the locally administered bit (U/L bit) changed to 1. For example, 00:xx:xx:xx:xx:xx becomes 02:xx:xx:xx:xx:xx. You must use set auto-virtual-mac-interface to the interfaces to use this feature. 

```txt
config system ha
    set auto-virtual-mac-interface <interface> [interface(s)] end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/941d80188beb5fbc681349eb49ce8a7bb4da4267a99b33de79a3b2ec6d2ad2c0.jpg)


In a 48-bit MAC address, the U/L bit refers to the second least significant bit in the first octet of the hexadecimal MAC address. When this bit is 0, it indicates that the MAC address is Universal, meaning that it is assigned by a central authority. When this bit is 1, it indicates that the MAC address is Local, meaning that it is assigned locally. 

For example, the first octet of 00 represented in binary is 00000000, where the U/L bit is 0. Whereas the first octet of 02 represented in binary is 00000010, where the U/L bit is set to 1. 

# To configure automatic virtual MAC address assignment:

```txt
config system ha   
set group-id 20   
set group-name "MMMM"   
set mode a-p   
set password \*\*\*\*\*\*\*\*   
set hbdev "ha1" 50 "ha2" 100   
set auto-virtual-mac-interface "wan1" "port1" "port2" "ha1" "ha2" "port3" "port4" "port5"   
"port6" "port7" "port8" "dmz"   
set upgrade-mode simultaneous   
set override enable   
set priority 200   
end 
```

# Automatic VMAC assignment based on vcluster ID, group ID, and physical index

FGCP can automatically assign virtual MAC addresses to each primary device interface based on vcluster ID, group ID, and physical index. This automatic VMAC assignment method is used when the set autovirtual-mac-interface option is disabled. 

With this method, specific logic and variables determine VMAC addresses. The variables are: 

l Virtual cluster (vcluster) ID: What is the vcluster ID that the interface belongs to? 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/de429fee5bead3161fe9a7919ab51e63d26e8cb1f37e64c3a32a8779e85ba685.jpg)


The vcluster ID used in the following logic is the number configured in the FortiGate minus 1. In this example the cluster ID is 0: 

config vcluster edit 1 

l Group ID: What is the group ID that the interface belongs to? 

l Physical index: What is the value of the physical index receiving the VMAC? 

The following command can be used to locate the physical index number: 

```txt
diagnose sys ha dump-by debug-zone (..) 
```

```html
<hatalk> mgmt ifindex=4 phyindex=0 mac=04.d5... <hatalk> ha ifindex=3 phyindex=1 mac=04.d5... <hatalk> wan1 ifindex=17 phyindex=2 mac=04.d5... <hatalk> wan2 ifindex=18 phyindex=3 mac=04.d5... 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/09e278786889702a90e5e4b104863ceb90af7a178184d967e51bb3708fe06df7.jpg)


The physical indexes used in this document are examples and may not match your interface indexes. 

The logic uses the vcluster ID, group ID, and physical index variables to determine VMAC addresses as summarized in the following table: 

<table><tr><td>Logic</td><td>Vcluster ID</td><td>Group ID</td><td>Physical index</td></tr><tr><td>Logic 1</td><td>0 or 1</td><td>Greater than 255</td><td>Less than 128</td></tr><tr><td>Logic 2</td><td>0 or 1</td><td>Less than 256</td><td>Less than 128</td></tr><tr><td>Logic 3</td><td>0 or 1</td><td>Less than 256</td><td>Greater than 127</td></tr><tr><td>Logic 4</td><td>Greater than 1</td><td>0-7</td><td>Less than 1024</td></tr></table>

# Logic 1: vcluster ID 0 or 1, group ID > 255, and physical index < 128

The start of the VMAC address is always e0:23:ff:--:--:-- with the last 24 bits defined as follows: 

<table><tr><td>Preset bits</td><td>Group ID</td><td>Vcluster ID</td><td>Physical index</td></tr><tr><td>1 1 1 1 1 1</td><td>- - : - - - - - - :</td><td>-</td><td>- - - - - - -</td></tr></table>

This example uses group $| \mathsf { D } = 5 0 0$ and vcluster $\mathsf { I D } = 0$ : 

l Group ID 

l $5 0 0 - 2 5 6 = 2 4 4$ 

l $2 4 4 _ { 1 0 } = 0 1 1 1 1 0 1 0 0 _ { 2 }$ 

l Group ID = 0011110100 

l Vcluster ID 

l 010 = 02 

l Vcluster $\mathsf { I D } = 0$ 

l Physical index 

l port7 physical index $= 1 0$ 

l $1 0 _ { 1 0 } = 0 0 0 1 0 1 0 _ { 2 }$ 

l port8 physical index $= 1 2$ 

l $1 2 _ { 1 0 } = 0 0 0 1 1 0 0 _ { 2 }$ 

l port9 physical index $= 1 4$ 

l $1 4 _ { 1 0 } = 0 0 0 1 1 1 0 _ { 2 }$ 

Resulting in these VMAC addresses: 

<table><tr><td>Interface</td><td colspan="4">VMAC binary (last 24 bits)</td><td>VMAC hex (full)</td></tr><tr><td></td><td>Preset bits</td><td>Group ID</td><td>Vcluster ID</td><td>Physical index</td><td></td></tr><tr><td>port1</td><td>111111</td><td>0011110100</td><td>0</td><td>0001010</td><td>e0:23:ff:fc:f4:0a</td></tr><tr><td>port2</td><td>111111</td><td>0011110100</td><td>0</td><td>0001100</td><td>e0:23:ff:fc:f4:0c</td></tr><tr><td>port3</td><td>111111</td><td>0011110100</td><td>0</td><td>0001110</td><td>e0:23:ff:fc:f4:0e</td></tr></table>

# Logic 2: vcluster ID 0 & 1, group ID < 256, and physical index < 128

The start of the VMAC address is always 00:09:0f:09:--:-- with the last 16 bits defined as follows: 

<table><tr><td>Group ID</td><td>Vcluster ID</td><td>Physical index</td></tr><tr><td>- - - - - - : -</td><td>-</td><td>- - - - - - -</td></tr></table>

This example uses group $| \mathsf { D } = 2 0 0$ , vcluster $| \mathsf { D } = \mathsf { 7 }$ , and interfaces with physical indexes less than 128: 

l Group ID: 

l $2 0 0 _ { 1 0 } = 1 1 0 0 1 0 0 0 _ { 2 }$ 

l Group ID = 11001000 

l Vcluster ID: 

l $\boldsymbol { 1 } _ { 1 0 } = \boldsymbol { 1 } _ { 2 }$ 

l Vcluster $| \mathsf { D } = \mathsf { 1 }$ 

l Interfaces: 

l port25 physical index = 100 

l $1 0 0 _ { 1 0 } = 1 1 0 0 1 0 0 _ { 2 }$ 

l port31 physical index $= 1 2 0$ 

l $1 2 0 _ { 1 0 } = 1 1 1 1 0 0 0 _ { 2 }$ 

l port38 physical index = 127 

l $1 2 7 _ { 1 0 } = 1 1 1 1 1 1 1 1 _ { 2 }$ 

Resulting in these VMAC addresses: 

<table><tr><td>Interface</td><td colspan="3">VMAC binary (last 16 bits)</td><td>VMAC hex (full)</td></tr><tr><td></td><td>Group ID</td><td>Vcluster ID</td><td>Physical index</td><td></td></tr><tr><td>port1</td><td>11001000</td><td>1</td><td>1100100</td><td>00:09:0f:09:c8:e4</td></tr><tr><td>port2</td><td>11001000</td><td>1</td><td>1111000</td><td>00:09:0f:09:c8:f8</td></tr><tr><td>port3</td><td>11001000</td><td>1</td><td>1111111</td><td>00:09:0f:09:c8:ff</td></tr></table>

# Logic 3: vcluster ID 0 & 1, group ID < 256, and physical index > 127

The start of the VMAC address is always 70:4c:a5:--:--:-- with the last 24 bits defined as follows: 

<table><tr><td>Physical index</td><td>Vcluster ID</td><td>Group ID</td></tr><tr><td>- - - - - - : - - - - - -</td><td>- :</td><td>- - - - - - - -</td></tr></table>

This example uses group ${ \mathsf { I D } } = 2 5$ , vcluster $| \mathsf { D } = \mathsf { 1 }$ , and interfaces with physical indexes above 127: 

l Group ID: 

l $2 5 _ { 1 0 } = 1 1 0 0 1 _ { 2 }$ 

l Group ID = 00011001 

l Vcluster ID: 

l $\boldsymbol { \mathrm { 1 } } _ { 1 0 } = \boldsymbol { \mathrm { 1 } } _ { 2 }$ 

l Vcluster $| \mathsf { D } = \mathsf { 1 }$ 

l Interfaces: 

l port40 physical index $\yen 230$ 

l $2 3 0 - 1 2 8 = 1 0 2$ 

l $1 0 2 _ { 1 0 } = 1 1 0 0 1 1 0 _ { 2 }$ 

l port45 physical index $= 2 4 0$ 

l $2 4 0 - 1 2 8 = 1 1 2$ 

l $1 1 2 _ { 1 0 } = 1 1 1 0 0 0 0 _ { 2 }$ 

l port50 physical index $= 2 5 0$ 

l $2 5 0 - 1 2 8 = 1 2 2$ 

l $1 2 2 _ { 1 0 } = 1 1 1 1 0 1 0 _ { 2 }$ 

Resulting in these VMAC addresses: 

<table><tr><td>Interface</td><td colspan="3">VMAC binary (last 24 bits)</td><td>VMAC hex (full)</td></tr><tr><td></td><td>Physical index</td><td>Vcluster ID</td><td>Group ID</td><td></td></tr><tr><td>port1</td><td>0 0 0 0 0 0 0 1 1 0 0 1 1 0</td><td>1</td><td>0 0 0 1 1 0 0 1</td><td>70:4c:a5:00:cd:19</td></tr><tr><td>port2</td><td>0 0 0 0 0 0 0 0 1 1 1 0 0 0 0</td><td>1</td><td>0 0 0 1 1 0 0 1</td><td>70:4c:a5:00:e1:19</td></tr><tr><td>port3</td><td>0 0 0 0 0 0 0 0 1 1 1 1 0 1 0</td><td>1</td><td>0 0 0 1 1 0 0 1</td><td>70:4c:a5:00:f5:19</td></tr></table>

# Logic 4: vcluster ID >= 2

When the vcluster ID is 2 or greater, the group ID must be between 0 and 7. 

The start of the VMAC address is always e0:23:ff:--:--:-- with the last 24 bits defined as follows: 

<table><tr><td>Preset bits</td><td>Physical index</td><td>Vcluster ID</td><td>Group ID</td></tr><tr><td>1 1 1 1 1 1</td><td>- - : - - - - - - :</td><td>- - - - -</td><td>- - -</td></tr></table>

This example uses group $1 0 = 6$ and vcluster ${ \left| \mathsf { D } \right. } = 9$ 

l Group ID 

$6 _ { 1 0 } = 1 1 0 _ { 2 }$ 

l Group $| \mathsf { D } = 1 1 0$ 

l Vcluster ID 

l $9 _ { 1 0 } = 1 0 0 1 _ { 2 }$ 

l Vcluster $| \mathsf { D } = 0 1 0 0 1$ 

l Interfaces 

l port1 physical index $= 3 _ { 1 0 }$ 

l $3 _ { 1 0 } = 0 0 0 0 0 0 0 0 1 1 _ { 2 }$ 

l port2 physical index $= 6 _ { 1 0 }$ 

l $6 _ { 1 0 } = 0 0 0 0 0 0 0 1 1 0 _ { 2 }$ 

l port3 physical index $= 9 _ { 1 0 }$ 

l $\mathfrak { g } _ { 1 0 } = 0 0 0 0 0 0 1 0 0 1 _ { 2 }$ 

Resulting in these VMAC addresses: 

<table><tr><td>Interface</td><td colspan="4">VMAC binary (last 24 bits)</td><td>VMAC hex (full)</td></tr><tr><td></td><td>Preset bits</td><td>Physical index</td><td>Vcluster ID</td><td>Group ID</td><td></td></tr><tr><td>port1</td><td>111111</td><td>00000000011</td><td>01001</td><td>110</td><td>e0:23:ff:fc:03:4e</td></tr><tr><td>port2</td><td>111111</td><td>00000000110</td><td>01001</td><td>110</td><td>e0:23:ff:fc:06:4e</td></tr><tr><td>port3</td><td>111111</td><td>0000001001</td><td>01001</td><td>110</td><td>e0:23:ff:fc:09:4e</td></tr></table>

# Displaying VMAC addresses

Each FortiGate physical interface has two MAC addresses: the permanent and current hardware addresses. The permanent hardware address cannot be changed, as it is the actual MAC address of the interface hardware. The current hardware address can be changed, as it is the address seen by the network. 

# To change the current hardware address on a FortiGate not operating in HA:

```txt
config system interface edit <name> set macaddr <address> next end 
```

In an operating cluster, the current hardware address of each cluster device interface is changed to the HA virtual MAC address by the FGCP. The macaddr option is not available for a functioning cluster. 

# To display MAC addresses on a FortiGate operating in HA:

```txt
# diagnose hardware deviceinfo nic port1
...
Current_Hwaddr 00:09:0f:09:ff:02
Permanent_Hwaddr 08:5b:0e:72:3b:b2 
```

# Diagnosing packet loss

A network can experience packet loss when two FortiGate HA clusters are deployed in the same broadcast domain due to MAC address conflicts. You can resolve the MAC address conflict by changing the HA group ID (or cluster ID) configuration of the two clusters. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/6fcdc7834cc41d2f92c79cda543258fe4a2f376a87b367830ad9bebef55d815d.jpg)


You can diagnose packet loss by pinging from one cluster to the other, or by pinging both of the clusters from a device within the broadcast domain. 

# To check for a MAC address conflict in a HA cluster:

1. On Cluster_1 and Cluster_2, check the VMAC address (Current_HWaddr) used in an interface on the primary device: 

```markdown
# diagnose hardware deviceinfo nic <interface> 
```

If the group prefix and group hexadecimal ID are identical, there will be MAC address conflicts. 

2. Change one of the clusters to use a different group ID: 

```txt
config system ha
set group-id <integer>
end 
```

# Abbreviated TLS handshake after HA failover

TLS sessions that pass through an HA A-A or A-P cluster can use an abbreviated TLS handshake instead of a full TLS handshake upon failover from a primary HA unit to a secondary HA unit. This reduces session pickup delays by reducing the time needed to renegotiate the TLS session, given that the TLS session ticket can be re-used. 

To accomplish this, FortiOS uses the web proxy global ssl-ca-cert to generate the key used in the TLS session ticket: 

```txt
config web-proxy global set ssl-ca-cert "Fortinet_CA_SSL" end 
```

The certificate can be synchronized to the secondary HA unit, which allows the secondary unit to generate the same session key for a TLS session. When a TLS session reconnects after HA failover using the same session ticket as the first session, the new primary unit is able to generate the same key matching that session ticket and allow an abbreviated handshake. 

# Example

In this example, OpenSSL is used to create a TLS session between the client and the server through the primary FortiGate. The session ticket is outputted and saved. Upon failover, the same session ticket is reused to create a TLS session through the new primary unit. Because the new primary unit uses the same certificate to generate the key for the TLS session ticket, it allows the connection to be made using an abbreviated TLS handshake. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/3709eb9df8bc575a5f1951711f6c7475ad085e44ba229f431cee094d2fe756bf.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/1f60620df773c71b5aa584c01394c0dd0d935e483f8d0a5285f0d81c453279f5.jpg)


This example is for demonstration purposes only. In a normal failover, TLS sessions from clients will automatically be able to re-establish using an abbreviated handshake through the new primary unit. 

# To verify if an abbreviated TLS handshake is used after HA failover:

1. On the client using OpenSSL, open a new session to 172.16.200.44:443 and output the session ticket to a file called aaa.txt. This session will pass through the current HA primary unit: 

```tcl
# opensql s_client -connect 172.16.200.44:443 -sess_out aaa.txt 
```

2. Fail over the primary unit to the secondary unit. The HA secondary unit starts handling the traffic. 

3. On the client, try connecting to 172.16.200.44:443 using the same saved session ticket as before (aaa.txt): 

```txt
# opensss l client -connect 172.16.200.44:443 -sess_in aaa.txt 
```

4. Verify whether the session succeeds in using the original session ticket: 

```txt
Reused, TLSv1.3, Cipher is TLS_AES_256_GCM_SHA384   
Server public key is 4096 bit   
Secure Renegotiation IS NOT supported   
Compression: NONE   
Expansion: NONE   
No ALPN negotiated   
Early data was not sent   
Verify return code: 19 (self signed certificate in certificate chain)   
... 
```

If the session is established using the same ticket, Reused, TLSv1.3, Cipher is <name> is displayed. If session is established using a new ticket, New, TLSv1.3, Cipher is <name> is displayed. 

The new primary is able to use the web proxy global ssl-ca-cert to generate the same key as the old primary that was used in the session ticket. So, the second TLS connection that reuses the TLS session ticket from the first session can complete an abbreviated TLS handshake. 

# Session synchronization during HA failover for ZTNA proxy sessions

User information and TLS sessions are synchronized between HA members for ZTNA proxy sessions. When a failover occurs, the new primary unit will continue allowing sessions from the logged in users without asking for the client certificate and re-authentication again. 

# Example

In this example, a FortiGate HA pair is acting as a ZTNA access proxy. Clients that are trying to access the web server on qa.test.com are proxied by the ZTNA access proxy. Remote clients must be registered to the EMS server, and pass a client certificate check and user authentication in order to connect. Upon HA member failure, a failover occurs and the new primary unit will continue to allow connections without requesting client certificate check and user authentication for existing users and devices. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/ab30c03137331ddb953184c3bdcb1fe569cb73676a9507731eaedaff12ee268f.jpg)


This example assumes ZTNA and EMS server settings are already configured. 

# To configure the HA settings:

```txt
config system ha  
set group-name "501E"  
set mode a-p  
set password ***  
set hbdev "ha" 0  
set session-pickup enable  
set override disable  
set monitor "port1" "port2"  
end 
```

# To verify that the proxy sessions are synchronized between HA members:

1. On the client, access the web server. The ZTNA access proxy challenges the user for a client certificate and user authentication. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/6492a4536bf2e70dbc666bfd57dd2cac43d85a1e2da952314e05780db486aa01.jpg)


2. On the primary FortiGate, verify that the user information and TLS sessions are synchronized between HA members. 

a. Verify the list of proxy users: 

```ini
501E-primary # diagnose wad user list  
ID: 1, VDOM: root, IPv4: 10.1.100.22  
user name : localuser1  
worker : 0  
duration : 8  
auth_type : IP  
auth_method : Basic  
pol_id : 1  
g_id : 0  
user_based : 1  
expire : 597  
LAN:  
bytes_in=2093 bytes_out=5753  
WAN:  
bytes_in=2024 bytes_out=1235 
```

b. Apply a filter to WAD debug to diagnose the wad informer process: 

```txt
501E-primary # diagnose test application wad 2400 Set diagnosis process: type=informer index=0 pid=305 
```

c. Show the user cache from the WAD informer. Verify that the localuser1 entry exists: 

501E-primary # diagnose test application wad 110   
users: [1] localuser1@10.1.100.22:0 upn_domain $\equiv$ from:worker worker:6 vf:0 ref:1 stale $= 0$ ntlm:0, has_fsae:0, guest:0 user_node:(0x7fe18DCF0048) user:1[max=65536](0x7fe18dd08048) ip:1 (0x7fe18dd00048) scheme:0 outofsync:0(0) id:1 

d. Verify using WAD real-time debugs on the secondary FortiGate. The user information is synchronized to the secondary FortiGate: 

501E-secondary # diagnose wad debug enable category all   
501E-secondary # diagnose wad debug enable level verbose   
501E-secondary # diagnose debug enable   
[I][p:296] wad_proc_informer_ha_dgram_on_read:2811 Got HA msg: type $= 0$ sizeof(msg) $\coloneqq 8$ ,dlen $= 80$ ,sz $= 88$ [I][p:296] wad_proc_informer_on_ha_user_add :1493 reader: ip $= 10.1.100.22:45852$ vf $= 0$ seq $= 0$ grp_type $= 0$ scheme $= 0$ is_ntlm $= 0$ has_fsae $= 0$ concur_user $= 65536$ domain $\equiv^{\prime \prime}$ [I][p:296] wad_informer_update_user_ext :782ip $= 10.1.100.22:45852$ name $\equiv$ localuser1 from $\equiv$ worker   
[I][p:296] wad_informer_find_user_ip_entries :621 find=false(1)vf $= 0$ ip $= 10.1.100.22:45852$ pr=(nil)   
mapping user_node:0x7fc1c84dd048, user_ip:0x7fc1c84ed048(0), user:0x7fc1c84f5048(0). 

3. Verify the user cache from the WAD informer: 

501E-secondary # diagnose test application wad 110   
users: [1] localuser1@10.1.100.22:0 upn_domain $\equiv$ from:worker worker:-126vf:0 ref:1 stale $= 0$ ntlm:0, has_fsae:0, guest:0 user_node:(0x7fa3eb07d048) user:1[max=65536](0x7fa3eb095048) ip:1 (0x7fa3eb08d048) scheme:0 outofsync:0(0) id:7   
... 

If the client tries to access the web server again after failover occurs, the client certificate check and authentication prompt does not appear. ZTNA allows the traffic to pass. 

The ZTNA logs for both FortiGates contain the same user information. 

# Primary FortiGate log:

```batch
1: date=2022-03-23 time=11:49:57 eventtime=1648061397548444970 tz=-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.1.100.22 srcname="client"
srcport=45826 srcintf="port2" srcintfrole="lan" dstcountry="Reserved" srccountry="Reserved"
dstip=172.16.200.209 dstport=443 dstintf="port1" dstintfrole="lan" sessionid=4786 service="HTTPS"
proto=6 action="accept" policyid=1 policytype="proxy-policy" poluuid="ea7a8a04-a56e-51ec-9d7b-
90d24b3a28e9" policymname="ztna" duration=5 user="localhost1" gatewayid=1 vip="ztna"
accessproxy="ztna" clientdeviceid="EF73C831C3FE4FF195A5B2030B******"
clientdevicetags="FCTEMS8821000000_all_REGISTERed_clients/MAC_FCTEMS8821000000_all_REGISTERed_
clients/FCTEMS8821000000_ZT_FILE_certFILE" wanin=2024 rcvbyte=2024 wanout=1325 lanin=1511
sentbyte=1511 lanout=1075 fctuid="EF73C831C3FE4FF195A5B2030B******" unauthuser="fosqa"
unauthusersource="forticlient" appcat="unscanned" 
```

# Secondary FortiGate log:

```txt
1: date=2022-03-23 time=11:55:01 eventtime=1648061701628425041 tz=-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.1.100.22 srcname="client"
srcport=45830 srcintf="port2" srcintfrole="lan" dstcountry="Reserved" srccountry="Reserved"
dstip=172.16.200.209 dstport=443 dstintf="port1" dstintfrole="lan" sessionid=676 service="HTTPS"
proto=6 action="accept" policyid=1 policytype="proxy-policy" poluuid="ea7a8a04-a56e-51ec-9d7b-
90d24b3a28e9" policymname="ztna" duration=5 user="localhost1" gatewayid=1 vip="ztna"
accessproxy="ztna" clientdeviceid="EF73C831C3FE4FF195A5B2030B******"
clientdevicetags="FCTEMS8821000000_all registered clients/MAC_FCTEMS8821000000_all_REGISTERed_
clients/FCTEMS8821000000_ZT_FILE_certFILE" wanin=2024 rcvbyte=2024 wanout=1325 lanin=1511
sentbyte=1511 lanout=1075 fctuid="EF73C831C3FE4FF195A5B2030B******" unauthuser="fosqa"
unauthusersource="forticlient" appcat="unscanned" 
```

# FGCP HA between FortiGates of the same model with different AC and DC PSUs

To improve power redundancy, FGCP HA clusters can support forming HA between units of the same model but with different AC PSU and DC PSU power supplies. This enables redundancy in a situation where power is completely lost on the AC grid, but traffic can fail over to a cluster member running on an independent DC grid. 

The cluster members must be the same model with the same firmware installed, and must have the same hardware configuration other than the PSU. 

In the following examples, there is an FGCP cluster with AC and DC PSU members: a FortiGate 1800F-DC (primary) and FortiGate 1800F (secondary). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/6ec43947ba3842e026d6d0c259b7976be8044c8485a2ff32103a5fbac4553b44.jpg)


# Basic configuration

# To configure the FGCP cluster in the GUI:

1. On the primary FortiGate (FG-1800F-DC), go to System > HA. 

2. Configure the following settings: 

<table><tr><td>Mode</td><td>Active-Passive</td></tr><tr><td>Device priority</td><td>128</td></tr><tr><td>Group ID</td><td>0</td></tr><tr><td>Group name</td><td>Example_cluster</td></tr><tr><td>Password</td><td>Enter a password.</td></tr><tr><td>Session pickup</td><td>Enable this setting.</td></tr><tr><td>Monitor interfaces</td><td>Click the + to add port5 and port6.</td></tr><tr><td>Heartbeat interfaces</td><td>Click the + to add ha1 and ha2.</td></tr></table>

3. Click OK. 

4. On the secondary FortiGate (FG-1800F), go to System > HA. 

5. Configure the following settings: 

<table><tr><td>Mode</td><td>Active-Passive</td></tr><tr><td>Device priority</td><td>127</td></tr><tr><td>Group ID</td><td>0</td></tr><tr><td>Group name</td><td>Example_cluster</td></tr><tr><td>Password</td><td>Enter a password.</td></tr><tr><td>Session pickup</td><td>Enable this setting.</td></tr><tr><td>Monitor interfaces</td><td>Click the + to add port5 and port6.</td></tr><tr><td>Heartbeat interfaces</td><td>Click the + to add ha1 and ha2.</td></tr></table>

6. Click OK. 

7. Verify that the cluster status is Synchronized. 

<table><tr><td colspan="11">FortiGate 1800F
MGMT1 MGMT2 HA1 HA2
3 5 7 9 11 13 15 17 19 21 23 25 27 29 31 33 35 37 38 39 40</td></tr><tr><td colspan="11">FortiGate-1800F (Primary)</td></tr><tr><td colspan="11">Refresh Edit Pin interface faceplate Remove device from HA cluster</td></tr><tr><td>Status</td><td>Priority</td><td>Hostname</td><td>Serial No.</td><td>Role</td><td>System Uptime</td><td>Sessions</td><td colspan="4">Throughput</td></tr><tr><td>Synchronized</td><td>128</td><td>FortiGate-1800F</td><td>FD180FTK</td><td>Primary</td><td>26m 38s</td><td>20</td><td colspan="4">1.95 Mbps</td></tr><tr><td>Synchronized</td><td>127</td><td>FortiGate-1800F</td><td>FG180FTK</td><td>Secondary</td><td>31m 59s</td><td>2</td><td colspan="4">74.00 kbps</td></tr></table>

# To configure the FGCP cluster in the CLI:

1. Configure the primary FortiGate (FG-1800F-DC): 

```txt
config system ha  
set group-name "Example_cluster"  
set mode a-p  
set password******************  
set hbdev "ha2" 0 "ha1" 0  
set session-pickup enable  
set override disable  
set monitor "port5" "port6"  
end 
```

2. Configure the secondary FortiGate (FG-1800F): 

```txt
config system ha  
set group-name "Example_cluster"  
set mode a-p  
set password******************  
set hbdev "ha2" 0 "ha1" 0  
set session-pickup enable  
set override disable  
set priority 127  
set monitor "port5" "port6"  
end 
```

3. Verify the cluster status on the primary FortiGate: 

```txt
get system ha status   
HA Health Status: OK   
Model: FortiGate-1800F   
Mode: HA A-P   
Group Name: Example_cluster   
Group ID: 0   
Debug: 0   
Cluster Uptime: 0 days 0:56:11   
Cluster state change time: 2023-05-29 19:11:14   
Primary selected using: <2023/05/29 19:11:14> vcluster-1: FG180FTK*****1 is selected as the primary because its uptime is larger than peer member FG180FTK*****2. <2023/05/29 18:59:45> vcluster-1: FG180FTK*****2 is selected as the primary because its uptime is larger than peer member FG180FTK*****1. <2023/05/29 18:59:45> vcluster-1: FG180FTK*****1 is selected as the primary because its override priority is larger than peer member FG180FTK*****2.   
ses_pickup: enable, ses_pickup_delay=disable   
override: disable   
Configuration Status: FG180FTK*****1(updated 4 seconds ago): in-sync FG180FTK*****1 chksum dump: 95 4e 92 c3 39 75 8e 0e db 83 8d b7 b2 b1 9f 04 FG180FTK*****2(updated 5 seconds ago): in-sync FG180FTK*****2 chksum dump: 95 4e 92 c3 39 75 8e 0e db 83 8d b7 b2 b1 9f 04 System Usage stats: 
```

```typescript
FG180FTK*****1(updated 4 seconds ago): sessions=4, npu-sessions=0, average-cpu-user/nice/system/idle=0%/0%/0%/99%, memory=22% FG180FTK*****2(updated 5 seconds ago): sessions=0, npu-sessions=0, average-cpu-user/nice/system/idle=0%/0%/0%/99%, memory=22% HBDEV stats: FG180FTK*****1(updated 4 seconds ago): ha2: physical/10000full, up, rx-bytes/packets/dropped errors=18367581/33512/0/0, tx=9563450/16609/0/0 ha1: physical/10000full, up, rx-bytes/packets/dropped errors=11543018/22166/0/0, tx=12359673/22151/0/0 FG180FTK*****2(updated 5 seconds ago): ha2: physical/10000full, up, rx-bytes/packets/dropped errors=19133123/35087/0/0, tx=10685583/18475/0/0 ha1: physical/10000full, up, rx-bytes/packets/dropped errors=17011332/25876/0/0, tx=11919050/24991/0/0 MONDEV stats: FG180FTK*****1(updated 4 seconds ago): port5: physical/1000full, up, rx-bytes/packets/dropped errors=988220/13742/0/0, tx=106998000/73260/0/0 port6: physical/1000full, up, rx-bytes/packets/dropped errors=107084264/73624/0/0, tx=953158/13611/0/0 FG180FTK*****2(updated 5 seconds ago): port5: physical/1000full, up, rx-bytes/packets/dropped errors=38194/128/0/0, tx=0/0/0/0 port6: physical/1000full, up, rx-bytes/packets/dropped errors=99019/448/0/0, tx=0/0/0/0 Primary : FortiGate-180OF , FG18OFTK*****1 , HA cluster index = 1 Secondary : FortiGate-18OOF , FG18OFTK*****2 , HA cluster index = 0 number of vcluster: 1 vcluster 1: work 169.254.0.2 Primary: FG18OFTK*****1 , HA operating index = 0 Secondary: FG18OFTK*****2 , HA operating index = 1 
```

4. Verify the cluster status on the secondary FortiGate: 

```txt
get system ha status   
HA Health Status: OK   
Model: FortiGate-1800F   
Mode: HA A-P   
Group Name: Example_cluster   
Group ID: 0   
Debug: 0   
Cluster Uptime: 0 days 0:56:53   
Cluster state change time: 2023-05-29 19:11:14   
Primary selected using: <2023/05/29 19:11:14> vcluster-1: FG180FTK*****1 is selected as the primary because its uptime is larger than peer member FG180FTK*****2. <2023/05/29 18:59:45> vcluster-1: FG180FTK*****2 is selected as the primary because its uptime is larger than peer member FG180FTK*****1. <2023/05/29 18:55:03> vcluster-1: FG180FTK*****2 is selected as the primary because it's the only member in the cluster. <2023/05/29 18:54:57> vcluster-1: FG180FTK*****2 is selected as the primary because SET_ 
```

AS_SECONDARY flag is set on peer member FG180FTK*****1.   
ses_pickup: enable, ses_pickup_delay $\equiv$ disable   
override: disable   
...   
Secondary : FortiGate-1800F , FG180FTK*****2, HA cluster index $= 0$ Primary : FortiGate-1800F , FG180FTK*****1, HA cluster index $= 1$ number of vcluster: 1   
vcluster 1: standby 169.254.0.2   
Secondary: FG180FTK*****2, HA operating index $= 1$ Primary: FG180FTK*****1, HA operating index $= 0$ 

# Testing synchronization in the cluster

Based on the preceding example, the interface and firewall policy configurations are changed on the primary FortiGate. These configuration changes and sessions are synchronized to the secondary FortiGate. If the switch interface connected to the primary's port5 is down (port2), this triggers the monitor interface to be down, and the PC1 traffic will fail over to the secondary FortiGate. 

# To test configuration synchronization in the FGCP cluster:

1. Modify configurations on the primary FortiGate (FG-1800F-DC). 

a. Edit the interface settings: 

```ruby
config system interface
edit "port5"
set ip 10.1.100.1 255.255.255.0
set allowaccess ping https ssh http telnet
set alias "To(Client_PC"
config ipv6
set ip6-address 2000:10:1:100::1/64
set ip6-allowaccess ping https ssh http
end
next
edit "port6"
set ip 172.16.200.1 255.255.255.0
set allowaccess ping https ssh http fgfm
set alias "To Servers"
config ipv6
set ip6-address 2000:172:16:200::1/64
set ip6-allowaccess ping https ssh http
end
next
end 
```

b. Edit the firewall policy settings: 

```tcl
config firewall policy  
edit 1  
set name "to_server_policy"  
set srcintf "port5"  
set dstintf "port6" 
```

```txt
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set logtraffic-start enable next  
end 
```

2. On the secondary FortiGate (FG-1800F), verify that the settings were synchronized. 

a. Verify the interface settings: 

```txt
show system interface
config system interface
...
edit "port5"
set vdom "root"
set ip 10.1.100.1 255.255.255.0
set allowaccess ping https ssh http telnet
set type physical
set alias "To(Client_PC"
set snmp-index 9
config ipv6
    set ip6-address 2000:10:1:100::1/64
    set ip6-allowaccess ping https ssh http
end
next
edit "port6"
set vdom "root"
set ip 172.16.200.1 255.255.255.0
set allowaccess ping https ssh http fgfm
set type physical
set alias "To Servers"
set snmp-index 10
config ipv6
    set ip6-address 2000:172:16:200::1/64
    set ip6-allowaccess ping https ssh http
end
next
end 
```

b. Verify the firewall policy settings: 

```txt
show firewall policy   
configfirewall policy edit1 setname"to_server_policy" setuuid82a05e78-fe90-51ed-eb16-ee7bdea60de0 setsrcintf"port5" setdstintf"port6" setactionaccept   
setsrcaddr"all" 
```

```txt
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set logtraffic-start enable next  
end 
```

c. Verify the HA checksum: 

# diagnose sys ha checksum show  
is管理和 primary() $= 0$ is_root_primary() $= 0$ debugzone  
global: 4e 15 af c3 c6 87 32 f5 69 5c b7 33 b1 8b 27 12  
root: 4a 52 e4 f1 6a 2b eb 7d 84 7d f1 48 50 93 fe d9  
all: 95 4e 92 c3 39 75 8e 0e db 83 8d b7 b2 b1 9f 04  
checksum  
global: 4e 15 af c3 c6 87 32 f5 69 5c b7 33 b1 8b 27 12  
root: 4a 52 e4 f1 6a 2b eb 7d 84 7d f1 48 50 93 fe d9  
all: 95 4e 92 C3 39 75 8e 0e db 83 8d b7 b2 b1 9f 04

# To test session synchronization in the FGCP cluster:

1. On PC1, verify the IP address and gateway: 

```txt
root@pc1:\~# ifconfig eth1   
eth1 Link encaps:Ethernet HWaddr 00:0c:29:a0:60:d6 inlet addr:10.1.100.11 Bcast:10.1.100.255 Mask:255.255.255.0   
...   
root@pc1:\~# route -n   
Kernel IP routing table   
Destination Gateway Genmask Flags Metric Ref Use Iface   
0.0.0.0 10.1.100.1 0.0.0.0 UG 0 0 0 eth1   
10.1.100.0 0.0.0.0 255.255.255.0 U 0 0 0 eth1   
10.6.30.0 0.0.0.0 255.255.255.0 U 0 0 0 etho   
169.254.0.0 0.0.0.0 255.255.0.0 U 1000 0 0 etho 
```

2. Using Wget, initiate a large file download with HTTP that will maintain a long session: 

root@pc1:\~# wget http://172.16.200.55/big100MB.html --keep-session-coocies --limit-rate=128k --progress $\equiv$ dot -S -r --delete-after   
--2023-05-29 14:55:33-- http://172.16.200.55/big100MB.html   
Connecting to 172.16.200.55:80... connected..   
HTTP request sent, awaiting response...   
HTTP/1.1 200 OK   
Date: Mon, 29 May 2023 21:55:41 GMT   
Server: Apache/2.4.18 (Ubuntu)   
Last-Modified: Thu, 01 Dec 2016 00:17:35 GMT   
ETag:"6126784-5428dbf967ad3"   
Accept-Ranges: bytes   
Content-Length: 101869444 

Vary:Accept-Encoding   
Keep-Alive:timeout $= 5$ max $= 100$ Connection:Keep-Alive   
Content-Type:text/html   
Length:101869444(97M)[text/html]   
Saving to:'172.16.200.55/big100MB.html'   
OK 0% 199K 8m18s   
50K 0% 100K 12m26s   
100K 0% 200K 11m3s   
150K 0% 100K 12m25s   
200K 0% 100K 13m14s   
250K 0% 200K 12m24s 

3. On the primary FortiGate (FG-1800F-DC), check the session information: 

```ini
# diagnose sys session filter dport 80
# diagnose sys session list
session info: proto=6 proto_state=01 duration=5 expire=3594 timeout=3600 flags=00000000
socketype=0 sockport=0 avidx=0 use=4
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=may_dirty npu synced log-start
statistic(bytes/packets/allow_err): org=112/2/1 reply=60/1/1 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
origin->sink: org pre->post, reply pre->post dev=13->14/14->13 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=noop 10.1.100.11:54752->172.16.200.55:80(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.200.55:80->10.1.100.11:54752(0.0.0.0:0)
pos/(before,after) 0/(0,0), 0/(0,0)
misc=0 policy_id=1 pol_uuididx=15767 auth_info=0 chk_client_info=0 vd=0
serial=0000d80 tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=0000000 ngfwid=n/a
npu_state=0x4000c00 offld-0 offld-R
npu info: flag=0x81/0x81, offload=9/9, ips_offload=0/0, epid=133/132, ipid=132/133,
vlan=0x0000/0x0000
vlifid=132/133, vtag_in=0x0000/0x0000 in_npu=1/1, out_npu=1/1, fwd_en=0/0, qid=12/12
total session: 1 
```

4. On the secondary FortiGate (FG-1800F), check that the session is synchronized: 

```ini
# diagnose sys session filter dport 80
# diagnose sys session list
session info: proto=6 proto_state=01 duration=47 expire=3552 timeout=3600 flags=00000000
socktype=0 socketport=0 avidx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255 
```

state $\equiv$ dirty may_dirty npu syn Ses   
statistic(bytes/packets/allow_err): org $= 0 / 0 / 0$ reply $= 0 / 0 / 0$ tuples $= 2$ tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0   
orgin->sink: org pre->post, reply pre->post dev $= 13 - > 14 / 14 - > 13$ gwy $= 0.0.0.0 / 0.0.0.0$ hook $\equiv$ pre dir $\equiv$ org act $\equiv$ noop 10.1.100.11:54752->172.16.200.55:80(0.0.0.0:0)   
hook $\equiv$ post dir $\equiv$ reply act $\equiv$ noop 172.16.200.55:80->10.1.100.11:54752(0.0.0.0:0)   
pos/(before,after) $0 / (0,0)$ , 0/(0,0)   
misc $= 0$ policy_id $= 1$ pol_uuid_idx $= 0$ auth_info $= 0$ chk_client_info $= 0$ vd $= 0$ serial $= 00000d80$ tos $= \mathrm{ff} / \mathrm{ff}$ app_list $= 0$ app $= 0$ url_cat $= 0$ rpdb_link_id $= 00000000$ ngfwid=n/a   
npu_state $= 0\times 400000$ npu info: flag $= 0\times 0\theta /0\times 0\theta$ , offload $= 0 / 0$ , ips_offload $= 0 / 0$ , epid $= 0 / 0$ , ipid $= 0 / 0$ , vlan $= 0\times 0000 / 0\times 0000$ vlifid $= 0 / 0$ , vtag_in $= 0\times 000\theta /0\times 000\theta$ in_npu $= 0 / 0$ , out_npu $= 0 / 0$ , fwd_en $= 0 / 0$ , qid $= 0 / 0$ no_ofld_reason:   
total session: 1 

# To test failover in the FGCP cluster:

1. On the switch connected to port5 of the primary FortiGate, change port2's status to be down: 

```txt
config switch physical-port edit port2 set status down next end 
```

2. Check the HA status on the primary FortiGate (FG-1800F-DC), which now becomes the secondary device: 

get system ha status   
HA Health Status: WARNING: FG180FTK*****1 has mondev down;   
Model: FortiGate-1800F   
Mode: HA A-P   
Group Name: Example_cluster   
Group ID: 0   
Debug: 0   
Cluster Uptime: 0 days 1:16:13   
Cluster state change time: 2023-05-29 20:08:56   
Primary selected using: <2023/05/29 20:08:56> vcluster-1: FG180FTK*****2 is selected as the primary because the value 0 of link-failure $^+$ pingsvr-failure is less than peer member FG180FTK*****1. <2023/05/29 19:11:14> vcluster-1: FG180FTK*****1 is selected as the primary because its uptime is larger than peer member FG180FTK*****2. <2023/05/29 18:59:45> vcluster-1: FG180FTK*****2 is selected as the primary because its uptime is larger than peer member FG180FTK*****1. <2023/05/29 18:59:45> vcluster-1: FG180FTK*****1 is selected as the primary because its override priority is larger than peer member FG180FTK*****2. ses_pickup: enable, ses_pickup_delay=disable override: disable   
Secondary : FortiGate-1800F , FG180FTK*****1, HA cluster index = 1 

```txt
Primary : FortiGate-1800F , FG180FTK*****2, HA cluster index = 0  
number of vcluster: 1  
vcluster 1: standby 169.254.0.1  
Secondary: FG180FTK*****1, HA operating index = 1  
Primary: FG180FTK*****2, HA operating index = 0 
```

3. Check the HA status on the new primary FortiGate (FG-1800F): 

get system ha status   
HA Health Status: WARNING: FG180FTK*****1 has mondev down;   
Model: FortiGate-1800F   
Mode: HA A-P   
Group Name: Example_cluster   
Group ID: 0   
Debug: 0   
Cluster Uptime: 0 days 1:19:9   
Cluster state change time: 2023-05-29 20:08:56   
Primary selected using: <2023/05/29 20:08:56> vcluster-1: FG180FTK*****2 is selected as the primary because the value 0 of link-failure $^+$ pingsvr-failure is less than peer member FG180FTK*****1. <2023/05/29 19:11:14> vcluster-1: FG180FTK*****1 is selected as the primary because its uptime is larger than peer member FG180FTK*****2. <2023/05/29 18:59:45> vcluster-1: FG180FTK*****2 is selected as the primary because its uptime is larger than peer member FG180FTK*****1. <2023/05/29 18:55:03> vcluster-1: FG180FTK*****2 is selected as the primary because it's the only member in the cluster.   
ses_pickup: enable, ses_pickup_delay=disable   
override: disable   
...   
Primary : FortiGate-1800F , FG180FTK*****2, HA cluster index = 0   
Secondary : FortiGate-1800F , FG180FTK*****1, HA cluster index = 1 number of vcluster: 1   
vcluster 1: work 169.254.0.1   
Primary: FG180FTK*****2, HA operating index = 0   
Secondary: FG180FTK*****1, HA operating index = 1 

4. On PC1, verify that the HTTP traffic remains uninterrupted: 

```txt
74700K 75% 100K 3m13s  
74750K 75% 200K 3m13s  
74800K 75% 100K 3m12s  
74850K 75% 200K 3m12s  
74900K 75% 100K 3m12s  
74950K 75% 100K 3m11s  
75000K 75% 200K 3m11s  
75050K 75% 100K 3m10s  
75100K 75% 200K 3m10s  
75150K 75% 100K 3m10s 
```

# FGCP multi-version cluster upgrade

The FGCP multi-version cluster (MVC) upgrade mode allows manual control over the cluster member that is being upgraded. HA members can temporarily run in an MVC while administrators perform tests to confirm traffic can pass through the upgraded member smoothly. 

The syntax of the existing upgrade mode has been updated starting in 7.4.1: 

```txt
config system ha
    set upgrade-mode {simultaneous | uninterrupted | local-only | secondary-only}
end 
```

```css
upgrade-mode{simultaneous | uninterrupted| local-only | secondary-only} 
```

Set the mode to upgrade a cluster. 

l simultaneous: all HA members upgrade at the same time (set uninterruptible-upgrade disable in 7.4.0 and earlier). 

l uninterruptible: secondary HA members are upgraded first, followed by the primary member (set uninterruptible-upgrade enable in 7.4.0 and earlier). 

l local-only: only upgrade the local member in which the firmware is uploaded. 

l secondary-only: only upgrade the secondary members. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/e482fc63c451cd3bb40e36bd442e995c3c3b95d46062691b8f8f07982e2f2c8f.jpg)


The local-only and secondary-only upgrade options are advanced configurations that should only be used to temporarily put the HA cluster in MVC operation mode. While in this operation, states and sessions (such as the session table and routing table) are synchronized, but configuration changes are not synchronized between cluster members in different builds. If more than two members are in the cluster, the configurations between members in the same builds will be synchronized. The configurations for the entire cluster will be synchronized once the upgrade process has completed. 

# How it works

In local-only and secondary-only modes, the specific cluster member is upgraded and sessions are synchronized to it. The following tables show which members are upgraded based on the mode and where the upgrade is initiated. 

# local-only

# Upgrade method

# Outcome

# Recommendation

Initiate the upload or upgrade on the primary. 

The primary member is upgraded. 

Not recommended. 

Initiate the upload or upgrade on the secondary member. 

The secondary member where the image is uploaded is upgraded. 

Recommended when selecting a specific HA member to upgrade. 

<table><tr><td colspan="3">secondary-only</td></tr><tr><td>Upgrade method</td><td>Outcome</td><td>Recommendation</td></tr><tr><td>Initiate the upload or upgrade on the primary.</td><td>All non-primary members are upgraded.</td><td>Recommended for scenarios where there is more than one secondary HA member.</td></tr><tr><td>Initiate the upload or upgrade on the secondary member.</td><td>The secondary member where the image is uploaded is upgraded.</td><td>Same result as initiating an upgrade on a secondary member in local-only mode.</td></tr></table>

This can apply to any HA clusters with two or more members. Administrators can initiate an upgrade on a secondary member by using its CLI console or accessing the device's GUI from its HA management interface. 

Initially, when you prepare an HA cluster in A-P mode for upgrade, traffic passes through the primary unit (Node-A) as the secondary unit (Node-B) sits on standby. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/61b1d9fc00b65a186602dd98f782aa5fa2db1965efa98b363ccb901c56b91992.jpg)


After the upgrade is completed on a secondary unit, states and sessions are synchronized. The members are now operating in MVC mode; however, traffic continues to pass through Node-A. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/c0c2bf363816627e31ab83c3cb01801fd87709964ad04652c565fa12f00f78bf.jpg)


Administrators can manually trigger failover to make Node-B the new primary when ready. This can be done by resetting the HA uptime or changing device priorities, whichever method is desired. Traffic now passes through Node-B. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/32fe7880e4178140b97f27614879c702f699d8c1dd76a3333780fffb8874a9d7.jpg)


The upgraded system (Node-B) can be tested to verify that traffic can pass smoothly. If verification fails, administrators can trigger a failover to fail back to Node-A to avoid any downtime. 

If verification is successful, administrators can manually trigger an upgrade on Node-A to bring the HA member up to the same version as Node-B to complete the HA upgrade procedure. This can be performed by accessing Node-A’s GUI from its HA management interface or using its CLI console. 

# Example 1: upgrade a single secondary member using the local-only upgrade option

In this example, three HA members are running in an FGCP A-P HA cluster. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/670a17008ed8c5f1d0e803d55bcacc794299ccb002942a6d97bd7aba89ac75f5.jpg)


The member FGVM02TM22027808 is acting as the primary and forwarding traffic. The member FGVM02TM22027810 is chosen for upgrade. 

The cluster is originally running build 2456. The secondary unit is upgraded to build 2461. Fictitious build numbers are used in this example to demonstrate functionality of the feature. 

# To configure the HA cluster:

```txt
config system ha  
set group-id 260  
set group-name "hagroup"  
set mode a-p  
set password ***  
set hbdev "port3" 0  
set session-pickup enable  
set upgrade-mode local-only  
end 
```

# To perform the upgrade:

1. On the secondary member (FGVM02TM22027810), log in to the CLI console. 

2. Execute a TFTP upgrade: 

```txt
FGVM02TM22027810 # execute restore image tftp /home/Images/FortiOS/v7.00/images/build2461/FGT_VM64-v7-build2461-FORTINET.out 172.16.100.71  
This operation will replace the current firmware version!  
Do you want to continue? (y/n)y  
Please wait...  
Connect to ftp server 172.16.100.71 ...  
Get image from ftp server OK.  
Verifying the signature of the firmware image.  
Please wait for system to restart. 
```

3. After the upgrade is complete, verify the version running on the secondary member: 

```txt
FGVM02TM22027810 # get system status  
Version: FortiGate-VM64 v7.4.1, build2461, 230828 (interim) 
```

4. On the primary unit, verify that HA is still formed between the three members: 

```txt
FGVM02TM22027808 # diagnose sys ha dump-by group  
<hatalk> vcluster_1: ha_prio=0(primary), state/chg_time/now=2(work)/1692750721/1693262149  
HA information.  
group-id=260, group-name='hagroup'  
has_no_aes128_gcm_sha256_member=0  
gmember_NR=3  
'FGVM02TM22027808': ha_ipidx=2, hbPacket_version=10, last_hb_jiffies=0, linkfails=0,  
weight/o=0/0, support_aes128_gcm_sha256=1  
'FGVM02TM22027809': ha_ipidx=1, hbPacket_version=12, last_hb_jiffies=51142842, linkfails=3,  
weight/o=0/0, support_aes128_gcm_sha256=1  
hbdev_NR=1: port3(mac=000c..de, last_hb_jiffies=51142842, hb Losing=0),  
'FGVM02TM22027810': ha_ipidx=0, hbPacket_version=4, last_hb_jiffies=51142858, linkfails=3,  
weight/o=0/0, support_aes128_gcm_sha256=1  
hbdev_NR=1: port3(mac=000c..1a, last_hb_jiffies=51142858, hb Losing=0),  
vcluster_NR=1  
vcluster-1: start_time=1692750718(2023-08-22 17:31:58), state/o/chg_time=2(work)/2  
/work)/1692750721(2023-08-22 17:32:01)  
pingsvrFlip_timeout/expire=3600s/0s  
mondev: port1(prio=50,is_aggr=0, status=1) port7(prio=50,is_aggr=0, status=1) port8  
(prio=50,is_aggr=0, status=1)  
'FGVM02TM22027808': ha_prio/o=0/0, linkfailure=0, pingsvr Failure=0, flag=0x00000001,  
mem_failover=0, uptime reset_cnt=510868/0  
'FGVM02TM22027809': ha_prio/o=1/1, link Failure=0, pingsvr Failure=0, flag=0x00000000,  
mem_failover=0, uptime reset_cnt=510857/0 
```

```txt
'FGVM02TM22027810': ha_prio/o=2/2, linkfailure=0, pingsvrfailure=0, flag=0x00000000, mem_failover=0, uptime/reset_cnt=0/0 
```

5. Fail over the HA cluster so that the secondary member, FGVM02TM22027810, becomes the primary. Since override is not enabled and the HA primary is determined by uptime, you can reset the HA uptime on the units that were not upgraded: 

```txt
diagnose sys ha reset-uptime 
```

6. Once verification on the upgraded member is successful, repeat step 2 to perform upgrades on the remaining units. 

# Example 2: upgrade multiple secondary members using the secondary-only upgrade option

Using the same topology as example 1, the three HA cluster members are originally running build 2456. Both secondary units are upgraded using the secondary-only upgrade option. Fictitious build numbers are used in this example to demonstrate functionality of the feature. 

# To configure the HA cluster:

```txt
config system ha  
set group-id 260  
set group-name "hagroup"  
set mode a-p  
set password ***  
set hbdev "port3" 0  
set session-pickup enable  
set upgrade-mode secondary-only  
end 
```

# To perform the upgrade:

1. On the primary unit (FGVM02TM22027808), log in to the CLI console. 

2. Execute a TFTP upgrade: 

```txt
FGVM02TM22027808 # execute restore image tftp /home/Images/FortiOS/v7.00/images/build2461/FGT_VM64-v7-build2461-FORTINET.out 172.16.100.71 
```

3. After the upgrade is complete, verify the version running on the secondary members. 

a. Member 1: 

```txt
FGVM02TM22027809 # get system status  
Version: FortiGate-VM64 v7.4.1, build2461, 230828 (interim) 
```

b. Member 2: 

```txt
FGVM02TM22027810 # get system status  
Version: FortiGate-VM64 v7.4.1, build2461, 230828 (interim) 
```

4. On the primary unit, verify that HA is still formed between the three members: 

FGVM02TM22027808 # diagnose sys ha dump-by group HA information.   
group-id=260, group-name='hagroup'   
has_no_aes128_gcm_sha256_member=0   
gmember_NR=3 'FGVM02TM22027808':ha_ipidx=2,hb(Packet_version=19,last_hb_jiffies $\coloneqq$ 0,linkfails $\coloneqq$ 0, weight/o $= 0 / 0$ , support_aes128_gcm_sha256=1 'FGVM02TM22027809':ha_ipidx=1,hb(Packet_version=4,last_hb_jiffies $= 51358055$ , linkfails $\coloneqq$ 3, weight/o $= 0 / 0$ , support_aes128_gcm_sha256=1 hbdev_NR=1:port3mac $\coloneqq$ 000c..de,last_hb_jiffies $= 51358055$ ,hb_loss $\coloneqq 0$ - 'FGVM02TM22027810':ha_ipidx $\coloneqq$ 0,hb(Packet_version $\coloneqq$ 5,last_hb_jiffies $= 51358057$ , linkfails $\coloneqq$ 3, weight/o $= 0 / 0$ , support_aes128_gcm_sha256=1 hbdev_NR=1:port3mac $\coloneqq$ 000c..1a,last_hb_jiffies $= 51358057$ ,hb_loss $\coloneqq$ 0),   
vcluster_NR=1   
vcluster-1: start_time $= 1692750718(2023 - 08 - 22$ 17:31:58),state/o/chg_time $= 2$ (work)/2 (work)/1692750721(2023-08-22 17:32:01) pingsvrFlip_timeout/expire $= 3600s / 0s$ mondev: port1(prio $= 50$ ,is_aggr $= 0$ ,status $\coloneqq$ 1) port7(prio $= 50$ ,is_aggr $= 0$ ,status $\coloneqq$ 1) port8 (prio $= 50$ ,is_aggr $= 0$ ,status $\coloneqq$ 1) 'FGVM02TM22027808':ha_prio/o $= 0 / 0$ ,link Failure $\coloneqq$ 0,pingsvr Failure $\coloneqq$ 0,flag $\coloneqq$ 0x00000001, mem_failover $\coloneqq$ 0, uptime/reset_cnt $= 512775 / 0$ 'FGVM02TM22027809':ha_prio/o $= 2 / 2$ ,link Failure $\coloneqq$ 0,pingsvr Failure $\coloneqq$ 0,flag $\coloneqq$ 0x00000000, mem_failover $\coloneqq$ 0, uptime/reset_cnt $= 0 / 0$ 'FGVM02TM2202781O':ha_prio/o $= 1 / 1$ ,link Failure $\coloneqq$ 0,pingsvr Failure $\coloneqq$ 0,flag $\coloneqq$ 0x00000000, mem_failover $\coloneqq$ 0, uptime/reset_cnt $= 1 / 0$ 

# Manual failover of FortiGates deployed in an A-P architecture with VWP and using wildcard VLAN

When the bounce-intf-upon-failover command is enabled, all monitored interfaces, includes aggregate interface members, are explicitly brought down during failover on the secondary device. This enhancement addresses a previous limitation where only the native VLAN received Gratuitous ARPs, leaving non-native VLANs unaware of the failover event. 

```txt
config system ha
    set bounce-intf-upon-failover {enable | disable}
end 
```

# Example

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/619aa801dd851fd983c1ea168d8b6aba936bb1086c814cd3dff98d52cccaa107.jpg)


1. Configure HA with bounce-intf-upon-failover enabled: 

```txt
config system ha  
set group-id 222  
set group-name "FG_HA"  
set mode a-p  
set password******************  
set hbdev "ha1" 50 "ha2" 100  
set encryption enable  
set authentication enable  
set session-pickup enable  
set override disable  
set monitor "wan1" "port1"  
set ipsec-phase2-proposal aes256gcm  
set bounce-intf-upon-failover enable  
end 
```

2. Configure vlan20 on port1: 

```txt
config system interface  
edit "vlan20"  
set vdom "root"  
set device-identification enable  
set snmp-index 36  
set interface "port1"  
set vlanid 20  
next  
end 
```

3. Configure VWP with members vlan20 and wan1: 

```txt
config system virtual-wire-pair edit "sss" set member "vlan20" "wan1" next end 
```

4. Initiate a ping from PC1 to PC5 which go through the Virtual-Wire-Pair 

5. Check the FDB table on the primary device: 

```txt
diagnose netlink brctl name host sss_v.b show bridge control interface sss_v.b host. fdb: hash size=8192, used=10, num=10, depth=1, gc_time=4, ageing_time=300, version count=160109 Bridge sss_v.b host table port no device devname mac addr tl attributes 2 7 wan1 e0:23:ff:34:e0:90 1 Hit(1) 2 7 wan1 00:09:0f:09:de:02 0 Local Static 1 41 vlan20 00:0c:29:10:48:dc 93 Hit(93) 2 7 wan1 e0:23:ff:fc:f4:02 2 Hit(2) 2 7 wan1 02:42:ac:10:c8:2c 275 2 7 wan1 02:42:ac:10:c8:37 0 Hit(0) 1 41 vlan20 00:00:5e:00:01:01 0 Hit(0) 2 7 wan1 00:0c:29:10:48:e6 93 Hit(93) 1 41 vlan20 02:42:0a:01:64:16 0 Hit(0) 1 41 vlan20 00:09:0f:09:de:06 0 Local Static 
```

6. Check the FDB table on the secondary device: 

```txt
diagnose netlink brctl name host sss_v.b show bridge control interface sss_v.b host. fdb: hash size=8192, used=10, num=10, depth=1, gc_time=4, ageing_time=300, version_count=0 Bridge sss_v.b host table port no device devname mac addr tl attributes 1 41 vlan20 00:03:e3:89:49:f2 150 1 41 vlan20 00:0c:29:10:48:dc 145 2 7 wan1 04:d5:90:04:f8:9c 0 Local Static 2 7 wan1 02:42:ac:10:c8:2c 193 1 41 vlan20 02:42:0a:01:64:0b 49 2 7 wan1 02:42:ac:10:c8:37 189 1 41 vlan20 00:00:5e:00:01:01 0 2 7 wan1 00:0c:29:10:48:e6 49 1 41 vlan20 02:42:0a:01:64:16 189 1 41 vlan20 04:d5:90:04:f8:a0 0 Local Static 
```

7. Check the MAC address table on the incoming switch: 

```txt
diagnose switch mac-address list   
MAC: 04:d5:90:04:f8:a0 VLAN: 20 Port: port1.port-id 1) Flags: 0x00000041 [ hit dynamic ]   
MAC: e8:1c:ba:f2:a4:d6 VLAN: 20 Port: port2.port-id 2) Flags: 0x00000041 [ hit dynamic ]   
MAC: 00:00:5e:00:01:01 VLAN: 20 Port: port3.port-id 3) Flags: 0x00000041 [ hit dynamic ]   
MAC: e0:23:ff:fc:f4:02 VLAN: 20 Port: port2.port-id 2) Flags: 0x00000041 [ hit dynamic ]   
MAC: 02:42:0a:01:64:16 VLAN: 20 Port: port21.port-id 21) 
```

```html
Flags: 0x00000041 [ hit dynamic ]  
MAC: 02:42:ac:10:c8:37 VLAN: 20 Port: port2.port-id 2) Flags: 0x00000041 [ hit dynamic ]  
MAC: e0:23:ff:95:70:96 VLAN: 1 Port: internal.port-id 29) Flags: 0x00000060 [ static ]  
MAC: 00:09:0f:09:6f:09 VLAN: 20 Port: port2.port-id 2) Flags: 0x00000041 [ hit dynamic ]  
MAC: 00:0c:29:10:48:e6 VLAN: 20 Port: port2.port-id 2) Flags: 0x00000041 [ hit dynamic ]  
MAC: 00:0c:29:10:48:dc VLAN: 20 Port: port21.port-id 21) Flags: 0x00000041 [ hit dynamic ]  
MAC: 00:03:e3:89:49:f2 VLAN: 20 Port: port19.port-id 19) Flags: 0x00000041 [ hit dynamic ]  
Total Displayed: 11 
```

8. Initiate HA failover: 

```txt
execute ha failover set x 
```

9. Confirm that the ping traffic is still going. 

10. Recheck the FDB tables and note that the primary and secondary have switched. 

11. Check the MAC address table on the incoming switch: 

diagnose switch mac-address list   
MAC:04:d5:90:04:f8:a0 VLAN:20 Port:port1 port-id 1) Flags:0x00000041 [hit dynamic]   
MAC:e8:1c:ba:f2:a4:d6 VLAN:20 Port:port2 (port-id 2) Flags:0x00000041 [hit dynamic]   
MAC:00:00:5e:00:01:01 VLAN:20 Port:port3 (port-id 3) Flags:0x00000041 [hit dynamic]   
MAC:e0:23:ff:fc:f4:02 VLAN:20 Port:port1 (port-id 1) Flags:0x00000041 [hit dynamic]   
MAC:02:42:0a:01:64:16 VLAN:20 Port:port21 (port-id 21) Flags:0x00000041 [hit dynamic]   
MAC:02:42:ac:1o:c8:37 VLAN:20 Port:port1 (port-id 1) Flags:0x00000041 [hit dynamic]   
MAC:e0:23:ff:95:70:96 VLAN:1 Port:internal (port-id 29) Flags: $0\mathrm{x}0\mathrm{O}\mathrm{O}\mathrm{O}\mathrm{O}\mathrm{O}6\mathrm{O}$ [static] 

```html
MAC: e0:23:ff:34:e0:90 VLAN: 20 Port: port1.port-id 1) Flags: 0x00000041 [ hit dynamic ]   
MAC: e0:23:ff:34:e0:8f VLAN: 20 Port: port1.port-id 1) Flags: 0x00000041 [ hit dynamic ]   
MAC: 00:0c:29:18:2d:90 VLAN: 20 Port: port1.port-id 1) Flags: 0x00000041 [ hit dynamic ]   
MAC: 00:0c:29:10:48:e6 VLAN: 20 Port: port1.port-id 1) Flags: 0x00000041 [ hit dynamic ]   
MAC: 00:0c:29:10:48:dc VLAN: 20 Port: port21.port-id 21) Flags: 0x00000041 [ hit dynamic ]   
MAC: 00:09:0f:09:de:03 VLAN: 20 Port: port1.port-id 1) Flags: 0x00000041 [ hit dynamic ]   
MAC: 00:09:0f:09:de:02 VLAN: 20 Port: port1.port-id 1) Flags: 0x00000041 [ hit dynamic ]   
MAC: 00:03:e3:89:49:f2 VLAN: 20 Port: port19.port-id 19) Flags: 0x00000041 [ hit dynamic ]   
Total Displayed: 15 
```

12. Check the FortiSwitch logs: 

```txt
execute log display  
420 logs found.  
10 logs returned. 
```

```txt
1: 2025-07-10 17:35:14 log_id=0105008255 type=event subtype=spanning_tree pri=notice vd=root
user="stp_dacon" action=state-change unit="primary" switch.physical-port="port2"
instanceid="0" event="state migration" oldstate="discarding" newstate="forwarding"
msg="primary port port2 instance 0 changed state from discarding to forwarding" 
```

```txt
2: 2025-07-10 17:35:12 log_id=0105008255 type=event subtype=spanning_tree pri=notice vd=root
user="stp_dacon" action=role-change unit="primary" switch.physical-port="port2"
instanceid="0" event="role migration" oldrole="disabled" newrole="designated" msg="primary
port port2 instance 0 changed role from disabled to designated" 
```

```html
3: 2025-07-10 17:35:12 log_id=0100001400 type=event subtype=link pri=information vd=root unit="primary" switch.physical-port="port2" status="up" msg="primary switch port port2 has come up" 
```

```txt
4: 2025-07-10 17:35:09 log_id=0105008255 type=event subtype=spanning_tree pri=notice vd=root
user="stp_dacon" action=state-change unit="primary" switch.physical-port="port2"
instanceid="0" event="state migration" oldstate="forwarding" newstate="discarding"
msg="primary port port2 instance 0 changed state from forwarding to discarding" 
```

```txt
5: 2025-07-10 17:35:09 log_id=0105008255 type=event subtype=spanning_tree pri=notice vd=root 
```

user="stp_daemon" action $=$ role-change unit="primary" switch.physical-port $=$ "port2" instanceid="0" event $=$ "role migration" oldrole $=$ "designated" newrole $=$ "disabled" msg="primary port port2 instance 0 changed role from designated to disabled" 

6: 2025-07-10 17:35:09 log_id=0100001401 type $=$ event subtype $^ { 1 = }$ link pri=information vd=root unit="primary" switch.physical-port $\mathbf { \lambda } =$ "port2" status $=$ "down" msg="primary switch port port2 has gone down" 

7: 2025-07-10 17:20:10 log_id=0103032001 type $=$ event subtype $^ { \ast = }$ system pri $\mathbf { \Psi } _ { \cdot } =$ information vd=root user="admin" ui $\mathbf { \Psi } _ { \cdot } =$ console action $\mid =$ login status $=$ success reason $\mid =$ none profile $^ { \ast = }$ "super_admin" msg="Administrator admin logged in successfully from console" 

8: 2025-07-10 17:19:30 log_id=0103032002 type $=$ event subtype $^ { \ast = }$ system pri $\mathbf { \Psi } _ { \cdot } =$ alert vd=root user="8TZWR/tWanTlR11x9Diizg $= =$ " ui ${ } . = { }$ console action $=$ login status $=$ failed reason $=$ "name_invalid" msg="Administrator 8TZWR/tWanTlR11x9Diizg $\scriptstyle = =$ login failed from console because of invalid user name" 

9: 2025-07-10 11:10:33 log_id=0105008255 type $=$ event subtype $^ { \ast = }$ spanning_tree pri $=$ notice vd=root user="stp_daemon" action $=$ state-change unit="primary" switch.physical-port $=$ "port9" instanceid="0" event="state migration" oldstate $=$ "discarding" newstate="forwarding" msg="primary port port9 instance 0 changed state from discarding to forwarding" 

10: 2025-07-10 11:10:32 log_id=0105008255 type $=$ event subtype $=$ spanning_tree pri=notice vd=root user="stp_daemon" action $=$ state-change unit="primary" switch.physical-port $=$ "port3" instanceid="0" event $=$ "state migration" oldstate $^ { \ast = }$ "discarding" newstate="forwarding" msg="primary port port3 instance 0 changed state from discarding to forwarding" 

# Troubleshoot an HA formation

The following are requirements for setting up an HA cluster or FGSP peers. 

Cluster members must have: 

l The same model. 

l The same hardware configuration. 

l The same connections. 

l The same generation. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/1a6fd935ca5763947618b440254fa3be7fce280ca0e803aa8ae8bec261fb4741.jpg)


The requirement to have the same generation is done as a best practice as it avoids issues that can occur later on. If you are unsure if the FortiGates are from the same generation, please contact customer service. 

# Troubleshooting common HA formation errors

One member keeps shutting down during HA setup (hard drive failure): 

If one member has a hard drive failure but the other does not, the one with the hard drive failure will be shut down during HA setup. In this case, RMA the member to resolve the issue. 

# Split brain scenario:

A split brain scenario occurs when two or more members of a cluster cannot communicate with each other on the heartbeat interface, causing each member to think it is the primary. As a result, each member assumes the primary HA role and applies the same IP and virtual MAC addresses on its interfaces. This causes IP and MAC conflicts on the network, and causes flapping on L2 devices when they learn the same MAC address on ports connected to different FortiGates. 

A split brain scenario is usually caused by a complete lost of the heartbeat link or links. This can be a physical connectivity issue, or less commonly, something blocking the heartbeat packets between the HA members. Another cause is congestion and latency in the heartbeat links that exceeds the heartbeat lost intervals and thresholds. 

The following are common symptoms of a split brain scenario: 

l The connections to the FortiGates in the cluster work intermittently when trying to connect with administrative access. 

l Sessions cannot be established through the FortiGate, and the traffic drops. 

l When logging in to the FortiGates using the console, get system ha status shows each FortiGate as the primary. 

To resolve a split brain scenario: 

l Be physically on-site with the FortiGates (recommended). If this is not possible, connect to the FortiGates using console access. 

l Identify the heartbeat ports, and verify that they are physically connected and up. 

l Verify that heartbeat packets are being sent and received on the heartbeat ports. 

l Verify that the HA configurations match between the HA members. The HA mode, group-name, group-id, and password settings should be the same. Different group-id values will result in different virtual MAC addresses, which might not cause a MAC conflict. However, an IP conflict can still occur. 

l If everything seems to be in working order, run get system ha status to verify that HA has formed successfully. 

To avoid a split brain scenario: 

l In a two-member HA configuration, use back-to-back links for heartbeat interface instead of connecting through a switch. 

l Use redundant HA heartbeat interfaces. 

l In a configuration where members are in different locations, ensure the heartbeat lost intervals and thresholds are longer than the possible latency in the links. 

# FGSP

Standalone FortiGates or FGCP clusters can be integrated into the load balancing configuration using the FortiGate Session Life Support Protocol (FGSP) in a network where traffic is load balanced by an upstream load balancer and scanned by downstream FortiGates. FGSP can perform session synchronization of IPv4 and IPv6 TCP, SCTP, UDP, ICMP, expectation, RSSO authenticated user logon information, and NAT sessions to keep the session tables synchronized on all entities. If one of the FortiGates fails, the upstream load balancer should detect the failed member and stop distributing sessions to it. Session failover occurs and active sessions fail over to the peers that are still operating. Traffic continues to flow on the new peer without data loss because the sessions are synchronized. 

The FortiGates in FGSP operate as peers that process traffic and synchronize sessions. An FGSP deployment can include two to 16 standalone FortiGates, or two to 16 FortiGate FGCP clusters of two members each. Adding more FortiGates increases the CPU and memory required to keep all of the FortiGates synchronized, and it increases network synchronization traffic. Exceeding the numbers of members is not recommended and may reduce overall performance. By default, FGSP synchronizes all IPv4 and IPv6 TCP sessions, and IPsec tunnels. You can optionally add filters to control which sessions are synchronized, such as synchronizing packets from specific source and destination addresses, source and destination interfaces, or services. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/918412153ac5bc5c3e2d7817dd9f779398f96671a614eaff7548ce45c50ca436.jpg)


FGSP is also compatible with FortiGate VRRP. 

FGSP is primarily used instead of FGCP when external load balancers are part of the topology, and they are responsible for distributing traffic amongst the downstream FortiGates. FGSP provides the means to synchronize sessions between the FortiGate peers without needing a primary member to distribute the sessions like in FGCP active-active mode. If the external load balancers direct all sessions to one peer, the effect is similar to active-passive FGCP HA. If external load balancers balance traffic to both peers, the effect is similar to active-active FGCP HA. The load balancers should be configured so that all packets for any given session are processed by the same peer, including return packets whenever possible. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/75d80f652373896c1b47276cb362c35008aaebb79f9375ff5df74d2b36ccc406.jpg)


# Session pickup

Session pickup is an optional setting that can be enabled to synchronize connectionless (UDP and ICMP) sessions, expectation sessions, and NAT sessions. If session pickup is not enabled, the FGSP does not share session tables for the particular session type, and sessions do not resume after a failover. All sessions are interrupted by the failover and must be re-established at the application level. Many protocols can successfully restart sessions with little, or no, loss of data. Others may not recover as easily. Enable session pickup for sessions that may be difficult to reestablish. Since session pickup requires FortiGate memory and CPU resources, only enable this feature for sessions that need to synchronize. 

# Session synchronization link

The session synchronization link is an optional configuration that allows peers to synchronize sessions over a dedicated interface instead of the interface in which the peer IP is routed. In this configuration, communications occur over L2 instead of L3. Configuring session synchronization links is recommended 

when you want to minimize traffic over the peering interface when there are many sessions that need to be synchronized. 

# Expectation sessions

FortiOS session helpers keep track of the communication of layer 7 protocols, such as FTP and SIP, that have control sessions and expectation sessions. The control sessions establish the link between the server and client, and negotiate the ports and protocols that will be used for data communications. The session helpers then create expectation sessions through the FortiGate for the ports and protocols negotiated by the control session. 

The expectation sessions are the sessions that actually communicate data. For FTP, the expectation sessions transmit files being uploaded or downloaded. For SIP, the expectation sessions transmit voice and video data. Expectation sessions usually have a timeout value of 30 seconds. If the communication from the server is not initiated within 30 seconds, the expectation session times out and traffic will be denied. 

By default, FGSP does not synchronize expectation sessions; if a failover occurs, the sessions will have to be restarted. 

# To synchronize expectation sessions so they continue after a failover:

```txt
config system ha set session-pickup enable set session-pickup-expectation enable end 
```

# NAT session synchronization

NAT sessions are not synchronized by default. You can enable NAT session synchronization by entering the following command: 

```txt
config system ha set session-pickup enable set session-pickup-nat enable end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/308a6f5c437b2f13e48831c90a39a09dc3003547e39aadb9fcb67af36c62ae43.jpg)


When deploying FGCP over FGSP, the session-pickup-nat setting is hidden and enabled by default. It cannot be modified. See FGCP over FGSP per-tunnel failover for IPsec on page 3742 for more information. 

After a failover with this configuration, all sessions that include the IP addresses of interfaces on the failed FortiGate unit will have nowhere to go since the IP addresses of the failed FortiGate unit will no longer be on the network. If you want NAT sessions to resume after a failover you should not configure NAT to use the destination interface IP address, since the FGSP FortiGate units have different IP addresses. To avoid this issue, you should use IP pools with the type set to overload (which is the default IP pool type), as shown in this example: 

```txt
config firewall1ppool edit FGSP-pool set type overload set startup 172.20.120.10 set endip 172.20.120.20 next   
end 
```

In NAT mode, only sessions for route mode security policies are synchronized. FGSP is also available for FortiGate units or virtual domains operating in transparent mode. Only sessions for normal transparent mode policies are synchronized. 

The following topics provide more information about FGSP: 

l FGSP basic peer setup on page 3701 

l Synchronizing sessions between FGCP clusters on page 3706 

l Session synchronization interfaces in FGSP on page 3707 

l UTM inspection on asymmetric traffic in FGSP on page 3710 

l UTM inspection on asymmetric traffic on L3 on page 3713 

l FGSP support for failover with asymmetric traffic and UTM on page 3715 

l Monitor routing prefix for FGSP session failover on page 3716 

l Encryption for L3 on asymmetric traffic in FGSP on page 3720 

l Optimizing FGSP session synchronization and redundancy on page 3720 

l Firmware upgrades in FGSP on page 3725 

l FGSP session synchronization between different FortiGate models or firmware versions on page 3726 

l Applying the session synchronization filter only between FGSP peers in an FGCP over FGSP topology on page 3728 

l FGSP static site-to-site IPsec VPN setup on page 3734 

l FGSP per-tunnel failover for IPsec on page 3736 

l FGCP over FGSP per-tunnel failover for IPsec on page 3742 

l Allow IPsec DPD in FGSP members to support failovers on page 3752 

# FGSP basic peer setup

The FortiGate Session Life Support Protocol (FGSP) is a proprietary HA solution for only sharing sessions between entities based on peer-to-peer communications. The entities could be standalone FortiGates or an FGCP cluster. Sessions are load balanced by an upstream load balancer. Each peer will synchronize its sessions with the other peers so that if a failure occurs, sessions will continue to flow as the load balancer redirects the traffic to the other peers. 

# Basic requirements and limitations

In most production environments, the following requirements should be met: 

l The peers are FortiGates of the same model. 

l The peers are running the same firmware version. 

l There are 2 to 16 standalone FortiGates, or 2 to 16 FortiGate FGCP clusters of two members each. 

l The configurations related to session tables should match. For example, the logical names used in firewall policies, IPsec interface names, VDOM names, firewall policy tables, and so on. 

Two FortiGates must have similar capabilities so that data structures used in session synchronization will match, and are capable of delivering similar performance. Therefore, the same model and firmware version is highly recommended for most production deployments. The limitation on the number of FortiGates in FGSP also ensures that session synchronization will occur smoothly. 

# Example

This example uses two peer FortiGates. The load balancer is configured to send all sessions to Peer_1, and if Peer_1 fails, all traffic is sent to Peer_2. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/e776cdbe5ee1909ad26f4a5d1b8b83b07c823f1a3ef210b161909c9abb1bad73.jpg)


# To configure a basic FGSP peer setup:

These instructions assume that all FortiGates have been factory reset. 

1. Make all the necessary connections as shown in the topology diagram. 

2. On Peer_1, configure the peer IP in which this device will peer with: 

```tcl
config system standalone-cluster  
config cluster-peer  
edit 1  
set peerip 10.10.10.2  
next  
end  
set standalone-group-id 1  
set group-member-id 1  
end 
```

If there are multiple peer IPs from the same peer, enter them as separate entries. If there are multiple peers, enter the IP of each peer in separate entries. See Optimizing FGSP session synchronization and redundancy on page 3720 for an example. 

Sessions by default will be synchronized over layer 3 on the interface in which the current unit connects to the peer's IP. 

3. On Peer_2, configure session synchronization: 

```txt
config system standalone-cluster config cluster-peer edit 1 set peerip 10.10.10.1 
```

```txt
next end set standalone-group-id 1 set group-member-id 2 end 
```

4. Configure identical firewall policies on each peer, such as for traffic going from the same incoming interface (port1) to the outgoing interface (port2). 

# To test the FGSP peer setup:

1. Initiate TCP traffic (like HTTP access) to go through Peer_1. 

2. Check the session information: 

```xml
diagnose sys session filter src <IP_address> 
```

```txt
diagnose sys session list 
```

3. Enter the same commands on Peer_2 to verify if the same session information appears. 

# Optional filters

Filters can be added to synchronize certain types of sessions that meet the filter criteria. 

# To add filters for session synchronization:

```txt
config system standalone-cluster  
config cluster-peer  
edit <id>  
    config session-sync-filter  
    set srcintf <interface>  
    set dstintf <interface>  
    set srcaddr <IPv4_address>  
    set dstaddr <IPv4_address>  
    set srcaddr6 <IPv6_address>  
    set dstaddr6 <IPv6_address>  
    end  
    next  
end 
```

# Filter examples

# To synchronize only sessions with a particular source subnet:

```txt
config system standalone-cluster  
config cluster-peer  
edit 1  
config session-sync-filter  
set srcaddr 192.168.20.0/24 
```

```txt
end next end end 
```

To synchronize only sessions with a particular source address range: 

```txt
config system standalone-cluster  
config cluster-peer  
edit 1  
    config session-sync-filter  
    set srcaddr 192.168.20.10 192.168.20.20  
    end  
    next  
    end  
end 
```

To synchronize only sessions with a particular destination address range: 

```txt
config system standalone-cluster  
config cluster-peer  
edit 1  
    config session-sync-filter  
    set dstaddr6 2001:db8:0:2::/64  
    end  
    next  
    end  
end 
```

# Session pickup

You can enable this setting to synchronize connectionless (UDP and ICMP) sessions, expectation sessions, and NAT sessions. If session pickup is not enabled, the FGSP does not share session tables for the particular session type, and sessions do not resume after a failover. 

To enable UDP and ICMP session synchronization: 

```txt
config system ha set session-pickup enable set session-pickup-connectionless enable end 
```

# Session synchronization

You can specify interfaces used to synchronize sessions in L2 instead of L3 using the session-sync-dev setting. For more information about using session synchronization, see Session synchronization interfaces in FGSP on page 3707. 

# To configure session synchronization over redundant L2 connections:

```txt
config system standalone-cluster
set session-sync-dev <interface 1> [<interface 2>] ... [<interface n>] end 
```

# VDOM synchronization

When multi-VDOM mode is enabled, you can specify the peer VDOM and the synchronized VDOMs. The peer VDOM contains the session synchronization link interface on the peer unit. The synchronized VDOMs' sessions are synchronized using this session synchronization configuration. 

# To synchronize between VDOMs:

```txt
config system standalone-cluster  
config cluster-peer  
edit 1  
set peerip <IP address>  
set peervd <vdom>  
set syncvd <vdom 1> [<vdom 2>] ... [<vdom n>]  
next  
end  
end 
```

# Configuring unique group and member ID

FGSP can function between standalone FortiGates or between FGCP clusters. In either case, the standalone-group-id must match between FGSP members, and the group-member-id must be unique for each FGCP cluster. This allows each member to actively process traffic without any conflict. 

To configure FGSP peering between standalone FortiGates, follow the steps under To configure a basic FGSP peer setup. 

# To configure FGSP peering between different FGCP clusters:

These instructions assume Peer_1 and Peer_2 are in cluster 1, and Peer_3 and Peer_4 are in cluster 2. 

1. On Peer_1, configure the first group ID: 

```txt
config system standalone-cluster
set standalone-group-id 1
set group-member-id 1
end 
```

This configuration will automatically be synchronized to Peer_2 by FGCP (cluster 1). 

2. On Peer_3, configure the second group ID: 

```txt
config system standalone-cluster set standalone-group-id 1 
```

```txt
set group-member-id 2 end 
```

This configuration will automatically be synchronized to Peer_4 by FGCP (cluster 2). 

# Synchronizing sessions between FGCP clusters

Synchronizing sessions between FGCP clusters is useful when data centers in different locations are used for load balancing, and traffic must be shared and flow freely based on demand. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/907e798229e348e372ca2d9c3189a66a53e5e920da0f4f8a9ca2b361dc1980f1.jpg)


There are some limitations when synchronizing sessions between FGCP clusters: 

l All FortiGates must have the same model and generation, hardware configuration, and FortiOS version. 

l A total of 16 clusters can share sessions. 

l The configurations related to session tables should match. For example, the logical names used in firewall policies, IPsec interface names, VDOM names, firewall policy tables, and so on. 

# To configure session synchronization between two clusters:

1. Configure the two clusters (see HA active-passive cluster setup on page 3601 or HA active-active cluster setup on page 3609). 

2. On cluster A, configure the peer IP for the interface: 

```txt
config system interface edit "port5" set vdom "root" set ip 10.10.10.1 255.255.255.0 set allowaccess ping https ssh snmp http telnet next end 
```

In this example, cluster A uses port5 and its IP address, 10.10.10.1, is reachable from another cluster. 

3. On cluster A, configure FGSP, including cluster and session synchronization: 

```txt
config system standalone-cluster set standalone-group-id 1 
```

```txt
set group-member-id 0  
set session-sync-dev <interface>  
config cluster-peer  
edit 1  
set peerip 10.10.10.2  
next  
end  
end 
```

The standalone-group-id must match between FGSP members. The group-member-id is unique for each FGCP cluster. session-sync-dev is an optional command to specify the interfaces to sync sessions. 

4. On cluster B, configure the peer IP for the interface: 

```txt
config system interface edit "port5" set vdom "root" set ip 10.10.10.2 255.255.255.0 set allowaccess ping https ssh snmp http telnet next end 
```

In this example, cluster B uses port5 and its IP address, 10.10.10.2, is reachable from another cluster. 

5. On cluster B, configure FGSP, including cluster and session synchronization: 

```tcl
config system standalone-cluster
set standalone-group-id 1
set group-member-id 1
set session-sync-dev <interface>
config cluster-peer
edit 1
set peerip 10.10.10.1
next
end
end 
```

# Session synchronization interfaces in FGSP

When peering over FGSP, by default, the FortiGates or FGCP clusters share information over L3 between the interfaces that are configured with Peer IP addresses. When a session synchronization interface is configured and FGSP peers are directly connected on this interface, then session synchronization is done over L2, only falling back to L3 if the session synchronization interface becomes unavailable. 

When FGSP peers are formed between standalone FortiGates, the session synchronization process is performed by the kernel with UDP encapsulation. When using a FGSP session synchronization interface, the synchronization process is also offloaded to the kernel, albeit more efficiently without the UDP encapsulation. Therefore, a fast, dedicated, and stable L2 connection is recommended for the session synchronization interface between the FGSP peers. For redundancy, multiple synchronization interfaces can be configured. The session synchronization interface or interfaces should always be the same on each FGSP peer. 

The configurations related to session tables should match. For example, the logical names used in firewall policies, IPsec interface names, VDOM names, firewall policy tables, and so on. 

# To configure session-sync interfaces:

```txt
config system standalone-cluster
set session-sync-dev <interface 1> [<interface 2>] ... [<interface n>]
set layer2-connection {available | unavailable}
set encryption {enable | disable}
end 
```

The layer2-connection setting is for forwarded traffic between FGSP peers. Set it to available if the peer interface user for traffic forwarding is directly connected and supports L2 forwarding. See UTM inspection on asymmetric traffic in FGSP on page 3710 for more information. 

# Session synchronization in FGCP over FGSP

To provide full redundancy, FGCP clusters can be used in FGSP peering. This is called FGCP over FGSP. In these complex environments, as well as in high performance, low latency data centers, using the FGCP session synchronization interface is recommended, as it offloads the session synchronization process to the kernel. If FGCP uses session synchronization interfaces, FGSP must also be configured to use the same session synchronization interfaces. 

# To offload the session synchronization process to the kernel and synchronize sessions using connected interfaces directly:

```txt
config system ha set session-sync-dev <interface 1> [<interface 2>] ... [<interface n>] end 
```

This is optimal when any of the following conditions apply: 

l The session rate is high. 

l Low network latency is required. 

l There is a complex environment with FGCP clusters synchronizing over FGSP using L3 only in the presence of asymmetric traffic. 

Configuring the FGCP session-sync-dev effectively offloads the session synchronization from the sessionsync daemon into the kernel and reduces the session synchronization latency. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/29e8be57d85ed50dcf292624893f71c60768d1ccaa2fe0d4bce382c8b9e60818.jpg)


When configuring both system.standalone-cluster.session-sync-dev and system.ha.session-sync-dev in FGCP over FGSP mode, the interfaces configured should be the same. 

The following topology uses multiple session synchronization interfaces with a full mesh backbone to prevent any single point of failure. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/9cb44c7927372d2c5379f0974183fadef3223a01bfe0c75fc0ed5b871bbb08fc.jpg)


The state diagram summarizes the session synchronization of a TCP session. It assumes that the session is connected over FGCP Cluster 1 and processed entirely by the primary unit, Cluster-1A. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/4f3a4a27256931795a2ac448187d4cf95b21aee1b2d3aa00adfdb44d5adf24ab.jpg)


1. The session starts with the Client SYN packet. 

2. As the session is established, Cluster-1A synchronizes the session with Cluster-1B over the heartbeat interface, and with Cluster-2A over the session synchronization interface. 

3. Cluster-2A then synchronizes the session with Cluster-2B over its heartbeat interface. 

4. The process then repeats as it transitions to different states. 

# Session synchronization if links fail

In the previous topology, if any single session synchronization link fails on the primary member of each cluster, session synchronization will continue on the second link from the pair of session of session synchronization interfaces. 

If the second link on the primary member of the same cluster then fails, L2 session synchronization over the session synchronization interface stops, and synchronization fails over to L3 between the peer IP links. 

If the Peer IP link then fails, the FGSP peers are effectively disconnected, and no session synchronization will occur. 

# Fully synchronized sessions before bringing up interface

When a FGSP peer is brought up, it may be desirable to synchronize the sessions from peers before starting to process and forward traffic on the interfaces. The following command allows the named interfaces to be brought down during boot-up before existing sessions from peers are synchronized. If the sessionsync process does not start within 60 seconds of boot-up, then a timeout occurs and the interfaces are brought up. 

```matlab
config system standalone-cluster
    config cluster-peer
        edit <sync-id>
            set down-intfs-before-sess-sync <name1>, <name2>, ...
        next
    end
end 
```

FGSP has protocols running between members to make sure that all existing sessions are synchronized at boot up. During the time when the interfaces are brought down, newly created sessions on remote FGSP members will also be synchronized in real-time. 

Note that in the situation where FGSP peering is down, FGSP is considered broken. When FGSP peering comes up again, sessions will be automatically synchronized again but the interfaces will not be brought down during synchronization. 

# UTM inspection on asymmetric traffic in FGSP

When traffic passes asymmetrically through FGSP peers, UTM inspection can be supported by always forwarding traffic back to the session owner for processing. The session owner is the FortiGate that receives the first packet of the session. 

In this example, traffic from the internal network first hits FGT_1, but the return traffic is routed to FGT_2. Consequently, traffic bounces from FGT_2 port1 to FGT_1 port1 using FGT_1’s MAC address. Traffic is then inspected by FGT_1. 

This example requires the following settings: 

l The internal and outgoing interfaces of both FortiGates in the FGSP pair are in the same subnet. 

l Both peers have layer 2 access with each other. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/c696d239c113365c903c0439b842b75edb318e188aebe5c9dc52fd76f1af1fda.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/00df3274f1531a1c7d5986a1aa8f37d2a734056ca8bdaa1f7b41445dd1d5c50b.jpg)


Due to the bouncing of traffic back to the session owner, performance degradation is expected. 

Starting in FortiOS 7.6.4, administrators can manually disable this behavior using the CLI: 

```txt
config system standalone-cluster set helper-traffic-bounce disable set utm-traffic-bounce disable end 
```

Note that disabling these options may stop the asymmetric-traffic UTM features from working. 

# To configure FGT_1:

1. Configure FGSP cluster attributes, including setting the peer IP to the IP address of FGT_2: 

```txt
config system standalone-cluster  
set standalone-group-id 1  
set group-member-id 0  
set layer2-connection available  
unset session-sync-dev  
config cluster-peer  
edit 1  
set peerip 10.2.2.2  
next  
end 
```

2. Configure the firewall policy: 

```tcl
config firewall policy  
edit 1  
set srcintf "port2"  
set dstintf "port1"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set utm-status enable 
```

```txt
set av-profile "default" set logtraffic all set nat enable next end 
```

# To configure FGT_2:

1. Configure FGSP cluster attributes, including setting the peer IP to the IP address of FGT_1: 

```tcl
config system standalone-cluster
set standalone-group-id 1
set group-member-id 1
set layer2-connection available
unset session-sync-dev
config cluster-peer
edit 1
set peerip 10.2.2.1
next
end 
```

2. Configure the firewall policy: 

```txt
config firewall policy  
edit 1  
set srcintf "port2"  
set dstintf "port1"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set av-profile "default"  
set logtraffic all  
set nat enable  
next  
end 
```

# Results

Capture packets on FGT_2 to see that traffic bounced from FGT_2 to FGT_1 over the traffic interface. 

```txt
FGT_2 # diagnose sniffer packet any 'host 10.1.100.15 and host 172.6.200.55' 4 interfaces=[any]  
filters=[host 10.1.100.15 and host 172.16.200.55]  
91.803816 port1 in 172.16.200.55.80 -> 10.1.100.15.40008: syn 2572073713 ack 261949279  
92.800480 port1 in 172.16.200.55.80 -> 10.1.100.15.40008: syn 2572073713 ack 261949279  
92.800486 port1 out 172.16.200.55.80 -> 10.1.100.15.40008: syn 2572073713 ack 261949279  
92.800816 port1 in 172.16.200.55.80 -> 10.1.100.15.40008: syn 2572073713 ack 261949279  
92.800818 port1 out 172.16.200.55.80 -> 10.1.100.15.40008: syn 2572073713 ack 261949279 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/b6b990acf96dba1aa2f0516bf92f2fa96c05ef539f29f2481c54fbb36c83748a.jpg)


When defining a logical interface such as a Link Aggregate interface, all FGSP peers must define the interface in the same configuration order. If the configuration order does not match, the phyindex used by the HA module may not match, causing asymmetric traffic destined for an interface to be dropped. 

To view the phyindex number for an interface, use the following command: 

# diagnose system ha standalone-peers 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/c5b3d12d90fc8e0fd67d0b07d025786f672342709f6963bb9812371cdd3a468b.jpg)


FortiGates running FGSP in transparent mode are also able to do UTM inspection on asymmetric TCP traffic. Other protocols such as UDP and ICMP are not supported. 

# UTM inspection on asymmetric traffic on L3

When traffic passes asymmetrically through FGSP peers, UTM inspection can be supported by always forwarding traffic back to the session owner for processing. The session owner is the FortiGate that receives the first packet of the session. 

For networks where L2 connectivity is not available, such as cloud environments, traffic bound for the session owner are forwarded through the peer interface using a UDP connection. 

In this example, traffic from the internal network first hits FGT_1, but the return traffic is routed to FGT_2. Consequently, return traffic is packed and sent from FGT_2 to FGT_1 using UDP encapsulation between two peer interfaces (port 3). Traffic is then inspected by FGT_1. 

Both of the FortiGates in this example are peering on interfaces in the same subnet, but the solution does not require the FortiGate peers to be on the same subnet or connected back-to-back. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/6995be7bfaee5c1952c4f51503b6d1707b9da7defe63de24277d7143dd7495ac.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/65ec12c77aa9e213086f08feb50ec01c06ff535b6444a7965e89ff4eb977bd61.jpg)


Due to the bouncing of traffic back to the session owner, performance degradation is expected. 

Starting in FortiOS 7.6.4, administrators can manually disable this behavior using the CLI: 

config system standalone-cluster set helper-traffic-bounce disable set utm-traffic-bounce disable end 

Note that disabling these options may stop the asymmetric-traffic UTM features from working. 

# To configure FGT_1:

1. Configure FGSP cluster attributes, including setting the peer IP to the IP address of FGT_2: 

```txt
config system standalone-cluster  
set standalone-group-id 1  
set group-member-id 0  
set layer2-connection unavailable  
unset session-sync-dev  
config cluster-peer  
edit 1  
set peerip 10.2.2.2  
next  
end 
```

2. Configure the firewall policy: 

```txt
config firewall policy  
edit 1  
set srcintf "port2"  
set dstintf "port1"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set av-profile "default"  
set logtraffic all  
set nat enable  
next  
end 
```

# To configure FGT_2:

1. Configure FGSP cluster attributes, including setting the peer IP to the IP address of FGT_1: 

```txt
config system standalone-cluster  
set standalone-group-id 1  
set group-member-id 1  
set layer2-connection unavailable  
unset session-sync-dev  
config cluster-peer  
edit 1  
set peerip 10.2.2.1  
next  
end 
```

2. Configure the firewall policy: 

```txt
config firewall policy  
edit 1  
set srcintf "port2"  
set dstintf "port1"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set av-profile "default"  
set logtraffic all  
set nat enable  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/a6e18a4bc8131a38082534b96ac4083cabcd595cae4a9da4288f10bf59a6592d.jpg)


FortiGates running FGSP in transparent mode are also able to do UTM inspection on asymmetric TCP traffic. Other protocols such as UDP and ICMP are not supported. 

# FGSP support for failover with asymmetric traffic and UTM

FortiGate can continue sessions on the active FGSP peers if the original FGSP peer, which initially received the session's first packet, becomes unavailable or unhealthy. It may go into this state due to: 

l Device shutdown or reboot 

l A monitored interface is down 

l A ping-server monitor goes down 

When the original peer for a session is unavailable or unhealthy and other peers receive the asymmetric traffic, this traffic does not bounce back to the original peer. Instead, it gets handled by the active FGSP peer. In the case of an unhealthy peer due to failed monitored interface or ping-server monitor, it will share its not-ready status over FGSP heartbeats so other peers will know not to bounce traffic back to it. 

In the case of an unavailable peer, once the original FGSP peer is back online, it will perform session sync. While it is syncing, it will share a not-ready status over FGSP so peers will not bounce traffic back to it. Once session sync is complete, it will share a ready status and accept sessions to fail back to it. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/e4271294e010d469728f972ce9f57d8edece9a8d7e089f7bdee37ab3a0f22861.jpg)


UTM inspection will not occur during failover since the traffic must be scanned by the original peer only. Furthermore, during failback of the session to the original FGSP peer, the session will only be scanned if the policy is using flow-based inspection. 

This ensures continuity and reliability of the network sessions, even if a device does not function as expected. 

There are two options available in the config system standalone-cluster command on the CLI: 

```txt
config system standalone-cluster set monitor-interface <interface name> 
```

```txt
set pingsvr-monitor-interface <interface name> end 
```

# Example

In the following configurations, two peers are configured in FGSP, and a monitored interface and ping server monitor are configured. 

```txt
config system link-monitor  
edit "1"  
set srcintf "wan1"  
set server "172.16.200.254"  
next  
end  
config system standalone-cluster  
set standalone-group-id 22  
set group-member-id 2  
config cluster-peer  
edit 1  
set peerip 10.2.2.2  
set hb-interval 20  
set hb-lost-threshold 60  
next  
end  
set monitor-interface "wan2"  
set pingsvr-monitor-interface "wan1"  
end 
```

Traffic originally passes through UTM inspection over peer_1. The return traffic is routed to peer_2, where it will bounce to peer_1, the original FGSP peer for inspection. 

If peer_1 becomes unavailable or unhealthy, traffic no longer bounces back to peer_1. Instead, it is failed over to peer_2 for processing. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/092d68e8ea0de2c1bd7e7a19ef3d9915ac0de9a0217ad783bd5e602afc273a99.jpg)


# Monitor routing prefix for FGSP session failover

FGSP now supports another method for determining a FGSP peer as unhealthy, by monitoring the health of a routing prefix from RIP, OSPF or BGP. Using this method, FortiGate can prevent network isolation and blackholing by recognizing a critical data path is down. For instance, when peer 1’s path to a certain 

network no longer exists in the routing table, it will share a not-ready status over FGSP heartbeats so other peers will know not to bounce traffic back to it. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/ad8e4ece92cd4dc2a4ccf3efc8f8e75dc46d8adbb7d9284ce1f3864b51c3f99c.jpg)


Multiple prefixes can be monitored. However, a bad health status on a prefix will trigger the entire peer as not-ready, not only the specific path. Furthermore, if traffic is failed over to the peer that is not the original owner of the session, then UTM inspection will not apply. 

Route monitoring to FGSP peers can be configured in the CLI: 

```txt
config system standalone-cluster  
config monitor-prefix  
edit <ID>  
set vdom <VDOM name>  
set vrf <VRF ID>  
set prefix <ip address and netmask>  
next  
end  
end 
```

# Example

In the following configurations, two peers are configured in FGSP. Two routing prefixes are monitored. In the diagram below, traffic travels asymmetrically, but is eventually bounced back to the peer (FGT_1) where the traffic was initiated. This allows the traffic to continue its UTM inspection through the peer. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/c9dcff84d14a9655233317cd2777b33e726b024584007f920b31ce2db3450b13.jpg)


In the scenario that one of the peers (FGT_1) no longer sees a route to a prefix, disrupting the flow of traffic, instead of causing network isolation and blackholing by bouncing the traffic back to the peer (FGT_1), traffic instead continues through the healthy peer (FGT_2). 

Note that in this case, traffic does not get scanned by UTM on the healthy peer (FGT_2). 

# To configure routing prefix monitoring to FGSP:

1. Configure two peers in FGSP: 

```txt
config system standalone-cluster set standalone-group-id 1 
```

```tcl
config cluster-peer  
edit 1  
set peerip 10.2.2.2  
next  
end  
config monitor-prefix  
edit 1  
set vdom "root"  
set prefix 192.168.2.0 255.255.255.0  
next  
edit 2  
set vdom "root"  
set prefix 20.1.1.0 255.255.255.0  
next  
end 
```

2. Verification: 

a. FGT_1 and FGT_2 both learn the network prefix of 20.1.1.0/24 over RIP from the upstream router. 

```txt
FGT_1 # get router info routing-table all  
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP  
O - OSPF, IA - OSPF inter area  
N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2  
E1 - OSPF external type 1, E2 - OSPF external type 2  
i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area  
V - BGP VPNv4  
* - candidate default  
Routing table for VRF=0  
S* 0.0.0.0/0 [10/0] via 172.16.200.254, wan1, [1/0]  
C 10.1.100.0/24 is directly connected, port1  
C 10.2.2.0/24 is directly connected, ha1  
R 20.1.1.0/24 [120/2] via 172.16.200.3, wan1, 00:01:46, [1/0]  
C 172.16.200.0/24 is directly connected, wan1  
C 192.168.2.0/24 is directly connected, mgmt 
```

b. As such, the health status on peer_1 for both prefixes display healthy $= 1$ : 

FGT_1 # diagnose test application sessionsync 1   
HA is not enabled   
sync context: sync-enabled $= 0$ , sync-tcp $= 1$ , sync-nat $= 0$ sync-other $= 1$ , sync-exp $= 1$ , standalone-sync $= 1$ , mtu $= 0$ ipsec-tun-sync $= 1$ , encrypt-enabled $= 0$ fgsp-peers-num $= 1$ , kernel-filters-num $= 1$ fgsp-peers: vdom $= 0$ , ip/port $= 10.2.2.2:708$ fgsp-route_health $= 1$ mon_prefix: vdom $\equiv$ root vrf $= 0$ , prefix $= 192.168.2.0(255.255.255.0)$ healthy $= 1$ mon_prefix: vdom $\equiv$ root vrf $= 0$ , prefix $= 20.1.1.0(255.255.255.0)$ healthy $= 1$ 

c. On peer_2, it sees the health status of peer_1 as ready: 

```python
FGT_2 # diagnose sys ha standalone-peers  
Group=1, ID=2  
Detected-peers=1  
Peer ready bitmap=0000000100000000  
Kernel standalone-peers: num=1.  
peer0: vfid=0, peerip:port = 10.2.2.1:708, standalone_id=0, ready=1  
    session-type: send=0, recv=0  
    packet-type: send=0, recv=0 
```

d. Traffic originally passes through UTM inspection over peer_1. The return traffic is routed to peer_2, where it will bounce to peer_1, the original FGSP peer for inspection. 

e. In the event that the network prefix 20.1.1.0/24 becomes unavailable from peer_1: 

```txt
FGT_1 # get router info routing-table all  
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP  
0 - OSPF, IA - OSPF inter area  
N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2  
E1 - OSPF external type 1, E2 - OSPF external type 2  
i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area  
V - BGP VPNv4  
* - candidate default  
Routing table for VRF=0  
S* 0.0.0.0/0 [10/0] via 172.16.200.254, wan1, [1/0]  
C 10.1.100.0/24 is directly connected, port1  
C 10.2.2.0/24 is directly connected, ha1  
C 172.16.200.0/24 is directly connected, wan1  
C 192.168.2.0/24 is directly connected, mgmt 
```

f. Its health status immediately changes to unhealthy (healthy ${ } = 0$ ). 

# diagnose test application sessionsync 1   
HA is not enabled   
sync context: sync-enabled $= 0$ , sync-tcp $= 1$ , sync-nat $= 0$ sync-other $= 1$ , sync-exp $= 1$ , standalone-sync $= 1$ , mtu $= 0$ ipsec-tun-sync $= 1$ , encrypt-enabled $= 0$ fgsp-peers-num $= 1$ , kernel-filters-num $= 1$ fgsp-peers: vdom $= 0$ ,ip/port $= 10.2.2.2:708$ fgsp-route_health $= 0$ mon_prefix: vdom $\equiv$ root vrf $= 0$ ,prefix $= 192.168.2.0(255.255.255.0)$ healthy $= 1$ mon_prefix: vdom $\equiv$ root vrf $= 0$ ,prefix $= 20.1.1.0(255.255.255.0)$ healthy $= 0$ 

g. peer_2 also detects the not-ready status over the heartbeat packets (ready $^ { \prime = 0 }$ ): 

```txt
FGT_2 (Interim)# diagnose sys ha standalone-peers  
Group=1, ID=2  
Detected-peers=1  
Peer ready bitmap=0000000000000000  
Kernel standalone-peers: num=1.  
peer0: vfid=0, peerip:port = 10.2.2.1:708, standalone_id=0, ready=0 
```

```txt
session-type: send=0, recv=0 packet-type: send=0, recv=0 
```

h. Upon peer_1 becoming unavailable or unhealthy, traffic no longer bounces back to peer_1. Instead, it is failed over to peer_2 for processing. 

# Encryption for L3 on asymmetric traffic in FGSP

In scenarios where asymmetric routing between FGSP members occurs, the return traffic can be encrypted and routed back to the session owner on Layer 3 (L3). 

# To encrypt L3 traffic in FGSP:

1. Run the following on both FortiGates: 

```txt
config system standalone-cluster set encryption enable set psksecret xxxxxxxxx end 
```

# Optimizing FGSP session synchronization and redundancy

In this example where standalone FortiGates are peered in FGSP, using session-sync-dev optimizes session synchronization as it eliminates UDP encapsulation and offloads session synchronization processing to the kernel. FGSP session synchronization can be supported to handle heavy loads. 

For more information about session synchronization, see Session synchronization interfaces in FGSP on page 3707. 

# Topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/926c4874ecef9fc5fe6602658d3f4fa3b0fc6b0bcbd5c8c309ee014c5efcc039.jpg)


In this topology, there are three FGSP peer groups for each FortiGate. Sessions are synchronized between each FortiGate and its peer groups. Redundancy is achieved by using two dedicated session sync device links for each peer setup. There are a total of six peer IPs for each session synchronization device link in each FGSP peer. When one link is fails, session synchronization is not affected. 

For optimization, sync-packet-balance is enabled to distribute synchronization packets processing to multiple CPUs. The session synchronization process is offloaded to the kernel, and sessions are synchronized over layer 2 over the connected interfaces (set session-sync-dev "port5" "port6"). Jumbo frame MTU 9216 is configured on each session synchronization device link to reduce the number of packets; however, setting MTU to 9216 is entirely optional. 

# To configure FGT_A:

# 1. Configure HA:

```txt
config system ha set sync-packet-balance enable set session-pickup enable set session-pickup-connectionless enable set session-pickup-expectation enable set session-pickup-nat enable   
end 
```

2. Configure the layer 2 session synchronization links: 

```txt
config system standalone-cluster set session-sync-dev "port5" "port6" end 
```

3. Configure the session TTL default timeout: 

```txt
config system session-ttl set default 300 end 
```

4. Configure the interfaces: 

```txt
config system interface  
edit port5  
set ip 10.1.1.1/24  
set mtu-override enable  
set mtu 9216  
next  
edit port6  
set ip 10.2.2.1/24  
set mtu-override enable  
set mtu 9216  
next  
end 
```

5. Configure FGSP session synchronization: 

```txt
config system standalone-cluster  
config cluster-peer  
edit 1  
set peerip 10.1.1.2  
next  
edit 2  
set peerip 10.2.2.2  
next  
edit 3  
set peerip 10.1.1.3  
next  
edit 4 
```

```txt
setpeerip10.2.2.3 next edit5 setpeerip10.1.1.4 next edit6 setpeerip10.2.2.4 next end end 
```

# To configure FGT_B:

1. Configure HA: 

```txt
config system ha  
set sync-packet-balance enable  
set session-pickup enable  
set session-pickup-connectionless enable  
set session-pickup-expectation enable  
set session-pickup-nat enable  
end 
```

2. Configure the layer 2 session synchronization links: 

```ruby
config system standalone-cluster
set session-sync-dev "port5" "port6"
end 
```

3. Configure the session TTL default timeout: 

```txt
config system session-ttl set default 300 end 
```

4. Configure the interfaces: 

```txt
config system interface  
edit port5  
set ip 10.1.1.2/24  
set mtu-override enable  
set mtu 9216  
next  
edit port6  
set ip 10.2.2.2/24  
set mtu-override enable  
set mtu 9216  
next  
end 
```

5. Configure FGSP session synchronization: 

```txt
config system standalone-cluster config cluster-peer edit 1 set peerip 10.1.1.1 next edit 2 set peerip 10.2.2.1 next edit 3 set peerip 10.1.1.3 next edit 4 set peerip 10.2.2.3 next edit 5 set peerip 10.1.1.4 next edit 6 set peerip 10.2.2.4 next end 
```

# To configure FGT_C:

1. Configure HA: 

```txt
config system ha  
set sync-packet-balance enable  
set session-pickup enable  
set session-pickup-connectionless enable  
set session-pickup-expectation enable  
set session-pickup-nat enable  
end 
```

2. Configure the layer 2 session synchronization links: 

```txt
config system standalone-cluster set session-sync-dev "port5" "port6" end 
```

3. Configure the session TTL default timeout: 

```txt
config system session-ttl set default 300 end 
```

4. Configure the interfaces: 

```txt
config system interface edit port5 set ip 10.1.1.3/24 
```

```txt
set mtu-override enable  
set mtu 9216  
next  
edit port6  
set ip 10.2.2.3/24  
set mtu-override enable  
set mtu 9216  
next  
end 
```

5. Configure FGSP session synchronization: 

```txt
config system standalone-cluster config cluster-peer edit 1 set peerip 10.1.1.1 next edit 2 set peerip 10.2.2.1 next edit 3 set peerip 10.1.1.2 next edit 4 set peerip 10.2.2.2 next edit 5 set peerip 10.1.1.4 next edit 6 set peerip 10.2.2.4 next end 
```

# To configure FGT_D:

1. Configure HA: 

```txt
config system ha  
set sync-packet-balance enable  
set session-pickup enable  
set session-pickup-connectionless enable  
set session-pickup-expectation enable  
set session-pickup-nat enable  
end 
```

2. Configure the layer 2 session synchronization links: 

```txt
config system standalone-cluster set session-sync-dev "port5" "port6" end 
```

3. Configure the session TTL default timeout: 

```txt
config system session-ttl set default 300 end 
```

4. Configure the interfaces: 

```txt
config system interface  
edit port5  
set ip 10.1.1.4/24  
set mtu-override enable  
set mtu 9216  
next  
edit port6  
set ip 10.2.2.4/24  
set mtu-override enable  
set mtu 9216  
next  
end 
```

5. Configure FGSP session synchronization: 

```txt
config system standalone-cluster  
config cluster-peer  
edit 1  
set peerip 10.1.1.1  
next  
edit 2  
set peerip 10.2.2.1  
next  
edit 3  
set peerip 10.1.1.2  
next  
edit 4  
set peerip 10.2.2.2  
next  
edit 5  
set peerip 10.1.1.3  
next  
edit 6  
set peerip 10.2.2.3  
next  
end  
end 
```

# Firmware upgrades in FGSP

FGSP supports cluster members using different firmware versions with some limitations. This allows for cluster members to be upgraded without needing to remove them from the cluster or network. You can find details on the requirements to support different firmware versions in the cluster in Different FortiGate models on page 3727. 

If your cluster’s current and target firmware are supported, you may upgrade each member one by one without any need to disconnect the member. 

Otherwise, the following steps are recommended to upgrade the firmware of FortiGates in an FGSP deployment. Follow these steps whether or not you have enabled standalone configuration synchronization. 

This example FGSP deployment has two FortiGates, FGT-1 and FGT-2. 

# To upgrade the firmware in an FGSP deployment:

1. Switch all traffic to FGT-1: 

a. Configure the load balancer or router that distributes traffic between the FortiGates to send all traffic to FGT-1. 

2. Disconnect FGT-2 from the network. 

Make sure to also disconnect the interfaces that allow heartbeat and synchronization communication with FGT-1. This is to prevent FGT-2 from communicating with FGT-1. 

3. Upgrade the firmware on FGT-2. 

4. Reconnect the traffic interfaces on FGT-2, but not the interfaces used for heartbeat and synchronization communication with FGT-1. 

5. Switch all traffic to the newly upgraded FGT-2: 

a. Configure the load balancer or router that distributes traffic between the FortiGates to send all traffic to FGT-2. 

6. Upgrade the firmware on FGT-1 (while heartbeat and synchronization communication with FGT-2 remains disconnected). 

7. Reconnect the FGT-2 interfaces that allow heartbeat and synchronization communication between FGT-1 and FGT-2. 

8. Restore the original traffic distribution between FGT-1 and FGT-2: 

a. Configure the load balancer or router to distribute traffic to both FortiGates in the FGSP deployment. 

# FGSP session synchronization between different FortiGate models or firmware versions

FGSP HA deployments are generally meant for interoperating between FortiGates with the same model and firmware version. However, situations may arise where individual members or FGCP clusters running over FGSP use different models or firmware versions. For example, to avoid downtime while upgrading the members, some FGSP members or clusters may be upgraded first and then re-join the FGSP peers after a successful upgrade. Or while performing maintenance, sessions may need to be offloaded to a temporary member or FGCP cluster of a different model. 

Being able to perform FGSP session synchronization between members of different models or firmware versions is helpful to transition the traffic smoothly and causes minimal disruptions. This topic outlines requirements to be aware of before assessing whether FGSP session synchronization may work between members with different models or firmware versions. 

# Different FortiGate models

The general guideline is to only use FortiGate models in a similar tier and family. Vastly different models have different performance and capabilities, which may not be compatible. The goal is for two models to have similar capabilities so that data structures used in session synchronization will match, and are capable of delivering similar performance. 

When considering FGSP session synchronization between two FortiGates, ensure that: 

l The FortiGates use the same 32-bit kernel or 64-bit kernel. 

l The FortiGates use the same type of CPU (such as ARM or x86). 

l For network interfaces: 

l The same type of physical interface should be used on each member. 

l The physical interfaces should be capable of the same speeds. 

l The device memory should be similar in size. If the FortiGates have vastly different memory sizes, their performance may be different if one device supports more sessions than the other. 

l The configurations related to session tables should match. For example, the logical names used in firewall policies, IPsec interface names, VDOM names, firewall policy tables, and so on. 

# Different firmware versions

When operating in FGSP, the firmware needs to have compatible data structures and session synchronization packet headers. The firmware is generally able to handle different data structures between old and new FortiOS sessions. Session synchronization packets are typically the same between versions. 

Note the following exceptions and guidelines when assessing FGSP session synchronization compatibility between different firmware versions: 

l FortiOS 7.0.2 added support for widening the HA virtual MAC address range. This change updated the session synchronization packet header structure. 

l FortiGates running 7.0.2 or later, and FortiGates running 7.0.1 or earlier will not accept session synchronization packets from each other. 

l If the traffic uses a new feature only available in a newer FortiOS version, it may not work when synchronized to an older FortiOS version. 

l For example, PFCP (Packet Forwarding Control Protocol) support was added in 7.0.1, and a PFCP profile name was added to the sessions. When the sessions are synchronized to an older firmware version, the PFCP profile name will be lost and the sessions will not be able to handle the traffic as they would in 7.0.1. 

l FortiOS 7.2.1 added group-id into the protocol header. This means that FortiGates running 7.2.1 and later cannot perform session synchronization with FortiGates running earlier versions. 

# Session synchronization interfaces

Session synchronization between FGSP members uses an L3 connection over the peer IP by default. 

Session synchronization between FGSP members uses an L2 connection when a session synchronization interface (session-sync-dev) is used. The synchronization process is also offloaded to the kernel. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/4896e5e277af9a3274965ed20f3b6c6bc7ec10d6dbbb3d01be330813ec58dbda.jpg)


FGSP is also compatible with FortiGate VRRP. 

# Applying the session synchronization filter only between FGSP peers in an FGCP over FGSP topology

When the session synchronization filter is applied on FGSP, the filter will only affect sessions synchronized between the FGSP peers. When virtual clustering is used, sessions synchronized between each virtual cluster can also be synchronized to FGSP peers. All peers' syncvd must be in the same HA virtual cluster. 

# Example

In this example, there is a simplified configuration where there is no router or load balancer performing balancing between the FGSP peers, but it demonstrates the following: 

l When sessions pass through FGCP A-P Cluster 1, all sessions are synchronized between the FGT_A and FGT_B regardless of the session synchronization filter. 

l Session synchronization between the FGSP peers (FGCP A-P Cluster 1 and 2) only occurs for the service specified in the filter, which is HTTP/80. 

l The preceding behavior is applicable when virtual clustering is configured. This example focuses on vdom2, which belongs to vcluster2. FGT_A is the primary for vcluster2. 

Each FGSP A-P cluster is connected on ha as the FGCP cluster heartbeat device. The FGSP peers are connected on mgmt over 10.1.1.1-2/24. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/e44a55ce294817fca4bd970237418d4b71731b3e8b7e084f334d861bbf82a06c.jpg)



Virtual clustering between FGT_A and FGT_B:


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/1280c45d388684168d67c337bf24e87c3306f140388017b840f1152ae2f56d10.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/25f20caf9c4a9163de6274574d7b217b3a4e42bf39ac1f3d491c7ce866e2deee.jpg)


<table><tr><td>Interface</td><td>FGT_A</td><td>FGT_B</td><td>FGT_C</td><td>FGT_D</td></tr><tr><td>wan1</td><td>172.16.200.1/24</td><td>172.16.200.1/24</td><td>172.16.200.3/24</td><td>172.16.200.3/24</td></tr><tr><td>port1</td><td>10.1.100.1/24</td><td>10.1.100.1/24</td><td>10.1.100.2/24</td><td>10.1.100.2/24</td></tr><tr><td>mgmt</td><td>10.1.1.1/24</td><td>10.1.1.1/24</td><td>10.1.1.2/24</td><td>10.1.1.2/24</td></tr><tr><td>ha</td><td colspan="2">FGCP cluster heartbeat device</td><td colspan="2">FGCP cluster heartbeat device</td></tr></table>

# To configure the HA clusters:

1. Configure FGCP A-P Cluster 1 (use the same configuration for FGT_A and FGT_B): 

```tcl
config system ha  
set group-id 146  
set group-name "FGT_HA1"  
set mode a-p  
set password *****  
set hbdev "wan2" 100 "ha" 50  
set session-pickup enable  
set session-pickup-nat enable  
set vcluster-status enable  
config vcluster  
edit 1  
    set override enable  
    set priority 25  
    set monitor "wan1" "port1"  
    set vdom "root"  
next  
edit 2  
    set override disable  
    set priority 150  
    set monitor "wan1"  
    set vdom "vdom2" "vdom1"  
next  
end 
```

2. Configure FGCP A-P Cluster 2 (use the same configuration for FGT_C and FGT_D): 

```tcl
config system ha  
set group-id 200  
set group-name "FGT_HA2"  
set mode a-p  
set password *****  
set hbdev "wan2" 100 "ha" 50  
set session-pickup enable  
set session-pickup-nat enable  
set vcluster-status enable  
config vcluster  
edit 1  
    set override enable  
    set priority 120  
    set monitor "wan1" "port1"  
    set vdom "root"  
next  
edit 2  
    set override disable  
    set priority 150  
    set monitor "wan1"  
    set vdom "vdom2" "vdom1"  
next  
end 
```

# To configure the FGSP peers:

1. Configure FGT_A: 

```txt
config system standalone-cluster  
set standalone-group-id 1  
set group-member-id 1  
config cluster-peer  
edit 1  
set peervd "vdom2"  
set peerip 10.1.1.2  
set syncvd "vdom2"  
config session-sync-filter  
config custom-service  
edit 1  
set dst-port-range 80-80  
next  
end  
end  
next  
end 
```

The configuration is automatically synchronized to FGT_B. 

2. Configure FGT_C: 

```tcl
config system standalone-cluster  
set standalone-group-id 1  
set group-member-id 2  
config cluster-peer  
edit 1  
set peervd "vdom2"  
set peerip 10.1.1.1  
set syncvd "vdom2"  
config session-sync-filter  
config custom-service  
edit 1  
set dst-port-range 80-80  
next  
end  
end  
next 
```

The configuration is automatically synchronized to FGT_D. 

# To verify the configuration:

1. Verify the FGSP peer information on Cluster 1: 

```python
FGT_A (global) # diagnose sys ha fgsp-zone  
Local standalone-member-id: 1  
FGSP peer_num = 1  
    peer[1]: standalone-member-id=2, IP=10.1.1.2, vd=vdom2, prio=1 
```

2. Verify the FGSP peer information on Cluster 2: 

```python
FGT_C (global) # diagnose sys ha fgsp-zone  
Local standalone-member-id: 1  
FGSP peer_num = 1  
    peer[1]: standalone-member-id=1, IP=10.1.1.1, vd=vdom2, prio=1 
```

3. Initiate two sessions, HTTP and SSH. 

4. Verify that the HTTP session is synchronized from Cluster 1 to Cluster 2. 

a. Verify the session list of vdom2 on FGT_A: 

```txt
FGT_A (vdom2) # diagnose sys session list  
session info: proto=6 proto_state=01 duration=693 expire=3593 timeout=3600 flags=00000000  
socktype=0 socketport=0 avidx=0 use=4  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=1:0 policy_dir=0 tunnel=/vlan_cos=0/255  
state=log may_dirty npu synced f00  
statistc(bytes/packets/allow_err): org=87531/1678/1 reply=7413876/6043/1 tuples=2  
tx speed(Bps/kbps): 134/1 rx speed(Bps/kbps): 11357/90 
```

```ini
origin->sink: org pre->post, reply pre->post dev=11->7/7->11 gwy=172.16.200.55/10.1.100.22
hook=post dir=org act=snat 10.1.100.22:44260->172.16.200.55:80(172.16.200.1:44260)
hook=pre dir-reply act=dnat 172.16.200.55:80->172.16.200.1:44260(10.1.100.22:44260)
pos/(before,after) 0/(0,0), 0/(0,0)
misc=0 policy_id=7 pol_uuid_idx=579 auth_info=0 chk_client_info=0 vd=2
serial=000a79df tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x4000c00 ofld-0 ofld-R
npu info: flag=0x81/0x81, offload=8/8, ips_offload=0/0, epid=66/70, ipid=70/66,
vlan=0x0000/0x0000
vlifid=70/66, vtag_in=0x0000/0x0000 in_npu=1/1, out_npu=1/1, fwd_en=0/0, qid=1/0
session info: proto=6 proto_state=01 duration=326 expire=3589 timeout=3600 flags=0000000
socketype=0 socketport=0 avidx=0 use=4
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=1:0 policy_dir=0 tunnel=/vlan_cos=0/255
state=log may_dirty npu synced f00
statistic(bytes/packets/allerr): org=4721/41/1 reply=5681/36/1 tuples=2
tx speed(Bps/kbps): 14/0 rx speed(Bps/kbps): 17/0
origin->sink: org pre->post, reply pre->post dev=11->7/7->11 gwy=172.16.200.55/10.1.100.22
hook=post dir=org act=snat 10.1.100.22:50234->172.16.200.55:22(172.16.200.1:50234)
hook=pre dir-reply act=dnat 172.16.200.55:22->172.16.200.1:50234(10.1.100.22:50234)
pos/(before,after) 0/(0,0), 0/(0,0)
misc=0 policy_id=7 pol_uuid_idx=579 auth_info=0 chk_client_info=0 vd=2
serial=000a7d90 tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=0000000 ngfwid=n/a
npu_state=0x4000c00 ofld-0 ofld-R
npu info: flag=0x81/0x81, offload=8/8, ips_offload=0/0, epid=66/70, ipid=70/66,
vlan=0x0000/0x0000
vl防火=70/66, vtag_in=0x0000/0x0000 in_npu=1/1, out_npu=1/1, fwd_en=0/0, qid=6/6
total session 2
```

b. Verify the session list of vdom2 on FGT_B: 

```txt
FGT_B (vdom2) # diagnose sys session list  
session info: proto=6 proto_state=01 duration=736 expire=3100 timeout=3600 flags=00000000  
socktype=0 sockport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=1:0 policy_dir=0 tunnel=/vlan_cost=0/255  
state=log dirty may_dirty npu f00 synSES  
statistic(bytes/packets/allow_err): org=0/0/0 reply=0/0/0 tuples=2  
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0  
orgin->sink: org pre->post, reply pre->post dev=11->7/7->11 gwy=0.0.0.0/0.0.0.0  
hook=post dir=org act=snat 10.1.100.22:44260->172.16.200.55:80(172.16.200.1:44260)  
hook=pre dir-reply act=dnat 172.16.200.55:80->172.16.200.1:44260(10.1.100.22:44260)  
pos/(before,after) 0/(0,0), 0/(0,0)  
misc=0 policy_id=7 pol_uuididx=0 auth_info=0 chk_client_info=0 vd=2  
serial=000a79df tos=ff/ff app_list=0 app=0 url_cat=0 
```

```ini
rpdb_link_id=00000000 ngfwid=n/a  
npu_state=0x4000000  
npu info: flag=0x00/0x00, offload=0/0, ips_offload=0/0, epid=0/0, ipid=0/0,  
vlan=0x000/0x0000  
vlifid=0/0, vtag_in=0x000/0x000 in_npu=0/0, out_npu=0/0, fwd_en=0/0, qid=0/0  
no_ofld_reason:  
session info: proto=6 proto_state=01 duration=369 expire=3230 timeout=3600 flags=00000000  
socktype=0 sockport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=1:0 policy_dir=0 tunnel=/ vlan_cos=0/255  
state=log dirty may_dirty npu f00 syn_ses  
statistic(bytes/packets/allow_err): org=0/0/0 reply=0/0/0 tuples=2  
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0  
origin->sink: org pre->post, reply pre->post dev=11->7/7->11 gwy=0.0.0.0/0.0.0.0  
hook=post dir=org act=snat 10.1.100.22:50234->172.16.200.55:22(172.16.200.1:50234)  
hook=pre dir-reply act=dnat 172.16.200.55:22->172.16.200.1:50234(10.1.100.22:50234)  
pos/(before,after) 0/(0,0), 0/(0,0)  
misc=0 policy_id=7 pol_uuididx=0 auth_info=0 chk_client_info=0 vd=2  
serial=00a7d90 tos=ff/ff app_list=0 app=0 url_cat=0  
rpdb_link_id=0000000 ngfwid=n/a  
npu_state=0x400000  
npu info: flag=0x00/0x00, offload=0/0, ips_offload=0/0, epid=0/0, ipid=0/0,  
vlan=0x000/0x000  
vlifid=0/0, vtag_in=0x000/0x000 in_npu=0/0, out_npu=0/0, fwd_en=0/0, qid=0/0  
no_ofld_reason:  
total session 2 
```


c. Verify the session list of vdom2 on FGT_C:


```ini
FGT_C (vdom2) # diagnose sys session filter dst 172.16.200.55  
FGT_C (vdom2) # diagnose sys session filter src 10.1.100.22  
FGT_C (vdom2) # diagnose sys session list  
session info: proto=6 proto_state=01 duration=837 expire=2762 timeout=3600 flags=00000000  
socktype=0 sockport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=1:0 policy_dir=0 tunnel=/vlan_cost=0/255  
state=log dirty may_dirty npu f00 syn_ses  
statistic(bytes/packets/allow_err): org=0/0/0 reply=0/0/0 tuples=2  
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0  
origin->sink: org pre->post, reply pre->post dev=11->7/7->11 gwy=0.0.0.0/0.0.0.0  
hook=post dir=org act=snat 10.1.100.22:44260->172.16.200.55:80(172.16.200.1:44260)  
hook=pre dir=reply act=dnat 172.16.200.55:80->172.16.200.1:44260(10.1.100.22:44260)  
pos/(before,after) 0/(0,0), 0/(0,0)  
misc=0 policy_id=7 pol_uuididx=0 auth_info=0 chk_client_info=0 vd=2  
serial=000a79df tos=ff/ff app_list=0 app=0 url_cat=0  
rpdb_link_id=0000000 ngfwid=n/a  
npu_state=0x400000 
```

npu info: flag $= 0\times 00 / 0\times 00$ , offload $= 0 / 0$ , ips_offload $= 0 / 0$ , epid $= 0 / 0$ , ipid $= 0 / 0$ .   
vlan $= 0\times 0000 / 0\times 0000$ vlifid $= 0 / 0$ , vtag_in $= 0\times 0000 / 0\times 0000$ in_npu $= 0 / 0$ , out_npu $= 0 / 0$ , fwd_en $= 0 / 0$ , qid $= 0 / 0$ no_ofld_reason:   
total session 1 

d. Verify the session list of vdom2 on FGT_D: 

```txt
FGT-D (vdom2) # diagnose sys session filter dst 172.16.200.55  
FGT-D (vdom2) # diagnose sys session filter src 10.1.100.22  
FGT-D (vdom2) # diagnose sys session list  
session info: proto=6 proto_state=01 duration=902 expire=2697 timeout=3600 flags=00000000  
socktype=0 sockport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=1:0 policy_dir=0 tunnel=/ vlan_cos=0/255  
state=log dirty may_dirty npu f00 syn_ses  
statistic(bytes/packets/allow_err): org=0/0/0 reply=0/0/0 tuples=2  
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0  
orgin->sink: org pre->post, reply pre->post dev=11->7/7->11 gwy=0.0.0.0/0.0.0.0  
hook=post dir=org act=snat 10.1.100.22:44260->172.16.200.55:80(172.16.200.1:44260)  
hook=pre dir=reply act=dnat 172.16.200.55:80->172.16.200.1:44260(10.1.100.22:44260)  
pos/(before,after) 0/(0,0), 0/(0,0)  
misc=0 policy_id=7 pol_uuididx=0 auth_info=0 chk_client_info=0 vd=2  
serial=000a79df tos=ff/ff app_list=0 app=0 url_cat=0  
rpdb_link_id=0000000 ngfwid=n/a  
npu_state=0x400000  
npu info: flag=0x00/0x00, offload=0/0, ips_offload=0/0, epid=0/0, ipid=0/0,  
vlan=0x0000/0x0000  
vlifid=0/0, vtag_in=0x0000/0x000 in_npu=0/0, out_npu=0/0, fwd_en=0/0, qid=0/0  
no_ofld_reason:  
total session 1 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/7ca5bdbc55403ec0ec7629c6ca5a2f652a1f4ce8d4545ba13ec337edb1887b10.jpg)


Session synchronization filters are designed to be configured symmetrically on all of the FGSP peers. In cases where the filters are configured asymmetrically, note the following differences: 

l In an FGCP over FGSP topology, session filtering will be applied on the FGSP peer that has the filtering configured and is receiving the session synchronization. 

l In an FGSP topology between standalone peers, the filtering will be applied on the FGSP peer that has the filtering configured and is sending out the session synchronization. 

# FGSP static site-to-site IPsec VPN setup

When configuring static site-to-site IPsec VPN between FGSP FortiGates and a remote gateway, the FGSP peers must have the passive-mode setting enabled in the vpn ipsec phase1-interface configuration to function as an IPsec responder. This is a required configuration in this setup. If the FGSP peers act as 

initiators for tunnel setup when passive-mode is disabled and both FGSP peers initiate the tunnel with the same gateway IP, the remote IPsec gateway will be unable to process this, and the tunnel negotiation will fail. Likewise, when a failover occurs in FGSP and a new peer begins to initiate tunnel traffic, the remote IPsec gateway will be unable to handle the traffic initiated from the new peer. 

Enabling passive-mode ensures the FGSP peers only respond to tunnel initiations from the remote IPsec gateway and do not initiate tunnel negotiations. This way, the preceding situations will not occur. 

For dynamic tunnel configuration examples on FGSP peers, see the following topics: 

l FGSP per-tunnel failover for IPsec on page 3736 

l FGCP over FGSP per-tunnel failover for IPsec on page 3742 

l Allow IPsec DPD in FGSP members to support failovers on page 3752 

# Example

In this example, the FGSP peer has a loopback interface (Lo1) configured with the same IP address (192.168.202.31/32). All other interface IP addresses are different between the peers. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/cbe37957d5b77ed3f321167e0e1f0e3d0b22332a69281e91c90f51e19dc5e159.jpg)


# To configure IPsec on the FGSP peer FortiGates:

1. Configure the phase 1 settings: 

```txt
config vpn ipsec phase1-interface edit "IPsec" set type static set interface "port1" set IKE-version 2 set local-gw 192.168.202.31 set net-device disable set proposal aes256-sha256 set dhgrp 14 set passive-mode enable set remote-gw 10.10.100.100 next end 
```

2. Configure the phase 2 settings: 

```txt
config vpn ipsec phase2-interface edit "IPSec" 
```

```txt
set phase1name "IPsec" set proposal aes256-sha256 set dhgrp 14 next end 
```

# To configure IPsec on the remote FortiGate:

1. Configure the phase 1 settings: 

```txt
config vpn ipsec phase1-interface edit "IPsec" set type static set interface "port1" set ike-version 2 set net-device disable set proposal aes256-sha256 set dhgrp 14 set remote-gw 192.168.202.31 next end 
```

2. Configure the phase 2 settings: 

```txt
config vpn ipsec phase2-interface edit "IPSec" set phase1name "IPsec" set proposal aes256-sha256 set dhgrp 14 next end 
```

# FGSP per-tunnel failover for IPsec

During FGSP per-tunnel failover for IPsec, the same IPsec dialup server configured on each FGSP member may establish tunnels with dialup clients as the primary gateway. The IPsec SAs are synchronized to all other FGSP peers that have FGSP synchronization for IPsec enabled. Other FGSP members may establish a tunnel with other clients on the same dialup server and synchronize their SAs to other peers. 

Upon the failure of the FGSP member that is the primary gateway for a tunnel, the upstream router will fail over the tunnel traffic to another FGSP member. The other FGSP member will move from standby to the primary gateway for that tunnel and continue to forward traffic. 

```txt
config vpn ipsec phase1-interface edit <name> set fgsp-sync {enable | disable} next end 
```

# Example

In this example, the FGSP peers are connected on port4 over 172.31.1.1-4/24. Each peer has a loopback interface, lb1, with the same IP address. This loopback interface is used as the local gateway on each of the phase 1 connections to avoid each FGSP member having different IPs on port2. The DC Router uses ECMP to distribute traffic to each FGSP peer. It is assumed that the networking addresses are already configured properly. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/53b1b94de1c06dbfab3b854aaf4d0a0284ba7e4f5a796450b3e4fe0d81e86bdd.jpg)


<table><tr><td>Interface/setting</td><td>DC1_VM1</td><td>DC1_VM2</td><td>DC1_VM3</td><td>DC1_VM4</td></tr><tr><td rowspan="2">port2</td><td>192.168.125.254/2</td><td>192.168.126.254/2</td><td>192.168.127.254/2</td><td>192.168.128.254/2</td></tr><tr><td>4</td><td>4</td><td>4</td><td>4</td></tr><tr><td>port3</td><td>172.31.125.254/24</td><td>172.31.126.254/24</td><td>172.31.127.254/24</td><td>172.31.128.254/24</td></tr><tr><td>port4</td><td>172.31.1.1/24</td><td>172.31.1.2/24</td><td>172.31.1.3/24</td><td>172.31.1.4/24</td></tr><tr><td>lb1</td><td>192.168.202.31/32</td><td>192.168.202.31/32</td><td>192.168.202.31/32</td><td>192.168.202.31/32</td></tr><tr><td>fgsp-sync</td><td>Enabled</td><td>Enabled</td><td>Enabled</td><td>Disabled</td></tr></table>

Out of the four FGSP peers, DC1_VM1, DC1_VM2, and DC1_VM3 have fgsp-sync enabled in their IPsec phase 1 configurations. This allows the three FGSP members to synchronize IPsec SAs as clients establish dialup tunnels to them individually. DC1_VM4, which does not have fgsp-sync configured, will not participate in synchronizing IPsec SAs or establishing tunnels. The DC Router uses ECMP to route traffic to the destination 192.168.202.31 through each of the participating FGSP peers. 

In a larger scale there may be many more IPsec dialup clients connecting, with each eligible FGSP peer being the primary gateway for a set of dialup tunnels, and is in standby for the rest of the tunnels. If an FGSP peer fails, traffic will fail over to other peers, and these peers will become primary gateways for the respective dialup tunnels. 

# To configure the FGSP peers (DC1_VM1):

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/c4611c0a3593e4fc0a41a79369404a11850f5929c1f7047a490a9182cc25b9f4.jpg)


The following steps are to configure DC1_VM1. The other peers have similar configurations based on the preceding table. In the config vpn ipsec phase1- interface settings, all peers should have the same local gateway external interface (192.168.202.31). 

1. Configure the FGSP settings: 

```txt
config system standalone-cluster  
set standalone-group-id 1  
set group-member-id 1  
config cluster-peer  
edit 1  
    set peerip 172.31.1.2  
    next  
    edit 2  
    set peerip 172.31.1.3  
    next  
    edit 3  
    set peerip 172.31.1.4  
    next  
end 
```

2. Configure the VPN tunnel phase 1 settings: 

```txt
config vpn ipsec phase1-interface edit "vpn1" set type dynamic set interface "port2" set ike-version 2 set local-gw 192.168.202.31 set keylife 90000 set peertype one set net-device disable set proposal aes128-sha1 set dpd on-idle set dhgrp 2 set fgsp-sync enable set nattraversal disable set peerid "Nokia_Peer" set psksecret xxxxxx set dpd-retryinterval 60 next end 
```

3. Configure the VPN tunnel phase 2 settings: 

```txt
config vpn ipsec phase2-interface edit "vpn1" set phase1name "vpn1" set proposal aes128-sha1 set keylifeconds 10800 next end 
```

# To verify the configuration:

1. Once the FGSP members establish peering with each other, verify the standalone peers on DC1_VM1: 

```ini
DC1_VM1 # diagnose sys ha standalone-peers  
Group=1, ID=1  
Detected-peers=3  
Kernel standalone-peers: num=3.  
peer0: vfid=0, peerip:port = 172.31.1.2:708, standalone_id=2  
session-type: send=0, recv=0  
packet-type: send=0, recv=0  
peer1: vfid=0, peerip:port = 172.31.1.3:708, standalone_id=3  
session-type: send=0, recv=0  
packet-type: send=0, recv=0  
peer2: vfid=0, peerip:port = 172.31.1.4:708, standalone_id=4  
session-type: send=0, recv=0  
packet-type: send=0, recv=0  
Kernel standalone dev_base:  
standalone_id=0:  
standalone_id=1:  
    phyindex=0: mac=00:0c:29:22:00:6b, linkfail=1  
    phyindex=1: mac=00:0c:29:22:00:75, linkfail=1  
    phyindex=2: mac=00:0c:29:22:00:7f, linkfail=1  
    phyindex=3: mac=00:0c:29:22:00:89, linkfail=1  
    phyindex=4: mac=00:0c:29:22:00:93, linkfail=1  
    phyindex=5: mac=00:0c:29:22:00:9d, linkfail=1  
    phyindex=6: mac=00:0c:29:22:00:a7, linkfail=1  
    phyindex=7: mac=00:0c:29:22:00:b1, linkfail=1  
    phyindex=8: mac=00:0c:29:22:00:bb, linkfail=1  
    phyindex=9: mac=00:0c:29:22:00:c5, linkfail=1  
standalone_id=2:  
    phyindex=0: mac=00:0c:29:06:4e:d6, linkfail=1  
    phyindex=1: mac=00:0c:29:06:4e:e0, linkfail=1  
    phyindex=2: mac=00:0c:29:06:4e:e1a, linkfail=1  
    phyindex=3: mac=00:0c:29:06:4e:f4, linkfail=1  
    phyindex=4: mac=00:0c:29:06:4e:fe, linkfail=1  
    phyindex=5: mac=00:0c:29:06:4e:08, linkfail=1  
    phyindex=6: mac=00:0c:29:06:4e:12, linkfail=1  
    phyindex=7: mac=00:0c:29:06:4e:1c, linkfail=1  
    phyindex=8: mac=00:0c:29:06:4e:26, linkfail=1  
    phyindex=9: mac=00:0c:29:06:4e:30, linkfail=1  
standalone_id=3:  
    phyindex=0: mac=00:0c:29:70:b9:6c, linkfail=1  
    phyindex=1: mac=00:0c:29:70:b9:76, linkfail=1  
    phyindex=2: mac=00:0c:29:70:b9:80, linkfail=1  
    phyindex=3: mac=00:0c:29:70:b9:a8, linkfail=1  
    phyindex=4: mac=00:0c:29:70:b9:.94, linkfail=1  
    phyindex=5: mac=00:0c:29:70:b9:.9e, linkfail=1  
    phyindex=6: mac=00:0c:29:70:b9:a8, linkfail=1  
    phyindex=7: mac=00:0c:29:70:b9:b2, linkfail=1  
    phyindex=8: mac=00:0c:29:70:b9:bcc, linkfail=1  
    phyindex=9: mac=00:0c:29:70:b9:c6, linkfail 
```

```python
standalone_id=4: phyindex=0: mac=00:0c:29:5c:d3:23, linkfail=1 phyindex=1: mac=00:0c:29:5c:d3:2d, linkfail=1 phyindex=2: mac=00:0c:29:5c:d3:37, linkfail=1 phyindex=3: mac=00:0c:29:5c:d3:41, linkfail=1 phyindex=4: mac=00:0c:29:5c:d3:4b, linkfail=1 phyindex=5: mac=00:0c:29:5c:d3:55, linkfail=1 phyindex=6: mac=00:0c:29:5c:d3:5f, linkfail=1 phyindex=7: mac=00:0c:29:5c:d3:69, linkfail=1 phyindex=8: mac=00:0c:29:5c:d3:73, linkfail=1 phyindex=9: mac=00:0c:29:5c:d3:7d, linkfail=1   
standalone_id=5:   
...   
standalone_id=15: 
```

2. Initiate a dialup tunnel connection from the IPsec Client 2 FortiGate (192.168.1.2). 

3. Verify the tunnel list for vpn1_1 on each peer. The output shows the bi-directional SAs for that particular tunnel are synchronized to all participating FGSP peers. 

a. DC1_VM1: 

```txt
DC1_VM1 # diagnose vpn tunnel list name vpn1_1  
list ipsec tunnel by names in vd 0  
name=vpn1_1 ver=2 serial=a4 192.168.202.31:0->192.168.1.2:0 tun_id=192.168.1.2 tun_id=::10.0.0.15 dst_mtu=1500 dpd-link=on weight=1  
bound_if=6 lgwy-static/1 tun=intf/0 mode=dial_inst/3 encaps=none/8840 options[2288]=npu rgwy-chg frag-rfc run_state=0 role=sync-primary acceptTraffic=1 overlay_id=0  
parent=vpn1 index=1  
proxyid_num=1 child_num=0 refcnt=6 ilast=6 olast=6 ad=/0  
stat: rxp=0 txp=0 rxb=0 txb=0  
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=20  
natt: mode=none draft=0 interval=0 remote_port=0  
fec: egress=0 ingress=0  
proxyid=vpn1 proto=0 sa=1 ref=2 serial=3 add-route  
src: 0:0.0.0.0-255.255.255.255:0  
dst: 0:10.10.1.0-10.10.1.255:0  
SA: ref=3 options=682 type=00 soft=0 mtu=1438 expire=10480/0B replaywin=2048 seqno=1 esn=0 replaywin_lastseq=0000000 qat=0 rekey=0 hash_search_len=1  
life: type=01 bytes=0/0 timeout=10788/10800  
dec: spi=a575b631 esp=aes key=16 5de449f75c7d70258f4972506dd164e2 ah=sha1 key=20 7e65d641be6bc52655619ff542c67c61713de523 enc: spi=10aa45b0 esp=aes key=16 65ad3b4849386deb4f3028079a657257 ah=sha1 key=20 b5f1e1c6786f69482b5d271347a69a0cb83ed58 dec: pkts/bytes=0/0, enc: pkts/bytes=0/0  
npu_flag=00 npu_rgwy=192.168.1.2 npu_lgwy=192.168.202.31 npu_solid=b2 dec_npuid=0 enc_npuid=0 
```

b. DC1_VM2: 

```ini
DC1_VM2 # diagnose vpn tunnel list name vpn1_1  
list ipsec tunnel by names in vd 0  
name=vpn1_1 ver=2 serial=a3 192.168.202.31:0->192.168.1.2:0 tun_id=192.168.1.2 tun_id6=:10.0.0.15 dst_mtu=0 dpd-link=on weight=1  
bound_if=6 lgwy-static/1 tun=intf/0 mode=dial_inst/3 encaps=none/8712 options[2208]=npufrag-rfc run_state=0 role=standby acceptTraffic=1 overlay_id=0  
parent=vpn1 index=1  
proxyid_num=1 child_num=0 refcnt=6 ilast=43063501 olast=43063501 ad=/0  
stat: rxp=0 txp=0 rxb=0 txb=0  
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=0  
natt: mode=none draft=0 interval=0 remote_port=0  
fec: egress=0 ingress=0  
proxyid=vpn1 proto=0 sa=1 ref=2 serial=3 add-route  
src: 0:0.0.0.0-255.255.255.255:0  
dst: 0:10.10.1.0-10.10.1.255:0  
SA: ref=3 options=682 type=00 soft=0 mtu=1280 expire=10466/0B replaywin=2048seqno=1000001 esn=0 replaywin_lastseq=0000000 qat=0 rekey=0 hash_search_len=1  
life: type=01 bytes=0/0 timeout=10788/10800  
dec: spi=a575b631 esp=aes key=16 5de449f75c7d70258f4972506dd164e2ah=sha1 key=20 7e65d641be6bc52655619ff542c67c61713de523  
enc: spi=10aa45b0 esp=aes key=16 65ad3b4849386deb4f3028079a657257ah=sha1 key=20 b5f1e1c6786f69482b5d271347a69a0cb83ed58  
dec: pkts/bytes=0/0, enc: pkts/bytes=0/0  
npu_flag=00 npu_rgwy=192.168.1.2 npu_lgwy=192.168.202.31 npu_solid=ab dec_npuid=0 enc_npuid=0 
```


c. DC1_VM3:


```ini
DC1_VM3 # diagnose vpn tunnel list name vpn1_1  
list ipsec tunnel by names in vd 0  
name=vpn1_1 ver=2 serial=ac 192.168.202.31:0->192.168.1.2:0 tun_id=192.168.1.2 tun_id6=:10.0.0.15 dst_mtu=0 dpd-link=on weight=1  
bound_if=6 lgwy=static/1 tun=intf/0 mode=dial_inst/3 encaps=none/8712 options[2208]=npufrag-rfc run_state=0 role=standby acceptTraffic=1 overlay_id=0  
parent=vpn1 index=1  
proxyid_num=1 child_num=0 refcnt=6 ilast=43063499 olast=43063499 ad=/0  
stat: rxp=0 txp=0 rxb=0 txb=0  
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=0  
natt: mode=none draft=0 interval=0 remote_port=0  
fec: egress=0 ingress=0  
proxyid=vpn1 proto=0 sa=1 ref=2 serial=2 add-route  
src: 0:0.0.0.0-255.255.255:0  
dst: 0:10.10.1.0-10.10.1.255:0  
SA: ref=3 options=682 type=00 soft=0 mtu=1280 expire=10462/0B replaywin=2048  
seqno=10000001 esn=0 replaywin_lastseq=0000000 qat=0 rekey=0 hash_search_len=1  
life: type=01 bytes=0/0 timeout=10788/10800  
dec: spi=a575b631 esp=aes key=16 5de449f75c7d70258f4972506dd164e2  
ah=sha1 key=20 7e65d641be6bc52655619ff542c67c61713de523 
```

```txt
enc: spi=10aa45b0 esp=aes key=16 65ad3b4849386deb4f3028079a657257 ah=sha1 key=20 b5f1e1c6786f69482b5d271347a69a0cbb83ed58 dec:pkts/bytes=0/0, enc:pkts/bytes=0/0 npu_flag=00 npu_rgwy=192.168.1.2 npu_lgwy=192.168.202.31 npu_sclid=b4 dec_npuid=0 enc_npuid=0 
```

d. DC1_VM4: 

```txt
DC1_VM4 # diagnose vpn tunnel list name vpn1_1  
list ipsec tunnel by names in vd0 
```

The IPsec tunnel role $^ { 1 } =$ sync-primaryon DC1_VM1 indicates that the IPsec tunnel was established on the FortiGate and traffic is being forwarded. On DC1_VM2 and DC1_VM3, the IPsec tunnel role $=$ standby indicates that they are synchronized from the FGSP peer and are in standby for traffic forwarding. The IPsec SAs do not synchronize to DC1_VM4 because fgsp-sync is disabled. 

4. When a failure occurs on DC1_VM1, the tunnel traffic will fail over to either DC1_VM2 or DC1_VM3. Its tunnel role will become role $=$ sync-primary. 

# FGCP over FGSP per-tunnel failover for IPsec

For additional redundancy, an FGCP cluster on one site may form FGSP peering with FGCP clusters on other sites. The FGCP over FGSP peers can still synchronize IPsec SAs and act as the primary gateway for individual tunnels for the same dialup servers. When failover happens within an FGCP cluster, tunnel traffic will failover to the other FGCP cluster member. When an FGCP cluster fails, tunnel traffic will failover to the other FGSP peer. 

# Example

In this example, each FGCP A-P cluster is connected on port4 as the heartbeat interface. The FGSP peers are connected on port5 over 172.31.2.1-2/24. Each FGSP peer and FGCP cluster has a loopback interface, lb1, with the same IP address. This loopback interface is used as the local gateway on each of the phase 1 connections to avoid each FGSP member having different IPs on port2. The DC Router uses ECMP to distribute traffic to each FGSP peer. It is assumed that the networking addresses are already configured properly. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/89b85e47dc45a0fd8075e3f474ed3e8e4805c3187fd1301d89d387deb4cb3041.jpg)


<table><tr><td>Interface/settin g</td><td>DC2_VM1</td><td>DC2_VM2</td><td>DC2_VM3</td><td>DC2_VM4</td></tr><tr><td rowspan="2">port2</td><td>192.168.129.254/2</td><td>192.168.129.254/2</td><td>192.168.130.254/2</td><td>192.168.130.254/2</td></tr><tr><td>4</td><td>4</td><td>4</td><td>4</td></tr><tr><td>port3</td><td>172.31.129.254/24</td><td>172.31.129.254/24</td><td>172.31.130.254/24</td><td>172.31.130.254/24</td></tr><tr><td>port4</td><td>FGCP HA heartbeat interface</td><td>FGCP HA heartbeat interface</td><td>FGCP HA heartbeat interface</td><td>FGCP HA heartbeat interface</td></tr><tr><td>port5</td><td>172.31.2.1/24</td><td>172.31.2.1/24</td><td>172.31.2.2/24</td><td>172.31.2.2/24</td></tr><tr><td>lb1</td><td>192.168.202.35/32</td><td>192.168.202.35/32</td><td>192.168.202.35/32</td><td>192.168.205.35/32</td></tr><tr><td>fgsp-sync</td><td>Enabled</td><td>Enabled</td><td>Enabled</td><td>Enabled</td></tr></table>

There are two pairs of FGCP A-P HA clusters that form FGSP peering with each other. This is a typical FGCP over FGSP configuration used in large enterprises and service provider environments where high redundancy is needed. Each cluster uses the same loopback address for the local gateway. The DC Router uses ECMP to route traffic to the destination 192.168.202.31 through each of the participating FGSP peers. 

In a larger scale there may be many more members in the FGCP clusters, more FGSP peers, and more IPsec dialup clients connecting. Each eligible FGSP peer will be the primary gateway for a set of dialup tunnels, and is in standby for the rest of the tunnels. When the FGCP cluster is configured in A-P mode, the tunnels will be established on the primary unit and synchronized to the standby unit. 

The following configurations and example demonstrates PC1 initiating traffic to the Server. First, a dialup tunnel is formed between FortiGate IPsec Client 1 and DC2_VM1, which allows traffic to go through. IPsec SAs are synchronized to the FGCP standby unit, and to the FGSP peer. Upon failure of DC2_VM1, DC2_VM2 takes over as the primary of the HA cluster, and assumes the primary role for the failover tunnels. 

If both DC2_VM1 and DC2_VM2 fail, the tunnels that were formed on this FGSP peer will now be re-routed to the other FGSP peer. The primary FGCP cluster member, DC2_VM3, will now pick up the tunnel traffic and assume the primary role for the failover tunnels. 

# To configure the HA clusters:

1. Configure FGCP A-P Cluster 1 (use the same configuration for DC2_VM1 and DC2_VM2): 

```txt
config system ha  
set group-id 1  
set group-name "DC2_VM12"  
set mode a-p  
set password ***  
set hbrew "port4" 50  
set session-pickup enable  
set upgrade-mode simultaneous  
set override disable  
set priority 100  
end 
```

2. Configure FGCP A-P Cluster 2 (use the same configuration for DC2_VM3 and DC2_VM4): 

```txt
config system ha  
set group-id 2  
set group-name "DC2_VM34"  
set mode a-p  
set password ***  
set hbdev "port4" 50  
set session-pickup enable  
set upgrade-mode simultaneous  
set override disable  
set priority 100  
end 
```

# To configure the FGSP peers:

1. Configure DC2_VM1: 

```batch
config system standalone-cluster  
set standalone-group-id 2  
set group-member-id 1  
config cluster-peer  
edit 1  
set peerip 172.31.2.2  
next  
end 
```

The configuration is automatically synchronized to DC2_VM2. 

2. Configure DC2_VM3: 

```tcl
config system standalone-cluster
set standalone-group-id 2
set group-member-id 2
config cluster-peer
edit 1 
```

```txt
setpeerip172.31.2.1 next end end 
```

The configuration is automatically synchronized to DC2_VM4. 

3. To configure the IPsec VPN settings (use the same configuration for DC2_VM1 and DC2_VM3). 

a. Configure the VPN tunnel phase 1 settings: 

```batch
config vpn ipsec phase1-interface edit "vpn1" set type dynamic set interface "port2" set ike-version 2 set local-gw 192.168.202.35 set keylife 90000 set peertype one set net-device disable set proposal aes128-sha1 set add-route disable set dpd on-idle set dhgrp 2 set fgsp-sync enable set nattraversal disable set peerid "Nokia_Peer" set psksecret \*\*\*\*\*\* set dpd-retryinterval 60 next end 
```

b. Configure the VPN tunnel phase 2 settings: 

```txt
config vpn ipsec phase2-interface edit "vpn1" set phase1name "vpn1" set proposal aes128-sha1 set keylifeconds 10800 next end 
```

# To verify the configuration:

1. The FGCP HA cluster and the FGSP peering have formed. Verify the respective HA statuses. 

a. Verify the FGCP cluster status on DC2_VM1: 

```txt
DC2_VM1 # diagnose sys ha status  
HA information  
Statistics  
traffic.local = s:0 p:439253 b:89121494  
traffic.total = s:0 p:440309 b:89242174 
```

activity.ha_id_changes = 2 activity.fdb $=$ c:0 q:0   
Model $\equiv$ 80006, Mode $\equiv$ 2 Group $\equiv$ 1 Debug $\equiv$ 0   
nvcluster $\equiv$ 1, ses_pickup $\equiv$ 1, delay $\equiv$ 0   
[Debug_Zone HA information]   
HA group member information: is manage primary $\equiv$ 1.   
FGVM02TM22000002: Primary, serialno_prio $\equiv$ 0,usrpriority $\equiv$ 100,hostname $\equiv$ DC2_VM2   
FGVM02TM22000001: Secondary, serialno_prio $\equiv$ 1,usrpriority $\equiv$ 200,hostname $\equiv$ DC2_VM1   
[Kernel HA information]   
vcluster 1, state $\equiv$ work, primary_ip $= 169.254.0.1$ ,primary_id $\equiv$ 0   
FGVM02TM22000002: Primary,ha_prio/o_ha_prio $\equiv$ 0/0   
FGVM02TM22000001: Secondary,ha_prio/o_ha_prio $\equiv$ 1/1 

b. Verify the FGSP peering status on DC2_VM1: 

```ini
DC2_VM1 # diagnose sys ha standalone-peers  
Group=2, ID=1  
Detected-peers=1  
Kernel standalone-peers: num=1.  
peer0: vfid=0, peerip:port = 172.31.2.2:708, standalone_id=2  
session-type: send=3, recv=4  
packet-type: send=0, recv=0  
Kernel standalone dev_base:  
standalone_id=0:  
standalone_id=1:  
    phyindex=0: mac=00:0c:29:fc:a3:17, linkfail=1  
    phyindex=1: mac=00:0c:29:fc:a3:21, linkfail=1  
    phyindex=2: mac=00:0c:29:fc:a3:2b, linkfail=1  
    phyindex=3: mac=00:0c:29:fc:a3:35, linkfail=1  
    phyindex=4: mac=00:0c:29:fc:a3:3f, linkfail=1  
    phyindex=5: mac=00:0c:29:fc:a3:49, linkfail=1  
    phyindex=6: mac=00:0c:29:fc:a3:53, linkfail=1  
    phyindex=7: mac=00:0c:29:fc:a3:5d, linkfail=1  
    phyindex=8: mac=00:0c:29:fc:a3:67, linkfail=1  
    phyindex=9: mac=00:0c:29:fc:a3:71, linkfail=1  
    standalone_id=2:  
    phyindex=0: mac=00:09:0f:09:02:00, linkfail=1  
    phyindex=1: mac=00:09:0f:09:02:01, linkfail=1  
    phyindex=2: mac=00:09:0f:09:02:02, linkfail=1  
    phyindex=3: mac=00:09:0f:09:02:03, linkfail=1  
    phyindex=4: mac=00:09:0f:09:02:04, linkfail=1  
    phyindex=5: mac=00:09:0f:09:02:05, linkfail=1  
    phyindex=6: mac=00:09:0f:09:02:06, linkfail=1  
    phyindex=7: mac=00:09:0f:09:02:07, linkfail=1  
    phyindex=8: mac=00:09:0f:09:02:08, linkfail=1  
    phyindex=9: mac=00:09:0f:09:02:09, linkfail=1  
    standalone_id=3:  
    ...  
standalone_id=15: 
```

c. Verify the FGCP cluster status on DC2_VM3: 

```ini
DC2_VM3 # diagnose sys ha status  
HA information  
Statistics  
traffic.local = s:0 p:443999 b:89037989  
traffic.total = s:0 p:445048 b:89157373  
activity.ha_id_changes = 2  
activity.fdb = c:0 q:0  
Model=80006, Mode=2 Group=2 Debug=0  
nvcluster=1, ses_pickup=1, delay=0  
[Debug_Zone HA information]  
HA group member information: ismanage_primary=1.  
FGVM02TM2200004: Primary, serialno_prio=0, usrpriority=100, hostname=DC2_VM4  
FGVM02TM2200003: Secondary, serialno_prio=1, usrpriority=200, hostname=DC2_VM3  
[Kernel HA information]  
vcluster 1, state=work, primary_ip=169.254.0.1, primary_id=0  
FGVM02TM2200004: Primary, ha_prio/o_ha_prio=0/0  
FGVM02TM2200003: Secondary, ha_prio/o_ha_prio=1/1 
```

d. Verify the FGSP peering status on DC2_VM3: 

```ini
DC2_VM3 # diagnose sys ha standalone-peers  
Group=2, ID=2  
Detected-peers=1  
Kernel standalone-peers: num=1.  
peer0: vfid=0, peerip:port = 172.31.2.1:708, standalone_id=1  
session-type: send=2, recv=6  
packet-type: send=0, recv=0  
Kernel standalone dev_base:  
standalone_id=0:  
standalone_id=1:  
    phyindex=0: mac=00:09:0f:09:01:00, linkfail=1  
    phyindex=1: mac=00:09:0f:09:01:01, linkfail=1  
    phyindex=2: mac=00:09:0f:09:01:02, linkfail=1  
    phyindex=3: mac=00:09:0f:09:01:03, linkfail=1  
    phyindex=4: mac=00:09:0f:09:01:04, linkfail=1  
    phyindex=5: mac=00:09:0f:09:01:05, linkfail=1  
    phyindex=6: mac=00:09:0f:09:01:06, linkfail=1  
    phyindex=7: mac=00:09:0f:09:01:07, linkfail=1  
    phyindex=8: mac=00:09:0f:09:01:08, linkfail=1  
    phyindex=9: mac=00:09:0f:09:01:09, linkfail=1  
    standalone_id=2:  
    phyindex=0: mac=00:0c:29:bb:77:af, linkfail=1  
    phyindex=1: mac=00:0c:29:bb:77:b9, linkfail=1  
    phyindex=2: mac=00:0c:29:bb:77:c3, linkfail=1  
    phyindex=3: mac=00:0c:29:bb:77:cd, linkfail=1  
    phyindex=4: mac=00:0c:29:bb:77:d7, linkfail=1  
    phyindex=5: mac=00:0c:29:bb:77:e1, linkfail=1  
    phyindex=6: mac=00:0c:29:bb:77:eb, linkfail=1 
```

```txt
phyindex=7: mac=00:0c:29:bb:77:f5, linkfail=1  
phyindex=8: mac=00:0c:29:bb:77:ff, linkfail=1  
phyindex=9: mac=00:0c:29:bb:77:09, linkfail=1  
standalone_id=3:  
...  
standalone_id=15: 
```

2. Initiate traffic from PC1 to the Server. This initiates a tunnel from the IPsec Client 1 FortiGate to DC2_ VM1. 

3. Verify the tunnel list for vpn1_1 on each peer. 

a. DC2_VM1: 

```ini
DC2_VM1 # diagnose vpn tunnel list  
list all ipsec tunnel in vd 0  
name=vpn1_1 ver=2 serial=4 192.168.202.35:0->192.168.7.2:0 tun_id=192.168.7.2 tun_id=::10.0.0.4 dst_mtu=1500 dpd-link=on weight=1  
bound_if=6 lgwy-static/1 tun=intf/0 mode=dial_inst/3 encap=none/8840 options[2288]=npu_rgwy-chg frag-rfc run_state=0 role=sync-primary acceptTraffic=1 overlay_id=0  
parent=vpn1 index=1  
proxyid_num=1 child_num=0 refcnt=5 ilast=41 olast=41 ad=/0  
stat: rxp=0 txp=0 rxb=0 txb=0  
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=156  
natt: mode=none draft=0 interval=0 remote_port=0  
fec: egress=0 ingress=0  
proxyid=vpn1 proto=0 sa=1 ref=2 serial=1  
src: 0:0.0.0.0-255.255.255.255:0  
dst: 0:10.10.1.0-10.10.1.255:0  
SA: ref=3 options=602 type=00 soft=0 mtu=1438 expire=1424/0B replaywin=2048  
seqno=1 esn=0 replaywin_lastseq=0000000 qat=0 rekey=0 hash_search_len=1  
life: type=01 bytes=0/0 timeout=10791/10800  
dec: spi=37f426a1 esp=aes key=16 3671c9303b6295fc73b11765811bdd96  
ah=sha1 key=20 41b98cb541dc9c76311dde4b23584ee35d31915  
enc: spi=10aa4d3a esp=aes key=16 cc8529ee16de6e4ac42b0ce506d7ccd1  
ah=sha1 key=20 0c2d9edd0fdbbe45942cf718ac2ebb4d59c2760c6  
dec: pkts/bytes=0/0, enc: pkts/bytes=0/0  
npu_flag=00 npu_rgwy=192.168.7.2 npu_lgwy=192.168.202.35 npu_solid=1c dec_npuid=0 enc_npuid=0 
```

b. DC2_VM2: 

```txt
DC2_VM2 # diagnose vpn tunnel list  
list all ipsec tunnel in vd 0  
name=vpn1_1 ver=2 serial=4 192.168.202.35:0->192.168.7.2:0 tun_id=192.168.7.2 tun_id6=:10.0.0.4 dst_mtu=0 dpd-link=on weight=1  
bound_if=6 lgwy=static/1 tun=intf/0 mode=dial_inst/3 encaps=none/8712 options[2208]=npu  
frag-rfc run_state=0 role=standby acceptTraffic=1 overlay_id=0  
parent=vpn1 index=1  
proxyid_num=1 child_num=0 refcnt=5 ilast=42975898 olast=42975898 ad=/0 
```

```ini
stat: rxp=0 txp=0 rxb=0 txb=0  
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=0  
natt: mode=none draft=0 interval=0 remote_port=0  
fec: egress=0 ingress=0  
proxyid=vpn1 proto=0 sa=1 ref=2 serial=1  
src: 0:0.0.0.0-255.255.255.255:0  
dst: 0:10.10.1.0-10.10.1.255:0  
SA: ref=3 options=602 type=00 soft=0 mtu=1280 expire=1325/0B replaywin=2048  
seqno=10000001 esn=0 replaywin_lastseq=0000000 qat=0 rekey=0 hash_search_len=1  
life: type=01 bytes=0/0 timeout=10791/10800  
dec: spi=37f426a1 esp=aes key=16 3671c9303b6295fc73b11765811bdf96  
ah=sha1 key=20 41b98cb541dc9c76311dde4b23584ee35d31915  
enc: spi=10aa4d3a esp=aes key=16 cc8529ee16de6e4ac42b0ce506d7ccd1  
ah=sha1 key=20 0c2d9edd0fdbbe45942cf718ac2ebb4d59c2760c6  
dec: pkts/bytes=0/0, enc: pkts/bytes=0/0  
npu_flag=00 npu_rgwy=192.168.7.2 npu_lgwy=192.168.202.35 npu_solid=1c dec_npuid=0 enc_npuid=0 
```


c. DC2_VM3:


```txt
DC2_VM3 # diagnose vpn tunnel list  
list all ipsec tunnel in vd 0  
name=vpn1_1 ver=2 serial=4 192.168.202.35:0->192.168.7.2:0 tun_id=192.168.7.2 tun_id=::10.0.0.4 dst_mtu=0 dpd-link=on weight=1  
bound_if=6 lgwy=static/1 tun=intf/0 mode=dial_inst/3 encaps=none/8712 options[2208]=npufrag-rfc run_state=0 role=standby acceptTraffic=1 overlay_id=0  
parent=vpn1 index=1  
proxyid_num=1 child_num=0 refcnt=5 ilast=42975982 olast=42975982 ad=/0  
stat: rxp=0 txp=0 rxb=0 txb=0  
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=0  
natt: mode=none draft=0 interval=0 remote_port=0  
fec: egress=0 ingress=0  
proxyid=vpn1 proto=0 sa=1 ref=2 serial=1  
src: 0:0.0.0.0-255.255.255.255:0  
dst: 0:10.10.1.0-10.10.1.255:0  
SA: ref=3 options=602 type=00 soft=0 mtu=1280 expire=1215/0B replaywin=2048  
seqno=10000001 esn=0 replaywin_lastseq=0000000 qat=0 rekey=0 hash_search_len=1  
life: type=01 bytes=0/0 timeout=10791/10800  
dec: spi=37f426a1 esp=aes key=16 3671c9303b6295fc73b11765811bdd96  
ah=sha1 key=20 41b98cb541dc9c76311dde4b23584ee35d31915  
enc: spi=10aa4d3a esp=aes key=16 cc8529ee16de6e4ac42b0ce506d7ccd1  
ah=sha1 key=20 0c2d9edd0fdbbe45942cf718ac2ebb4d59c2760c6  
dec: pkts/bytes=0/0, enc: pkts/bytes=0/0  
npu_flag=00 npu_rgwy=192.168.7.2 npu_lgwy=192.168.202.35 npu_solid=1c dec_npuid=0 enc_npuid=0 
```


d. DC2_VM4:


```txt
DC2_VM4 # diagnose vpn tunnel list  
list all ipsec tunnel in vd 0 
```

name=vpn1_1 ver=2 serial=4 192.168.202.35:0->192.168.7.2:0 tun_id=192.168.7.2 tun_id=::10.0.0.4 dst_mtu=0 dpd-link=on weight=1   
bound_if=6 lgwy=static/1 tun=intf/0 mode=dial_inst/3 encap=none/8712 options[2208]=npu frag-rfc run_state=0 role=standby acceptTraffic=1 overlay_id=0   
parent=vpn1 index=1   
proxyid_num=1 child_num=0 refcnt=5 ilast=42975768 olast=42975768 ad=/0   
stat: rxp=0 txp=0 rxb=0 txb=0   
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=0   
natt: mode=none draft=0 interval=0 remote_port=0   
fec: egress=0 ingress=0   
proxyid=vpn1 proto=0 sa=1 ref=2 serial=1   
src: 0:0.0.0.0-255.255.255.255:0   
dst: 0:10.10.1.0-10.10.1.255:0   
SA: ref=3 options=602 type=00 soft=0 mtu=1280 expire=1433/0B replaywin=2048 seqno=10000001 esn=0 replaywin_lastseq=0000000 qat=0 rekey=0 hash_search_len=1 life: type=01 bytes=0/0 timeout=10791/10800 dec: spi=37f426a1 esp=aes key=16 3671c9303b6295fc73b11765811bdf96 ah=sha1 key=20 41b98cb541dc9c76311ddec4b23584ee35d31915 enc: spi=10aa4d3a esp=aes key=16 cc8529ee16de6e4ac42b0ce506d7cdc1 ah=sha1 key=20 0c2d9edd0fdbbe45942cf718ac2ebb4d59c2760c6 dec:pkts/bytes $| = |$ 0/0,enc:pkts/bytes $| = |$ 0   
npu_flag $\equiv$ 0 npu_rgwy $\equiv$ 192.168.7.2 npu_lgwy $\equiv$ 192.168.202.35 npu_solid $\equiv$ 1c dec_npuid $\equiv$ 0 enc_ npuid $\equiv$ 0 

The IPsec tunnel role $^ { 1 } =$ sync-primaryon DC2_VM1 indicates that it is being used to carry IPsec traffic. On DC2_VM2, DC2_VM3, and DC2_VM4, the IPsec tunnel role $=$ standby indicates that they are in standby for traffic forwarding. 

# To test failover scenarios:

1. Verify the sniffer trace on DC2_VM1 before FGCP HA failover: 

```txt
DC2_VM1 # diagnose sniffer packet any icmp 4  
Using Original Sniffing Mode  
interfaces=[any]  
filters=[icmp]  
0.171753 vpn1 in 10.10.1.2 -> 10.10.101.2: icmp: echo request  
0.171763 port3 out 10.10.1.2 -> 10.10.101.2: icmp: echo request  
0.171941 port3 in 10.10.101.2 -> 10.10.1.2: icmp: echo reply  
0.171947 vpn1 out 10.10.101.2 -> 10.10.1.2: icmp: echo reply 
```

Traffic passes through DC2_VM1. 

2. Reboot the primary FortiGate, DC2_VM1. 

3. Verify the sniffer trace on DC2_VM2 after FGCP HA failover: 

```txt
DC2_VM2 # diagnose sniffer packet any icmp 4  
Using Original Sniffing Mode  
interfaces=[any]  
filters=[icmp]  
0.111107 vpn1 in 10.10.1.2 -> 10.10.101.2: icmp: echo request  
0.111118 port3 out 10.10.1.2 -> 10.10.101.2: icmp: echo request 
```

```txt
0.111293 port3 in 10.10.101.2 -> 10.10.1.2: icmp: echo reply  
0.111298 vpn1 out 10.10.101.2 -> 10.10.1.2: icmp: echo reply ^C  
16 packets received by filter  
0 packets dropped by kernel 
```

Traffic passes through DC2_VM2. 

4. Verify the tunnel list for vpn1_1 on DC2_VM2: 

```ini
DC2_VM2 # diagnose vpn tunnel list  
list all ipsec tunnel in vd 0  
name=vpn1_1 ver=2 serial=4 192.168.202.35:0->192.168.7.2:0 tun_id=192.168.7.2 tun_id6=:10.0.0.4 dst_mtu=1500 dpd-link=on weight=1  
bound_if=6 lgwy-static/1 tun=intf/0 mode=dial_inst/3 encaps=none/8840 options[2288]=npu rgwy-chg frag-rfc run_state=0 role=sync-primary acceptTraffic=1 overlay_id=0  
parent=vpn1 index=1  
proxyid_num=1 child_num=0 refcnt=5 ilast=0 olast=0 ad=/0  
stat: rxp=58 txp=31 rxb=4872 txb=2604  
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=169  
natt: mode=none draft=0 interval=0 remote_port=0  
fec: egress=0 ingress=0  
proxyid=vpn1 proto=0 sa=1 ref=3 serial=3  
src: 0:0.0.0.0-255.255.255.255:0  
dst: 0:10.10.1.0-10.10.1.255:0  
SA: ref=3 options=602 type=00 soft=0 mtu=1438 expire=10730/0B replaywin=2048 seqno=20 esn=0 replaywin_lastseq=0000003b qat=0 rekey=0 hash_search_len=1  
life: type=01 bytes=0/0 timeout=10790/10800  
dec: spi=37f426c1 esp=aes key=16 ef61b49078b6ab3e00a4d3a048d779f5 ah=sha1 key=20 ee2e8de9c522d89b6481c37faa73a7bb54163645  
enc: spi=10aa4d58 esp=aes key=16 4cb95f12657ca8e269b9f8a25f9b19c1 ah=sha1 key=20 326744c4e5b4a0758397725464593d94ba9390dc  
dec: pkts/bytes=116/9744, enc: pkts/bytes=62/7316  
npu_flag=00 npu_rgwy=192.168.7.2 npu_lgwy=192.168.202.35 npu_solid=1e dec_npuid=0 enc_npuid=0 
```

The role has changed to role $=$ sync-primary. 

5. Shut down DC2_VM1 and the DC2_VM2 IPsec uplink interface. 

6. Verify the sniffer trace on DC2_VM3. As expected, traffic now passes through DC2_VM3: 

```txt
DC2_VM3 # diagnose sniffer packet any icmp 4  
Using Original Sniffing Mode  
interfaces=[any]  
filters=[icmp]  
0.165088 vpn in 10.10.1.2 -> 10.10.101.2: icmp: echo request  
0.165102 port3 out 10.10.1.2 -> 10.10.101.2: icmp: echo request  
0.165294 port3 in 10.10.101.2 -> 10.10.1.2: icmp: echo reply  
0.165301 vpn in 10.10.101.2 -> 10.10.1.2: icmp: echo reply ^C 
```

14 packets received by filter $\theta$ packets dropped by kernel 

7. Verify the tunnel list for vpn1_1 on DC2_VM3: 

```ini
DC2_VM3 # diagnose vpn tunnel list  
list all ipsec tunnel in vd 0  
name=vpn1_1 ver=2 serial=4 192.168.202.35:0->192.168.7.2:0 tun_id=192.168.7.2 tun_id=::10.0.0.4 dst_mtu=1500 dpd-link=on weight=1  
bound_if=6 lgwy=static/1 tun=intf/0 mode=dial_inst/3 encaps=none/8712 options[2208]=npu frag-rfc run_state=0 role=sync-primary acceptTraffic=1 overlay_id=0  
parent=vpn1 index=1  
proxyid_num=1 child_num=0 refcnt=5 ilast=0 olast=0 ad=/0  
stat: rxp=53 txp=53 rxb=4452 txb=4452  
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=0  
natt: mode=none draft=0 interval=0 remote_port=0  
fec: egress=0 ingress=0  
proxyid=vpn1 proto=0 sa=1 ref=3 serial=3  
src: 0:0.0.0.0-255.255.255.255:0  
dst: 0:10.10.1.0-10.10.1.255:0  
SA: ref=3 options=602 type=00 soft=0 mtu=1438 expire=10347/0B replaywin=2048  
seqno=10000155 esn=0 replaywin_lastseq=000001b0 qat=0 rekey=0 hash_search_len=1  
life: type=01 bytes=0/0 timeout=10790/10800  
dec: spi=37f426c1 esp=aes key=16 ef61b49078b6ab3e00a4d3a048d779f5  
ah=sha1 key=20 ee2e8de9c522d89b6481c37faa73a7bb54163645  
enc: spi=10aa4d58 esp=aes key=16 4cb95f12657ca8e269b9f8a25f9b19c1  
ah=sha1 key=20 326744c4e5b4a0758397725464593d94ba9390dc  
dec: pkts/bytes=88/7392, enc: pkts/bytes=88/10384  
npu_flag=00 npu_rgwy=192.168.7.2 npu_lgwy=192.168.202.35 npu_sclid=1e dec_npuid=0 enc_npuid=0 
```

The role has changed to role $=$ sync-primary. 

# Allow IPsec DPD in FGSP members to support failovers

In conjunction with support for FGSP per-tunnel failover for IPsec on page 3736, configuring DPD (dead peer detection) on an FGSP member is permitted. This allows a failed FGSP member to send out DPD probes during failover to detect unreachable remote peers and to flush the corresponding tunnels. 

# Example

In this example, using the same configuration as in FGSP per-tunnel failover for IPsec on page 3736, a tunnel can be established from one of the remote IPsec clients to one of the FGSP members (DC1_VM1). DPD can be set to on-idle, with a configured dpd-retryinterval of 60 seconds. When a client disappears, whether it is due to remote client failures or server-side routing failures, the FGSP member or gateway (DC1_VM1) will send out DPD probes for detection. Once the three iterations are complete and no responses are detected, the FGSP member will flush the tunnel and remove any routing to that peer. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/df4a7d235765e26b0aefe8cd39ec5ed4b137920be0f48ae3889a2b875237edc7.jpg)


<table><tr><td>Interface/setting</td><td>DC1_VM1</td><td>DC1_VM2</td><td>DC1_VM3</td><td>DC1_VM4</td></tr><tr><td rowspan="2">port2</td><td>192.168.125.254/2</td><td>192.168.126.254/2</td><td>192.168.127.254/2</td><td>192.168.128.254/2</td></tr><tr><td>4</td><td>4</td><td>4</td><td>4</td></tr><tr><td>port3</td><td>172.31.125.254/24</td><td>172.31.126.254/24</td><td>172.31.127.254/24</td><td>172.31.128.254/24</td></tr><tr><td>port4</td><td>172.31.1.1/24</td><td>172.31.1.2/24</td><td>172.31.1.3/24</td><td>172.31.1.4/24</td></tr><tr><td>lb1</td><td>192.168.202.31/32</td><td>192.168.202.31/32</td><td>192.168.202.31/32</td><td>192.168.202.31/32</td></tr><tr><td>fgsp-sync</td><td>Enabled</td><td>Enabled</td><td>Enabled</td><td>Disabled</td></tr></table>

# To configure the FGSP peers (DC1_VM1):

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/edff1fbac25fc428a511eb83365a79c4a0a1586f7714ac9614deac94537a18c1.jpg)


The following steps are to configure DC1_VM1. The other peers have similar configurations based on the preceding table. In the config vpn ipsec phase1- interface settings, all peers should have the same local gateway external interface (192.168.202.31). For DC1_VM4, fgsp-sync is disabled in the VPN tunnel phase 1 settings. 

# 1. Configure the FGSP settings:

```txt
config system standalone-cluster  
set standalone-group-id 1  
set group-member-id 1  
config cluster-peer  
edit 1  
    set peerip 172.31.1.2  
    next  
    edit 2  
    set peerip 172.31.1.3  
    next  
    edit 3  
    set peerip 172.31.1.4 
```

```txt
next end end 
```

2. Configure the VPN tunnel phase 1 settings: 

```txt
config vpn ipsec phase1-interface edit "vpn1" set type dynamic set interface "port2" set ike-version 2 set local-gw 192.168.202.31 set keylife 90000 set peertype one set net-device disable set proposal aes128-sha1 set dpd on-idle set dhgrp 2 set fgsp-sync enable set nattraversal disable set peerid "Nokia_Peer" set psksecret xxxxxx set dpd-retryinterval 60 next end 
```

3. Configure the VPN tunnel phase 2 settings: 

```txt
config vpn ipsec phase2-interface edit "vpn1" set phase1name "vpn1" set proposal aes128-sha1 set keylifeconds 10800 next end 
```

# To verify the configuration:

1. Once the FGSP members establish peering with each other, verify the standalone peers on DC1_VM1: 

```ini
DC1_VM1 # diagnose sys ha standalone-peers  
Group=1, ID=1  
Detected-peers=3  
Kernel standalone-peers: num=3.  
peer0: vfid=0, peerip:port = 172.31.1.2:708, standalone_id=2  
    session-type: send=0, recv=0  
    packet-type: send=0, recv=0  
peer1: vfid=0, peerip:port = 172.31.1.3:708, standalone_id=3  
    session-type: send=0, recv=0  
    packet-type: send=0, recv=0  
peer2: vfid=0, peerip:port = 172.31.1.4:708, standalone_id=4  
    session-type: send=0, recv=0 
```

packet-type: send=0, recv=0  
Kernel standalone dev_base:  
standalone_id=0:  
standalone_id=1:  
    phyindex=0: mac=00:0c:29:22:00:6b, linkfail=1  
    phyindex=1: mac=00:0c:29:22:00:75, linkfail=1  
    phyindex=2: mac=00:0c:29:22:00:7f, linkfail=1  
    phyindex=3: mac=00:0c:29:22:00:89, linkfail=1  
    phyindex=4: mac=00:0c:29:22:00:93, linkfail=1  
    phyindex=5: mac=00:0c:29:22:00:9d, linkfail=1  
    phyindex=6: mac=00:0c:29:22:00:a7, linkfail=1  
    phyindex=7: mac=00:0c:29:22:00:b1, linkfail=1  
    phyindex=8: mac=00:0c:29:22:00:bb, linkfail=1  
    phyindex=9: mac=00:0c:29:22:00:c5, linkfail=1  
standalone_id=2:  
    phyindex=0: mac=00:0c:29:06:4e:d6, linkfail=1  
    phyindex=1: mac=00:0c:29:06:4e:e0, linkfail=1  
    phyindex=2: mac=00:0c:29:06:4e:e1, linkfail=1  
    phyindex=3: mac=00:0c:29:06:4e:f4, linkfail=1  
    phyindex=4: mac=00:0c:29:06:4e:fe, linkfail=1  
    phyindex=5: mac=00:0c:29:06:4e:08, linkfail=1  
    phyindex=6: mac=00:0c:29:06:4e:12, linkfail=1  
    phyindex=7: mac=00:0c:29:06:4e:1c, linkfail=1  
    phyindex=8: mac=00:0c:29:06:4e:26, linkfail=1  
    phyindex=9: mac=00:0c:29:06:4e:30, linkfail=1  
standalone_id=3:  
    phyindex=0: mac=00:0c:29:70:b9:6c, linkfail=1  
    phyindex=1: mac=00:0c:29:70:b9:76, linkfail=1  
    phyindex=2: mac=00:0c:29:70:b9:80, linkfail=1  
    phyindex=3: mac=00:0c:29:70:b9:a, linkfail=1  
    phyindex=4: mac=00:0c:29:70:b9;94, linkfail=1  
    phyindex=5: mac=00:0c:29:70:b9;9e, linkfail=1  
    phyindex=6: mac=00:0c:29:70:b9:a8, linkfail=1  
    phyindex=7: mac=00:0c:29:70:b9:b2, linkfail=1  
    phyindex=8: mac=00:0c:29:70:b9,bc, linkfail=1  
    phyindex=9: mac=00:0c:29:70:b9:c6, linkfail=1  
standalone_id=4:  
    phyindex=0: mac=00:0c:29:5c:d3:23, linkfail=1  
    phyindex=1: mac=00:0c:29:5c:d3:d2d, linkfail=1  
    phyindex=2: mac=00:0c:29:5c:d3:d37, linkfail=1  
    phyindex=3: mac=00:0c:29:5c:d3:a1, linkfail=1  
    phyindex=4: mac=00:0c:29:5c:d3:a8, linkfail=1  
    phyindex=5: mac=00:0c:29：5c:d3：55， linkfail=1  
    phyindex=6：mac=0o：oc：29：5c：d3：5f， linkfail=1  
    phyindex=7：mac=Oo：oc：29：5c：d3：69， linkfail=1  
    phyindex $= 8$ ：mac $= 1$ 1 Oo：oc：29：5c：d3：73， linkfail $= 1$ phyindex $= 9$ ：mac $= 1$ 1 Oo：oc：29：5c：d3：7d， linkfail $= 1$ standalone_id $= 5$ :  
...  
standalone_id $= 15$ : 

2. Initiate a dialup tunnel connection from the IPsec Client 2 FortiGate (192.168.1.2). 

3. Verify the tunnel list for vpn1_1 on each peer. 

a. DC1_VM1: 

```ini
DC1_VM1 # diagnose vpn tunnel list name vpn1_1  
list ipsec tunnel by names in vd 0  
name=vpn1_1 ver=2 serial=a4 192.168.202.31:0->192.168.1.2:0 tun_id=192.168.1.2 tun_id=::10.0.0.15 dst_mtu=1500 dpd-link=on weight=1  
bound_if=6 lgwy-static/1 tun=intf/0 mode=dial_inst/3 encaps=none/8840 options[2288]=npu rgwy-chg frag-rfc run_state=0 role=sync-primary acceptTraffic=1 overlay_id=0  
parent=vpn1 index=1  
proxyid_num=1 child_num=0 refcnt=6 ilast=6 olast=6 ad=/0  
stat: rxp=0 txp=0 rxb=0 txb=0  
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=20  
natt: mode=none draft=0 interval=0 remote_port=0  
fec: egress=0 ingress=0  
proxyid=vpn1 proto=0 sa=1 ref=2 serial=3 add-route  
src: 0:0.0.0.0-255.255.255.255:0  
dst: 0:10.10.1.0-10.10.1.255:0  
SA: ref=3 options=682 type=00 soft=0 mtu=1438 expire=10480/0B replaywin=2048 seqno=1 esn=0 replaywin_lastseq=0000000 qat=0 rekey=0 hash_search_len=1  
life: type=01 bytes=0/0 timeout=10788/10800  
dec: spi=a575b631 esp=aes key=16 5de449f75c7d70258f4972506dd164e2 ah=sha1 key=20 7e65d641be6bc52655619ff542c67c61713de523  
enc: spi=10aa45b0 esp=aes key=16 65ad3b4849386deb4f3028079a657257 ah=sha1 key=20 b5f1e1c6786f69482b5d271347a69a0cb83ed58  
dec: pkts/bytes=0/0, enc: pkts/bytes=0/0  
npu_flag=00 npu_rgwy=192.168.1.2 npu_lgwy=192.168.202.31 npu_solid=b2 dec_npuid=0 enc_npuid=0 
```

b. DC1_VM2: 

```ini
DC1_VM2 # diagnose vpn tunnel list name vpn1_1  
list ipsec tunnel by names in vd 0  
name=vpn1_1 ver=2 serial=a3 192.168.202.31:0->192.168.1.2:0 tun_id=192.168.1.2 tun_id6=:10.0.0.15 dst_mtu=0 dpd-link=on weight=1  
bound_if=6 lgwy=static/1 tun=intf/0 mode=dial_inst/3 encaps=none/8712 options[2208]=npufrag-rfc run_state=0 role= standby acceptTraffic=1 overlay_id=0  
parent=vpn1 index=1  
proxyid_num=1 child_num=0 refcnt=6 ilast=43063501 olast=43063501 ad=/0  
stat: rxp=0 tsp=0 rxb=0 txb=0  
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=0  
natt: mode=none draft=0 interval=0 remote_port=0  
fec: egress=0 ingress=0  
proxyid=vpn1 proto=0 sa=1 ref=2 serial=3 add-route  
src: 0:0.0.0.0-255.255.255:0  
dst: 0:10.10.1.0-10.10.1.255:0  
SA: ref=3 options=682 type=00 soft=0 mtu=1280 expire=10466/OB replaywin=2048 seqno=10000001 esn=0 replaywin_lastseq=0000000 qat=0 rekey=0 hash_search_len=1 
```

```txt
life: type=01 bytes=0/0 timeout=10788/10800  
dec: spi=a575b631 esp=aes key=16 5de449f75c7d70258f4972506dd164e2  
ah=sha1 key=20 7e65d641be6bc52655619ff542c67c61713de523  
enc: spi=10aa45b0 esp=aes key=16 65ad3b4849386deb4f3028079a657257  
ah=sha1 key=20 b5f1e1c6786f69482b5d271347a69a0cbb83ed58  
dec: pkts/bytes=0/0, enc: pkts/bytes=0/0  
npu_flag=00 npu_rgwy=192.168.1.2 npu_lgwy=192.168.202.31 npu_solid=ab dec_npuid=0 enc_npuid=0 
```


c. DC1_VM3:


```txt
DC1_VM3 # diagnose vpn tunnel list name vpn1_1  
list ipsec tunnel by names in vd 0  
name=vpn1_1 ver=2 serial=ac 192.168.202.31:0->192.168.1.2:0 tun_id=192.168.1.2 tun_id=::10.0.0.15 dst_mtu=0 dpd-link=on weight=1  
bound_if=6 lgwy=static/1 tun=intf/0 mode=dial_inst/3 encaps=none/8712 options[2208]=npufrag-rfc run_state=0 role=standby acceptTraffic=1 overlay_id=0  
parent=vpn1 index=1  
proxyid_num=1 child_num=0 refcnt=6 ilast=43063499 olast=43063499 ad=/0  
stat: rxp=0 txp=0 rxb=0 txb=0  
dpd: mode=on-IDle on=1 idle=60000ms retry=3 count=0 seqno=0  
natt: mode=none draft=0 interval=0 remote_port=0  
fec: egress=0 ingress=0  
proxyid=vpn1 proto=0 sa=1 ref=2 serial=2 add-route  
src: 0:0.0.0.0-255.255.255:0  
dst: 0:10.10.1.0-10.10.1.255:0  
SA: ref=3 options=682 type=00 soft=0 mtu=1280 expire=10462/0B replaywin=2048  
seqno=1000001 esn=0 replaywin_lastseq=0000000 qat=0 rekey=0 hash_search_len=1  
life: type=01 bytes=0/0 timeout=10788/10800  
dec: spi=a575b631 esp=aes key=16 5de449f75c7d70258f4972506dd164e2  
ah=sha1 key=20 7e65d641be6bc52655619ff542c67c61713de523  
enc: spi=10aa45b0 esp=aes key=16 65ad3b4849386deb4f3028079a657257  
ah=sha1 key=20 b5f1e1c6786f69482b5d271347a69a0cb83ed58  
dec: pkts/bytes=0/0, enc: pkts/bytes=0/0  
npu_flag=00 npu_rgwy=192.168.1.2 npu_lgwy=192.168.202.31 npu_solid=b4 dec_npuid=0 enc_npuid=0 
```

4. When a shut down occurs on the VPN client to vpn1_2, verify the IKE debug messages on DC1_VM2. There are three iterations of DPD probes: 

```txt
DC1_VM2 # diagnose debug enable  
DC1_VM2 # diagnose debug application Ike -1  
...  
ike 0:vpn1_2: link is idle 6 192.168.202.31->192.168.4.2:0 dpd=1 seqno=72 rr=0  
ike 0:vpn1_2:171: send IKEv2 DPD probe, seqno 114  
ike 0:vpn1_2:158: sending NOTIFY msg  
ike 0:vpn1_2:171:158: send informational  
ike 0:vpn1_2:171: sent IKE msg (INFORMATIONAL): 192.168.202.31:500->192.168.4.2:500, len=76, vrf=0, id=87458c81a3be17f9/c8db7d3f2c70e638:00000004  
ike 0: comes 192.168.1.2:500->192.168.202.31:500, ifindex=6, vrf=0... 
```

```txt
ike 0:vpn1_2: link is idle 6 192.168.202.31->192.168.4.2:0 dpd=1 seqno=72 rr=0  
ike 0:vpn1_2:171: send IKEv2 DPD probe, seqno 114  
ike 0:vpn1_2:158: sending NOTIFY msg  
ike 0:vpn1_2:171:158: send informational  
ike 0:vpn1_2:171: sent IKE msg (INFORMATIONAL): 192.168.202.31:500->192.168.4.2:500, len=76, vrf=0, id=87458c81a3be17f9/c8db7d3f2c70e638:00000004  
ike 0: comes 192.168.1.2:500->192.168.202.31:500, ifindex=6, vrf=0...  
ike 0:vpn1_2: link is idle 6 192.168.202.31->192.168.4.2:0 dpd=1 seqno=72 rr=0  
ike 0:vpn1_2:171: send IKEv2 DPD probe, seqno 114  
ike 0: comes 192.168.1.2:500->192.168.202.31:500, ifindex=6, vrf=0...  
ike 0:vpn1_2:171: 87458c81a3be17f9/c8db7d3f2c70e638 negotiation of IKE SA failed due to retry timeout  
ike 0:vpn1_2:171: expiring IKE SA 87458c81a3be17f9/c8db7d3f2c70e638  
ike 0:vpn1_2: deleting  
ike 0:vpn1_2: flushing  
ike 0:vpn1_2: deleting IPsec SA with SPI 85700354  
ike 0:vpn1_2:vpn1: deleted IPsec SA with SPI 85700354, SA count: 0  
ike 0:vpn1_2: sending SNMP tunnel DOWN trap for vpn  
ike 0:vpn1_2: sending tunnel down event for addr 10.10.4.0  
ike 0:vpn1_2:vpn1: delete  
ike 0:vpn1: del route 10.10.4.0/255.255.255.0 tunnel 192.168.4.2 oif vpn(21) metric 15 priority 1  
ike 0:vpn1_2: flushed  
ike 0:vpn1_2:171: HA send IKE SA del 87458c81a3be17f9/c8db7d3f2c70e638  
ike 0:vpn1_2:171:59: send informational  
ike 0:vpn1_2:171: sent IKE msg (INFORMATIONAL): 192.168.202.31:500->192.168.4.2:500, len=76, vrf=0, id=87458c81a3be17f9/c8db7d3f2c70 e638:0000005  
ike 0:vpn1_2: delete dynamic  
ike 0:vpn1_2: deleted 
```

# Standalone configuration synchronization

You can configure synchronization from one standalone FortiGate to another standalone FortiGate (standalone-config-sync). With the exception of some configurations that do not sync (settings that identify the FortiGate to the network), the rest of the configurations are synced, such as firewall policies, firewall addresses, and UTM profiles. 

This option is useful in situations when you need to set up FGSP peers, or when you want to quickly deploy several FortiGates with the same configurations. You can set up standalone-config-sync for multiple members. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/e8458f7c7af6ed736b10c00dc6d9dd8df5b5bdf50d9d9284b3443794c2436a14.jpg)


standalone-config-sync is an independent feature and should be used with caution as there are some limitations. We recommend disabling it once the configurations have been synced over. 

# Limitations

When standalone configuration synchronization is enabled, there are some limitations, including but not limited to the following: 

l Network interruptions occur during firmware upgrades: when upgrading the firmware, all members in the standalone-config-sync group are upgraded simultaneously. This creates downtime if the FortiGates are the only outgoing gateway in the network. We recommend disabling the option before upgrading firmware. 

l Some unwanted configurations might be synced: the current design and implementation of standaloneconfig-sync is based on requirements from specific customers. Thus, some users may find that unwanted parts of the configurations are synced. Should this occur, we recommend disabling the option and modifying those configurations manually. 

l The wrong primary device might be selected accidentally: standalone-config-sync is derived from the HA primary unit selection mechanism. All members in the group will join the selection process in the same way as a the HA cluster selection process. It is important to select the correct device as the primary, otherwise the wrong device could be selected and existing configurations could be overwritten. 

# Setting up standalone configuration synchronization

Two or more standalone FortiGates should be connected to each other with one or more heartbeat interfaces, either back-to-back or via a switch. In the following example, the device supplying the configurations is called "conf-prim," and the devices receiving the configurations are called "conf-secos." 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/5941cb6abc4166b15d915a0cdcccc7d3db6498469c34ec8cf60e5277f1958753.jpg)


# To set up standalone configuration synchronization:

1. Configure the conf-prim device for the group: 

```txt
config system ha  
set password ***  
set hbdev ha1 50 ha2 100  
set priority 255  
set override enable  
set standalone-config-sync enable  
end 
```

2. Configure the conf-prim device as needed to be functional. 

3. Configure the other group members as conf-secos: 

```txt
config system ha set password \*\*\*\*\*\*\*\* set standalone-config-sync enable end 
```

4. Wait 10–15 minutes for the configurations to sync over. 

5. Verify the synchronization status: 

get system ha status   
path $\equiv$ system, objname $\equiv$ ha, tablename $\equiv$ (null), size $= 5912$ HA Health Status:   
WARNING: FG201E4Q17900771 has hbdev down;   
WARNING: FG201ETK19900991 has hbdev down; 

```txt
Model: FortiGate-201E  
Mode: ConfigSync  
Group Name:  
Group ID: 0  
Debug: 0  
Cluster Uptime: 0 days 0:0:51  
Cluster state change time: 2019-09-03 17:46:07  
Primary selected using:  
<2019/09/03 17:46:07> FG201ETK19900991 is selected as the primary because it has the largest value of override priority.  
ses_pickup: disable  
override: disable  
Configuration Status:  
FG201E4Q17900771(updated 3 seconds ago): out-of-sync  
FG201ETK19900991(updated 1 seconds ago): in-sync  
System Usage stats:  
FG201E4Q17900771(updated 3 seconds ago):  
    sessions=1, average-cpu-user/nice/system/idle=0%/0%/0%/100%, memory=16%  
FG201ETK19900991(updated 1 seconds ago):  
    sessions=1, average-cpu-user/nice/system/idle=0%/0%/0%/100%, memory=16%  
HBDEV stats:  
FG201E4Q17900771(updated 3 seconds ago):  
    wan2: physical/1000auto, up, rx-bytes/packets/dropped errors=114918/266/0/0, tx=76752/178/0/0  
    ha: physical/00, down, rx-bytes/packets/dropped errors=0/0/0/0, tx=0/0/0/0  
FG201ETK19900991(updated 1 seconds ago):  
    wan2: physical/1000auto, up, rx-bytes/packets/dropped errors=83024/192/0/0, tx=120216/278/0/0  
    ha: physical/00, down, rx-bytes/packets/dropped errors=0/0/0/0, tx=0/0/0/0  
Secondary: FortiGate-201E, FG201E4Q17900771, HA cluster index = 1  
Primary: FortiGate-201E, FG201ETK19900991, HA cluster index = 0  
number of vcluster: 1  
vcluster 1: work 169.254.0.1  
Secondary: FG201E4Q17900771, HA operating index = 1  
Primary: FG201ETK19900991, HA operating index = 0 
```

If all members are in-sync, this means all members share the same configurations, except those that should not be synced. If any members are out-of-sync, this means the member failed to sync with the primary device. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/fe6bb1ca31e79981880acc9b55a12806f18f99f4c4036319a712f7bd0fadc3ec.jpg)


Debugging is similar when a cluster is out of sync. 

The following topic provides more information about standalone configuration synchronization: 

l Layer 3 unicast standalone configuration synchronization on page 3761 

# Layer 3 unicast standalone configuration synchronization

Unicast standalone configuration synchronization is supported on layer 3, allowing peers to be synchronized in cloud environments that do not support layer 2 networking. Configuring a unicast gateway allows peers to be in different subnets. 

# Example

In this example, two FortiGates in different subnets are connected through a unicast gateway. Both cluster members use the same port for the heartbeat interface. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/8e4ed69b1e19d68277ad9ef61bde45efc842ab946f99ed69ff4f76eca5a1ef15.jpg)


# To configure unicast synchronization between peers:

# 1. Configure FortiGate A:

```txt
config system ha  
set group-name "testcs"  
set password *****  
set hbdev "port3" 50  
set standalone-config-sync enable  
set unicast-status enable  
config unicast-peers  
edit 1  
set peer-ip 10.1.100.72  
next  
end  
set override enable  
set priority 200  
set unicast-gateway 172.16.200.74  
end 
```

# 2. Configure FortiGate B:

```txt
config system ha  
set group-name "testcs"  
set password *****  
set hbdev "port3" 50  
set standalone-config-sync enable  
set unicast-status enable  
config unicast-peers  
edit 1  
set peer-ip 172.16.200.71  
next  
end  
set override enable  
set priority 100 
```

```lua
setunicast-gateway10.1.100.74 end 
```


3. Check the HA status on FortiGate A:


get system ha status   
HA Health Status: OK   
Model: FortiGate-VM64   
Mode: ConfigSync   
Group Name: testcs   
Group ID: 0   
Debug: 0   
Cluster Uptime: 2 days 3:40:25   
Cluster state change time: 2021-03-08 12:00:38   
Primary selected using: <2021/03/08 12:00:38> FGVMSLTM00000001 is selected as the primary because its override priority is larger than peer member FGVMSLTM0000002. <2021/03/06 11:50:35> FGVMSLTM0000001 is selected as the primary because it's the only member in the cluster.   
ses_pickup: disable   
override: enable   
Configuration Status: FGVMSLTM21000151(updated 5 seconds ago): in-sync FGVMSLTM21000152(updated 5 seconds ago): in-sync   
System Usage stats: FGVMSLTM21000151(updated 5 seconds ago): sessions=7, average-cpu-user/nice/system/idle $= 0\% /0\% /0\% /100\%$ , memory $= 24\%$ FGVMSLTM21000152(updated 5 seconds ago): sessions=5, average-cpu-user/nice/system/idle $= 0\% /0\% /0\% /100\%$ , memory $= 23\%$ HBDEV stats: FGVMSLTM21000151(updated 5 seconds ago): port3: physical/1000auto, up, rx-bytes/packets/dropped errors=466060007/1049137/0/0, tx=429538329/953028/0/0 FGVMSLTM21000152(updated 5 seconds ago): port3: physical/1000auto, up, rx-bytes/packets/dropped/issues=48805199/85441/0/0, tx=33470286/81425/0/0 Primary : FGT-71 , FGVMSLTM00000001, HA cluster index = 1 Secondary : FGT-72 , FGVMSLTM0000002, HA cluster index = 0 number of vcluster: 1 vcluster 1: work 0.0.0.0   
Primary: FGVMSLTM0000001, HA operating index $= 0$ Secondary: FGVMSLTM0000002, HA operating index $= 1$ 


4. Check the HA checksums on FortiGate A:


```txt
diagnose sys ha checksum cluster   
\(= = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = =   
ismanage_primary() \(= 1\) , is_root_primary \(\equiv 1\)   
debugzone   
global:4f2c a204075746c44728ca d25a c598ee 
```

root: 16 af 5d a4 ac cf a5 4b b7 22 93 ce f9 02 68 bc  
all: 6e 28 7f 8a 74 f7 37 43 8f 32 73 68 1e d6 ca cd  
checksum  
global: 4f 2c a2 04 07 57 46 c4 47 28 ca d2 5a c5 98 ee  
root: 16 af 5d a4 ac cf a5 4b b7 22 93 ce f9 02 68 bc  
all: 6e 28 7f 8a 74 f7 37 43 8f 32 73 68 1e d6 ca cd  
=== FGVMSLTM0000002 ===  
is manage_primary()=0, is_root_primary()=1  
debugzone  
global: 4f 2c a2 04 07 57 46 c4 47 28 ca d2 5a c5 98 ee  
root: 16 af 5d a4 ac cf a5 4b b7 22 93 ce f9 02 68 bc  
all: 6e 28 7f 8a 74 f? 37 43 8f 32 73 68 1e d6 ca cd  
checksum  
global: 4f 2c a2 04 07 57 46 c4 47 28 ca d2 5a c5 98 ee  
root: 16 af 5d a4 ac cf a5 4b b7 22 93 ce $f9$ 02 68 bc  
all: 6e 28 7f 8a 74 f? 37 43 8f 32 73 68 1e d6 ca cd 

5. Verify that configuration changes on the primary FortiGate are synchronized to the secondary FortiGate: 

a. Adjust the administrator timeout value on FortiGate A: 

```txt
config system global set adminttimeout 100 end 
```

b. Check the debug messages on FortiGate B: 

```txt
# diagnose debug cli 7
Debug messages will be on for 30 minutes.
# diagnose debug enable
create pid=15639, c lectxno=0, last=1615246288
0: conf sys global
0: set adminttimeout 100
0: end 
```

# VRRP

A Virtual Router Redundancy Protocol (VRRP) configuration can be used as a high availability solution to ensure that a network maintains connectivity with the internet (or with other networks) even if the default router for the network fails. If a router or a FortiGate fails, all traffic to this device transparently fails over to another router or FortiGate that takes over the role of the failed device. If the failed device is restored, it will take over processing the network traffic. 

FortiOS supports VRRP versions 2 and 3. VRRP domains can be created, which can include multiple FortiGates and other VRRP-compatible routers. Different FortiGate models can be added to the same VRRP domain. 

FortiOS supports IPv4 and IPv6 VRRP, so IPv4 and IPv6 VRRP virtual routers can be added to the same interface. FortiGates can quickly and easily integrate into a network that has already deployed VRRP. 

# Basic VRRP configuration

The most common VRRP application is to provide redundant default routers between an internal network and the internet. The default routers can be FortiGates or any routers that support VRRP. 

Two or more FortiGate interfaces or routers must be configured with the same virtual router ID and IP address so they can automatically join the same VRRP domain. Priorities must be assigned to each FortiGate interface or router in the VRRP domain. All of the routers in the VRRP domain should have different priorities. One FortiGate interface or router must have the highest priority to become the primary router. The other FortiGates or routers in the domain are assigned lower priorities and become backups. If the primary router fails, VRRP automatically fails over to the router in the domain with the next highest priority. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/630b566411c4816aecc1b80354479db949a3ae99b1e22a6545317e9557ee8ed0.jpg)


# To configure VRRP:

1. Add a virtual VRRP router to the internal interface of each FortiGate and/or router. This adds the FortiGates and routers to the same VRRP domain. 

2. Set the VRRP IP address of the domain to the internal network default gateway IP address. 

3. Set the priorities. 

See Adding IPv4 and IPv6 virtual routers to an interface on page 3765 Single-domain VRRP example on page 3772, and Multi-domain VRRP example on page 3773 for configuration examples. 

During normal operations, all traffic from the internal network to the internet passes through the primary VRRP router. The primary router also sends VRRP advertisement messages to the backup routers. A backup router will not attempt to become a primary router while receiving these messages. If the primary router fails, the backup router with the highest priority becomes the new primary router after a short delay. All packets sent to the default route are now sent to the new primary router. If the new primary router is a FortiGate, the network continues to benefit from FortiOS security features. If the new primary router is just a router, traffic continues to flow, but FortiOS security features are unavailable until the FortiGate is back online. 

If the backup router is a FortiGate, during a VRRP failover as the FortiGate begins operating as the new primary router, it will not have session information for all of the failed over in-progress sessions. So, it would normally not be able to forward in-progress session traffic. 

# Adding IPv4 and IPv6 virtual routers to an interface

This topic describes to how to add IPv4 and IPv6 virtual routers to an interface. VRRP can only be configured on physical or VLAN interfaces. VRRP cannot be configured on hardware switch interfaces where multiple physical interfaces are combined into a hardware switch interface. 

The hello timer for the VRRP dictates the rate at which VRRP advertisements are sent. With this enhanced control, you can ensure quick failover and high availability where necessary. 

In VRRF v3, when the adv-interval is set, the interval will be rounded up to the closest 10ms (or centiseconds). VRRP v3 advertisements will be sent out at that interval and advertised in the advertisement interval (Adver Int) field of the VRRF packet as the rounded up interval. 

In VRRF v2, when the adv-interval is set, the interval will be rounded up to the closet 10ms (or centiseconds). VRRP v2 advertisements will be sent out at that interval. However, when it advertises, the advertisement interval (Adver Int) field of the VRRF packet is rounded up to the nearest second. Therefore, if the adv-interval is set to 255ms, then the VRRP v2 advertisements will be sent out at an interval of 260ms and advertised within the VRRP v2 packet as 1sec. 

# IPv4 virtual router

In this example, an IPv4 VRRP router is added to port10 on the FortiGate. The VRRP virtual router has a virtual router ID of 200, uses IP address 10.31.101.200, and has a priority of 255. Since this is the highest priority in the configuration, this interface is configured to be the primary router of the VRRP domain. 

# To configure the interface settings:

```tcl
config system interface  
edit port10  
config vrrp  
edit 200  
set vrip 10.31.101.200  
set priority 255  
set adv-interval 250  
next  
end  
next 
```

# IPv6 virtual router

In this example, an IPv6 VRRP router is added to port20 on the FortiGate. The VRRP virtual router has a virtual router ID of 220, uses IP address 2001:db8:1::12, and has a priority of 255. Since this is the highest priority in the configuration, this interface is configured to be the primary router of the VRRP domain. 

# To configure the interface settings:

```txt
config system interface edit port20 config ipv6 
```

```tcl
set vrip6_link_local <IPv6_address>  
config vrrp6  
edit 220  
set vrip 2001:db8:1::12  
set priority 255  
set adv-interval 250  
next  
end  
end  
next 
```

# VRRP failover

VRRP routers in a VRRP domain periodically send VRRP advertisement messages to all routers in the domain to maintain one router as the primary router and the others as backup routers. The primary router has the highest priority. If the backup routers stop receiving these packets from the primary router, the backup router with the highest priority becomes the new primary router. 

The primary router stops sending VRRP advertisement messages if it fails or becomes disconnected. Up to two VRRP destination addresses can be configured to be monitored by the primary router. As a best practice, the destination addresses should be remote addresses. If the primary router is unable to connect to these destination addresses, it stops sending VRRP advertisement messages, and the backup router with the highest priority becomes the primary router. 

# To configure IPv4 VRRP with two destination addresses for monitoring:

```tcl
config system interface  
edit port14  
config vrrp  
edit 12  
set vrdst 10.10.10.20 10.20.20.10  
next  
end  
next 
```

# To configure IPv6 VRRP with one destination address for monitoring:

```txt
config system interface  
edit port23  
config ipv6  
config vrrp6  
edit 223  
set vrdst 2001:db8:1::12  
next  
end  
end 
```

```txt
next end 
```

# IPv4 VRRP active failover

The vrdst-priority option can be used to reduce IPv4 VRRP failover times. This option causes the primary router to actively signal to the backup routers when the primary router cannot reach its configured destination addresses. The primary router sends a lower priority for itself in the VRRP advertisement messages. The backup router with the highest priority becomes the new primary router and takes over traffic processing. 

In this example, the primary router is configured to have a priority of 255, so it should always become the primary router. The vrdst-priority is set to 10. If the primary router cannot connect to the 10.10.10.1 destination address, then the primary router informs the VRRP group that its priority is now 10. 

To set the priority of the virtual router when the destination address is unreachable: 

```tcl
config system interface  
edit port10  
config vrrp  
edit 12  
set vrip 10.31.101.200  
set priority 255  
set vrdst 10.10.10.1  
set vrdst-priority 10  
next  
end  
next 
```

# IPv4 VIP and IP pool failover

The proxy-arp option can be used to map VIPs and IP pool address ranges to each router's VMAC (virtual MAC). After failover, the IP or ranges configured in the VRRP settings are routed to the new primary router's VMAC. In this example, a single IP and an address range are added for proxy ARP. 

To configure the IP addresses for proxy ARP: 

```tcl
config system interface  
edit port5  
set vrrp-virtual-mac enable  
config vrrp  
edit 1  
config proxy-arp  
edit 1  
set ip 192.168.62.100-192.168.62.200  
next  
edit 2  
set ip 192.168.62.225  
next 
```

```txt
end   
next   
end   
next   
end 
```

# Changing the advertisement message interval

By default, VRRP advertisement messages are sent once every second. The frequency can be changed with the adv-interval option to change the frequency of sending these messages (1 - 255 seconds). 

The adv-interval also affects the period of time that a backup VRRP router waits before assuming the primary router has failed. The waiting period is three times the adv-interval. For example, if the advinterval is set to 5, then the backup router waits for up to 15 seconds to receive a VRRP advertisement from the current primary router before taking over the role as the primary router. 


To configure IPv4 VRRP to send advertisement messages every 10 seconds:


```txt
config system interface  
edit port14  
config vrrp  
edit 12  
set adv-interval 10  
next  
end  
next 
```


To configure IPv6 VRRP to send advertisement messages every 20 seconds:


```txt
config system interface  
edit port23  
config ipv6  
    config vrrp6  
    edit 223  
    set adv-interval 20  
    next  
    end  
    next  
end 
```

# Changing the VRRP startup time

The VRRP startup time is the time a backup or primary VRRP router waits before sending or receiving VRRP advertisements before potentially changing state (start-time in seconds, 1 - 255, default $= 3$ ). This timer is mainly visible when VRRP-monitored interfaces become up after previously been down. When this occurs, the device will wait for the time period before considering, and potentially changing its status. 

There are some instances when the advertisement messages might be delayed. For example, some switches with spanning tree enabled may delay some of the advertisement message packets. If backup 

routers are attempting to become primary routers even though the primary router has not failed, extend the start time to ensure that the backup routers wait long enough for the advertisement messages. 

# To configure the IPv4 VRRP startup time to 10 seconds:

```txt
config system interface  
edit port14  
config vrrp  
edit 12  
set start-time 10  
next  
end  
next 
```

# To configure the IPv6 VRRP startup time to 15 seconds:

```tcl
config system interface  
edit port23  
config ipv6  
config vrrp6  
edit 223  
set start-time 15  
next  
end  
next 
```

# VRRP groups

If VRRP routers are added to multiple interfaces of the same FortiGate, each router will be in a different VRRP domain. If one of the VRRP routers fails, it is useful if all of the VRRP routers added to the FortiGate also fail. 

VRRP can only check the routers' status in a single VRRP domain and cannot track the status of routers in other domains. For multiple VRRP domains on a single FortiGate, only one can switch to being a backup, and the others remain operating normally. Using VRRP groups resolves this issue. 

All the VRRP virtual routers on the FortiGate can be added to a VRRP group. If one of the virtual routers in a VRRP group switches to the backup, the VRRP group forces all members to switch to backups. All VRRP traffic being processed by the FortiGate fails over to other devices in the network. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/aa7ed6f1bedbab859c3f512b5245bd73bfbd988deaa674644fa3435d2dbc1653.jpg)


The status of the virtual routers in a VRRP group only changes when one or more of the virtual routers in the group changes status. A VRRP group should not be used to manually change the status of the virtual routers in the group. 


To configure two IPv4 VRRP routers in a VRRP group:


```txt
config system interface edit port10 config vrrp edit 200 set vrip 10.31.101.200 set priority 255 set vrgrp 10 next end next edit port20 config vrrp edit 100 set vrip 10.23.1.223 set priority 20 set vrgrp 10 next end next end 
```


To configure two IPv6 VRRP routers in a VRRP group:


```txt
config system interface edit port11 config ipv6 set vrip6_link_local <IPv6_address> config vrrp6 edit 220 set vrip 2001:db8:1::12 set priority 255 set vrgrp 90 next end end next edit port12 config ipv6 set vrip6_link_local <IPv6_address> config vrrp6 edit 220 set vrip 2001:db8:1::14 set priority 100 set vrgrp 90 next end end next end 
```

# VRRP virtual MACs

The VRRP virtual MAC address (or virtual router MAC address) is a shared MAC address adopted by the primary router. If the primary router fails, the same virtual MAC address is picked up by the new primary router, allowing all devices on the network to transparently connect to the default route using the same virtual MAC address. This feature must be enabled on all members in a VRRP domain. 

Each VRRP router has its own virtual MAC address. The last part octet is based on the VRRP router ID using the following format: 

```txt
00-00-5E-00-01-<VRID(hex> 
```

Where <VRID_hex> is the VRRP router ID in hexadecimal format in internet standard bit-order. For more information about virtual MAC formatting, see RFC 3768. 

For example: 

l If the VRRP router ID is 10, then the virtual MAC is 00-00-5E-00-01-0a. 

l If the VRRP router ID is 200, then the virtual MAC is 00-00-5E-00-01-c8. 

If the VRRP virtual MAC address feature is disabled (the default setting), the VRRP domain uses the MAC address of the primary router. On a FortiGate VRRP virtual router, this is the MAC address of the FortiGate interface that the VRRP router is added to. If the primary fails, when the new primary takes over, it sends gratuitous ARPs to associate the VRRP router IP address with the MAC address of the new primary (or the FortiGate interface that became the new primary). 

When a VRRP virtual MAC address is enabled, the new primary uses the same MAC address as the old primary. 

Since devices on the LAN do not have to learn a new MAC address for a new VRRP router in the event of a failover, this feature can improve network efficiency, especially in large and complex networks. 

# To enable virtual MAC addresses in IPv4 VRRP:

```txt
config system interface edit <name> set vrrp-virtual-mac enable next end 
```

# To enable virtual MAC addresses in IPv6 VRRP:

```txt
config system interface edit <name> config ipv6 set vrrp-virtual-mac6 enable end next   
end 
```

# Preempt mode

When preempt mode is enabled (the default setting), a higher priority backup router can preempt a lower priority primary router. This can happen if the primary router fails, the backup router becomes the primary router, and the failed primary router restarts. Since the restarted router has a higher priority, if preempt mode is enabled, the restarted router replaces the current primary router becoming the new primary router. If preempt mode is disabled, a restarted router that has a higher priority would not take over as the primary router. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/ceaad0f6d6f68d64f71880f30af344dcca4a24fe6b822f17c5d5752d51fdb0fe.jpg)


Based on RFC 3768 Section 5.3.4, "The priority value for the VRRP router that owns the IP address(es) associated with the virtual router MUST be 255 (decimal). VRRP routers backing up a virtual router MUST use priority values between 1-254 (decimal)." 

Therefore, in cases where preempt mode is disabled, but the priority is set to 255, the restarted unit will take over as the primary router. 

# To configure preempt mode in IPv4 VRRP:

```txt
config system interface edit <name> config vrrp edit <vrid> set preempt {enable | disable} next end next end 
```

# To configure preempt mode in IPv6 VRRP:

```txt
config system interface  
edit <name>  
    config ipv6  
    config vrrp6  
    edit <vrid>  
        set preempt {enable | disable}  
    next  
    end  
    end  
    next  
end 
```

# Single-domain VRRP example

This example consists of a VRRP domain with two FortiGates that connect an internal network to the internet. The FortiGate port2 interfaces connect to the internal network, and a VRRP virtual router is added to each port2 interface with VRRP virtual MAC addresses enabled. The internal network default route is 

10.31.101.120. Each FortiGate port2 interface has an IP address that is different from the virtual router IP address. Since vrrp-virtual-mac is enabled, upon failover, the new primary VRRP router will use the same VMAC as the previous router. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/c651f63bb29aac95a12f362241d89b6062a68cf63ebcc13194ab0cc6a7fbda62.jpg)


# To configure the primary FortiGate:

```txt
config system interface  
edit port2  
set vrrp-virtual-mac enable  
config vrrp  
edit 5  
set vrip 10.31.101.120  
set priority 255  
next  
end  
next 
```

# To configure the backup FortiGate:

```tcl
config system interface  
edit port2  
set vrrp-virtual-mac enable  
config vrrp  
edit 5  
set vrip 10.31.101.120  
set priority 50  
next  
end  
next 
```

# Multi-domain VRRP example

This example consists of two VRRP domains, and both FortiGates participate in the domains that connect an internal network to the internet. One FortiGate is the primary router of one domain and the other FortiGate is the primary router of the other domain. The network distributes traffic between two different default routes (10.31.101.120 and 10.31.101.130). One VRRP domain is configured with one of the default route IP addresses and the other VRRP domain gets the other default route IP address. During normal operation, both FortiGates process traffic, and the VRRP domains are used to load balance the traffic between the two FortiGates. 

If one of the FortiGates fails, the remaining FortiGate becomes the primary router of both VRRP domains. The network sends all traffic for both default routes to this FortiGate. The result is a configuration that (under normal operational load) balances traffic between two FortiGates, but if one of the FortiGates fails, all traffic fails over to the FortiGate that is still operating. 

VRRP virtual MAC address are enabled on both FortiGates' port2 interfaces so that the VRRP domains use their VRRP virtual MAC addresses. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/3b33cd51903bdcea3a4e89599d30c1ee441dfda4a83270a41e6871e528400b9d.jpg)


<table><tr><td rowspan="2">Device</td><td colspan="3">VRRP primary</td><td colspan="3">VRRP backup</td></tr><tr><td>Virtual router IP</td><td>ID</td><td>Priority</td><td>Virtual router IP</td><td>ID</td><td>Priority</td></tr><tr><td>FortiGate A</td><td>10.31.101.120</td><td>50</td><td>255</td><td>10.31.101.130</td><td>100</td><td>50</td></tr><tr><td>FortiGate B</td><td>10.31.101.130</td><td>100</td><td>255</td><td>10.31.101.120</td><td>50</td><td>50</td></tr></table>


To configure FortiGate A:


```tcl
config system interface  
edit port2  
set vrrp-virtual-mac enable  
config vrrp  
edit 50  
set vrip 10.31.101.120  
set priority 255  
next  
edit 100  
set vrip 10.31.101.130  
set priority 50  
next  
end  
next 
```


To configure FortiGate B:


```tcl
config system interface  
edit port2  
set vrrp-virtual-mac enable  
config vrrp  
edit 50  
set vrip 10.31.101.120  
set priority 50  
next  
edit 100 
```

```batch
set vrip 10.31.101.130 set priority 255 next end next end 
```

# VRRP on EMAC-VLAN interfaces

Virtual Router Redundancy Protocol (VRRP) can be configured on EMAC-VLAN interfaces. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/f04e96223d5fb50ef3224b1417c53bd92a9de33c7581b24132813c5a0371f996.jpg)


# To configure the interfaces:

1. Configure FortiGate A: 

```txt
config system interface  
edit "emacs"  
set vdom "root"  
set ip 172.16.209.1 255.255.255.0  
set allowaccess ping https ssh snmp http telnet fgfm  
set typeemacs-vlan  
set vrrp-virtual-mac enable  
config vrrp  
edit 1  
set vrip 172.16.209.111  
set priority 200  
next  
end  
set snmp-index 61  
set interface "port1"  
next  
end 
```

2. Configure FortiGate B: 

```tcl
config system interface  
edit "emacs"  
set vdom "root"  
set ip 172.16.209.2 255.255.255.0  
set allowaccess ping https ssh snmp http telnet fgfm  
set type emacs-vlan  
set vrrp-virtual-mac enable  
config vrrp 
```

```batch
edit 1 set vrip 172.16.209.111 set priority 222 next end set snmp-index 32 set interface "port1" next end 
```

# Check the VRRP information on the FortiGates:

Because FortiGate B has a higher priority, it is the primary device and FortiGate A is the backup. 

# 1. FortiGate A:

```txt
get router info vrrp   
Interface: emac, primary IP address: 172.16.209.1 UseVMAC: 1, SoftSw: 0, EmacVlan: 1 BrPortIdx: 0, Promiscount: 0 HA mode: primary (0:0:1) VRRP master number: 0 VRID: 1 verion: 2 vrip: 172.16.209.111, priority: 200 (200,0), state: BACKUP adv_interval: 1, preempt: 1, ignore_dft: 0 start_time: 3 master_adv_interval: 100, accept: 1 vrmac: 00:00:5e:00:01:01 vrdst: vrgrp: 0 
```

# 2. FortiGate B:

```txt
get router info vrrp   
Interface: emac, primary IP address: 172.16.209.2 UseVMAC: 1, SoftSW: 0, EmacVlan: 1 BrPortIdx: 0, Promiscount: 1 HA mode: primary (0:0:1) VRRP master number: 1 VRID: 1 verion: 2 vrip: 172.16.209.111, priority: 222 (222,0), state: PRIMARY adv_interval: 1, preempt: 1, ignore_dft: 0 start_time: 3 master_adv_interval: 100, accept: 1 vrmac: 00:00:5e:00:01:01 vrdst: vrgrp: 0 
```

# Ignore VRRP default route

Administrators can choose to exclude the default route from the calculation of available routes to the IPv6 VRRP destination, to better manage and control the VRRP states. Previously, the VRRP state would be Primary as long as any route, including the default route, could reach the IPv6 VRRP destination. 

```txt
config system interface edit <name> config ipv6 
```

```txt
config vrrp6 edit <id> set ignore-default-route {enable | disable} next end end next end 
```

# Command

# Description

```css
ignore-default-route {enable | disable} 
```

Set the default route to be ignored: 

l enable: Ignore the default route when checking the VRRP destination. 

l disable: Include the default route when checking the VRRP destination (default). 

# Example

In this example, the IPv6 VRRP destination (vrdst6) is set with an IPv6 address of 2000:172:22:20::22, and ignore-default-route is enabled for the destination. As long as non-default routes exist to the VRRP destination, the VRRP state is Primary. When only the default route to the VRRP destination exists, the VRRP state changes to Backup. 

# To ignore the default route when checking the IPv6 VRRP destination:

1. Enable the default route to be ignored for IPv6 VRRP. 

The IPv6 VRRP destination (vrdst6) is set with an IPv6 address of 2000:172:22:20::22, and ignoredefault-route is enabled for the destination. 

```tcl
config system interface  
edit "port2"  
config ipv6  
set vrrp-virtual-mac6 enable  
set vrip6_link_local fe80::926c:acff:2222:2222  
config vrrp6  
edit 100  
set vgrp 100  
set vrip6 2000:10:1:100::222  
set priority 200  
set vrdst6 2000:172:22:20::22  
set ignore-default-route enable  
next  
end  
end  
next 
```

2. Check the route for IPv6 VRRP destination. 

The routing table shows an active route through port1 to the IPv6 VRRP destination of 2000:172:22:20::22. The active route is not a default route. 

```txt
get router info6 routing-table 2000:172:22:20::22   
Routing entry for 2000:172:22:20::/80 Known via "static",distance 10,metric 0 Last update 00:00:15 ago via 2000:172:16:200::55, port1 
```

3. Check VRRP group information for IPv6. 

The VRRP state is Primary because non-default routes to the IPv6 VRRP destination exist as shown in the previous step. 

```txt
get router info6 vrrp   
Interface: port2, primary IPv6 address: 2000:10:1:100::1   
link-local IPv6 address: fe80::96f3:92ff:fe15:1ecd   
Virtual link-local IPv6 address: fe80::926c:acff:2222:2222 UseVMAC: 1, SoftSW: 0, EmacVlan: 0 BrPortIdx: 0, PromiscCount: 1 HA mode: primary (0:0:1) VRT primary count: 1 VRID: 100 version: 3 vrip: 2000:10:1:100::222, priority: 200, state: PRIMARY adv_interval: 1, preempt: 1, ignore_dft: 0, start_time: 3 primary_adv_interval: 100, accept: 1 vrmac: 00:00:5e:00:02:64 vrdst: 2000:172:22:20::22 vrgrp: 100 
```

4. Delete the non-default routes to the IPv6 VRRP destination (vrdst6), and check the routes again. The routing table shows only the default route (::/0) is available to the IPv6 VRRP destination of 2000:172:22:20::22. 

```txt
get router info6 routing-table 2000:172:22:20::22   
Routing entry for ::/0 Known via "static",distance 10,metric 0,best Last update 02:02:09 ago \*via 2000:172:16:200::254，port1 
```

5. Check VRRP group information for IPv6. 

The VRRP state is Backup because only the default route is available to the IPv6 VRRP destination as shown in the previous step. 

```txt
get router info6 vrrp   
Interface: port2, primary IPv6 address: 2000:10:1:100::1   
link-local IPv6 address: fe80::96f3:92ff:fe15:1ecd   
Virtual link-local IPv6 address: fe80::926c:acff:2222:2222 UseVMAC: 1, SoftSW: 0,EmacVlan: 0 BrPortIdx: 0, Promiscount: 0 HA mode: primary (0:0:1) VRT primary count: 0 VRID: 100 version: 3 vrip: 2000:10:1:100::222, priority: 0, state: BACKUP adv_interval: 1, preempt: 1, ignore_dft: 1, start_time: 3 but 
```

```txt
primary_adv_interval: 100, accept: 1  
vmac: 00:00:5e:00:02:64  
vrdst: 2000:172:22:20::22  
vrgrp: 100 
```

# Session failover

Session failover means that after the primary unit fails, communications sessions resume on the new primary unit with minimal or no interruption. Two categories of sessions need to be resumed after a failover: 

l Sessions passing through the cluster 

l Sessions terminated by the cluster 

Session failover (also called session-pickup) is not enabled by default for FortiGate. See Session pickup on page 3779 for more information 

Using the session-sync-dev option, you can select one or more FortiGate interfaces to use for synchronizing sessions as required for session pickup. See Improving session sync performance on page 3785 for more information. 

After a failover the new primary unit recognizes open sessions that were being handled by the cluster. The sessions continue to be processed by the new primary unit and are handled according to their last known state. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/90286c7110b30db968dddc5cba5482c3d6f60aa34fd8ce7776a15db60778fd41.jpg)


Session-pickup has some limitations. For example, session failover is not supported for sessions being scanned by proxy-based security profiles. Session failover is supported for sessions being scanned by flow-based security profiles; however, flow-based sessions that fail over are not inspected after they fail over. For more limitations, see Pass-through sessions on page 3781. 

Sessions terminated by the cluster do not failover and have to be restarted. There are some exceptions though, particularly for IPsec and Agentless VPN. For more information, see Terminated sessions on page 3783. 

# Session pickup

When session-pickup is enabled, the FGCP synchronizes the primary unit's TCP session table to all cluster units. As soon as a new TCP session is added to the primary unit’s session table, that session is synchronized to all cluster units. This synchronization happens as quickly as possible to ensure the session tables remain synchronized. 

If the primary unit fails, the new primary unit uses its synchronized session table to resume all TCP sessions that were being processed by the former primary unit, resulting in only minimal interruption. Under ideal conditions, all TCP sessions should be resumed. However, this is not guaranteed, and under less than ideal conditions, some TCP sessions may need to be restarted. 

# To enable session pickup in the GUI:

1. Go to System $> H A$ . 

2. Select the Primary FortiGate and click Edit. 

3. Under Cluster Settings, enable Session pickup. 

4. Click OK to save the setting. 

# To enable session pickup in the CLI:

```txt
config system ha
set session-pickup enable
end 
```

# Enabling UDP, ICMP and broadcast packet session failover

By default, the FGCP does not maintain a session table for UDP, ICMP, or broadcast packets, even when session pickup is enabled. This means that the cluster does not specifically support the failover of these types of packets. However, it is possible to enable session pickup for UDP and ICMP packets. To do this, you must first enable session pickup for TCP sessions. After that, you can enable session pickup for connectionless sessions: 

```txt
config system ha
    set session-pickup enable
    set session-pickup-connectionless enable
end 
```

This configuration causes the cluster units to synchronize UDP and ICMP session tables and if a failover occurs UDP and ICMP sessions are maintained. 

# Enabling multicast session failover

HA supports IPv4 multicast route and session failover to ensure minimal interruption to multicast traffic. To adjust how often to synchronize the multicast routes to the secondary unit, use the following command to change the multicast TTL timer. The recommended setting to support multicast session failover is 120 seconds (2 minutes). The default setting is 600 seconds (10 minutes). 

```txt
config system ha set multicast-ttl 120 end 
```

The multicast TTL timer controls how long to keep synchronized multicast routes on the backup unit, ensuring they are present on the backup unit when it becomes the new primary unit after a failover. If you set the multicast TTL lower, the multicast routes on the backup unit are refreshed more often, and are therefore more likely to be accurate. However reducing this time causes route synchronization to happen more often, which could affect performance. 

IPv4 multicast route and session failover can be supported in multicast-forwarding mode or multicastrouting mode. 

# Disabling session pickup

If you leave session pickup disabled, the cluster doesn’t track sessions, and active sessions must be restarted or resumed after a failover. This is usually handled by TCP/IP communications. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/cec5fcca9ca018bfdb60e06c1fb2143e6764a3dbc38d9ae4468bde73054856ed.jpg)


The session-pickup setting does not affect session failover for sessions terminated by the cluster. 

Disabling session pickup can reduce CPU and network bandwidth usage, especially if your cluster is mainly used for unsynchronized traffic. However, if session pickup is not enabled, sessions won’t resume after a failover, causing a brief interruption. Most protocols can restart sessions with minimal data loss. For instance, web users can refresh their browsers to resume browsing, but large file downloads may need to be restarted. Some protocols may require manual session restarts, like FTP file downloads. 

# Pass-through sessions

This section contains information about session failover for communication sessions passing through the cluster. In general, if session pickup is enabled, session failover is supported for most TCP traffic. 

<table><tr><td>Protocol</td><td>Session failover</td></tr><tr><td>Most TCP sessions</td><td>Supported if session-pickup is enabled. See TCP session failover on page 3782 for more information.</td></tr><tr><td>Multicast sessions</td><td>Supported if multicast session-pickup is enabled. See Enabling multicast session failover on page 3780 for more information.</td></tr><tr><td>IPv6, NAT64, and NAT66</td><td>Supported if session-pickup is enabled.</td></tr><tr><td>Proxy-based security profile sessions</td><td>Not Supported; sessions have to be restarted.Proxy-based features require the FortiGate to maintain very large amounts of internal state information for each session. The FGCP does not synchronize this internal state information. As a result, proxy-based sessions are not failed over. Active-active clusters can resume some of these sessions after a failover. See Resume active-active HA subordinate units sessions after failover on page 3783 for more information.</td></tr><tr><td>Flow-based security profile sessions</td><td>Supported if session-pickup is enabled; however, internal state information is not synchronized so flow-based sessions that fail over are not inspected after they fail over.If both flow-based and proxy-based security profile features are applied to a TCP session, that session will not resume after a failover.</td></tr><tr><td>UDP, ICMP, or broadcast sessions</td><td>Supported if connectionless session-pickup is enabled. See Enabling UDP, ICMP and broadcast packet session failover on page 3780 for more information.</td></tr><tr><td>GPRS Tunneling Protocol (GTP)</td><td>Supported with limitations. See FortiOS Carrier GTP session failover on page 3782 for more information.</td></tr><tr><td>SIP</td><td>Supported for active-passive HA only. See SIP session failover on page 3782 for more information.</td></tr><tr><td>SIMPLE or SCCP signal session</td><td>Not supported; sessions have to be restarted.</td></tr><tr><td>SSL offloading and HTTP multiplexing</td><td>Not supported; sessions have to be restarted. See SSL offloading and HTTP multiplexing session failover on page 3783 for more information.</td></tr></table>

# TCP session failover

TCP sessions that are not being processed by security profile features resume after a failover even if these sessions are accepted by security policies with security profiles. Only TCP sessions that are actually being processed by these security profile features do not resume after a failover. 

l TCP sessions that are not virus scanned, web filtered, spam filtered, content archived, or are not SIP, SIMPLE, or SCCP signal traffic resume after a failover, even if they are accepted by a security policy with security profile options enabled. For example, SNMP TCP sessions through the FortiGate resume after a failover because FortiOS does not apply any security profile options to SNMP sessions. 

l TCP sessions for a protocol for which security profile features have not been enabled resume after a failover even if they are accepted by a security policy with security profile features enabled. For example, if you have not enabled any antivirus or content archiving settings for FTP, FTP sessions resume after a failover. 

# SIP session failover

If session pickup is enabled, the FGCP supports SIP session failover (also called stateful failover) for active passive HA. 

SIP session failover replicates SIP states to all cluster units. If an HA failover occurs, all in-progress SIP calls (setup complete) and their RTP flows are maintained and the calls will continue after the failover with minimal or no interruption. 

SIP calls being set up at the time of a failover may lose signaling messages. In most cases the SIP clients and servers should use message retransmission to complete the call setup after the failover has completed. As a result, SIP users may experience a delay if their calls are being set up when an HA a failover occurs. But in most cases the call setup should be able to continue after the failover. 

# FortiOS Carrier GTP session failover

FortiOS Carrier HA supports GTP session failover. Once the GTP tunnel setup is completed, the primary unit synchronizes the GTP tunnel state across all cluster units. Although HA does not synchronize UDP sessions used by GTP, the new primary unit retains the GTP tunnel state information after a failover. This allows GTP UDP sessions using the same tunnel to continue to flow, albeit with certain limitations. 

The limitation on packets continuing to flow is that there has to be a security policy to accept the packets. For example, if the FortiOS Carrier unit has an internal to external security policy, GTP UDP sessions using an established tunnel that are received by the internal interface are accepted by the security policy and can continue to flow. However, GTP UDP packets for an established tunnel that are received at the external interface cannot flow until packets from the same tunnel are received at the internal interface. 

If you have bi-directional policies that accept GTP UDP sessions then traffic in either direction that uses an established tunnel can continue to flow after a failover without interruption. 

# SSL offloading and HTTP multiplexing session failover

SSL offloading and HTTP multiplexing requires the FortiGate to maintain very large amounts of internal state information for each session. Sessions accepted by security policies containing virtual IPs or virtual servers with SSL offloading or HTTP multiplexing enabled do not resume after a failover. 

# Resume active-active HA subordinate units sessions after failover

In an active-active cluster, subordinate units process sessions. After a failover, all cluster units that are still operating may be able to continue processing the sessions that they were processing before the failover. These sessions are maintained because after the failover the new primary unit uses the HA session table to continue to send session packets to the cluster units that were processing the sessions before the failover. Cluster units maintain their own information about the sessions that they are processing and this information is not affected by the failover. In this way, the cluster units that are still operating can continue processing their own sessions without loss of data. 

The cluster keeps processing as many sessions as it can. But some sessions can be lost. Depending on what caused the failover, sessions can be lost in the following ways: 

l A cluster unit (subordinate unit) fails. All sessions that were being processed by that cluster unit are lost. 

l A link failure occurs. All sessions that were being processed through the network interface that failed are lost. 

# Terminated sessions

This section contains information about session failover for communication sessions terminated by the cluster. Sessions terminated by the cluster include management sessions as well as IPsec and Agentless VPN, WAN Optimization and so on between the cluster and a client. 

In general, most sessions terminated by the cluster have to be restarted after a failover. There are some exceptions though. For example, the FGCP provides failover for IPsec and Agentless VPN sessions terminated by the cluster. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/e2ccbe46c4521c639c5ca527bd331ca493457dcc58f69da86b8a028bdded261b.jpg)


The session pickup setting does not affect session failover for sessions terminated by the cluster. Also other cluster settings such as active-active or active-passive mode do not affect session failover for sessions terminated by the cluster. 

<table><tr><td>Protocol</td><td>Session failover</td></tr><tr><td>Administrative or management connections such as connecting to the GUI or CLI, SNMP, syslog, communication with FortiManager, FortiAnalyzer and so on</td><td>Not supported, sessions have to be restarted.</td></tr><tr><td>Explicit web proxy, WCCP, WAN Optimization and Web Caching</td><td>Not supported, sessions have to be restarted. See Explicit web proxy, explicit FTP proxy, WCCP, WAN optimization and Web Caching session failover on page 3784 for more information.</td></tr><tr><td>IPsec VPN tunnels terminating at the FortiGate</td><td>Supported. Security associations (SAs) and related IPsec VPN tunnel data is synchronized to cluster members. See IPsec VPN SA sync on page 3784 for more information.</td></tr><tr><td>Agentless VPN tunnels terminating at the FortiGate</td><td>Partially supported. Sessions are not synchronized and have to be restarted. Authentication failover and cookie failover are supported for Agentless VPN sessions. See Agentless VPN authentication failover on page 3785 for more information.</td></tr><tr><td>PPTP and L2TP VPN terminating at the FortiGate</td><td>Not supported; sessions have to be restarted. See PPTP and L2TP VPN sessions on page 3785 for more information.</td></tr></table>

# Explicit web proxy, explicit FTP proxy, WCCP, WAN optimization and Web Caching session failover

Explicit web proxy, explicit FTP proxy, WCCP, WAN optimization and web caching sessions all require the FortiGate to maintain very large amounts of internal state information for each session. This information is not maintained and these sessions do not resume after a failover. 

The active-passive HA clustering is recommended for WAN optimization. All WAN optimization sessions are processed by the primary unit only. Even if the cluster is operating in active-active mode, HA does not loadbalance WAN optimization sessions. 

Web cache and byte cache databases are only stored on the primary unit. These databases are not synchronized to the cluster. So, after a failover, the new primary unit must rebuild its web and byte caches. The new primary unit cannot connect to a SAS partition that the failed primary unit used. 

Rebuilding the byte caches can happen relatively quickly because the new primary unit gets byte cache data from the other FortiGates that it is participating with in WAN optimization tunnels. 

# IPsec VPN SA sync

The FGCP synchronizes IPsec SAs between cluster members so that if a failover occurs, the cluster can resume IPsec sessions without having to establish new SAs. The result is improved failover performance because IPsec sessions are not interrupted to establish new SAs. Also, establishing a large number of SAs can reduce cluster performance. 

# Agentless VPN authentication failover

Authentication failover is supported for Agentless VPN sessions. This means that after a failover, Agentless VPN sessions can re-establish the Agentless VPN session between the Agentless VPN client and the FortiGate without having to authenticate again. 

All sessions inside the Agentless VPN tunnel that were running before the failover are stopped and have to be restarted. For example, file transfers that were in progress would have to be restarted. As well, any communication sessions with resources behind the FortiGate that are started by an Agentless VPN session have to be restarted. 

To support Agentless VPN cookie failover, when an Agentless VPN session starts, the FGCP distributes the cookie created to identify the Agentless VPN session to all cluster units. 

# PPTP and L2TP VPN sessions

PPTP and L2TP VPNs are supported in HA mode. For a cluster you can configure PPTP and L2TP settings and you can also add security policies to allow PPTP and L2TP pass through. However, the FGCP does not provide session failover for PPTP or L2TP. After a failover, all active PPTP and L2TP sessions are lost and must be restarted. 

# Improving session sync performance

Two HA configuration options are available to reduce the performance impact of enabling session-pickup: 

l Reducing the number of sessions that are synchronized. 

l Using more FortiGate interfaces for session synchronization. 

# Reducing the number of sessions that are synchronized

When session pickup is enabled, new sessions are synced across cluster units. To reduce the number of synced sessions, enable the session-pickup-delay option, which only syncs sessions active for more than 30 seconds. This can reduce syncs for clusters with many short sessions, like HTTP traffic. 

Use the following commands to enable a 30-second delay: 

```txt
config system ha
set session-pickup-delay enable
end 
```

This may result in more sessions not resuming after a failover, but most short sessions can restart with minor interruption. 

# Using multiple FortiGate interfaces for session synchronization

The session-sync-dev option allows you to choose one or more FortiGate interfaces for session synchronization, which is necessary for session pickup. Typically, session synchronization takes place over the HA heartbeat link. However, with this HA option, only the chosen interfaces are used for session synchronization, not the HA heartbeat link. If multiple interfaces are selected, the session synchronization traffic is load balanced among the selected interfaces. 

Shifting session synchronization away from the HA heartbeat interface can reduce the bandwidth needed for HA heartbeat traffic, potentially enhancing the cluster’s efficiency and performance. This is particularly true if the cluster is synchronizing a large volume of sessions. Load balancing session synchronization across multiple interfaces can further boost performance and efficiency when dealing with a large number of sessions. 

# To perform cluster session synchronization using the port10 and port12 interfaces:

```txt
config system ha set session-sync-dev port10 port12 end 
```

The interfaces chosen for session synchronization must be interconnected, either directly with the appropriate cable (if the cluster only contains two units) or through switches. If one of the interfaces becomes disconnected the cluster uses the remaining interfaces for session synchronization. If all of the session synchronization interfaces become disconnected, session synchronization reverts back to using the HA heartbeat link. All session synchronization traffic is between the primary unit and each subordinate unit. 

Since large amounts of session synchronization traffic can increase network congestion, it is recommended to isolate this traffic from your network by using dedicated connections. 

# SNMP

SNMP enables you to monitor hardware on your network. You can configure the hardware, such as the FortiGate SNMP agent, to report system information and send traps (alarms or event messages) to SNMP managers. SNMP traps alert you to events that happen, such as when a log disk is full or a virus is detected. 

The FortiGate SNMP implementation is read-only. SNMP v1/v2c and v3 compliant SNMP managers have read-only access to FortiGate system information through queries, and can receive trap messages from the FortiGate unit. See SNMP Overview for more information. 

l Basic configuration on page 3786 

l MIB files on page 3790 

l Access control for SNMP on page 3791 

l Important SNMP traps on page 3793 

l SNMP traps and automation-stitch notifications for DIO module on page 3796 

l SNMP examples on page 3799 

# Basic configuration

SNMP configuration has four steps that should be configured in order: 

1. Configure interface access 

Before a remote SNMP manager can connect to the FortiGate SNMP agent, you must configure one or more FortiGate interfaces to accept SNMP connections. 

# 2. Configure the SNMP agent

The SNMP agent sends SNMP traps originating on the FortiGate to an external monitoring SNMP manager defined in an SNMP community. The SNMP manager can monitor the FortiGate system to determine if it is operating properly or if any critical events are occurring. 

The description, location, and contact information for this FortiGate system will be part of the information that the SNMP manager receives. This information is useful if the SNMP manager is monitoring many devices, and enables faster responses when the FortiGate system requires attention. 

# 3. Configure SNMP v1/v2c communities

An SNMP community is a grouping of equipment for network administration purposes. A single device can belong to multiple communities. It is not mandatory if SNMP v3 is configured. 

You must add an SNMP community to the FortiGate so that the SNMP manager can receive traps and system information. Up to three communities can be added. 

# 4. Configure SNMP v3 users

Authentication is used to ensure the identity of users. Privacy allows for the encryption of SNMP v3 messages to ensure the confidentiality of data. These protocols provide a higher level of security than is available in SNMP v1/v2c, which use community strings for security. Both authentication and privacy are optional. 

# To configure SNMP in the GUI:

# 1. Configure interface access:

a. Go to Network $>$ Interfaces and edit an interface. 

b. In the Administrative Access options, enable SNMP. 

c. Click OK. 

# 2. Configure the SNMP agent:

a. Go to System $>$ SNMP. 

b. Enable SNMP Agent and configure the following: 

<table><tr><td>Description</td><td>A description of the agent.</td></tr><tr><td>Location</td><td>The location of the FortiGate.</td></tr><tr><td>Contact Info</td><td>A contact or administrator for the SNMP agent or FortiGate.</td></tr></table>

# c. Click Apply.

# 3. Configure an SNMP v1/v2c community:

a. Go to System $>$ SNMP. 

b. In the SNMP v1/v2c table, click Create New. 

c. Configure the following: 

<table><tr><td>Community Name</td><td>The name of the community.</td></tr><tr><td>Hosts</td><td>Enter the IP Address and select the Host Type for each SNMP manager.</td></tr><tr><td>Queries</td><td>Enable or disable v1 and v2c queries, then enter the port numbers that the SNMP managers in this community use for them.</td></tr></table>

Traps Enable or disable v1 and v2c traps, then enter the local and remote port numbers that the SNMP managers in this community use for them. 

SNMP Events Enable or disable the events that activate traps in this community. 

d. Click OK. 

4. Configure an SNMP v3 user: 

a. Go to System $>$ SNMP. 

b. In the SNMP v3 table, click Create New. 

c. Configure the following: 

<table><tr><td>User Name</td><td>The name of the user.</td></tr><tr><td>Security Level</td><td>Configure the security level:
• No Authentication: No authentication or encryption.
• Authentication: Select the authentication algorithm and password.
• Authentication and Private: Select both the authentication and encryption algorithms and password.</td></tr><tr><td>Hosts</td><td>The IP Address for each SNMP manager.</td></tr><tr><td>Queries</td><td>Enable or disable queries, then enter the port number that the SNMP managers use for them.</td></tr><tr><td>Traps</td><td>Enable or disable traps, then enter the local and remote port numbers that the SNMP managers use for them</td></tr><tr><td>SNMP Events</td><td>Enable or disable the events that activate traps.</td></tr></table>

d. Click OK. 

# To configure SNMP in the CLI:

1. Configure the Interface access: 

```txt
config system interface  
edit <interface>  
    append allowaccess snmp  
    config ipv6  
    append ip6-allowaccess snmp  
    end  
    next  
end 
```

2. Configure the SNMP agent: 

```txt
config system snmp sysinfo  
set status enable  
set description <string>  
set contact-info <string> 
```

```txt
set location <string> end 
```

3. Configure an SNMP v1/v2c community: 

```tcl
config system snmp community  
edit <id>  
set name <string>  
set status {enable | disable}  
config hosts  
edit <host_id>  
    set interface-select-method {auto | sdwan | specify}  
    set ip <ip/mask>  
    set source-ip <class_ip>  
    set ha-direct {enable | disable}  
    set host-type {any | query | trap}  
    next  
end  
set query-v1-port <port_number>  
set query-v1-status {enable | disable}  
set query-v2c-port <port_number>  
set query-v2c-status {enable | disable}  
set trap-v1-lport <port_number>  
set trap-v1-rport <port_number>  
set trap-v1-status {enable | disable}  
set trap-v2c-lport <port_number>  
set trap-v2c-rport <port_number>  
set trap-v2c-status {enable | disable}  
set events <events>  
next  
end 
```

4. Configure an SNMP v3 user: 

```tcl
config system snmp user  
edit <user>  
set status {enable | disable}  
set trap-status {enable | disable}  
set trap-lport <port_number>  
set trap-rport <port_number>  
set queries {enable | disable}  
set query-port <port_number>  
set notify-hosts <class_ip> ... <class_ip>  
set source-ip <class_ip>  
set ha-direct {enable | disable}  
set interface-select-method {auto | sdwan | specify}  
set events <events>  
set security-level {no-auth-no-priv | auth-no-priv | auth-priv}  
set auth-proto {md5 | sha | sha224 | sha256 | sha384 | sha512}  
set auth-pwd <password>  
set priv-proto {aes | des | aes256 | aes256cisco}  
set priv-pwd <password> 
```

next end 

See SNMP examples on page 3799 for sample configurations. 

# MIB files

The FortiGate SNMP agent supports Fortinet proprietary MIBs, as well as the parts of RFC 2665 and RFC 1213 that apply to FortiGate unit configuration. 

Your SNMP manager may already include standard and private MIBs in a compiled database that is ready to use. You must add the Fortinet proprietary MIBs to this database to have access to Fortinet specific information. 

<table><tr><td>MIB file or RFC</td><td>Description</td></tr><tr><td>FORTINET-CORE-MIB.mib</td><td>The Fortinet core MIB includes all system configuration and trap information that is common to all Fortinet products. Your SNMP manager requires this information to monitor Fortinet device settings and receive traps from the FortiGate SNMP agent.</td></tr><tr><td>FORTINET-FORTIGATE-MIB.mib</td><td>The FortiGate MIB includes all system configuration information and trap information that is specific to FortiGate units. Your SNMP manager requires this information to monitor FortiGate settings and receive traps from the FortiGate SNMP agent.</td></tr><tr><td>RFC-1213 (MIB II)</td><td>The FortiGate SNMP agent supports MIB II groups with the following exceptions: 
• No support for the EGP group from MIB II (RFC 1213, section 3.11 and 6.10). 
• Protocol statistics returned for MIB II groups (IP/ICMP/TCP/UDP/etc.) do not accurately capture all Fortinet traffic activity. More accurate information can be obtained from the information reported by the Fortinet MIB.</td></tr><tr><td>RFC-2665 (Ethernet-like MIB)</td><td>The FortiGate SNMP agent supports Ethernet-like MIB information. FortiGate SNMP does not support for the dot3Tests and dot3Errors groups.</td></tr></table>

# To download the MIB files:

1. Go to System $>$ SNMP. 

2. Click Download FortiGate MIB File and save the file to the management computer. 

3. Click Download Fortinet Core MIB File and save the file to the management computer. 

# Access control for SNMP

Administrators can provide access control to SNMP users and communities based on restricting a MIB view to specific OID subtrees. They can also define access based on the VDOM. This allows multi-tenant 

FortiGate deployments to provide restricted access per VDOM. 

l MIB view access control allows the SNMP clients to query specific OIDs that are filtered by the MIB view settings. 

l VDOM access control allows the SNMP clients to query data from specific VDOMs that are filtered by the VDOM settings. 

When access control is enabled, the users can only access the information that is allowed by the access control, and all other information is inaccessible. Administrators have granular control, and can easily restrict specific information based on access control. 

# To configure MIB views:

```txt
config system snmp mib-view edit <name> set include <OIDs> set exclude <OIDs> next end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>include &lt;OIDs&gt;</td><td>Enter the OID subtrees to be included in the view. A maximum of 16 subtrees can be added.</td></tr><tr><td>exclude &lt;OIDs&gt;</td><td>Enter the OID subtrees to be excluded in the view. A maximum of 64 subtrees can be added.</td></tr></table>

# To configure access control based on MIB views and VDOMs for SNMP users and communities:

```txt
config system snmp user edit <user> set mib-view <view> set vdoms <vdoms> next end 
```

```txt
config system snmp community edit <community> set mib-view <view> set vdoms <vdoms> next end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>mib-view &lt;view&gt;</td><td>Set the SNMP access control MIB view.</td></tr><tr><td>vdoms &lt;vdoms&gt;</td><td>Set the SNMP access control VDOMs.</td></tr></table>

# Example

In this example, two MIB views are created and, with VDOMs, used to control access for SNMP users and communities. 

# To configure access control for SNMP users and communities:

1. Configure two MIB views: 

```txt
config system snmp mib-view edit "view1" set include "1.3.6.1.2" next edit "view2" set include "1.3.6.1.2.1" set exclude "1.3.6.1.2.1.2.1" "1.3.6.1.2.1.4.31" "1.3.6.1.2.1.1.9.1" next end 
```

2. Add the MIB view and VDOM restrictions to SNMP users: 

```tcl
config system snmp user  
edit "v3user"  
set mib-view "view1"  
next  
edit "v3user1"  
set vdom "vdom1"  
next  
edit "v3user2"  
set mib-view "view1"  
set vdoms "root" "vdom1"  
next  
end 
```

3. Add the MIB view and VDOM restrictions to SNMP communities: 

```txt
config system snmp community  
edit 1  
set name "REGR-SYS"  
set vdoms "vdom1"  
next  
edit 2  
set name "REGR-SYS1"  
set mib-view "view2"  
next 
```

```txt
edit 3 set name "REGR-SYS2" set mib-view "view1" set vdoms "root" "vdom1" next end 
```

# Important SNMP traps

# Link Down and Link Up traps

This trap is sent when a FortiGate port either goes down or is brought up. 

For example, the following traps are generated when the state of port34 is set to down using set status down, and then brought up using set status up: 

```txt
NET-SNMP version 5.7.3 2019-01-31 14:11:48 10.1.100.1 (via UDP: [10.1.100.1]:162-> [10.1.100.11]:162) TRAP, SNMP v1, community REGR-SYS SNMPv2-MIB::snmpTraps Link Down Trap (0) Uptime: 0:14:44.95 IF-MIB::ifIndex.42 = INTEGER: 42 IF-MIB::ifAdminStatus.42 = INTEGER: down(2) IF-MIB::ifOperStatus.42 = INTEGER: down(2) FORTINET-CORE-MIB::fnSysSerial.0 = STRING: FG140P3G15800330 SNMPv2-MIB::sysName.0 = STRING: FortiGate-140D-POE 
```

```txt
2019-01-31 14:11:48 <UNKNOWN> [UDP: [10.1.100.1]:162->[10.1.100.11]:162]: DISMAN-EVENT-MIB::sysUpTimeInstance = Timeticks: (88495) 0:14:44.95 SNMPv2-MIB::snmpTrapOID.0 = OID: IF-MIB::linkDown IF-MIB::ifIndex.42 = INTEGER: 42 IF-MIB::ifAdminStatus.42 = INTEGER: down(2) IF-MIB::ifOperStatus.42 = INTEGER: down(2) FORTINET-CORE-MIB::fnSysSerial.0 = STRING: FG140P3G15800330 SNMPv2-MIB::sysName.0 = STRING: FortiGate-140D-POE 2019-01-31 14:12:01 10.1.100.1 (via UDP: [10.1.100.1]:162->[10.1.100.11]:162) TRAP, SNMP v1, community REGR-SYS SNMPv2-MIB::snmpTraps Link Up Trap (0) Uptime: 0:14:57.98 IF-MIB::ifIndex.42 = INTEGER: 42 IF-MIB::ifAdminStatus.42 = INTEGER: up(1) IF-MIB::ifOperStatus.42 = INTEGER: up(1) FORTINET-CORE-MIB::fnSysSerial.0 = STRING: FG140P3G15800330 SNMPv2-MIB::sysName.0 = STRING: FortiGate-140D-POE 
```

```txt
2019-01-31 14:12:01 <UNKNOWN> [UDP: [10.1.100.1]:162->[10.1.100.11]:162]: DISMAN-EVENT-MIB::sysUpTimeInstance = Timeticks: (89798) 0:14:57.98 SNMPv2-MIB::snmpTrapOID.0 = OID: IF-MIB::linkUp IF-MIB::ifIndex.42 = INTEGER: 42 IF-MIB::ifAdminStatus.42 = INTEGER: up(1) IF-MIB::ifOperStatus.42 = INTEGER: up(1) FORTINET-CORE-MIB::fnSysSerial.0 = STRING: FG140P3G15800330SNPV2-MIB::sysName.0 = STRING: FortiGate-140D-POE 
```

# fgFmTrapIfChange trap

This trap is sent when any changes are detected on the interface. The change can be very simple, such as giving an IPV4 address. 

For example, the user has given the IP address of 1.2.3.4/24 to port 1 and the EMS Manager has detected the following trap: 

```txt
DISMAN-EXPRESSION-MIB::sysUpTimeInstance = Timetics: (7975058) 22:09:10.58 SNMPv2-MIB::snmpTrapOID.0 = OID: FORTINET-FORTIGATE-MIB::fgFmTrapIfChange FORTINET-CORE-
```

```txt
MIB::fnSysSerial.0 = STRING: FG140P3G15800330 IF-MIB::ifName.45 = STRING: port1 FORTINET-FORTIGATE-MIB::fgManIfIp.0 = IpAddress: 1.2.3.4 FORTINET-FORTIGATE-MIB::fgManIfMask.0 = IpAddress: 255.255.255.0 FORTINET-FORTIGATE-MIB::fgManIfIp6.0 = STRING: 0:0:0:0:0:0:0:0 
```

# entConfigChange trap

The change to the interface in the previous example has also triggered the ConfChange Trap which is sent along with the fgFmTrapIfChange trap: 

```txt
2018-11-15 09:30:23 FGT_A [UDP: [172.16.200.1]:162->[172.16.200.55]:162]: DISMAN-EXPRESSION-MIB::sysUpTimeInstance = Timeticks: (8035097) 22:19:10.97 SNMPv2-MIB::snmpTrapOID.0 = OID: ENTITY-MIB::entConfigChange 
```

# fgTrapDeviceNew trap

This trap is triggered when a new device, like a FortiSwitch, is connected to the FortiGate. 

For example, the following scenario has given the device a new trap for adding FortiAP on a PoE interface a FortiGate 140D-POE. The trap has important information about the device name, device MAC address, and when it was last seen. 

```txt
2018-11-15 11:17:43 UDP/IPv6: [2000:172:16:200::1]:162 [UDP/IPv6: [2000:172:16:200::1]:162]: DISMAN-EXPRESSION-MIB::sysUpTimeInstance = Timeticks: (520817) 1:26:48.17 SNMPv2-MIB::snmpTrapOID.0 = OID: FORTINET-FORTIGATE-MIB::fgTrapDeviceNew FORTINET-CORE-MIB::fnSysSerial.0 = STRING: FG140P3G15800330 SNMPv2-MIB::sysName.0 = STRING: FGT_A IF-MIB::ifIndex.0 = INTEGER: 0 FORTINET-FORTIGATE-MIB::fgVdEntIndex.0 = INTEGER: 0 FORTINET-FORTIGATE-MIB::fgDeviceCreated.0 = Gauge32: 5 FORTINET-FORTIGATE-MIB::fgDeviceLastSeen.0 = Gauge32: 5 FORTINET-FORTIGATE-MIB::fgDeviceMacAddress.0 = STRING: 90:6c:ac:f9:97:a0 
```

```txt
2018-11-15 11:17:43 FGT_A [UDP: [172.16.200.1]:162->[172.16.200.55]:162]: DISMAN-EXPRESSION-MIB::sysUpTimeInstance = Timetics: (520817) 1:26:48.17 SNMPv2-MIB::snmpTrapOID.0 = OID: FORTINET-FORTIGATE-MIB::fgTrapDeviceNew FORTINET-CORE-MIB::fnSysSerial.0 = STRING: FG140P3G15800330 SNMPv2-MIB::sysName.0 = STRING: FGT_A IF-MIB::ifIndex.0 = INTEGER: 0 FORTINET-FORTIGATE-MIB::fgVdEntIndex.0 = INTEGER: 0 FORTINET-FORTIGATE-MIB::fgDeviceCreated.0 = Gauge32: 5 FORTINET-FORTIGATE-MIB::fgDeviceLastSeen.0 = Gauge32: 5 FORTINET-FORTIGATE-MIB::fgDeviceMacAddress.0 = STRING: 90:6c:ac:f9:97:a0 
```

# fgTrapAvOversize trap

The fgTrapAvOversize trap is generated when the antivirus scanner detects an oversized file: 

```txt
019-01-31 13:22:04 10.1.100.1(via UDP: [10.1.100.1]:162->[10.1.100.11]:162) TRAP, SNMP v1, community REGR-SYS FORTINET-FORTIGATE-MIB::fgt140P Enterprise Specific Trap (602) Uptime: 1 day, 3:41:10.31 FORTINET-CORE-MIB::fnSysSerial.0 = STRING: FG140P3G15800330 SNMPv2-MIB::sysName.0 = STRING: FortiGate-140D-POE 2019-01-31 13:22:29 <UNKNOWN> [UDP: [10.1.100.1]:162-> [10.1.100.11]:162]: DISMAN-EVENT-MIB::sysUpTimeInstance = Timetics: (9967031) 1 day, 3:41:10.31 SNMPv2-MIB::snmpTrapOID.0 = OID: FORTINET-FORTIGATE-MIB::fgTrapAvOversize FORTINET-CORE-MIB::fnSysSerial.0 = STRING: FG140P3G15800330 SNMPv2-MIB::sysName.0 = STRING: FortiGate-140D-POE 
```

# BIOS security level trap

SNMP clients can query the BIOS security level of a FortiGate using the OID 1.3.6.1.4.1.12356.101.4.1.38. 

# Memory usage traps

Both free memory usage and freeable memory of FortiGate devices can be monitored through the Simple Network Management Protocol (SNMP). SNMP object identifier (OID) entries are available in Fortinet MIB files to show the percentage of free memory usage and freeable memory in an SNMP manager: 

l 1.3.6.1.4.1.12356.101.4.1.36 .fgSysFreeMemUsage 

l 1.3.6.1.4.1.12356.101.4.1.37 .fgSysFreeableMemUsage 

The following commands are available to configure memory thresholds to trigger SNMP traps: 

```txt
config system snmp sysinfo
    set trap-free-memory-threshold <integer>
    set trap-freeable-memory-threshold <integer> 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>trap-free-memory-threshold &lt;integer&gt;</td><td>Use an integer from 1 to 100 (default 5) to identify what percentage of free memory usage will trigger an SNMP trap. SNMP traps are sent when the free memory is lower than the specified threshold. For example, the free memory threshold is set to 5, and SNMP traps are sent when free memory is lower than 5%.</td></tr><tr><td>trap-freeable-memory-threshold &lt;integer&gt;</td><td>Use an integer from 1 to 100 (default 60) to identify what percentage of freeable memory will trigger an SNMP trap. SNMP traps are sent when the freeable memory is higher than the specified threshold. For example, the freeable memory threshold is set to 60, and SNMP traps are sent when freeable memory is higher than 60%.</td></tr></table>

# Example

In this example, the SNMP agent is configured to monitor FortiGate memory and send traps. The trap-freememory-threshold is set to 10, and the trap-freeable-memory-threshold is set to 50. SNMP traps are triggered for both thresholds because: 

l The free memory on the FortiGate is $9 \%$ , which is lower than the threshold of 10. 

l The freeable memory on the FortiGate is $56 \%$ , which is higher than the threshold of 50. 

# To configure SNMP for monitoring memory usage on FortiGates:

1. Configure the SNMP agent to monitor FortiGate memory usage and freeable memory. In this example, the trap-free-memory-threshold is set to 10, and the trap-freeable-memorythreshold is set to 50. 

```txt
config system snmp sysinfo  
set status enable  
set engine-id <string for local SNMP engine ID>  
set description <string>  
set contact-info <string>  
set location <string>  
set trap-high-cpu-threshold 60  
set trap-free-memory-threshold 10  
set trap-freeable-memory-threshold 50  
end 
```

2. Verify that the SNMP manager can successfully query and receive a response on the current memory status of the FortiGate. 

In the following example, the free memory on the FortiGate is reported as $9 \%$ , and the freeable memory on the FortiGate is reported as $56 \%$ . 

```powershell
# snmpwalk -v2c -c REGR-SYS 172.16.200.1 1.3.6.1.4.1.12356.101.4.1.36  
FORTINET-FORTIGATE-MIB:::fgSystemInfo.36.0 = Gauge32: 9  
fosqa@pc05:~$ snmpwalk -v2c -c REGR-SYS 172.16.200.1 1.3.6.1.4.1.12356.101.4.1.37  
FORTINET-FORTIGATE-MIB:::fgSystemInfo.37.0 = Gauge32: 56 
```

3. Use the SNMP manager to monitor memory usage on the FortiGate. 

Following is an example of the SNMP trap messages sent when thresholds are surpassed for freeable memory and free memory usage on FortiGates: 

```txt
2023-12-08 19:53:14 172.16.200.1(via UDP: [172.16.200.1]:162->[172.16.200.55]:162) TRAP, SNMP v1, community REGR-SYS FORTINET-FORTIGATE-MIB::fgModel.1001 Enterprise Specific Trap (102) Uptime: 1 day, 9:49:42.35 FORTINET-CORE-MIB::fnSysSerial.0 = STRING: FG101FTK20006858 SNMPv2-MIB::sysName.0 = STRING: FGT_A FORTINET-CORE-MIB::fnGenTrapMsg = STRING: freeable memory percentage is too high   
2023-12-08 19:56:33 <UNKNOWN> [UDP: [172.16.200.1]:162->[172.16.200.55]:162]:   
DISMAN-EVENT-MIB::sysUpTimeInstance = Timeticks: (12198187) 1 day, 9:53:01.87 SNMPv2- MIB::snmpTrapOID.0 = OID: FORTINET-CORE-MIB::fnTrapMemThreshold FORTINET-CORE- MIB::fnSysSerial.0 = STRING: FG101FTK20006858 SNMPv2-MIB::sysName.0 = STRING: FGT_A FORTINET-CORE-MIB::fnGenTrapMsg = STRING: free memory percentage is too low 
```

# SNMP traps and automation-stitch notifications for DIO module

FortiGate Rugged 70F and FortiGate Rugged 70F-3G4G include a general purpose input output (GPIO) module, also known as a digital I/O (DIO) module. The module supports SNMP traps and automation-stitch notifications when DIO module alarm functionality is activated. The DIO module triggers an alarm when it detects a change in any digital input, and the digital output is activated. Notification support depends on previously configured config system digital-io and execute digital-io set-output settings prior to event notification. See FGR-70G/70F/70F-3G4G GPIO/DIO module on page 114 for more information. 

CLI for configuring SNMP traps and automation-stitch notifications is available only on FortiGate Rugged 70F and FortiGate Rugged 70F-3G4G devices. 

The config system automation-condition command includes the following relevant options: 

```typescript
config system automation-condition edit <name> set condition-type input set input-state {open|close} next end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>condition-type input</td><td>Configure the type of condition to input for the DIO module on the FortiGate 70F series.</td></tr><tr><td>input-state {open|close}</td><td>Configure the input state:
• open: Input switch is open.
• close: Input switch is closed.</td></tr></table>

The config system snmp community command includes the following relevant option: 

```txt
config system snmp community edit <id> set events dio next end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>events dio</td><td>Configure the SNMP trap event for the DIO module of the FortiGate Rugged 70F series. When enabled, system events are also logged.</td></tr></table>

For more information about the DIO module, see the FortiGate Rugged 70F Series QuickStart Guide and the Technical Tip: Overview of the Digital Input/Output (DIO) Module in FortiGate Rugged 70F Series community article. 

# Example

In this example, a FortiGate Rugged 70F is configured to monitor the open/close status of a cabinet door, and the output is connected to a buzzer. An automation stitch and SNMP trap are also configured. 

When the status of the cabinet door changes from open to closed or closed to open, FortiGate triggers the buzzer, automation stitch, and SNMP trap. A system event is also logged when SNMP traps are sent. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/cac7d71bad93171528d2fb6bfc21c18436a8fba91d1c6b651a41e1c913e03d71.jpg)


Before you configure automation stitches and SNMP traps for DIO module alarms, you must configure the alarms using the config system digital-io and execute digital-io set-output settings. See FGR-70G/70F/70F-3G4G GPIO/DIO module on page 114 for more information. 

# To configure an automation stitch for DIO module alarms:

1. Configure an automation-stitch condition for when the DIO module detects an input state of open: In this example, the condition type is set to input, and the input state is set to open. 

```txt
config system automation-condition edit "Cabinet-Open" set description "Cabinet open" set condition-type input set input-state open next end 
```

2. Configure an automation-stitch trigger: 

```txt
config system automation-triggeredit "DIO-trigger"set description "DIO-trigger"nextend 
```

3. Configure a stitch to use the condition to trigger an action, such as an email notification: In this example, the automation stitch uses the previously configured trigger (DIO-trigger) and condition (Cabinet-Open) to trigger an email notification. 

```txt
config system automation-stitch  
edit "dio"  
set description "DIO-stitch"  
set trigger "DIO-trigger"  
set condition "Cabinet-Open"  
config actions  
edit 1  
set action "Email Notification"  
set required enable  
next  
end 
```

```txt
next end 
```

# To configure an SNMP trap for DIO module alarms:

1. Configure a DIO module event in an SNMP community: 

With set events dio configured, SNMP traps are triggered for DIO module alarms. 

```txt
config system snmp community  
edit 1  
set name "DIO_TEST"  
config hosts  
edit 1  
set ip 172.16.200.55 255.255.255.255  
next  
end  
set events dio  
next  
end 
```

# Results:

When the cabinet door being monitored by the DIO module opens unexpectedly, it triggers an SNMP event: 

$\checkmark$ Simple Network Management Protocol   
version: version-1 (0)   
community: DIO_TEST $\checkmark$ data: trap (4)   
trap enterprise: 1.3.6.1.4.1.12356.101.1.704 (iso.3.6.1.4.1.12356.101.1.704) agent-addr: 192.168.100.11 generic-trap: enterpriseSpecific (6) specific-trap: 1701 time-stamp: 445947 $\checkmark$ variable-binderings: 5 items > 1.3.6.1.4.1.12356.100.1.1.1.0: "FR70FBTK22000016" > 1.3.6.1.2.1.1.5.0: FortiGateRugged-70F" > 1.3.6.1.4.1.12356.101.4.13.3.1.0: 1 > 1.3.6.1.4.1.12356.101.4.13.2.1.1.2: "input_INI_REF" > 1.3.6.1.4.1.12356.100.1.3.1.1: "The state of INI_REF terminals has changed from closed to open"   
[Community ID: 1:/w7qRRdURF9kf/LB/ECnhrk7G/] 

It also triggers a system log: 

```html
9: date=2024-11-18 time=17:26:13 eventtime=1731979573581176380 tz=-0800" logid="0100022907" type="event" subtype="system" level="notice" vd="root" logdesc="Digital-I0 input state change" connector="input_IN1_REF" mode="default" state="open" msg="The state of IN1_REF terminals has changed from closed to open" 
```

When the cabinet door is opened, it also triggers an email notification as configured by the automation stitch. 

# SNMP examples

This topic includes examples that incorporate several SNMP settings: 

l Example 1: SNMP traps for monitoring interface status using SNMP v3 user on page 3800 

l Example 2: SNMP traps and query for monitoring DHCP pool using SNMP v3 user on page 3802 

l Example 3: Enabling the INDEX extension on page 3804 

l Example 4: Ethernet Statistics Group on page 3807 

l Example 5: Enabling non-management VDOMs to send queries using SNMP v3 on page 3808 

# Example 1: SNMP traps for monitoring interface status using SNMP v3 user

This configuration enables the SNMP manager (172.16.200.55) to receive notifications when a FortiGate port either goes down or is brought up. The SNMP manager can also query the current status of the FortiGate port. 

# To configure SNMP for monitoring interface status in the GUI:

1. Configure interface access: 

a. Go to Network $>$ Interfaces and edit port1. 

b. In the Administrative Access options, enable SNMP. 

c. Click OK. 

2. Configure the SNMP agent: 

a. Go to System $>$ SNMP. 

b. Enable SNMP Agent and enter the following: 

<table><tr><td>Description</td><td>Branch</td></tr><tr><td>Location</td><td>Burnaby</td></tr><tr><td>Contact Info</td><td>Jane Doe</td></tr></table>

c. Click Apply. 

3. Configure an SNMP v3 user: 

a. Go to System $>$ SNMP. 

b. In the SNMP v3 table, click Create New. 

c. Configure the following: 

<table><tr><td>User Name</td><td>Interface_Status</td></tr><tr><td>Security Level</td><td>Authentication</td></tr><tr><td>Authentication Algorithm</td><td>SHA1</td></tr><tr><td>Password</td><td>**********</td></tr><tr><td>Hosts IP Address</td><td>172.16.200.55</td></tr></table>

d. Click OK. 

# To configure SNMP for monitoring interface status in the CLI:

1. Configure interface access: 

```txt
config system interface edit port1 
```

```txt
append allowaccess snmp next end 
```

2. Configure the SNMP agent: 

```txt
config system snmp sysinfo  
set status enable  
set description Branch  
set contact-info Jane Doe  
set location Burnaby  
end 
```

3. Configure an SNMP v3 user: 

```txt
config system snmp user  
edit "Interface_Status"  
set notify-hosts 172.16.200.55  
set security-level auth-no-priv  
set auth-proto sha  
set auth-pwd ***  
next  
end 
```

# Verification

1. Start the packet capture on interface port1 with the filter set to port 162. See Using the packet capture tool on page 942 for more information. 

2. Turn off one of the FortiGate interface statuses to down, in this case, port2. 

3. Save the packet capture. 

>Internet Protocol Version 4, Src: 172.16.200.1, Dst: 172.16.200.55  
>User Datagram Protocol, Src Port: 162, Dst Port: 162 $\nvdash$ Simple Network Management Protocol  
msgVersion: snmpv3 (3)  
>msgGlobalData  
>msgAuthoritativeEngineID: 80003044058000304404085b0e9f05f0  
msgAuthoritativeEngineBoots: 1695743618  
msgAuthoritativeEngineTime: 174507  
msgUserName: Interface_Status  
msgAuthenticationParameters: cld4e3aa885c6f5d350376604dd86fdcd2a999ab8b3b842e18d9e4d9de8e8  
msgPrivacyParameters: <MISSING> $\nsim$ msgData: plaintext (0) $\nsim$ plaintext  
>contextEngineID: 80003044058000304404085b0e9f05f0  
contextsName: $\nsim$ data: snmpV2-trap (7) $\nsim$ snmpV2-trap  
request-id: 621  
error-status: noError (0)  
error-index: 0 $\nsim$ variable-bindings: 9 items  
>1.3.6.1.2.1.1.3.0: 17457123  
>1.3.6.1.6.3.1.1.4.1.0: 1.3.6.1.6.3.1.1.5.3 (iso.3.6.1.6.3.1.1.5.3)  
>1.3.6.1.2.1.2.2.1.1.2: 2  
>1.3.6.1.2.1.2.2.1.7.2: 1  
>1.3.6.1.2.1.2.2.2.1.8.2: 2  
>1.3.6.1.4.1.12356.100.1.1.1.0: "FGVM08TM22004645"  
>1.3.6.1.2.1.1.5.0: "Root"  
>1.3.6.1.2.1.31.1.1.1.2: "port2"  
>1.3.6.1.2.1.2.2.2.1.2: <MISSING> 

The SNMP v3 trap is transmitted from port1 to the SNMP manager. Note that msgAuthenticationParameters is configured, indicating that authentication is active. The absence of msgPrivacyParameters suggests that encryption is not configured. This is further confirmed by plaintext in msgData. 

4. Verify that the SNMP manager has received the trap. See Important SNMP traps on page 3793 for an example of a trap. 

5. Verify that the SNMP manager can successfully query and receive receive a response on the current status of the FortiGate ports: 

```txt
snmpwalk -v3 -u Interface_Status -1 authNoPriv -a SHA -A xxxxxxx 172.16.200.1  
1.3.6.1.2.1.2.2.1.8  
iso.3.6.1.2.1.2.2.1.8.1 = INTEGER: 1  
iso.3.6.1.2.1.2.2.1.8.2 = INTEGER: 2  
iso.3.6.1.2.1.2.2.1.8.3 = INTEGER: 1  
iso.3.6.1.2.1.2.2.1.8.4 = INTEGER: 1  
iso.3.6.1.2.1.2.2.1.8.5 = INTEGER: 1  
iso.3.6.1.2.1.2.2.1.8.6 = INTEGER: 1  
iso.3.6.1.2.1.2.2.1.8.7 = INTEGER: 1  
iso.3.6.1.2.1.2.2.1.8.8 = INTEGER: 1  
iso.3.6.1.2.1.2.2.1.8.9 = INTEGER: 1  
iso.3.6.1.2.1.2.2.1.8.10 = INTEGER: 1 
```

# Example 2: SNMP traps and query for monitoring DHCP pool using SNMP v3 user

This configuration enables the SNMP manager (172.16.200.55) to receive DHCP-related notifications from FortiGate. 

The SNMP DHCP event contains three traps and one query. 

Traps are sent when: 

l DHCP server IP pool usage reaches $90 \%$ 

l DHCP server detect an IP address that is already in use 

l DHCP client receives DHCP NAK 

SNMP queries are accepted for DHCP lease usage information (OID = 1.3.6.1.4.1.12356.101.23). The query result is based on the leased out percentage. 

# To configure SNMP for monitoring DHCP pool in the GUI:

1. Configure interface access: 

a. Go to Network $>$ Interfaces and edit port1. 

b. In the Administrative Access options, enable SNMP. 

c. Click OK. 

2. Configure the SNMP agent: 

a. Go to System $>$ SNMP. 

b. Enable SNMP Agent and enter the following: 

<table><tr><td>Description</td><td>Branch</td></tr><tr><td>Location</td><td>Burnaby</td></tr><tr><td>Contact Info</td><td>Jane Doe</td></tr></table>

c. Click Apply. 

3. Configure an SNMP v3 user: 

a. Go to System $>$ SNMP. 

b. In the SNMP v3 table, click Create New. 

c. Configure the following: 

<table><tr><td>User Name</td><td>DHCP_Status</td></tr><tr><td>Security Level</td><td>Authentication</td></tr><tr><td>Authentication Algorithm</td><td>SHA384</td></tr><tr><td>Password</td><td>**********</td></tr><tr><td>Private</td><td>Enabled</td></tr><tr><td>Encryption Algorithm</td><td>AES256</td></tr><tr><td>Password</td><td>**********</td></tr><tr><td>Hosts IP Address</td><td>172.16.200.55</td></tr></table>

d. Click OK. 

# To configure SNMP for monitoring the DHCP pool in the CLI:

1. Configure interface access: 

```txt
config system interface edit port1 append allowaccess snmp next end 
```

2. Configure the SNMP agent: 

```txt
config system snmp sysinfo  
set status enable  
set description Branch  
set contact-info Jane Doe  
set location Burnaby  
end 
```

3. Configure an SNMP v3 user: 

```tcl
config system snmp user  
edit "DHCP_Status"  
set notify-hosts 172.16.200.55  
set security-level auth-priv  
set auth-proto sha384  
set auth-pwd ***  
set priv-proto aes256  
set priv-pwd *** 
```

```txt
next end 
```

# Verification

1. Start the packet capture on interface port1 with the filter set to port 162. See Using the packet capture tool on page 942 for more information. 

2. Overload the DHCP server IP pool. 

3. Save the packet capture. 

>Internet Protocol Version 4,Src:172.16.200.1,Dst:172.16.200.55   
>User Datagram Protocol,Src Port:162,Dst Port:162 $\tilde{\mathbf{\Gamma}}$ Simple Network Management Protocol msgVersion:snpv3(3) >msgGlobalData   
>msgAuthoritativeEngineID:8000304405800030440485b0e9f05f0 msgAuthoritativeEngineBoots:1695743618 msgAuthoritativeEngineTime:179718 msgUserName:DHCP_Status msgAuthenticationParameters:518d94b4d9d81644cfbd0a7854048e6f73ed77c54a265363cb5d66a6be6b   
msgPrivacyParameters:00001b660000d1fa $\tilde{\mathbf{\Gamma}}$ msgData:encryptedPDU(1) encryptedPDU:6f61ela52974893b6ef50e2eccc9dc1457f7921fcccabf97081d36a776b99f6c257dd4aa5.. 

The SNMP v3 trap is transmitted from port1 to the SNMP manager. Note that both msgAuthenticationParameters and msgPrivacyParameters are set up, indicating that authentication and encryption are active. This is further confirmed by encryptedPDU in msgData. 

4. Verify that the SNMP manager has received the trap. See Important SNMP traps on page 3793 for an example of a trap. 

5. Verify that the SNMP manager can successfully query and receive DHCP lease usage information for FortiGate: 

```txt
# snmpwalk -v3 -u DHCP_Status -1 authPriv -a SHA384 -A xxxxxxxx -x AES256 -X xxxxxxxxx
172.16.200.1 1.3.6.1.4.1.12356.101.23.1.1.0 = INTEGER: 6
iso.3.6.1.4.1.12356.101.23.2.1.1.2.1.1 = INTEGER: 0
iso.3.6.1.4.1.12356.101.23.2.1.1.2.1.2 = INTEGER: 0
iso.3.6.1.4.1.12356.101.23.2.1.1.2.1.3 = INTEGER: 0
iso.3.6.1.4.1.12356.101.23.2.1.1.2.1.4 = INTEGER: 0
iso.3.6.1.4.1.12356.101.23.2.1.1.2.1.5 = INTEGER: 0
iso.3.6.1.4.1.12356.101.23.2.1.1.2.1.6 = INTEGER: 100 
```

# Example 3: Enabling the INDEX extension

In the following example, the same IP address will be set on different ports in two VDOMs. The ipAddrTable SNMP Tree output will then be reviewed before and after enabling the append-index command. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/33859b20d811a278850c58957ea8f8f125573333f529cad299b2b45d616f5c84.jpg)


When the append-index command is enabled: 

l VDOM and interface indexes are appended as the INDEX extension in RFC tables. 

l In multi-VDOM mode, duplicated IP addresses in different VDOMs will result in multiple entries in the RFC table. 

When the append-index command is disabled: 

l VDOM and interface indexes are not appended in RFC tables. 

l In multi-VDOM mode, duplicated IP addresses in different VDOMs will only be presented once in the RFC table. 

# To enable the INDEX extension:

1. In two different VDOMs, set the same address on two different ports. 

```txt
config system interface  
edit "port3"  
set vdom "vdom1"  
set ip 10.1.1.1 255.255.255.0  
set type physical  
set snmp-index 5  
next  
end  
config system interface  
edit "port4"  
set vdom "root"  
set ip 10.1.1.1 255.255.255.0  
set type physical  
set snmp-index 6  
next  
end 
```

2. Configure the SNMP information but do not enable the INDEX extension. 

```txt
config system snmp sysinfo set status enable set description "REGR-SYS" end 
```

3. On your PC, review the ipAddrTable SNMP Tree (OID 1.3.6.1.2.1.4.20). The IP address 10.1.1.1 is only displayed once. 

```batch
snmpwalk -v2c -c REGR-SYS 172.16.200.1 1.3.6.1.2.1.4.20  
IP-MIB::ipAdEntAddr.10.1.1.1 = IpAddress: 10.1.1.1  
IP-MIB::ipAdEntAddr.10.255.1.1 = IpAddress: 10.255.1.1  
IP-MIB::ipAdEntAddr.172.16.200.1 = IpAddress: 172.16.200.1  
IP-MIB::ipAdEntAddr.192.168.1.99 = IpAddress: 192.168.1.99  
IP-MIB::ipAdEntIfIndex.10.1.1.1 = INTEGER: 5  
IP-MIB::ipAdEntIfIndex.10.255.1.1 = INTEGER: 39  
IP-MIB::ipAdEntIfIndex.172.16.200.1 = INTEGER: 3 
```

```txt
IP-MIB::ipAdEntIfIndex.192.168.1.99 = INTEGER: 2  
IP-MIB::ipAdEntNetMask.10.1.1.1 = IpAddress: 255.255.255.0  
IP-MIB::ipAdEntNetMask.10.255.1.1 = IpAddress: 255.255.255.0  
IP-MIB::ipAdEntNetMask.172.16.200.1 = IpAddress: 255.255.255.0  
IP-MIB::ipAdEntNetMask.192.168.1.99 = IpAddress: 255.255.255.0  
IP-MIB::ipAdEntBcastAddr.10.1.1.1 = INTEGER: 1  
IP-MIB::ipAdEntBcastAddr.10.255.1.1 = INTEGER: 1  
IP-MIB::ipAdEntBcastAddr.172.16.200.1 = INTEGER: 1  
IP-MIB::ipAdEntBcastAddr.192.168.1.99 = INTEGER: 1  
IP-MIB::ipAdEntReasmMaxSize.10.1.1.1 = INTEGER: 65535  
IP-MIB::ipAdEntReasmMaxSize.10.255.1.1 = INTEGER: 65535  
IP-MIB::ipAdEntReasmMaxSize.172.16.200.1 = INTEGER: 65535  
IP-MIB::ipAdEntReasmMaxSize.192.168.1.99 = INTEGER: 65535 
```

4. Enable the INDEX extension. 

```txt
config system snmp sysinfo  
set status enable  
set description "REGR-SYS"  
set append-index enable  
end 
```

5. Review the ipAddrTable SNMP Tree (OID 1.3.6.1.2.1.4.20) again. The IP address 10.1.1.1 is now displayed twice. 

```txt
snmpwalk -v2c -c REGR-SYS 172.16.200.1 1.3.6.1.2.1.4.20  
IP-MIB::ipAdEntAddr.10.1.1.1 = IpAddress: 10.1.1.1  
IP-MIB::ipAdEntAddr.10.1.1.1.2 = IpAddress: 10.1.1.1  
IP-MIB::ipAdEntAddr.10.255.1.1.1 = IpAddress: 10.255.1.1  
IP-MIB::ipAdEntAddr.172.16.200.1.2 = IpAddress: 172.16.200.1  
IP-MIB::ipAdEntAddr.192.168.1.99.1 = IpAddress: 192.168.1.99  
IP-MIB::ipAdEntIfIndex.10.1.1.1.1 = INTEGER: 6  
IP-MIB::ipAdEntIfIndex.10.1.1.1.2 = INTEGER: 5  
IP-MIB::ipAdEntIfIndex.10.255.1.1.1 = INTEGER: 39  
IP-MIB::ipAdEntIfIndex.172.16.200.1.2 = INTEGER: 3  
IP-MIB::ipAdEntIfIndex.192.168.1.99.1 = INTEGER: 2  
IP-MIB::ipAdEntNetMask.10.1.1.1.1 = IpAddress: 255.255.255.0  
IP-MIB::ipAdEntNetMask.10.1.1.1.2 = IpAddress: 255.255.255.0  
IP-MIB::ipAdEntNetMask.10.255.1.1.1 = IpAddress: 255.255.255.0  
IP-MIB::ipAdEntNetMask.172.16.200.1.2 = IpAddress: 255.255.255.0  
IP-MIB::ipAdEntNetMask.192.168.1.99.1 = IpAddress: 255.255.255.0  
IP-MIB::ipAdEntBcastAddr.10.1.1.1.1 = INTEGER: 1  
IP-MIB::ipAdEntBcastAddr.10.1.1.1.2 = INTEGER: 1  
IP-MIB::ipAdEntBcastAddr.10.255.1.1.1 = INTEGER: 1  
IP-MIB::ipAdEntBcastAddr.172.16.200.1.2 = INTEGER: 1  
IP-MIB::ipAdEntBcastAddr.192.168.1.99.1 = INTEGER: 1  
IP-MIB::ipAdEntReasmMaxSize.10.1.1.1.1 = INTEGER: 65535  
IP-MIB::ipAdEntReasmMaxSize.10.1.1.1.2 = INTEGER: 65535  
IP-MIB::ipAdEntReasmMaxSize.10.255.1.1.1 = INTEGER: 65535  
IP-MIB::ipAdEntReasmMaxSize.172.16.200.1.2 = INTEGER: 65535  
IP-MIB::ipAdEntReasmMaxSize.192.168.1.99.1 = INTEGER: 65535 
```

# Example 4: Ethernet Statistics Group

FortiOS supports the Ethernet Statistics Group for Remote Network Monitoring (RMON), which provides detailed statistics about the traffic that passes through the Ethernet interface, such as drop events and collisions. This enhancement enables comprehensive monitoring and management of network performance, helping to ensure optimal operation and quickly identify any potential issues. 

The Ethernet Statistics Group consists of the etherStatsTable .1.3.6.1.2.1.16.1.1 and can be leveraged using the following: 

```txt
config system snmp rmon-stat edit 1 set source <data source of the Ethernet statistics entry> set owner <owner of the Ethernet statistics entry> next end 
```

# To enable entries to the Ethernet Statistics Group:

1. Configure the RMON group on the FortiGate: 

```txt
config system snmp rmon-stat  
edit 1  
set source "port2"  
set owner "test"  
next  
end 
```

An etherStatsEntry is created in the rmon-statistics table. 

2. Query the etherStatsTable .1.3.6.1.2.1.16.1.1 on the SNMP server: 

```ini
# snmpwalk -v2c -c REGR-SYS 172.16.200.1 etherStatsTable  
RMON-MIB::etherStatsIndex.1 = INTEGER: 1  
RMON-MIB::etherStatsDataSource.1 = OID: IF-MIB::ifIndex.8  
RMON-MIB::etherStatsDropEvents.1 = Counter32: 0  
RMON-MIB::etherStatsOctets.1 = Counter32: 39388877 Octets  
RMON-MIB::etherStatsPkts.1 = Counter32: 125770 Packets  
RMON-MIB::etherStatsBroadcastPkts.1 = Counter32: 0 Packets  
RMON-MIB::etherStatsMulticastPkts.1 = Counter32: 84212 Packets  
RMON-MIB::etherStatsCRCAlignErrors.1 = Counter32: 0 Packets  
RMON-MIB::etherStatsUndersizePkts.1 = Counter32: 0 Packets  
RMON-MIB::etherStatsOversizePkts.1 = Counter32: 0 Packets  
RMON-MIB::etherStatsFragments.1 = Counter32: 0 Packets  
RMON-MIB::etherStatsJabbers.1 = Counter32: 0 Packets  
RMON-MIB::etherStatsCollisions.1 = Counter32: 0 Collisions  
RMON-MIB::etherStatsPkts640ctets.1 = Counter32: 0 Packets  
RMON-MIB::etherStatsPkts65to1270ctets.1 = Counter32: 0 Packets  
RMON-MIB::etherStatsPkts128to2550ctets.1 = Counter32: 0 Packets  
RMON-MIB::etherStatsPkts256to5110ctets.1 = Counter32: 0 Packets  
RMON-MIB::etherStatsPkts512to10230ctets.1 = Counter32: 0 Packets  
RMON-MIB::etherStatsPkts1024to15180ctets.1 = Counter32: 0 Packets 
```

```txt
RMON-MIB::etherStatsOwner.1 = STRING: "test"  
RMON-MIB::etherStatsStatus.1 = INTEGER: valid(1) 
```

# Example 5: Enabling non-management VDOMs to send queries using SNMP v3

Although non-management and management VDOMs can perform queries using SNMP v3, this example shows how to enable non-management VDOMs to send queries. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/562f1de9acdec88b5982e17893467a6194ac6434d8d690e60aad9c4596b980af.jpg)


PC1 connects to the port on FortiGate for the non-management VDOM, and SNMP v3 queries from nonmanagement VDOMs are enabled. PC5 connects to the port on FortiGate for the management VDOM. With this configuration, SNMP queries are performed by both the non-management and the management VDOMs 

# To enable non-management VDOM SNMPv3 queries:

1. On FortiGate, enable non-management VDOM queries: 

```txt
config system snmp sysinfo  
set status enable  
set engine-id-type text  
set engine-id ''  
set description ''  
set contact-info ''  
set location ''  
set trap-high-cpu-threshold 80  
set trap-low-memory-threshold 80  
set trap-log-full-threshold 90  
set trap-free-memory-threshold 5  
set trap-freeable-memory-threshold 60  
set append-index disable  
set non-mgmtvdom-query enable  
end 
```

2. Check the SNMP information: 

This example uses the SNMP walk application to confirm that both management and non-management VDOMs are performing SNMP queries to PC1 and PC5. 

```batch
pc01:\~\$ snmpwalk -v3 -u v3user 10.1.100.1 1.3.6.1.4.1.12356.101.5.1.2.1.1.FORTINET-FORTIGATE-MIB::fgFwPolID.1.0 = INTEGER: 0FORTINET-FORTIGATE-MIB::fgFwPolID.1.1 = INTEGER: 1FORTINET-FORTIGATE-MIB::fgFwPolID.2.0 = INTEGER: 0pc05\~\$ snmpwalk -v3 -u v3user 172.16.200.1 1.3.6.1.4.1.12356.101.5.1.2.1.1.1 
```

```txt
FORTINET-FORTIGATE-MIB::fgFwPolID.1.0 = INTEGER: 0  
FORTINET-FORTIGATE-MIB::fgFwPolID.1.1 = INTEGER: 1  
FORTINET-FORTIGATE-MIB::fgFwPolID.2.0 = INTEGER: 0 
```

# Replacement messages

FortiOS has replacement messages that are HTML and text files. These messages can be customized to meet user requirements. The content can be modified, and images can be added. 

# Modifying replacement messages

The Replacement Messages page has two views. Simple View (the default view) shows the most commonly used replacement messages. Extended View shows the entire list and all replacement message categories. 

# To modify a replacement message in the GUI:

1. Go to System $>$ Replacement Messages. 

2. Select a replacement message and click Edit. 

If the message you want to edit is not visible, click Extended View in the upper right-hand corner of the top menu. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/5d0bfd739fd036452f36d6642d9f36dc5c1550440512b0b1fced5ae8c1b9d7ae.jpg)


3. Edit the HTML code. 

The message is visible on the left alongside the HTML code on the right. The message view updates in real-time as you edit the content. 

When adding a variable to the code, right-click and select Insert Tag or type %% to view a list of the available variables, or start typing the variable name then press Enter or TAB to auto-complete the variable name. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/4b8bf57397b2bd902f5058ba292258273d93a780d0f4ff5d5ead7561c7c00e91.jpg)


4. Click Save. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/1766355c1af263e85199c38458dd9dcdf3686c584294ec07e32cda859b0945e8.jpg)


Click Restore Defaults to return to the original message and code base. 

# To modify a replacement message in the CLI:

For example, to modify the Traffic Quota Limit Exceeded Page message: 

```txt
config system replacemsg traffic-quota "per-ip-shaper-block" set buffer "<html> <head> <title> Traffic Quota Control </title> </head> <body> <font size=2> <table width \(\equiv\) \\("100%\\)" <tr> <td bgcolor \(\equiv\) #3300cc align \(\equiv\) \\("center\\"colspan=2> <font color \(\equiv\) #FFFFFF</b> Traffic blocked because exceeded session quota </b> </font> </td> </tr> </table> <br> <br> Traffic blocked because it exceeded the per IP shaper session quota. Please contact the system administrator. <br> %QUOTA_INFO%% 
```

```html
<br>
<br>
<br>
<br>
</font>
</body>
</html>
"set header http
set format html
end 
```

# Replacement message images

Images can be added to replacement messages on: 

l Disclaimer pages 

l Login pages 

l Declined disclaimer pages 

l Login failed pages 

l Login challenge pages 

l Keepalive pages 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/e098dd14a286947deec247ab925c8fa734a2e6a8518b93cb894dadfad8b3a864.jpg)


The supported image formats are GIF, JPEG, TIFF, and PNG. The maximum file size supported is 24 KB. 

# Adding images to replacement messages

# To add images to replacement messages in the GUI:

1. Go to System $>$ Replacement Messages. 

2. In the top menu, click Manage Images. 

3. Click Create New. 

4. Enter a name for the image. 

5. Click Upload Image and locate the file. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/221fe10348e9baad6b8d1b790ea30eff909e7254a503776b6954a1c975f42025.jpg)


6. Click OK. 

The file is now visible in the list. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/0ef227f15d6220f195cc4e3a079b8014bac7a7a2dd5e4fe1f283bb8a4abe2803.jpg)


7. Return to the replacement message list and edit a message. 

8. Right-click in the message code where you want to add the image, and select Insert Image. 

9. Select the image from the list then press Enter, or double-click on the image to add it to the message. 

10. Click Save. 

# To add images to replacement messages in the CLI:

1. Add the image to the FortiGate: 

```txt
config system replacemsg-image edit <image_name> set image-type {gif | jpg | tiff | png} set image-base64 <string> next end 
```

2. Edit the replacement message, and include %%IMAGE:<image name>%% in the code to add the image. 

# Replacement message groups

Replacement message groups allow users to customize replacement messages for individual policies and profiles. 

There are two types of replacement message groups: 

<table><tr><td>Type</td><td>Usage</td><td>Customizable categories</td></tr><tr><td>utm</td><td>Used with UTM settings in firewallpolicies.</td><td>•admin
•alertmail
•custom-message
•fortiguard-wf
•ftp
•http
•icap</td></tr><tr><td></td><td></td><td>• mail
• nac-quar
• spam
• sslvpn
• traffic-quota
• utm
• webproxy</td></tr><tr><td>auth</td><td>Used with authentication pages in firewall policies.</td><td>• auth
• webproxy</td></tr></table>

The messages added to a group do not need to be customized. The message body content, header type, and format will use the default values if not customized. 

# To make replacement message groups visible in the GUI:

```txt
config system global set gui-replacement-message-groups enable end 
```

In the following example, two replacement message groups are created. The UTM message group includes custom mail-related messages and is assigned to an email filter profile. The authentication message group has a custom authentication success message that is applied to a proxy-based firewall policy that has an assigned email filter profile. 

# To create replacement message groups in the GUI:

1. Create the Security replacement message group: 

a. Go to System $>$ Replacement Message Groups. 

b. Click Create New. 

c. For Name, enter newutm. 

d. In the Comments field, enter UTM message group. 

e. For Group Type, select Security. 

f. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/966da9fd1ce5b7414a3ad513a68826ea09e6889115c74a6f43ec29125fdf4423.jpg)


2. Customize the replacement messages in the newutm group: 

a. Go to System $>$ Replacement Message Groups. 

b. Edit the newutm group. 

c. Select the Partial Email Block Message. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/749008bef28b78e1241b5bf4f2a58c2bfcb13bbd276cacb13354f7c50c3ff4e4.jpg)


d. Edit the message and click Save. 

e. Select the ASE Block Message. 

f. Edit the message and click Save. 

3. Create the Authentication replacement message group: 

a. Go to System $>$ Replacement Message Groups. 

b. Click Create New. 

c. For Name, enter newauth. 

d. In the Comments field, enter Authentication message group. 

e. For Group Type, select Authentication. 

f. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/6cea7d18c3634ef543937028019217c4e2d7bcf523117635944e8f799a50d59f.jpg)


4. Apply the newutm replacement message group to an email filter profile in the CLI: 

```txt
config emailfilter profile edit "newmsgs" set replacemsg-group "newutm" next end 
```

5. Apply the newauth replacement message group and the email filter profile to a firewall policy in the CLI: 

```txt
config firewall policy  
edit 1  
...  
set replacemsg-override-group "newauth"  
set inspection-mode proxy  
set emailfilter-profile "newmsgs"  
...  
next  
end 
```

# To create replacement message groups in the CLI:

1. Create the replacement message groups: 

```ruby
config system replacemsg-group
edit "newutm"
set comment "UTM message group"
set group-type utm
config mail
edit "partial"
set buffer "Fragmented emails are blocked, sorry."
next
end
config spam
edit "smtp-spam-ase"
set buffer "This message has been blocked because ASE reports it as spam.
You're welcome."
next
end
next
edit "newauth"
set comment 'Authentication message group'
set group-type auth
config auth
edit "auth-success msg"
set buffer "Welcome to the firewall. Your authentication has been accepted,
please reconnect."
next
end
next
end 
```

2. Apply the message group to the email filter: 

```txt
config emailfilter profile edit "newmsgs" set replacemsg-group "newutm" next end 
```

3. Apply the email filter and message group to the policy: 

```txt
config firewall policy  
edit 1  
...  
set replacemsg-override-group "newauth"  
set inspection-mode proxy  
set emailfilter-profile "newmsgs"  
...  
next  
end 
```

# FortiGuard

FortiGuard services comprise of signature packages and querying services that provide content, web and device security. It is delivered via various types of FortiGuard servers that are part of the FortiGuard Distribution Network (FDN). 

FortiGuard service subscriptions can be purchased and registered to your FortiGate unit. The FortiGate must be connected to the Internet in order to automatically connect to the FDN to validate the license and download FDN updates or perform real-time queries. 

To view FDN support contract information, go to System $>$ FortiGuard. The Licensed widgets show the status of your FortiGate’s entitlements and breaks down the status of each service. 

# License Information widget

The service entitlements and the license statuses are listed on the System $>$ FortiGuard $>$ Subscriptions tab. Upon expanding each entitlement, the corresponding definitions associated with the service are listed. 

The following table list the available FortiGuard services and entitlements with a brief description. 

<table><tr><td>Entitlement</td><td>FortiGuard service description</td></tr><tr><td colspan="2">Basic subscriptions</td></tr><tr><td>Support</td><td></td></tr><tr><td>Comprehensive Support</td><td></td></tr><tr><td>Elite Service</td><td></td></tr><tr><td>Enhanced Support</td><td></td></tr><tr><td>Firmware, VM, and base subscriptions</td><td>The FortiCare support entitlement includes firmware and general updates that come with various default signatures and definitions, including:</td></tr><tr><td>Application Control Signatures</td><td>• Application control signatures used in application control profiles</td></tr><tr><td>Inline-CASB application definitions</td><td>• Device &amp; OS identification used for device detection and asset management</td></tr><tr><td>Device &amp; OS identification definitions</td><td>• Virtual patch signatures used in local-in policies</td></tr><tr><td>GeolP definitions</td><td>• Inline CASB application definitions used in inline CASB profiles</td></tr><tr><td>Trusted CA certificate definitions1</td><td>• ISDB destinations that can be applied in various policies and rules</td></tr><tr><td>Internet service and botnet IP definitions</td><td></td></tr><tr><td>Local protection signatures</td><td></td></tr><tr><td>PSIRT check definitions</td><td></td></tr><tr><td>Time zone definitions</td><td></td></tr><tr><td>FortiConverter Hosted Service</td><td>FortiConverter service</td></tr><tr><td colspan="2">FortiGuard Security Services</td></tr><tr><td>Intrusion Prevention System (IPS)</td><td>The IPS service includes engines, databases, and definitions used in the IPS and application control profiles.</td></tr><tr><td>IPS signatures</td><td rowspan="3">In order to download updated IPS definitions, at least 1 policy with a security profile that has IPS scanning must be enabled.</td></tr><tr><td>IPS Engine</td></tr><tr><td>Malicious URL definitions</td></tr><tr><td></td><td>See Intrusion prevention on page 2305 and Application control on page 2257 for details.</td></tr><tr><td>Advanced Malware Protection</td><td>The Advanced Malware Protection service includes various engines, databases, and definitions used in the AV profile.</td></tr><tr><td>AI-based heuristic antivirus engine</td><td rowspan="3">In order to download updated AV definitions, at least 1 policy with a security profile that has Antivirus scanning must be enabled.</td></tr><tr><td>Antivirus definitions</td></tr><tr><td>Antivirus engine</td></tr><tr><td>Mobile malware signatures</td><td rowspan="3">See Antivirus on page 2065 for details.</td></tr><tr><td>Botnet domain definitions</td></tr><tr><td>Virus outbreak prevention with file checksum query</td></tr><tr><td>File analysis with FortiGate Cloud Sandbox query</td><td>Provides Inline protection against unknown/0-day threats - holding a file for up to 50 seconds for the verdict to be returned and based on it, files can either be blocked or released.</td></tr><tr><td>AI-based Inline Malware Prevention Service</td><td>• AV profile
• Send Files to Forti Sandbox for Inspection
• Scan strategy to Inline</td></tr><tr><td>AntiSpam query</td><td>Consults FortiGuard servers to help identify spammer IP address or emails, known phishing URLs, known spam URLs, known spam email checksums, and others.
• Email filter profile
• FortiGuard Spam Filtering</td></tr><tr><td>URL, DNS &amp; Video Filtering</td><td>The Web Security service includes:</td></tr><tr><td>Malicious certificate definitions</td><td>• FortiGuard categories used in web filter profiles</td></tr><tr><td>DNS Filtering</td><td>• Malicious certificates used in SSL/SSH inspection profiles</td></tr><tr><td>Video Filtering</td><td>• FortiGuard categories used in DNS filter profiles</td></tr><tr><td></td><td>• FortiGuard categories used in video filter profiles</td></tr><tr><td>Attack Surface Security
  IoT device identification
  definitions
  Outbreak check
  definitions
  Security rating and CIS
  compliance definitions</td><td>The Attack Surface Security service includes:
  • Running all the built-in free and paid security rating rules
  • Displaying CIS compliance information within security ratings
  • IoT Detection and IoT Query</td></tr><tr><td>Operational Technology (OT)
Security Service
  OT threat definitions
  OT device identification
  definitions
  OT vulnerability
  correlation definitions &amp;
  virtual patching
  signatures</td><td>The OT Security service includes OT-related threat definitions used in IPS and application control profiles. It also includes OT Detection Definitions and Virtual Patching Signatures used in the virtual patching profile.
See Virtual patching on page 2501 for details.</td></tr><tr><td>Data Loss Prevention (DLP)
Signatures
  DLP signatures</td><td>The Data Loss Prevention service offers a database of predefined DLP patterns such as data types, dictionaries, and sensors that are used in the DLP profile.</td></tr><tr><td colspan="2">SD-WAN and SASE Services</td></tr><tr><td>SD-WAN Underlay Bandwidth and Quality Monitoring</td><td>SD-WAN Underlay Bandwidth and Quality Monitoring service</td></tr><tr><td>SD-WAN Overlay-as-a-
Service</td><td>Delivers efficient setup and management of new SD-WAN regions via the easy-to-use FortiCloud portal.</td></tr><tr><td>SD-WAN Connector for FortiSASE Secure Private
Access</td><td>Organizations with new or existing FortiGate SD-WAN deployments can provide their FortiSASE remote users with access to private resources.</td></tr><tr><td>SASE connector for FortiSASE
Secure Edge Management</td><td>Extend security capabilities to all endpoints, users, and devices across the network.</td></tr><tr><td colspan="2">NOC &amp; SOC</td></tr><tr><td>FortiGate Cloud</td><td>FortiGate Cloud management, analysis, and log retention services</td></tr><tr><td>FortiGate Cloud Log
Retention</td><td>Store and access different logs, including traffic, system, web, applications, and security events securely in the cloud.</td></tr><tr><td>FortiAnalyzer Cloud</td><td>FortiAnalyzer Cloud service</td></tr><tr><td>FortiManager Cloud</td><td>FortiManager Cloud service</td></tr><tr><td>FortiClient EMS Cloud</td><td>FortiClient EMS Cloud service</td></tr><tr><td>FortiSandbox Cloud</td><td>FortiSandbox Cloud service</td></tr><tr><td>FortiToken Cloud</td><td>Fortildentity Cloud service</td></tr></table>

1 The Trusted CA certificate bundle follows Mozilla's published trusted CA list for updating its certificate bundle. To view the built-in and bundled CA certificates supported by your FortiGate, execute the command get vpn certificate ca | grep $= =$ . 

# Licenses widget

On the Dashboard $>$ Status page, the Licenses widget lists the status of major entitlements. Licensed entitlement icons are green, and unlicensed entitlement icons are orange. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/7be884edfa791f173b4dd221e4e1fee0364b0f903db0aafc9eecef4bf0bbfc05.jpg)


The following topics contain more information: 

l Anycast on page 3820 

l Connection and OCSP stapling on page 3820 

l Configuring FortiGuard updates on page 3822 

l Using a proxy server to connect to the FortiGuard Distribution Network on page 3823 

l Manual updates on page 3824 

l Automatic updates on page 3825 

l Scheduled updates on page 3825 

l Sending malware statistics to FortiGuard on page 3826 

l Update server location on page 3827 

l Filtering on page 3828 

l Online security tools on page 3830 

l Anycast and unicast services on page 3830 

l Using FortiManager as a local FortiGuard server on page 3831 

l Cloud service communication statistics on page 3834 

l IoT detection service on page 3835 

l FortiAP query to FortiGuard IoT service to determine device details on page 3841 

l FortiGate Cloud / FDN communication through an explicit proxy on page 3841 

l FDS-only ISDB package in firmware images on page 3843 

l Licensing in air-gap environments on page 3844 

l License expiration on page 3845 

l FortiGate GovRamp support on page 3847 

l Disable all cloud communication on page 3850 

l AMQP-powered subscription notifications for FortiGuard on page 3851 

# Anycast

FortiGuard servers use Anycast addresses in order to optimize and distribute traffic across many servers. Anycast is the default access mode for FortiGates when connecting to FortiGuard which by default utilizes HTTPS and port 443. 

Each type of FortiGuard servers and services have a FortiGuard domain name that resolves to a single Anycast IP address. Regardless of where the FortiGate is located, the resolution is still the same. Fortinet maintains the network in the background to ensure routes to the FortiGuard servers are optimized. In the below diagram, several servers have the same Anycast IP, but the FortiGate will connect to the one with the least hops. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/df8607d1e3a6b9799d63819fff834b492985c082da7157282287909612b60e2a.jpg)


# Connection and OCSP stapling

When the FortiGate connects to a FortiGuard server, it is important for it to validate the server is indeed a real FortiGuard server. Hence, FortiGuard servers provide the following security: 

l The domain name of each FortiGuard service is the common name in that service's certificate, which is signed by a third-party intermediate CA. 

l The FortiGuard server also applies Online Certificate Status Protocol (OCSP) stapling check, in which it attaches a time-stamped OCSP status of the server certificate from the OCSP server to the TLS response. 

This ensures FortiGate can validate the FortiGuard server certificate efficiently during the TLS handshake. 

The following illustrates the connection process: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/9cf23b0baf97ea2bdadea28ac79bbc290839bf2aee40fa9c84b2a28585070e42.jpg)


FortiGate will only complete the TLS handshake with an anycast server when abort conditions are not met. Abort conditions include: 

l The CN in the server's certificate does not match the domain name resolved from the DNS. 

l The OCSP status is revoked or unknown. 

l The issuer-CA is revoked by the root-CA. 

To configure the anycast FortiGuard access mode: 

```txt
config system fortiguard set fortiguard-anycast enable end 
```

If FortiGuard is not reachable via Anycast, choose between the following options to work around this issue: 

1. Switch to other Anycast servers: 

```txt
config system fortiguard set fortiguard-anycast enable set fortiguard-anycast-source awse end 
```

2. Disable Anycast and use HTTPS: 

```txt
config system fortiguard set fortiguard-anycast disable set protocol https set port 8888   
end 
```

3. Disable Anycast and use UDP: 

```txt
config system fortiguard set fortiguard-anycast disable 
```

```txt
setprotocoludp set port53 end 
```

# Configuring FortiGuard updates

# To configure FortiGuard updates:

1. Go to the System $>$ FortiGuard $>$ FortiGuard settings tab. 

2. In the FortiGuard updates section, configure the options for connecting and downloading definition files: 

<table><tr><td>Immediately download updates</td><td>The option can be enabled on 2U and larger hardware models when the FortiGuard are servers are connected in anycast mode.
The FortiGate forms a secure, persistent connection with FortiGuard to get notifications of new updates through an HTTPS connection. The FortiGate uses the fds_notify daemon to wait for the notification, then makes another connection to the FortiGuard server to download the updates.</td></tr><tr><td>Scheduled Updates</td><td>Enable to schedule updates to be sent to the FortiGate at the specified time or automatically. See Scheduled updates on page 3825 and Automatic updates on page 3825.</td></tr><tr><td>Improve IPS quality</td><td>Enable to send information to the FortiGuard servers when an attack occurs. This can help keep the FortiGuard database current as attacks evolve, and improve IPS signatures.</td></tr><tr><td>Use extended IPS signature package</td><td>Enable to use the extended IPS database, that includes protection from legacy attacks, along with the regular IPS database that protects against the latest common and in-the-wild attacks.</td></tr><tr><td>AntiVirus PUP/PUA</td><td>Enable antivirus grayware checks for potentially unwanted applications.</td></tr><tr><td>Update server location</td><td>The FortiGuard update server location. See Update server location on page 3827 for details.</td></tr></table>

Scheduled updates 

Improve IPS quality ③ 

Use extended IPS signature package 

AntiVirus PUP/PUA ③ 

Update server location ③ 

# Apply

176.62MB 

FortiGuard.com 

SDNS 

FortiToken registration 

SMS seryice 

3. Click Apply. 

# Using a proxy server to connect to the FortiGuard Distribution Network

You can configure FortiOS to use a proxy server to connect to the FortiGuard Distribution Network (FDN). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/d38f87daf2dfc2470388654aa841c3ac0e79fa90191b1c313c845c276859ebf9.jpg)


Proxy tunneling is supported only for registration, AV, and IPS updates. For FortiGate virtual machines, proxy tunneling can also be used for license validation. For web filtering or spam filtering, UDP protocol is used on ports 53 or 8888. UDP protocol traffic cannot be directed over a proxy server, even if you are using versions of FortiOS that support web filtering over port 443. 

Consider the following before configuring FortiOS to use a proxy server to connect to FDN: 

l FortiOS connects to the proxy server using the HTTP CONNECT method. For information about the HTTP CONNECT method, see RFC 2616. 

l The proxy server must not inspect the HTTPS traffic used for FortiOS communication. 

l FortiOS sends to the proxy server an HTTP CONNECT request that specifies the IP address and port required for the FDN connection. Authentication information is optional for the request. 

l FortiOS or the proxy server must be configured to use DNS servers that resolve the addresses of FDN servers to support AV and IPS updates. 

l The proxy server establishes the connection to FDN and passes information between FortiOS and FDN. 

Use the following syntax to configure a proxy server in the CLI: 

```txt
config system fortiguard set proxy-server-ip <proxy_address> set proxy-server-port <proxy_port> set proxy-username <username> set proxy-password <password>   
end 
```

Alternatively, in a closed network without direct internet connection for web filtering or spam filtering, you can use FortiManager as a local FortiGuard server. FortiManager supports allowing FortiOS to retrieve its updates and ratings through FortiManager. See Using FortiManager as a local FortiGuard server on page 3831. 

# Example

In the following example, a proxy server with IP address 10.1.1.1 is configured to listen on port TCP/3128 without authentication. 

# To configure a proxy server:

```txt
config system fortiguard set proxy-server-ip 10.1.1.1 set proxy-server-port 3128 end 
```

# Manual updates

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/49a5ca5d974c65fdcecb80f64f0420b423e88927c19b8a57b5b1a11b9a7ffd4b.jpg)


In order to download updated AV definitions, at least 1 policy with a security profile that has Antivirus scanning must be enabled. To download updated IPS definitions, at least 1 policy with a security profile that has IPS scanning must be enabled. 

When needed, FortiGuard Distribution Network (FDN) updates can be manually uploaded. 

# To manually update the signature definitions files:

1. Log in to the Fortinet Support website. 

2. Go to Support $>$ Service Updates. 

3. Select your OS Version from the dropdown list. 

4. Locate your device in the table, and download the signature definitions files. 

5. On the FortiGate, go to System $>$ FortiGuard. 

6. In the License Information table, locate and expand the definitions that you are updating. 

7. From the Actions menu in the rightmost column, select Upgrade Database. 

8. In the pane that opens, click Upload, locate the downloaded definitions file on your computer, then click Open. 

The download may take a few minutes to complete. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/0cc9b56fd7010dec2f5476703f760f3505296675ea2f61d2b23672db488158b6.jpg)


9. Click OK. 

# AV and IPS manual updates

To execute the update: 

# execute restore ips tftp nids-720-19.261.pkg 172.16.200.55 

# To verify the manual AV and IPS package updates:

# diagnose debug app updated -1 

# diagnose debug enable 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/d42bee1fb39f163b1edad26a6152438e361c3caa0386047c0e32dbe0c6693dd1.jpg)


Security levels are pre-configured on the BIOS. See BIOS-level signature and file integrity checking on page 3908 and Real-time file system integrity checking on page 3912 for more information. 

# Automatic updates

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/6ddc1173b75b8165db0d209e1dc7ed6165d901d658d94e03c53f93ef8293a81f.jpg)


In order to download updated AV definitions, at least one policy with a security profile that has Antivirus scanning must be enabled. To download updated IPS definitions, at least one policy with a security profile that has IPS scanning must be enabled. 

The default auto-update schedule for FortiGuard packages is daily within four hours of 1 AM. 

When the schedule is set to automatic, the update interval is calculated based on the model and percentage of valid subscriptions, within one hour. For example, if a FortiGate 501E has $78 \%$ valid contracts, then based on this device model, the update schedule is calculated to be every 10 minutes. If you verify the system event logs (ID 0100041000), they are generated approximately every 10 minutes. 

# To configure automatic updates in the GUI:

1. Go to System $>$ FortiGuard 

2. In the FortiGuard Updates section, enable Scheduled Updates and select Automatic. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/83d51193a6cd964a94a84da9f0822460246c3a271b2bf0c70768376c223a6149.jpg)


3. Click Apply. 

# To configure automatic updates in the CLI:

```txt
config system autoupdate schedule set status enable set frequency automatic end 
```

# Scheduled updates

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/940e7d2f89d6eb45853b8ee22337426756a41ae796c501e38f7f337e05344f97.jpg)


In order to download updated AV definitions, at least 1 policy with a security profile that has Antivirus scanning must be enabled. To download updated IPS definitions, at least 1 policy with a security profile that has IPS scanning must be enabled. 

Scheduling updates ensures that the virus and IPS definitions are downloaded to your FortiGate on a regular basis. 

Updating definitions can cause a brief disruption in traffic that is currently being scanned while the FortiGate unit applies the new signature database. Updates should be scheduled during off-peak hours when network usage is at a minimum to ensure that network activity will not be affected by downloading the definitions files. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/d80c3ba8f1f7384f4d3725601d9856c0919fbcda6c82c57a46d570d71531ce8f.jpg)


A schedule of once a week means any urgent updates will not be pushed until the scheduled time. If an urgent update is required, click the Update Licenses & Definitions Now button to manually update the definitions. 

# To configure scheduled updates in the GUI:

1. Go to System $>$ FortiGuard 

2. In the FortiGuard Updates section, enable Scheduled Updates. 

3. Configure the update schedule: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/386ea6cf503a587cda42535eaa184e171425366763306bc33a2cc2fd4c32b187.jpg)


FortiGuard updates 

Scheduled updates 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/426988fec3f505bb75674205cf2d17a43bafc79f28ec415f3cdd4c7b67fb65ea.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/77be9e33043e50b231bd4cd435c5bb694ff1ae3e4acb825a70ff5d287966b0cf.jpg)


Improve IPS quality ③ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/cb28936ef84cd10b4aca3776df39c24828b97064b41d73e61ee494d5d785de2c.jpg)


Use extended IPS signature 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/f87edf1ada8e6db738061e1f125cdf902759b99d809e6b03077c4fbaf3c291c7.jpg)


AntiVirus PUP/PUA ③ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/a0b1f737733178a4281eff59b255895083562af89a9ec9fe4cd4009f107d4ab4.jpg)


Update server location ③ 

Lowest latency locations 

US onlyEU only 

Apply 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/6a342b9f15852d0b31b6abfee13e43ce4c9012233cdaf10d017a8307e16ecb37.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/3f175b87da74e83b7fdec614313049b56e75a9cab677f9a5a8bd153d0a3fb755.jpg)


176.62MB 

FortiGuard.com 

FortiGuard download 

70.22MB 

385.34 kB 

FortiGate Cloud Sandbox 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/aa841abf104b66bd244dc26af5bbdc74fa7fa6bbb829171dadcf3ab4c4b6d820.jpg)


SDNS 

FortiToken registration 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/581cc04666ffc139441bd894871e8b76a7dc7855d41aae9efaa0535a010b6206.jpg)


SMS service 

4. Click Apply. 

# To configure scheduled updates in the CLI:

```txt
config system autoupdate schedule  
set status enable  
set frequency {every | daily | weekly}  
set time <hh:mm>  
set day <day_of.week>  
end 
```

# Sending malware statistics to FortiGuard

FortiGate devices periodically send encrypted antivirus, IPS, botnet IP list, and application control statistics to FortiGuard. Included with these data is the IP address and serial number of the FortiGate, and the country that it is in. This information is never shared with external parties, Fortinet Privacy Policy. 

The malware statistics are used to improve various aspects of FortiGate malware protection. For example, antivirus data allow FortiGuard to determine what viruses are currently active. Signatures for those viruses 

are kept in the Active AV Signature Database that is used by multiple Fortinet products.Inactive virus signatures are moved to the Extended AV Signature Database (see Configuring FortiGuard updates on page 3822). When events for inactive viruses start appearing in the malware data, the signatures are moved back into the AV Signature Database. 

The FortiGate and FortiGuard servers go through a 2-way SSL/TLS 1.2 authentication before any data is transmitted. The certificates used in this process must be trusted by each other and signed by the Fortinet CA server. 

The FortiGate only accepts data from authorized FortiGuard severs. Fortinet products use DNS to find FortiGuard servers and periodically update their FortiGate server list. All other servers are provided by a list that is updated through the encrypted channel. 

Malware statistics are accumulated and sent every 60 minutes by default. 

To configure sharing this information, use the following CLI command: 

```txt
config system global set fds-statistics{enable|disable} set fds-statistics-period<minutes>   
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/3d807bebd107b3bed412fc8eb6086c9b744cfcc11a4eaa836c3e75ef1da95e1d.jpg)


The submission of malware data is in accordance with the Fortinet Privacy Policy. There is no sensitive or personal information included in these submissions. Only malware statistics are sent. 

Fortinet uses the malware statistics collected in this manner to improve the performance of the FortiGate services and to display statistics on the Fortinet Support website for customers registered FortiGate devices. 

Fortinet may also publish or share statistics or results derived from this malware data with various audiences. The malware statistics shared in this way do not include any customer data. 

# Update server location

Administrators can specify the location of the FortiGuard update server used by FortiGate. You can can set the location to only servers in the USA, only servers in the European Union (EU), or to servers with the lowest latency. 

In EU locations, it can be required that certain traffic is only handled by servers located in the EU. By setting the update server location to EU only, the FortiGate will use EU domains to resolve to EU servers for FortiGuard traffic to update, URL rating, and IoT servers. 

<table><tr><td>Server location</td><td>Anycast domain name</td><td>Non-Anycast FQDN addresses</td></tr><tr><td rowspan="2">EU only</td><td>euupdate.fortinet.net</td><td></td></tr><tr><td>euguardservice.fortinet.net</td><td></td></tr><tr><td rowspan="3">US only</td><td>usupdate.fortinet.net</td><td>usupdate.fortiguard.net</td></tr><tr><td>usguardservice.fortinet.net</td><td>UDP: usservice.fortiguard.net</td></tr><tr><td></td><td>HTTPS: ussecurewf.fortiguard.net</td></tr><tr><td rowspan="3">Lowest latency (automatic)</td><td>globalupdate.fortinet.net</td><td>update.fortiguard.net</td></tr><tr><td>globalguardardservice.fortinet.net</td><td>UDP: service.fortiguard.net</td></tr><tr><td></td><td>HTTPS: securewf.fortiguard.net</td></tr></table>

On hardware FortiGate devices, the default is Lowest latency locations. On VM devices, the default is US only. 

# To configure the update server location in the GUI:

1. Go to the System $>$ FortiGuard $>$ FortiGuard settings tab. 

2. In the FortiGuard updates section, set Update server location to Lowest latency locations, US only, or EU only. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/a5d8f58fe17b9ad1f5acd7e8ed6078452f8d9a60520df6141f0249e1e35ebda6.jpg)


3. Click Apply. 

To configure the update server location in the CLI: 

```txt
config system fortiguard set update-server-location {automatic | usa | eu} end 
```

# Filtering

Web filtering is used to block access to harmful, inappropriate, and dangerous web sites (see FortiGuard filter on page 2142). 

Email filtering is used to detect and block spam messages (see FortiGuard-based filters on page 2365). 

# To configure filtering in the GUI:

1. Go to System $>$ FortiGuard 

2. In the Filtering section configure the settings as needed: 

<table><tr><td>Web Filter Cache</td><td>Enable/disable web filter cache, and set the amount of time that the FortiGate will store a blocked IP address or URL locally. After the time expires, the FortiGate contacts the FDN to verify the address.</td></tr><tr><td>Email Filter Cache</td><td>Enable/disable email filter cache, and set the amount of time that the FortiGate will store an email address locally.</td></tr><tr><td>FortiGuard filtering services</td><td>The protocol and port used to contact the FortiGuard servers. These options can be changed in the CLI.</td></tr><tr><td>Filtering service availability</td><td>The status of the filtering service. Click Test Connectivity if the filtering service is not available.</td></tr><tr><td>Request re-evaluation of a URL&#x27;s category</td><td>Click to re-evaluate a URL category rating on the FortiGuard web filter service.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/9a8d890cc9b310819788c37c06c1cf319e3b301bd3785820c65a9aa8d1049f4a.jpg)


# 3. Click Apply.

# To configure filtering in the CLI:

```tcl
config system fortiguard   
set protocol {https | udp}   
set port {443 | 53 | 8888}   
set antivirus-force-off {enable | disable}   
set antivirus-cache {enable | disable}   
set antivirus-cache-ttl <integer>   
set antivirus-cache-mpercent <percent>   
set antivirus-tempout <integer>   
set webfilter-force-off {enable | disable}   
set webfilter-cache {enable | disable}   
set webfilter-cache-ttl <integer>   
set webfilter-tempout <integer>   
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/7ecd903acde4d66ca8948622bf9c2d1c28b2a405c7fb6eee9fcbf84f09c9afae.jpg)


When anycast is enabled (by default) the protocol is HTTPS and the port is 443. 

# Online security tools

FortiGuard Labs provides a number of online security tools, including but not limited to: 

# l URL lookup

Enter a website address to see if it has been rated and what category and classification it is filed as. If you find a site that has been wrongly categorized, use this page to request that the site be reevaluated: https://www.fortiguard.com/webfilter 

# l Threat Encyclopedia

Browse FortiGuard Labs extensive encyclopedia of threats. Search for viruses, botnet C&C, IPS, endpoint vulnerabilities, and mobile malware: https://www.fortiguard.com/encyclopedia 

# l Application Control

Browse FortiGuard Labs extensive encyclopedia of applications: https://www.fortiguard.com/appcontrol 

# Anycast and unicast services

The following services are accessed by FortiGate: 

<table><tr><td>Service</td><td>Non-Anycast FQDN addresses</td><td>Anycast Domain name</td></tr><tr><td>FortiGuard Object download</td><td>update.fortiguard.net</td><td>globalupdate.fortinet.net</td></tr><tr><td>Querying service (web-filtering, anti-spam ratings) over HTTPS</td><td>securewf.fortiguard.net</td><td>globalguardardservice.fortinet.net</td></tr><tr><td>Querying service (web-filtering, anti-spam ratings) over UDP</td><td>service.fortiguard.net</td><td>Service only in Unicast</td></tr><tr><td>Device info Collection</td><td>Service only in Anycast</td><td>globaldevcollect.fortinet.net</td></tr><tr><td>Device info Query</td><td>Service only in Anycast</td><td>globaldevquery.fortinet.net</td></tr><tr><td>FortiGate Cloud logging</td><td>logctrl1.fortinet.com</td><td>globallogctrl.fortinet.net</td></tr><tr><td>FortiGate Cloud management</td><td>mgrctrl1.fortinet.com</td><td>globalmgrctrl.fortinet.net</td></tr><tr><td>FortiGate Cloud messaging</td><td>msgctrl1.fortinet.com</td><td>globalmsgctrl.fortinet.net</td></tr><tr><td>FortiGate Cloud sandbox</td><td>aptctrl1.fortinet.com</td><td>globalaptctrl.fortinet.net</td></tr><tr><td>FortiCare registration</td><td>directregistration.fortinet.com</td><td>globalregistration.fortinet.net</td></tr><tr><td>Secure DNS</td><td>sdns.fortinet.net</td><td>globalsdns.fortinet.net</td></tr><tr><td>FortiCloud FortiClient</td><td>forticlient.fortinet.net</td><td>globalfctupdate.fortinet.net</td></tr><tr><td>FortiMobile Tokens</td><td>directregistration.fortinet.com</td><td>globalftm.fortinet.net</td></tr><tr><td>EMS cloud</td><td>forticlient- emsproxy.forticloud.com</td><td>Service only in Unicast</td></tr><tr><td>DDNS</td><td>ddns.fortinet.net</td><td>globalddns.fortinet.net</td></tr><tr><td>GeolP</td><td>gip.fortinet.net</td><td>globalgip.fortinet.net</td></tr><tr><td>IP blocklist</td><td>ipbl.fortinet.net</td><td>N/A</td></tr></table>

# Using FortiManager as a local FortiGuard server

FortiManager can provide a local FortiGuard server with port 443 access. 

Anycast FortiGuard settings force the rating process to use port 443, even with an override server. Using a unique address in the same subnet as the FortiManager access IP address, the FortiManager can provide local FortiGuard updates and rating access with a dedicated IP address and port 443. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/50cc56f787225b08cd603fbe05e4c8a3e9bf990bfa8b3d4fd99d9a987966e37a.jpg)


On FortiManager, use the Bind to IP addresses for the update and rating services over TCP/443. 

The Bind to IP address does not need to be configured for update services if the default port was not changed to TCP/443. See Configuring network interfaces in the FortiManager Administration Guide for more information. 

# To use a FortiManager as a local FortiGuard server in the GUI:

1. Go to the System $>$ FortiGuard $>$ FortiGuard settings tab. 

2. In the Override FortiGuard servers table, click Create New. The Create New Override FortiGuard Server pane opens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/cd4aab3ed1dd6da2b1bf5d699bc07102936bd8bba629661f0cc64a0fbcfe5626.jpg)


3. Select the server address type: IPv4, IPv6, or FQDN. 

4. Enter the FortiManager address in the Address field. 

5. Select the type of server: AntiVirus & IPS Updates, Filtering, or Both. 

6. Click OK. 

7. Click Create New again to add a second override FortiManager for Filtering. 

8. Click OK, then click Apply. 

# To use a FortiManager as a local FortiGuard server in the CLI:

```txt
config system central-management  
set type fortimanager  
set fmg "172.18.37.148"  
config server-list 
```

```txt
edit 1 set server-type update set server-address 172.18.37.150 next edit 2 set server-type rating set server-address 172.18.37.149 next end set fgm-update-port 443 set include-default-servers enable end 
```

When fmg-update-port is set to 443, the update process will use port 443 to connect to the override update server, which is the local FortiGuard server in the FortiManager. If this is not set, the update process will use port 8890, and the server address setting has to be the FortiManager access IP address. Override FortiGuard services come from the server list that is the local FortiGuard server in the FortiManager, and use the traditional, non-OCSP TLS handshake. If override servers in the FortiManager are not available, the default FortiGuard servers are connected, and the anycast OCSP TLS handshake is used. 

The FortiManager IP address used in set server-address (for example, set server-address 172.18.37.149) corresponds to the Bind to IP setting configured on the FortiManager interface. 

# HA considerations

When FortiGate and FortiManager units are both in high availability (HA) clusters, and FortiGate is using FortiManager as an update server, you must configure the following secondary IP addresses: 

l Configure secondary IP addresses for the service on both FortiManager units in the HA cluster 

l Configure FortiGate to use the secondary FortiManager IP addresses. 

In this example, the primary FortiManager unit is configured to use the secondary IP address of 10.4.1.204 for the rating service, and the secondary FortiManager unit is configured to use the secondary IP address of 10.4.1.205 for the rating service. FortiGate is configured to use the secondary IP addresses on FortiManager. 

# To configure FortiManager units in an HA cluster as web filter rating servers:

1. On the primary FortiManager in the HA cluster, configure a secondary IP address for the rating service: The set rating-service-ip is set to the secondary IP address for the rating query. 

```txt
config system interface  
edit "port1"  
set ip 10.4.1.104 255.255.0.0  
set allowaccess ping https ssh snmp http webservice  
set serviceaccess fgtupdates fclupdates webfilter-antispm  
set rating-service-ip 10.4.1.204 255.255.0.0  
set type physical  
next  
end 
```

2. On the secondary FortiManager in the HA cluster, configure a secondary IP address for the rating service: 

The set rating-service-ip is set to the secondary IP address for the rating query. 

```txt
config system interface  
edit "port1"  
set ip 10.4.1.105 255.255.0.0  
set allowaccess ping https ssh snmp http webservice  
set serviceaccess fgtupdates fclupdates webfilter-antispm  
set rating-service-ip 10.4.1.205 255.255.0.0  
set type physical  
next  
end 
```

3. On both the primary and secondary FortiManager units in the HA cluster, enable web filter query: 

```txt
config fmupdate service set query-webfilter enable end 
```

4. On both the primary and secondary FortiManager units in the HA cluster, enable all web filter logs: 

```txt
config fmupdate web-spam fgd-setting set wf-log all end 
```

5. As needed, run the diagnose debug application fgdsvr 255 command. 

For additional details, use shell and run bash$ tail -f /var/log/fgdsvr.log to display the incoming URL queries. 

# To configure FortiGate:

1. On FortiGate, configure central management to use the secondary FortiManager IP addresses for the rating service: 

The set rating-service-ip is set to the secondary IP address on the primary and secondary FortiManager units in the HA cluster. 

```tcl
config system central-management  
set type fortimanager  
config server-list  
edit 1  
    set server-type update  
    set server-address 10.4.1.104  
next  
edit 3  
    set server-type update  
    set server-address 10.4.1.105  
next  
edit 2  
    set server-type rating  
    set server-address 10.4.1.204  
next 
```

```txt
edit 4 set server-type rating set server-address 10.4.1.205 next end set include-default-servers disable end 
```

2. Disable Anycast: 

```txt
config system fortiguard set fortiguard-anycast disable end 
```

3. As needed, run the following diagnose commands: 

l Run diagnose debug app urlfilter -1 to show the rating query response. 

l Run diagnose debug rating to show the rating service information. 

# Cloud service communication statistics

Fortinet service communications statistics are displayed on the FortiGuard page. The statistics correspond with the output from diagnose sys service-communication. The traffic volume values in the GUI are the sums of data from the last 24 hours. 

# To view Fortinet service communications statistics:

1. 1. Go to the System $>$ FortiGuard $>$ FortiGuard settings tab. 

The Fortinet service communications statistics are displayed on the right side of the screen: 

Subscriptions 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/b14664a45cda6b81199eb06400bbdf300303977578d569b32c5f73f82981d6ea.jpg)


FortiGuard updates 

Scheduled updates 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/0b5e3b1033092959980d724b631c0ac961271b57ea3f08eefa8f4718fa3bbd20.jpg)


Automatic 

Improve IPS quality ④ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/429a741e6ee9043a42cc38f1a61c4bc0786eaae04492fdbeae85cd7ed0205ab2.jpg)


Use extended IPS signature package 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/8b560adeb0f66bfa71e7a6a23ed9d35c368240832a3dfe08803cf033262d5ffe.jpg)


AntiVirus PUP/PUA ④ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/14875fb4774057f54fb631bf25fe0d0fea50138f4bd302af985c6b0936da61f7.jpg)


Us onl 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/4d1b44cca7706d4f6451d3feac4c1138d0499a76ab92251d9786b1acb90363d0.jpg)


Filtering 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/e2147e2a7f19b1620389e51c6a6329128915fdd6723dbacc691273c50f4842fb.jpg)


Override FortiGuard servers ③ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/bba4802d744c6c7bbb2cd119306148f25d9b9d6d42f1ac32a877b02ec0c2f0b0.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/4fc8e3daa4eb8cf674dfdb2ccd75d8278f9cd3ed45bcf9208207c6cbb120dd0a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/0463e17c417735cba30e13b6fa66a43a34e3cdb26af1cfc54d581507f0fe082c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/99f369b7c2bb14432715e042664cbea4f610c2a54f0e3f722c326cfd396d7f79.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/1f7552e80ec0a9ae12bdd676d2160dc75874df4ddff45ee8fa93ba2405678bc4.jpg)


2. Enter the following CLI command: 

# diagnose sys service-communication 

FortiCare: 

The last 1 hour(in bytes): 0 0 0 0 0 0 0 0 0 0 0 0 

The last 24 hours(in bytes): 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 

```txt
The last 7 days(in bytes): 0 0 0 0 0 0 0  
FortiGuard Download:  
The last 1 hour(in bytes): 0 648 3024 0 0 3056744 0 0 3024 0 0 3336  
The last 24 hours(in bytes): 3066776 2960576 47616 71768 102384 68864 48224 82368 95376 70984  
68048 75360 75112 83496  
69848 51640 128360 20437472 99456 104384 48376 143024 25238104 73992  
The last 7 days(in bytes): 6758344 120704952 0 0 0 0 0  
FortiGuard Query:  
The last 1 hour(in bytes): 0 10731 1622 0 0 1622 0 0 1622 0 0 1980  
The last 24 hours(in bytes): 17577 21819 18521 18961 17309 16925 16937 18321 18614 17763  
16266 17207 17775 17360 18076  
18496 18704 18848 18600 17923 17686 17935 29384 31393  
The last 7 days(in bytes): 216220 267569 0 0 0 0 0  
FortiCloud Log:  
The last 1 hour(in bytes): 0 0 0 0 0 0 0 0 0 0  
The last 24 hours(in bytes): 0 0 0 0 0 0 0 0 0 0 0 0  
The last 7 days(in bytes): 0 0 0 0 0 0  
FortiSandbox Cloud:  
The last 1 hour(in bytes): 0 0 0 0 0 0 0 0  
The last 24 hours(in bytes): 0 0 0 0 0 0  
The last 7 days(in bytes): 0  
FortiGuard.com:  
The last 1 hour(in bytes): 0  
The last 24 hours(in bytes):  
1647  
1647  
1647  
1647  
1647  
1647  
1647  
1647  
1647  
1647  
1647  
1647  
1647  
1647  
1647  
1647  
1647  
1647  
1647  
1647  
1648  
1648  
1648  
1648  
1648  
1648  
1648  
1648  
1648  
1648  
1648  
1648  
1648  
1648  
1648  
1648  
1648  
1648  
1648  
1648  
1649  
1649  
1649  
1649  
1649  
1649  
1649  
1649  
1649  
1649  
1649  
1649  
1649  
1649  
1649  
1649  
1649  
1649  
1649  
1649  
1648 
```

# IoT detection service

Internet of Things (IoT) detection is part of the Attack Surface Security Rating service that allows FortiGate to: 

l Download an IoT Detection signature package (IOTD), which is used to detect and extract metadata of IoT devices 

l Query FortiGuard IoT Query service for devices that are not detected by the local Device Database (CIDB) or by the IoT Detection signatures 

l Query the FortiGuard vulnerability lookup server to look up vulnerabilities for a device 

The service allows the FortiGate to accurately detect and identify connected IoT devices and to identify vulnerabilities that apply to these devices. 

# Applications

A subscription to the IoT detection service provides many practical applications. 

<table><tr><td>Device information</td><td>Enable the FortiGate to obtain updated device information, store the information in the asset inventory, and display the information in various places, such as the Dashboard &gt; Asset and Identities widget.</td></tr><tr><td>Vulnerability information</td><td>Enable the FortiGate to query and display vulnerabilities associated with a device on the Asset and Identities widget.</td></tr><tr><td>Allow managed FortiSwitch and FortiAP devices to query device info</td><td>Device detection is effective when devices are connected on an interface. As such, when devices are connected to managed FortiSwitch and FortiAP devices, they can utilize IoT detection to gather information about the connected devices.
See FortiAP query to FortiGuard IoT service to determine device details on page 3841 for more information. See also FortiSwitch Devices Managed by FortiOS guide.</td></tr><tr><td>Perform NAC on IoT devices with vulnerabilities</td><td>NAC policies can be configured to detect devices with different levels of vulnerabilities and assign these devices dynamically to a quarantine VLAN.
See OT and IoT virtual patching on NAC policies on page 2513.</td></tr><tr><td>Perform IoT Vulnerability rating check in Security Rating</td><td>Using the Security Fabric &gt; Security Rating feature, perform a FortiGuard IoT Vulnerability check to identify devices with detected vulnerabilities.</td></tr><tr><td>Detect and log IoT devices in Application Control</td><td>IoT signatures are used in application control to detect and log IoT devices. In Security Profiles &gt; Application Signatures, filter on the IoT category to see the list of IoT application signatures. Alternatively, view the signatures using the following command:
# get application name status | grep IoT -B2 -A10</td></tr></table>

# Device detection

When device detection is enabled on an interface, FortiGate will perform passive scanning on incoming traffic to collect information about devices such as their MAC address, IP address, Operating System, Hostname, username, endpoint tags and interface in which it entered . The firewall is able to scan different protocols to obtain basic device information. FortiGates by default comes with a built-in local Device Database (CIDB) containing information about known devices which can be used to obtain more detailed information. 

When the CIDB cannot identify the device, FortiGate can utilize the IoT Query service by sending some device information to the FortiGuard collection server. If a new device is detected, FortiGate obtains the results from the FortiGuard query for more information about the device. 

Device detection is intended for devices directly connected to your LAN and DMZ ports. Since the IoT detection service relies on device detection, the device must be on the same Layer 2 network as the FortiGate. 

# Configurations

This feature requires an Attack Surface Security Rating service license. 

# FortiGate device requirements:

The FortiGate device must be: 

l Registered with FortiCare 

l Connected to an anycast FortiGuard server 

# How the service works:

1. Enable Device Detection on an interface. 

2. FortiGate uses the interface to detect device traffic flow. 

3. Upon detecting traffic from an unknown device, FortiGate sends the device data to the FortiGuard collection server. 

4. The collection server returns data about the new device to the FortiGuard query server. 

5. If the device signature does not appear in the local Device Database (CIDB) or some fields are not complete, FortiGate queries FortiGuard for more information about the device. 

To view the latest device information in the GUI, go to Dashboard $>$ Assets & Identities and expand the Assets widget. For more information, see Asset Identity Center page on page 4074. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/0061d192f00fb419430cfe1b3b63d59695e26cdeaf53297ec8ea87ac0e9f5dde.jpg)


# To debug the IoT daemon in the CLI:

1. Enable iotd real-time debugs to collect information about the communication between FortiGate and the FortiGuard server: 

```txt
# diagnose debug application iotd -1
# diagnose debug enable 
```

2. Optionally, disable the local device database to force all queries to go to FortiGuard. 

```txt
# diagnose cid sighs disable 
```

3. View the debug output. 

FortiGate sends the device data to the FortiGuard collection server: 

```ini
[iotd] recv request from caller size:61  
[iotd] service:collect hostname: ip: fd:-1 request tlv_len:41  
[iotd] txt(....y....w.....Jasons-iPhone6....579=23..)  
[iotd] hex(02010007017903060f77fc0203000e4a61736f6e732d6950686f6e6536020400083537393d32330cff)  
[iotd] service:collect hostname:globaldevcollect.fortinet.net ip: fd:-1 got server hostname  
[iotd] service:collect hostname:globaldevcollect.fortinet.net ip:173.243.138.29 fd:-1 got server ip  
[iotd] service:collect hostname:globaldevcollect.fortinet.net ip:173.243.138.29 fd:13 socket created 
```

```ini
[iotd] service:collect hostname:globaldevcollect.fortinet.net ip:173.243.138.29 fd:13   
connecting   
[iotd] fd:13 monitor event:pollout   
[iotd] service:collect hostname:globaldevcollect.fortinet.net ip:173.243.138.29 fd:13 build req packet   
[iotd] service:collect hostname:globaldevcollect.fortinet.net ip:173.243.138.29 fd:13 collect   
resp:1(pending) 
```

The FortiGuard collection server returns new device data to the FortiGuard query server: 

```ini
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 got query resp   
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 id:0 total_ len:48 header_len:16 tlv_len:32 confidence:100 mac:f8:87:f1:1f:ab:95   
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 remaining_ len:32 type:1 len:6   
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 got tlv category:'Mobile'   
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 remaining_ len:24 type:2 len:6   
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 got tlv sub_ category:'Mobile'   
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 remaining_ len:16 type:3 len:5   
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 got tlv vendor:'Apple'   
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 remaining_ len:9 type:4 len:0   
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 remaining_ len:7 type:5 len:3   
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 got tlv os:'iOS'   
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 remaining_ len:2 type:6 len:0   
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 send query response to caller size:48   
[iotd] txt(....d0 ...Mobile..Mobile..Apple...iOS...)   
[iotd] hex (f887f11fab95000000000006430200001064d6f62696c6502064d6f62696c6503054170706c6504000503694f530 600)   
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 read resp:0 (good) 
```

4. Upon completion of the FortiGuard query, the query server returns the device information including the information source (src fortiguard). 

```txt
diagnose user device list  
vd root/0 f8:87:f1:1f:ab:95 gen 26 req OUA/34  
created 503s gen 23 seen 102s lan gen 7  
ip 192.168.1.110 src arp  
hardware vendor 'Apple' src fortiguard id 0 weight 100  
type 'Mobile' src fortiguard id 0 weight 100 
```

```txt
family 'Mobile' src fortiguard id 0 weight 100  
os 'iOS' src fortiguard id 0 weight 100  
host 'Jasons-iPhone6' src dhcp 
```

# Using FortiManager as an override server for IoT query services

FortiGate can use FortiManager as an override server for IoT query services. The FortiManager must be running 7.2.1 or later. 

All IoT daemon query and collected data can be sent to a FortiManager, instead of directly to FortiGuard. This is useful when there are strict policies controlling the kind of traffic that can go to the internet. 


To send all IoT daemon query and collected data to a FortiManager:


config system central-management config server-list edit 1 set server-type vpatch-query iot-collect set server-address $\langle x.x.x.x\rangle$ next end   
end 

# Option

# Description

server-type vpatch-query iot-collect 

Set the FortiGuard service types: 

l vpatch-query: Virtual patch query server. 

l iot-collect: IoT device collection server. 

server-address <x.x.x.x> 

Enter the IPv4 address of the FortiManager. 

When vpatch-query is not configured, the following debug command will show productapi.fortinet.com as the destination server: 

```txt
# diagnose test application ipsmonitor 45  
2025-06-29 14:37:25 cloud-communication: enabled  
server: productapi.fortinet.com:443 
```

When vpatch-query is configured, the override server address is displayed: 

```txt
diagnose test application ipsmonitor 45  
2025-06-29 14:39:01 cloud-communication: enabled  
server: 192.168.77.121:443 
```

# FortiAP query to FortiGuard IoT service to determine device details

A FortiAP collects packets from devices and queries FortiGuard with the help of the FortiGate. Device detection results are reported back to the FortiGate where this information is displayed. Querying the FortiGuard service requires an Attack Surface Security Rating service license. 

The following attributes can be configured in wireless-controller setting: 

<table><tr><td>Attribute</td><td>Description</td></tr><tr><td>device-weight</td><td>Set the device upper limit of confidence (0 - 255, default = 1, 0 = disable).</td></tr><tr><td>device-holdoff</td><td>Set the device lower limit of creation time, in minutes (0 - 60, default = 5).</td></tr><tr><td>device-idle</td><td>Set the device upper limit of idle time, in minutes (0 - 14400, default = 1440).</td></tr></table>

# To query the FortiGuard IoT service:

```txt
config wireless-controller setting
...
set device-weight 1
set device-holdoff 5
set device-idle 1440
...
end 
```

# FortiGate Cloud / FDN communication through an explicit proxy

Explicit proxy communication to FortiGate Cloud and FortiGuard servers from FortiGate is enabled. A proxy server can be configured in the FortiGuard settings so that all FortiGuard connections under the forticldd process can be established through the proxy server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/e389982debba0e4e087cdc8a7901a6e37054fb32de1ee468c447aa8bc07f1352.jpg)


Not all FortiGuard services are supported by these proxy settings. For example, web filter service traffic to FortiGuard will not be directed to the configured proxy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/ea33bc0c59c458f4bb1d1ea476ebc94725bd28de7fc07270673e043586ee7823.jpg)


# To configure a proxy server and communicate with FortiGate Cloud though it:

1. Configure FortiGate B as a proxy server: 

```txt
config firewall proxy-policy edit 1 set proxy explicit-web set dstintf"wan1" set srcaddr "all" set dstaddr "all" set service "webproxy" set action accept set schedule "always" set logtraffic all set users "guest1" next end config user local edit "guest1" set type password setpasswd 123456 next end config authentication scheme edit "local-basic" set method basic set user-database "local-user-db" next end config authentication rule edit "local-basic-rule" set srcaddr "all" set ip-based disable set active-auth-method "local-basic" next end 
```

2. Configure a firewall policy on FortiGate B to allow FortiGate A to get DNS resolution: 

```tcl
config firewall policy  
edit 1  
set name "dns"  
set srcintf "port18" 
```

```txt
set dstintf "wan1"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "DNS"  
set fsso disable  
set nat enable  
next  
end 
```

3. Configure the FortiGuard proxy settings on FortiGate A: 

```txt
config system fortiguard set proxy-server-ip 10.2.2.2 set proxy-server-port 8080 set proxy-username "guest1" set proxy-password 123456 end 
```

4. On FortiGate A, log in to FortiGate Cloud to activate the logging service: 

```txt
execute fortiguard-log login <username> <password> 
```

5. On FortiGate A, view the forticldd debug message to see the connection to the log controller through the proxy server: 

```txt
diagnose test application forticldd 1 
```

# FDS-only ISDB package in firmware images

FortiOS firmware images include Fortinet objects in the built-in Internet Service Database (ISDB). 

```markdown
# diagnose firewall internet-service list
List internet service in kernel(global):
Internet Service Database Kernel Table: size 14974 bytes, Entry size 5844 bytes, number of index table entries 165 number of IP range table entries 0
Group(0): Weight(15), number of entries(162) 
```

This lightweight ISDB package allows firewall rules and policy routes that use ISDB to access FortiGuard servers to continue working after upgrading FortiOS. For example, the following policy will work after an upgrade: 

```txt
config firewall policy edit 440 set name"FortinetUpdates" set srcintf"port25" set dstintf"port1" set srcaddr "FortiAnalyzer" "FortiAuthenticationor" "Tesla Management Interface" 
```

```txt
"BackupFortinet" "SipFW" "ConnectVPNgmt" set internet-service enable set internet-service-id 1245187 1245326 1245324 1245325 1245193 1245192 1245190 1245185 set action accept set schedule "always" set logtraffic all set fsso disable next end 
```

After the FortiGate reboots after a firmware update, an automatic update will run in five minutes so that the FortiGate can get the ISDB, whether or not scheduled update is enabled. 

```txt
diagnose autoupdate versions | grep Internet -A 6   
Internet-service Full Database   
Version: 7.02217 signed   
Contract Expiry Date: n/a   
Last Updated using manual update on Thu Mar 10 12:06:58 2022   
Last Update Attempt: Thu Mar 10 12:07:27 2022 
```

# Licensing in air-gap environments

In the Operational Technology industry, industrial equipment is critical and must not be connected to the internet. However, the equipment is still required to be protected by a firewall in this air-gap environment. Without a gateway to FortiGuard in air-gap environments, FortiGuard packages, such as AntiVirus and IPS, must be manually uploaded to the FortiGate. FortiGate licenses can be downloaded from FortiCloud and uploaded manually to the FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/eb9d8dee3037eb6f9a17d2047ac1ec289e9b9a2bafb41ad546915a760f05bb55.jpg)


Manual licensing for air-gap environments is supported on FortiGate hardware appliances and FortiGate virtual machine (VM) appliances running FortiOS 7.2.0 or later. When running on a Virtual appliance, the VM licensing still needs to connect to a licensing FortiManager or FortiGuard server. See VM license on page 4564 for details 

# To manually upload FortiGate licenses in the GUI:

1. Register the FortiGuard license on FortiCloud. See Registration for more information. 

2. Download the product entitlement file in FortiCloud: 

a. Go to Products $>$ Product List. 

b. Select the serial number of the FortiGate. The product page opens. 

c. In the License & Key section, click Get The License File. The file downloads to your device in the format FG201E*********ProductEntitlement.lic. 

3. In FortiOS, go to the System $>$ FortiGuard $>$ Subscriptions tab. 

4. From the Update licenses & definitions now dropdown, select Upload License File. The file explorer opens. 

5. Navigate to the product entitlement file and click Open. 

The license file uploads to the FortiGate. This operation does not require reboot. Once the upload is complete, the FortiGate shows that it is registered and licensed. 

# To manually upgrade the AntiVirus Database in the GUI:

1. Download the static upgrade file from FortiCloud: 

a. Go to support.fortinet.com. 

b. Go to Download $>$ Download FortiGuard Service Updates $>$ FortiGate. 

c. Select the FortiOS version from the OS Version dropdown. 

d. Select the file from the appropriate FortiGate product model section. The file downloads to your device. 

2. In FortiOS, go to the System $>$ FortiGuard $>$ Subscriptions tab and expand the Advanced Malware Protection widget to view the current licenses. 

3. Click the upgrade button. The Anti-Virus Database Upgrade pane opens. 

4. Click Upload File. The file explorer opens. 

5. Navigate to the static upgrade file and click Open. 

6. Click OK. 

# To manually upload FortiGate licenses in the CLI:

# execute restore manual-license {ftp | tftp} <license file name> <server> [args] 

# License expiration

The FortiGate will still function as a firewall if any or all of the FortiGuard licenses are expired. Valid FortiGuard licenses are required to receive database and signature updates, and to perform real-time or near-real-time security lookups to detect and quickly adjust your security posture for newly discovered attacks. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/f0e14fd4b71ca1a525403507786aa7707af58c495ad9dab63a4e21ab34d2f2f8.jpg)


FortiGuard services are designed to be continuous. Any lapses in the service will require coverage back to the contract expiration date. For more information, see FortiCare/FortiGuard Renewal Continuous Service Policy. 

# License type

# Expiration impact

Firmware & General Updates 

Application Control Signatures, Device & OS Identification, FortiGate Virtual Patch Signatures, Inline-CASB Application Definitions, Internet Service Database Definitions, and PSIRT Package Definitions continue to work, but the databases are not updated and no new signatures are added. 

For example, if application control is used in a firewall policy that has an internet service applied to the source or destination addresses, then the policy will continue to inspect matching traffic using the FortiGate's existing application control signatures and ISDB definitions. 

<table><tr><td>License type</td><td>Expiration impact</td></tr><tr><td></td><td>Application Control Signatures, Device &amp; OS Identification, FortiGate Virtual Patch Signatures, Inline-CASB Application Definitions, Internet Service Database Definitions, and PSIRT Package Definitions are included in the base services that are included with all FortiCare support contracts See FortiGuard Security Services for details.The FortiGate will automatically schedule an upgrade to the latest patch of the current minor version. The upgrade can be postponed by one week but cannot be cancelled. See Automatic firmware upgrades for FortiGate appliances with invalid support contracts or that have reached EOES on page 3480.</td></tr><tr><td>Intrusion Prevention</td><td>IPS scanning continues to work, but the IPS databases are not updated and no new signatures are added.For example, if an IPS sensor with Block malicious URLs enabled is used in a firewall policy, then the policy will continue to inspect matching traffic using the FortiGate's existing IPS signatures and malicious URLs database.An active IPS license is critical for stopping sophisticated and zero-day attacks, as FortiGuard IPS provides near-real-time intelligence with thousands of intrusion prevention rules to detect and block known and zero-day threats.For more information, see Intrusion prevention on page 2305.</td></tr><tr><td>Botnet IPs/Domains</td><td>IPS sensors and DNS Filter profiles with Botnet C&amp;C configured continue to work, but the Botnet IPs and Botnet Domain databases are not updated and no new signatures are added.While Botnet IPs and Domain are listed in the Intrusion Prevention category, they are actually part of the Firmware &amp; General Updates contract.For more information, see Botnet C&amp;C domain blocking on page 2225 and IPS with botnet C&amp;C IP blocking on page 2330.</td></tr><tr><td>AntiVirus</td><td>Antivirus scanning continues to work, but the antivirus database is not updated and no new signatures are added.For more information, see Antivirus on page 2065.</td></tr><tr><td>Web and DNS Filtering</td><td>Category-based Web and DNS filtering stops working, as URLs and domains are sent to FortiGuard in real-time to determine the category.By default, all web and DNS traffic is dropped. If allowing website or DNS requests when a rating error occurs is enabled, then all web and DNS traffic passes through without filtering.If static URL or domain filtering is applied in a filter profile, those filters continue to work.Configurations where only specific URLs and domains are allowed and all others are blocked continue to work, but this is not a scalable solution blocking websites or performing category filtering.</td></tr><tr><td></td><td>For more information, see FortiGuard filter on page 2142 and FortiGuard category-based DNS domain filtering on page 2221.</td></tr><tr><td>Email Filtering</td><td>Spam filtering stops working, as it queries the FortiGuard spam filtering server in real-time to check spammer IP addresses and emails (except those that are locally configured), phishing URLs, spam URLs, spam email checksums, and spam submissions. Anti-spam signatures are not updated.Profile options based on local spam filtering continue to work.For more information, see Email filter on page 2355.</td></tr><tr><td>Outbreak Prevention</td><td>Outbreak prevention stops working, as it uses real-time lookups to the FortiGuard Global Threat Intelligence database.For more information, see FortiGuard outbreak prevention on page 2123.</td></tr><tr><td>Security Rating &amp; CIS Compliance</td><td>Paid security rating checks stop working. CIS security control mappings are also disabled.The Security Rating &amp; CIS Compliance component of the Attack Surface Security Rating entitlement is required to run paid security rating checks across all of the devices in the Security Fabric. They allow rating scores to be submitted to and received from FortiGuard for network ranking Without the Security Rating entitlement, only built-in security rating rules can be run. PSIRT-related vulnerability rules depend on the Firmware license support.For more information, see Security rating on page 4138.</td></tr><tr><td>Operational Technology (OT) Threat Definitions</td><td>OT Security Services signatures continue to work, but the database attack definitions are not updated and no new signatures are added. OT Security Services include application control and IPS signatures for OT applications and protocols.For example, if an IPS sensor enabled with OT Security Service signatures is used in a firewall policy, then the policy will continue to inspect matching traffic using the FortiGate's existing OT threat definition IPS signatures.For more information, see OT threat definitions on page 2317.</td></tr></table>

# FortiGate GovRamp support

A GovRamp FortiGate SKU entitles the FortiGate to use dedicated FortiGuard servers located in the United States. It also entitles customers to access their support tickets through a dedicated FortiCare service located in the United States. 

When you purchase a GovRamp FortiGate, you will receive a FortiGate that automatically boots up in GovRamp mode. It will contact the dedicated FortiGuard server to learn the rest of its entitlement. 

All FortiGuard services that are supported by the GovRamp device are United States-based and use a specific FQDN. The FortiGuard servers only support connections through Anycast. Any unused cloud services are disabled on the FortiGate. 

# Supported FortiGuard services

The following table lists supported FortiGuard services: 

<table><tr><td>Feature or service</td><td>FQDN</td><td>IP address</td></tr><tr><td>FortiGate firmware upgradeContract / License Update</td><td>update.fortinetgov.com</td><td>23.249.62.6</td></tr><tr><td>FortiGuard Query</td><td>guardservice.fortinetgov.com</td><td>23.249.62.16</td></tr><tr><td>Video Query</td><td>videoquery.fortinetgov.com</td><td>23.249.62.18</td></tr><tr><td>SDNS</td><td>sdns.fortinetgov.com</td><td>23.249.62.53</td></tr><tr><td>Geo IP address Database</td><td>gip.fortinetgov.com</td><td>23.249.62.16</td></tr><tr><td>Device Query</td><td>devquery.fortinetgov.com</td><td>23.249.62.16</td></tr><tr><td>Default DNS server</td><td></td><td>23.249.63.52 / 23.249.63.53</td></tr><tr><td rowspan="2">Default NTP server</td><td>ntp1.fortinetgov.com</td><td>23.249.63.60/23.249.63.61</td></tr><tr><td>ntp2.fortinetgov.com</td><td>23.249.63.62 23.249.63.63</td></tr></table>

# Unsupported FortiGuard services

The following lists the unsupported FortiGuard services: 

l FortiCare server connection 

l Central management to FortiManager or FortiGuard 

l Logging to FortiAnalyzer 

l FortiSandbox (FSA) and FSA Cloud configuration 

l FortiGuard DDNS service 

l FortiSwitch authorization 

l FortiExtender pre-authorization 

l Local FortiClient EMS 

l FortiClient EMS cloud 

l Product API: Device vulnerability on GUI device assets 

l Security fabric CSF: Configured as root 

l Security fabric CSF: Configured as leaf 

l Alert email - User must configure their own email server 

l FortiNDR 

l Email Filter query to RBL_SERVER (dnsbl.sorbs.net) 

l FortiToken server connection 

l Logging to FortiGate Cloud server 

l SD-WAN overlay 

l Activating FortiGate Cloud account 

l Regular FortiGuard DNS setting 

l FortiAP pre-authorization 

l Security rating under Security Fabric 

l Attack Surface Security Rating 

The following lists FortiGuard services that are subject to limitations: 

l Security Rating, FortiSwitch, FortiAP, FortiClient, FortiExplorer, and FortiNAC related automation stitch, trigger, or action 

# Blocking unsupported features on GovRamp devices

When trying to enable services that are not supported on GovRamp devices, an error will be returned in the GUI and CLI. Likewise, some features are hidden in the GUI if they are disabled for GovRamp devices. 

In the following example, the user attempts to enable FortiAnalyzer on a GovRamp FortiGate which is an unsupported service on GovRamp devices. 

# To view GovRamp device unsupported feature errors:

1. In the CLI, verify that the device has a GovRamp license: 

```txt
get system status   
Version: FortiGate-1101E v7.6.4, build3596,250820 (GA.F)   
First GA patch build date: 240724   
Current Security Level: High   
Firmware Signature: certified   
License Status: GovRAMP 
```

2. Test configuring the unsupported feature in the GUI: 

a. In the GUI, go to Security Fabric $>$ Fabric Connectors. 

b. Edit Logging & Analytics. 

c. Attempt to enable FortiAnalyzer. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/b3437f1241f83ca58cde64a7d355b2fdda6e10d5b87cd5df617444dc857cf86e.jpg)


An error is displayed and the Switch Controller feature is hidden. 

3. Test configuring the unsupported feature in the CLI: 

a. Attempt to enable FortiAnalyzer. 

```txt
config log fortianalyzer setting   
set status enable Cannot enable FortiAnalyzer logging when GovRAMP license is used. node_check_object fail! for status enable value parse error before 'enable' Command fail. Return code -39 
```

An error is displayed. 

# Disable all cloud communication

The FortiGate communicates with various services, such as FortiGuard download and query services and FortiCloud and other cloud related services to download service packages. It also makes queries for various real-time filtering capabilities, and performs logging and synchronization tasks. 

The communication statistics can be viewed in the GUI at System $>$ FortiGuard on the FortiGuard settings tab. The statistics can also be retrieved from the CLI: 

```markdown
# diagnose sys service-communication 
```

To disable these communications, use the following CLI command:: 

```txt
config system global set cloud-communication disable end 
```

When cloud-communication is disabled, the forticldd and updated daemons are shutdown and multiple settings are disabled. 

The following settings are automatically changed: 

```txt
config system global set fds-statistics disable   
end   
config system central-management set type none set include-default-servers disable   
end   
config system fortiguard set antivirus-force-off enable set outbreak-prevention-force-off enable set webfilter-force-off enable   
end   
config system email-server set server ''   
end   
config system ntp set ntpsync disable   
end 
```

```txt
config system autoupdate schedule
set status disable
end
config system autoupdate tunneling
set status disable
end
config log fortiguard setting
set status disable
end 
```

To reenable cloud communications, each individual setting must be changed after running the following CLI command: 

```txt
config system global set cloud-communication enable end 
```

For example, to reenable automatically connecting and logging in to FortiCloud: 

```txt
config system fortiguard set auto-join-forticloud enable end 
```

To reenable the email server: 

```txt
config system email-server set server "fortinet-notifications.com" set port 465 set security smtps   
end 
```

To reenable NTP synchronization: 

```txt
config system ntp set ntpsync enable end 
```

# AMQP-powered subscription notifications for FortiGuard

Fortinet Inc. leverages AMQP (Advanced Message Queuing Protocol) to deliver real-time update notifications to FortiGate devices. When enabled, this allows FortiGate to receive notifications directly from FortiGuard, eliminating the need for polling or persistent HTTP connections. By leveraging Fortinet Inc.'s cloud infrastructure, AMQP enables event-driven updates, reducing resource consumption and minimizing overhead. Notifications are pushed instantly to devices, ensuring proactive management and swift response to critical updates. 

The AMQP client daemon, fortimq, connects with the cloud server, fortimq-cloud. It works as a proxy for other FortiOS daemons to receive real-time updates for Fortinet Inc.'s cloud infrastructure. Once FortiGuard or an account or device-level contract is updated, fortimq-cloud publishes notifications to the FortiGate and triggers the update procedure. 

By default, fortimq stays idle until a feature explicitly subscribes to a topic, such as license alerts, database updates, and so on. When a subscription is created, fortimq: 

1. Connects to the cloud. 

2. Delivers updates automatically. 

3. Disconnects once all subscriptions are removed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/a4f8524591c48f1ccc0d7ebcb2658373adc605d702f0d305a18cdcbda01d6ce8.jpg)


The fortimq daemon requires the following pre-existing settings: 

```txt
config system fortiguard set fortiguard-anycast enable end   
config system global set cloud-communication enable   
end 
```

# CLI syntax

AMQP-powered subscription notifications for FortiGuard can be enabled and disabled in the CLI using the following command: 

```txt
config system fortiguard set subscribe-update-notification {enable | disable} end 
```

This command automatically creates the following subscriptions: 

l FortiGuard License Alerts 

l Database Update Notifications 

However, enabling subscribe-update-notification does not automatically disable persistent HTTP connections. If persistent-connection was manually enabled earlier, administrators should disable it after activating AMQP notifications to eliminate redundancy and reduce resource usage. Persistent HTTP connections can be disabled with the following command: 

```txt
config system fortiguard set persistent-connection disable end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/d361170eb0f86c99cc008c5e88d6f67b393555685a41ea5c02ff23d705076755.jpg)


Persistent HTTP connection is disabled by default on supported devices. 

fortimq status can be tested using the following command: 

```txt
diagnose test application fortimq <integer> 
```

# Example

The following example demonstrates enabling AMQP-powered subscription notifications and reviewing the logs. 

# To enable AMQP-powered subscription notifications for FortiGuard:

1. Enable AMQP-powered subscription notifications: 

```txt
config system fortiguard set subscribe-update-notification enable end 
```

2. Monitor fortimq activities: 

```markdown
# diagnose debug application fortimq -1 
```

After fortimq starts, it will remain idle: 

```txt
<672> 02 fortimq_event()-211: handle event: restart (start)  
<672> 08 fortimq_cleanup_unbound_payload_cb()-896  
<672> 04 fortimq_client_try_start_cb()-1556  
<672> 02 fortimq_event()-211: handle event: start-done (start)  
<672> 02 fsm_update_state()-200: update state: idle (start) 
```

It will leave the idle state when a feature explicitly subscribes to a topic: 

l Once a new contract is set in the FortiGate, fortimq will receive the following message from FortiGuard: 

<227> 08 fortimq_handle/basicdeliver()-1044: receive msg: delivery tag 1, channel 1 key FGD-LIC-UPDATE.TOKYO-APAC {"version":"1.0","type":"device_contract","geoloca   
... handle_fortimqLic_notifypacket[328]-version $= 1.0$ , type $\equiv$ device_contract handle_fortimqLic_notifypacket[375]-contracts[0]=[{"serial_number": "FG201E4QXXXXXX", "contract": ["AVDB-1-06-20260711:0:1:1:0", "COMP-1-20-20260711:0:1:1:0", "DLDB-1-06- 20260711:0:1:1:0", "ENHN-1-20-20260711:0:1:1:0", "FAIS-1-06-20260711:0:1:1:0", "FCSS-1-10- 20260711:0:1:1:0", "FGSA-1-06-20260711:0:1:1:0", "FMWR-1-06-20260711:0:1:1:0", "FRVS-1-06- 20260711:0:1:1:0", "FURL-1-06-20260711:0:1:1:0", "HDWR-1-05-20260711:0:1:1:0", "IOTH-1-06- 20260711:0:1:1:0", "ISSS-1-06-20260406:0:1:1:0", "NIDS-1-06-20260711:0:1:1:0", "SBCL-1-06- 20180716:0:1:1:0", "SPAM-1-06-20260711:0:1:1:0", "SPRT-1-20-20260711:0:1:1:0", "ZHVO-1-06- 20260711:0:1:1:0"]   
handle_fortimq LIC_notifypacket[404]-contract[O,12]=[ISSS-1-06-20260406:O:1:1:O] 

l Once a new FortiGuard database is deployed, fortimq will receive the following message from FortiGuard: 

```javascript
3087> 08 fortimq_handle/basicdeliver()-1044: receive msg: delivery tag 1, channel 2 key {"version":"1.0","type":"package","geolocation":"T 
```

```python
handle_fortimq_obj_notifyPacket[222]-version=1.0, type=package handle_fortimq_obj_notifyPacket[252]-version_string[0]=[07006000DBDBB00100-00003.01214] 
```

3. Review the fortimq status and bindings: 

```txt
# diagnose test application fortimq 1   
connection status: connected   
acct: 741008   
fqdn: qafortimq.fortinet.net   
port: 5671   
next-channel: 3   
msg count: 31   
attempts: 0   
# diagnose test application fortimq 3   
dump fortimq bindings:   
topic, queue, routing key, proc, pid, fd, cnt FGD-LIC_UPD 741008-FG201E4Q17901047 FGD-LIC-UPDATE.TOKYO-APAC updated 621 10 1 FGD-DB-UPD FGD-DB-UPDATE-STREAM none updated 621 10 30 
```

4. Review the results of the contract subscription: 

a. Review the push update for when the contract is triggered by the fortimq notification: 

```python
# diagnose debug application update -1  
has.pushNotification[690]-found notification for object=contract, version=00003.01214  
cached_action_add[1284]-Cached action, act=0000002, add=1743727203, update=1743727203, now=1743727207, adjust=-4.  
upd Daemon[1636]-Received update notification from ForitGuard.  
do_update[760]-Starting push UPDATE (not final retry)  
update_status_obj[787]-ISDB contract expiry=Sun Apr 5 17:00:00 2026  
upd_install pkg[1410]-ALCI000(alci) installed successfully 
```

b. Review the FortiGuard contract update result: 

diagnose test update info   
System contracts: ISDB,Sat Apr 4 2026   
SerialNumber $\equiv$ FG201E4QXXXXXX|Contract $=$ ...\*ISSS-1-06-20260406:0:1:1:0\* 

c. Review the event log: 

```txt
date=2025-04-03 time=17:40:27 eventtime=1743727227516567159 tz=-0700" logid="0100041000" type="event" subtype="system" level="notice" vd="root" logdesc="FortiGate update succeeded" status="update" msg="Fortigate notify update fcni=yes fsci=yes alci(0.00000) from 192.168.100.76:443" 
```

5. Review the results of the database subscription: 

a. Review the push update for when the database is triggered by the fortimq notification: 

```txt
# diagnose debug application update -1  
has.pushNotification[690]-found notification for object=dnsbot, version=00003.01214  
upd Daemon[1636]-Received update notification from ForitGuard.  
do_update[760]-Starting push UPDATE (not final retry)  
upd_install pkg[1410]-DBDB001(dnsbot) installed successfully 
```

b. Review the FortiGuard database update result: 

```txt
# diagnose autoupdate versions
Botnet Domain Database
Version: 3.01214 signed
Contract Expiry Date: Thu Jul 9 2026
Last Updated using notify update on Thu Apr 3 16:09:22 2025
Last Update Attempt: Thu Apr 3 16:09:22 2025
Result: Updates Installed 
```

c. Review the event log: 

```txt
date=2025-04-03 time=16:09:22 eventtime=1743721762115544351 tz=-0700" logid="0100041000" type="event" subtype="system" level="notice" vd="root" logdesc="FortiGate update succeeded" status="update" msg="Fortigate notify update fcni=yes fsci=yes dnsbot(3.01214) alci(0.00000) from 192.168.100.76:443" 
```

d. Review the record of fortimq notification regarding the FortiGuard database: 

# diagnose test update info   
Update Notification: total 4, last received at Thu Apr 3 17:41:05 2025 last notification: AVDB00201-00093.02170 AVDB00701-00093.02170 DBDB00100-00003.01214 FSCI00100-00000.00000 Support contract: pending-registration $= 255$ got_contract_info $\equiv 1$ account_id $\coloneqq$ [xxxx@fortinet.com] company $\equiv$ [Fortinet] industry $\equiv$ [Technology]   
User ID:XXXX   
GeoLocation: TOKYO-APAC 

# Feature visibility

Feature visibility is used to control which features are visible in the GUI. This allows features that are not in use to be hidden. Some features are also invisible by default and must be made visible before they can be configure in the GUI. 

The visibility of a feature does not affect its functionality or configuration. Invisible features can still be configured using the CLI. 

# To change the visibility of features:

1. Go to System $>$ Feature Visibility. 

2. Change the visibility of the features as required. 

For information about what settings each option affects, click on the $^ +$ icon to the right of the feature name. 

Changes are listed on the right side of the content pane. 

3. Click Apply. 

# Certificates

This section contains topics about uploading certificates and provides examples of how certificates may be used to encrypt and decrypt communications, and represent the identity of the FortiGate. This sections assumes that you have a high level understanding of the public key infrastructure (PKI) system, particularly how entities leverage trusted certificate authorities (CAs) to verify the authenticating party, and how public and private certificate keys work to secure communications. 

The certificates feature is hidden by default in FortiOS. In the GUI, go to System $>$ Feature Visibility and enable Certificates. 


Common certificate uses in FortiOS


<table><tr><td>Type</td><td>How to generate/import certificate</td><td>FortiGate Use Examples</td><td>Private Key1</td></tr><tr><td>Local Certificate</td><td>ACME, Self Sign, CSR, File Upload (PKCS #12 &amp; CER+PEM)</td><td>Client certificates: 
• Site-to-Site VPN 
• Dialup SSL VPN 
• Dialup IPsec VPN 
Server certificates: 
• HTTPS admin access 
• Protecting an SSL Server</td><td>Yes</td></tr><tr><td>Remote Certificate</td><td>File Upload</td><td>SAML 
• SP: Security Fabric &gt; Fabric 
Connectors &gt; Security Fabric Setup 
&gt; Advanced Options &gt; SP certificate 
• IdP: Security Fabric &gt; Fabric 
Connectors &gt; Security Fabric Setup 
&gt; Edit/create a SP &gt; IdP certificate</td><td>No</td></tr><tr><td>Local CA (and sub-CA)</td><td>Online SCEP, File Upload</td><td>SSL Inspection</td><td>Yes</td></tr><tr><td></td><td></td><td>Multiple Clients Connecting to Multiple Servers
·Security Profiles &gt; SSL/SSH
Inspection &gt; profile_name &gt; CA certificate</td><td></td></tr><tr><td>Remote CA</td><td>Online SCEP, File Upload</td><td>Enable FortiGate to trust certificates signed by the remote CA.
Example uses:
·LDAPs connection
·User authentication (policy &amp; admin access)
·FortiAnalyzer OFTP tunnel</td><td>No</td></tr></table>

1Certificates with a private key are uploaded in the following common formats: 

l Certificate and private key in one file (PKCS #12) 

l .PFX 

l Certificate and private key in separate files 

l Certificate: .CER, .DER 

l Key: .PEM 

l When using Certificate Signing Request (CSR), the private key remains on the FortiGate and the signed CSR is returned to the FortiGate to complete the cert $^ +$ key pair. 

l .CER 

See Import a certificate on page 3865 for more details. 

For additional capabilities and enhanced certificate management, please review the FortiAuthenticator Administration Guide and Cookbook. FortiManager can integrate with FortiAuthenticator to provide large scale FortiGate certificate deployment and management; see FortiManager Examples. 

The following topics provide information about certificates: 

l Automatically provision a certificate on page 3858 

l Generate a new certificate on page 3863 

l Regenerate default certificates on page 3864 

l Import a certificate on page 3865 

l Generate a CSR on page 3867 

l CA certificate on page 3870 

l Remote certificate on page 3871 

l Certificate revocation list on page 3871 

l Export a certificate on page 3872 

l Uploading certificates using an API on page 3873 

l Enrollment over Secure Transport for automatic certificate management on page 3893 

l ACME External Account Binding support on page 3904 

The following topics provide examples of how to use certificates: 

l Procuring and importing a signed SSL certificate on page 3878 

l Microsoft CA deep packet inspection on page 3880 

l Administrative access using certificates on page 3885 

l Creating certificates with XCA on page 3886 

l Basic site-to-site VPN with digital certificate on page 2663 

l Configuring FortiClient EMS on page 3995 

l Agentless VPN with certificate authentication on page 3108 

l Agentless VPN with LDAP-integrated certificate authentication on page 3114 

l Configuring certificates for SAML SSO on page 4128 

l Protecting an SSL server on page 2527 

l Using the default certificate for HTTPS administrative access on page 3536 

# Automatically provision a certificate

The Automated Certificate Management Environment (ACME), as defined in RFC 8555, is used by the public Let's Encrypt certificate authority (https://letsencrypt.org) to provide free SSL server certificates. The FortiGate can be configured to use certificates that are managed by Let's Encrypt, and other certificate management services, that use the ACME protocol. The server certificates can be used for secure administrator log in to the FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/2a81d42641032703b65a6315837405e2671fdfac0617be45fa72fb44a570159a.jpg)


ACME certificates do not support loopback interfaces. 

l The FortiGate must have a public IP address and a hostname in DNS (FQDN) that resolves to the public IP address. 

l The configured ACME interface must be publicly reachable, and port TCP/443 or TCP/80 must not be used by other services. 

l By default, the challenge is sent on TCP/80. By default, port 80 on the FortiGate redirects to TCP/443 for security purposes. 

l If TCP/443 is in use by a process on the FortiGate (such as HTTPS daemon), the ACME daemon will fall back to TCP/80 for the challenge. 

l If TCP/80 is also used by another service, the ACME process will fail. 

l If a VIP is in use on any of these ports, then the incoming ACME challenge will be processed by the VIP rather than the system/ACME daemon. 

A VIP can be intentionally used to allow servers behind the FortiGate to participate in the ACME process, and can also be used to forward ACME challenges to a management VDOM that is not directly reachable by the ACME service. 

l The Subject Alternative Name (SAN) field is automatically filled with the FortiGate DNS hostname. It cannot be edited, wildcards cannot be used, and multiple SANs cannot be added. 

# Security

FortiOS supports two forms of ACME challenge for Let's Encrypt: TLS-ALPN-01 (on TCP/443) and HTTP-01 (on TCP/80). By default, it uses the TLS-ALPN-01 challenge. See Challenge Types for an overview of the Let's Encrypt challenge types. 

# TLS-ALPN-01

This challenge requires the FortiGate to provide a self-signed certificate that includes specific requirements for ACME, such as SAN and acmeIdentifier. This self-signed certificate is often identified by security scans as an issue, but this is expected behavior for the TLS-ALPN-01 challenge. See RFC 8737 for details. 

# HTTP-01

As indicated by the lack of an s in the protocol name, HTTP-01 uses an unencrypted protocol (HTTP) to complete the challenge on TCP/80. This is often identified by security scans as an issue, but this is expected behavior. 

# Example

This example shows how to import an ACME certificate from Let's Encrypt, and use it for secured remote administrator access to the FortiGate. 

# To generate a certificate using ACME and Let’s Encrypt:

1. Go to System $>$ Certificates and click Create/Import $>$ Certificate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/5a05ba4b264508adb51914708e390653590ec1178abb667d131533390464a809.jpg)


2. Click Use Let's Encrypt. 

3. Set Certificate name to an appropriate name for the certificate. This is what is referenced when using the certificate in FortiGate configurations. 

4. Set Domain to the public FQDN of the FortiGate. 

5. Set Email to a valid email address. The email is not used during the enrollment process. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/b82def0b438a8788808f5470613e2cf10f2dac7a059cc886a3beaf00afbcefbe.jpg)


6. Click Create. 

7. Set the ACME interface, on which the ACME client will listen for challenges in order to provision and renew certificates. The challenge is how the certificate signing request is validated by Let's Encrypt. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/353a3a78094c1617299e6f1df9cf328d21b10bc1a77d494b17a549c4b0f98c81.jpg)


8. Click OK. Let's Encrypt provisions the certificate and the certificate is added to the certificate list in the Local Certificates section. 

9. Click View Details to verify that the FortiGate's FQDN is in the certificate's Subject: Common Name (CN). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/e18dc31808fc4fd026fcf9d2bd5dbff7f105f0427e8c11327aa46f7b151674ae.jpg)


# To import an ACME certificate in the CLI:

1. Set the interface that the FortiGate communicates with Let's Encrypt on: 

```txt
config system acme set interface "port1" end 
```

2. Make sure that the FortiGate can contact the Let's Encrypt enrollment server: 

execute ping acme-v02 api.letsencrypt.org PING ca80a1adb12a4fbdac5ffc6944e9a61.pacloudflare.com (172.65.32.248): 56 data bytes 64 bytes from 172.65.32.248: icmp_seq=0 ttl=60 time=2.0 ms 64 bytes from 172.65.32.248: icmp_seq=1 ttl=60 time=1.7 ms 64 bytes from 172.65.32.248: icmp_seq=2 ttl=60 time=1.7 ms 64 bytes from 172.65.32.248: icmp_seq=3 ttl=60 time=2.1 ms 64 bytes from 172.65.32.248: icmp_seq=4 ttl=60 time=2.0 ms --- ca80a1adb12a4fbdac5ffc6944e9a61.pacloudflare.com ping statistics --- 5 packets transmitted, 5 packets received, $0\%$ packet loss round-trip min/avg/max = 1.7/1.9/2.1 ms 

3. Configure the local certificate request: 

```txt
config vpn certificate local
edit "acme-test"
set enroll-protocol acme2
set acme-domain "test.ftntlab.de"
set acme-email "techdoc@fortinet.com"
next
By enabling this feature you declare that you agree to the Terms of Service at https://acme-v02 api.letsencrypt.org/directory
Do you want to continue? (y/n)y
end 
```

4. Verify that the enrollment was successful: 

```txt
# get vpn certificate local details acme-test  
path=vpncertificate, objname=local, tablename=(null), size=2632  
== [ acme-test ]  
Name: acme-test  
Subject: CN = test.ftntlab.de  
Issuer: C = US, O = Let's Encrypt, CN = R3  
Valid from: 2021-03-11 17:43:04 GMT  
Valid to: 2021-06-09 17:43:04 GMT  
Fingerprint: 9A:03:0F:41:29:D7:01:45:04:F3:16:C0:BD:63:A2:DB  
Serial Num: 03:d3:55:80:d2:e9:01:b4:ca:80:3f:2e:fc:24:65:ad:7c:0c  
ACME details:  
Status: The certificate for the managed domain has been renewed successfully and can be used (valid since Thu, 11 Mar 2021 17:43:04 GMT).  
Staging status: Nothing in staging 
```

5. Check the ACME client full status log for the CN domain: 

```javascript
diagnose sys acme status-full test.ftntlab.de { "name": "test.ftntlab.de", "finished": true, "notified": false, "last-run": "Thu, 11 Mar 2021 18:43:02 GMT", "valid-from": "Thu, 11 Mar 2021 17:43:04 GMT", 
```

```txt
"errors": 0,  
"last": {  
    "status": 0,  
    "detail": "The certificate for the managed domain has been renewed successfully and can be used (valid since Thu, 11 Mar 2021 17:43:04 GMT). A graceful server restart now is recommended.",  
    "valid-from": "Thu, 11 Mar 2021 17:43:04 GMT"  
},  
"log": {  
    "entries": [  
        "when": "Thu, 11 Mar 2021 18:43:05 GMT",  
        "type": "message-renewed"  
    ],  
    ...  
    {"when": "Thu, 11 Mar 2021 18:43:02 GMT",  
        "type": "starting"  
    }  
} 
```

# To exchange the default FortiGate administration server certificate for the new public Let's Encrypt server certificate in the GUI:

1. Go to System $>$ Settings. 

2. Set HTTPS server certificate to the new certificate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/a894220a44dec896ddb035b7ab03d123ae79303c1c817365d00c451d7f4ddbef.jpg)


3. Click Apply. 

4. Log in to the FortiGate using an administrator account from any internet browser. There should be no warnings related to non-trusted certificates, and the certificate path should be valid. 

# To exchange the default FortiGate administration server certificate for the new public Let's Encrypt server certificate in the CLI:

```txt
config system global set admin-server-cert "acme-test" 
```

end 

When you log in to the FortiGate using an administrator account there should be no warnings related to non-trusted certificates, and the certificate path should be valid. 

# Generate a new certificate

The FortiGate can generate a certificate using a pre-loaded, self-signed CA certificate: Fortinet_CA_SSL, instead of generating a CSR and providing it to a CA for signing. It is recommended that a server certificate from a well-known and trusted CA is used. 

# To generate a new certificate:

1. Go to System $>$ Certificates and select Create/Import $>$ Certificate. 

2. Click Generate Certificate. 

3. Set Certificate name to the name of the certificate. This is what is referenced when using the certificate in FortiGate configurations. 

4. Set the Common name (CN) for the certificate. The common name should match the FQDN or IP of the primary Agentless VPN interface. 

5. Optionally, set the Subject alternative name. 

6. Click Download CA Certificate to download the CA certificate so that it can be installed or imported to all the machines that need to trust this certificate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/3ed1a354ba0f38349814083eee85af59bc07df4e4ccd9f27720b5a5188662a3b.jpg)


7. Click Create. 

8. After the certificate is created, click Download Certificate to download the certificate. Click View Details to review the certificate details. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/36cd411a0cf0268e09e4255352499f783c8c77b9c4086eaf3dcca2c9ffc360dc.jpg)


9. Click OK. 

# Regenerate default certificates

The FortiGate includes default certificates that are generated the first time that the FortiGate is booted up. In some circumstances, it can be necessary to regenerate these certificates, such as when they are nearing expiry, or if the key becomes compromised. 

# To regenerate default certificates:

<table><tr><td colspan="2"># execute vpn certificate local generate default-gui-mgmt-cert</td></tr><tr><td colspan="2"># execute vpn certificate local generate default-ssl-ca</td></tr><tr><td colspan="2"># execute vpn certificate local generate default-ssl-ca-untrusted</td></tr><tr><td colspan="2"># execute vpn certificate local generate default-ssl-key-certs</td></tr><tr><td colspan="2"># execute vpn certificate local generate default-ssl-serv-key</td></tr><tr><td>default-Gui-mgmt-cert</td><td>Regenerate the default GUI management admin-server (Fortinet~-GUI_Server) certificate.</td></tr><tr><td>default-ssl-ca</td><td>Regenerate the default CA certificate (Fortinet_CA_SSL) used by SSL Inspection.</td></tr><tr><td>default-ssl-ca-untrusted</td><td>Regenerate the default untrusted CA certificate (Fortinet_CA-Untrusted) used by SSL Inspection.</td></tr><tr><td>default-ssl-key-certs</td><td>Regenerate the default RSA, DSA, ECDSA, and EdDSA key certificates for SSL resign:·Fortinet_SSL_DSA1024·Fortinet_SSL_DSA2048·Fortinet_SSL_ECDSA256·Fortinet_SSL_ECDSA384·Fortinet_SSL_ECDSA521</td></tr></table>

l Fortinet_SSL_ED448 

l Fortinet_SSL_ED25519 

l Fortinet_SSL_RSA1024 

l Fortinet_SSL_RSA2048 

l Fortinet_SSL_RSA4096 

default-ssl-serv-key 

Regenerate the default server key (Fortinet_SSL) used by SSL Inspection. 

# Import a certificate

You can upload a certificate to the FortiGate that was generated on its own. This is typical of wildcard certificates (*.domain.tld) where the same certificate is used across multiple devices (FGT.domain.tld, FAZ.domain.tld, and so on), but can also be used for individual certificates as long as the information provided to the signing CA matches that of the FortiGate. 

Any certificate uploaded to a VDOM is only accessible to that VDOM. Any certificate uploaded to the Global VDOM is globally accessible by all VDOMs. 

A signed certificate that is created using a CSR that was generated by the FortiGate does not include a private key, and can be imported to the FortiGate from a the management computer or a TFTP file server. 

There are three options: 

l Local certificate on page 3865 

l PKCS #12 certificate on page 3866 

l Certificate on page 3866 

# Local certificate

This option allows you to upload a single file and no key. Use it when you have created a CSR on the FortiGate (Generate a CSR on page 3867), as the key is generated as part of the CSR process and remains on the FortiGate. You must upload a .CER file. 

# To import a local certificate in the GUI:

1. Go to System $>$ Certificates and select Create/Import $>$ Certificate. 

2. Click Import Certificate. 

3. Set Type to Local Certificate. 

4. Click Upload, and locate the certificate on the management computer. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/97090e1e447ee32c1202a8a608e20bb8d2b843650c0b9334c3a97034a328a7bd.jpg)


5. Click Create, then click OK on the confirmation page. 

# To import a local certificate in the CLI:

execute vpn certificate local import tftp <filename> <tftp_IP> cer 

# PKCS #12 certificate

This option takes a specific certificate file type that contains the private key. The certificate is encrypted and a password must be supplied with the certificate file. PKCS #12 certificates are .PFX files. 

# To import a PKCS #12 certificate in the GUI:

1. Go to System $>$ Certificates and select Create/Import $>$ Certificate. 

2. Click Import Certificate. 

3. Set Type to PKCS #12 Certificate. 

4. Click Upload, and locate the certificate on the management computer. 

5. Enter the password, then confirm the password. 

6. Optionally, customize the Certificate name. 

7. Click Create, then click OK on the confirmation page. 

# To import a PKCS #12 certificate in the CLI:

execute vpn certificate local import tftp <filename> <tftp_IP> p12 <password> 

# Certificate

This option is intended for certificates that were generated without using the FortiGate’s CSR. Because the certificate private key is being uploaded, a password is required. This option is similar to PKCS #12 certificate, but the certificate and key file are separate files, usually .CER and .PEM files. 

# To import a certificate in the GUI:

1. Go to System $>$ Certificates and select Create/Import $>$ Certificate. 

2. Click Import Certificate. 

3. Set Type to Certificate. 

4. In the Certificate field, click Upload, and locate the certificate on the management computer. 

5. In the Key file field, click Upload, and locate the key file on the management computer. 

6. Enter the password, then confirm the password. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/c7f92cb84d9f9d77551ca8bd68b4e4fcfe7959d3796aad692dcc6308c2269b6a.jpg)


7. Optionally, customize the Certificate name. 

8. Click Create, then click OK on the confirmation page. 

To import a certificate that requires a private key to a VDOM, or when VDOMs are disabled: 

```txt
config vpn certificate {local | ca | remote | ocsp-server | crl} 
```

Refer to the FortiOS CLI Reference for detailed options for each certificate type (local, CA, remote, OSCP server, CRL). 

To import a global certificate that requires a private key when VDOMs are enabled: 

```txt
config certificate {local | ca | remote | crl} 
```

This command is only available when VDOMs are enabled. For details, see the FortiOS CLI Reference. 

# Generate a CSR

Certificate signing requests (CSRs) are used to generate a certificate which is then signed by a CA to create a chain of trust. The CSR includes details about the FortiGate and its public key. A CSR is not strictly necessary; some CAs allow you to provide the details of the FortiGate manually, but a CSR helps streamline the process. 

# To generate a CSR in the GUI:

1. Go to System $>$ Certificates and select Create/Import $>$ Generate CSR. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/d51ee9918d8da78e1bd43f98f56bae35614c577c5262fa2e21010b0789e266f2.jpg)


2. Enter the following information: 

<table><tr><td>Certificate Name</td><td>Enter the certificate name; this is how it will appear in the Local Certificates list.</td></tr><tr><td>Subject Information</td><td>Specify an ID type: host IP address, domain name (FQDN), or email address.</td></tr><tr><td>Optional Information</td><td>Although listed as optional, we recommended entering the information for each field in this section.
If you are generating a CSR for a third-party CA, you need to insure that these values reflect those listed for your company or organization at said certificate authority. If you are generating a certificate for a Microsoft CA, you need to check with the administrator regarding these values.</td></tr><tr><td>Organization Unit</td><td>Enter the name of the organizational unit under which the certificate will be issued.</td></tr><tr><td>Organization</td><td>Enter the overall name of the organization.</td></tr><tr><td>Locality(City)</td><td>Enter the city where the SSL certificate is located.</td></tr><tr><td>State / Province</td><td>Some issuers will reject a CSR that has an abbreviated state or province, so enter the full name of the state or province.</td></tr><tr><td>Country / Region</td><td>Enable the option and select the country from the dropdown.</td></tr><tr><td>E-Mail</td><td>Enter the email address of the technical contact for the SSL certificate that is being requested.</td></tr><tr><td>Subject Alternative Name</td><td>This field allows multiple domains to be used in an SSL certificate. Select from email addresses, IP addresses, URIs, DNS names, and so on.</td></tr><tr><td>Password for private key</td><td>If supplied, this is used as an encryption password for the private key file.</td></tr><tr><td>Key Type</td><td>Select RSA or Elliptic Curve.</td></tr><tr><td>Key Size</td><td>When Key Type is RSA, select 1024, 1536, 2048, or 4096 for bit-size/strength. We recommend using at least 2048 if your CA can issue certificates of that size.</td></tr><tr><td>Curve Name</td><td>When Key Type is Elliptic Curve, select the elliptic curve type: secp256r1, secp384r1, or secp521r1.</td></tr><tr><td>Enrollment Method</td><td>Select one of the following methods that determines how the CSR will be signed.
· File Based: this will generate a certificate in the certificate menu under Local Certificate, which differs from the existing ones because it has no Subject, Comments, Issuer, or Expires values in the table. It will also show a Pending status because it is only a CSR at the moment and cannot function as a certificate just yet. You can download the CSR to provide to a CA for signing. If you open the CSR file, it should look similar to this:
-----BEGIN CERTIFICATE REQUEST--------MIIC7jCCAdYCAQAwgZUxCzAJBgNVBAYT (... )HEKjDX+Hg=-----
-----END CERTIFICATE REQUEST--------Next. the CSR file is supplied to a CA for signing and the returned file from the CA should be in .CER format. This file is then uploaded to the FortiGate by going to System &gt; Certificates &gt; Import &gt; Local Certificate and uploading the CER file.
· Online SCEP: the Simple Certificate Enrollment Protocol (SCEP) allows devices to enroll for a certificate by using a URL and a password. The SCEP server works as a proxy to forward the FortiGate's request to the CA and returns the result to the FortiGate (setting up an SCEP server is beyond the scope of this topic). Once the request is approved by the SCEP server, the FortiGate will have a signed certificate containing the details provided in the CSR.</td></tr></table>

# 3. Click OK.

The CSR generated, and can be downloaded from the local certificate list. 

# To generate a CSR in the CLI:

# execute vpn certificate local generate cmp-ec <certificate_name> <key_size> <server> <path> <server_certificate> <auth_certificate> <user> <password> <subject> [SANs] [source_IP] 

<table><tr><td colspan="2"># execute vpn certificate local generate cmp-rsa &lt;certificate_name&gt; &lt;key_size&gt; &lt;server&gt; &lt;path&gt; &lt;server_certificates&gt; &lt;auth_certificates&gt; &lt;user&gt; &lt;password&gt; &lt;subject&gt; [SANs] [source_IP]</td></tr><tr><td colspan="2"># execute vpn certificate local generate ec &lt;certificate_name&gt; &lt;curve_name&gt; &lt;subject&gt; &lt;country&gt; &lt;state/province&gt; &lt;city&gt; &lt;organization&gt; &lt;OU&gt; &lt;email&gt; [SANs] [options]</td></tr><tr><td colspan="2"># execute vpn certificate local generate rsa &lt;certificate_name&gt; &lt;key_size&gt; &lt;subject&gt; &lt;country&gt; &lt;state/province&gt; &lt;city&gt; &lt;organization&gt; &lt;OU&gt; &lt;email&gt; [SANs] [options]</td></tr><tr><td>cmp-ec</td><td>Generate an ECDSA certificate request over CMPv2. To enable SSL/TLS, append https:// to the server address.</td></tr><tr><td>cmp-rsa</td><td>Generate a RSA certificate request over CMPv2. To enable SSL/TLS, append https:// to the server address.</td></tr><tr><td>ec</td><td>Generate an elliptic curve certificate request.</td></tr><tr><td>rsa</td><td>Generate a RSA certificate request.</td></tr></table>

# CA certificate

FortiGates come with many CA certificates from well-known certificate authorities pre-installed, just as most modern operating systems like Windows and MacOS. Use this option to add private CA certificates to the FortiGate so that certificates signed by this private CA are trusted by the FortiGate. 

For example, a private CA can be used when two FortiGates are establishing a site-to-site VPN tunnel using a certificate not signed by a public or trustworthy CA, or for your LDAPS connection to your corporate AD server that also uses a certificate signed with a private CA in your domain. It is very common to upload a private CA when using PKI user authentication, since most PKI user certificates will be signed by an internal CA. 

# To import a CA certificate in the GUI:

1. Go to System $>$ Certificates and select Create/Import $>$ CA Certificate. 

2. Set the Type to Online SCEP or File. 

l Online SCEP: Enter the URL of the SCEP server and optionally, the Optional CA Identifier. The FortiGate contacts an SCEP server to request the CA certificate. 

l File: Upload the CA certificate file directly from the management computer. 

3. Click OK. 

# To import a CA certificate in the CLI:

<table><tr><td># execute vpn certificate ca import auto &lt;CA_server&gt; [identifier] [source_ip] [fingerprint]</td></tr><tr><td># execute vpn certificate ca import bundle &lt;filename&gt; &lt;tftp_IP&gt;</td></tr><tr><td># execute vpn certificate ca import tftp &lt;filename&gt; &lt;server_address&gt;</td></tr></table>

```txt
execute vpn certificate ims_ca import tftp <filename> <server_address> 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>auto</td><td>Import CA certificate via SCEP.</td></tr><tr><td>bundle</td><td>Import certificate bundle from a TFTP server.</td></tr><tr><td>tftp</td><td>Import CA certificate from a TFTP server.</td></tr></table>

In proxy mode, when building a certificate chain, WAD will consider user-installed CA certificates before falling back to searching CA certificates from FortiGuard or built-in certificates. 

# Remote certificate

Remote certificates are public certificates and contain only the public key. They are used to identify a remote device. For example, when configuring your FortiGate for SAML authentication with the FortiGate as an identity provider (IdP), you can optionally specify the service provider (SP) certificate. However, when configuring your FortiGate as a SP, you must specify the certificate used by the IdP. Both these certificates can be uploaded to the FortiGate as a remote certificate, since the private key is not necessary for its implementation. 

# To upload a remote certificate in the GUI:

1. Go to System $>$ Certificates and select Create/Import $>$ Remote Certificate. 

2. Upload the remote certificate file directly from the management computer. 

3. Click OK. 

# To upload a remote certificate in the CLI:

```txt
execute vpn certificate remote import tftp <file_name> <server_address> 
```

# Certificate revocation list

Because it is not possible to recall a certificate, the certificate revocation list (CRL) details certificates signed by valid CAs that should no longer be trusted. Certificates may be revoked for many reasons, such as if the certificate was issued erroneously or if the private key of a valid certificate has been compromised. 

# To import a CRL in the GUI:

1. Go to System $>$ Certificates and select Create/Import > CRL. 

2. Set the Import Method to File Based or Online Updating. 

l File Based: Upload the CRL file directly from the management computer. CAs publish files containing the list of certificates that should no longer be trusted. 

l Online Updating: This is the preferred method to keep the list of revoked certificates up to date. Configure the protocols as required. 

l HTTP: Enter the URL of the HTTP server. 

l LDAP: Select the LDAP Server and enter the Username and Password. 

l SCEP: Select the Certificate and enter the URL of the SCEP server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/9c185f044e2f92fb3ca1da40daccfbb3c46075e24e270cc43a0bfa00fff76615.jpg)


3. Click OK. 

To import a CRL in the CLI: 

```txt
execute vpn certificate cr1 import auto <CRL_name> 
```

# Export a certificate

Certificates can be downloaded to the management computer in the GUI and exported to a TFTP server in the CLI. 

# To back up a certificate in the GUI:

1. Go to System $>$ Certificates. 

2. Select the certificate from the list. 

3. Click Download. 

4. Save the file to the management computer. 

# To export the certificate in the CLI:

```txt
execute vpn certificate ca export tftp <certificate_name> <filename> <tftp_IP> 
```

```txt
execute vpn certificate local export tftp <certificate_name> <file_type> <filename> <tftp_server> 
```

```txt
execute vpn certificate remote export tftp <certificate_name> <filename> <tftp_server> 
```

# Uploading certificates using an API

There are several API methods to upload a certificate based on the type and purpose of the certificate. The parameters of each method are available options, and some methods do not require all parameters to upload the certificate. 

When uploading a certificate to the FortiGate using API, the certificate must be provided to the FortiGate in Base64 encoding. You must create a REST API user to authenticate to the FortiGate and use the generated API token in the request. 


api/v2/monitor/vpn-certificate/ca/import


```json
{
    "import_method": "[file|scep]", "scep_url": "string",
    "scep_ca_id": "string",
    "scope": "[vdom*|global]", "file_content": "string"
} 
```


api/v2/monitor/vpn-certificate/crl/import


```json
{
    "scope": "[vdom*|global]", 
    "file_content": "string"
} 
```


api/v2/monitor/vpn-certificate/local/import


```json
{
    "type": "[local|pkcs12|regular]", 
    "certname": "string", 
    "password": "string", 
    "key_file_content": "string", 
    "scope": "[vdom*|global]", 
    "acme-domain": "string", 
    "acme-email": "string", 
    "acme-ca-uri": "string", 
    "acme-rsa-key-size": 0, 
    "acme-renew-window": 0, 
    "file_content": "string" 
```


api/v2/monitor/vpn-certificate/remote/import


```javascript
{ "scope": "[vdom\*|global]", 
```

```jsonl
"file_content": "string" } 
```


api/v2/monitor/vpn-certificate/csr/generate


```json
{
    "certname": "string",
    "subject": "string",
    "keytype": "[rsa|ec]", 
    "keysize": [1024|1536|2048|4096],
    "curvename": "[secp256r1|secp384r1|secp521r1]", 
    "orgunits": [
        "string"
    ],
    "org": "string",
    "city": "string",
    "state": "string",
    "countrycode": "string",
    "email": "string",
    "sub_alt_name": "string",
    "password": "string",
    "scep_url": "string",
    "scep_password": "string",
    "scope": "[vdom*|global"]
} 
```

# Example

In this example, a PKCS 12 certificate is uploaded as a local certificate using Postman as the API client. PowerShell is used for the Base64 encoding. 

# To upload a PKCS 12 certificate using an API:

1. In PowerShell , encode the PKCS 12 certificate to Base64: 

```powershell
cd C:\users\username\desktop
$pkcs12cert = get-content 'C:\users\path\to\certificate\certificatename.p12' -Encoding Byte
[System.Convert]::ToBase64String($pkcs12cert) | Out-File 'base12codedcert.txt' 
```

These three lines of code do the following: 

a. Changes to working directory to the location where the encoded certificate will be created. In this example, it is the desktop. 

b. Creates a variable called pkcs12cert and defines it as the certificate file by specifying the full path to the certificate. 

c. Creates a text file called base12encodedcert at the location specified in the first step. You will copy and paste the contents of this as file_content later in Postman. 

2. Generate an API token on the FortiGate by creating a REST API user. See Generate an API token on the Fortinet Developer Network. A subscription to the Fortinet Developer Network is required to view this topic. 

# 3. Open Postman and create a new request:

a. Click the $^ +$ . 

b. Click the Authorization tab and in the Type dropdown, select API Key. 

c. For Key, enter access_token and enter the Value for the API user. 

d. For Add to, select Query Params. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/06541c54bbdd82ce2f209642a3b8f11976ae31b6a40c3103fa7151228d905de7.jpg)


4. In the HTTP request dropdown, change the request from GET to POST, and enter the FortiGate’s IP address and the URL of the API call. 

5. Click the Body tab, and copy and paste the API parameters. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/0ca6ef352292dd3069bc19a8b68b3994d97a709cfb05738a04871d22c923cbf2.jpg)


6. Remove unnecessary parameters (ACME related parameters and key_file_content) and enter the correct settings for your certificate. Copy and paste the contents of the file generated by PowerShell earlier into file_content. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/e9be0ef981afba5c2a6596db6d75ad592cf3375a249d4586779261d047590f23.jpg)


7. Click Send. The lower window will return the results. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/019260e055a5ed7efdf1d846fb133b76a02d43f12d4bb3908c7ed27b31b32545.jpg)


8. In FortiOS, go to System $>$ Certificates and verify that the uploaded certificate is shown in the table (api_ crt). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/bf727d1db633e7dd973ee9ccb4f06fe5b7193bd176ef1f97e36f52b07fb73a99.jpg)


# To debug using the HTTPS daemon:

```txt
# diagnose debug reset
# diagnose debug enable
# diagnose debug application httpsd -1 <output>
# diagnose debug disable 
```

# Procuring and importing a signed SSL certificate

A signed SSL certificate can be used when configuring Agentless VPN, for administrator GUI access, and for other functions that require a certificate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/a942953ab689d0158b170ccd1c4ee5e5b5ee0554e4f59e29be9b057a449f9062.jpg)


Before creating a certificate, you must have a registered domain. With a valid FortiGuard subscription, FortiDDNS can be used to register a domain; see DDNS on page 343 for more information. 

Follow these instructions to purchase, import, and use a signed SSL certificate: 

l Obtain, setup, and download an SSL certificate package from a certificate authority 

l Generate a CSR 

l Import the signed certificate into your FortiGate 

l Configure your FortiGate to use the signed certificate 

# Obtain, setup, and download an SSL certificate package from a certificate authority

SSL certificate packages can be purchased from any Certificate Authority (CA), such as DigiCert, GoDaddy, or GlobalSign. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/13431a8eade5513c3701615da09009f53cc00d02ebb4b95b0639bfb38f5759db.jpg)


Let's Encrypt can be used to generate a free, trusted SSL certificate. See Automatically provision a certificate on page 3858 for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/74e04a1a6f02be12e8ae259bb013715a2379b6c306333692e81defce0801f094.jpg)


A third party CA might not sign a certificate with an intranet name or IP address. For details, see Can I request a certificate for an intranet name or IP address? 

The process for purchasing, setting up, and downloading a certificate will vary depending on the CA that is used, and if a CSR must be generated on the FortiGate. 

# To purchase a certificate package:

1. Create an account with your chosen vendor, or use the account that you used to purchase your domain. 

2. Locate the SSL Certificates page. 

3. Purchase a basic SSL certificate for domain validation only. If required, a more secure SSL certificate can be purchased. 

4. If required, load the CSR, either by uploaded the text file or copying and pasting the contents into the requisite text box. See Generate a CSR on page 3879 for information on generating the CSR on the FortiGate. 

5. If required, set the server type to Other. 

6. Verify the certificate per the requirements of the CA. 

7. Download the signed certificate to your computer. 

8. Import the signed certificate into your FortiGate; see Import the signed certificate into your FortiGate on page 3879. 

# Generate a CSR

Some CAs can auto-generate the CSR during the signing process, or provide tools for creating CSRs. If necessary, a CSR can be created in your FortiGate device’s GUI. 

# To generate a CSR on your FortiGate:

1. Go to System $>$ Certificates and select Create/Import $>$ Generate CSR. 

2. Configure the CSR: 

l Ensure that the certificate has a unique name. 

l Set the ID Type to Domain Name and enter a Domain Name. 

l An email address is required. 

l Ensure that the Key Size is set to 2048 Bit. 

l Set the Enrollment Method to File Based. 

3. Click OK. 

The CSR will be added to the certificate list with a status of PENDING. 

4. In the certificate list, select the new CSR then click Download to save the CSR to your computer. 

The CSR file can be opened in any text editor, and will resemble the following: 

```pem
-----BEGIN CERTIFICATE REQUEST-----  
MIICuTCCAaECAQAwSzEcMBoGA1UEAxMTZm9ydGlzc2x2cG5kZW1vLmNvbTERmCKGSQGSIB3DQEJARYcZm9ydGlzc2x2cG5kZW1vQGZvcnRpbmV0LmNvbTCCASIwDQYJKoZIhvcNAQEBBQADggEPADCCAQcGgEBAMtnpNoR20NH2+UEX/NsyCmZhQqc4af3Be1u9iOoNbo9Fk42gw47r71moAN+1jTL/Tcp3hRhXtpgoI7Zh3vjZnBbD2wwU80wU7d1h5MULyMehR9r4T60AJ14KbKPt5u90r5SpIb6mM10IKvzMncuRS66rW1St0KPmp/f6QjpjMrthnyJkCejgyTA1YwwNuT9BcO6PTkxBqVMLaRP6TUH6He9uh0x1Cj/5tzvSdAozZIR2moMieQy0Nd6oQcpdzaB9QN41+cZ0lUXRCMPoH7E4KUe3/Gnis+NMdQ8rIBijvWCXRkj20wb6sUEjAGJKxcX1qVHWYCKWX16Owejmcc4ipkCAwEAAApMCcGCSqGSIB3DQEJDjEAMBgwcQYDVROLTBAIwADALBgNVHQ8EBAMCBaAwDQJYKoZIhvcNAQLBQADggEBAJKhtz2BPIKeHH9HcJKnfBKL+a6vu1l+1sW+YqnyD+3oR9ec0eCmLnPxyyxxsVel/tRsUg4DTfmooLNDhOjgfMsWxAGUQgrDH2k87cw6kiDAPCqv1b+hFPNKZQSd09+HXAvOpXrM1rw5YdSaoRnau6Q02yUIYennKTIZFIFscgh1mk4FSemb12DhPF+QydDCGDgtqnQbfx1DC0Wmdcmxwa/0ZktoQhhhEbYgJ207l4TMqOxs/qAZgwJ1SNGBALLA2AxkIRUMKUteDxDz0QE8xNrvZpLTbWCNIpYJdRRqSd5C1w2VF4CFgugTjFaJ13kYmBimeMRQsftjLV5AxN+bUUsnQ=-----END CERTIFICATE REQUEST----- 
```

# Import the signed certificate into your FortiGate

# To import the signed certificate into your FortiGate:

1. Unzip the file downloaded from the CA. 

There should be two CRT files: a CA certificate with bundle in the file name, and a local certificate. 

2. Import the local certificate: 

a. Go to System $>$ Certificates and select Create/Import $>$ Certificate. 

b. Click Import Certificate. 

c. Set Type to Local Certificate, upload the local certificate file, then click Create. See Local certificate on page 3865 for more information. 

The status of the certificate will change from PENDING to OK. 

3. Import the CA certificate: 

a. Go to System $>$ Certificates and select Create/Import $>$ CA Certificate. 

b. Set the Type to File, upload the CA certificate file, then click OK. See CA certificate on page 3870 for more information. 

The CA certificate will be listed in the CA Certificates section of the certificates list. 

# Configure your FortiGate to use the signed certificate

After the signed certificates have been imported, you can use it when configuring Agentless VPN, for administrator GUI access, and for other functions that require a certificate. 

# To configure your FortiGate to use the signed certificate for Agentless VPN:

1. Go to VPN > Agentless VPN Settings. 

2. Set Server Certificate to the new certificate. 

3. Configure other settings as needed. 

4. Click Apply. 

For more information on configuring Agentless VPN, see Agentless VPN on page 3065. 

# To configure using the certificate for administrator GUI access in the CLI:

```txt
config system global set admin-server-cert fortisslpndemo end 
```

# To change the certificate that is used for administrator GUI access in the GUI:

1. Go to System $>$ Settings. 

2. In the Administration Settings section, change HTTPS server certificate as needed. 

3. Click Apply. You will be logged out of FortiOS. 

# Microsoft CA deep packet inspection

In most production environments, you want to use a certificate issued be your own PKI for deep packet inspection (DPI). This is due to the trust relationship involved with certificates and the access (trust) they are given. As such, it is extremely important to take precautions that these certificates are not misused and in the event that they are compromised, you retain the ability to revoke their validity. 

Microsoft PKI best practice utilizes a two-tier system where a Root CA signs a sub-CA (or Issuing CA, named after its role), and this Sub-CA is used to sign (sometimes referred to as generate) end-entity 

certificates, such as the certificate used by FortiGates for DPI. The purpose of this two tier system is to keep the Root CA offline so that the private key of the Root CA is better protected from being compromised. 

If a sub-CA becomes compromised, it can be removed from the PKI. If the Root CA becomes compromised, the entire PKI must be replaced. Therefore, the following steps take place on a sub-CA of the Root CA for your organization. 

Complete the following steps to create your own sub-CA certificate and use it for DPI: 

1. Create a Microsoft sub-CA certificate 

2. Export the certificate and private key 

3. Import the certificate and private key into the FortiGate 

4. Configure a firewall policy for DPI 

5. Verify that the sub CA certificate is being used for DPI 

The FortiGate firewall uses information in the original web server certificate (e.g. www.google.com), then issues a new certificate signed by the DPI certificate. The FortiGate then sends this new certificate along with the issuing DPI certificate to the client's web browser when the SSL session is being established. 

The browser verifies that the web server certificate (e.g.www.google.com) was issued by a valid CA, then looks for the issuing CA of the DPI certificate in its local trusted Root-CA store to complete the path to trusted Root-CA. In this case, the issuing CA is a sub-CA of the Root-CA. The end device will need a trust chain to ensure it understands that this sub-CA is approved by the Root-CA that the device trusts. 

The Root-CA certificate is normally deployed to all client PCs in the Windows domain, so the client can complete the certificate path up to a trusted root CA. Note that this is the public key of the Root-CA. The FortiGate now controls and can inspect the two HTTPS sessions: one with the external web server, and one with the client PC. 

# Create a Microsoft sub-CA certificate

A Microsoft sub-CA certificate can be created directly on a Microsoft sub-CA server, or remotely using a web browser. 

Creating a certificate remotely requires that the web enrollment option is configured on the Microsoft sub-CA server. Remote certificate requests require HTTPS; requests are not allowed with HTTP. 

# To create a Microsoft sub CA certificate remotely:

1. Open a web browser and go to one of the following URLs: 

l https://<FQDN-CA-server>/CertSrv 

l https://<IP-CA-server>/CertSrv 

2. Log in to a domain administrator account that has web enrollment rights. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/9d6683d2a386e5a1cec5f7d1f2e6c9187a6377039c80b5b60596cfc1b9bbac4e.jpg)


3. Click Request a certificate. 

4. Click advanced certificate request. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/f4ec5366b9e7497935b512dfc295666d8941e5d9cfd34cc9a9d85808cdfd4cb6.jpg)


5. Click Create and submit a request to this CA, then click Yes in the Web Access Confirmation warning. 

6. For the Certificate Template, select Subordinate Certification Authority. 

7. Enable Mark keys as exportable. 

8. Fill out the remaining information according to your security policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/d6aa201487607232d0d47253a5836130b6dcc98d5c33f79a5a6df36547f9e934.jpg)


9. Submit the request. 

10. Click Yes in the Web Access Confirmation warning. 

11. Click Install this certificate. 

The certificate and private key are located in the current user's certificate store. 

# Export the certificate and private key

# To export the certificate and private key:

1. Open the Microsoft Management Console (MMC) and add the Certificate Snap-in. 

2. Go to the user's certificate store to locate the sub CA certificate that you just installed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/a4c896ddabe2d96f69fbb46bf4795b842820980ecaf6dde701aba3413ced8986.jpg)


3. Right-click the certificate and select All Tasks $>$ Export. 

4. Click Next to start the Microsoft Certificate Export Wizard. 

5. Follow the steps in the wizard: 

l When asked, select Yes, export the private key. 

l Only the PKCS #12 (.PFX) format is available, and it requires a password. 

l When selecting the encryption type, select TripleDES-SHA1 if you are using an older version of FortiOS (5.6.9 and earlier). Otherwise, select AES256-SHA256. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/797bf3d27be6c1db8f861f15fddc4d2aa69b7c7f9a4b78f64f6e5da8e4abae2b.jpg)


6. Complete the wizard, and save the DPI certificate to a local folder. 

# Import the certificate and private key into the FortiGate

The certificate can be imported from the local computer using the GUI, or from a TFTP server using the CLI. After importing the certificate, you can view it in the GUI to verify that it was successfully imported. 

# To import the certificate and private key into the FortiGate in the GUI:

1. Go to System $>$ Certificates and select Create/Import $>$ Certificate. 

2. Click Import Certificate. 

3. Set Type to PKCS #12 Certificate. 

4. Click Upload, and locate the certificate on the management computer. 

5. Enter the password, then confirm the password. 

6. Optionally, customize the Certificate name. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/67f1db7451e6aa44670ec1b3e36200c7d99eaf9dc5940e8ee6ba20c44a105acb.jpg)


7. Click OK. 

To import the certificate and private key into the FortiGate in the CLI: 

execute vpn certificate local import tftp fsso2019subca-AES256.pfx <tftp_IP> p12 <password> 

# To verify that the certificate was imported:

1. Go to System $>$ Certificates. 

2. Locate the newly imported certificate in the table. 

3. Select the certificate and click View Details to view the certificate details. 

# Configure a firewall policy for DPI

The certificate is used in an SSL/SSH inspection profile that is then used in a firewall policy. 

# To configure a firewall policy for DPI:

1. Go to Security Profiles $>$ SSL/SSH Inspection and click Create New. 

2. Configure the inspection profile, selecting the new certificate 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/264e42848de4a64e690901d29c8bf0fafbd285c2d51cf4ddf932d5d31bebe882.jpg)


3. Click Apply. 

4. Go to Policy & Objects $>$ Firewall Policy. 

5. Create a new policy, or edit an existing policy. 

6. In the SSL Inspection field, select the new SSL inspection profile. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/a768f095dad627962b3c84064fe48dfe996116209a7efa32fde5926beb691ea8.jpg)


7. Configure the remaining settings as needed. 

8. Click OK. 

# Verify that the sub CA certificate is being used for DPI

You can verify that the certificate is being used for resigning web server certificates when a user connects to an external HTTPS website. 

# To verify that the certificate is being used:

1. On a client PC that is behind the FortiGate, go to an external HTTPS website. When connecting to the website, no certificate warning should be shown. 

2. In your web browser, view the certificate and certificate path. The methods for doing this vary depending on the browser. See your browsers documentation for information. 

# Administrative access using certificates

Certificates can be used for administrative authentication. 

Generated key pairs can also be used for this authentication. See Public key SSH access on page 3443 for information about generating a key pair. 

# To log in to the FortiGate with a certificate private key:

1. On the PC, generate a certificate. 

2. In FortiOS, import the PEM file for the remote certificate: 

# execute vpn certificate remote import tftp certificate.pem 172.16.200.55 

3. Display the imported remote certificate: 

```ruby
config certificate remote edit "REMOTE_Cert_1" next end 
```

4. Apply the remote certificate to the administrative user: 

```txt
config system admin  
edit "admin1"  
set accprofile "prof_admin"  
set vdom "root"  
set ssh-certificate "REMOTE_Cert_1"  
set password ***  
next  
end 
```

5. On the PC, verify that the administrator can log in to the FortiGate with the SSH certificate: 

```txt
root@PC05:~# ssh -i certificate-private.pem admin1@172.16.200.1  
FortiGate-101F $ get system status  
Version: FortiGate-101F v7.0.2, build0234, 211019 (GA) 
```

# Creating certificates with XCA

This topic explains how to generate various certificates to be used in conjunction with a FortiGate, including: 

l CA certificate 

l Signing server and client certificates 

l Issuing subordinate CAs for deep inspection 

l Server certificate 

l SSL/TLS web administration authentication 

l VPN authentication 

l Internal SSL server protection 

l Client certificate 

l End user authentication for SSL or IPsec VPN 

XCA is an $\yen 509$ certificate generation tool that handles RSA, DSA, and EC keys, as well as certificate signing requests (PKCS #10) and CRLs. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/dcdf1dfcc70c0cf5480a13e8d923a5d5d4b405471ab032a5a41dec2fef92928c.jpg)


There are several options for generating and managing certificates. This topic covers basic certificate generation for XCA. It is not a comprehensive guide to its application and does not explore all options available when generating a certificate. 

# Creating the XCA database

Before creating any certificates, you must create an XCA database to group the certificates in. You should use a different database for each PKI you create. 

# To create the database:

1. Go to File $>$ New Database. 

2. Select a directory to store the created certificates and keys. 

3. Enter a name. The provided password encrypts the private keys and is used to access the XCA database in the future. 

The remaining procedures in this topic assume you are using this XCA database. 

# Creating a CA certificate

A CA certificate marks the root of a certificate chain. If this CA certificate is trusted by an end entity, any certificates signed by the CA certificate are also trusted. 

# To create a CA certificate:

1. Click the Certificates tab, then click New Certificate. 

2. Edit the Source tab: 

a. Set Template for the new certificate to [default] CA. 

b. Click Apply extensions. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/4ad5ec88af0ca91dadacca90ec2b944ffe50813779efdab227baa100f384ff3c.jpg)


3. Edit the Subject tab: 

a. Enter an Internal Name to reference this certificate within XCA. 

b. Enter a commonName. 

c. Optionally, click Add to add other distinguished name fields. 

d. Since this XCA database does not contain any keys yet, click Generate a new key. The Private key field is now populated. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/2bec5dcb10b1f6e5d2c12d1b7d8c363662373c9edcf136dfb4684bd23c8d1595.jpg)


4. Optionally, edit the Extensions tab: 

a. Adjust the Time range if needed. 

b. Click Apply. 

5. Click OK. 

# Issuing a subordinate CA certificate for deep inspection

Subordinate CA certificates are similar to CA certificates because they are used to sign other certificates to establish trust of the signed certificate's content. This trust of the signed certificate is only valid if the subordinate CA is also trusted by the client. 

When performing deep inspection on a FortiGate, the FortiGate proxies the connection between the endpoint and the server. This is done transparently so that the end user believes they are communicating with the server, and the server with the client. To do this, when the webpage is requested by a client, the FortiGate must present a certificate that matches the requested website and is trusted by the client. 

The certificate presented by the FortiGate is generated on-demand to match the requested website and is signed by this subordinate CA to establish trust with the requesting endpoint. The subordinate CA must be installed on the ForitGate (with the private key) and on the client device (without the private key). 

A subordinate CA is used in place of a CA so that it may be revoked as necessary. This is critical since the subordinate CA’s private key is exported and becomes susceptible of being compromised. If the CA private key becomes compromised, you would be forced to re-create your entire PKI with a new root CA because root CAs cannot be revoked. See Microsoft CA deep packet inspection on page 3880 for more information about using subordinate CA certificates. 

# To issue a subordinate CA certificate for deep inspection:

1. Click the Certificates tab, then click New Certificate. 

2. Edit the Source tab: 

a. Set Use this Certificate for signing to the CA created previously. 

b. Set Template for the new certificate to [default] CA. 

c. Click Apply extensions. 

3. Edit the Subject tab: 

a. Enter an Internal Name to reference this certificate within XCA. 

b. Enter a commonName. 

c. Optionally, click Add to add other distinguished name fields. 

d. Click Generate a new key to create a new private key for the subordinate CA. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/2094d7ddb8b9e31715fbf839ad832842356c617b885861be6daab158b60c7aee.jpg)


4. Optionally, edit the Extensions tab: 

a. Adjust the Time range if needed. 

b. Click Apply. 

5. Click OK. 

# Creating a server host certificate

When a CA signs a host certificate, that CA is vouching for the credentials in the certificate. These credentials are what identifies the host. 

Some endpoints can generate a certificate signing request (CSR). A CSR is a certificate outline that specifies the details of the endpoint, including its public key. This allows the CA to review the details and sign the request if they are true. This request is then returned or uploaded to the generating endpoint to be used. 

Since some endpoints cannot generate their own CSR, you can create the certificate manually in XCA. If you already have a CSR, use the Certificate signing requests tab to import and then sign it. 

# To create a server host certificate:

1. Click the Certificates tab, then click New Certificate. 

2. Edit the Source tab: 

a. Set Template for the new certificate to [default] TLS_server. 

b. Click Apply extensions. 

c. In the Signing section, select Use this Certificate for signing and select the subordinate CA certificate. 

3. Edit the Subject tab: 

a. Enter an Internal Name to reference this certificate within XCA. 

b. Enter the distinguished name fields as needed. 

c. Click Generate a new key. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/04e1f1e83a3f3e56b67f8d667c8eba7c6c124403c8ddf3662bbe5c0de8003418.jpg)


4. Edit the Extensions tab: 

a. For X509v3 Subject Alternative Name, enter email:user@domain.tld. 

5. Click OK. 

# 6. Click the Certificates tab to view the certificate.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/020b630de3bfe2f8dc3b5bb639ae7f64e97a97af142f9eb43dd8f8bc8cb2ab5a.jpg)


This certificate may be used to identify an SSL or TLS server by uploading the certificate and key pair to the server, such as when the FortiGate presents the administrative webpage or for Agentless VPN authentication (see Configure your FortiGate to use the signed certificate on page 3880). Another use case for a server host certificate is to enable SSL server protection so the FortiGate simulates the real server and brokers the connection (see Protecting an SSL server on page 2527). 

# Creating a client host certificate

A client host certificate is used to identify an end entity in a more secure way than a username and password. Once the client host certificate is generated, see Agentless VPN with certificate authentication on page 3108 for more information about using the certificate. 

# To create a client host certificate:

1. Click the Certificates tab, then click New Certificate. 

2. Edit the Source tab: 

a. In the Signing section, select Use this Certificate for signing and select the CA or subordinate CA. 

b. Set Template for the new certificate to [default] TLS_client. 

c. Click Apply extensions. 

3. Edit the Subject tab: 

a. Enter an Internal Name to reference this certificate within XCA. 

b. Enter the distinguished name fields as needed. 

# c. Click Generate a new key.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/009d3e0d3d95dd9581c2a54306549b8b4434fe76c2a4c208da119dfc2446d2da.jpg)


# 4. Click OK.

5. Click the Certificates tab. The FortiGate and client certificates are listed under the signing CA certificate and are ready to be exported. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/6a9f149d973bdbaa7e5b290218fbfc13b24802f3e0efb6b4efecb2b38685ee2d.jpg)


6. Select a certificate and click Export. 

7. Enter the file name and select an export format. 

8. Click OK. 

# Certificate formats

Certificate file formats indicate what is contained in the file, how it is formatted, and how it is encoded. See Import a certificate on page 3865 for more information about which formats the FortiGate expects for a given certificate type. 

# Enrollment over Secure Transport for automatic certificate management

The FortiGate supports Enrollment over Secure Transport (EST) and the RFC 7030 standards when generating a new CSR request, performing automatic renewals, or manually regenerating a certificate. EST provides more security for automatic certificate management than Simple Certificate Enrollment Protocol (SCEP), which is commonly used for certificate enrollment. 

# Background

SCEP helps automate and simplify the process for obtaining a digital certificate from a certificate authority (CA). However, SCEP does not natively support secure connections, and instead relies on the underlying transport protocol to provide security. EST was developed, which uses TLS to establish a secure communication channel over which subsequent certificate management protocol messages like initial certificate enroll and certificate renewal messages are exchanged. 

On the FortiGate, when generating a certificate signing request (CSR), you can use the SCEP method to send the request to an SCEP server, or use EST to send the request to an EST server to be signed by a CA. 


To configure the enrollment protocol settings for a local certificate:


```txt
config vpn certificate local edit <name> set enroll-protocol est set est-server <string> set est-ca-id <string> set est-http-username <string> set est-http-password <string> set est-client-cert <certificate> set est-server-cert <certificate> set est-srp-username <string> set est-srp-password <string> next end   
est-server <string> Enter the address and port for EST server (such as https://example.com:1234).   
est-ca-id <string> Enter the CA identifier of the CA server for signing with EST.   
est-http-username <string> Enter the HTTP Authentication username for signing with EST.   
est-http-password <string> Enter the HTTP Authentication password for signing with EST.   
est-client-cert <certificate> Enter the certificate used to authenticate this FortiGate to the EST server.   
est-server-cert <certificate> Enter the EST server's certificate that has to be verifiable by the specified certificate on the FortiGate. 
```

<table><tr><td>est-srp username &lt;string&gt;</td><td>Enter the EST SRP authentication username.</td></tr><tr><td>est-srp-password &lt;string&gt;</td><td>Enter the EST SRP authentication password.</td></tr></table>

# To manually generate a CSR for the EST server to be signed by a CA:

<table><tr><td colspan="2"># execute vpn certificate local generate est {required_1} {required_2} {required_3} [options]</td></tr><tr><td>option 1 (required)</td><td>Name of the local server certificate.</td></tr><tr><td>option 2 (required)</td><td>Cryptography algorithm: rsa-1024, rsa-1536, rsa-2048, rsa-4096, ec-secp256r1, ec-secp384r1, or ec-secp521r1.</td></tr><tr><td>option 3 (required)</td><td>URL and listening port of the remote EST responder.</td></tr><tr><td>option 4 (optional)</td><td>Server certificate subject in the certificate enroll request. Separate fields by a comma (,).</td></tr><tr><td>option 5 (optional)</td><td>Subject Alternative Name (SAN). This can be an FQDN and/or IP. Use DNS:&lt;FQDN&gt;,IP:&lt;IP_address&gt; for example. If the issuing CA does not support SAN, this option will be ignored. Separate fields by a comma (,).</td></tr><tr><td>option 6 (optional)</td><td>HTTP authentication username.</td></tr><tr><td>option 7 (optional)</td><td>HTTP authentication password.</td></tr><tr><td>option 8 (optional)</td><td>CA identifier.</td></tr><tr><td>option 9 (optional)</td><td>CA certificate used to verify the remote EST responder server certificate and certificates issued by a remote PKI.</td></tr><tr><td>option 10 (optional)</td><td>Password for the private key.</td></tr><tr><td>option 11 (optional)</td><td>Client certificate.</td></tr><tr><td>option 12 (optional)</td><td>Source IP for communications to the CA server.</td></tr><tr><td>option 13 (optional)</td><td>TLS-SRP username.</td></tr><tr><td>option 14 (optional)</td><td>TLS-SRP password.</td></tr></table>

# Example 1: enrolling for a new FortiGate server certificate with EST

# To enroll for a new FortiGate server certificate with EST:

1. Verify that the FortiGate can communicate with remote EST responder (testrfc7030.com): 

```txt
execute ping testrfc7030.com  
PING testrfc7030.com (54.70.32.33): 56 data bytes  
64 bytes from 54.70.32.33: icmp_seq=0 ttl=31 time=13.6 ms  
64 bytes from 54.70.32.33: icmp_seq=1 ttl=31 time=19.1 ms  
64 bytes from 54.70.32.33: icmp_seq=2 ttl=31 time=16.5 ms^C  
--- testrfc7030.com ping statistics --- 
```

3 packets transmitted, 3 packets received, $0\%$ packet loss round-trip min/avg/max = 13.6/16.4/19.1 ms 

2. Start running debugs to track the progress of the enrollment: 

```txt
diagnose debug application est -1 # diagnose debug enable 
```

3. Create a new server CSR file locally and send it to the remote EST responder: 

```txt
# execute vpn certificate local generate est est-test101 ec-secp256r1
https://testrfc7030.com:8443 CN=firewall-portal1,DC=local,DC=com DNS:firefox1-portal1.local.ca,IP:172.18.60.184 estuser estpwd G_CA_Cert_1 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/67eb9d9b-ac78-4b2a-83f7-3e0990e58e68/c727400f81cfc7448170507daaa816699d961f4b9bd273a0827e00461df7372a.jpg)


The CA certificate (G_CA_Cert_1) is used to verify the remote EST responder server certificate and certificates issued by a remote PKI. 

testrfc7030.com is a self-signed CA, which by default is not in the local trusted root store and must be imported prior to enrollment. 

If the CA that issues the server certificate is not in the local root store, an error would appear in the debug messages: 

```markdown
# diagnose debug application est -1
# diagnose debug enable
...
[1795] est CURL_req: Error buf: SSL certificate problem: self-signed certificate in certificate chain,
[2402] est SIMPLE_enroll: Failed to get ca cert's: -1. 
```

4. If the enrollment was successful, in a few seconds, a Done message appears. Verify the debugs to view the enrollment process. 

a. The remote CA's certificate is retrieved and stored locally in the EST configuration after being verified with the CA in the trusted root store: 

```ini
[1962] __est CURL_set_auth: trace  
[2046] __est CURL_set_auth: HTTP Authentication username is set  
[2050] __est CURL_set_auth: HTTP Authentication password is set  
[2075] __est_get_ca_certs: --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- --- —---  
[1728] est CURL_req: URL: https://testrfc7030.com:8443/.well-known/est/cacerts  
[1776] est CURL_req: HTTP GET  
[143] __curl_SSLCtx_finalizer: global CAs are loaded.  
[165] __curl_SSLCtx_finalizer: SSLCTX ex data is set.  
[1651] curl_header_DEBUG_func: Header received:HTTP/1.1 200 OK 
```

b. The debug displays the CA used by the remote EST responder: 

```txt
[1191] save pkcs7_certs: Saving pkcs7 response  
[505] est_print_pkcs7: Certs: (1 in total)  
[507] est_print_pkcs7: Cert 1:  
[427] est_print_x509: Version: 3 (0x2) 
```

```txt
Serial Number: ab:e8:32:e1:f6:6a:6b:43 Issuer: CN=estExampleCA Subject: CN=estExampleCA X509v3 extensions: X509v3 Basic Constraints: CA:TRUE X509v3 Subject Key Identifier: 1A:DF:39:84:C2:56:E6:6C:CF:2A:B4:26:A5:FD:0C:D2:43:F5:3D:3E   
[1220] save_PKcs7_certs:Received 1 certs   
[1228] save_PKcs7_certs: Saving cert(s): is_global:1 est_url:https://testrfc7030.com:8443 source_ip:NULL caidentifier=NULL 
```

c. The CA certificate is imported. FortiOS sends a query to learn about the attributes supported by the CA in the certificate request and will then create the CSR accordingly: 

```ini
[1288] savePkcs7_certs: CA certs imported!  
[2101] __est_get_CSR_attributes: ------=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=---=----  
[1728] est CURL_req: URL: https://testrfc7030.com:8443/.well-known/est/csrattrs  
[1776] est CURL_req: HTTP GET  
[1651] curl_headerDebug_func: Header received:HTTP/1.1 200 OK  
[1651] curl_headerDebug_func: Header received:Status: 200 OK  
[1651] curl_headerDebug_func: Header received:Content-Type: application/csrattrs  
[1651] curl_headerDebug_func: Header received:Content-Transfer-Encoding: base64  
[1651] curl_headerDebug_func: Header received:Content-Length: 57  
[1651] curl_headerDebug_func: Header received:  
[1787] est CURL_req: Response 200  
[1788] est CURL_req: Buffer:MCYGBysGAQEBARYGCSqGSIb3DQEJAQYFK4EEACIGCWCGSAFLAwQCAg==  
[1439] decode_csrattrs_callback: Decoding csrattrs, resp->len: 57  
[1474] decode_csrattrs_callback: Object: 1.3.6.1.1.1.1.22 undefined  
[1474] decode_csrattrs_callback: Object: 1.2.840.113549.1.9.1 emailAddress  
[1474] decode_csrattrs_callback: Object: 1.3.132.0.34 secp384r1  
[1474] decode_csrattrs_callback: Object: 2.16.840.1.101.3.4.2.2 sha384 
```

d. The CSR information is generated, which is sent to the remote EST responder: 

```txt
estctx: is_global:1  
vfid:0  
svr-original_url:https://testrfc7030.com:8443  
svr_hostinfo:Exists  
ca identitieser: (null)  
http_username: estuser  
http_password:*  
clt_cert: (null)  
svr_cert: (null)  
srp_username: (null)  
srp_password: (null)  
source_ip: (null)  
need_pop: 0 
```

```ini
newcert_name:est-test101  
passwd: (null)  
rsa_keysize: 0  
ec.curvename: secp256r1  
subject: CN=firewall-portal1, DC=local, DC=COM  
sub_alt_name: DNS: firewall-portal1.local.ca, IP: 172.18.60.184  
svr_cert_x509: NULL  
csr_attributes:Exists  
csr: NULL  
pkey: NULL  
header_ptr: NULL  
tmp_p10: NULL  
[2259] _estsimple_enroll: ======STARTED=== 
```

e. The CSR is sent to the EST responder: 

```ini
[1728] est CURL_req: URL: https://testrfc7030.com:8443/.well-known/est/simpleenroll  
[1753] est CURL_req: HTTP POST  
[1651] curl_headerDebug_func: Header received:HTTP/1.1 200 OK  
[1651] curl_headerDebug_func: Header received:Status: 200 OK  
[1651] curl_headerDebug_func: Header received:Content-Type: application/pekcs7-mime; smime-type=certs-only  
[1651] curl_headerDebug_func: Header received:Content-Transfer-Encoding: base64  
[1651] curl_headerDebug_func: Header received:Content-Length: 585  
[1651] curl_headerDebug_func: Header received: 
```

f. The CA issues the certificate and sends it back in a PKCS #7 structure: 

```txt
[1787] est CURL_req: Response 200  
[1788] est CURL_req: Buffer:MIIBqwYJKoZIhvcNAQcCoIIBnDCCAZgCAQExADALBgkqhkiG9w0BBwGgggGAMIIB fDCCAS0gAwIIBAgIDB0aXMAoGCCqGSM49BAMCMBcxFTATBgNVBAMTDGVzdEV4YW1w 
```

g. The FortiGate decodes and displays the attributes of the certificate, then saves the certificate: 

```txt
[1191] save_pkcs7_certs: Saving pkcs7 response  
[505] est_print_pkcs7: Certs: (1 in total)  
[507] est_print_pkcs7: Cert 1:  
[427] est_print_x509: Version: 3 (0x2)  
Serial Number: 476823 (0x74697)  
Issuer: CN=estExampleCA  
Subject: CN=firewall-portal1  
X509v3 extensions:  
X509v3 Basic Constraints:  
CA:FALSE  
X509v3 Key Usage:  
Digital Signature  
X509v3 Subject Key Identifier:  
9B:F8:39:D5:21:E6:FF:49:FF:AC:02:57:5B:FC:4C:1A:8B:1E:5D:8F  
X509v3 Authority Key Identifier:  
1A:DF:39:84:C2:56:E6:6C:CF:2A:B4:26:A5:FD:0C:D2:43:F5:3D:3E 
```

```txt
[1220] save_pkcs7_certs: Received 1 certs  
[1228] save_pkcs7_certs: Saving cert(s): is_global:1 est_url:https://testrfc7030.com:8443 source_ip:NULL ca identitieser:NULL  
[1246] save_pkcs7_certs: Received 1 cert(s)  
[427] est_print_x509: Version: 3 (0x2) Serial Number: 476823 (0x74697) Issuer: CN=estExampleCA Subject: CN=firewall-portal1 X509v3 extensions: X509v3 Basic Constraints: CA:FALSE X509v3 Key Usage: Digital Signature X509v3 Subject Key Identifier: 9B:F8:39:D5:21:E6:FF:49:FF:AC:02:57:5B:FC:4C:1A:8B:1E:5D:8F X509v3 Authority Key Identifier: 1A:DF:39:84:C2:56:E6:6C:CF:2A:B4:26:A5:FD:0C:D2:43:F5:3D:3E  
[827] est_cmdb_update_cert: Cert est-test101 updated in CMDB  
[1276] save_pkcs7_certs: The cert is saved!  
[592] estctx_clear_tmp_data: trace  
[2408] estsimple_enroll: POST ret:0  
[592] estctx_clear_tmp_data: trace  
Done. 
```

# Example 2: automatically renewing a FortiGate server certificate with EST

When the time for certificate renewal is up, the FortiGate will use the existing EST parameters to perform an automatic renewal. This example demonstrates the renewal process through debugs. 

# To automatically renew a FortiGate server certificate with EST:

1. Verify the current local certificate configuration: 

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
Valid from: 2023-04-06 22:37:34 GMT  
Valid to: 2024-04-05 22:37:34 GMT 
```

Fingerprint: AE:67:11:CF:7D:F9:57:A4:09:8B:55:0A:F1:B1:7A:CF 

```txt
...   
state : OK   
range : global   
source : user   
source-ip : 0.0.0.0   
ike-localid-type : ASN1dn   
enrollment-protocol : est   
est-server : https://testrfc7030.com:8443   
est-ca-id :   
est-http-username : estuser   
est-http-password : \*   
est-client-cert :   
est-server-cert :   
est-srp username :   
est-srp-password :   
auto-regenerate-days: 0   
auto-regenerate-days-warning: 0 
```

Note that the current Valid to date and time is 2024-04-05 22:37:34 GMT, which is one year from the issue date. 

2. Start running debugs to track the progress of the renewal: 

```txt
diagnose debug application est -1 # diagnose debug enable 
```

3. For demonstration purposes, update the auto-regenerate-days setting to 364 days to trigger the automatic renewal on the FortiGate: 

```txt
config vpn certificate local  
edit est-test101  
set auto-regenerate-days 364  
next  
end 
```

4. Verify the debugs to confirm that the certificate was renewed. 

a. The FortiGate uses the content of the current certificate to create a new CSR. User credentials used for the initial enrollment are stored in local certificate configuration, but they are not used for renewal: 

```yaml
[1024] reconstruct_estCtx: Reconstruction succeeded  
estCtx: is_global:1  
vfid:0  
svr-original_url:https://testrfc7030.com:8443  
svr_hostinfo:NULL  
ca identitieser:  
http_username:estuser  
http_password:*  
clt_cert:  
svr_cert:  
srp_username: 
```

```textproto
srp_password:  
source_ip: (null)  
need_pop: 0  
newcert_name: est-test101  
passwd:f51da8548af5fef820edfe6267b0c178e76f7c3eae40ee0900318fc77ab6bd  
rsa_keysize: 0  
ec.curvename: (null)  
subject: (null)  
sub_alt_name: (null)  
svr_cert_x509: NULL  
csr�性: NULL  
csr: NULL  
pkey: NULL  
header_ptr: NULL  
tmp_p10: NULL
```

b. The FortiGate sends the current server certificate for authentication/authorization and not the username/password used for initial enrollment: 

```txt
[2453] estsimple_reenroll: Try to use est-test101 as client cert to authenticate [1962] _est CURL_set_auth: trace [2011] _est CURL_set.auth: Warning: cert est-test101 may not have the correct key usage for TLS client authentication [2014] _est CURL_set.auth: Will use cert est-test101 to prove my identity [1651] curl_headerDebug_func:Header received: [1787] est CURL_req: Response 200 [1788] est CURL_req: Buffer:MCYGBysGAQEBARYGCSqGSIb3DQEJAQYFK4EEACIGCWCGSAFLAwQCAg== [1439] decode_csratrs_callback: Decoding csratrs, resp->len: 57 [1474] decode_csratrs_callback: Object: 1.3.6.1.1.1.1.22 undefined [1474] decode_csratrs_callback: Object: 1.2.840.113549.1.9.1 emailAddress [1474] decode_csratrs_callback: Object: 1.3.132.0.34 secp384r1 [1474] decode_csratrs_callback: Object: 2.16.840.1.101.3.4.2.2 sha384   
estCtx: is_global:1 vfid:0 svr-original_url:https://testrfc7030.com:8443 svr_hostinfo:Exists ca identitieser: http_username.estuser http_password:* clt_cert:est-test101 svr_cert: srp_username: srp_password: source_ip:(null) need_pop:0 newcert_name.est-test101 passwd:f51da8548af5fef820edfe6267b0c178e76f7c3eae40ee0900318fc77ab6bd rsa_keysize:0 ec.curvename:(null) subject:(null) sub_alt_name:(null) 
```