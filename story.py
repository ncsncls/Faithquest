from browser import document, html, timer, window
import random

story_data = {
    0: {
        'title':'Baby Jesus is Born!',
        'video':'mp4/birth.mp4',
        'text':'Baby Jesus was born in a stable in Bethlehem. Wise men from far away brought Him special gifts of gold, frankincense, and myrrh. Everyone was so happy! He is God\'s special Son.',
        'verse':'Luke 2:11 — "For unto you is born this day in the city of David a Savior, who is Christ the Lord." (ESV)',
        'choices':[('The Baptism','2')]
    },
    2: {
        'title':'Baptism: Jesus is Ready!',
        'video':'mp4/baptism.mp4',
        'text':'Jesus went to John the Baptist to be baptized in the river. When Jesus came out of the water, something AMAZING happened! The Holy Spirit came down like a beautiful white dove! God\'s voice from the sky said, "This is My beloved Son! I am very pleased with Him!"',
        'verse':'Matthew 3:16-17 — "And when Jesus was baptized, immediately he went up from the water, and behold, the heavens were opened to him, and he saw the Spirit of God descending like a dove and alighting on him; and behold, a voice from heaven said, \'This is my beloved Son, with whom I am well pleased.\'" (ESV)',
        'choices':[('Jesus Teaches','32')]
    },
    32: {
        'title':'Jesus Teaches on the Mountain',
        'video':'mp4/preach.mp4',
        'text':'Jesus sat on a mountain and taught thousands of people. He said, "Blessed are the kind, the sad, the humble, and those who want to do what\'s right!" He taught everyone about God\'s amazing love and how to live with love and peace.',
        'verse':'Matthew 5:3-10 — "Blessed are the poor in spirit... Blessed are those who hunger and thirst for righteousness..." (ESV)',
        'choices':[('See His First Miracle','3')]
    },
    3: {
        'title':'First Miracle at the Wedding',
        'video':'mp4/wine.mp4',
        'text':'At a wedding, they ran out of drinks! Mary, Jesus\'s mom, asked Him to help. Jesus told the servants to fill six big pots with water. He waved His hand, and *whoosh!* The water became the best juice they had ever tasted! Everyone was amazed.',
        'verse':'John 2:11 — "This, the first of his signs, Jesus did at Cana in Galilee, and manifested his glory." (ESV)',
        'choices':[('Call His Disciples','5')]
    },
    5: {
        'title':'Jesus Calls His First Friends',
        'video':'mp4/disciples.mp4',
        'text':'Jesus saw fishermen working on their boats. He said, "Follow me, and I will make you fishers of men!" Simon, Andrew, James, and John dropped their nets right away and followed Jesus. Now He has helpers to share God\'s love!',
        'verse':'Mark 1:17 — "And Jesus said to them, \'Follow me, and I will make you become fishers of men.\'" (ESV)',
        'choices':[('Feed the Crowd','7')]
    },
    7: {
        'title':'Feeding Five Thousand People',
        'video':'mp4/5k.mp4',
        'text':'Five thousand people listened to Jesus all day and became very hungry. A little boy had 5 small loaves of bread and 2 small fish. Jesus blessed the food, and it kept growing! Everyone ate until they were completely full. They even had 12 baskets of leftovers!',
        'verse':'Matthew 14:20 — "And they all ate and were satisfied. And they took up twelve baskets full of the broken pieces left over." (ESV)',
        'choices':[('Heal the Sick','10')]
    },
    10: {
        'title':'Jesus Heals the Paralyzed Man',
        'video':'mp4/healed.mp4',
        'text':'A man\'s friends carried their paralyzed friend to Jesus on a mat. Jesus saw their faith and said, "Get up and walk!" The man jumped right up! His legs were strong again! Everyone was amazed by this miracle.',
        'verse':'Mark 2:11 — "I say to you, rise, pick up your bed, and go home." (ESV)',
        'choices':[('Calm the Storm','11')]
    },
    11: {
        'title':'Jesus Calms the Storm',
        'video':'mp4/storm.mp4',
        'text':'Jesus and His disciples were in a boat when a BIG storm came! Waves crashed everywhere and the wind was SO loud! Everyone was scared. Jesus woke up and said, "Peace, be still!" The wind stopped and the lake became calm. His friends were amazed!',
        'verse':'Mark 4:39 — "And he awoke and rebuked the wind and said to the sea, \'Peace! Be still!\' And the wind ceased, and there was a great calm." (ESV)',
        'choices':[('Raise the Dead','14')]
    },
    14: {
        'title':'Jesus Brings a Boy Back to Life',
        'video':'mp4/ressurected.mp4',
        'text':'A widow\'s only son had died. She was SO sad. When Jesus saw her, His heart was full of love. Jesus went to the dead boy and said, "Young man, I say to you, RISE!" The boy\'s eyes opened! He sat up! He was ALIVE! His mom cried happy tears.',
        'verse':'Luke 7:15 — "And the dead man sat up and began to speak, and Jesus gave him to his mother." (ESV)',
        'choices':[('Teach About Love','15')]
    },
    15: {
        'title':'Jesus Teaches About Love',
        'video':'mp4/teach.mp4',
        'text':'Jesus teaches the most important lesson: "Love your God with all your heart. And love your friends like you love yourself." This is the BIGGEST rule of all!',
        'verse':'Mark 12:30-31 — "And you shall love the Lord your God with all your heart... And the second is this: \'You shall love your neighbor as yourself.\'" (ESV)',
        'choices':[('Meet the Children','18')]
    },
    18: {
        'title':'Jesus Loves Little Children',
        'video':'mp4/love.mp4',
        'text':'The disciples tried to send kids away from Jesus. But Jesus said, "Let the little children come to me!" He hugged them and blessed them. He LOVES kids so much!',
        'verse':'Matthew 19:14 — "But Jesus said, \'Let the little children come to me and do not hinder them, for to such belongs the kingdom of heaven.\'" (ESV)',
        'choices':[('The Prodigal Son','37')]
    },
    37: {
        'title':'The Lost Son Comes Home',
        'video':'mp4/ressurected.mp4',
        'text':'Jesus told a story: A son left home and spent all his money on bad things. He became hungry and sad. He decided to go back home and say sorry. When his father SAW him, he ran out and hugged him SO TIGHT! He threw a big party! This shows that God always loves us and forgives us!',
        'verse':'Luke 15:20 — "But while he was still a long way off, his father saw him and was filled with compassion for him; he ran to his son, threw his arms around him and kissed him." (ESV)',
        'choices':[('Enter Jerusalem','39')]
    },
    39: {
        'title':'Jesus Enters Jerusalem',
        'video':'mp4/jerusalem.mp4',
        'text':'Jesus rode into Jerusalem on a little donkey! Huge crowds waved palm branches and shouted, "Hosanna! You\'re the King!" Everyone was SO excited and happy to see Jesus!',
        'verse':'Matthew 21:9 — "Hosanna to the Son of David! Blessed is he who comes in the name of the Lord!" (ESV)',
        'choices':[('The Last Supper','25')]
    },
    25: {
        'title':'The Last Supper',
        'video':'mp4/supper.mp4',
        'text':'Jesus sat with His twelve friends for a special meal. He took bread and said, "This is my body, broken for you." Then He took wine and said, "This is my blood, shed for you." He wanted them to remember His love forever!',
        'verse':'1 Corinthians 11:24-25 — "This is my body, which is for you... This cup is the new covenant in my blood." (ESV)',
        'choices':[('Jesus Prays','26')]
    },
    26: {
        'title':'Jesus Prays in the Garden',
        'video':'mp4/garden.mp4',
        'text':'Jesus went to a garden to pray. He was sad because He knew hard times were coming. But He said, "God, I trust you. Your will be done." Jesus loves us SO much that He was willing to do anything for us!',
        'verse':'Matthew 26:39 — "My Father, if it be possible, let this cup pass from me; nevertheless, not as I will, but as you will." (ESV)',
        'choices':[('Jesus is Arrested','27')]
    },
    27: {
        'title':'Jesus is Arrested',
        'video':'mp4/arrested.mp4',
        'text':'Bad people came and took Jesus away. His friends were scared and sad. But Jesus stayed calm and brave. He knew God was still with Him. Even when things are scary, God never leaves us alone!',
        'verse':'Matthew 26:50 — "Then they came up and laid hands on Jesus and seized him." (ESV)',
        'choices':[('The Cross','28')]
    },
    28: {
        'title':'Jesus Dies on the Cross',
        'video':'mp4/cross.mp4',
        'text':'Jesus was put on a cross, which was very painful. People were mean to Him. But Jesus said, "Father, forgive them. They don\'t know what they\'re doing." Even when people hurt Him, Jesus loved them and forgave them! That\'s REAL love!',
        'verse':'Luke 23:34 — "Father, forgive them, for they know not what they do." (ESV)',
        'choices':[('The Tomb','29')]
    },
    29: {
        'title':'Jesus is Buried',
        'video':'mp4/tomb.mp4',
        'text':'Jesus died on the cross to show us how much God loves us. His friends put Him in a tomb and closed it with a big rock. Everyone was very, very sad. But this is NOT the end of the story!',
        'verse':'John 3:16 — "For God so loved the world, that he gave his only Son, that whoever believes in him should not perish but have eternal life." (ESV)',
        'choices':[('The Empty Tomb','22')]
    },
    22: {
        'title':'The Greatest Miracle Ever!',
        'video':'mp4/miracle.mp4',
        'text':'Jesus\'s friends were SO sad. They thought Jesus was gone forever. But on the third day—SURPRISE!—Jesus came back to life! He beat death! That\'s the BIGGEST, BEST miracle of all!',
        'verse':'1 Corinthians 15:57 — "But thanks be to God, who gives us the victory through our Lord Jesus Christ." (ESV)',
        'choices':[('Jesus is Alive!','23')]
    },
    23: {
        'title':'Jesus Goes to Heaven',
        'video':'mp4/heaven.mp4',
        'text':'Jesus told His friends, "I\'m going back to my Father in Heaven. But I will always be with you in your hearts. Tell everyone about God\'s love!" Then Jesus went up to Heaven!',
        'verse':'Matthew 28:20 — "And behold, I am with you always, to the end of the age." (ESV)',
        'choices':[('The Good News Spreads','24')]
    },
    24: {
        'title':'You Can Follow Jesus Too!',
        'video':'mp4/follow.mp4',
        'text':'Jesus\'s friends told EVERYONE about Him! And now we can follow Jesus too! We can love others, help people, and share God\'s love every single day. Jesus is still alive in our hearts!',
        'verse':'John 3:16 — "For God so loved the world, that he gave his only Son, that whoever believes in him should not perish but have eternal life." (ESV)',
        'choices':[('Play Again','0')]
    },
    99: {
        'title':'Oops! Not the Best Choice',
        'img':'images/servant.jpg', 
        'text':'That wasn\'t the best choice. Jesus wants to share God\'s love and help people right away. Let\'s try to make the right choice next time!',
        'verse':'Proverbs 3:5 — "Trust in the Lord with all your heart, and do not lean on your own understanding." (ESV)',
        'choices':[('Try Again (Start Over)','0')]
    }
}

