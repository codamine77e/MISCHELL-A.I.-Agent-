import subprocess
import time
import threading
import requests
import ollama  # pip install ollama

def start_ollama_server():
    """Starts the Ollama server if it's not already running."""
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=2)
        if response.status_code == 200:
            print("Ollama server is already running.")
            return None
    except requests.ConnectionError:
        pass

    print("Starting Ollama server...")
    process = subprocess.Popen(["ollama", "serve"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    time.sleep(3)  # Wait for the server to become ready
    return process

def inference_task(model_name, prompt, callback=None):
    """Runs inference using Ollama in a background thread."""
    try:
        print(f"[Background] Running inference with model '{model_name}'...")
        response = ollama.generate(model=model_name, prompt=prompt)  # Fixed: use module
        result = response['response']
        if callback:
            callback(result)
        else:
            print(f"[Background] Inference result: {result}")
    except Exception as e:
        print(f"[Background] Error during inference: {e}")

def main():
    # 1. Start Ollama server (if needed)
    server_process = start_ollama_server()

    # 2. Ensure the model is available (optional, pull if missing)
    model = "llama2"
    try:
        ollama.pull(model)  # Fixed: use module
    except Exception as e:
        print(f"Model pull failed: {e}")

    # 3. Run inference in background using a thread
    prompt = "Explain the concept of recursion in simple terms."
    thread = threading.Thread(target=inference_task, args=(model, prompt))
    thread.start()

    # 4. Main thread can do other things
    for i in range(5):
        print(f"[Main] Doing other work... {i+1}/5")
        time.sleep(1)

    # 5. Wait for background thread
    thread.join()

    # 6. Cleanup: if we started the server, stop it
    if server_process:
        print("Stopping Ollama server...")
        server_process.terminate()
        server_process.wait()

if __name__ == "__main__":
    main()