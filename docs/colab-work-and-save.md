<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->

# Working in Colab and keeping the work

Design for scratch item (148), 2026-11-22. Internal (`docs/` is never
published). Nothing here is wired into the course yet: the code below is a
prototype to try by hand, and every change to lesson wording waits for the
user.

**Short answer.** Colab now has a link form that asks for a copy as the
notebook opens (`#copy=true`, announced by Google in September 2025). Put it
on the course page's links and on the `>>` link to the next module, so making
your own copy is the first thing that happens rather than a step a
10-year-old has to remember. Back it up with a check in the setup cell that
warns loudly when the notebook is still borrowed, *if* the manual test below
shows that Colab tells the kernel where the notebook lives. A download helper
and a share-with-the-teacher routine are optional extras. Don't use
`drive.mount`, GitHub saving, or JupyterLite as the main route.

## 1. The problem

Kids open notebooks from links of the form

```
https://colab.research.google.com/github/frcusaca/admath/blob/jia/notebooks/00_vectors_and_inner_product.ipynb
```

These come from `index.qmd` (the "Run in Colab" column) and from the `<<` /
`>>` strip that `tools/sync_setup.py` writes into every student notebook
(`colab_link()`). Colab opens such a notebook as an editable view of the
GitHub file. The view is not saved anywhere, so when the tab closes the
kid's work is gone unless they chose **File > Save a copy in Drive** first.
Module 0's opening ("**Keep your work.** A notebook opened in Google Colab
from the course page is only borrowed ...") and `index.qmd` say so, but
10-year-olds skip instructions. We want the easiest *reliable* way for a kid
to keep their work, ideally so that both the kid and a teacher can come back
to it.

## 2. Findings (with sources)

