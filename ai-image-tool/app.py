import os
import uuid
import json
from datetime import datetime
from flask import Flask, request, jsonify, render_template, send_file
import stripe

app = Flask(__name__)
app.secret_key = os.urandom(24).hex()
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max upload

# Stripe config from env vars
stripe.api_key = os.environ.get('STRIPE_SECRET_KEY', '')
STRIPE_PUBLISHABLE_KEY = os.environ.get('STRIPE_PUBLISHABLE_KEY', '')

UPLOAD_FOLDER = "uploads"
RESULTS_FOLDER = "results"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULTS_FOLDER, exist_ok=True)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def remove_background(input_path, output_path):
    """Remove background using rembg library."""
    from rembg import remove
    from PIL import Image
    
    with open(input_path, 'rb') as f:
        input_data = f.read()
    
    output_data = remove(input_data)
    
    with open(output_path, 'wb') as f:
        f.write(output_data)
    
    return output_path

def upscale_image(input_path, output_path, scale=2):
    """Upscale image using simple resize (basic version)."""
    from PIL import Image
    
    img = Image.open(input_path)
    width, height = img.size
    new_size = (width * scale, height * scale)
    img_resized = img.resize(new_size, Image.LANCZOS)
    img_resized.save(output_path, quality=95)
    return output_path

@app.route('/')
def index():
    return render_template('index.html', stripe_key=STRIPE_PUBLISHABLE_KEY)

@app.route('/process', methods=['POST'])
def process_image():
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
    
    file = request.files['file']
    operation = request.form.get('operation', 'remove_bg')
    
    if file.filename == '':
        return jsonify({"error": "No file selected"}), 400
    
    if not allowed_file(file.filename):
        return jsonify({"error": "File type not supported. Use PNG, JPG, JPEG, or WEBP"}), 400
    
    file_id = uuid.uuid4().hex[:12]
    ext = file.filename.rsplit('.', 1)[1].lower()
    upload_path = os.path.join(UPLOAD_FOLDER, f"{file_id}.{ext}")
    file.save(upload_path)
    
    try:
        if operation == 'remove_bg':
            result_ext = 'png'
            result_path = os.path.join(RESULTS_FOLDER, f"{file_id}_nobg.{result_ext}")
            remove_background(upload_path, result_path)
            result_label = "Background Removed"
        elif operation == 'upscale':
            result_ext = ext
            result_path = os.path.join(RESULTS_FOLDER, f"{file_id}_upscaled.{result_ext}")
            upscale_image(upload_path, result_path, scale=2)
            result_label = "Upscaled 2x"
        elif operation == 'both':
            # First remove background, then upscale
            nobg_path = os.path.join(RESULTS_FOLDER, f"{file_id}_nobg.png")
            remove_background(upload_path, nobg_path)
            result_path = os.path.join(RESULTS_FOLDER, f"{file_id}_both.png")
            upscale_image(nobg_path, result_path, scale=2)
            os.remove(nobg_path)
            result_label = "Background Removed + Upscaled 2x"
        else:
            return jsonify({"error": "Invalid operation"}), 400
        
        os.remove(upload_path)
        
        result_id = os.path.basename(result_path).rsplit('.', 1)[0]
        
        return jsonify({
            "success": True,
            "result_id": result_id,
            "result_label": result_label,
            "download_url": f"/download/{result_id}"
        })
    except ImportError as e:
        return jsonify({"error": f"Library import error: {str(e)}. Run: pip install rembg pillow"}), 500
    except Exception as e:
        # Clean up
        if os.path.exists(upload_path):
            os.remove(upload_path)
        return jsonify({"error": str(e)}), 500

@app.route('/download/<result_id>')
def download(result_id):
    for f in os.listdir(RESULTS_FOLDER):
        if f.startswith(result_id):
            result_path = os.path.join(RESULTS_FOLDER, f)
            if os.path.exists(result_path):
                return send_file(result_path, as_attachment=True, download_name=f)
    return jsonify({"error": "File not found"}), 404

@app.route('/create-checkout', methods=['POST'])
def create_checkout():
    try:
        session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[{
                'price_data': {
                    'currency': 'aud',
                    'product_data': {'name': 'AI Image Tool - 5 Credits'},
                    'unit_amount': 1490,  # $14.90
                },
                'quantity': 1,
            }],
            mode='payment',
            success_url=request.host_url.rstrip('/') + '?success=1',
            cancel_url=request.host_url.rstrip('/'),
        )
        return jsonify({'url': session.url})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/create-subscription', methods=['POST'])
def create_subscription():
    try:
        session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[{
                'price_data': {
                    'currency': 'aud',
                    'product_data': {'name': 'AI Image Tool Pro - Monthly'},
                    'unit_amount': 1999,  # $19.99
                    'recurring': {'interval': 'month'},
                },
                'quantity': 1,
            }],
            mode='subscription',
            success_url=request.host_url.rstrip('/') + '?success=1',
            cancel_url=request.host_url.rstrip('/'),
        )
        return jsonify({'url': session.url})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5002))
    app.run(host='0.0.0.0', port=port)
