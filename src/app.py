from datetime import datetime, timezone

def get_status():
    return {
        "service": "Elevate Labs DevOps Task 4",
        "version": "v1.0.0",
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

if __name__ == "__main__":
    print(get_status())