index = 0

def show():
    global index
    data = story_data[index]
    try:
        card = document.select(".card")[0]
    except Exception:
        card = None
    
    # Reset and re-add class for animation
    try:
        if card:
            card.classList.remove("scene")
    except Exception:
        pass
    
    # Update content
    try:
        document["story-title"].text = data["title"]
    except Exception:
        pass
    try:
        # Check if this story has a video
        media_container = document.select(".scene-left")[0]
        
        if "video" in data:
            # Clear existing content and add video
            media_container.clear()
            video = html.VIDEO(id="image", style={"width": "100%", "height": "100%", "object-fit": "contain"})
            video.attrs["src"] = data["video"]
            video.attrs["autoplay"] = "autoplay"
            video.attrs["loop"] = "loop"
            video.attrs["muted"] = "muted"
            video.attrs["playsinline"] = "playsinline"
            video.attrs["controls"] = "controls"
            media_container <= video
            # Force play after adding to DOM
            try:
                video.play()
            except:
                pass
        else:
            # Clear existing content and add image
            media_container.clear()
            img = html.IMG(src=data["img"], id="image", style={"width": "100%", "height": "100%", "object-fit": "cover"})
            media_container <= img
    except Exception as e:
        print(f"Media error: {e}")
        pass
    try:
        document["story"].text = data["text"]
    except Exception:
        pass
    try:
        document["scripture"].text = data["verse"]
    except Exception:
        pass
    
    # Update timeline active state
    try:
        for i,t in enumerate(document.select(".tl_item")):
            t.classList.remove("active")
            if t.text.split(" – ")[0].split(" — ")[0] == data["title"].split(" – ")[0].split(" — ")[0]:
                t.classList.add("active")
    except Exception:
        pass
        
    # Update choices (buttons)
    try:
        choices_box = document["choices"]
        choices_box.clear()
        for label,next_index in data["choices"]:
            btn = html.BUTTON(label)
            btn.bind("click", lambda ev,a=next_index: choose(a))
            choices_box <= btn
    except Exception:
        pass
        
    # Re-add animation class to trigger fade/slide
    try:
        if card:
            card.classList.add("scene")
    except Exception:
        pass

    # If the timeline element exists but has no items yet, populate it lazily
    try:
        if document.get('timeline') and not document.select('.tl_item'):
            for idx, data in story_data.items():
                display_title = data["title"].split(" – ")[0].split(" — ")[0]
                document['timeline'] <= html.DIV(display_title, Class='tl_item')
    except Exception:
        pass
    
    # Auto-trigger read story for videos
    try:
        if "video" in data:
            # Use timer to delay click after elements are rendered
            def trigger_read():
                try:
                    voice_btn = document["voice-toggle"]
                    if voice_btn:
                        voice_btn.click()
                except:
                    pass
            timer.set_timeout(trigger_read, 500)
    except Exception:
        pass

