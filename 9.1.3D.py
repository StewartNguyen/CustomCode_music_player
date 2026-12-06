from pygame import color
from pygame import font
import pygame
import sys
from pygame import mixer
import os
# Constants
WIN_WIDTH = 800
WIN_HEIGHT = 800

TOP_COLOR = (30, 177, 250)
BOTTOM_COLOR = (29, 77, 181)

# Genre dictionary (replaces Ruby module)
GENRE = {
    "POP": 1,
    "CLASSIC": 2,
    "JAZZ": 3,
    "ROCK": 4
}
track_font = None
# Initialization
def init():
    global track_font    

    pygame.init()
    pygame.mixer.init()

    screen = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
    pygame.display.set_caption("Music Player")

    track_font = pygame.font.Font(None, 24)

    return screen

# Put your record definitions here
class Track:
    def __init__(self, name, location):
        self.name = name
        self.location = location

class Album:
    def __init__(self, title, artist, artwork, tracks):
        self.title = title
        self.artist = artist
        self.artwork = artwork
        self.tracks = tracks

def read_track(music_file):
        name = music_file.readline().strip()
        location = music_file.readline().strip()
        return Track(name, location)

def read_tracks(music_file):
    count = int(music_file.readline().strip())
    tracks = []
    i = 0
    while i < count:
        track = read_track(music_file)
        tracks.append(track)
        i += 1
    return tracks
def read_album(music_file):
    title = music_file.readline().strip()
    artist = music_file.readline().strip()
    artwork = music_file.readline().strip()
    tracks = read_tracks(music_file)
    return Album(title, artist, artwork, tracks)
# Load albums and tracks
def load_albums():
    a_file = os.path.join(os.path.dirname(__file__), "Albums.txt")
    try:
        music_file = open(a_file, "r")
        count = int(music_file.readline().strip())
        albums = []
        i = 0
        while i < count: 
            albums.append(read_album(music_file))
            i += 1
        music_file.close()
        print(f"Successfully loaded {len(albums)} albums.\n")
        return albums
    except FileNotFoundError:
        print(f"File '{a_file}' not found. Please try again.\n")
        return []
    # Put in your code here to load albums and tracks
    


# Draw the artwork on the screen for all the albums
def draw_albums(screen, albums):
    # complete this code
    album_size = 200
    start_x = 20
    start_y = 20
    gap = 20

    i = 0
    while i < len(albums):
        album = albums[i]
        col = i % 2
        row = i // 2
        pos_x = start_x + col*(album_size + gap)
        pos_y = start_y + row*(album_size + gap)
        loaded_image = pygame.image.load(album.artwork)
        drawn_image = pygame.transform.scale(loaded_image, (album_size , album_size) )
        screen.blit(drawn_image, (pos_x, pos_y))
        i += 1

# Detects if a 'mouse sensitive' area has been clicked on
# returns True or False

def area_clicked(leftX, topY, rightX, bottomY):
    # complete this code
    mouse_x, mouse_y = pygame.mouse.get_pos()
    if (leftX <= mouse_x <= rightX) and (topY <= mouse_y <=bottomY):
        return True
    else: 
        return False
    


# Takes a String title and an Integer ypos
# You may want to use the following
def display_track(screen, track_font, title, ypos):
    screen.blit(track_font.render(title, True, (0, 0, 0)), (50, ypos))


# Takes a track index and an album and plays the Track
def play_track(track, album):
    # complete the missing code
    song_location = album.tracks[track].location
    song_path = os.path.join(os.path.dirname(__file__), song_location)
    print(song_path)
    pygame.mixer.music.load(song_path)
    pygame.mixer.music.play()


# Draw a coloured background using TOP_COLOR and BOTTOM_COLOR
def draw_background(screen):
    # complete this code
    screen.fill(BOTTOM_COLOR)

def draw_tracks(screen, album, current_playing):
    if album is None:
        return
    title_surface = track_font.render(f"Album: {album.title}", True, (255, 255, 255))
    screen.blit(title_surface, (480, 20) )
    
    t_index = 0
    while t_index < len(album.tracks):
        track = album.tracks[t_index]
        y0_track = 40 + t_index * 25

        if current_playing and current_playing.name == track.name:
            color = (0, 0, 0)
            track_text = f"> {track.name}"
        else:
            color = (255, 255, 255)
            track_text = f"{track.name}"
        text_surface = track_font.render(track_text, True, color)
        screen.blit(text_surface, (480, y0_track))
        t_index += 1
    if current_playing:
        now_playing = track_font.render(f"Now playing: {current_playing.name}", True, (255, 127, 80))
        screen.blit(now_playing, (20, 600))
# Update
def update():
    pass

# Draws the album images and the track list
def draw(screen, albums, selected_album, current_playing):
    # Complete the missing code
    draw_background(screen)
    draw_albums(screen, albums)
    draw_tracks(screen, selected_album, current_playing)
    pygame.display.flip()


# Mouse Click Handling
def handle_mouse_click(albums, selected_album, current_playing):
    # What should happen here?
    album_size = 200
    start_x = 20
    start_y = 20
    gap = 20
    i = 0
    while i < len(albums):
        col = i % 2
        row = i // 2
        leftX = start_x + col*(album_size + gap)
        rightX = leftX + album_size
        topY = start_y + row*(album_size + gap)
        bottomY = topY + album_size
        if area_clicked(leftX, topY, rightX, bottomY):
            selected_album = albums[i]
            return selected_album, current_playing
        i += 1
    if selected_album:
        t = 0
        while t < len(selected_album.tracks):
            track_y = 40 + t * 25
            if area_clicked(460, track_y, 780, track_y + 20 ):
                play_track(t, selected_album)
                current_playing = selected_album.tracks[t]
                return selected_album, current_playing
            t += 1
    return selected_album, current_playing
def main():
    # Initialise
    screen = init()
    clock = pygame.time.Clock()

    albums = load_albums()
    selected_album = albums[0] if len(albums) > 0 else None
    current_playing = None
    # Main Loop
    while True:
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    selected_album, current_playing = handle_mouse_click(albums, selected_album, current_playing)

        # Update Logic
        update()
        # Draw
        draw(screen, albums, selected_album, current_playing)
        # Clock tick
        clock.tick(60)


if __name__ == "__main__":
    main()