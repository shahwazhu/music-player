import os
from tkinter import *
from tkinter import filedialog #for browsing files
import tkinter.messagebox
from pygame import mixer

# = = = = = = creating my window containing a text widget =

window = Tk()

window.geometry('450x450')
window.title('Hanna')
window.iconbitmap(r'assets/hanna.ico')
window.config(background = 'tan')

'''photo_1 = PhotoImage(file = 'caset1.png')
photo_image = Label(window, image = photo_1)
photo_image.pack()'''

text = Label(window, text = "L e t ' s    G r o o v E", font=("Helvetica", 17, "bold"))
text.config(background = 'tan')
text.pack(pady=131)

# = = = = = = creating menu bar = = = = = = = = = = = = = =

menubar = Menu(window)
window.config(menu =  menubar)

# = = creating sub menu  with another options in them = = =

def brows():
    global filename
    filename = filedialog.askopenfilename()
    
submenu = Menu(menubar, tearoff = 0)
menubar.add_cascade(label ='File' , menu = submenu)
submenu.add_command(label ='Open', command = brows)
submenu.add_separator() # to add a line to separate two submenues 
submenu.add_command(label ='Exit', command = window.destroy)

def about():
    tkinter.messagebox.showinfo('About Hanna', "Hanna classic  music player for the one who love classic's by the one who LOVE Hanna so much")

# in place of showinfo we can write  severl other things also . like given below
#  showerror, showwarning, etc..

submenu = Menu(menubar, tearoff = 0)
menubar.add_cascade(label ='Help' , menu = submenu)
submenu.add_command(label ='About', command = about)
submenu.add_command(label ='Contact Us')

# = = = = = = = initalizing mixer from pygame  = = = = = = =

mixer.init()


# = = = = = PLAY_MUSIC FUNCTION  = = = = = = = = = = = = = =

def play_music():

    global paused
    #global stoped

    
    if paused:
        
        mixer.music.unpause()
        statusbar['text'] = "Music Playing :" + ' ' + os.path.basename(filename)
        paused = False

    elif stoped:
        
        #mixer.music.load(filename) #to play muusic we need to load our mussic file.
        mixer.music.play()
        statusbar['text'] = "Music Playing :" + ' ' + os.path.basename(filename)


    else:
         try:
            mixer.music.load(filename) #to play muusic we need to load our mussic file.
            mixer.music.play()
            statusbar['text'] = "Music Playing :" + ' ' + os.path.basename(filename)
         except:
            tkinter.messagebox.showerror("Hanna's Warning", 'File Not Selected')
            print("File not selected. So Choose file  first , to play.")
        


# = = = = = = STOP_MUSIC FUNCTION = = = = = = = = = = = = = = 

stoped = False

def stop_music():
     global stoped
     stoped = True
     mixer.music.stop()
     statusbar['text'] =  "Music Stoped"
     
    
    #if stoped:

       #mixer.music.play()
       #statusbar['text'] =  "Music Playing :" + ' ' + os.path.basename(filename)
      
    #else:
       #mixer.music.stop()
       #statusbar['text'] =  "Music Stoped"
       
       

    

# = = = = = = PAUSE_MUSIC FUNCTION = = = = = = = = = = = = = =
paused = False

def pause_music():
    global paused
    paused = True
    mixer.music.pause()
    statusbar['text'] =  "Paused :" + ' ' + os.path.basename(filename)

def rewind_music():
    mixer.music.load(filename)
    mixer.music.play()
    statusbar['text'] =  "Rewinded :" + ' ' + os.path.basename(filename)
    
# = = = CONTROL_VOLUME FUNCTION = = = =

def control_volume(val):
    volume = int(val)/100
    mixer.music.set_volume(volume)
    
    

# = = = = creating photo widget button with functionality = = =     

middleframe = Frame(window)
middleframe.config(background = 'tan')
middleframe.pack()


photo_one = PhotoImage(file = 'assets/rewind.png')
photo_button = Button(middleframe, image = photo_one , command = rewind_music)
photo_button.pack(side = LEFT, padx=17)


photo_two = PhotoImage(file = 'assets/play.png')
photo_button = Button(middleframe, image = photo_two , command = play_music)
photo_button.pack(side = LEFT, padx=17)  #side = LEFT, padx=7

photo_three = PhotoImage(file = 'assets/stop.png')
photo_button = Button(middleframe, image = photo_three , command = stop_music)
photo_button.pack(side = LEFT, padx=17)  #row = 0, column = 0,padx=9

photo_four = PhotoImage(file = 'assets/pause.png')
photo_button = Button(middleframe, image = photo_four , command = pause_music)
photo_button.pack(side = LEFT, padx=17)

photo_five = PhotoImage(file = 'assets/forward.png')
photo_button = Button(middleframe, image = photo_five)
photo_button.pack(side = LEFT, padx=17)

muted = False
def mute_music():
    global muted
    if muted:
        mixer.music.set_volume(7)
        speaker_button.config(image = speaker)
        scale_volume.set(7)
        statusbar['text'] =  "Music Playing :" + ' ' + os.path.basename(filename)
        muted = False
    else:
        mixer.music.set_volume(0)
        speaker_button.config(image = mute)
        scale_volume.set(0)
        statusbar['text'] =  "Muted :" + ' ' + os.path.basename(filename)
        muted = True

    
bottomframe = Frame(window)
bottomframe.config(bg='tan')
bottomframe.pack()



speaker = PhotoImage(file = 'assets/speaker.png')
speaker_button = Button(bottomframe, image = speaker, command = mute_music)
speaker_button.grid(row = 0, column = 0 , pady = 57, padx = 19)

mute = PhotoImage(file = 'assets/mute.png')



# = = = = = = = volume scaling  = = = = = = = = = = = = = = = = =

scale_volume = Scale(bottomframe, from_= 0, to = 100,  orient = 'horizontal', command = control_volume)
scale_volume.set(20) #will set  the display scale and volume to 7
#mixer.music.set_volume(0.07) #will actually set  the volume to 7
scale_volume.config(background = 'snow2' , relief = RAISED, borderwidth = 0)
scale_volume.grid(row= 0, column = 1)

statusbar = Label(window, text = "Welcome to Hanna's world", anchor = W)
statusbar.config(background = 'white')
statusbar.pack(side = BOTTOM, fill = X)


window.mainloop()
































