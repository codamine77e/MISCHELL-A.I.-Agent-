import brain
def main():
    # 1. Start Ollama server (if needed)
    server_process = brain.OllamaManager.start_ollama_server()

    # 2. Run inference with a test prompt
    test_prompt = "What is the capital of France?"
    def print_response(response):
        print(f"Inference response: {response}")

    brain.OllamaManager.inference_task(model_name="llama2", prompt=test_prompt, callback=print_response)

    # 3. Keep the main thread alive to allow background tasks to complete
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("Shutting down...")
        if server_process:
            server_process.terminate()