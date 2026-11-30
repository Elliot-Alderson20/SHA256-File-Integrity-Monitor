# SHA-256 File Integrity Monitoring System

## Overview
This project implements a lightweight File Integrity Monitoring (FIM) system using Python and the SHA-256 cryptographic hashing algorithm. It helps identify changes in files by comparing their current cryptographic hashes with a previously stored trusted baseline.

## Objectives
- Generate SHA-256 hashes for files.
- Create a trusted baseline of file hashes.
- Detect modified files.
- Detect newly added files.
- Detect deleted files.
- Generate an integrity status report.

## Features
- SHA-256 hash generation.
- Baseline creation and storage.
- File modification detection.
- New file detection.
- Deleted file detection.
- Command-line interface.
- Lightweight implementation using Python's built-in libraries.

## Technologies Used
- Python 3
- hashlib
- os
- json
- datetime

## How It Works
1. Select a directory to monitor.
2. Create a baseline of the directory's files.
3. Calculate SHA-256 hashes.
4. Scan the directory again.
5. Compare current hashes against the baseline.
6. Identify unchanged, modified, added and deleted files.

## Installation and Execution

No third-party packages are required.

```bash
python fim_sha256.py
```

Enter the directory path you want to monitor when prompted.

### Menu
1. Create/update trusted baseline
2. Check file integrity
3. Exit

## Testing
The system is tested using four scenarios:

| Test | Expected Result |
|---|---|
| Original files | Unchanged |
| Modify a file | Modified detected |
| Add a file | New file detected |
| Delete a file | Deleted file detected |

## Limitations
- Baseline storage requires protection against unauthorized modification.
- Monitoring is performed when a scan is initiated.
- The system does not identify the person responsible for a change.
- The system does not automatically restore modified files.

## Future Scope
- Real-time file monitoring.
- Secure baseline storage.
- Automated alerts.
- Graphical user interface.
- Logging and audit history.

## Research Foundation
This project implements a simplified hash-based file integrity monitoring approach inspired by existing cybersecurity research on file integrity monitoring.

## Author
M.Tech Cyber Security Student

## Disclaimer
This project is developed for academic and educational purposes.
