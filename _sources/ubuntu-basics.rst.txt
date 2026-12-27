.. _ch-ubuntu-basics:

Ubuntu, the terminal and git (Lab 0)
====================================

In this course you work on a PC with Ubuntu 24.04 :term:`LTS`: the lab PC with
Ubuntu, or an Ubuntu virtual machine. This document calls it *the host PC*.
Almost everything is done by typing commands in a terminal, and every piece
of work is saved with git.

This chapter explains the basic use of Ubuntu, the terminal and git, and ends
with the first lab exercise (:ref:`sec-lab0`). If you already use Linux and
git, read the exercise and do it directly.

.. tip::

   The acronyms and technical words of the course are explained in the
   :ref:`ch-glossary` at the end of this documentation. Linked words, such
   as :term:`SSH`, take you to their explanation.

.. note::

   The time necessary to complete this chapter is approximately 2 hours.

Logging in
----------

- **Ubuntu on the lab PC:** start the PC, choose Ubuntu if a boot menu
  appears, and log in with the user given by your instructor.
- **Ubuntu virtual machine:** start VMware Player, open the RPI virtual
  machine and log in as the user ``ubuntu`` with the password ``ubuntu``
  (see :ref:`sec-start-vm`).

The terminal
------------

Open a terminal with **Ctrl+Alt+T**, or search for *Terminal* in the list of
applications. The terminal shows a *prompt* and waits for a command:

.. code-block:: text

    ubuntu@rpi-vm:~/Documents$

The :term:`prompt` shows the user (``ubuntu``), the computer (``rpi-vm``) and the
current folder (``~/Documents``). It ends with ``$`` for a normal user and
with ``#`` for the administrator, ``root``. In this documentation, the
commands you type start with ``$`` (on the :term:`host PC`) or ``#`` (on the
Raspberry Pi as ``root``). **Do not type** the ``$`` or ``#`` itself.

A command is a name followed by options and arguments, separated by spaces:

.. code-block:: bash

    $ ls -l Documents

Here ``ls`` is the command, ``-l`` an option (long format) and ``Documents``
the argument (the folder to list). Linux distinguishes upper and lower case:
``Documents`` and ``documents`` are different names.

:numref:`terminal-keys` lists the keys that save the most time.

.. list-table:: Useful keys in the terminal
   :name: terminal-keys
   :header-rows: 1
   :widths: 3 7

   * - Key
     - Effect
   * - **Tab**
     - Completes the name of a command, folder or file. Press it twice to
       see all the options. Use it always: it avoids typing errors
   * - **↑** / **↓**
     - Shows the previous / next commands you typed
   * - **Ctrl+C**
     - Stops the command that is running
   * - **Ctrl+Shift+C** / **Ctrl+Shift+V**
     - Copy / paste in the terminal (Ctrl+C alone stops the command)
   * - **Ctrl+L**
     - Clears the screen (or type ``clear``)

To learn what a command does and which options it has, use ``--help`` or the
manual (press ``q`` to exit the manual):

.. code-block:: bash

    $ ls --help
    $ man ls

Files and folders
-----------------

Linux organises all files in a single tree of folders that starts at ``/``,
the *root* folder. There are no drive letters as in Windows. Your personal
folder is ``/home/<user>``, written ``~`` for short. :numref:`special-paths`
lists the names with a special meaning.

.. list-table:: Special names in paths
   :name: special-paths
   :header-rows: 1
   :widths: 2 8

   * - Name
     - Meaning
   * - ``/``
     - The root of the tree. A path that starts with ``/`` is *absolute*:
       ``/home/ubuntu/Documents``
   * - ``~``
     - Your personal folder, ``/home/<user>``
   * - ``.``
     - The current folder
   * - ``..``
     - The folder that contains the current one (one level up)

A path that does not start with ``/`` or ``~`` is *relative*: it starts in
the current folder. If you are in ``/home/ubuntu``, ``Documents/rpi`` and
``/home/ubuntu/Documents/rpi`` are the same folder.

