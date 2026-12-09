from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch

INK = colors.HexColor('#151412'); RED = colors.HexColor('#c8161d'); MUTE = colors.HexColor('#5c574d'); PAPER = colors.HexColor('#f3eee2'); LINE = colors.HexColor('#cfc7b5')
OUT = '/home/claude/newspaper-music-player/docs/The-Newspaper-Music-Player-How-To-Guide.pdf'

st = {
 'mast': ParagraphStyle('mast', fontName='Times-Bold', fontSize=38, leading=42, alignment=1, textColor=INK),
 'sub': ParagraphStyle('sub', fontName='Helvetica', fontSize=9, leading=12, alignment=1, textColor=MUTE),
 'h1': ParagraphStyle('h1', fontName='Times-Bold', fontSize=22, leading=26, textColor=INK, spaceBefore=6, spaceAfter=6),
 'h2': ParagraphStyle('h2', fontName='Times-Bold', fontSize=14.5, leading=18, textColor=INK, spaceBefore=10, spaceAfter=3),
 'kick': ParagraphStyle('kick', fontName='Helvetica-Bold', fontSize=8.5, leading=11, textColor=RED, spaceBefore=14, spaceAfter=2),
 'body': ParagraphStyle('body', fontName='Times-Roman', fontSize=11.5, leading=15.5, textColor=INK, spaceAfter=5),
 'lede': ParagraphStyle('lede', fontName='Times-Italic', fontSize=13, leading=18, textColor=INK, spaceAfter=8),
 'bul': ParagraphStyle('bul', fontName='Times-Roman', fontSize=11.5, leading=15.5, textColor=INK, leftIndent=14, bulletIndent=2, spaceAfter=2),
 'tip': ParagraphStyle('tip', fontName='Helvetica', fontSize=9.5, leading=13, textColor=INK),
 'cell': ParagraphStyle('cell', fontName='Times-Roman', fontSize=10.5, leading=13.5, textColor=INK),
 'cellb': ParagraphStyle('cellb', fontName='Times-Bold', fontSize=10.5, leading=13.5, textColor=INK),
}
P = lambda t, s='body': Paragraph(t, st[s])
def B(items): return [Paragraph(i, st['bul'], bulletText='•') for i in items]
def steps(items): return [Paragraph(i, st['bul'], bulletText=f'{n}.') for n, i in enumerate(items, 1)]
def tip(text):
    t = Table([[Paragraph('<b>TIP</b>&nbsp;&nbsp;' + text, st['tip'])]], colWidths=[6.5*inch])
    t.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,-1), PAPER), ('LINEBEFORE', (0,0), (0,-1), 3, RED), ('LEFTPADDING', (0,0), (-1,-1), 10), ('TOPPADDING', (0,0), (-1,-1), 7), ('BOTTOMPADDING', (0,0), (-1,-1), 7)]))
    return [Spacer(1, 4), t, Spacer(1, 6)]
def section(kick, title): return [P(kick.upper(), 'kick'), P(title, 'h1')]

def frame(c, doc):
    c.saveState()
    w, h = letter
    c.setStrokeColor(INK); c.setLineWidth(0.6)
    c.line(inch, h - 0.62*inch, w - inch, h - 0.62*inch)
    c.setFont('Helvetica', 7.5); c.setFillColor(MUTE)
    c.drawString(inch, h - 0.55*inch, 'THE NEWSPAPER MUSIC PLAYER  ·  HOW-TO GUIDE')
    c.drawRightString(w - inch, h - 0.55*inch, 'MADE BY THE EDITOR, ERROLE')
    c.line(inch, 0.7*inch, w - inch, 0.7*inch)
    c.drawCentredString(w/2, 0.5*inch, f'Page {doc.page}')
    c.restoreState()

