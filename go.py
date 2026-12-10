"""Small standard-library command runner for SD-Mastery."""
import argparse
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description="SD-Mastery commands")
    parser.add_argument("command", nargs="?", default="help", choices=["help", "setup", "run", "test", "check"])
    args = parser.parse_args()
    if args.command == "help":
        parser.print_help()
        print("\nrun = demonstrate token bucket and consistent hashing")
    elif args.command == "setup":
        subprocess.check_call([sys.executable, "-m", "venv", ".venv"])
        print("Environment created. No third-party packages are required.")
    elif args.command == "run":
        from sd_mastery.systems import TokenBucket, ConsistentHashRing
        now = [0.0]
        bucket = TokenBucket(3, 1, lambda: now[0])
        print("Token bucket allows:", [bucket.allow() for _ in range(4)])
        ring = ConsistentHashRing(["cache-a", "cache-b", "cache-c"])
        print("Consistent-hash placement:", {key: ring.get_node(key) for key in ["user-1", "user-2", "user-3"]})
    elif args.command == "test":
        subprocess.check_call([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"])
    elif args.command == "check":
        subprocess.check_call([sys.executable, "-m", "compileall", "-q", "sd_mastery", "tests", "go.py"])
        print("Syntax check passed.")


if __name__ == "__main__":
    main()