:numref:`file-commands` lists the commands to move around and to work with
files and folders.

.. list-table:: Commands for files and folders
   :name: file-commands
   :header-rows: 1
   :widths: 4 6

   * - Command
     - Effect
   * - ``pwd``
     - Shows the current folder (*print working directory*)
   * - ``ls``
     - Lists the content of the current folder
   * - ``ls -l``
     - Lists with details: permissions, owner, size and date
   * - ``ls -a``
     - Also lists hidden files, whose names start with ``.``, such as
       ``.gitignore``
   * - ``cd <folder>``
     - Changes to the folder. ``cd ..`` goes up one level; ``cd`` alone
       goes to ``~``
   * - ``mkdir <folder>``
     - Creates a folder. ``mkdir -p a/b/c`` creates all the folders of the
       path that do not exist
   * - ``tree <folder>``
     - Shows the folder and everything inside it as a tree. ``tree -L 2``
       shows only two levels
   * - ``cp <origin> <destination>``
     - Copies a file. ``cp -r`` copies a folder with its content
   * - ``mv <origin> <destination>``
     - Moves or renames a file or folder
   * - ``rm <file>``
     - Deletes a file. ``rm -r <folder>`` deletes a folder with its content
   * - ``cat <file>``
     - Shows the content of a text file
   * - ``less <file>``
     - Shows a long file page by page (``q`` to exit, ``/`` to search)
   * - ``grep <text> <file>``
     - Shows the lines of the file that contain the text

.. warning::

   ``rm`` does not use the trash: a deleted file cannot be recovered. Check
   the name before pressing Enter, and never type ``rm -r`` with ``/`` or
   ``~`` as the argument.

Example: create a folder, go into it and check where you are:

.. code-block:: bash

    $ mkdir -p ~/Documents/rpi
    $ cd ~/Documents/rpi
    $ pwd
    /home/ubuntu/Documents/rpi

Editing text files
------------------

Configuration files and source code are plain text files. You edit them with
a text editor in the terminal. Two are always available: ``nano`` and ``vi``.

nano
^^^^

``nano`` is the easiest one. Open a file (it is created if it does not
exist):

.. code-block:: bash

    $ nano notes.txt

Type the text directly. The bottom lines show the shortcuts; ``^`` means
**Ctrl** (see :numref:`nano-keys`).

.. list-table:: Basic nano keys
   :name: nano-keys
   :header-rows: 1
   :widths: 3 7

   * - Keys
     - Effect
   * - **Ctrl+O**, then **Enter**
     - Saves the file
   * - **Ctrl+X**
     - Exits. If there are unsaved changes, it asks: **Y** to save, **N**
       to discard
   * - **Ctrl+W**
     - Searches for a text
   * - **Ctrl+K** / **Ctrl+U**
     - Cuts the current line / pastes it

vi
^^

``vi`` is on every Linux system, including the minimal one you will build
for the Raspberry Pi, where ``nano`` is not available. It is also the editor
that git opens by default. It works in two modes:

- **Command mode**, when it starts: the keys are commands, not text.
- **Insert mode**: the keys type text. Press **i** to enter it and **Esc**
  to go back to command mode.

.. code-block:: bash

    $ vi notes.txt

.. list-table:: Basic vi keys (in command mode)
   :name: vi-keys
   :header-rows: 1
   :widths: 3 7

   * - Keys
     - Effect
   * - **i**
     - Enters insert mode, to type text
   * - **Esc**
     - Goes back to command mode
   * - **:w** then **Enter**
     - Saves the file
   * - **:wq** then **Enter**
     - Saves and exits
   * - **:q!** then **Enter**
     - Exits without saving
   * - **dd**
     - Deletes the current line
   * - **u**
     - Undoes the last change
   * - **/text** then **Enter**
     - Searches for *text*

.. tip::

   If you are lost in ``vi``, press **Esc** several times and type **:q!**
   and **Enter**: you exit without changing anything.

Users, permissions and sudo
---------------------------

Every file has an owner and permissions. ``ls -l`` shows them:

.. code-block:: text

    $ ls -l
    -rw-rw-r-- 1 ubuntu ubuntu  120 Feb 16 10:42 notes.txt
    drwxrwxr-x 2 ubuntu ubuntu 4096 Feb 16 10:40 sandbox
    -rwxrwxr-x 1 ubuntu ubuntu  310 Feb 16 10:45 hello.sh

The first character is ``d`` for a folder and ``-`` for a file. The next nine
are three groups of three: the permissions of the owner, of the group and of
everybody else. ``r`` is read, ``w`` write and ``x`` execute (for a folder,
enter it). ``hello.sh`` can be executed; ``notes.txt`` cannot.

To make a file executable and run it:

.. code-block:: bash

    $ chmod +x hello.sh
    $ ./hello.sh

``./`` is needed because the terminal only looks for commands in the system
folders, not in the current folder.

Some tasks change the system and need administrator permissions: installing
software, writing a disk, accessing some devices. Put ``sudo`` in front of
the command. It asks for **your** password; the characters are not shown
while you type it, that is normal.

.. code-block:: bash

    $ sudo apt update
    $ sudo apt install git tree python3-venv

``apt update`` downloads the list of available packages, and ``apt install``
installs the packages you name. You will also use ``sudo`` to write the
microSD card and to give your user access to the serial port.

.. warning::

   Use ``sudo`` only when a command needs it. A mistake with ``sudo`` can
   break the system, because nothing stops you.

git
---

git saves the history of a folder, the *repository*: each saved version is a
*commit*, with its author, its date and a message that explains the change.
Your :term:`repository` for the course lives on GitHub, and you have a copy, a
*clone*, on the host PC. You work on the :term:`clone` and upload your :term:`commits <commit>` to
GitHub with ``git push``.

Saving a change always takes three steps (:numref:`fig-git-basics`):

1. ``git add <file>``: choose the changes that go into the next commit.
2. ``git commit -m "message"``: save them as a commit in your clone.
3. ``git push``: upload your new commits to GitHub.

.. list-table:: Basic git commands
   :name: git-commands
   :header-rows: 1
   :widths: 4 6

   * - Command
     - Effect
   * - ``git clone <url>``
     - Downloads a repository from GitHub into a new folder
   * - ``git status``
     - Shows the changed files and what is ready to commit. Run it often
   * - ``git diff``
     - Shows the changed lines that are not added yet (``q`` to exit)
   * - ``git add <file>``
     - Adds the changes of the file to the next commit
   * - ``git commit -m "message"``
     - Saves the added changes as a commit. Without ``-m``, git opens the
       editor for the message
   * - ``git push``
     - Uploads your commits to GitHub
   * - ``git log --oneline``
     - Shows the list of commits, one per line
   * - ``git tag <name>``
     - Gives a name, such as ``lab0``, to the current commit
   * - ``git push origin <tag>``
     - Uploads the :term:`tag` to GitHub

.. tip::

   Write messages that say *what* changed and *why*, for example
   ``lab3: enable wpa_supplicant for the Wi-Fi``. Your instructor reads
   them, and you will need them to find a change later.

.. _sec-lab0:

Exercise: Lab 0
---------------

At the end of this exercise you have your course repository on GitHub and on
the host PC, with your first commit marked with the tag ``lab0``.

Practise with the terminal
^^^^^^^^^^^^^^^^^^^^^^^^^^

1. Install the tools you need for the course:

   .. code-block:: bash

       $ sudo apt update
       $ sudo apt install git tree python3-venv

2. Create a practice folder with this structure, using ``mkdir`` and
   ``cd``, and create ``notes.txt`` with ``nano``:

   .. code-block:: text

       ~/Documents/rpi/sandbox
       ├── docs
       │   └── notes.txt
       └── src
           ├── app
           └── lib

3. Check the result with ``tree ~/Documents/rpi/sandbox``.

4. Open ``notes.txt`` with ``vi``, add a line, save and exit. Show the
   content with ``cat``.

