from flask import Flask, jsonify, request
from flask_cors import CORS
import pyttsx3
import os

app = Flask(__name__)
CORS(app)

# Initialize text-to-speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 150)  # Slower speed for kids
engine.setProperty('volume', 0.9)

# Story data embedded in API
story_data = {
    0: {
        'title':'Baby Jesus is Born!',
        'img':'images/jesus_baby.jpg',
        'text':'Baby Jesus was born in a stable in Bethlehem. Shepherds came to see Him. Then wise men from far away brought Him special gifts of gold, frankincense, and myrrh. Everyone was so happy! He is God\'s special Son.',
        'verse':'Luke 2:11 — "For unto you is born this day in the city of David a Savior, who is Christ the Lord." (ESV)',
        'choices':[('Let\'s Grow Up','1')]
    },
    1: {
        'title':'Jesus Helps His Family',
        'img':'images/nazareth.jpg',
        'text':'When Jesus was little, he lived in Nazareth and helped his dad, Joseph, with carpentry. He learned to be kind and wise.',
        'verse':'Luke 2:52 — "And Jesus increased in wisdom and in stature and in favor with God and man." (ESV)',
        'choices':[('Keep Going','2')]
    },
    2: {
        'title':'Baptism: Jesus is Ready!',
        'img':'images/john_baptist.jpg',
        'text':'Jesus went to John the Baptist to be baptized in the river. When Jesus came out of the water, something AMAZING happened! The Holy Spirit came down like a beautiful white dove! God\'s voice from the sky said, "This is My beloved Son! I am very pleased with Him!"',
        'verse':'Matthew 3:16-17 — "And when Jesus was baptized, immediately he went up from the water, and behold, the heavens were opened to him, and he saw the Spirit of God descending like a dove and alighting on him; and behold, a voice from heaven said, \'This is my beloved Son, with whom I am well pleased.\'" (ESV)',
        'choices':[
            ('Jesus Goes to the Desert','30'),
        ]
    },
    30: {
        'title':'Jesus Faces a Big Test in the Desert',
        'img':'images/desert.jpg',
        'text':'Jesus went into the desert to pray and think about His special mission. He didn\'t eat for 40 days! The devil came and tried to trick Jesus. He said, "If you\'re really God\'s Son, turn these rocks into bread!" But Jesus said, "No! I trust God. God will take care of me." **What should Jesus do when the devil tempts him again?**',
        'verse':'Matthew 4:3-4 — "And the tempter came and said to him, \'If you are the Son of God, command these stones to become loaves of bread.\' But he answered, \'It is written, Man shall not live by bread alone, but by every word that proceeds from the mouth of God.\'" (ESV)',
        'choices':[
            ('Stay Strong and Trust God!','31'),
            ('Give up and go home.','99')
        ]
    },
    31: {
        'title':'Jesus Wins! God Wins!',
        'img':'images/jesus_strong.jpg',
        'text':'Jesus stayed strong! He trusted God\'s power instead of giving in to the devil\'s tricks. When the devil finally gave up, angels came and took care of Jesus! Jesus showed us that we can say NO to bad things when we trust God!',
        'verse':'Matthew 4:11 — "Then the devil left him, and behold, angels came and were ministering to him." (ESV)',
        'choices':[
            ('Go to a Wedding Party!','3'),
            ('Start Finding Friends','5')
        ]
    },
}

@app.route('/api/story/<int:scene_id>', methods=['GET'])
def get_story(scene_id):
    """Get a specific story scene"""
    if scene_id not in story_data:
        return jsonify({'error': 'Scene not found'}), 404
    
    scene = story_data[scene_id]
    return jsonify(scene)

@app.route('/api/story', methods=['GET'])
def get_all_stories():
    """Get all stories"""
    return jsonify(story_data)

@app.route('/api/read', methods=['POST'])
def read_narrative():
    """Read narrative text using text-to-speech"""
    data = request.json
    text = data.get('text', '')
    
    if not text:
        return jsonify({'error': 'No text provided'}), 400
    
    try:
        # Generate audio file
        audio_file = 'narrative_audio.mp3'
        engine.save_to_file(text, audio_file)
        engine.runAndWait()
        
        return jsonify({
            'success': True,
            'message': 'Narrative read successfully',
            'audio_file': audio_file
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/read-scene/<int:scene_id>', methods=['GET'])
def read_scene(scene_id):
    """Read a specific scene's narrative and verse"""
    if scene_id not in story_data:
        return jsonify({'error': 'Scene not found'}), 404
    
    scene = story_data[scene_id]
    
    try:
        # Combine title, text, and verse for reading
        full_narrative = f"{scene['title']}. {scene['text']}. {scene['verse']}"
        
        # Generate audio file
        audio_file = f'scene_{scene_id}_audio.mp3'
        engine.save_to_file(full_narrative, audio_file)
        engine.runAndWait()
        
        return jsonify({
            'success': True,
            'scene_id': scene_id,
            'title': scene['title'],
            'narrative': full_narrative,
            'audio_file': audio_file
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/voice-settings', methods=['POST'])
def set_voice_settings():
    """Configure voice settings (speed, volume, voice)"""
    data = request.json
    
    try:
        if 'rate' in data:
            engine.setProperty('rate', data['rate'])
        if 'volume' in data:
            engine.setProperty('volume', data['volume'])
        if 'voice' in data:
            voices = engine.getProperty('voices')
            if 0 <= data['voice'] < len(voices):
                engine.setProperty('voice', voices[data['voice']].id)
        
        return jsonify({
            'success': True,
            'message': 'Voice settings updated',
            'current_rate': engine.getProperty('rate'),
            'current_volume': engine.getProperty('volume')
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/available-voices', methods=['GET'])
def get_available_voices():
    """Get list of available voices"""
    try:
        voices = engine.getProperty('voices')
        voice_list = [{'id': i, 'name': voice.name} for i, voice in enumerate(voices)]
        return jsonify(voice_list)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'OK', 'service': 'FaithQuest API'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
