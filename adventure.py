from browser import document, html, timer, window, load
from math import sqrt, pi
import random

# Audio
heal_sound = None

# Game state
game_running = True
game_paused = False
score = 0
total_sick = 10
start_time = 0
time_limit = 60
time_remaining = 60
current_level = 1

# Player
player_x = 600
player_y = 400
player_width = 90
player_height = 70
player_speed = 5

# Keys
key_up = False
key_down = False
key_left = False
key_right = False

# Sick people
sick_people = []

# Canvas
canvas = None
ctx = None

# Images (will be loaded)
img_player = None
img_background = None
img_sickman = None
img_healedman = None
images_loaded = 0

def init_game():
    global canvas, ctx, start_time, heal_sound
    canvas = document['game-canvas']
    ctx = canvas.getContext('2d')
    start_time = window.Date.now()
    
    # Load heal sound
    heal_sound = document.createElement('audio')
    heal_sound.src = 'music/game-bonus-02-294436.mp3'
    heal_sound.volume = 0.6
    
    # Load images
    load_images()

def load_images():
    global img_player, img_background, img_sickman, img_healedman, images_loaded
    
    # Create Image objects
    img_player = document.createElement('img')
    img_background = document.createElement('img')
    img_sickman = document.createElement('img')
    img_healedman = document.createElement('img')
    
    # Counter for loaded images
    loaded_count = [0]
    
    def check_all_loaded():
        loaded_count[0] += 1
        if loaded_count[0] >= 4:
            # All images loaded, start game
            start_game()
    
    # Bind load events
    img_player.addEventListener('load', lambda e: check_all_loaded())
    img_background.addEventListener('load', lambda e: check_all_loaded())
    img_sickman.addEventListener('load', lambda e: check_all_loaded())
    img_healedman.addEventListener('load', lambda e: check_all_loaded())
    
    # Set sources to trigger loading
    img_player.src = 'images/jesusspritewalking.PNG'
    img_background.src = 'images/grassmap.jpg'
    img_sickman.src = 'images/sickman.PNG'
    img_healedman.src = 'images/healedman.PNG'

def start_game():
    spawn_sick_people()
    game_loop()
    update_timer()

def spawn_sick_people():
    global sick_people, total_sick, time_limit, time_remaining
    # Base count: 3-8 for level 1, increases by 1-2 per level
    base_count = int(random.random() * 6) + 3
    level_increase = (current_level - 1) * int(random.random() * 2 + 1)
    total_sick = min(20, base_count + level_increase)  # Cap at 20
    
    # Time decreases per level: starts at 6 sec/person, reduces to 2.5 sec/person at higher levels
    time_per_person = max(2.5, 7 - current_level * 0.5)
    time_limit = int(max(25, min(90, total_sick * time_per_person)))
    time_remaining = time_limit
    
    sick_people = []
    for i in range(total_sick):
        sick_people.append({
            'x': random.random() * (canvas.width - 60) + 30,
            'y': random.random() * (canvas.height - 60) + 30,
            'healed': False,
            'animation': 0
        })

def on_keydown(ev):
    global key_up, key_down, key_left, key_right
    if game_paused:
        return
    
    key = ev.key.lower()
    if key in ['w', 'arrowup']:
        key_up = True
    elif key in ['s', 'arrowdown']:
        key_down = True
    elif key in ['a', 'arrowleft']:
        key_left = True
    elif key in ['d', 'arrowright']:
        key_right = True
    elif key == ' ':
        heal_nearby()
        ev.preventDefault()

def on_keyup(ev):
    global key_up, key_down, key_left, key_right
    key = ev.key.lower()
    if key in ['w', 'arrowup']:
        key_up = False
    elif key in ['s', 'arrowdown']:
        key_down = False
    elif key in ['a', 'arrowleft']:
        key_left = False
    elif key in ['d', 'arrowright']:
        key_right = False

def update_player():
    global player_x, player_y
    if key_up and player_y > 0:
        player_y -= player_speed
    if key_down and player_y < canvas.height - player_height:
        player_y += player_speed
    if key_left and player_x > 0:
        player_x -= player_speed
    if key_right and player_x < canvas.width - player_width:
        player_x += player_speed

