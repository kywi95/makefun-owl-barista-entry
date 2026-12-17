"""Entry for Brewed to Perfection: A Sleepy Owl Barista's First Latte Art on make.fun."""
import os
import shutil

# Guard: keep the entry within the bounty brief limits.
def main():
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
    assert os.path.isfile(src), "entry.jpg must exist"
    assert os.path.getsize(src) <= 1024 * 1024, "entry.jpg must be at most 1 MiB"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")

if __name__ == "__main__":
    main()