story = []
story += [Spacer(1, 0.4*inch), P('The Newspaper', 'mast'), Spacer(1, 4),
  Table([['']], colWidths=[6.5*inch], rowHeights=[4], style=[('LINEABOVE', (0,0), (-1,-1), 0.8, INK), ('LINEBELOW', (0,0), (-1,-1), 2.2, INK)]),
  Spacer(1, 4), P('MUSIC PLAYER  ·  HOW-TO GUIDE  ·  VERSION 1.15  ·  NOVEMBER 2026  ·  MADE BY THE EDITOR, ERROLE', 'sub'), Spacer(1, 18),
  P('Your music, delivered like the morning paper. This guide walks through every section of the app: getting it on your phone and computer, connecting Plex, syncing with Google, and getting the most out of radio, podcasts, the Charts and car mode.', 'lede'),
  P('In this guide', 'h2')]
toc = [['1', 'Get the app'], ['2', 'Your first visit and the tour'], ['3', 'Add your music: Plex and local files'], ['4', 'Sync with Google'],
       ['5', 'Collection and Now playing'], ['6', 'On this day'], ['7', 'Radio'], ['8', 'Podcasts'], ['9', 'The Charts'],
       ['10', 'Smart DJ, Fitter and Rewind'], ['11', 'Car mode'], ['12', 'Settings: sections, styles and more'], ['13', 'Troubleshooting']]
t = Table([[P(a, 'cellb'), P(b, 'cell')] for a, b in toc], colWidths=[0.45*inch, 6.05*inch])
t.setStyle(TableStyle([('LINEBELOW', (0,0), (-1,-1), 0.4, LINE), ('TOPPADDING', (0,0), (-1,-1), 3), ('BOTTOMPADDING', (0,0), (-1,-1), 3)]))
story += [t, PageBreak()]

story += section('Section 1', 'Get the app')
story += [P('The app works on Android phones, Mac, Windows and any web browser. Everything is free.'),
  P('On an Android phone (recommended)', 'h2')]
story += steps(['Open <b>Chrome</b> and go to <b>thenewspaperplayer.com</b>.',
  'Tap the <b>three-dot</b> menu, then <b>Add to Home screen</b> (or <b>Install app</b>).',
  'Open The Newspaper from your home screen. It runs full screen like any other app and updates itself every time it opens.'])
story += tip('This web-app install is the best way on phones with Google’s Advanced Protection turned on, which blocks app files from outside the Play Store.')
story += [P('On a Mac or Windows PC', 'h2')]
story += B(['<b>Easiest:</b> open the same address in Chrome or Edge and choose <b>Install</b> from the address bar. Google sign-in and sync work here.',
  '<b>Desktop app:</b> download the Mac (.dmg) or Windows (Setup .exe) file from the Releases page on GitHub. Windows updates itself; on a Mac, a bar appears when a new version is ready.'])
story += section('Section 2', 'Your first visit and the tour')
story += [P('The first time you open the app, a short tour points out each part of the paper. Tap <b>Next</b> to move through it, or <b>Skip</b> to start listening. You can take it again any time from <b>Sources > Tour</b> or the <b>About</b> page.'),
  P('Getting around', 'h2')]
story += B(['The <b>section bar</b> under the masthead takes you between sections. On a phone, swipe along it to see the rest.',
  'The <b>ticker</b> at the bottom always shows what’s playing. Tap it to open Now playing.',
  'On a computer, number keys <b>1–9</b> jump between sections and the <b>space bar</b> plays or pauses.'])
story.append(PageBreak())

story += section('Section 3', 'Add your music')
story += [P('Plex', 'h2')]
story += steps(['Go to <b>Sources</b> and tap <b>Sign in with Plex</b>.',
  'Sign in on the Plex page that opens. You’ll come straight back to the app.',
  'Pick your server if you have more than one. Your library loads into Collection in album order.'])
story += B(['Loving a song in the app also gives it 5 stars in Plex, and plays count in Plex too.',
  'If the same song is in two Plex libraries, or added twice, the app shows it once and keeps the best-quality copy.',
  'Tap <b>Refresh</b> in Sources after adding new music to Plex.'])
