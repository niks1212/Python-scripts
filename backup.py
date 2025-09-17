import shutil, datetime

src = "/home/ubuntu/data"
dest = f"/home/ubuntu/backup_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}"

try:
    shutil.copytree(src, dest)
    print("Backup successful:", dest)
except Exception as e:
    print("Backup failed:", e)

