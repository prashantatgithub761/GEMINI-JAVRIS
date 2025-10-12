import uvicorn
import time
import multiprocessing

def run_backend():
    """Start the FastAPI backend with Uvicorn."""
    uvicorn.run(
        "backend.app:app",   # 👈 this points to app object inside backend/app.py
        host="127.0.0.1",
        port=8000,
        reload=True
    )

def main():
    print("🚀 Starting Virtual Event Assistant...")
    
    # Start backend in a separate process
    backend_process = multiprocessing.Process(target=run_backend)
    backend_process.start()

    # Wait for backend to start
    print("Waiting for backend to be ready...")
    time.sleep(3)

    # Here you can start your CLI / voice assistant / frontend etc.
    # Example:
    print("✅ Backend is running at http://127.0.0.1:8000")

    try:
        backend_process.join()
    except KeyboardInterrupt:
        print("\nStopping backend...")
        backend_process.terminate()

if __name__ == "__main__":
    main()
