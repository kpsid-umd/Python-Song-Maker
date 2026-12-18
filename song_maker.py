""" 
A program that creates a Song class and describes a song by its name, primary artist, beats per min, and chords.
It also has functions to add similar artists to the primary artist, change the speed of the song, and change the key of the song by modulating the chord.
Driver: Rayan Shah
Navigator: Siddharth Padithaya
Assignment: song_maker.py - Exercise 4, INST326
Date: 3/06/2026
"""
class Song:

        def __init__(self, name, primary_artists, bpm, chords):
            self.name = name
            self.artists = {"primary_artist": [], "features": []}
            self.artists["primary_artist"].extend(primary_artists) # Used the extend function so we can add multiple primary artists and not just one. 
            self.bpm = bpm
            self.chords = chords

        def associated_artists(self, other_artist):
            """
            This function takes in  similar artist to the primary artist and adds it to the features list.

            Args:
                other_artist(str): the name of the similar artist compared to the primary artist.
            Returns:
                None
            Side Effects:
                Adds a similar artist to the primary artist by using append and adding the other_artist to the features list in the primary_artist dictionary.
            """
            self.artists["features"].append(other_artist)
        
        def change_beat(self, increase = True, change = 5):
            """
            This function takes in the boolean value and increases the bpm if increase is true and decreases if increase is false. The change value is the amount the bpm is changed by and it is defaulted to 5.
            Args:
                increase(bool): a boolean value that determines whether the bpm is increased or decreased. The bpm is increased if increase is true and decreases if increase is false.
                change(int): the amount the bpm is changed by. It is automatically defaulted to 5.
            Returns:
                None
            Side Effects:
                Changes the bpm of the song by increasing or decreasing it by changing the change value. The bpm increases if increase is true and decreases if increase is false.
         
            """
            if increase:
                self.bpm += change
            else:
                self.bpm -= change
        
        def modulate(self, steps= 1):
            """
            This function takes in the number steps and halfs the steps to modulate the chords by the number of half steps. The steps value is defaulted to 1.
            Args:
                steps(int): the number of steps that the cords will be modulated. It is defaulted to 1.
            Returns:
                None
            Side Effects:
                Increases the pitch of the cords by the half_steps value. The chords are modulated by increasing the pitch to the next step.
            """
            notes_list = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
            modulate_chords = []
            half_steps = int(steps * 2)# 1 step is equal to 2 half steps. So we multiply the steps by 2 to get the number of half steps.

            for chord in self.chords: 
                 current_point = notes_list.index(chord) 
                 new_point = (current_point + half_steps) % len(notes_list) # The modulus operator is used to continue the list even if a new point surpasses the length of the list.
                 modulate_chords.append(notes_list[new_point])

            self.chords = modulate_chords
            
        def info(self):
                """
                This function returns a string that lets the user know the songs name, primary artist, chords, and beats per minute. 
                Args:
                    None
                Returns:
                    string: a string that lets the user know the songs name, primary artist, chords, and beats per minute. 
                Side Effects:
                    None
                """
                return(f"Name: {self.name}, Primary Artist: {self.artists['primary_artist'][0]}, Chords: {self.chords}, Beats Per Minute: {self.bpm}")

if __name__ == "__main__":
    song = Song("Blinding Lights", ["The Weeknd"], 200, ["A#", "D", "G", "C"])
    song.associated_artists("partynextdoor")
    song.change_beat(increase = False, change = 1)
    song.modulate(steps = 2)
    print(song.info())