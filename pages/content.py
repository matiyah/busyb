"""Text of the Help guides and the What's New page, in English.
The translations are in tr/; update them when you change anything here.

Everything here describes the version on the App Store (1.1.15), not the
version in development. Build with: python3 pages/build.py
"""

# What to build. "basic" is one short Help page with nothing about particular
# versions. "full" is that address with the guides, plus What's New. Go to
# "full" when 1.1.16 is live, then run both build scripts.
STAGE = "basic"

# The day the text last changed, for search engines.
UPDATED = "2026-12-26"

FREE = ("free", "Free")
PRO = ("pro", "Busy B Pro")

ALL = "iPhone, iPad and Mac"

# Each guide: slug, title, summary (Help home + meta description), lead,
# tag, devices, shots [(img, alt, caption)], body HTML, related slugs.
# {img} in a body is the relative path to the img/help folder.
GUIDES = [
    dict(
        slug="import-from-reminders",
        title="How to import Apple Reminders into Busy B",
        summary="Turn your Apple Reminders lists into tasks and categories.",
        lead="Bring your Apple Reminders in as tasks, with their dates, times and repeats. You pick the lists, and nothing changes in Reminders.",
        tag=FREE, devices=ALL,
        shots=[("import-reminders", "The Import from Reminders screen, with three lists ticked and a category chosen for each", "Each list shows how many reminders it has, and where they will go.")],
        body="""
<h2>Import your lists</h2>
<ol class="steps">
<li>Open <b>Settings</b> and find <b>Data</b>. On Mac, it's the Data tab.</li>
<li>Choose <b>Import from Reminders</b>, then <b>Continue</b>.</li>
<li>Allow access to Reminders when your device asks.</li>
<li>Tick the lists you want.</li>
<li>Under each list, check <b>Add to</b>. You can pick one of your categories, a new category with the list's name, or your Running list.</li>
<li>Choose <b>Add tasks</b>. The button shows how many will be added.</li>
</ol>
<p>Changed your mind? Choose <b>Undo import</b> on the last screen. The tasks move to Recently Deleted, and any categories the import made are removed.</p>

<h2>What comes across</h2>
<div class="table"><table>
<tr><th scope="row">Comes in</th><td>Title, notes, link, due date and time, early alert, repeats, and High priority, which becomes Important.</td></tr>
<tr><th scope="row">Goes in the note</th><td>Locations, and any extra alerts.</td></tr>
<tr><th scope="row">Stays in Reminders</th><td>Flags, Urgent, tags, sections and images. Apple doesn't let other apps read these.</td></tr>
<tr><th scope="row">Skipped</th><td>Reminders you've already completed.</td></tr>
</table></div>

<h2>Good to know</h2>
<ul class="plain">
<li><b>It's a one-time copy, not a sync.</b> Later changes in Reminders don't show up in Busy B, and the other way round.</li>
<li><b>You can import again safely.</b> Reminders you've already brought in are skipped, even if you imported them on another device. If you deleted the task, it can come in again.</li>
<li><b>Subtasks become their own tasks.</b> Apple doesn't share which reminder they belong to.</li>
<li><b>Unusual repeats</b> that Busy B can't copy come in as a one-off task.</li>
<li><b>On the free plan</b>, lists that would take you past your category limit go to your Running list instead.</li>
<li>You can bring in up to 1,000 reminders at a time.</li>
</ul>

<h2>If Busy B can't see your reminders</h2>
<p>Access is probably turned off.</p>
<ul class="plain">
<li><b>iPhone and iPad:</b> open the Settings app, find Busy B, and turn on Reminders.</li>
<li><b>Mac:</b> open System Settings › Privacy &amp; Security › Reminders, and turn on Busy B.</li>
</ul>
<p>Then go back to Busy B and choose <b>Check again</b>.</p>
""",
        related=["import-from-calendar", "sync-and-troubleshooting"],
    ),
    dict(
        slug="import-from-calendar",
        title="How to import your calendar into Busy B",
        summary="Bring your appointments in as tasks, with their dates and times.",
        lead="Turn the events in your Calendar app into tasks, so you don't have to type them again. You choose the calendars and the dates.",
        tag=FREE, devices=ALL,
        shots=[("import-calendar", "The Import from Calendar screen, with calendars, dates and a category to choose", "Pick the calendars, the dates, and where the tasks should go.")],
        body="""
<h2>Import your events</h2>
<ol class="steps">
<li>Open <b>Settings</b> and find <b>Data</b>. On Mac, it's the Data tab.</li>
<li>Choose <b>Import from Calendar</b>, then <b>Continue</b>.</li>
<li>Allow access to your calendar when your device asks.</li>
<li>Tick the calendars you want, and set the <b>From</b> and <b>Until</b> dates.</li>
<li>Leave <b>Include repeating events</b> on if you want them. Each one becomes a single task that repeats the same way.</li>
<li>Under <b>Add to</b>, pick a category, or leave it on No category to use your Running list.</li>
<li>Choose <b>Add tasks</b>. The button shows how many will be added.</li>
</ol>
<p>Changed your mind? Choose <b>Undo import</b> on the last screen, and the tasks move to Recently Deleted.</p>

<h2>Google and Outlook calendars</h2>
<p>Busy B reads the calendars in Apple's Calendar app. If your Google or Outlook calendar shows up there, you can import it. If it doesn't, add that account to your device first.</p>

<h2>Good to know</h2>
<ul class="plain">
<li><b>It's a one-time copy, not a sync.</b> If an appointment moves later, change it in Busy B too.</li>
<li><b>You can import again safely.</b> Events you've already brought in are skipped.</li>
<li><b>All-day events over several days</b> become one task per day, like "Trip (day 2 of 7)". Anything longer than 31 days stays as one task on its first day.</li>
<li><b>One moved date in a repeating event</b> comes in as its own task, and the repeating task skips the original day.</li>
<li>End times and time zones are kept.</li>
<li>You can bring in up to 1,000 events at a time.</li>
</ul>

<h2>If Busy B can't see your calendars</h2>
<p>Access is probably turned off.</p>
<ul class="plain">
<li><b>iPhone and iPad:</b> open the Settings app, find Busy B, and allow full access to Calendars.</li>
<li><b>Mac:</b> open System Settings › Privacy &amp; Security › Calendars, and give Busy B full access.</li>
</ul>
""",
        related=["use-the-calendar", "import-from-reminders"],
    ),
    dict(
        slug="use-the-calendar",
        title="How to use the Calendar in Busy B",
        summary="See your day or week hour by hour, and drag tasks to move them.",
        lead="The Calendar shows your tasks at their times. See one day or the whole week, and drag a task to move it.",
        tag=FREE, devices=ALL,
        shots=[("calendar", "The Calendar on iPhone, showing one day with all-day tasks at the top", "On iPhone, you see one day at a time.")],
        body="""
<h2>See your day or week</h2>
<ul class="plain">
<li><b>iPhone:</b> tap <b>Calendar</b> on the home screen to see one day. Turn your phone sideways to see the week.</li>
<li><b>iPad:</b> choose <b>Calendar</b> in the sidebar to see the week.</li>
<li><b>Mac:</b> choose <b>Calendar</b> in the sidebar, or press <kbd>⌘4</kbd>.</li>
</ul>
<p>Swipe left or right to change the day or week. On Mac, you can use the arrows. <b>Today</b> takes you back.</p>
<figure class="wide"><img src="{img}/week.webp" width="1400" height="644" alt="The Calendar on an iPhone held sideways, showing seven days side by side" loading="lazy"><figcaption>Turn your iPhone sideways for the week.</figcaption></figure>

<h2>Move a task</h2>
<p>On iPhone and iPad, touch and hold a task, then drag it. On Mac, click and drag.</p>
<ul class="plain">
<li><b>Drop it on a time</b> to give the task that time. It lands on the nearest 15 minutes.</li>
<li><b>Drop it on another day</b> to move it. A task with an end time keeps its length.</li>
<li><b>Drop it in the all-day row</b> to take its time away.</li>
<li><b>On iPad</b>, you can also drag in tasks that have no date yet.</li>
</ul>
<figure class="wide mac"><img src="{img}/mac-calendar.webp" width="1600" height="1034" alt="The Calendar on Mac, showing a week of tasks by the hour" loading="lazy"><figcaption>The week on Mac.</figcaption></figure>

<h2>Change how it opens</h2>
<p>In Settings › General, <b>Calendar starts at</b> sets the hour you see first, and <b>Week starts on</b> sets the first day of the week.</p>

<h2>Good to know</h2>
<ul class="plain">
<li>Tasks with a date but no time are in the all-day row at the top.</li>
<li>A task with a start time and no end time shows as a 30-minute block.</li>
<li>Future repeats look lighter and have a ↻. They can't be dragged. To move them, change the task itself.</li>
<li>The Calendar shows your Busy B tasks. To see your appointments here too, <a href="../import-from-calendar/">import them from Calendar</a>.</li>
<li>iPhone screens stay upright everywhere else in Busy B. If the week doesn't appear, check that rotation lock is off.</li>
</ul>
""",
        related=["import-from-calendar", "reminders-and-notifications"],
    ),
    dict(
        slug="urgent-and-important",
        title="How to mark tasks Urgent or Important",
        summary="Mark what can't wait, what matters most, or both.",
        lead="Urgent is for what can't wait. Important is for what matters most. A task can be either one, or both.",
        tag=FREE, devices=ALL,
        shots=[("urgent", "The Urgent / Important list on iPhone, with Urgent and important tasks at the top", "Tasks that are both come first."), ("task", "A task on iPhone, with Urgent and Important buttons under its name", "The buttons are at the top of every task.")],
        body="""
<h2>Mark a task</h2>
<ol class="steps">
<li>Open the task.</li>
<li>Choose <b>Urgent</b>, <b>Important</b>, or both. Choose it again to turn it off.</li>
</ol>
<p>You can also mark a new task while you're adding it. On Mac, select a task and press <kbd>⌘L</kbd> for Important.</p>
<p>In your lists, a red alarm clock means Urgent and a red flag means Important.</p>

<h2>See them all in one place</h2>
<p>Open <b>Urgent / Important</b> from the home screen on iPhone, or the sidebar on iPad and Mac. It has three groups: Urgent &amp; important, Urgent, and Important. Inside each one, tasks are sorted by category.</p>
<figure class="wide mac"><img src="{img}/mac-urgent.webp" width="1600" height="1034" alt="The Urgent / Important list on Mac, with the three groups in two columns" loading="lazy"><figcaption>On Mac, the groups sit side by side.</figcaption></figure>

<h2>Prefer a single flag?</h2>
<p>Go to <b>Settings › General › Task priorities</b> and choose <b>Classic</b>. You get one flag, and the Today / Tomorrow and Flagged tiles come back to the home screen.</p>

<h2>Good to know</h2>
<ul class="plain">
<li>If you used flags before version 1.1.13, your flagged tasks are now Important.</li>
<li>If red is hard to tell apart, turn on <b>Color-blind friendly</b> and pick blue or gray. It's in Settings › General on iPhone and iPad, and Settings › Appearance on Mac.</li>
</ul>
""",
        related=["use-the-calendar", "reminders-and-notifications"],
    ),
    dict(
        slug="add-tasks-by-voice",
        title="How to add tasks by voice or Siri",
        summary="Say a task out loud, in the app or through Siri.",
        lead="Tap the mic in Busy B and say your task, or ask Siri to add it without opening the app.",
        tag=("pro", "Mic: Busy B Pro · Siri: free"), devices=ALL,
        shots=[("running", "The Running list on iPhone, with the mic at the end of the Add a task bar", "The mic is at the end of the Add a task bar.")],
        body="""
<h2>Use the mic</h2>
<ol class="steps">
<li>Tap the mic in the <b>Add a task</b> bar.</li>
<li>Say your task, like "Call the dentist tomorrow".</li>
<li>Pause when you're done, or tap <b>Done</b>. The task is saved straight away.</li>
<li>Look at the message that appears. Tap it to change the task, or tap <b>Undo</b>. On Mac, the task opens at the side instead.</li>
</ol>
<p>The mic is part of Busy B Pro, and needs iOS 26, iPadOS 26 or macOS 26. The first time, your device asks for the microphone.</p>

<h2>Say where it goes</h2>
<p>End with the category, like "Buy oat milk <b>to the Groceries list</b>". If you don't name one, it goes to your Running list. This works in English for now.</p>
<p>If you're already inside a category when you tap the mic, the task stays in that category.</p>

<h2>Dates and details</h2>
<p>On devices with Apple Intelligence, Busy B fills in the day, the repeat and other details from what you said, and tidies the title. Without it, your words become the title and you add the rest.</p>
<p>The mic sets the day but not a time. To add a time, tap the message after the task is saved.</p>
<p>Want to check each task first? On iPhone and iPad, turn on <b>Review voice tasks before adding</b> in Settings › Busy B Intelligence.</p>

<h2>Ask Siri</h2>
<p>Siri is free, and works on iPhone and iPad. Always say "Busy B" so Siri knows which app you mean.</p>
<div class="table"><table>
<tr><th scope="row">iOS 27 or later</th><td>Say it all at once: "Add pick up dry cleaning tomorrow to my Household list in Busy B".</td></tr>
<tr><th scope="row">Earlier versions</th><td>Say "Add a task to Busy B". Siri then asks what to add.</td></tr>
<tr><th scope="row">Finish a task</th><td>"Complete a task in Busy B".</td></tr>
<tr><th scope="row">See your day</th><td>"Show today in Busy B".</td></tr>
</table></div>

<h2>If the mic doesn't work</h2>
<ul class="plain">
<li><b>There's a lock on it.</b> The mic needs Busy B Pro.</li>
<li><b>There's no mic.</b> Your device needs version 26 or later. If you have Pro, also check that Settings › Busy B Intelligence is on.</li>
<li><b>"Microphone is off."</b> Choose <b>Open Settings</b> and allow the microphone for Busy B.</li>
<li><b>"Not in your language yet."</b> Use the mic on your keyboard to dictate instead.</li>
</ul>

<h2>Typing on a Mac?</h2>
<p>Press <kbd>⌃⌥Space</kbd> in any app to open Quick Entry. Type something like "Fix freezer tomorrow #household", then press Return. Busy B needs to be running.</p>
<figure class="wide mac"><img src="{img}/mac-quick-entry.webp" width="1200" height="577" alt="Quick Entry on Mac, with a task and a category being typed" loading="lazy"><figcaption>Type # to choose a category.</figcaption></figure>
""",
        related=["reminders-and-notifications", "urgent-and-important"],
    ),
    dict(
        slug="reminders-and-notifications",
        title="How reminders and notifications work",
        summary="When Busy B reminds you, and what to check if it doesn't.",
        lead="Give a task a date and Busy B reminds you that day. Add a time and it reminds you right then.",
        tag=FREE, devices=ALL,
        shots=[("notifications", "Notification settings on iPhone, with switches for Due reminders, Daily briefing and Sound", "Due reminders is the switch that matters most.")],
        body="""
<h2>When you'll be reminded</h2>
<div class="table"><table>
<tr><th scope="row">Date and time</th><td>At that time.</td></tr>
<tr><th scope="row">Date only</th><td>At 7:30 in the morning on that day.</td></tr>
<tr><th scope="row">Set to today, after 7:30</th><td>At 5 in the afternoon. If it's already past 5, about an hour later.</td></tr>
<tr><th scope="row">No date</th><td>No reminder.</td></tr>
</table></div>

<h2>Get reminded earlier</h2>
<ol class="steps">
<li>Open the task and turn on <b>Date</b>. Turn on <b>Time</b> too if it has one.</li>
<li>Choose <b>Early reminder</b>, then how long before, from 5 minutes to 1 month.</li>
</ol>
<p>You still get the usual reminder as well. The choices in minutes and hours need a time.</p>

<h2>Choose what you hear about</h2>
<p>These are in Settings › Notifications.</p>
<ul class="plain">
<li><b>Due reminders</b> are the ones for your tasks.</li>
<li><b>Daily briefing</b> sums up your day each morning. It's part of Busy B Pro. With it on, you can change <b>Briefing time</b>, which also moves the 7:30 reminders.</li>
<li><b>Sound</b> turns the sound on or off.</li>
</ul>
<p>With Pro, you can also turn on <b>Weekly catch-up</b> in Settings › Busy B Intelligence. It comes on Sundays at 6 in the evening.</p>

<h2>If you're not getting reminders</h2>
<ol class="steps">
<li>Check that the task has a date and isn't done.</li>
<li>In Busy B, check that <b>Due reminders</b> is on.</li>
<li>Check that your device allows them. On iPhone and iPad, open the Settings app › Notifications › Busy B. On Mac, open System Settings › Notifications.</li>
<li>Check that a Focus, like Do Not Disturb, isn't holding them back.</li>
<li>Open Busy B on that device. This sets its reminders again.</li>
</ol>

<h2>Good to know</h2>
<ul class="plain">
<li><b>Each device has its own reminders.</b> Turning them off on your Mac doesn't turn them off on your iPhone.</li>
<li><b>Added a task on another device?</b> Open Busy B on this one so it can set the reminder.</li>
<li><b>Lots of dated tasks?</b> Apple lets an app line up 64 notifications at a time, so Busy B sets the soonest ones first. Opening the app now and then keeps them coming.</li>
</ul>
""",
        related=["use-the-calendar", "sync-and-troubleshooting"],
    ),
    dict(
        slug="sync-and-troubleshooting",
        title="How to fix sync and get tasks back",
        summary="Keep your devices in step, get a task back, or restore Pro.",
        lead="Your tasks sync through iCloud on their own. There's no account to make and nothing to turn on in Busy B.",
        tag=FREE, devices=ALL,
        shots=[("data", "The Data section of Settings on iPhone, with Recently Deleted and Clear completed", "Recently Deleted is in Settings, under Data.")],
        body="""
<h2>If your devices don't match</h2>
<ol class="steps">
<li>Check that both devices use the <b>same Apple Account</b>. You'll find it at the top of the Settings app.</li>
<li>Check that <b>iCloud Drive</b> is on, and that Busy B is allowed to use iCloud. Both are in Settings › your name › iCloud.</li>
<li>Check that you're online, and that your iCloud storage isn't full.</li>
<li>Update Busy B on both devices.</li>
<li>Open Busy B on both devices and give it a few minutes. A new device can take longer the first time.</li>
</ol>
<p>On Mac, Settings › Data in Busy B shows whether iCloud is signed in.</p>
<p>Still not matching? Please don't delete the app yet. Tasks that haven't reached iCloud are only on that device. <a href="mailto:support@busybplanner.com">Email us</a> first.</p>

<h2>Get a deleted task back</h2>
<p>If you just deleted it, tap <b>Undo</b>. After that:</p>
<ul class="plain">
<li><b>iPhone and iPad:</b> open Settings › Data › <b>Recently Deleted</b> and swipe the task right to restore it.</li>
<li><b>Mac:</b> choose <b>Recently Deleted</b> at the bottom of the sidebar, or press <kbd>⇧⌘D</kbd>. Then choose <b>Restore</b>.</li>
</ul>
<p>Tasks stay there until you empty it. If you delete a category, its tasks aren't deleted. They move to your Running list.</p>
<p><b>Clear completed</b> is different. It deletes every finished task for good, and they don't go to Recently Deleted.</p>

<h2>Pro isn't showing</h2>
<p>One purchase covers your iPhone, iPad and Mac. If a device doesn't show it, choose <b>Restore purchases</b>. It's in Settings › Busy B Pro on iPhone and iPad, and Settings › Data on Mac. Use the Apple Account you bought it with.</p>

<h2>Good to know</h2>
<ul class="plain">
<li>You can keep working offline. Your changes sync when you're back online.</li>
<li>Your theme and notification settings are separate on each device.</li>
<li>Busy B for Android is a separate app. It doesn't sync with iPhone, iPad or Mac.</li>
</ul>

<h2>Contact us</h2>
<p>Email <a href="mailto:support@busybplanner.com">support@busybplanner.com</a>. On iPhone and iPad, <b>Contact Support</b> in Settings adds your app version for you. We usually reply within a day or two.</p>
""",
        related=["reminders-and-notifications", "import-from-reminders"],
    ),
]

