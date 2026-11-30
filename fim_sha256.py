#!/usr/bin/env python3
"""
Lightweight File Integrity Monitoring System (FIM) using SHA-256.
Uses Python standard library only.
"""

import hashlib
import json
import os
from datetime import datetime

BASELINE_FILE = "fim_baseline.json"


def sha256_file(file_path):
    """Calculate SHA-256 hash of a file, reading it in chunks."""
    digest = hashlib.sha256()
    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            digest.update(chunk)
    return digest.hexdigest()


def scan_folder(folder):
    """Return relative file paths and SHA-256 hashes for files in folder."""
    results = {}
    baseline_path = os.path.abspath(BASELINE_FILE)

    for root, _, files in os.walk(folder):
        for filename in files:
            path = os.path.join(root, filename)
            if os.path.abspath(path) == baseline_path:
                continue
            try:
                relative_path = os.path.relpath(path, folder)
                results[relative_path] = sha256_file(path)
            except (PermissionError, OSError) as error:
                print(f"[SKIP] Could not read {path}: {error}")
    return results


def save_baseline(folder):
    hashes = scan_folder(folder)
    baseline = {
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "folder": os.path.abspath(folder),
        "hashes": hashes,
    }
    with open(BASELINE_FILE, "w", encoding="utf-8") as file:
        json.dump(baseline, file, indent=2)
    print(f"\n[+] Baseline saved to {BASELINE_FILE}")
    print(f"[+] Files recorded: {len(hashes)}")


def check_integrity(folder):
    if not os.path.exists(BASELINE_FILE):
        print("[!] Baseline not found. Create one first (menu option 1).")
        return

    with open(BASELINE_FILE, "r", encoding="utf-8") as file:
        baseline = json.load(file)

    original = baseline.get("hashes", {})
    current = scan_folder(folder)

    original_files = set(original)
    current_files = set(current)

    added = sorted(current_files - original_files)
    deleted = sorted(original_files - current_files)
    modified = sorted(
        path for path in original_files & current_files
        if original[path] != current[path]
    )
    unchanged = sorted(
        path for path in original_files & current_files
        if original[path] == current[path]
    )

    print("\n" + "=" * 60)
    print("             FILE INTEGRITY REPORT")
    print("=" * 60)
    print(f"Scan time: {datetime.now().isoformat(timespec='seconds')}")
    print(f"Folder: {os.path.abspath(folder)}")
    print("-" * 60)

    for label, items in (
        ("UNCHANGED", unchanged),
        ("MODIFIED", modified),
        ("NEW / ADDED", added),
        ("DELETED", deleted),
    ):
        print(f"\n{label} ({len(items)}):")
        if items:
            for item in items:
                print(f"  {item}")
        else:
            print("  None")

    print("\n" + "-" * 60)
    print(f"Summary: {len(unchanged)} unchanged | {len(modified)} modified | "
          f"{len(added)} added | {len(deleted)} deleted")
    print("=" * 60)


def main():
    print("Lightweight File Integrity Monitoring System (SHA-256)")
    folder = input("Enter the folder path to monitor: ").strip().strip('"')

    if not os.path.isdir(folder):
        print("[!] Folder does not exist or is not a directory.")
        return

    while True:
        print("\nMENU")
        print("1. Create / update trusted baseline")
        print("2. Check file integrity")
        print("3. Exit")
        choice = input("Select an option (1-3): ").strip()

        if choice == "1":
            save_baseline(folder)
        elif choice == "2":
            check_integrity(folder)
        elif choice == "3":
            print("Exiting.")
            break
        else:
            print("[!] Invalid option. Choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
