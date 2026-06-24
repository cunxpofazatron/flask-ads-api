from flask import Flask, jsonify, request
from datetime import datetime

app = Flask(__name__)

advertisements = {}
id_counter = 1

@app.route('/advertisements/<int:ad_id>', methods=['GET'])
def get_advertisement(ad_id):
    ad = advertisements.get(ad_id)
    if not ad:
        return jsonify({'error': 'Объявление не найдено'}), 404
    return jsonify(ad), 200

@app.route('/advertisements', methods=['POST'])
def create_advertisement():
    global id_counter

    data = request.json

    if not data or 'title' not in data or 'description' not in data or 'owner' not in data:
        return jsonify({'error': 'Отсутствуют обязательные поля (title, description, owner)'}), 400

    new_ad = {
        'id': id_counter,
        'title': data['title'],
        'description': data['description'],
        'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'owner': data['owner']
    }

    advertisements[id_counter] = new_ad
    id_counter += 1

    return jsonify(new_ad), 201

@app.route('/advertisements/<int:ad_id>', methods=['PATCH'])
def edit_advertisement(ad_id):
    ad = advertisements.get(ad_id)
    if not ad:
        return jsonify({'error': 'Объявление не найдено'}), 404

    data = request.json
    if not data:
        return jsonify({'error': 'Данные для обновления не переданы'}), 400

    if 'title' in data:
        ad['title'] = data['title']
    if 'description' in data:
        ad['description'] = data['description']
    if 'owner' in data:
        ad['owner'] = data['owner']

    return jsonify(ad), 200

@app.route('/advertisements/<int:ad_id>', methods=['DELETE'])
def delete_advertisement(ad_id):
    if ad_id not in advertisements:
        return jsonify({'error': 'Объявление не найдено'}), 404

    del advertisements[ad_id]
    return jsonify({'status': 'Успешно удалено'}), 200

if __name__ == '__main__':
    app.run(debug=True)
