.. _ch-sphinx-report:

Appendix D. Lab log, report and slides with Sphinx
==================================================

Your repository has three documents besides the code: the **lab log**, which
you write in every session, the **report** and the **slides** of your final
presentation. They are written in :term:`reStructuredText` (``.rst`` files)
and built with :term:`Sphinx`, the same tool used for this documentation.
Lab 0 (:ref:`sec-prepare-lablog`) explains how to install Sphinx; this
appendix explains how to write and add content to each document.

Official references, to look up anything that is not here:

- `reStructuredText Primer <https://www.sphinx-doc.org/en/master/usage/restructuredtext/basics.html>`_:
  the basic syntax (paragraphs, lists, tables, links, images).
- `Sphinx directives <https://www.sphinx-doc.org/en/master/usage/restructuredtext/directives.html>`_:
  ``code-block``, ``literalinclude``, ``toctree``, ``figure`` and others.
- `Cross-referencing with Sphinx <https://www.sphinx-doc.org/en/master/usage/referencing.html>`_:
  ``:ref:``, ``:numref:`` and ``:doc:``.
- `sphinx-revealjs directives <https://sphinx-revealjs.readthedocs.io/en/stable/directives/>`_:
  options of the slides.

Where each part goes
--------------------

.. _fig-sphinx-files:

.. figure:: diagrams/18-sphinx-template-files.drawio.svg
   :width: 100%
   :alt: Files of the lab log, the report and the slides in the student repository

   Files of the lab log, the report and the slides in your repository.

As :numref:`fig-sphinx-files` shows, everything is in two folders:

