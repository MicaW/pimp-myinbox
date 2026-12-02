# Setting up Pimp my inbox

This guide takes you from nothing to a working dashboard. Allow **10 minutes** for setup, then **30 to 90 minutes** for Claude's first build, depending on how big your inbox is. You can leave Claude to it while it works.

You need a computer for setup, because uploading a skill is easiest on the web or desktop app. You can use the dashboard on your phone afterwards.

---

## Part 1. Get Claude ready (about 5 minutes)

Do these once. If you've done one already, skip it.

### 1.1 Check your plan
A paid Claude plan (Pro, Max, Team or Enterprise) is recommended. Skills, code execution, connectors and scheduled tasks all need to be available on your plan, and some may not be on Free.

### 1.2 Turn on code execution
1. Open Claude at [claude.ai](https://claude.ai) or in the desktop app.
2. Open **Settings** and find the **Capabilities** section (the exact place can differ between the web and desktop apps).
3. Turn on **Code execution and file creation**.

If you're on a Team or Enterprise plan and can't see this, ask your Claude admin to turn it on.

### 1.3 Turn on skills
1. In Claude, go to **Customize → Skills**.
2. If there's a switch to turn skills on, turn it on.

### 1.4 Connect Gmail
1. In Claude's settings, open **Connectors**.
2. Find **Gmail** and click **Connect**.
3. Sign in with the Google account you want to sort, and allow access.

**Recommended:** open Gmail's tool permissions in the same place and set **send**, **delete**, **trash** and **draft** to **Ask** (or off). The skill only needs to read your email and add labels, so this is an extra safety net.

---

## Part 2. Install the skill (about 3 minutes)

### 2.1 Download the ZIP
1. Go to [github.com/MicaW/pimp-myinbox](https://github.com/MicaW/pimp-myinbox).
2. Click the **dist** folder, then **pimp-my-inbox.zip**.
3. Click the **download** button (the downward arrow, top right of the file box).

Or use this direct link: [download pimp-my-inbox.zip](https://github.com/MicaW/pimp-myinbox/raw/main/dist/pimp-my-inbox.zip)

**Don't unzip it.** Claude needs the ZIP file itself. On a Mac, Safari sometimes unzips downloads automatically. If you end up with a folder called `pimp-my-inbox` instead of a `.zip` file, right-click the folder and choose **Compress "pimp-my-inbox"** to make the ZIP again.

### 2.2 Upload it to Claude
1. In Claude, go to **Customize → Skills**.
2. Click **+**, then **Create skill**, then **Upload a skill**.
3. Choose **pimp-my-inbox.zip**.
4. Check that **pimp-my-inbox** now appears in your skills list, and that its switch is **on**.

---

## Part 3. Run it (30 to 90 minutes, mostly hands-off)

### 3.1 Start
1. Open a **new chat** in Claude.
2. Type: **Pimp my inbox**

Claude loads the skill and puts a task list on screen with eight steps.

### 3.2 Answer four questions
Claude asks:

1. **Your first name**, for "Hello, Name" and "The Name Times".
2. **Your country**, for date and money formats and your refund rights.
3. **How far back to read** your spending: 3 months is quicker, 12 months is fuller.
4. **Whether it can sort your inbox into labels.** Say yes for the full experience. It only adds labels and never deletes or archives anything.

### 3.3 Let it work
Claude then:

1. Sorts your inbox into about 12 labels.
2. Reads the important emails.
3. Builds the dashboard data.
4. Previews the dashboard.

This is the long part. You can leave it running and come back. If Claude needs you, it will say so in the chat.

### 3.4 Approve the preview
Claude shows you a picture of the **Today** screen. Say **"looks good"**, or tell it what to change ("make it less orange", "show more of my newsletters").

### 3.5 Finish
Claude then:

- **publishes** your dashboard and gives you a link card,
- **sets up the weekly refresh** for Sunday evening, and tells you whether each run needs your approval,
- **gives you a file called `mailFilters.xml`** so new email sorts itself.

---

## Part 4. Two final steps for you (about 2 minutes)

### 4.1 Import the Gmail filters
This keeps new email sorted between weekly refreshes.
1. Download **mailFilters.xml** from the chat.
2. Open Gmail on a computer, click the **gear icon**, then **See all settings**.
3. Open the **Filters and Blocked Addresses** tab.
4. At the bottom, click **Import filters**, choose the file, and click **Open file**.
5. Tick **Apply new filters to existing email** if you want, then click **Create filters**.

### 4.2 Save the dashboard where you'll see it
- **Phone:** open the dashboard link, then add it to your home screen from the browser's share menu.
- **Computer:** bookmark the link.

Your dashboard is private. Don't share the link, because it shows booking references. Send a screenshot instead.

---

## Using it

| You want to… | Do this |
| --- | --- |
| Tick off a task | Tap the number next to it on the Today tab |
| Refresh now instead of waiting for Sunday | In any chat, say **"Refresh my Pimp my inbox dashboard"** |
| Change the look or a section | Ask Claude in a chat, e.g. "rename Bookings to Trips" |
| Change the refresh day or time | Ask Claude, or edit the scheduled task in Claude's settings |
| Pause the weekly refresh | Turn off the scheduled task called **Pimp my inbox: weekly refresh** |

---

## If something goes wrong

| Problem | Fix |
| --- | --- |
| "Upload a skill" won't accept the file | Make sure it's the `.zip`, not an unzipped folder (see 2.1) |
| Claude doesn't use the skill when you say "Pimp my inbox" | Check the skill's switch is on in **Customize → Skills**, then start a new chat |
| Claude says Gmail isn't connected | Redo step 1.4, then start a new chat |
| Claude says it can't make the dashboard or a scheduled task | Check you're on a paid plan and code execution is on (1.1 and 1.2). On Team or Enterprise, ask your admin |
| A section of the dashboard is blank | Tell Claude which one, e.g. "the Classifieds section is empty". It can read the dashboard's own error report |
| The weekly refresh didn't happen | Check the scheduled task is on. If it says it needs approval, switch it to approve automatically in its settings |
| You want to start again | Delete the dashboard and the scheduled task, then say "Pimp my inbox" in a new chat. Your Gmail labels stay |

---

## Removing it

1. Delete the **Pimp my inbox** dashboard from your artifacts.
2. Delete the **Pimp my inbox: weekly refresh** scheduled task.
3. Remove the skill in **Customize → Skills**.
4. Optional: disconnect Gmail in Claude's Connectors settings.

Your Gmail labels and filters stay unless you remove them in Gmail.