def choose(next_index_str):
    global index
    try:
        # Stop any ongoing narration
        try:
            from browser import window
            window.speechSynthesis.cancel()
            # Reset voice button to unmuted state
            voice_btn = document["voice-toggle"]
            if voice_btn:
                voice_btn.textContent = "🔊"
                voice_btn.classList.remove("muted")
        except Exception:
            pass
        
        # Get the right page element only
        right_page = document.select(".scene-right")[0]
        
        # Add page flip out animation to right page only
        right_page.classList.add("page-flip-out")
        
        # Wait for flip animation to complete, then update content
        def update_content():
            global index
            try:
                index = int(next_index_str)
            except Exception:
                pass
            
            # Remove flip out, add flip in
            right_page.classList.remove("page-flip-out")
            right_page.classList.add("page-flip-in")
            
            # Show new content
            show()
            
            # Remove flip in animation after it completes and auto-start reading
            def cleanup():
                right_page.classList.remove("page-flip-in")
                # Auto-trigger reading after page flip
                try:
                    voice_btn = document["voice-toggle"]
                    if voice_btn and voice_btn.textContent == "🔊":
                        voice_btn.click()
                except Exception:
                    pass
            timer.set_timeout(cleanup, 500)
        
        timer.set_timeout(update_content, 500)
    except Exception:
        # Fallback if animation fails
        try:
            index = int(next_index_str)
        except Exception:
            pass
        show()

# Export helpers
try:
    window.show = show
    window.choose = choose
except Exception:
    pass
