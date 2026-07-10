import numpy as np
import streamlit as st
from streamlit_image_coordinates import streamlit_image_coordinates
from boxgen import newhue #it generates new puzzles and returns two arrays, first one with a few valid values and rest being zeros, and a second one which is fully solved



if "box" not in st.session_state:
    dificulty=8 #can change with a slider, not added yet

    emptarr, solvearr = newhue(dificulty)
    st.session_state.box = emptarr.copy()
    st.session_state.startstate = emptarr.copy()
    st.session_state.solved = solvearr.copy()

if "q" not in st.session_state:
    st.session_state.q=0

if "last_click" not in st.session_state:
    st.session_state.last_click = None

#st.session_state.box
'''
# WELCOME TO HUEDOKU

'''
def cor_color(x,y):
    value=st.session_state.box[x,y]
    if value==0:
        hex=[255,255,255]
    elif value==1:
        hex=[0,255,0]
    elif value==2:
        hex=[255,105,180]
    elif value==3:
        hex=[0,255,255]
    elif value==4:
        hex=[255,255,0]
    elif value==5:
        hex=[128,0,128]
    elif value==6:
        hex=[255,0,0]
    else:
        hex=[255,255,255]

    return hex

def dark_edges():

    img[99:101,:] = [100, 100,100]
    img[198:203,:] = [64, 64,64]
    img[299:301,:] = [100, 100,100]
    img[398:403,:] = [64, 64,64]
    img[499:501,:] = [100, 100,100]
    img[0:5,:]=[64, 64,64]
    img[:,0:5]=[64, 64,64]
    img[596:600,:]=[64, 64,64]
    img[:,596:600]=[64, 64,64]


    img[:,298:303] = [64, 64,64]
    img[:,99:101] = [100, 100,100]
    img[:,199:201] = [100, 100,100]
    img[:,399:401] = [100, 100,100]
    img[:,499:501] = [100, 100,100]

def hue_placement(x,y):
    l=x
    k=y

    p=img[l*100:(l+1)*100,k*100:(k+1)*100]
    return p[:]

def grey_dot(x,y):
    l=x
    k=y
    a=l*100
    b=(l+1)*100
    c=k*100
    d=(k+1)*100

    e=(a+b)//2
    f=(c+d)//2 #i thought e and f were integers
    g=img[(e-2):(e+3),(f-2):(f+3)] #this line is generating some issues; TypeError: slice indices must be integers or None or have an __index__ method

    return g[:]


def repaint():
    for x,y in np.ndindex(st.session_state.box.shape):
        hex=cor_color(x,y)
        p=hue_placement(x,y)

        p[:]=hex

        if st.session_state.startstate[x,y]!=0:
            g=grey_dot(x,y)
            g[:]=[128,128,128]
            #a lil grey dot in the center of that cell

    dark_edges()

img = np.full((600, 600, 3), [255,255,255], dtype=np.uint8)

#st.image(img)


def color_editor(q):
    value=q
    if value==0:
        hex=[255,255,255]
    elif value==1:
        hex=[0,255,0]
    elif value==2:
        hex=[255,105,180]
    elif value==3:
        hex=[0,255,255]
    elif value==4:
        hex=[255,255,0]
    elif value==5:
        hex=[128,0,128]
    elif value==6:
        hex=[255,0,0]
    else:
        hex=[255,255,255]

    return hex


def playing(x,y):
    
    a=int(x/100)
    b=int(y/100)
    
    if st.session_state.startstate[a,b]!=0:
        pass

    elif st.session_state.box[a,b]==st.session_state.q:
        st.session_state.box[a,b]=0


    else: st.session_state.box[a,b]=st.session_state.q



def wrongplaying(x,y):
    
    a=int(x/100)
    b=int(y/100)
    l=a
    k=b

    p=img[l*100:(l+1)*100,k*100:(k+1)*100]
    hex=color_editor(st.session_state.q)
    p[:]=hex

repaint()
click=streamlit_image_coordinates(source=img)
if click and click != st.session_state.last_click:
    st.session_state.last_click = click

    x=click["x"]
    y=click["y"]

    playing(y, x)
    st.rerun()
    #repaint() #1 step lag


if np.array_equal(st.session_state.box, st.session_state.solved):
    st.balloons()
    st.balloons()
    st.write("## CONGRATULATIONS! You've solved it!")
    st.write("### Try Out Another Puzzle!")

#st.session_state=q but not yet
#st.session_state.q=0

selectcol_text='''
##### Tap a color to select it.
'''
st.badge("Click a button to select a colour!", icon="🎨",color="violet", help=selectcol_text)

col1, col2, col3, col4, col5, col6 = st.columns(6)

with col1:
    if st.button("GREEN"):
        st.session_state.q=1

with col2:
    if st.button("PINK"):
        st.session_state.q=2

with col3:
    if st.button("BLUE"):
        st.session_state.q=3

with col4:
    if st.button("YELLOW"):
        st.session_state.q=4

with col5:
    if st.button("PURPLE"):
        st.session_state.q=5

with col6:
    if st.button("RED"):
        st.session_state.q=6

st.write("",st.session_state.q)
st.divider()

def hint(current, solved):
    # Find cells that are not yet correct
    rows, cols = np.where(current != solved)

    # No hints left
    if len(rows) == 0:
        return current

    # Pick one at random
    i = np.random.randint(len(rows))

    # Fill in the correct value
    current[rows[i], cols[i]] = solved[rows[i], cols[i]]

    return current

hint_text="""
**Use Hint if stuck.** \n
Hint reveals the correct colour of
 a random incorrect or empty cell.
"""
if st.button("Hint", help=hint_text, icon=":material/search:", icon_position="left"):
    hint(st.session_state.box, st.session_state.solved)

def solved_paint():
    for x,y in np.ndindex(st.session_state.solved.shape):
        hex=cor_color(x,y)
        p=hue_placement(x,y)

        p[:]=hex

        if st.session_state.startstate[x,y]!=0:
            g=grey_dot(x,y)
            g[:]=[128,128,128]
            #a lil grey dot in the center of that cell

    dark_edges()

def show_solved():
    pass
if st.button("Show Solution", help="Press twice to show."):
    st.session_state.box = st.session_state.solved.copy()

    

diff = st.slider(
"Select difficulty. (Number of fixed cells displayed at the beginning)",
min_value=2,
max_value=34,
value=9,
step=1
)

if st.button("Another Puzzle"):
    #itll call newhue(difficulty) and will change the startstate and solved arrays at the very top and essentially restart the puzzle
    emptarr, solvearr = newhue(diff)
    st.session_state.box = emptarr.copy()
    st.session_state.startstate = emptarr.copy()
    st.session_state.solved = solvearr.copy()
    st.session_state.last_click = None
    st.rerun()

st.divider()
st.badge("How To Play",color="red", width="stretch")
"""
### The goal:
Fill every row, column, and box with all colors. Each color must appear exactly once.

### How to play:
🎨 Tap a color to select it.
✏️ Tap an empty cell to fill it. Tap again to clear it.
✅ Tap over a different color to change it.
🔓 Use hint to reveal another correct cell. Tap Another Puzzle if you dont like this one.

Happy Playing!
"""

"""
more ideas: grander congratulations on solved maybe (done)
a pretty looking how to play string displayed (done)
hint button (done i think)
check and show solution buttons
maybe redo/undo buttons
sudoku generator with a button labeled 'Another'(done)
better ui of the colour buttons
fixed state of a few selected colours with grey lil dots/circles (done)
"""