def heal_nearby():
    global score, heal_sound
    heal_range = 60
    
    for person in sick_people:
        if not person['healed']:
            dx = player_x + player_width/2 - (person['x'] + 35)
            dy = player_y + player_height/2 - (person['y'] + 35)
            distance = sqrt(dx * dx + dy * dy)
            
            if distance < heal_range:
                person['healed'] = True
                person['animation'] = 30
                score += 1
                update_score()
                
                # Play heal sound
                try:
                    if heal_sound:
                        heal_sound.currentTime = 0
                        heal_sound.play()
                except:
                    pass
                
                if score >= total_sick:
                    timer.set_timeout(lambda: show_game_over(True), 1000)

def update_score():
    document['score'].text = str(score)
    document['remaining'].text = str(total_sick - score)

def update_timer():
    global time_remaining
    
    if not game_running:
        return
        
    if game_paused:
        timer.set_timeout(update_timer, 100)
        return
    
    # Calculate time remaining with speed multiplier based on level
    # Level 1: 2x speed, Level 2: 4x speed, Level 3: 6x, Level 4: 8x etc.
    speed_multiplier = current_level * 2
    elapsed = (window.Date.now() - start_time) / 1000 * speed_multiplier
    time_remaining = max(0, int(time_limit - elapsed))
    
    minutes = int(time_remaining / 60)
    seconds = time_remaining % 60
    document['timer'].text = f"{minutes}:{str(seconds).zfill(2)}"
    
    # Check if time ran out
    if time_remaining <= 0:
        show_game_over(False)
        return
    
    timer.set_timeout(update_timer, 100)

def draw_background():
    # Fill with sky color first
    ctx.fillStyle = '#87CEEB'
    ctx.fillRect(0, 0, canvas.width, canvas.height)
    
    # Draw grass background stretched to fill canvas
    try:
        if img_background and img_background.complete and img_background.naturalWidth > 0:
            ctx.drawImage(img_background, 0, 0, canvas.width, canvas.height)
    except:
        pass

def draw_player():
    # Shadow
    ctx.fillStyle = 'rgba(0,0,0,0.2)'
    ctx.beginPath()
    ctx.ellipse(player_x + player_width/2, player_y + player_height - 5, player_width/3, player_height/6, 0, 0, pi * 2)
    ctx.fill()
    
    # Player sprite
    try:
        if img_player and img_player.complete and img_player.naturalWidth > 0:
            ctx.drawImage(img_player, player_x, player_y, player_width, player_height)
        else:
            # Fallback: draw a simple circle
            ctx.fillStyle = '#FFD700'
            ctx.beginPath()
            ctx.arc(player_x + player_width/2, player_y + player_height/2, player_width/2, 0, pi * 2)
            ctx.fill()
    except:
        # Fallback: draw a simple circle
        ctx.fillStyle = '#FFD700'
        ctx.beginPath()
        ctx.arc(player_x + player_width/2, player_y + player_height/2, player_width/2, 0, pi * 2)
        ctx.fill()
    
    # Show heal radius if near sick person
    heal_range = 60
    near_sick = False
    
    for person in sick_people:
        if not person['healed']:
            dx = player_x + player_width/2 - (person['x'] + 35)
            dy = player_y + player_height/2 - (person['y'] + 35)
            distance = sqrt(dx * dx + dy * dy)
            if distance < heal_range:
                near_sick = True
                break
    
    if near_sick:
        ctx.strokeStyle = 'rgba(255, 215, 0, 0.5)'
        ctx.lineWidth = 3
        ctx.beginPath()
        ctx.arc(player_x + player_width/2, player_y + player_height/2, heal_range, 0, pi * 2)
        ctx.stroke()
        
        ctx.fillStyle = 'rgba(0,0,0,0.7)'
        ctx.font = 'bold 16px Arial'
        ctx.textAlign = 'center'
        ctx.fillText('Press SPACE', player_x + player_width/2, player_y - 15)
        ctx.fillStyle = 'yellow'
        ctx.fillText('Press SPACE', player_x + player_width/2, player_y - 16)

