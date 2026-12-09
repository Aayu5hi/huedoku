import numpy as np
import streamlit as st
from streamlit_javascript import st_javascript
from streamlit_image_coordinates import streamlit_image_coordinates
from boxgen import newhue #it generates new puzzles and returns two arrays, first one with a few valid values and rest being zeros, and a second one which is fully solved
import base64
#import streamlit.components.v1 as components




st.set_page_config(page_title="Huedoku Infinity | Unlimited Huedoku – Free Online Color Sudoku", page_icon="backgrounds/logo.png", initial_sidebar_state="auto")

GA_ID = "G-13908RVXYW"

st.html(
    f"""
    <script>
    if (!window.__huedokuGAInitialized) {{
        window.__huedokuGAInitialized = true;

        window.dataLayer = window.dataLayer || [];

        window.gtag = function() {{
            window.dataLayer.push(arguments);
        }};

        window.gtag('js', new Date());
        window.gtag('config', '{GA_ID}');

        const script = document.createElement('script');
        script.async = true;
        script.src = 'https://www.googletagmanager.com/gtag/js?id={GA_ID}';
        document.head.appendChild(script);
    }}
    </script>
    """,
    unsafe_allow_javascript=True
)

st.html(
    """
    <script>
    function setMeta(selector, attributes) {
        let element = document.head.querySelector(selector);

        if (!element) {
            element = document.createElement("meta");
            document.head.appendChild(element);
        }

        Object.entries(attributes).forEach(([key, value]) => {
            element.setAttribute(key, value);
        });
    }

    setMeta('meta[name="description"]', {
        name: "description",
        content: "Play Huedoku Infinity, a free online color Sudoku game. Generate unlimited puzzles, challenge your logic, use hints and enjoy a colorful twist on classic Sudoku."
    });

    setMeta('meta[property="og:title"]', {
        property: "og:title",
        content: "Huedoku Infinity | Free Online Color Sudoku"
    });

    setMeta('meta[property="og:description"]', {
        property: "og:description",
        content: "A colorful twist on classic Sudoku. Generate puzzles, test your logic and play for free."
    });

    setMeta('meta[property="og:type"]', {
        property: "og:type",
        content: "website"
    });

    let canonical = document.head.querySelector('link[rel="canonical"]');

    if (!canonical) {
        canonical = document.createElement("link");
        canonical.rel = "canonical";
        document.head.appendChild(canonical);
    }

    canonical.href = "https://huedoku-infinity.onrender.com/";
    </script>
    """,
    unsafe_allow_javascript=True
)

screen_width = st_javascript("window.innerWidth")

if screen_width:
    display_width = min(int(screen_width) - 40, 600)  # -40 for padding, cap at native size
    display_width = max(display_width, 250)            # don't go unusably small
else:
    display_width = 600  # fallback while JS hasn't returned yet (first render)


if "background" not in st.session_state:
    st.session_state.background = "None"

with st.sidebar:
    st.title(":rainbow[Huedoku]")
    st.caption("🟥 🟧 🟨 🟩 🟦 🟪")
    #helpbut = st.button("How To Play")
    with st.expander("What is Huedoku?"):
            st.warning("""
            Huedoku replaces Sudoku's numbers with colors while keeping the same logical challenge.

            """)
    with st.expander("How To Play?"):
        #if st.button("Instructions"):
            st.info("""
            🎨 Select a color. Click any cell to place it.
            ✏️ Click a filled cell again to clear it.
            🎯 Every row, column, and box must contain every color exactly once.
            💡 Use Hint if you're stuck.
            🔓 Press Another Puzzle for a new challenge.

            """)
    backgrounds = {
    "None": None,
    "Cityscape": "backgrounds/cityscape.jpg",
    "Pink Forest": "backgrounds/pinknature.jpg",
    "Blue City": "backgrounds/fadebluesky.jpg",
    "Pink Sky": "backgrounds/pinksky.jpg",
    "Stars": "backgrounds/stars.jpg",
    "Black Hole": "backgrounds/blackhole.jpg",
    "Colours": "backgrounds/colours.jpg"
    }
    
    st.session_state.background = st.selectbox(
        ":material/background_dot_small: Background",
        list(backgrounds.keys()),
        index=list(backgrounds.keys()).index(st.session_state.background),
    )

    
    is_mobile = st.sidebar.toggle("Mobile view", value=False)
    if is_mobile:
        display_width = 320

