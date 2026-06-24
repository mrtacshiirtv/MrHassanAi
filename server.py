from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import replicate
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)

# Initialize Replicate
replicate_api_token = os.getenv('REPLICATE_API_TOKEN')
if replicate_api_token:
    os.environ['REPLICATE_API_TOKEN'] = replicate_api_token

@app.route('/')
def index():
    return send_from_directory('.', 'MrHassanAi_TextToVideo.html')

@app.route('/<path:path>')
def static_files(path):
    return send_from_directory('.', path)

@app.route('/api/generate-video', methods=['POST'])
def generate_video():
    try:
        data = request.json
        prompt = data.get('prompt')
        style = data.get('style', 'cinematic')
        
        if not prompt:
            return jsonify({'error': 'Prompt is required'}), 400
        
        # Map style to appropriate model parameters
        style_map = {
            'cinematic': {
                'model': 'stability-ai/stable-video-diffusion:3f0457e4619daac51203bbcb0c44c1623cb4b81739a21784099537a3968186773',
                'input': {
                    'prompt': prompt,
                    'num_inference_steps': 50,
                    'guidance_scale': 7.5,
                    'negative_prompt': 'blurry, low quality, distorted'
                }
            },
            'animated': {
                'model': 'stability-ai/stable-video-diffusion:3f0457e4619daac51203bbcb0c44c1623cb4b81739a21784099537a3968186773',
                'input': {
                    'prompt': f'anime style {prompt}, vibrant colors, cartoon aesthetic',
                    'num_inference_steps': 50,
                    'guidance_scale': 7.5,
                    'negative_prompt': 'blurry, low quality, distorted'
                }
            },
            'realistic': {
                'model': 'stability-ai/stable-video-diffusion:3f0457e4619daac51203bbcb0c44c1623cb4b81739a21784099537a3968186773',
                'input': {
                    'prompt': f'photorealistic {prompt}, 8k, ultra detailed',
                    'num_inference_steps': 50,
                    'guidance_scale': 7.5,
                    'negative_prompt': 'blurry, low quality, distorted'
                }
            },
            'cartoon': {
                'model': 'stability-ai/stable-video-diffusion:3f0457e4619daac51203bbcb0c44c1623cb4b81739a21784099537a3968186773',
                'input': {
                    'prompt': f'cartoon style {prompt}, pixar style, bright colors',
                    'num_inference_steps': 50,
                    'guidance_scale': 7.5,
                    'negative_prompt': 'blurry, low quality, distorted'
                }
            }
        }
        
        style_config = style_map.get(style, style_map['cinematic'])
        
        # For demo purposes - if no API token, return sample video
        if not replicate_api_token or replicate_api_token == 'your_replicate_api_token_here':
            return jsonify({
                'video_url': 'https://replicate.delivery/pbxt_J8N9zX5X4X4X4X4X4X4X4X4X4X4X4X4X4X4X4X4X4X4X4X4X4X4/sample.mp4',
                'message': 'Demo mode: Please add your REPLICATE_API_TOKEN to .env file for real AI video generation'
            })
        
        # Run the model
        output = replicate.run(
            style_config['model'],
            input=style_config['input']
        )
        
        return jsonify({
            'video_url': output,
            'message': 'Video generated successfully!'
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
