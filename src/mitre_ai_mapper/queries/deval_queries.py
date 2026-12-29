# DEVELOPMENT SET - 30 Queries
development_queries = [
    # T1003 - Credential Dumping
    {"query": "The intruder harvested stored sign-in secrets from the operating system after gaining admin rights.", "expected": "T1003", "category": "paraphrased_behavior", "split": "development"},
    {"query": "retrieve Windows credentials", "expected": "T1003.", "category": "technical_description", "split": "development"},
    {"query": "dump authentication secrets", "expected": "T1003", "category": "paraphrased_behavior", "split": "development"},

    # T1087 - Account Discovery
    {"query": "enumerate user accounts", "expected": "T1087", "category": "paraphrased_behavior", "split": "development"},
    {"query": "identify accounts on a system", "expected": "T1087", "category": "abstract_behavior", "split": "development"},
    {"query": "list domain users", "expected": "T1087", "category": "technical_description", "split": "development"},

    # T1057 - Process Discovery
    {"query": "enumerate running processes", "expected": "T1057", "category": "paraphrased_behavior", "split": "development"},
    {"query": "identify active processes", "expected": "T1057", "category": "abstract_behavior", "split": "development"},
    {"query": "list processes executing on a host", "expected": "T1057", "category": "technical_description", "split": "development"},

    # T1082 - System Information Discovery
    {"query": "determine operating system version", "expected": "T1082", "category": "technical_description", "split": "development"},
    {"query": "gather host system information", "expected": "T1082", "category": "abstract_behavior", "split": "development"},
    {"query": "identify hardware configuration", "expected": "T1082", "category": "technical_description", "split": "development"},

    # T1083 - File and Directory Discovery
    {"query": "enumerate files and folders", "expected": "T1083", "category": "paraphrased_behavior", "split": "development"},
    {"query": "search directories on a compromised host", "expected": "T1083", "category": "abstract_behavior", "split": "development"},
    {"query": "locate files on the filesystem", "expected": "T1083", "category": "technical_description", "split": "development"},

    # T1110 - Brute Force
    {"query": "guess account passwords", "expected": "T1110", "category": "paraphrased_behavior", "split": "development"},
    {"query": "attempt repeated password logins", "expected": "T1110", "category": "abstract_behavior", "split": "development"},
    {"query": "try different password combinations against an account", "expected": "T1110", "category": "paraphrased_behavior", "split": "development"},

    # T1059 - Command Line Interface
    {"query": "execute commands through a shell", "expected": "T1059", "category": "paraphrased_behavior", "split": "development"},
    {"query": "run commands from a command line interface", "expected": "T1059", "category": "technical_description", "split": "development"},
    {"query": "use a command interpreter to execute commands", "expected": "T1059", "category": "abstract_behavior", "split": "development"},

    # T1041 - Exfiltration Over C2 Channel
    {"query": "send collected data over command and control", "expected": "T1041", "category": "paraphrased_behavior", "split": "development"},
    {"query": "transfer stolen files through a C2 channel", "expected": "T1041", "category": "multi_concept", "split": "development"},
    {"query": "exfiltrate data using an established command and control connection", "expected": "T1041", "category": "technical_description", "split": "development"},

    # T1046 - Network Service Scanning
    {"query": "scan hosts for open network services", "expected": "T1046", "category": "paraphrased_behavior", "split": "development"},
    {"query": "identify listening services on remote systems", "expected": "T1046", "category": "technical_description", "split": "development"},
    {"query": "probe a network to find running services", "expected": "T1046", "category": "paraphrased_behavior", "split": "development"},

    # T1021 - Remote Services
    {"query": "access systems through remote services", "expected": "T1021", "category": "abstract_behavior", "split": "development"},
    {"query": "use SSH as a remote service to access another system", "expected": "T1021", "category": "multi_concept", "split": "development"},

    # T1076 - Remote Desktop Protocol
    {"query": "use RDP to connect to another computer", "expected": "T1021.001", "category": "technical_description", "split": "development"},
]

