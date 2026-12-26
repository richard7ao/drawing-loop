# The drawing loop

Thirteen drawings of you in one pose, each in a different place and mood, cut fast to a song. You stay still and everything
round you changes.

The idea is [@lilliakaeruyo's](https://www.instagram.com/reel/Dfpekmjuo-8/). She drew hers herself in 2023, in the style of an artist called
shimatsuku. My agents measured every cut in her reel and wrote `loop.py` to do it with any drawings.

## What you need

- One clear photo of your face, in daylight, looking at the camera.
- A tool that makes a picture from words and a photo, like ChatGPT or Gemini. Expect to make twenty or more. A free account may stop you
  before that, so it can take a few days.
- Python 3.9 or newer, and ffmpeg. Claude Code can help you install them and run the rest. It takes a paid Claude account, and you
  [install it and sign in](https://code.claude.com/docs/en/quickstart) first. Without it, section 3 has the commands.
- This folder, on your computer. At the top of [this page](https://github.com/richard7ao/drawing-loop) press Code, then Download
  ZIP. Unzip it and open `drawing-loop-main`.

## 1. The first drawing

Start with number 12 from the list below. The video ends on it and holds it for more than two seconds. It also sets the pose, the line and
your face for the other twelve, so make it until you'd show it to a friend. Attach your photo and paste this. Number 12 is already in it. For
a place of your own, change the lines after "This one".

```
Attached is a photo of me. Draw me.

It's a flat digital drawing: thin,
slightly uneven black ink outlines,
flat colours with one simple shadow
tone, no gradients, no 3D, no
photograph. Everything has an outline,
the background too.

The pose: I stand side-on with my back
half turned to you and look back at you
over my shoulder. You see me from the
waist up. My head is just right of the
middle and about a third of the
picture's height, and my shoulder is
below it. The background fills the rest.

Me: my own hair, eyebrows, eyes, nose,
jaw and ears, and any glasses, beard,
freckles or moles, so that my friends
would know me at once. Drawn simply:
small eyes, the mouth a thin black
line. Don't make me prettier, thinner
or younger.

This one: A green field with bushes, a
bright blue sky with small clouds. A
red tank top with a pale flower
pattern. Wind blows my hair to the
left. A soft, closed smile.

Square. No words, no signature, no
frame. As high a resolution as you can.
```

Save it as `12.png` in the folder `pictures`.

## 2. The other twelve

Numbers 1 to 11, and 13. Start a new chat for each. Attach two pictures: your first drawing, then your photo. Always the first drawing,
never the last one you made, or your face drifts a little further every time.

```
Two pictures are attached. The FIRST is
a finished drawing of me. The SECOND is
a photo of me.

Draw the first one again: the same
person, the same pose, the same size
and place in the picture, the same thin
black line and flat colours, as if one
artist drew both in one afternoon. My
head stays exactly where it is. My face
and hair stay the same.

Change only the place, the clothes, the
light and my expression. This one:
[copy its words from the list]

Square. No words, no signature, no
frame. As high a resolution as you can.
```

If one thing is wrong, don't start again. Attach that drawing and say: "Draw this again and change only one thing: [what]. Everything
else stays, line for line." Check the small things
too: in a test, my mole was gone in the second drawing.

## The thirteen

Mine are her thirteen places. Yours are better from your own life: somewhere you've been, what you wore, the face you made.
Make neighbours look nothing alike, because the cut only shows if the colours jump.

1. A ploughed field under snow, a flat blue sky, low roofs far off. A cream coat with a red hood down. Worried, mouth a little open.
2. A theme park with black iron stairs and a sign in dripping red letters. A red and grey hoodie. A furious glare.
3. A bedroom where everything is pink. Pink pyjamas. A sly half smile.
4. A dark doorway, confetti, a purple and yellow balloon. A white T-shirt. Shocked, mouth open.
5. A canal at night with lit buildings, their reflections in the water, a crescent moon. A pale blue kimono. A calm half smile.
6. A sushi bar with a moving belt, soy bottles and a stack of plates. A yellow shirt. Tongue out at the corner of my mouth.
7. A Japanese inn with a dark green window. A white cotton robe with thin teal stripes. Laughing, eyes shut.
8. Nearly black: a city's lights far below, a thin pale edge of light on my hair. A black top. A big grin, seen dimly.
9. A brown room with clothes hanging on a rail. A brown T-shirt. Startled, eyes wide.
10. A grey room with folded towels and cardboard boxes. A black shirt with a small pale pattern. A blank stare, half my face in shadow.
11. A kitchen, a fridge with magnets. A mustard tank top. Laughing, a big drinks can in my hand.
12. A green field with bushes, a bright blue sky with small clouds. A red tank top with a pale flower pattern. Wind blows my hair to the left.
    A soft, closed smile.
13. One huge white cloud on a bright blue sky. A grey shirt with a green sailor collar. My eyes look away, up at the
    cloud. Mouth a little open.

## 3. Put them together

Save the drawings in `pictures` as `01.png`, `02.png` and so on, each under its number in the list. In a terminal, type `cd` and a space,
drag this folder onto the window and press Enter. Then type `claude`. The first time, it asks if you trust this folder. Pick yes with the
arrow keys before you press Enter: if `No, exit` is the one marked, Enter closes it. Then paste this, with your own name and handle.

```
Make the video from the drawings in
pictures/, using loop.py. Read
README.md first.

My name: Sam
My handle: @sam

1. Check that Python, Pillow and ffmpeg
are there. If something is missing,
tell me the command and ask before you
install it.

2. Put my name and handle in loop.json.
Run "sheet" and open sheet.jpg. My head
should be about the same size in every
drawing. It may wander, by up to one red
square up or down and two sideways: the
reel does that too. Leave those alone.
Tell me which drawings are further off
or don't look like me.

3. Show me the sheet and stop. Render
when I say yes.
```

It may ask several times before it runs something. It makes `drawing-loop.mp4`: upright, 1080 by 1920, 46.6 seconds, with no sound.

**If your head is too big in one drawing,** have it made again. Attach your first drawing, then that one, and say: "Draw the second one again
and change only one thing: I'm smaller, so my head is the same size and in the same place as in the first." The code can move a drawing or
make it bigger, never smaller.

**Without Claude Code.** You need two programs first:

- **Python,** from [python.org](https://www.python.org/downloads/). Open the file and click through.
- **ffmpeg.** On a Mac, paste the command on the front page of [brew.sh](https://brew.sh) into a terminal. It asks for your Mac's
  password, and nothing shows while you type it. Then press Enter when it says to. When it's done, it prints a few more lines under "Next
  steps": run those too. Then type `brew install ffmpeg`. On Windows, type `winget install ffmpeg`.

Put your name and handle in `loop.json`. Open a new terminal window, type `cd` and a space, drag this folder onto the window and press Enter.
Run these one at a time:

```
python3 -m venv .venv
.venv/bin/python -m pip install pillow
.venv/bin/python loop.py sheet
.venv/bin/python loop.py render
```

On Windows, use `py` in place of `python3`, and `.venv\Scripts\python` in place of `.venv/bin/python`. If the second line says there's a newer
pip, ignore it. `sheet` makes `sheet.jpg`, to check the heads. `render` makes the video.

## What goes in loop.json

| | |
|---|---|
| `name`, `handle` | Written by hand under the drawing, left and right. Leave one empty and it's gone. |
| `line` | One line over the drawing, or empty for none. Mine says "Comment DRAW for the guide". |
| `line_from` | The second it appears. 4.5 is when the first long hold starts. |
| `bpm` | Your song's beats a minute. See below. |
| `song`, `song_start` | A song file in this folder, and the second to start it at. You get a second video with the song on, to check by ear. |
| `nudge` | Moves one drawing a little or makes it bigger, if you want to. `{"07": [12, -8, 1.05]}` puts number 7 twelve pixels right, eight up, and 5% larger. The square is 984 pixels wide. |

## The song

`timing.txt` holds how long each picture stays: 168 of them. Hers is cut to an edit of "Lost Kitten" by Metric, which runs at 133 beats a
minute. The first four seconds are the fastest. Then the pictures hold for a second or two, and it starts again.

- **The same song:** leave `bpm` at 133, upload the silent video, and add the song in the app.
- **Another song:** put its beats a minute in `bpm`. Every hold gets longer or shorter to match, and the video with it. Start the song on
  a strong beat.
- **Fewer drawings:** it works with any number from two up. They go round in order until the time is full. `sheet` tells you which one is
  last.

## With no code

Any editor that cuts on frames will do. Set it to 30 frames a second, lay the drawings on a white page and read the numbers in
`timing.txt` from left to right: each one is how many frames that picture stays. Nothing moves and nothing fades. Every change is a plain cut.

## When you post it

Say in the caption who had the idea and whose style it is. Mine does.

## Who made it

ChatGPT drew mine. It had one photo of me, and each of her drawings to put me in. Nine of the thirteen needed a second try. The words above do it
without anyone else's drawings. My agents tried all three messages in Gemini on my photo, once each. My head stayed in the same place, a head
we had made too big came back the right size, and a mole went missing. Claude measured the cuts and wrote the code, and two more agents checked the reel. The code is MIT-licensed. The two handwriting fonts are Gaegu and Herr Von Muellerhoff, under the Open Font License in `fonts/`.
