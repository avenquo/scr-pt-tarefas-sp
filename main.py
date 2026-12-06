repo_docs = []

repo_docs.append("README.md")
repo_docs.append("CONTRIBUTING.md")
repo_docs.append("SECURITY.md")

repo_docs.sort()

for doc in repo_docs:
    print(f"[*] Found: {doc}")

print("[+] Initial scan complete.")