story += tip('If Plex won’t load away from home, turn on <b>Remote Access</b> in your Plex server settings. The web app can only reach Plex over a secure connection.')
story += [P('Music on this device', 'h2'), P('In <b>Sources</b>, tap <b>Add music from this device</b> and choose files or a folder. If a song is in both Plex and your local files, it shows once.')]
story += section('Section 4', 'Sync with Google')
story += [P('Sign in with Google once on each device and your loved songs, notes, pins, history, saved stations, followed podcasts, podcast progress and style all follow you. You stay signed in.')]
story += steps(['Go to <b>Sources > Sync</b>.', 'Tap <b>Sign in with Google</b> and choose your account.', 'Do the same on your other devices. Changes appear within moments; <b>Sync now</b> forces it.'])
story += [P('Your data lives in a private record only your account can read. Section choices (which sections show) stay per device on purpose.')]
story.append(PageBreak())

story += section('Section 5', 'Collection and Now playing')
story += B(['<b>Collection</b> lists your music by artist and album, in album order. Search forgives typos and also finds years and your liner notes.',
  '<b>Play all, Shuffle, Smart DJ</b> buttons sit at the top of an artist or album.',
  '<b>Keep playing:</b> when the queue ends, the app plays the rest of that artist, then Smart DJ picks. Turn this off in Sources > Playback.'])
story += [P('Now playing controls', 'h2')]
rows = [['Button', 'What it does'], ['Shuffle / Repeat', 'Mix up the queue, or repeat the list or one song'], ['Love (heart)', 'Saves the song to Loved (and 5 stars in Plex)'],
  ['Share', 'Sends what you’re hearing, with a link, to text or social apps'], ['Car', 'Opens car mode (see section 11)'],
  ['Cast', 'Sends Plex, radio and podcasts to a Chromecast (in Chrome or Edge) or an AirPlay speaker (in Safari on iPhone, iPad and Mac). Tap again to switch speakers or stop. Songs saved only on this device keep playing here.'],
  ['Save for offline', 'Saves the song on this device so it plays with no connection. Tap again to remove it.'],
  ['Liner note, timer, Smart DJ, Copy queue', 'Always shown under the controls: write a liner note, set a session timer, start Smart DJ from this song, or copy the queue'],
  ['-15 / +30 / speed', 'Shown for podcasts: jump back 15 sec, ahead 30 sec, change speed (0.8× to 2×)']]
t = Table([[P(a, 'cellb' if i == 0 else 'cell'), P(b, 'cellb' if i == 0 else 'cell')] for i, (a, b) in enumerate(rows)], colWidths=[1.7*inch, 4.8*inch])
t.setStyle(TableStyle([('LINEBELOW', (0,0), (-1,0), 1, INK), ('LINEBELOW', (0,1), (-1,-1), 0.4, LINE), ('TOPPADDING', (0,0), (-1,-1), 4), ('BOTTOMPADDING', (0,0), (-1,-1), 4)]))
story += [t, Spacer(1, 6)]
story += B(['<b>Lock screen:</b> play, pause, skip and seek work from your phone’s lock screen and headphones.',
  '<b>Picks up where you left off:</b> close the app mid-podcast, station or chart and it’s waiting when you return. Press play to continue from the same spot.'])
story += section('Section 6', 'On this day')
story += [P('Music, radio and podcast history for today’s date: releases, first broadcasts, births and milestones. Tap any story to read the full article right inside the app. The Front page shows the top few stories each day.')]
story += B(['Use the chips to show <b>All</b>, just <b>Music</b>, or just <b>Radio &amp; podcasts</b>.', 'Radio and podcast stories are rarer, so the Radio &amp; podcasts view also shows <b>Also this week</b>: stories from the three days either side.'])
story += section('Section 7', 'Radio')
story += B(['The <b>AM/FM dial</b> shows stations near you; tap one to tune in.', 'Search any station in the world by name, city or genre.', 'Tap the <b>star</b> to save favourites; they sync with Google.'])
story.append(PageBreak())

story += section('Section 8', 'Podcasts')
story += [P('Every public podcast, searched through the Apple Podcasts directory and streamed straight from each show.'),
  P('Finding shows and episodes', 'h2')]
story += B(['Type in the search box: a show, a guest’s name or a topic.', 'Use the chips under the box to search <b>Everything</b>, just <b>Shows</b>, or just <b>Episodes</b> (up to 100 matching episodes from every podcast).'])
story += [P('Discover new shows', 'h2')]
story += B(['<b>Discover</b> shows Apple’s top podcasts right now. Tap a category (news, true crime, comedy, sports, history, business and more) to see its top shows.',
  '<b>Picked for you</b> appears once you follow a few shows: popular shows in the categories you listen to most.'])