dev_additions = [
    {
        "query": "Execute a VBScript or Python payload on the target host to automate post-exploitation actions.",
        "expected": "T1059",  # Scripting
        "category": "paraphrased_behavior",
        "split": "development",
    },
    {
        "query": "Run encoded commands directly in memory using Windows PowerShell to download and launch stage-two payloads.",
        "expected": "T1059.001",  # PowerShell
        "category": "technical_description",
        "split": "development",
    },
    {
        "query": "Abuse Windows Management Instrumentation to spawn processes and query system state across local or remote endpoints.",
        "expected": "T1047",  # Windows Management Instrumentation
        "category": "technical_description",
        "split": "development",
    },
    {
        "query": "Inspect Windows registry hives to gather configuration details about installed software and security settings.",
        "expected": "T1012",  # Query Registry
        "category": "paraphrased_behavior",
        "split": "development",
    },
    {
        "query": "Enumerate background daemons and system services running on a compromised machine.",
        "expected": "T1007",  # System Service Discovery
        "category": "abstract_behavior",
        "split": "development",
    },
    {
        "query": "Determine the currently logged-in user account and primary owner of an infected workstation.",
        "expected": "T1033",  # System Owner/User Discovery
        "category": "paraphrased_behavior",
        "split": "development",
    },
    {
        "query": "Register a new background service on Windows so a malicious binary executes automatically at startup.",
        "expected": "T1543.003",  # New Service
        "category": "technical_description",
        "split": "development",
    },
    {
        "query": "Place a malicious dynamic library in a folder searched before the legitimate system path so a trusted program loads it.",
        "expected": "T1574.001",  # DLL Search Order Hijacking
        "category": "abstract_behavior",
        "split": "development",
    },
    {
        "query": "During the intrusion, FIN7 deployed a custom script that continuously swept local drives for financial spreadsheets.",
        "expected": "T1119",  # Automated Collection
        "category": "incident_report_language",
        "split": "development",
    },
    {
        "query": "The threat actor aggregated harvested archive files inside C:\\ProgramData\\Temp prior to external transfer.",
        "expected": "T1074",  # Data Staged
        "category": "incident_report_language",
        "split": "development",
    },
]



# VALIDATION SET — 10 queries

validation_queries = [
    {
        "query": "inspect a machine's IP configuration and network interfaces",
        "expected": "T1016",
        "category": "technical_description",
        "split": "validation",
    },
    {
        "query": "enumerate network connections on the compromised host",
        "expected": "T1049",
        "category": "paraphrased_behavior",
        "split": "validation",
    },
    {
        "query": "discover other systems present on the network",
        "expected": "T1018",
        "category": "abstract_behavior",
        "split": "validation",
    },
    {
        "query": "compressing or encrypting an executable to change its file signature",
        "expected": "T1027.002",
        "category": "paraphrased_behavior",
        "split": "validation"
    },
    {
        "query": "execute malicious code inside the address space of a legitimate process",
        "expected": "T1055",
        "category": "technical_description",
        "split": "validation",
    },
    {
        "query": "the operator retrieved a second-stage tool from an external server and copied it onto the infected endpoint",
        "expected": "T1105",
        "category": "incident_report_language",
        "split": "validation",
    },
    {
        "query": "modify Windows registry entries to change host settings",
        "expected": "T1112",
        "category": "paraphrased_behavior",
        "split": "validation",
    },
    {
        "query": "decode an encoded payload before running it",
        "expected": "T1140",
        "category": "technical_description",
        "split": "validation",
    },
    {
        "query": "log in with stolen legitimate credentials to access a remote host",
        "expected": "T1078",
        "category": "multi_concept",
        "split": "validation",
    },
    {
        "query": "a script created a scheduled task to launch the payload at recurring intervals",
        "expected": "T1053",
        "category": "incident_report_language",
        "split": "validation",
    },
]

