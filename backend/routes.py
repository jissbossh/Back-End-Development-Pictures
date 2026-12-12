from flask import Blueprint, jsonify, request
from backend.data import pictures

pictures_bp = Blueprint('pictures', __name__)

@pictures_bp.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "OK"})

@pictures_bp.route('/count', methods=['GET'])
def count():
    return jsonify({"count": len(pictures)})

@pictures_bp.route('/picture', methods=['GET'])
def get_pictures():
    return jsonify(pictures)

@pictures_bp.route('/picture/<int:id>', methods=['GET'])
def get_picture(id):
    pic = next((p for p in pictures if p['id'] == id), None)
    return (jsonify(pic), 200) if pic else (jsonify({"message": "picture not found"}), 404)

@pictures_bp.route('/picture', methods=['POST'])
def post_picture():
    new_pic = request.get_json()
    pictures.append(new_pic)
    return jsonify(new_pic), 201

@pictures_bp.route('/picture/<int:id>', methods=['PUT'])
def update_picture(id):
    pic = next((p for p in pictures if p['id'] == id), None)
    if not pic:
        return jsonify({"message": "picture not found"}), 404
    pic.update(request.get_json())
    return jsonify(pic), 200

@pictures_bp.route('/picture/<int:id>', methods=['DELETE'])
def delete_picture(id):
    global pictures
    pictures = [p for p in pictures if p['id'] != id]
    return '', 204