# The "basic" Help page. Most of it repeats lines from the guides above, so
# they share one translation. Keep it true for every version people may have.
BASIC_DESCRIPTION = "Get started with Busy B, and fix common problems on iPhone, iPad and Mac."
BASIC_LEAD = "The basics, and what to try when something isn't working."
BASIC_BODY = """
<h2>The basics</h2>
<ul class="plain">
<li><b>Add a task.</b> Type it in the <b>Add a task</b> bar. It goes to your Running list until you give it a category.</li>
<li><b>Give it a date.</b> Open the task and turn on <b>Date</b>. Busy B reminds you that day.</li>
<li><b>Sort it later.</b> Make categories like Groceries or Work, and move tasks into them when you have a minute.</li>
</ul>

<h2>If your devices don't match</h2>
<p>Your tasks sync through iCloud on their own. There's no account to make and nothing to turn on in Busy B.</p>
<ol class="steps">
<li>Check that both devices use the <b>same Apple Account</b>. You'll find it at the top of the Settings app.</li>
<li>Check that <b>iCloud Drive</b> is on, and that Busy B is allowed to use iCloud. Both are in Settings › your name › iCloud.</li>
<li>Check that you're online, and that your iCloud storage isn't full.</li>
<li>Update Busy B on both devices.</li>
<li>Open Busy B on both devices and give it a few minutes. A new device can take longer the first time.</li>
</ol>
<p>Still not matching? Please don't delete the app yet. Tasks that haven't reached iCloud are only on that device. <a href="mailto:support@busybplanner.com">Email us</a> first.</p>

<h2>If you're not getting reminders</h2>
<ol class="steps">
<li>Check that the task has a date and isn't done.</li>
<li>In Busy B, check that <b>Due reminders</b> is on.</li>
<li>Check that your device allows them. On iPhone and iPad, open the Settings app › Notifications › Busy B. On Mac, open System Settings › Notifications.</li>
<li>Check that a Focus, like Do Not Disturb, isn't holding them back.</li>
<li>Open Busy B on that device. This sets its reminders again.</li>
</ol>

<h2>Get a deleted task back</h2>
<p>If you just deleted it, tap <b>Undo</b>. After that:</p>
<ul class="plain">
<li><b>iPhone and iPad:</b> open Settings › Data › <b>Recently Deleted</b> and swipe the task right to restore it.</li>
<li><b>Mac:</b> choose <b>Recently Deleted</b> at the bottom of the sidebar, or press <kbd>⇧⌘D</kbd>. Then choose <b>Restore</b>.</li>
</ul>

<h2>Pro isn't showing</h2>
<p>One purchase covers your iPhone, iPad and Mac. If a device doesn't show it, choose <b>Restore purchases</b>. It's in Settings › Busy B Pro on iPhone and iPad, and Settings › Data on Mac. Use the Apple Account you bought it with.</p>

<h2>Contact us</h2>
<p>Email <a href="mailto:support@busybplanner.com">support@busybplanner.com</a>. On iPhone and iPad, <b>Contact Support</b> in Settings adds your app version for you. We usually reply within a day or two.</p>
"""