.. list-table:: Files you edit.
   :header-rows: 1
   :widths: 35 65

   * - File
     - What goes in it
   * - ``docs/project.py``
     - Your name, group, title and repository, in the section *YOUR DETAILS*.
       The report and the slides take them from here. ``show_instructions``
       shows or hides the instruction boxes.
   * - ``docs/lablog.rst``
     - Your lab log: one entry per session, under the title of its lab.
   * - ``docs/report/*.rst``
     - One file per chapter of the report.
   * - ``docs/index.rst``
     - The title of the report and the order of the chapters.
   * - ``docs/references.bib``
     - The bibliography of the report.
   * - ``docs/figures/own/``
     - Your images: screenshots, photos and draw.io figures.
   * - ``slides/index.rst``
     - Your presentation.

You do not need to edit ``docs/conf.py``, ``slides/conf.py`` or
``docs/traceability.rst``: the traceability appendix of the report is filled
in automatically with your lab tags and your Buildroot configuration.

From the ``.rst`` files to HTML and PDF
---------------------------------------

.. _fig-sphinx-build:

.. figure:: diagrams/19-sphinx-build-flow.drawio.svg
   :width: 100%
   :alt: Commands that build the report and the slides, and what GitHub Actions does

   On your PC you build HTML to check your work; GitHub Actions builds the PDFs
   of every tag.

Activate the Python virtual environment in every new terminal, and build from
the top folder of your repository (:numref:`fig-sphinx-build`):

.. code-block:: bash

   $ source .venv/bin/activate
   # report and lab log, as HTML
   $ sphinx-build -b html docs docs/_build/html
   # report as PDF
   $ sphinx-build -M simplepdf docs docs/_build
   # slides
   $ sphinx-build -b revealjs slides slides/_build/revealjs

Open ``docs/_build/html/index.html`` and
``slides/_build/revealjs/index.html`` in the browser. Build often: Sphinx
shows a ``WARNING`` with the file and the line of each mistake, and it is much
easier to fix one mistake than twenty.

The build folders (``_build/``) are not saved in git. The PDFs that are
assessed are built by GitHub Actions: when you push a tag (``lab0`` …
``lab4``, ``submission``), it builds the report and the slides and publishes
``report-<version>.pdf`` and ``slides-<version>.pdf`` in the release of the
tag (**Releases** in the page of your repository on GitHub).

reStructuredText in five minutes
--------------------------------

A ``.rst`` file is plain text with a few marks. Indentation matters, and
blocks are separated by blank lines.

.. code-block:: rst

   Title of a chapter
   ==================

   Title of a section
   ------------------

   A paragraph with *italics*, **bold** and ``code``. A link to
   `the Buildroot manual <https://buildroot.org/downloads/manual/manual.html>`_.

   * A bulleted list.
   * Second item.

   #. A numbered list.
   #. Second item.

   .. code-block:: bash

      $ make -j$(nproc)

   .. note::

      A box with a note.

The underline of a title must be at least as long as the title. Use always
the same characters for the same level: ``=`` for chapters, ``-`` for
sections and ``~`` for subsections, as the template does.

Tables are easiest to write as a ``list-table``: each row starts with ``*``
and each cell with ``-``:

.. code-block:: rst

   .. list-table:: Results of the tests.
      :header-rows: 1

      * - Test
        - Result
      * - Boot from microSD
        - Login prompt after 6 s

Adding content to the report
----------------------------

Writing the lab log
~~~~~~~~~~~~~~~~~~~

At the end of every session, add an entry under the title of the lab in
``docs/lablog.rst``, and commit it with your code:

.. code-block:: rst

   2027-03-17
   ~~~~~~~~~~

   :Done: Enabled the I2C character device in linux.fragment.
   :Failed: /dev/i2c-1 did not exist after the boot.
   :Fix: The option was =m; changed it to =y (commit a17c3e0).

Copy the exact error messages: they help you, and the instructors, later.
The chapter *Problems found and solutions* of the report is written from
this log.

Code and console output
~~~~~~~~~~~~~~~~~~~~~~~

Copy console output as text in a ``code-block``: it is easier to read than a
screenshot. To show code of your repository, include the file instead of
copying it, so that the report always shows the current version. The path
is relative to the ``.rst`` file, and ``:lines:`` chooses the lines:

.. code-block:: rst

   .. literalinclude:: ../../src/accel-mpu/accel-mpu.c
      :language: c
      :lines: 40-58
      :caption: Reading the acceleration registers.
      :name: lst-read-accel

Figures and references
~~~~~~~~~~~~~~~~~~~~~~

Put your images in ``docs/figures/own/`` (PNG or JPG for screenshots and
photos, ``.drawio.svg`` for diagrams, see :ref:`sec-drawio-figures`). Give
each figure a label, and refer to it by its number:

.. code-block:: rst

   .. _fig-lab2-boot:

   .. figure:: ../figures/own/lab2-boot.png
      :width: 70%

      System boot on the serial console.

   As :numref:`fig-lab2-boot` shows, the system boots in 6 seconds.

``:numref:`` writes *Figure 3* (or *Table*, *Listing*) and keeps the number
right when you add figures. ``:ref:`` links to a section by its label, and
``:cite:p:`` cites an entry of ``references.bib`` by its key, for example
``:cite:p:`buildroot-manual```.

A new chapter
~~~~~~~~~~~~~

Create the file in ``docs/report/``, for example ``08-appendix-tests.rst``,
starting with a title underlined with ``=``, and add its name (without
``.rst``) to the ``toctree`` of ``docs/index.rst``, in the place where it must
appear.

Before you submit
~~~~~~~~~~~~~~~~~

#. Look for text still to be written: ``grep -rn ":todo:" docs slides``.
#. Set ``show_instructions = False`` in ``docs/project.py``.
#. Build the HTML with no warnings, commit everything and check that
   ``git status`` is clean: if the version of the PDF ends in ``-dirty``, it
   was built with changes that are not in any commit.
#. Tag and push: ``git tag submission`` and ``git push origin submission``.

Adding content to the slides
----------------------------

``slides/index.rst`` is one presentation. Its first title is the title slide;
every title underlined with ``-----`` after it is **a new slide**. Keep about
ten slides for ten minutes, with one idea each.

.. code-block:: rst

   Results
   -------

   .. container:: columns

      .. container:: column

         .. image:: ../docs/figures/own/accel-plot.svg
            :height: 330px

      .. container:: column

         * At rest: Z = 1.00 g ± 0.02 g
         * 100 samples/s with no lost samples

   .. revealjs-notes::

      Say why the Z axis measures 1 g at rest.

- The images are those of the report: the paths start with ``../docs/figures/``.
- ``.. container:: columns`` with two ``.. container:: column`` puts two
  columns side by side.
- The text of ``.. revealjs-notes::`` is not on the slide: it is in the speaker
  view.

To present, open ``slides/_build/revealjs/index.html``: **F** for full screen,
the arrows to move, **S** for the speaker view (notes, next slide and a
timer) and **Esc** for an overview of all the slides. The PDF of the slides is
built by GitHub Actions; if you need one on your PC, add ``?print-pdf`` to the
address in Chrome and print it to PDF.

.. _sec-drawio-figures:

Figures with draw.io
--------------------

.. _fig-drawio-figure:

.. figure:: diagrams/20-drawio-figure.drawio.svg
   :width: 100%
   :alt: A drawio.svg file holds the picture shown by Sphinx and the diagram edited by draw.io

   A ``.drawio.svg`` file is a picture for Sphinx and a diagram for draw.io at
   the same time.

Draw your diagrams with `draw.io <https://www.drawio.com/>`_ and save them as
``.drawio.svg``. As :numref:`fig-drawio-figure` shows, such a file is a normal
SVG picture, so Sphinx shows it in the report and in the slides, and it also
keeps the diagram, so you can open it again in draw.io and change it. All the
diagrams of this documentation are made this way.

1. Install the editor once: in VS Code, the extension
   `Draw.io Integration <https://marketplace.visualstudio.com/items?itemName=hediet.vscode-drawio>`_
   (Extensions → search *draw.io*); or the draw.io desktop application.
2. Create an empty file with the extension ``.drawio.svg`` in
   ``docs/figures/own/``, for example ``docs/figures/own/my-system.drawio.svg``,
   and open it in VS Code: the draw.io editor opens.
3. Draw, save, and use the file with ``.. figure::`` in the report or
   ``.. image::`` in the slides, as any other image.
4. Commit the file. To change the diagram later, open it again in VS Code.

The course diagrams in ``docs/figures/course/`` are draw.io files too. To use
one as the starting point of your own figure, copy it to
``docs/figures/own/`` with the extension ``.drawio.svg``, for example
``cp docs/figures/course/00-overview-host-target.svg docs/figures/own/my-overview.drawio.svg``,
and edit the copy: the VS Code extension only opens files whose name ends in
``.drawio.svg``.

.. _sec-code-doc-checks:

Code documentation and code checks
----------------------------------

.. _fig-code-doc-checks:

.. figure:: diagrams/21-code-doc-checks.drawio.svg
   :width: 100%
   :alt: Doxygen builds the code documentation and cppcheck checks the code, on the PC and in GitHub Actions

   Doxygen turns the comments of ``src/`` into HTML documentation, and cppcheck
   checks the code; both run on your PC and in GitHub Actions.

Your repository also documents and checks the code of ``src/``
(:numref:`fig-code-doc-checks`; how to comment the code is in
:ref:`sec-document-check-code`):

- **Doxygen** runs when you build the HTML of the report. Its settings are in
  the ``Doxyfile`` of the repository, which you do not need to change. The
  documentation is in ``docs/_build/html/code/`` and the index of the report
  links to it; the functions without a comment are listed in
  ``docs/_build/doxygen/warnings.txt``. If Doxygen is not installed, Sphinx
  shows a warning and builds the report without it.
- **cppcheck** is run by hand on the PC, with the command below, and by
  GitHub Actions on every push.

.. code-block:: bash

   $ cppcheck --enable=warning,style,performance,portability --inline-suppr src

**Downloading the results from GitHub.** Open the page of your repository,
then **Actions** and the last run:

- the **Summary** of the run shows the cppcheck findings;
- **Artifacts**, at the bottom of the Summary, has a zip file with the PDFs of
  the report and the slides, the code documentation (``code-doc-<version>.zip``),
  the cppcheck report as text (``cppcheck-<version>.txt``) and as HTML
  (``cppcheck-html-<version>.zip``), and Doxygen's warnings;
- for a tag (``lab0`` … ``lab4``, ``submission``), the same files are in the
  **Release** of the tag.

The findings of cppcheck do not stop the workflow: download the report, fix the
code and push again. To silence a finding that you have checked and is not a
mistake, write ``// cppcheck-suppress <id>`` on the line before it.

References: `Documenting the code (Doxygen manual) <https://www.doxygen.nl/manual/docblocks.html>`_,
`Doxygen special commands <https://www.doxygen.nl/manual/commands.html>`_ and the
`cppcheck manual <https://cppcheck.sourceforge.io/manual.html>`_.
