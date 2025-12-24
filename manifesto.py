import time

def start_engine():
    print("💼 Opening Founders Garage...")
    time.sleep(1)
    
    checklist = [
        "Checking ambition...... 100%",
        "Loading coffee......... DONE",
        "Initializing ideas..... READY"
    ]
    
    for item in checklist:
        print(item)
        time.sleep(0.5)
        
    print("\n🚀 SYSTEM READY. The journey starts here.")

if __name__ == "__main__":
    start_engine()
