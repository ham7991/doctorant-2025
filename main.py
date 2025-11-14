import debugpy

# Allow VS Code to attach to this process on port 5678
debugpy.listen(("0.0.0.0", 5678))
print("Waiting for debugger to attach...")
debugpy.wait_for_client()
print("Debugger attached!")

# --- Your actual code below ---


def main():
    print("Running main code...")
    # Your logic here


if __name__ == "__main__":
    main()