story += [P('Bring your podcasts from another app', 'h2'), P('Export your subscriptions as an <b>OPML</b> file in your old app, then tap <b>Import OPML file</b> at the bottom of Podcasts. Every show you followed comes across.')]
story += B(['<b>Podcast Addict:</b> Settings > Backup / Restore > OPML Export', '<b>Pocket Casts:</b> Profile > Settings > Import &amp; Export > Export podcasts', '<b>Overcast:</b> overcast.fm > Account > Export OPML',
  '<b>Apple Podcasts:</b> has no export, so search for your shows and tap Follow.', '<b>Export my shows</b> does the reverse, so you can take your list to any other app.'])
story += [P('Inside a show', 'h2')]
story += B(['<b>Search episodes in this show</b> filters as you type, and also reaches further back for older episodes.',
  '<b>Newest first / Oldest first</b> flips the order. <b>Start from the first</b> plays the show in order from episode one, skipping ones you’ve heard.',
  '<b>Unplayed only</b> hides what you’ve finished.', 'Tap the <b>check mark</b> on an episode to mark it played (tap again to undo).',
  '<b>Skip intro:</b> pick 15 sec to 2 min and every episode of that show starts past the intro.', '<b>Follow</b> a show to collect its new episodes on the Podcasts page.'])
story += [P('Continue listening', 'h2'), P('Episodes you’ve started appear at the top of Podcasts. Each one resumes exactly where you stopped, on any device you’ve synced. When an episode ends, the next one plays and episodes you’ve already finished are skipped.')]
story += section('Section 9', 'The Charts')
story += [P('Free, legal, full-length music posted by the artists themselves on Audius.')]
story += B(['Choose <b>This month, This week, All time</b> or <b>Rising</b>, then a genre: hip-hop, R&amp;B, pop, electronic, house, lo-fi, rock, Latin, jazz and more.',
  '<b>Play the chart</b> plays from No. 1 and keeps going with similar music when the list ends.',
  '<b>Search</b> any artist or song. Typos are fixed for you (“skrilex” finds Skrillex). Tap an artist to play their most popular songs.',
  '<b>Live shows:</b> for bands that allow fans to share concert recordings (like the Grateful Dead), their concerts appear in search.',
  '<b>Curated free stations</b> at the bottom are hand-picked, listener-supported and ad-free.'])
story += tip('Big-label artists usually aren’t on free services. Play them from your own files or Plex.')
story.append(PageBreak())

story += section('Section 10', 'Smart DJ, Fitter and Rewind')
story += B(['<b>Smart DJ</b> builds a nonstop mix from your library that follows what you love and play most.', '<b>Fitter</b> makes a workout mix from your music.', '<b>Rewind</b> is your listening year in review: top songs, artists and hours.'])
story += [P('Offline listening', 'h2')]
story += B(['<b>Save as you listen:</b> once a song has played for 30 seconds, it is saved on this device. Turn this off in Sources › Offline.',
  '<b>Save on purpose:</b> tap <b>Save for offline</b> under the controls on Now playing, or on any album or artist page. <b>Save the queue</b> in Sources › Offline saves everything coming up.',
  '<b>Offline mode</b> (Sources › Offline) shows and plays only saved songs. When the device loses its connection, the app switches to saved songs on its own, and the masthead reads <b>Offline edition</b>.',
  'Plex songs, Charts songs, podcast episodes and your own files can be saved. Live radio can’t. Saved songs are marked <b>saved</b> in your lists and play from the device even when you’re online.',
  '<b>Space:</b> pick 1 to 25 GB. When it fills, the songs you haven’t played in the longest are removed first; songs you saved by hand and loved songs stay. Remove one with ✕ in the list, or <b>Remove all</b>.'])
story += [P('Going back', 'h2')]
story += B(['The phone’s <b>back</b> button steps back one place at a time: it closes car mode or an open box, leaves an album, artist, story or podcast, then returns to the sections you came from.',
  'On the first section, back shows <b>Press back again to close</b>. Press it again within a couple of seconds to close the app.'])
