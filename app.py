from flask import Flask, jsonify, request, send_from_directory
import main as todo

app = Flask(__name__, static_folder='.', static_url_path='')


@app.route('/')
def index():
    return send_from_directory('.', 'todowebpage.html')


@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    return jsonify(todo.viewtasks())


@app.route('/api/tasks', methods=['POST'])
def post_task():
    data = request.get_json()
    if not data or 'task' not in data:
        return jsonify({'error': 'Missing `task`'}), 400
    todo.addtask(data['task'])
    return jsonify({'tasks': todo.viewtasks()}), 201


@app.route('/api/tasks', methods=['DELETE'])
def delete_task():
    data = request.get_json()
    if not data or 'task' not in data:
        return jsonify({'error': 'Missing `task`'}), 400
    todo.deletetask(data['task'])
    return jsonify({'tasks': todo.viewtasks()})


@app.route('/api/tasks/clear', methods=['POST'])
def clear_tasks():
    todo.clearalltasks()
    return jsonify({'tasks': todo.viewtasks()})


if __name__ == '__main__':
    app.run(debug=True, port=5000)
