name = input("Enter file name: ").lower()
bad = (".exe", ".bat", ".vbs", ".js", ".scr")

if name.endswith(bad):
    print("Suspicious file")
else:
    print("File looks safe")