"Verified" means a primary source (Google's own page or code) says so.
"Reported" means tutorials or forums say so. "Untested" means nobody here
has tried it in Colab: I can't sign in to Colab, so the manual test in
section 6 covers these.

### 2.1 What Colab offers

| Topic | Finding | Status |
| --- | --- | --- |
| GitHub notebooks | "Any time you open a GitHub hosted notebook in Colab, it opens a new editable view of the notebook. You can run and modify the notebook without worrying about overwriting the source", and you save it with "File→Save a copy in Drive or File→Save a copy to GitHub" ([colab-github-demo.ipynb](https://colab.research.google.com/github/googlecolab/colabtools/blob/main/notebooks/colab-github-demo.ipynb)). | Verified |
| **Copy link `#copy=true`** | "you can add `#copy=true` to the end of any notebook URL which will cause Colab to bring up a copy dialog upon opening the notebook". Google's example is a GitHub URL: `https://colab.research.google.com/github/googlecolab/colabtools/blob/main/notebooks/Getting_started_with_google_colab_ai.ipynb#copy=true`. Google Developers Blog, "Google Colab Adds More Back to School Improvements!", 2025-09-24 ([post](https://developers.googleblog.com/google-colab-adds-more-back-to-school-improvements/)). The same post adds `#slideshowMode=true` and pinned runtime versions. | Verified that it exists; the dialog's wording, buttons and what happens to the borrowed tab are untested |
| File > Save on a GitHub notebook | Brings up a pop-up whose button is "SAVE A COPY IN DRIVE"; the copy opens in a **new tab**, in the Drive folder *Colab Notebooks*, and you carry on in that tab ([fast.ai 2020 Colab guide](https://course20.fast.ai/start_colab)). The copy's name starts with "Copy of" ([Dummies](https://www.dummies.com/article/working-with-google-colaboratory-notebooks-262687)). | Reported (2020); untested now |
| "Copy to Drive" button | Colab's own welcome page shows "Copy to Drive" in its toolbar next to "+ Code" and "+ Text" ([colab.research.google.com](https://colab.research.google.com)), so notebooks you don't own seem to get that button. | Reported; untested for GitHub notebooks |
| Warning on leaving | No source found that says whether Colab or the browser warns ("Leave site? Changes you made may not be saved") when a changed GitHub notebook is closed. | Unknown: untested |
| Drive notebooks and saving | "Colab notebooks are stored in Google Drive, or can be loaded from GitHub" and are shared like Docs ([Colab FAQ](https://research.google.com/colaboratory/faq.html)). File > Revision history lists earlier versions; "Save and pin revision" keeps one ([Dummies](https://www.dummies.com/programming/python/working-with-google-colaboratory-notebooks/)). Saving on its own (autosave) is widely assumed, but no Google page I found says so. | FAQ verified; autosave untested |
| The VM forgets | "Virtual machines are deleted when idle for a while, and have a maximum lifetime" ([FAQ](https://research.google.com/colaboratory/faq.html)). The *notebook* in Drive stays; variables and installed packages don't, so the kid runs the setup cells again. | Verified |
| `google.colab.files.download(name)` | Sends a file from the VM to the browser as a download (open source: `google/colab/files.py` in [colabtools](https://github.com/googlecolab/colabtools), checked at commit `61495ae`, 2026-11-19). It needs a file on the VM, so to download *the notebook* we first need its contents (next row). Safari blocks third-party cookies by default, which breaks downloads in embedded tools ([Chapman University note](https://blogs.chapman.edu/academics/?p=3721)); whether that affects Colab on iPads is untested. | Verified (code); iPad untested |
| Reading the current notebook from the kernel | `google.colab._message.blocking_request("get_ipynb", timeout_sec=5)` returns `{"ipynb": <the notebook as JSON>}`. It's **private and undocumented** (the `_message` module isn't public API; `get_ipynb` is handled in Colab's closed-source front end and isn't in colabtools). But it is used in production: Weights & Biases' `wandb/jupyter.py` (`attempt_colab_load_ipynb`, file last changed 2026-07-31, [source](https://github.com/wandb/wandb/blob/main/wandb/jupyter.py)) saves Colab notebooks this way, and a 2021 Stack Overflow answer shows the same call ([question 68067482](https://stackoverflow.com/questions/68067482/access-other-cell-contents-within-cell-colab)). Note from colabtools: `blocking_request` "is not thread safe" and returns `None` on timeout. | Verified to exist and be used; Google could change it without notice |
| Where the notebook lives | wandb also asks the VM's Jupyter server (`list_running_servers()`, then `api/sessions`) for the notebook's `path` and `name` in Colab (same file). DagsHub's reverse-engineering notes say Colab's VM runs Jupyter on port 9000 ([DagsHub, about 2022](https://dagshub.com/blog/reverse-engineering-google-colab/)). Nobody documents what `path` looks like for a Drive notebook versus a GitHub one. **That is the one fact the borrowed-copy check needs**; the probe in section 6 finds it. | Untested |
| Run requests | Colab sends `{'colab': {'cell_id': ...}}` with each run request and no notebook id (our own probe, scratch item (46), 2026-11-20). | Verified here |
| `google.colab.drive.mount` | Mounts the *whole* Drive of the signed-in user into the VM after an OAuth consent screen (`google/colab/drive.py`). Not supported in Colab Enterprise. It is fragile in 2026: an open issue reports "credential propagation was unsuccessful" on Chrome 145 ([colabtools #5904](https://github.com/googlecolab/colabtools/issues/5904), opened 2026-03-09). | Verified |
| Save a copy in GitHub | Asks for permission to push commits to your repository ([colab-github-demo.ipynb](https://colab.research.google.com/github/googlecolab/colabtools/blob/main/notebooks/colab-github-demo.ipynb)). A GitHub account needs "age 13 or older" ([GitHub Terms B.3](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service)). Not for our kids. | Verified |
| "Open in Colab" badge | `[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](<colab url>)` ([colab-github-demo.ipynb](https://colab.research.google.com/github/googlecolab/colabtools/blob/main/notebooks/colab-github-demo.ipynb)). Just a picture link: it changes nothing about saving. | Verified |

### 2.2 Accounts: kids, schools and Google

- **Personal accounts.** In the US, "13 is the minimum age to manage your own
  Google Account". Younger children use an account a parent creates and
  manages with Family Link ([Google: age requirements](https://support.google.com/accounts/answer/1350409)).
  Google's pages don't say whether Colab works on a supervised account:
  **untested**.
- **School accounts (Google Workspace for Education).** "Access to Colab for
  Workspace users is controlled by the Workspace on/off control", and
  education organizations "are required to obtain parental consent for
  students' (under the age of 18) use of Additional Services" with Colab on
  that list ([Colab FAQ](https://research.google.com/colaboratory/faq.html)).
  For K-12 customers "The access control for Colab is OFF by default"
  ([Workspace Updates, 2024-06-25](https://workspaceupdates.googleblog.com/2024/06/google-workspace-colab-pro-and-colab-pro-plus.html)).
  Admins confirm consent in the Admin console and must "annually review and
  reconfirm access to additional Google services"
  ([Workspace admin help](https://knowledge.workspace.google.com/admin/getting-started/editions/manage-access-to-additional-services-for-users-designated-as-under-18)).
  So with a school account, Colab only works if the school's admin turned it
  on, and it can switch off again at the yearly reconfirmation. Schools can
  also restrict Drive sharing outside the school's domain: a teacher outside
  the school may not be able to receive a shared copy (a common Workspace
  setting; **untested** for any particular school).
- **AI features.** "Access to Colab's AI features requires your Google
  account's age to be 18+" ([Colab FAQ](https://research.google.com/colaboratory/faq.html)).
  Kids won't see Gemini code completion, which suits "predict, then run".
- **What we collect.** None of the options below sends anything to us. The
  kid's work lives in their own (or their parent's) Google Drive. Sharing
  with a teacher is the kid's own action, through Google.

### 2.3 How other courses do it (briefly)

- **fast.ai** (2019 to 2020 guides): open from GitHub, then File > Save, then
  "SAVE A COPY IN DRIVE", then carry on in the new tab ([course20.fast.ai/start_colab](https://course20.fast.ai/start_colab)).
  This is the same manual step we have today.
- **University courses** often skip GitHub links. UW CSE 455 hands out a zip;
  students upload the folder to Drive and open the notebooks from there
  ([CSE 455 Colab setup](https://courses.cs.washington.edu/courses/cse455/25au/assignments/colab_setup.html)).
  Caltech BE/Bi 103 teaches students to commit from Colab back to GitHub
  ([Using GitHub with Google Colab](https://bebi103a.github.io/lessons/02/git_with_colab.html)),
  which isn't possible for under-13s.
- **Google Classroom**: Google's education material lists Colab notebooks as
  assignment material ([Classroom coursekit help](https://support.google.com/edu/coursekit/answer/9442121)),
  and Classroom's "Make a copy for each student" gives each student their own
  copy of a Drive file ([Alice Keeler, 2015](https://alicekeeler.com/2015/07/20/google-classroom-make-a-copy-for-each-student/)).
  I found nothing that confirms it works for `.ipynb` files: **untested**.
- **GitHub Classroom** has no Colab integration that I could find; its LMS
  links only sync rosters ([GitHub blog](https://github.blog/developer-skills/career-growth/use-github-classroom-with-your-own-tools/)).
  It needs GitHub accounts, which means age 13 or older.
- **JupyterHub + nbgitpuller** (Berkeley DataHub, 2i2c): a link pulls the
  course into the student's own folder on the school's server and merges
  updates without losing student edits ("`nbgitpuller` will not eat your
  homework", [nbgitpuller docs](https://nbgitpuller.readthedocs.io/en/latest/topic/automatic-merging.html)).
  This is the best keep-your-work story, but someone has to run a server.

### 2.4 Outside Colab (briefly)

- **JupyterLite** runs Python in the browser (Pyodide), with no account and
  no server: it's static files on our site. Files are kept in the browser's
  storage (IndexedDB by default, [JupyterLite storage docs](https://jupyterlite.readthedocs.io/en/stable/howto/configure/storage.html)).
  They are lost when browser data is cleared, a maintainer said recovery
  "might be not possible" ([Jupyter forum](https://discourse.jupyter.org/t/files-in-jupyterlite-all-disappeared/17785)),
  and they stay on one browser on one device. Shared school Chromebooks that
  wipe on sign-out would lose everything (my inference, untested). We would
  need a `vecdraw` wheel on the site (Pyodide can't `pip install git+...`)
  and a test that the magics and the explorer run under Pyodide. It's a good
  *no-account* fallback, but a poor place to keep work.
- **A school JupyterHub** with nbgitpuller: the most reliable option, and the
  school's IT runs it. Only worth it if a school offers one.

## 3. Options

Each option says how it works for the kid, what can break, privacy, effort,
and how it fits our tools.

### (a) A setup-cell check: "this notebook is borrowed"

**For the kid.** They run the setup cell, as the opening already asks. If
the notebook is a borrowed GitHub view, the first output they see is a big
box: *STOP: this notebook is borrowed. Colab will forget your changes. Choose
File, then Save a copy in Drive, and work in the new tab.* In their own copy,
the setup cell stays silent, as today.

**How.** A private module `vecdraw/_colab.py` (the underscore keeps it out of
`from vecdraw import *`; see Gotchas) with `check_my_copy()`. It asks Colab
where the notebook lives (the Jupyter `api/sessions` path; prototype in
section 5). It does nothing outside Colab or in builds
(`VECDRAW_ALWAYS_RUN=1`), so the site and the PDFs don't change.

**What can break.** Everything depends on an undocumented signal. If the
probe shows that Drive and GitHub notebooks can't be told apart, the check
can only fall back to a gentle reminder ("Is this your own copy? Its name
starts with *Copy of*."). If Google changes the signal, the check goes
silent (it must never raise, so it fails quiet rather than loud). A kid who
ignores the box loses their work as today, but has been told at the right
moment.

**Privacy.** Reads only the notebook's own path, inside the VM. Nothing
leaves the VM.

**Effort.** Small, *after* the probe: about 40 lines, plus a unit test with
a faked sessions reply, plus one line in `SETUP_CODE` in `tools/sync_setup.py`
(`%reload_ext vecdraw._colab`, or a call at the end of `_predict`'s
`load_ipython_extension`; see decision 6). `make sync-setup` writes it into
every notebook, and `check-setup` keeps it there.

### (b) A `%save_my_work` helper that downloads the notebook

**For the kid.** At the end of a session they run `%save_my_work`, and their
browser downloads `00_vectors_and_inner_product.ipynb` with all their changes.
Next time they choose **File > Upload notebook** in Colab.

**How.** `blocking_request("get_ipynb")` gives the notebook as it is in the
browser, unsaved changes included. Write it to the VM and call
`google.colab.files.download`. If the request fails, print the manual route:
*File > Download > Download .ipynb*.

**What can break.** It relies on a private Colab API (though wandb relies on
it too). Downloads can be blocked: managed school Chromebooks, Safari on
iPads, pop-up and cookie settings. A downloads folder is a poor place for a
10-year-old to keep work: files get lost, and versions multiply
("(1)", "(2)"). An uploaded notebook goes into Drive, so this route ends up
in Drive anyway, only by a longer road.

**Privacy.** Stays on the kid's computer.

**Effort.** Small: about 20 lines in `_colab.py`, registered as a line magic
next to `%guess_first`. It's the only kid-facing *name* in this design:
lessons would have to introduce it (lesson wording, so the user decides).

Not recommended for **writing to Drive** (`drive.mount`): it asks a
10-year-old to grant access to *their whole Drive* to code installed from our
moving `jia` branch (SECURITY.md SEC-004), it can fail on current Chrome
(colabtools #5904), and "Save a copy in Drive" already does the same job
without giving our code any access.

### (c) Course links that ask for a copy (`#copy=true`)

**For the kid.** They click "Open in Colab" on the course page. Colab opens
Module 0 and right away shows a copy dialog. They click the button, their copy
opens (probably in a new tab), and everything they do from then on is saved
in *My Drive > Colab Notebooks*. When they reach the end and click
`Module 1 >>`, Module 1 opens with the same dialog. They never need to know
the menu path, and the borrowed view lasts only a moment.

**How.** Add `#copy=true` to the two URL builders:
`colab_link()` in `tools/sync_setup.py` (the nav strip) and the f-string in
`index.qmd`. `stage_site.py` already rewrites the strip's links to `.html`
for the site, so the site and PDF don't change.

**What can break.**

- **Duplicates.** Each click makes a new copy. A kid who comes back through
  the course page, or through `<< Module 0` in Module 1, gets a second, empty
  "Copy of ..." and may think their work is lost. Mitigations: only the
  forward `>>` link asks for a copy, `<<` opens without one; the course page
  gets two links per notebook, "Start (makes your copy)" and a sentence on
  coming back ("open it from Drive, *Colab Notebooks*, or from Colab's
  *File > Open notebook*, *Recent*"); Module 0's opening says the same.
- **The borrowed tab may stay open.** If the copy opens in a new tab, the
  kid can keep typing in the old one. Option (a) catches exactly this case.
- **Cancelling the dialog** leaves the kid in the borrowed view (option (a)
  again).
- **Not signed in**: Colab must ask them to sign in first (untested).
- **Google could drop the feature.** The links still work; only the dialog
  stops appearing. We're back to today.

**Privacy.** The copy is in the kid's own Drive, exactly as with the manual
step today.

**Effort.** Very small for the code (two strings, plus their tests). The
wording on the course page, in Module 0's opening and in Notebooks 1 to 4's
save notes changes too: lesson wording, so the user approves it and the
lessons session writes it.

### (d) A teacher-collection routine (share with the teacher)

**For the kid.** In their Drive copy they click **Share**, type the
teacher's email address, choose **Commenter** (or **Editor**), and click
**Send**. Once per notebook. The teacher then finds every kid's notebook in
*Shared with me*, can read their answers and comment on a cell, and sees the
latest version whenever they open it, as with a Google Doc.

**Variants.**
- *Google Classroom* (school accounts): the teacher attaches the notebook
  from their own Drive with "Make a copy for each student". Each kid gets
  their own named copy, already shared with the teacher, and the copying step
  vanishes. Untested for `.ipynb` (section 2.3); the test in section 6 step
  F checks it.
- *A shared Drive folder* the teacher owns, where each kid moves their copy:
  more steps, and it depends on how the school shares files. Not recommended.

**What can break.** A school's domain may block sharing with an outside
address. Kids may choose "Anyone with the link" instead of a named person;
the routine must say *type the teacher's email*. Sharing shares the whole
notebook, text, code and outputs ([Colab FAQ](https://research.google.com/colaboratory/faq.html)).

**Privacy.** The kid chooses what to share and with whom. Kids may type their
name into a notebook; that's fine with a named teacher, not with
"Anyone with the link".

**Effort.** No code. A short "How to share with your teacher" paragraph (on
the course page or in the teacher guide's Conventions section) and a teacher
note. It builds on (c): there must be a Drive copy to share.

### (e) JupyterLite as a no-account route

**For the kid.** A "Run in the browser" link on the course page opens the
notebook in JupyterLite, with no sign-in. Work is kept in that browser, on
that device, until browser data is cleared; **File > Download** is the backup.

**What can break.** Lost work on cleared or shared browsers; heavier first
load; `vecdraw` and the explorer need testing under Pyodide; no teacher
access. It needs a JupyterLite build in `make site` and a wheel on the site.
Publishing it needs the user's approval (rule 6).

**Effort.** Large (build, tests, a second setup-cell branch). Worth it only
for families who won't or can't use a Google account, as an extra, not a
replacement.

## 4. Recommendation

1. **Do (c) now**: `#copy=true` on the course page's "Open in Colab" links
   and on the forward `>>` link; the `<<` link opens without it. Add one
   sentence on coming back to your copy (Drive, *Colab Notebooks*; or Colab,
   *File > Open notebook*, *Recent*). This turns "remember to save a copy" into
   "click the button Colab shows you".
2. **Do (a) once the probe says it can**: a silent-when-fine check in the
   setup cell, loud when the notebook is borrowed. If the probe finds no
   reliable signal, keep only a one-line reminder printed in Colab, or drop
   it.
3. **Offer (d)** as a written routine for teachers who want to see the work:
   share by email as Commenter, or Classroom's "Make a copy for each
   student" if the test shows it works for notebooks.
4. **Hold (b)** (`%save_my_work`): the manual *File > Download > Download
   .ipynb* is enough for families who want a file. Build it only if kids
   without Drive (or teachers collecting files) need it.
5. **Skip** `drive.mount`, "Save a copy in GitHub" and, for now, (e).

Together, (c) makes the right thing the default and (a) catches the kid who
slipped past it, both without any new kid-facing name to learn.

**Fit with the tools, in one place:** `colab_link()` and `index.qmd`
(links); `SETUP_CODE` in `sync_setup.py` (one more line; `make sync-setup`,
`check-setup`); a new private `python/src/vecdraw/_colab.py` with tests in
`python/tests/` (AGENTS.md map entry, rule 4's style); `bundle_colab.py` is
untouched (an uploaded notebook is already in Drive, by the reports);
`stage_site.py` and the site tests are untouched, since the site's strip
links to `.html` and builds aren't in Colab.

## 5. Prototype (not wired in)

Plain code in the style kids read in `vecdraw` (rule 4): plain loops and
names, a comment per idea. It would live in `python/src/vecdraw/_colab.py`.
`looks_borrowed()` holds a **guess** that the probe in section 6 must confirm
or replace.

```python
# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
"""Colab helpers: is this notebook your own copy, and a way to download it.

The setup cell loads them with  %reload_ext vecdraw._colab

Outside Colab, and in the course's builds, they do nothing.
"""
import json
import os
import sys
import urllib.request

BORROWED_MESSAGE = (
    "STOP: this notebook is borrowed. Colab will forget your changes when you close it. "
    "To keep them, choose File, then Save a copy in Drive, and work in the new tab that opens."
)
SAVE_FAILED_MESSAGE = (
    "I could not read the notebook. Choose File, then Download, then Download .ipynb instead."
)


def in_colab():
    return "google.colab" in sys.modules


def in_a_build():
    # The course's build tools set this, so the website never shows the warning.
    return os.environ.get("VECDRAW_ALWAYS_RUN") == "1"


def notebook_path():
    """Where Colab says this notebook lives, or None if it does not say."""
    try:
        from jupyter_server import serverapp
        servers = list(serverapp.list_running_servers())
    except Exception:
        servers = []
    for server in servers:
        address = server["url"] + "api/sessions?token=" + server.get("token", "")
        try:
            sessions = json.load(urllib.request.urlopen(address, timeout=3))
        except Exception:
            continue
        for session in sessions:
            if session.get("path"):
                return session["path"]
    return None


def looks_borrowed(path):
    # A GUESS, to check with the probe: a notebook opened from GitHub
    # names GitHub in its path, and one in Drive does not.
    return "github" in path.lower()


def check_my_copy():
    """In Colab, show a big warning if this notebook is not your own copy."""
    if not in_colab() or in_a_build():
        return
    path = notebook_path()
    if path is None:
        return                      # we cannot tell, so we stay quiet
    if looks_borrowed(path):
        from IPython.display import HTML, display
        # The words carry the message; the red border only adds to it.
        display(HTML('<div style="border: 4px solid #b00020; padding: 12px; font-size: 1.3em">'
                     "<b>" + BORROWED_MESSAGE + "</b></div>"))


def save_my_work(line=""):
    """Line magic %save_my_work: download this notebook, with your changes."""
    if not in_colab():
        print("This works in Colab. In Jupyter, press Ctrl + S to save.")
        return
    from google.colab import _message, files
    # Ask the browser for the notebook as it is now, unsaved changes too.
    # _message is not an official part of Colab, so be ready for it to fail.
    try:
        reply = _message.blocking_request("get_ipynb", timeout_sec=30)
    except Exception:
        reply = None
    if not reply or "ipynb" not in reply:
        print(SAVE_FAILED_MESSAGE)
        return
    name = line.strip() or "my_work.ipynb"
    with open(name, "w") as file:
        json.dump(reply["ipynb"], file)
    files.download(name)            # the browser saves it in your Downloads


def load_ipython_extension(ipython):
    """Called by %reload_ext vecdraw._colab."""
    ipython.register_magic_function(save_my_work, "line", "save_my_work")
    check_my_copy()
```

Notes on the prototype:

- The check runs when the extension loads, so the warning is the setup
  cell's own output, the first output a kid sees.
- `notebook_path()` asks only `jupyter_server`. If the probe shows Colab runs
  the older `notebook` server, add `notebook.notebookapp` as wandb does.
- Colour isn't the only signal: the box says STOP in words. The border is
  red, not blue or orange (Style, Colour).
- `save_my_work` has a default file name because `get_ipynb` doesn't say
  what the notebook is called; the sessions reply has a `name` that could be
  used instead.

## 6. Manual test in Colab (about 5 minutes, plus 3 optional)

Use Chrome, signed in to a Google account (ideally the kind the kids will
use: a school account or a Family Link child account; your own works for A
to D). Write down what you see at each step; screenshots are best.

**A. The borrowed view (1 minute).**
1. Open
   `https://colab.research.google.com/github/frcusaca/admath/blob/jia/notebooks/00_vectors_and_inner_product.ipynb`.
2. Look at the toolbar: is there a **Copy to Drive** button? What does the
   title at the top left say?
3. Add a code cell with `x = 1` and run it. Press **Ctrl + S**. What does the
   pop-up say, and what are its buttons? Close the pop-up without saving.
4. Close the tab. Does the browser ask "Leave site?" or similar?

**B. The probe, borrowed (1 minute).** Open the same link again, add a code
cell at the top, paste the probe below, run it, and copy the output. (It
prints the notebook's path and Colab settings. It shows Drive file ids, which
are private-ish: blank them out before pasting the output anywhere public.)

**C. The probe, in your own copy (1 minute).** Choose **File > Save a copy
in Drive**. Note: does a new tab open, and what is the copy called? In the
copy, run the probe again and copy the output. Section 5's `looks_borrowed()`
gets its rule from the difference between B and C.

**D. The copy link (2 minutes).**
1. Open the step A link with `#copy=true` at the end.
2. What does the dialog say? Which buttons? Click the one that makes a copy.
3. Does the copy open in a new tab or replace this one? What is it called?
   Where is it in Drive (*My Drive > Colab Notebooks*?)
4. Open `https://colab.research.google.com/`. Does a *Recent* list show the
   copy (the way back for kids)?
5. In the copy, change a cell, wait a minute, and reload the page. Is the
   change still there without pressing Ctrl + S (autosave)?

**E. Optional: the download helper (1 minute).** In your Drive copy, paste
section 5's code from `import json` down to the end of `save_my_work` into a
cell, add the line `save_my_work("")` at the end, run it, and check that
`my_work.ipynb` downloads.
Upload it with **File > Upload notebook** and check that your change is in it.

**F. Optional: Classroom (2 minutes, school account with Classroom).** Attach
your Drive copy to a test assignment with *Make a copy for each student*.
Does Classroom accept the `.ipynb` and make a copy that opens in Colab?

The probe:

```python
# Colab probe for docs/colab-work-and-save.md: where does this notebook live?
import json, os, urllib.request

print("1. COLAB_ settings:")
for key in sorted(os.environ):
    if key.startswith("COLAB_"):
        print("  ", key, "=", os.environ[key])

print("2. get_ipynb:")
from google.colab import _message
reply = _message.blocking_request("get_ipynb", timeout_sec=10)
if not reply:
    print("   no reply")
else:
    notebook = reply["ipynb"]
    print("   cells:", len(notebook["cells"]))
    print("   metadata:", json.dumps(notebook.get("metadata", {}))[:800])

print("3. Jupyter servers and sessions:")
servers = []
for module_name in ["jupyter_server.serverapp", "notebook.notebookapp"]:
    try:
        module = __import__(module_name, fromlist=["list_running_servers"])
        found = list(module.list_running_servers())
        print("  ", module_name, "found", len(found))
        servers += found
    except Exception as error:
        print("  ", module_name, "failed:", error)
for server in servers:
    address = server["url"] + "api/sessions?token=" + server.get("token", "")
    try:
        sessions = json.load(urllib.request.urlopen(address, timeout=5))
    except Exception as error:
        print("  ", server["url"], "failed:", error)
        continue
    for session in sessions:
        print("   path:", session.get("path"), "| name:", session.get("name"),
              "| type:", session.get("type"))

print("4. Run request metadata:", get_ipython().kernel.get_parent().get("metadata"))
```

## 7. Not verified

| Claim | Why it matters | Checked by |
| --- | --- | --- |
| `#copy=true` dialog wording, buttons, new tab or same tab, name of the copy | Course-page wording and the duplicate-copy risk | Test D |
| Colab tells GitHub and Drive notebooks apart in `api/sessions` (or anywhere the kernel can see) | Whether option (a) is possible | Tests B and C |
| `get_ipynb` still answers in Colab in November 2026 | Option (b) | Tests B and E (wandb's use suggests yes) |
| A "Copy to Drive" button, the Ctrl + S pop-up, a leave-page warning on GitHub notebooks | How loud Colab already is; lesson wording | Test A |
| Autosave of Drive notebooks | Whether "your changes will be waiting" is true without Ctrl + S | Test D5 |
| Colab on Family Link child accounts | Whether kids under 13 without a school account can use Colab at all | Test A on such an account |
| Classroom's "Make a copy for each student" with `.ipynb` | Variant of option (d) | Test F |
| `files.download` on iPads and managed Chromebooks | Option (b) | Test E on those devices |
| An uploaded notebook (`make colab` zip, File > Upload notebook) is saved in Drive | Whether the zip route needs a save step | Upload once and look in Drive |

## 8. Decisions for the user

1. **Copy links.** Add `#copy=true` to the course page's links? To the `>>`
   strip link too, and leave `<<` without it (recommended), or to both, or
   to neither?
2. **Lesson wording.** Approve rewording Module 0's "Keep your work" note,
   the save notes in Notebooks 1 to 4, `index.qmd`'s paragraph and a teacher
   note, so they describe the copy dialog and how to come back to your copy.
   The lessons session would do it.
3. **Borrowed-copy check.** Want it? Loud box (recommended) or a one-line
   reminder? Warn only (recommended), or make the setup cell stop with an
   error until the kid has a copy?
4. **Private Colab interfaces.** OK to rely on undocumented ones (the
   Jupyter `api/sessions` path; `_message.blocking_request("get_ipynb")`),
   given that they fail quietly and the course works without them?
5. **`%save_my_work`.** Now, later (recommended), or never? It's a new
   kid-facing magic that the lessons would introduce.
6. **Where the code lives.** A new private `vecdraw/_colab.py` with its own
   `%reload_ext vecdraw._colab` line in the setup cell (recommended), or
   folded into `_predict.py`'s loader so the setup cell doesn't change?
7. **Teachers.** Which collection routine to write up: share by email as
   Commenter, Google Classroom, or none? Which accounts will the kids use:
   school Workspace (the admin must turn on Colab with parental consent) or
   family accounts (Family Link, untested with Colab)?
8. **Run the manual test** (section 6), A to D at least, and paste the
   results (with Drive ids blanked) into this document or the scratch list.
9. **JupyterLite** as a no-account extra: explore later, or not at all?
