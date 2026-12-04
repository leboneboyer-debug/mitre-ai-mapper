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

# TEST SET — 10 queries
# Expected IDs are absent from both development and validation.

test_queries = [
    {
        "query": "establish a hidden communication channel with an external command server",
        "expected": "T1571",
        "category": "abstract_behavior",
        "split": "test",
    },
    {
        "query": "use a legitimate remote access tool to maintain control of a compromised endpoint",
        "expected": "T1219",
        "category": "multi_concept",
        "split": "test",
    },
    {
        "query": "copy files from a remote network share onto the compromised machine",
        "expected": "T1039",
        "category": "technical_description",
        "split": "test",
    },
    {
        "query": "the attacker configured malware to launch automatically whenever a user signed in",
        "expected": "T1547",
        "category": "incident_report_language",
        "split": "test",
    },
    {
        "query": "capture screenshots of the victim's desktop to monitor their activity",
        "expected": "T1113",
        "category": "paraphrased_behavior",
        "split": "test",
    },
    {
        "query": "search local files for documents containing sensitive information",
        "expected": "T1005",
        "category": "technical_description",
        "split": "test",
    },
    {
        "query": "use stolen authentication material to impersonate another user",
        "expected": "T1550",
        "category": "multi_concept",
        "split": "test",
    },
    {
        "query": "delete logs and other records that could reveal the intrusion",
        "expected": "T1070",
        "category": "paraphrased_behavior",
        "split": "test",
    },
    {
        "query": "the malware collected keystrokes while the user typed sensitive information",
        "expected": "T1056",
        "category": "incident_report_language",
        "split": "test",
    },
    {
        "query": "modify the system boot process so malicious code executes during startup",
        "expected": "T1542",
        "category": "abstract_behavior",
        "split": "test",
    },
]

ALL_QUERIES = (
    development_queries
    + validation_queries
    + test_queries
)