from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory data store
staff = {}

@app.route('/staff', methods=['POST'])
def create_staff():
    data = request.json
    staff_id = str(len(staff) + 1)
    staff[staff_id] = data
    return jsonify({"id": staff_id, "message": "Staff added successfully"}), 201

@app.route('/staff/<staff_id>', methods=['GET'])
def get_staff(staff_id):
    if staff_id in staff:
        return jsonify(staff[staff_id]), 200
    return jsonify({"error": "Staff not found"}), 404

@app.route('/staff', methods=['GET'])
def get_all_staff():
    return jsonify(staff), 200

@app.route('/staff/<staff_id>', methods=['PUT'])
def update_staff(staff_id):
    if staff_id in staff:
        staff[staff_id].update(request.json)
        return jsonify({"message": "Staff updated successfully"}), 200
    return jsonify({"error": "Staff not found"}), 404

@app.route('/staff/<staff_id>', methods=['DELETE'])
def delete_staff(staff_id):
    if staff_id in staff:
        del staff[staff_id]
        return jsonify({"message": "Staff deleted successfully"}), 200
    return jsonify({"error": "Staff not found"}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