validation_additions = [
    {
        "query": "Trigger a local kernel vulnerability to elevate execution privileges from a standard user to SYSTEM.",
        "expected": "T1068",  # Exploitation for Privilege Escalation
        "category": "technical_description",
        "split": "validation",
    },
    {
        "query": "Circumvent Windows User Account Control prompts using an auto-elevating binary to gain administrative rights silently.",
        "expected": "T1548.002",  # Bypass User Account Control
        "category": "technical_description",
        "split": "validation",
    },
    {
        "query": "Spawn a legitimate Windows process in a suspended state, unmap its memory, and replace it with malicious executable code.",
        "expected": "T1055.012",  # Process Hollowing
        "category": "technical_description",
        "split": "validation",
    },
    {
        "query": "Erase dropped payloads and temporary staging files from disk after execution to hinder forensic recovery.",
        "expected": "T1070.004",  # File Deletion
        "category": "paraphrased_behavior",
        "split": "validation",
    },
    {
        "query": "Wipe bash history files and terminal logs so administrators cannot review previously entered shell commands.",
        "expected": "T1070.003",  # Clear Command History
        "category": "paraphrased_behavior",
        "split": "validation",
    },
    {
        "query": "Search configuration scripts, browser profiles, and plaintext documents on disk for hardcoded usernames and passwords.",
        "expected": "T1552.001",  # Credentials in Files
        "category": "abstract_behavior",
        "split": "validation",
    },
    {
        "query": "Authenticate to remote Windows systems using captured NTLM password hashes without knowing the plaintext password.",
        "expected": "T1550.002",  # Pass the Hash
        "category": "technical_description",
        "split": "validation",
    },
    {
        "query": "Inject stolen Kerberos ticket-granting tickets into a session to access domain resources without re-authenticating.",
        "expected": "T1550.003",  # Pass the Ticket
        "category": "multi_concept",
        "split": "validation",
    },
    {
        "query": "Respond to broadcast name resolution requests on a local subnet to spoof a legitimate host and capture authentication hashes.",
        "expected": "T1557.001",  # LLMNR/NBT-NS Poisoning
        "category": "abstract_behavior",
        "split": "validation",
    },
    {
        "query": "Lateral movement was observed as operators mounted hidden ADMIN$ and C$ network shares across domain workstations.",
        "expected": "T1021.002",  # Windows Admin Shares
        "category": "incident_report_language",
        "split": "validation",
    },
    {
        "query": "Operators executed commands remotely over WinRM using valid administrative credentials on port 5985.",
        "expected": "T1021.006",  # Windows Remote Management
        "category": "incident_report_language",
        "split": "validation",
    },
    {
        "query": "Monitor system clipboard buffers to capture passwords or sensitive text copied by the user.",
        "expected": "T1115",  # Clipboard Data
        "category": "paraphrased_behavior",
        "split": "validation",
    },
    {
        "query": "Access local Outlook PST archives or Exchange mailboxes to extract sensitive corporate correspondence.",
        "expected": "T1114",  # Email Collection
        "category": "paraphrased_behavior",
        "split": "validation",
    },
    {
        "query": "Automatically copy sensitive files whenever a USB thumb drive or external storage device is plugged into the host.",
        "expected": "T1025",  # Data from Removable Media
        "category": "abstract_behavior",
        "split": "validation",
    },
    {
        "query": "Convert stolen data into Base64 format before transmission to blend in with standard text-based network traffic.",
        "expected": "T1132",  # Data Encoding
        "category": "abstract_behavior",
        "split": "validation",
    },
    {
        "query": "Encrypt staged archives using AES before exfiltrating them so network inspection tools cannot inspect the contents.",
        "expected": "T1560",  # Data Encrypted
        "category": "multi_concept",
        "split": "validation",
    },
    {
        "query": "APT28 exfiltrated compressed archive files over an unauthorized FTP session rather than the primary C2 channel.",
        "expected": "T1048",  # Exfiltration Over Alternative Protocol
        "category": "incident_report_language",
        "split": "validation",
    },
    {
        "query": "Register a malicious DLL inside Windows Winlogon registry keys so it executes whenever a user logs on or off.",
        "expected": "T1547.004",  # Winlogon Helper DLL
        "category": "technical_description",
        "split": "validation",
    },
    {
        "query": "Record ambient sound or voice conversations through a compromised laptop's built-in microphone.",
        "expected": "T1123",  # Audio Capture
        "category": "paraphrased_behavior",
        "split": "validation",
    },
    {
        "query": "Incident responders found that the threat actor altered the binary path of an existing Windows service to launch their backdoor.",
        "expected": "T1543.003",  # Modify Existing Service
        "category": "incident_report_language",
        "split": "validation",
    }
]