5. Rename ``notes.txt`` to ``readme.txt`` with ``mv``, and show the details
   of the files with ``ls -l``.

6. Delete the practice folder:

   .. code-block:: bash

       $ rm -r ~/Documents/rpi/sandbox

Prepare git
^^^^^^^^^^^

Tell git who you are. These details appear in every commit you make. Use the
name and the e-mail address of your UPM account:

.. code-block:: bash

    $ git config --global user.name "First-name Last-name"
    $ git config --global user.email "first.last@alumnos.upm.es"
    $ git config --global core.editor nano

The last line makes git open ``nano`` instead of ``vi`` when it needs a
message. Check the configuration with ``git config --global --list``.

Create your repository on GitHub
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

1. Sign in to https://github.com. If you have no account, create one with
   your UPM e-mail address.

2. Open the course template, https://github.com/mruizglz/rpi-student-template,
   and click **Use this template → Create a new repository**.

3. Fill in the form:

   - **Owner**: your user.
   - **Repository name**: the code of your lab session, then ``-rpi-``,
     then your name and surname, for example ``X010203A-rpi-name.surname``.
     The lab session code is the same for everyone in your session; your
     instructor gives it to you.
   - **Private**.

   Click **Create repository**.

4. Give your instructor access: in your repository, go to
   **Settings → Collaborators → Add people** and add the GitHub user your
   instructor gives you.

Connect the host PC to GitHub
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Your repository is private, so git needs permission to access it. GitHub does
not accept your password for git: you use an :term:`SSH key` instead. A key
has two files: the **private** key stays on your PC, and the **public** key
(``.pub``) is given to GitHub.

1. Create the key. Press Enter to accept the file ``~/.ssh/id_ed25519``, then
   choose a passphrase (it protects the key if someone copies it):

   .. code-block:: bash

       $ ssh-keygen -t ed25519 -C "first.last@alumnos.upm.es"

2. Load the key in the SSH agent, so that you do not type the passphrase
   every time:

   .. code-block:: bash

       $ eval "$(ssh-agent -s)"
       $ ssh-add ~/.ssh/id_ed25519

3. Show the public key and copy the whole line:

   .. code-block:: bash

       $ cat ~/.ssh/id_ed25519.pub

4. On GitHub, go to **Settings → SSH and GPG keys → New SSH key**. Paste the
   key, give it a title (for example *Lab PC* or *Ubuntu VM*) and click
   **Add SSH key**.

5. Test the connection. The first time, answer ``yes`` to the question about
   the authenticity of ``github.com``:

   .. code-block:: console

       $ ssh -T git@github.com
       Hi <user>! You've successfully authenticated, but GitHub does not provide shell access.

.. warning::

   ``~/.ssh/id_ed25519`` is your **private** key: never copy it, share it or
   commit it. Only the ``.pub`` file goes to GitHub. Each computer has its
   own key: if you work on the lab PC and on a virtual machine, create a key
   on each one and add both to GitHub.

Clone your repository
^^^^^^^^^^^^^^^^^^^^^

Use the **SSH** address of your repository (on GitHub: **Code → SSH**).
Replace ``<user>`` and ``<repository>`` with your GitHub user and the name
of your repository:

.. code-block:: bash

    $ cd ~/Documents/rpi
    $ git clone --recurse-submodules git@github.com:<user>/<repository>.git
    $ cd <repository>
    $ tree -L 1

``--recurse-submodules`` also downloads :term:`Buildroot` into the ``buildroot/``
folder; it takes a few minutes. ``tree -L 1`` shows the folders of your
repository; the ``README.md`` file explains each one. You will use this
repository during the whole course.

.. _sec-prepare-lablog:

Prepare your lab log
^^^^^^^^^^^^^^^^^^^^

Your lab log, your report and your slides are written in
:term:`reStructuredText` (``.rst`` files) and built with :term:`Sphinx`, the
same tool used for this documentation:

- ``docs/lablog.rst``: your **lab log**. Write in it at the end of **every**
  session: what you did, what failed and how you fixed it.