if display_width<599:
    dswd=True
else: dswd=False

is_dark = st_javascript("""

window.matchMedia('(prefers-color-scheme: dark)').matches

""")


if is_dark is False:
    overlay ="rgba(255,255,255,0.65), rgba(255,255,255,0.65)"    # darken image
else:
    overlay ="rgba(0,0,0,0.6), rgba(0,0,0,0.8)"   # lighten image


@st.cache_data
def load_background_b64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()
    

if st.session_state.background != "None":
    path = backgrounds[st.session_state.background]
    bg_b64 = load_background_b64(path)

    #with open(path, "rb") as f:
        
    #    img(the bgb64) = base64.b64encode(f.read()).decode()




    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image:
                linear-gradient({overlay}),
                url("data:image/jpeg;base64,{bg_b64}");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )
    

if "box" not in st.session_state:
    dificulty=14 #can change with a slider done

    emptarr, solvearr = newhue(dificulty)
    st.session_state.box = emptarr.copy()
    st.session_state.startstate = emptarr.copy()
    st.session_state.solved = solvearr.copy()

if "q" not in st.session_state:
    st.session_state.q=0

if "clicky" not in st.session_state:
    st.session_state.clicky=0

if "congrats_shown" not in st.session_state:
    st.session_state.congrats_shown = False

if "checksno" not in st.session_state:
    st.session_state.checksno=0

if "diff" not in st.session_state:
    st.session_state.diff=14

if "hintno" not in st.session_state:
    st.session_state.hintno=0

if "checkbut" not in st.session_state:
    st.session_state.checkbut=0

if "last_click" not in st.session_state:
    st.session_state.last_click = None

if "resi" not in st.session_state:
    st.session_state.resi=0

if "checktoast" not in st.session_state:
    st.session_state.checktoast=0

if "hinttoast" not in st.session_state:
    st.session_state.hinttoast=0

if "anothertoast" not in st.session_state:
    st.session_state.anothertoast=0

#st.session_state.box

l,c,r=st.columns([1.55,2,1])
with c:
    st.title(":rainbow[HUEDOKU]")
    st.markdown("")