# Newest first. Dates are the App Store release dates. 1.1.14 (Dec 16) and
# 1.1.15 (Dec 18) are one entry; 1.1.11 was fixes only. 1.1.16 goes in when
# it is live, not before.
RELEASES = [
    dict(
        version="1.1.15", date="December 18, 2026", iso="2026-12-18",
        title="Bring your Reminders in",
        text="Turn your Apple Reminders into tasks, with their dates, times and repeats. Choose which lists to bring, and each one can become a category.",
        guide="import-from-reminders", how="How to import from Reminders",
        shot=("import-reminders", "The Import from Reminders screen on iPhone"),
        more=[
            "<b>You decide where voice tasks go.</b> Say \"to the Groceries list\" and the task is filed there. <a href=\"{help}/add-tasks-by-voice/\">Add tasks by voice</a>",
            "<b>Busy B speaks Turkish.</b> It follows your device language.",
        ],
    ),
    dict(
        version="1.1.13", date="November 25, 2026", iso="2026-11-25",
        title="Your day, hour by hour",
        text="Tap Calendar to see your tasks at their times. Turn your iPhone sideways for the week, and drag a task to move it. On iPad and Mac, Calendar replaces Week view.",
        guide="use-the-calendar", how="How to use the Calendar",
        shot=("calendar", "The Calendar on iPhone, showing one day"),
        more=[
            "<b>Urgent and Important.</b> Mark a task as either one, or both, and see them all in one place. <a href=\"{help}/urgent-and-important/\">How it works</a>",
            "<b>Import from Calendar is now free.</b> Bring your appointments in as tasks. <a href=\"{help}/import-from-calendar/\">How to import</a>",
            "<b>Color-blind friendly.</b> Swap red highlights for blue or gray.",
            "<b>Your week, your way.</b> Start it on Sunday or Monday, and pick the hour the Calendar opens at.",
            "<b>A sidebar that suits you.</b> On iPad and Mac, choose which smart lists show.",
        ],
    ),
    dict(
        version="1.1.12", date="November 18, 2026", iso="2026-11-18",
        title="Import from Calendar",
        text="Bring your appointments in as tasks in one go, with their dates, times and repeats. This started as a Pro feature, and has been free since 1.1.13.",
        guide="import-from-calendar", how="How to import from Calendar",
        shot=("import-calendar", "The Import from Calendar screen on iPhone"),
        more=[
            "<b>More photos.</b> Add up to 10 to a task, or make one task from several photos.",
            "<b>End times.</b> Give a task a start and an end, like 2:00 to 3:00 PM.",
            "<b>Easier to read.</b> Try High contrast text, Light or Dark, and a text size that can follow your device.",
            "<b>Three more themes on iPhone and iPad.</b> Almanac, Graphite and Slate have simple line icons.",
        ],
    ),
    dict(
        version="1.1.10", date="November 4, 2026", iso="2026-11-04",
        title="Photos on tasks",
        text="Attach a picture from your library or camera. It syncs to your iPhone, iPad and Mac.",
        guide=None, how=None, shot=None,
        more=[
            "<b>Share or print any list.</b> Open a list's menu to send it, or print a checklist with tick boxes.",
            "<b>A calmer home screen.</b> The Today card now starts closed. You can change that in Settings.",
        ],
    ),
]
