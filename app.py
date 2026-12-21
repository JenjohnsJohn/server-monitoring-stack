import shutil


def sample(path="."):
    total, used, _ = shutil.disk_usage(path)
    return 100 * used / total


def transition(percent, active=False):
    if not 0 <= percent <= 100:
        raise ValueError("invalid usage")
    return percent > 80 if active else percent >= 90


if __name__ == "__main__":
    usage = sample()
    print({"disk_percent": usage, "alert": transition(usage)})
