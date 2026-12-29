# Version 2 dev and validation queries, written against ATT&CK v20.2.
# Drafted by Claude: review each query and label before relying on the scores.
# To use: in retrieval_queries.py, change "from .deval_queries" to "from .deval_queries_v2".

development_queries = [
    # paraphrased_behavior
    {"query": 'The intruder harvested stored sign-in secrets from the operating system after gaining admin rights.', "expected": "T1003", "category": "paraphrased_behavior", "split": "development"},
    {"query": 'The attacker pulled together a roster of who has a login on the machine.', "expected": "T1087", "category": "paraphrased_behavior", "split": "development"},
    {"query": 'They checked which programs were currently running on the victim computer.', "expected": "T1057", "category": "paraphrased_behavior", "split": "development"},
    {"query": "The malware noted the computer's operating system build and processor type before doing anything else.", "expected": "T1082", "category": "paraphrased_behavior", "split": "development"},
    {"query": 'The intruder browsed through folders looking to see what documents were stored there.', "expected": "T1083", "category": "paraphrased_behavior", "split": "development"},
    {"query": 'They tried one common password against hundreds of different employees to avoid locking anyone out.', "expected": "T1110.003", "category": "paraphrased_behavior", "split": "development"},
    {"query": 'The attacker knocked on many ports of nearby servers to see which ones answered.', "expected": "T1046", "category": "paraphrased_behavior", "split": "development"},
    {"query": 'The implant periodically took pictures of whatever the victim had on their display.', "expected": "T1113", "category": "paraphrased_behavior", "split": "development"},
    {"query": "The crooks scrambled the company's documents and demanded payment for the key.", "expected": "T1486", "category": "paraphrased_behavior", "split": "development"},
    {"query": 'Before extortion began, they removed the built-in backups so the victim could not roll the machine back.', "expected": "T1490", "category": "paraphrased_behavior", "split": "development"},
    {"query": 'A staff member received a targeted email carrying a booby-trapped invoice as a file.', "expected": "T1566.001", "category": "paraphrased_behavior", "split": "development"},
    {"query": 'The malicious program was given the same name and location as a trusted Windows file.', "expected": "T1036.005", "category": "paraphrased_behavior", "split": "development"},
    {"query": 'The intruder emptied the Windows security and system records to remove traces of the break-in.', "expected": "T1685.005", "category": "paraphrased_behavior", "split": "development"},
    {"query": 'The attacker typed instructions into a built-in interpreter to carry out tasks on the victim machine.', "expected": "T1059", "category": "paraphrased_behavior", "split": "development"},
    # technical_description
    {"query": 'procdump.exe was run with -ma against lsass.exe and the resulting .dmp file was saved to C:\\Temp.', "expected": "T1003.001", "category": "technical_description", "split": "development"},
    {"query": 'The operator ran reg save on HKLM\\SAM and HKLM\\SYSTEM and copied both hive files off the server.', "expected": "T1003.002", "category": "technical_description", "split": "development"},
    {"query": 'The command net user /domain was executed from a compromised workstation.', "expected": "T1087.002", "category": "technical_description", "split": "development"},
    {"query": 'Username and password pairs leaked from an unrelated website were replayed against the VPN portal.', "expected": "T1110.004", "category": "technical_description", "split": "development"},
    {"query": 'The operator opened mstsc.exe and connected to an internal server on TCP port 3389 with a stolen account.', "expected": "T1021.001", "category": "technical_description", "split": "development"},
    {"query": 'pwsh.exe was launched with -nop -w hidden -enc followed by a long Base64 string.', "expected": "T1059.001", "category": "technical_description", "split": "development"},
    {"query": 'schtasks /create /sc minute /mo 30 was used to run update.exe under the SYSTEM account.', "expected": "T1053.005", "category": "technical_description", "split": "development"},
    {"query": 'sc.exe create was used to point a new auto-start entry at a payload in ProgramData.', "expected": "T1543.003", "category": "technical_description", "split": "development"},
    {"query": 'A value referencing the implant was added under HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run.', "expected": "T1547.001", "category": "technical_description", "split": "development"},
    {"query": 'wmic /node:FILESRV01 process call create was used to start a binary on the remote host.', "expected": "T1047", "category": "technical_description", "split": "development"},
    {"query": 'The Windows Installer utility was run with /q /i and a web address to fetch and install a remote package.', "expected": "T1218.007", "category": "technical_description", "split": "development"},
    {"query": "curl uploaded a ZIP file over plain FTP to a server unrelated to the implant's control channel.", "expected": "T1048.003", "category": "technical_description", "split": "development"},
    {"query": 'certutil -urlcache -split -f was used to pull an executable from an external host onto the endpoint.', "expected": "T1105", "category": "technical_description", "split": "development"},
    # abstract_behavior
    {"query": 'The adversary repeatedly attempted to authenticate with candidate secrets until access was granted.', "expected": "T1110", "category": "abstract_behavior", "split": "development"},
    {"query": 'The intruder sought to learn which other machines could be reached from their foothold.', "expected": "T1018", "category": "abstract_behavior", "split": "development"},
    {"query": 'The adversary wanted to understand how the victim host was addressed and routed.', "expected": "T1016", "category": "abstract_behavior", "split": "development"},
    {"query": 'The attacker tried to establish who was operating the compromised computer.', "expected": "T1033", "category": "abstract_behavior", "split": "development"},
    {"query": 'The adversary moved onward by signing in to a service that accepts inbound connections on another machine.', "expected": "T1021", "category": "abstract_behavior", "split": "development"},
    {"query": 'The intruder gathered files of interest held on the compromised computer itself.', "expected": "T1005", "category": "abstract_behavior", "split": "development"},
    {"query": 'Stolen information left the network along the same path the attacker used to direct the implant.', "expected": "T1041", "category": "abstract_behavior", "split": "development"},
    {"query": 'The adversary gained entry by signing in as a genuine user whose login details they already held.', "expected": "T1078", "category": "abstract_behavior", "split": "development"},
    {"query": 'The attacker abused a software flaw to obtain higher permissions than they started with.', "expected": "T1068", "category": "abstract_behavior", "split": "development"},
    # incident_report_language
    {"query": 'Analysts found that the actor had collected documents into C:\\Users\\Public\\staging in the days before they were taken.', "expected": "T1074.001", "category": "incident_report_language", "split": "development"},
    {"query": 'The group used rclone to send the collected project files to an account on MEGA.', "expected": "T1567.002", "category": "incident_report_language", "split": "development"},
    # multi_concept
    {"query": 'Using a harvested administrator password, the operator mapped \\\\HOST\\C$ and dropped a tool onto it.', "expected": "T1021.002", "category": "multi_concept", "split": "development"},
    {"query": 'Before delivering it to victims, the actors packed their loader with UPX to hinder antivirus scanning.', "expected": "T1027.002", "category": "multi_concept", "split": "development"},
]

