from flask import Flask, jsonify
import time

app = Flask(__name__)

# Track metrics
request_count = 0
start_time = time.monotonic()

@app.before_request
def increment_request_count():
    global request_count
    request_count += 1

@app.route('/')
def home():
    return "Hi everyone, I'm Emre Arslan. I work as a DevOps Engineer, specializing in automation, cloud infrastructure, container orchestration, and observability systems."

@app.route('/health')
def health():
    return jsonify({"status": "healthy"})

@app.route('/version')
def version():
    return jsonify({
        "service": "demo-devops-service",
        "version": "1.0.0"
    })

@app.route('/metrics')
def metrics():
    uptime = time.monotonic() - start_time
    return f"""# HELP request_count Total number of requests
# TYPE request_count counter
request_count {request_count}

# HELP uptime_seconds Service uptime in seconds
# TYPE uptime_seconds gauge
uptime_seconds {uptime:.2f}
""", 200, {'Content-Type': 'text/plain; charset=utf-8'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
