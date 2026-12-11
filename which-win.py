import os, sys

def hits(cmd):
    found = []
    for raw in os.environ.get("PATH", "").split(os.pathsep):
        directory = raw.strip().strip('"')
        if not directory:
            continue
        base = os.path.join(directory, cmd)
        names = [base, base + ".exe", base + ".cmd", base + ".bat", base + ".ps1"]
        for path in names:
            if os.path.isfile(path) and path not in found:
                found.append(path)
    return found

def main():
    if len(sys.argv) != 2:
        print("usage: python which-win.py <command>", file=sys.stderr)
        return 2
    cmd = sys.argv[1]
    found = hits(cmd)
    if not found:
        print(f"which-win: {cmd} not on PATH")
        return 1
    for path in found:
        note = ""
        if "WindowsApps" in path.replace("/", "\\"):
            note = "  windowsapps"
        print(path + note)
    print(f"runs: {found[0]}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