l,c,r=st.columns([0.2,20,0.2])
with c:
    '''
    ***Sudoku but with a :rainbow[colorful] twist! Fill out every row, column, and box with every color exactly once.***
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

        if st.session_state.checkbut==1:
            crows, ccols = np.where(
                (st.session_state.solved != st.session_state.box) &
                (st.session_state.box!=0)
            )
            for cx, cy in zip(crows, ccols):
                p=hue_placement(cx,cy)
                p[:]=[120,120,120]


    dark_edges()



st.divider()
img = np.full((600, 600, 3), [230,230,230], dtype=np.uint8)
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
    if st.session_state.congrats_shown:
        return
    st.session_state.checkbut = 0
    
    a=min(int(x/100),5)
    b=min(int(y/100),5)
    
    if st.session_state.startstate[a,b]!=0:
        pass

    elif st.session_state.box[a,b]==st.session_state.q:
        st.session_state.box[a,b]=0
        st.session_state.clicky+=1


    else: 
        st.session_state.box[a,b]=st.session_state.q
        st.session_state.clicky+=1

#cll4, cll1, cll2, cll3, cll5, cll6 = st.columns([1.5,1.3,1,1,1,1])


def wrongplaying(x,y):
    
    a=int(x/100)
    b=int(y/100)
    l=a
    k=b

    p=img[l*100:(l+1)*100,k*100:(k+1)*100]
    hex=color_editor(st.session_state.q)
    p[:]=hex

def is_valid_solution(grid, original):
    n = grid.shape[0]

    # Every cell must be filled
    if np.any(grid == 0):
        return False

    # Original clues must remain unchanged
    fixed_cells = original != 0
    if not np.array_equal(grid[fixed_cells], original[fixed_cells]):
        return False

    # Every row must contain all colours exactly once
    expected = set(range(1, n + 1))

    for row in grid:
        if set(row) != expected:
            return False

    # Every column must contain all colours exactly once
    for col in grid.T:
        if set(col) != expected:
            return False

    # Check 2×3 subgrids (your 6×6 Sudoku)
    box_rows = 2
    box_cols = 3

    for r in range(0, n, box_rows):
        for c in range(0, n, box_cols):
            subgrid = grid[r:r+box_rows, c:c+box_cols]
            if set(subgrid.flatten()) != expected:
                return False

    return True

@st.fragment
def board():
        
    repaint()

    left, center, right = st.columns([0.14, 2, 0.01])

    with center:
        

        click=streamlit_image_coordinates(source=img,  width=display_width, key="board")
        if click and click != st.session_state.last_click:
            st.session_state.last_click = click
            scale = 600 / display_width
            x=click["x"] * scale
            y=click["y"] * scale

            playing(y, x)
            #st.session_state.clicky+=1
            #st.rerun(scope="fragment")
            try:
                st.rerun(scope="fragment")
            except st.errors.StreamlitAPIException:
                st.rerun()
            #repaint() #1 step lag
    solved_now=is_valid_solution(st.session_state.box, st.session_state.startstate)
    if solved_now and not st.session_state.congrats_shown:
        st.session_state.congrats_shown = True
        st.balloons()
        st.balloons()
        f1,f2,f3 =st.columns([1.2,4,0.5])
        with f2:
            st.write("## 🎈CONGRATULATIONS!🎈")
        st.write("#### Beautifully solved! You've mastered every color. Try Out Another Puzzle!")
        #st.write("### Try Out Another Puzzle!")
        st.toast("You solved it!", icon="🎉")
    elif not solved_now:
        st.session_state.congrats_shown = False





board()

#st.divider()
#st.session_state=q but not yet
#st.session_state.q=0

st.space(size="small")



@st.fragment
def color_and_stats():
        
    selectcol_text='''
    Tap a color to select it.
    '''
    container3 = st.container(border=True)

    container3.badge("Select a color, then click a cell to place it!", icon="🎨",color="violet", help=selectcol_text)


    if dswd:
        col1, col2, col3 = container3.columns([1,1,1])
        col4, col5, col6 = container3.columns([1,1,1])
        
    else:
        col1, col2, col3, col4, col5, col6 = container3.columns([1.1, 0.95, 0.975, 1.15, 1.15, 1])



    with col1:
        if st.button("GREEN", icon="🟢"):
            st.session_state.q=1
            st.session_state.checkbut = 0
            st.rerun(scope="fragment")

    with col2:
        if st.button("PINK", icon="🎀"):
            st.session_state.q=2
            st.session_state.checkbut = 0
            st.rerun(scope="fragment")

    with col3:
        if st.button("BLUE", icon="🔵"):
            st.session_state.q=3
            st.session_state.checkbut = 0
            st.rerun(scope="fragment")

    with col4:
        if st.button("YELLOW", icon="🟡"):
            st.session_state.q=4
            st.session_state.checkbut = 0
            st.rerun(scope="fragment")

    with col5:
        if st.button("PURPLE", icon="🟣"):
            st.session_state.q=5
            st.session_state.checkbut = 0
            st.rerun(scope="fragment")

    with col6:
        if st.button("RED", icon="🔴"):
            st.session_state.q=6
            st.session_state.checkbut = 0
            st.rerun(scope="fragment")

    #st.divider()
    st.space(size="xsmall")

    if dswd:
        cll4, cll1, cll2 = st.columns([1,1,1])
        cll3, cll5, cll6=st.columns([1,1,1])
        pass

    #container4 = st.container(border=True)
    else:
        cll4, cll1, cll2, cll3, cll5, cll6 = st.columns([1.5,1.3,1,1,1,1])

    cll4.metric(" ","STATS:", border=False)

    if st.session_state.q==1:
        metriccolor="Green"
    elif st.session_state.q==2:
        metriccolor="Pink"
    elif st.session_state.q==3:
        metriccolor="Blue"
    elif st.session_state.q==4:
        metriccolor="Yellow"
    elif st.session_state.q==5:
        metriccolor="Purple"
    elif st.session_state.q==6:
        metriccolor="Red"
    else: metriccolor="None"

    cll1.metric("Colour", metriccolor, border=False)

    cll2.metric("Hints Used", st.session_state.hintno, border=False)

    if st.session_state.diff < 12:
        deltad = "Hard"
        delta_colord = "inverse"    
    elif st.session_state.diff < 21:
        deltad = "Medium"
        delta_colord = "off"    
    else:
        deltad = "Easy"
        delta_colord = "normal"

    cll3.metric(
        "Difficulty",
        st.session_state.diff,
        delta=deltad,
        delta_color=delta_colord,
        border=False,
    )
    #cll3.metric("Difficulty", st.session_state.diff, border=False)


    cll5.metric("Checks", st.session_state.checksno, border=False)
    cll6.metric("Moves", st.session_state.clicky, border=False)

    #st.session_state.clicky
color_and_stats()


#st.write("",st.session_state.q)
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
Hint reveals the correct colour of a random incorrect or empty cell.
"""
if dswd:
    left, middle, right = st.columns([1,1,1])
else:
    left, middle, right, _ = st.columns([0.9,1,3,1])

with left:
    if st.button("Hint", help=hint_text, icon=":material/search:", icon_position="left"):
        hint(st.session_state.box, st.session_state.solved)
        #if pzzaz:
        #    st.session_state.hintno=0
        st.session_state.hintno+=1
        st.session_state.hinttoast=1

        #st.toast("Here's one corrected cell", icon=":material/check_circle:")

        st.rerun()

if st.session_state.hinttoast==1:
    st.toast("Here's a corrected cell", icon=":material/check_circle:")
    st.session_state.hinttoast=0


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

with middle:
    chucky=st.button("Check", help="Turn incorrect cells gray. Click any button to resume playing", icon=":material/bookmark_check:")
    if chucky:
        st.session_state.checkbut=1
        st.session_state.checksno+=1
        st.session_state.checktoast=1
        st.rerun()
if st.session_state.checktoast==1:
    st.toast("Almost there!", icon=":material/north_east:")
    st.session_state.checktoast=0

   
with right:
    if st.button("Show Solution", icon=":material/lightbulb:", help="Click to reveal the solution."):
        st.session_state.box = st.session_state.solved.copy()
        st.rerun()

#if not chucky:
#    st.session_state.checkbut=0 

container = st.container(border=True)
container.markdown('''
### :red[Difficulty]
''')
diff = container.slider(
"Select difficulty. More starting cells = easier puzzle. (Number of clues displayed at the beginning)",
min_value=2,
max_value=34,
value=14,
step=1
)

#pzzaz=container.button("Another Puzzle", icon=":material/autorenew:")
if container.button("Another Puzzle", icon=":material/autorenew:"):
    #itll call newhue(difficulty) and will change the startstate and solved arrays at the very top and essentially restart the puzzle
    emptarr, solvearr = newhue(diff)
    st.session_state.box = emptarr.copy()
    st.session_state.startstate = emptarr.copy()
    st.session_state.solved = solvearr.copy()
    #st.session_state.last_click = None
    st.session_state.clicky=0
    st.session_state.checksno=0
    st.session_state.diff=diff
    st.session_state.hintno=0
    st.session_state.congrats_shown = False
    st.session_state.anothertoast=1
    st.rerun()

if st.session_state.anothertoast==1:
    st.toast("Good luck!", icon=":material/thumbs_up_double:")
    st.session_state.anothertoast=0

st.space(size="large")


#st.divider()
st.badge("How To Play",color="yellow", width="content")

container2 = st.container(border=True)

container2.markdown("""
### :yellow[Goal:]
Fill every row, column, and box with all colors. Each color must appear exactly once.

### How to play:
🎨 Select a color. Click any cell to place it.

✏️ Click a filled cell again to clear it.

🎯 Every row, column, and box must contain every color exactly once.

💡 Use Hint if you're stuck.

🔓 Press Another Puzzle for a new challenge.

                    
""")

container2.caption("Play Huedoku, a free online color Sudoku game with unlimited puzzles. Choose your difficulty, solve colorful logic challenges, use hints when you're stuck, and enjoy endless brain-training fun.")
container2.markdown("""
                    
#### :rainbow[Happy Playing!]
""")

def nuhuh():
    ny="""
    more ideas: grander congratulations on solved maybe (done)
    a pretty looking how to play string displayed (done)
    hint button (done i think)
    check and show solution buttons
    maybe redo/undo buttons
    sudoku generator with a button labeled 'Another'(done)
    better ui of the colour buttons
    fixed state of a few selected colours with grey lil dots/circles (done)
    time showed once completed to say how long it took for them to solve it
    phone compatible (done)
    visual delayed glitch fix on widget clicks (done)

    new hue generator logic (backtracking application)
    time imported, add time took, puzzles solved, and today, more buttons like undo/redo, black a cell
    """

lm,cm,rm=st.columns([2,2,1.8])
with rm:
    st.markdown('''
    ##### Inspired by [:red[BuzzFeed]](https://www.buzzfeed.com/page/huedoku)
    ''')