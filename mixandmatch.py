from browser import document, html, timer, window
import random

puzzle_container = None
original_container = None
match_sound = None

def startPuzzlesMode():
    global puzzle_container, original_container, match_sound
    
    # Load match sound
    match_sound = document.createElement('audio')
    match_sound.src = 'music/game-bonus-02-294436.mp3'
    match_sound.volume = 0.6
    
    # if a puzzle container already exists (restart), remove it first
    try:
        if puzzle_container is not None:
            puzzle_container.remove()
            puzzle_container = None
    except Exception:
        pass

    # hide the normal story container and timeline
    try:
        original_container = document.select('.container')[0]
    except Exception:
        original_container = None

    if original_container:
        original_container.style.display = 'none'

    try:
        document['timeline'].style.display = 'none'
    except Exception:
        pass

    # create puzzle container
    puzzle_container = html.DIV(Class='puzzle-container')
    header = html.H2('Memory Match — Find the Pairs!')
    puzzle_container <= header

    grid = html.DIV(Class='puzzle-grid')
    puzzle_container <= grid

    controls = html.DIV(Class='puzzle-controls')
    restart = html.BUTTON('Restart', Class='menu-btn')
    def on_restart(ev):
        startPuzzlesMode()
    restart.bind('click', on_restart)
    controls <= restart

    back = html.BUTTON('Back to Menu', Class='menu-btn')
    def on_back(ev):
        window.location.href = 'play.html'
    back.bind('click', on_back)
    controls <= back

    puzzle_container <= controls

    # choose images (use available images in project)
    imgs = [
        'images/2.jpg',
        'images/1.jpg',
        'images/3.jpg',
        'images/4.1.jpg',
        'images/7.png',
        'images/6.1.JPG'
    ]

    pairs = imgs * 2
    random.shuffle(pairs)

    open_cards = []

    def check_win():
        cards = grid.select('.puzzle-card')
        matched = [c for c in cards if 'matched' in c.class_name]
        if len(matched) == len(cards):
            win = html.DIV('You matched everything! Great job!', Class='puzzle-win')
            puzzle_container <= win
            
            # Show achievement medal on right side
            try:
                achievement = html.DIV(Class='achievement-popup')
                medal = html.DIV('🏅', Class='achievement-medal')
                achievement <= medal
                title = html.DIV('Match Maker', Class='achievement-title')
                achievement <= title
                desc = html.DIV('All pairs matched!', Class='achievement-desc')
                achievement <= desc
                document.body <= achievement
            except Exception:
                pass

    # build cards
    grid.clear()
    for src in pairs:
        card = html.DIV(Class='puzzle-card')
        card.attrs['data-img'] = src
        img = html.IMG(src=src, Class='puzzle-img')
        img.style.display = 'none'
        card <= img

        def make_click(c):
            def on_click(ev):
                nonlocal open_cards
                if 'matched' in c.class_name or 'flipped' in c.class_name:
                    return
                if len(open_cards) >= 2:
                    return
                c.classList.add('flipped')
                c.select('img')[0].style.display = 'block'
                open_cards.append(c)
                if len(open_cards) == 2:
                    c1, c2 = open_cards[0], open_cards[1]
                    if c1.attrs['data-img'] == c2.attrs['data-img']:
                        c1.classList.add('matched')
                        c2.classList.add('matched')
                        open_cards = []
                        
                        # Play match sound
                        try:
                            if match_sound:
                                match_sound.currentTime = 0
                                match_sound.play()
                        except:
                            pass
                        
                        check_win()
                    else:
                        def hide_pair():
                            for cc in (c1, c2):
                                try:
                                    cc.classList.remove('flipped')
                                    cc.select('img')[0].style.display = 'none'
                                except Exception:
                                    pass
                            open_cards.clear()
                        timer.set_timeout(hide_pair, 800)
            return on_click

        card.bind('click', make_click(card))
        grid <= card

    # attach puzzle container to game-screen
    try:
        document['game-screen'] <= puzzle_container
    except Exception:
        document <= puzzle_container

def endPuzzlesMode():
    global puzzle_container, original_container
    try:
        if puzzle_container is not None:
            puzzle_container.remove()
            puzzle_container = None
    except Exception:
        pass
    try:
        if original_container is not None:
            original_container.style.display = 'block'
    except Exception:
        pass
    try:
        document['timeline'].style.display = 'block'
    except Exception:
        pass

try:
    window.startPuzzlesMode = startPuzzlesMode
    window.endPuzzlesMode = endPuzzlesMode
except Exception:
    pass