story += [P('Support the paper', 'h2')]
story += B(['The Newspaper is free. Tap <b>Support the paper</b> in the masthead (or see the note on the front page and in About) and tap <b>Tip the editor</b> to leave a tip through Buy Me a Coffee.'])
story += section('Section 11', 'Car mode')
story += [P('Tap the <b>car</b> button on Now playing.')]
story += B(['Three giant buttons: back, play/pause and next.', '<b>Swipe left or right</b> anywhere to skip.', 'Big song title, artist, progress bar and a clock.', 'The screen stays on while car mode is open.', '<b>Love</b> and <b>Radio</b> buttons along the bottom; <b>Done</b> leaves car mode.', 'If you close the app in car mode, it reopens in car mode.'])
story += tip('Mount your phone before you drive and keep your eyes on the road.')
story += section('Section 12', 'Settings (Sources)')
story += B(['<b>Sections:</b> turn sections on or off so the bar shows only what you use. Now playing, Sources and About always stay. This is saved per device.',
  '<b>Theme pack:</b> pick a newspaper style: classic paper, monthly magazine, tabloid or pink business paper.', '<b>Accent colour:</b> the rainbow swatch takes its colour from each album cover.',
  '<b>Music facts:</b> show or hide the “From the archives” facts in the paper.', '<b>Updates:</b> check for a new version or let the app check automatically.', '<b>Backup:</b> copy everything as text, or restore from a paste.'])
story.append(PageBreak())

story += section('Section 13', 'Troubleshooting')
rows = [['Problem', 'Try this'],
  ['The app looks old after an update', 'Close it completely and open it again. The web app updates on each open.'],
  ['Plex won’t connect', 'Check the server is on. Away from home, turn on Remote Access in Plex. Then tap Refresh in Sources, or sign out of Plex and back in.'],
  ['Google sync isn’t updating', 'Tap Sync now in Sources. On a computer, use the web app installed from Chrome or Edge.'],
  ['A song or station won’t play', 'The app skips it and moves on. If several fail in a row it stops and tells you why, usually a lost connection.'],
  ['“You’re offline”', 'Your own music files still play. Radio, podcasts, the Charts and Plex return when you reconnect.'],
  ['A section is missing', 'Sources > Sections: turn it back on.'],
  ['Podcast won’t resume', 'It resumes after 20 seconds of listening. Finished episodes start over; tap the check mark to mark them not played.']]
t = Table([[P(a, 'cellb' if i == 0 else 'cellb'), P(b, 'cellb' if i == 0 else 'cell')] for i, (a, b) in enumerate(rows)], colWidths=[2.1*inch, 4.4*inch])
t.setStyle(TableStyle([('LINEBELOW', (0,0), (-1,0), 1, INK), ('LINEBELOW', (0,1), (-1,-1), 0.4, LINE), ('VALIGN', (0,0), (-1,-1), 'TOP'), ('TOPPADDING', (0,0), (-1,-1), 5), ('BOTTOMPADDING', (0,0), (-1,-1), 5)]))
story += [t, Spacer(1, 14), P('Privacy', 'h2'),
  P('Your music and listening history stay on your devices. Google sign-in only syncs your own data to your own account. No ads, no tracking. The full policy is at thenewspaperplayer.com/privacy.html.'),
  P('With thanks', 'h2'),
  P('Music, stations and stories come from Plex, Audius, the Internet Archive’s Live Music Archive, Radio Browser, SomaFM, Apple’s podcast directory and Wikipedia. Each belongs to its creators.'),
  Spacer(1, 18), P('Made by the editor, ERROLE  ·  errole.com', 'sub')]

doc = SimpleDocTemplate(OUT, pagesize=letter, leftMargin=inch, rightMargin=inch, topMargin=0.85*inch, bottomMargin=0.9*inch,
  title='The Newspaper Music Player: How-To Guide', author='ERROLE', subject='How to use The Newspaper Music Player')
doc.build(story, onFirstPage=frame, onLaterPages=frame)
print('ok', OUT)
