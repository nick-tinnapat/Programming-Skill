class OldMusicPlayer:
    
    def play_song(self, name: str = None):
        print(f"Playing song: {name}")
    
class NewMusicPlayer:
    
    def play(self, name: str = None):
        print(f"Streaming music file: {name}")
        
class AdapterMusicPlayer:
    
    def __init__(self, new_music_player: NewMusicPlayer):
        self.new_music_player = new_music_player
        
    def play_song(self, name: str = None):
        self.new_music_player.play(name)
        
new_player = NewMusicPlayer()
adapter = AdapterMusicPlayer(new_player)
adapter.play_song("song.mp3")
