# TEST SET — 10 queries

test_queries = [
    {
        "query": "Modify an existing account's credentials, permissions, or group memberships to maintain access within a compromised environment.",
        "expected": "T1098",  # Account Manipulation
        "category": "paraphrased_behavior",
        "split": "test",
    },
    {
        "query": "Create an unauthorized local or domain user account that can be used to retain access to compromised systems.",
        "expected": "T1136",  # Create Account
        "category": "technical_description",
        "split": "test",
    },
    {
        "query": "Determine the current time and time zone configured on a compromised computer or another system in its network.",
        "expected": "T1124",  # System Time Discovery
        "category": "abstract_behavior",
        "split": "test",
    },
    {
        "query": "Move stolen files out of an isolated network by copying them onto removable physical storage that can be carried to an external system.",
        "expected": "T1052",  # Exfiltration Over Physical Medium
        "category": "multi_concept",
        "split": "test",
    },
    {
        "query": "Place malicious scripts or executables inside files stored on a shared network folder so that another user executes the payload when opening the content.",
        "expected": "T1080",  # Taint Shared Content
        "category": "technical_description",
        "split": "test",
    },
    {
        "query": "Forward network communications through an intermediary system to conceal the original source of connections to an external command server.",
        "expected": "T1090",  # Connection Proxy
        "category": "abstract_behavior",
        "split": "test",
    },
    {
        "query": "Send command-and-control instructions and receive responses through ordinary web or email protocols to blend malicious communications with normal network traffic.",
        "expected": "T1071",  # Standard Application Layer Protocol
        "category": "multi_concept",
        "split": "test",
    },
    {
        "query": "Configure the Linux shell history environment so that commands entered by an operator are not written to the user's command history file.",
        "expected": "T1690",  # HISTCONTROL
        "category": "paraphrased_behavior",
        "split": "test",
    },
    {
        "query": "Compromise the firmware of a hardware component so malicious code can execute outside the operating system and survive normal disk reimaging.",
        "expected": "T1542.002",  # Component Firmware
        "category": "technical_description",
        "split": "test",
    },
    {
        "query": "The intrusion used osascript to execute AppleScript commands that interacted with applications already running on compromised macOS workstations.",
        "expected": "T1059.002",  # AppleScript
        "category": "incident_report_language",
        "split": "test",
    },
]

test_additions = [
    {
    "query": "Install a custom Windows application compatibility shim database to intercept calls and redirect execution to a malicious DLL.",
    "expected": "T1546.011",  # Application Shimming
    "category": "technical_description",
    "split": "test",
    },
    {
        "query": "Achieve persistence by placing a malicious template or add-in inside a Microsoft Office startup directory.",
        "expected": "T1137",  # Office Application Startup
        "category": "technical_description",
        "split": "test",
    },
    {
        "query": "Modify user or domain logon scripts so a malicious executable runs every time an account signs into Windows.",
        "expected": "T1037",  # Logon Scripts
        "category": "paraphrased_behavior",
        "split": "test",
    },
    {
        "query": "After compromising the IIS server, the intrusion set dropped an ASPX script into the webroot to maintain remote command access.",
        "expected": "T1505.003",  # Web Shell
        "category": "incident_report_language",
        "split": "test",
    },
    {
        "query": "Bundle a legitimate signed executable alongside a trojanized DLL so launching the application loads the malicious library.",
        "expected": "T1574.001",  # DLL Side-Loading
        "category": "technical_description",
        "split": "test",
    },
    {
        "query": "Proxy execution of a remote SCT scriptlet using regsvr32.exe to bypass application whitelisting controls.",
        "expected": "T1218.010",  # Regsvr32
        "category": "technical_description",
        "split": "test",
    },
    {
        "query": "Invoke an exported function inside a malicious DLL using the native Windows rundll32 utility.",
        "expected": "T1218.011",  # Rundll32
        "category": "paraphrased_behavior",
        "split": "test",
    },
    {
        "query": "Execute malicious VBScript or JScript embedded inside an HTML Application file via mshta.exe.",
        "expected": "T1218.005",  # Mshta
        "category": "technical_description",
        "split": "test",
    },
    {
        "query": "Query running processes and installed programs to check whether endpoint detection or antivirus products are active.",
        "expected": "T1518.001",  # Security Software Discovery
        "category": "abstract_behavior",
        "split": "test",
    },
    {
        "query": "Enumerate open desktop windows to identify active user applications and infer what tasks the victim is performing.",
        "expected": "T1010",  # Application Window Discovery
        "category": "abstract_behavior",
        "split": "test",
    },
    {
        "query": "Compress harvested documents into a password-protected ZIP archive to reduce file size before exfiltration.",
        "expected": "T1560",  # Data Compressed
        "category": "paraphrased_behavior",
        "split": "test",
    },
    {
        "query": "Lazarus Group malware communicated with its controller using a proprietary binary protocol layered directly over raw TCP sockets.",
        "expected": "T1095",  # Custom Command and Control Protocol
        "category": "incident_report_language",
        "split": "test",
    },
    {
        "query": "Use legitimate cloud platforms like GitHub, Slack, or Google Drive as a dead-drop resolver for command and control traffic.",
        "expected": "T1102",  # Web Service
        "category": "paraphrased_behavior",
        "split": "test",
    },
    {
        "query": "Route command traffic sequentially through a chain of compromised intermediate nodes to obscure the operator's origin IP.",
        "expected": "T1090.003",  # Multi-hop Proxy
        "category": "abstract_behavior",
        "split": "test",
    },
    {
        "query": "Establish outbound command and control connections over non-standard high-numbered TCP ports such as 8443 or 4444.",
        "expected": "T1571",  # Uncommonly Used Port
        "category": "paraphrased_behavior",
        "split": "test",
    },
    {
        "query": "Spread malware onto air-gapped networks by copying infected executables and autorun files onto connected USB drives.",
        "expected": "T1091",  # Replication Through Removable Media
        "category": "multi_concept",
        "split": "test",
    },
    {
        "query": "The adversary abused the organization's SCCM enterprise software deployment server to push a malicious MSI package to 400 hosts.",
        "expected": "T1072",  # Third-party Software
        "category": "incident_report_language",
        "split": "test",
    },
    {
        "query": "Intercept API calls or operating system messages by registering a malicious callback function in the execution chain.",
        "expected": "T1056.004",  # Hooking
        "category": "abstract_behavior",
        "split": "test",
    },
    {
        "query": "Deploy a kernel-mode driver that conceals malicious files, registry keys, and network connections from operating system APIs.",
        "expected": "T1014",  # Rootkit
        "category": "multi_concept",
        "split": "test",
    },
    {
        "query": "Incident responders found that the threat actor harvested ~/.ssh/id_rsa and PEM certificate files from developer laptops.",
        "expected": "T1552.004",  # Private Keys
        "category": "incident_report_language",
        "split": "test",
    },
]