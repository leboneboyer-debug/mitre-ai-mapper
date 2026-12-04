# DEVELOPMENT SET - 30 Queries
development_queries = [
    # T1003 - Credential Dumping
    {"query": "extract passwords from memory", "expected": "T1003", "category": "paraphrased_behavior", "split": "development"},
    {"query": "retrieve Windows credentials", "expected": "T1003", "category": "technical_description", "split": "development"},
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
    {"query": "use RDP to connect to another computer", "expected": "T1076", "category": "technical_description", "split": "development"},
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
        "expected": "T1045",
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

# VALIDATION SET — 10 queries

test_queries = [
    {
        "query": "Search the compromised computer for locally stored documents that may contain sensitive information.",
        "expected": "T1005",
        "category": "abstract_behavior",
        "split" : "test"
    },
    {
        "query": "Copy files containing sensitive information from a shared network drive to the compromised host.",
        "expected": "T1039",
        "category": "technical_description",
        "split" : "test"
    },
    {
        "query": "Record the keys a user presses so the operator can collect information entered through the keyboard.",
        "expected": "T1056",
        "category": "paraphrased_behavior",
        "split" : "test"
    },
    {
        "query": "Remove traces of malicious activity from the infected machine by clearing logs and other forensic artifacts.",
        "expected": "T1070",
        "category": "abstract_behavior",
        "split" : "test"
    },
    {
        "query": "Periodically take images of the user's desktop to observe their on-screen activity.",
        "expected": "T1113",
        "category": "paraphrased_behavior",
        "split" : "test"
    },
    {
        "query": "Switch to a secondary command channel when the primary communication path to the operator becomes unavailable.",
        "expected": "T1008",
        "category": "abstract_behavior",
        "split" : "test"
    },
    {
        "query": "Gain access to an internal environment through an externally exposed remote access service.",
        "expected": "T1133",
        "category": "technical_description",
        "split" : "test"
    },
    {
        "query": "Add a malicious program to a Windows startup registry entry so it launches automatically when a user logs in.",
        "expected": "T1060",
        "category": "technical_description",
        "split" : "test"
    },
    {
        "query": "Duplicate an access token from another process and use it to run under that process's security context.",
        "expected": "T1134",
        "category": "technical_description",
        "split" : "test"
    },
    {
        "query": "Install malicious code that modifies the system's boot process to execute before the operating system fully loads.",
        "expected": "T1067",
        "category": "paraphrased_behavior",
        "split" : "test"
    },
]

test_queries2 = [
    {
        "query": "Configure a user's shell initialization file to automatically execute an unauthorized command whenever a new terminal session starts.",
        "expected": "T1156",
        "category": "paraphrased_behavior",
        "split" : "test"
    },
    {
        "query": "Modify a utility available on the Windows sign-in screen so that it launches a command interpreter without requiring the user to authenticate.",
        "expected": "T1015",
        "category": "technical_description",
        "split" : "test"
    },
    {
        "query": "Automatically transfer collected information from a compromised environment to an external destination using scripts or other automated processes.",
        "expected": "T1020",
        "category": "abstract_behavior",
        "split" : "test"
    },
    {
        "query": "Capture packets traveling across a computer's wired or wireless network connection to obtain information exchanged between other systems.",
        "expected": "T1040",
        "category": "technical_description",
        "split" : "test"
    },
    {
        "query": "Rename a malicious executable to resemble a legitimate system program so that security tools and administrators are less likely to recognize it.",
        "expected": "T1036",
        "category": "paraphrased_behavior",
        "split" : "test"
    },
    {
        "query": "Alter the contents of a suspicious executable through encryption or encoding to make its functionality harder for analysts and security tools to identify.",
        "expected": "T1027",
        "category": "abstract_behavior",
        "split" : "test"
    },
    {
        "query": "Inspect a compromised machine to identify the security groups and associated permissions assigned to local or domain users.",
        "expected": "T1069",
        "category": "technical_description",
        "split" : "test"
    },
    {
        "query": "Change the recorded creation and modification dates of files so that recently introduced malicious files appear to have existed for much longer.",
        "expected": "T1099",
        "category": "paraphrased_behavior",
        "split" : "test"
    },
    {
        "query": "Configure a malicious library in a system registry location so that it is automatically loaded whenever certain applications create new processes.",
        "expected": "T1182",
        "category": "technical_description",
        "split" : "test"
    },
    {
        "query": "Identify external devices connected to a compromised workstation, including hardware attached through its available ports.",
        "expected": "T1120",
        "category": "abstract_behavior",
        "split" : "test"
    },
]


ALL_QUERIES = (
    development_queries
    + validation_queries
    + test_queries
)