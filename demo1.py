import shutil
def check_disk_usage():
    total, used, free = shutil.disk_usage("/")
    total_gb = total / (1024 ** 3)
    used_gb = total / (1024 ** 3)
    free_gb = total / (1024 ** 3)

    usage_percentage = (used / total) * 100
    print(f"total Disk:{total_gb: .2f}GB")
    print(f"Used Disk:{used_gb: .2f}GB")
    print(f"Free Disk:{free_gb: .2f}GB")
    print(f"total Disk:{usage_percentage: .2f}GB")

    if usage_percentage >80:
        print("Warining: Disk usage is above 80%!!")
    else:
        print("Disk usage is under control")
check_disk_usage()