dev_additions = []

validation_queries = [
    # technical_description
    {"query": 'A non-domain-controller host issued directory replication requests to obtain the krbtgt password hash.', "expected": "T1003.006", "category": "technical_description", "split": "validation"},
    {"query": 'Rubeus requested service tickets for accounts with SPNs, which were then cracked offline.', "expected": "T1558.003", "category": "technical_description", "split": "validation"},
    {"query": 'sekurlsa::pth was used to start a process with a captured NTLM hash instead of a password.', "expected": "T1550.002", "category": "technical_description", "split": "validation"},
    {"query": 'A permanent __EventFilter was bound to a CommandLineEventConsumer to relaunch the payload.', "expected": "T1546.003", "category": "technical_description", "split": "validation"},
    {"query": "A line beginning */10 * * * * was added to a Linux user's job table to run a shell script.", "expected": "T1053.003", "category": "technical_description", "split": "validation"},
    {"query": 'The attacker appended their own public key to /root/.ssh/authorized_keys.', "expected": "T1098.004", "category": "technical_description", "split": "validation"},
    {"query": 'LD_PRELOAD was set so that a rogue shared object loaded into every new process.', "expected": "T1574.006", "category": "technical_description", "split": "validation"},
    {"query": 'nltest /domain_trusts was run to list how the Active Directory domains were connected.', "expected": "T1482", "category": "technical_description", "split": "validation"},
    # paraphrased_behavior
    {"query": 'The spyware watched for anything the user copied and pasted, such as wallet addresses.', "expected": "T1115", "category": "paraphrased_behavior", "split": "validation"},
    {"query": 'The implant secretly switched on the microphone to listen in on the room.', "expected": "T1123", "category": "paraphrased_behavior", "split": "validation"},
    {"query": "Attackers turned on the victim's webcam to watch them.", "expected": "T1125", "category": "paraphrased_behavior", "split": "validation"},
    {"query": 'A hidden component recorded every key the victim pressed, including their passwords.', "expected": "T1056.001", "category": "paraphrased_behavior", "split": "validation"},
    {"query": "The intruder signed in to the company's mail server and downloaded executives' messages.", "expected": "T1114.002", "category": "paraphrased_behavior", "split": "validation"},
    {"query": 'After running their tools, the attackers removed them from disk to cover their tracks.', "expected": "T1070.004", "category": "paraphrased_behavior", "split": "validation"},
    {"query": 'Just before encrypting data, they shut off the database and backup programs running in the background.', "expected": "T1489", "category": "paraphrased_behavior", "split": "validation"},
    {"query": 'The malware forced the machines to restart so that employees lost access.', "expected": "T1529", "category": "paraphrased_behavior", "split": "validation"},
    # incident_report_language
    {"query": "The threat actor exploited an unpatched vulnerability in the organization's internet-facing web application.", "expected": "T1190", "category": "incident_report_language", "split": "validation"},
    {"query": 'Recipients were sent messages urging them to click a URL that led to a fake document download.', "expected": "T1566.002", "category": "incident_report_language", "split": "validation"},
    {"query": 'Responders observed that the intruders installed AnyDesk on several servers to retain hands-on control.', "expected": "T1219.002", "category": "incident_report_language", "split": "validation"},
    {"query": 'The actor used PsExec to run the ransomware binary across the domain.', "expected": "T1569.002", "category": "incident_report_language", "split": "validation"},
    {"query": "Initial access was traced to the company's exposed VPN gateway, which accepted logins without a second factor.", "expected": "T1133", "category": "incident_report_language", "split": "validation"},
    {"query": 'The operators ran Chisel to wrap their RDP traffic inside an HTTP connection to an external server.', "expected": "T1572", "category": "incident_report_language", "split": "validation"},
    # abstract_behavior
    {"query": 'The adversary looked for folders that other computers were offering over the network.', "expected": "T1135", "category": "abstract_behavior", "split": "validation"},
    {"query": 'The intruder examined which communications the host currently had open with other systems.', "expected": "T1049", "category": "abstract_behavior", "split": "validation"},
    {"query": 'The adversary set up a process that gathered material of interest without anyone operating it by hand.', "expected": "T1119", "category": "abstract_behavior", "split": "validation"},
    {"query": "The attacker consumed the victim's computing capacity for their own financial benefit.", "expected": "T1496", "category": "abstract_behavior", "split": "validation"},
    {"query": "The adversary altered the operating system's central configuration database to change how it behaved.", "expected": "T1112", "category": "abstract_behavior", "split": "validation"},
    # multi_concept
    {"query": 'The loader started svchost.exe suspended, swapped out its code for the payload, and resumed it.', "expected": "T1055.012", "category": "multi_concept", "split": "validation"},
    {"query": 'After extracting a Kerberos ticket from memory, the operator injected it to open a file server as that user.', "expected": "T1550.003", "category": "multi_concept", "split": "validation"},
    {"query": 'The victim opened the emailed spreadsheet and enabled macros, which then fetched a second program.', "expected": "T1204.002", "category": "multi_concept", "split": "validation"},
]

validation_additions = []