def draw_sick_people():
    for person in sick_people:
        # Shadow
        ctx.fillStyle = 'rgba(0,0,0,0.2)'
        ctx.beginPath()
        ctx.ellipse(person['x'] + 35, person['y'] + 62, 23, 12, 0, 0, pi * 2)
        ctx.fill()
        
        # Healing animation
        if person['animation'] > 0:
            person['animation'] -= 1
            opacity = person['animation'] / 30
            ctx.fillStyle = f"rgba(255, 215, 0, {opacity})"
            ctx.beginPath()
            size = 70 * (1 + (30 - person['animation']) / 20)
            ctx.arc(person['x'] + 35, person['y'] + 35, size, 0, pi * 2)
            ctx.fill()
        
        # Person sprite
        try:
            if person['healed'] and img_healedman and img_healedman.complete:
                ctx.drawImage(img_healedman, person['x'], person['y'], 70, 70)
            elif img_sickman and img_sickman.complete:
                ctx.drawImage(img_sickman, person['x'], person['y'], 70, 70)
            else:
                # Fallback: draw colored circles
                ctx.fillStyle = '#00FF00' if person['healed'] else '#FF0000'
                ctx.beginPath()
                ctx.arc(person['x'] + 35, person['y'] + 35, 35, 0, pi * 2)
                ctx.fill()
        except:
            # Fallback: draw colored circles
            ctx.fillStyle = '#00FF00' if person['healed'] else '#FF0000'
            ctx.beginPath()
            ctx.arc(person['x'] + 35, person['y'] + 35, 35, 0, pi * 2)
            ctx.fill()
        
        # Status indicator
        ctx.font = 'bold 20px Arial'
        ctx.textAlign = 'center'
        if person['healed']:
            ctx.fillStyle = 'green'
            ctx.fillText('I accepted Jesus!', person['x'] + 35, person['y'] - 5)
        else:
            ctx.fillStyle = 'red'
            ctx.fillText('❌', person['x'] + 35, person['y'] - 5)

def game_loop(t=None):
    if not game_running:
        return
    
    if not game_paused:
        update_player()
    
    draw_background()
    draw_sick_people()
    draw_player()
    
    window.requestAnimationFrame(game_loop)

def show_game_over(won=True):
    global game_running
    game_running = False
    
    if won:
        document['final-score'].text = f"🎉 Level {current_level} Complete! You healed all {score} people! 🙏"
        document['final-time'].text = f"Time Left: {int(time_remaining / 60)}:{str(time_remaining % 60).zfill(2)}"
        document.select('#game-over-content h2')[0].text = "🎉 Level Complete!"
        # Show Next Level button
        document['restart-btn'].text = f"Next Level ({current_level + 1})"
    else:
        document['final-score'].text = f"⏰ Time's Up! You healed {score} out of {total_sick} people."
        document['final-time'].text = "Try again to save them all!"
        document.select('#game-over-content h2')[0].text = f"⏰ Level {current_level} Failed!"
        # Show Play Again button
        document['restart-btn'].text = "Play Again"
    
    document['game-over-screen'].style.display = 'flex'

def pause_game():
    global game_paused
    game_paused = True
    document['pause-menu'].style.display = 'flex'

def resume_game():
    global game_paused
    game_paused = False
    document['pause-menu'].style.display = 'none'

def restart_game():
    # This is called when player fails - reset to level 1
    global game_running, game_paused, score, start_time, player_x, player_y, time_remaining, current_level
    
    # Check current button text to determine if advancing level or restarting
    btn_text = document['restart-btn'].text
    
    if 'Next Level' in btn_text:
        # Player won - advance to next level
        current_level += 1
    else:
        # Player failed - reset to level 1
        current_level = 1
    
    game_running = True
    game_paused = False
    score = 0
    start_time = window.Date.now()
    player_x = 400
    player_y = 300
    
    document['game-over-screen'].style.display = 'none'
    document['pause-menu'].style.display = 'none'
    
    spawn_sick_people()
    update_score()
    update_timer()
    
    # Restart the game loop
    game_loop()

def quit_to_menu():
    window.location.href = 'play.html'

# Export functions
window.pauseGame = pause_game
window.resumeGame = resume_game
window.restartGame = restart_game
window.quitToMenu = quit_to_menu

# Bind events
document.bind('keydown', on_keydown)
document.bind('keyup', on_keyup)

# Prevent spacebar scroll
def prevent_space(ev):
    if ev.key == ' ' and ev.target == document.body:
        ev.preventDefault()
window.bind('keydown', prevent_space)

# Start game
init_game()
