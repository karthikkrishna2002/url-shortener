from flask import Blueprint, request, jsonify, redirect
from app.models import save_url_mapping, get_url_data, increment_click
from app.utils import generate_short_code, is_valid_url

api = Blueprint('api', __name__)

@api.route('/')
def health_check():
    return jsonify({
        "status": "healthy",
        "service": "URL Shortener API"
    })

@api.route('/api/health')
def api_health():
    return jsonify({
        "status": "ok",
        "message": "URL Shortener API is running"
    })

@api.route('/api/shorten', methods=['POST'])
def shorten_url():
    data = request.get_json()
    if not data or 'url' not in data:
        return jsonify({"error": "Missing 'url' in request body"}), 400

    original_url = data['url']
    if not is_valid_url(original_url):
        return jsonify({"error": "Invalid URL format"}), 400

    short_code = generate_short_code()
    while get_url_data(short_code):
        short_code = generate_short_code()

    save_url_mapping(short_code, original_url)

    return jsonify({
        "short_code": short_code,
        "short_url": f"http://localhost:5000/{short_code}"
    }), 201

@api.route('/<short_code>', methods=['GET'])
def redirect_to_original(short_code):
    url_data = get_url_data(short_code)
    if not url_data:
        return jsonify({"error": "Short code not found"}), 404

    increment_click(short_code)
    return redirect(url_data["url"], code=302)

@api.route('/api/stats/<short_code>', methods=['GET'])
def get_stats(short_code):
    url_data = get_url_data(short_code)
    if not url_data:
        return jsonify({"error": "Short code not found"}), 404

    return jsonify({
        "url": url_data["url"],
        "clicks": url_data["clicks"],
        "created_at": url_data["created_at"].isoformat()
    })