- ``docs/report/``: the chapters of your **report**, for the end of the course.
- ``slides/``: your **presentation**, shown in the browser.
- ``docs/project.py``: your details (name, group, title and repository).

1. Install Sphinx in a Python virtual environment, inside your repository.
   The virtual environment (``.venv/``) is not saved in git:

   .. code-block:: bash

       $ python3 -m venv .venv
       $ source .venv/bin/activate
       $ pip install -r requirements.txt

   Run ``source .venv/bin/activate`` again in every new terminal before you
   use Sphinx; the prompt starts with ``(.venv)`` when it is active.

2. Open ``docs/project.py`` with ``nano`` and fill in the section
   *YOUR DETAILS*: your name, e-mail, lab session and the address of your
   repository.

3. Build the HTML version and open it in the browser:

   .. code-block:: bash

       $ sphinx-build -b html docs docs/_build/html
       $ xdg-open docs/_build/html/index.html

   The blue *Instructions* boxes explain what to write in each part; text in
   red is still to be written. The PDFs of the report and the slides are
   built by GitHub Actions for every tag (see the ``README.md`` of your
   repository).

   :ref:`ch-sphinx-report` explains how to write the lab log, the report and
   the slides, with the reStructuredText you need and how to make figures
   with draw.io.

Your first commit
^^^^^^^^^^^^^^^^^

1. Open the lab log with ``nano`` and fill in the entry of Lab 0: what you
   did, what failed and how you fixed it.

   .. code-block:: bash

       $ nano docs/lablog.rst

   Each session is a block like this one, under the title of its lab:

   .. code-block:: rst

       2027-02-17
       ~~~~~~~~~~

       :Done: Created my repository from the template and configured git.
       :Failed: git push asked for a password.
       :Fix: Created an SSH key and cloned again with the SSH address.

   Build the HTML again (``sphinx-build -b html docs docs/_build/html``) and
   check your text in the browser. If Sphinx shows a warning, it gives the
   file and the line with the problem.

2. Look at what git sees:

   .. code-block:: bash

       $ git status
       $ git diff

   ``git status`` lists ``docs/lablog.rst`` and ``docs/project.py`` as
   *modified*, and ``git diff`` shows your lines with ``+``. The HTML you
   built (``docs/_build/``) does not appear: the ``.gitignore`` file keeps it
   out of git.

3. Save the change and upload it:

   .. code-block:: bash

       $ git add docs/lablog.rst docs/project.py
       $ git status
       $ git commit -m "lab0: first entry of the lab log"
       $ git push

   Run ``git status`` after each command and notice how the state of
   ``docs/lablog.rst`` changes.

4. Open your repository on GitHub, refresh the page and check that the
   commit and your text are there.

5. Make a second change, this time without ``-m``: add a line to
   ``docs/lablog.rst``, then run ``git add docs/lablog.rst`` and
   ``git commit``. git
   opens ``nano`` to write the message: write it, save with **Ctrl+O** and
   exit with **Ctrl+X**. Then run ``git push``.

6. See your history:

   .. code-block:: bash

       $ git log --oneline

Mark the end of the lab
^^^^^^^^^^^^^^^^^^^^^^^

Every lab ends with a tag on the commit that contains its work. Create the
tag ``lab0`` and upload it:

.. code-block:: bash

    $ git tag lab0
    $ git push origin lab0

On GitHub, the tag appears in the branch selector, under **Tags**.

.. important::

   Lab 0 is complete when your instructor can see, in your repository on
   GitHub, your commits with your name and the tag ``lab0``.

Questions to be reported to instructors
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

1. What is the difference between the paths ``/home``, ``~`` and ``..``?

2. What do the permissions ``-rwxr-xr--`` mean? Who can execute that file?

3. Why does ``sudo apt install`` need ``sudo``, and ``ls`` does not?

4. What is the difference between ``git commit`` and ``git push``? Where is
   your work after each of them?

5. What does ``git status`` show before ``git add``, after ``git add`` and
   after ``git commit``?
