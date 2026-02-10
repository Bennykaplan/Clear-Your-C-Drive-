import os
import shutil
import winshell
import subprocess;

preFetchFolder = r"C:\Windows\Prefetch"
tempFolder = r"C:\Windows\Temp"
perTempFolder = os.getenv("TEMP")  # This is %temp%

#clear folder function 
def clean_folder(path, label):
    print(f"\n--- Cleaning {label} ---")

    if not os.path.exists(path):
        print(f"{label} does not exist")
        return

    try:
        files = os.listdir(path)
    except Exception as e:
        print(f"Cannot access {label}:", e)
        return

    if not files:
        print(f"{label} is empty, nothing to delete")
        return

    for file in files:
        try:
            os.remove(os.path.join(path, file))
            print("Removed:", file)
        except Exception as e:
            print("Could not delete", file, "-", e)

# Step 1: — Prefetch
clean_folder(preFetchFolder, "prefetch")

# Step 2: — C:\Windows\Temp
clean_folder(tempFolder, "temp")

# Step 3: — %temp%
clean_folder(perTempFolder, "%temp%")


# step 4: optimize the C drive 
os.system("defrag C: /O");


#step 5: run ipconfig/flushDNS
os.system('ipconfig/flushdns');
print("ipconfig flushed!🗑️")

#step 6: execute wsreset
os.system("wsreset.exe");
print("Executed wsreset");

#step 7: empty recycle bin
print("\n--- Emptying Recycle Bin ---")
winshell.recycle_bin().empty(confirm=False, show_progress=False, sound=True);
print("Recycle bin is empty and cleaned");






