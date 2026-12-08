#!/usr/bin/env python3
"""Generate the concept diagrams of the course as SVG files.

Usage (from docs/diagrams/):
    python3 make_diagrams.py            # writes *.svg next to this script

Edit a diagram here, regenerate, and commit both the .py and the .svg files.
The build stops if a label does not fit in its box.
"""

import os
import sys

from svgkit import ACCENT, EDGE, INK, MUTED, Diagram, KINDS

OUT = os.path.dirname(os.path.abspath(__file__))
DIAGRAMS = []


def diagram(fn):
    DIAGRAMS.append(fn)
    return fn


def mid(b):
    x, y, w, h = b
    return x + w / 2, y + h / 2


def right(b):
    x, y, w, h = b
    return x + w, y + h / 2


def left(b):
    x, y, w, h = b
    return x, y + h / 2


def top(b):
    x, y, w, h = b
    return x + w / 2, y


def bottom(b):
    x, y, w, h = b
    return x + w / 2, y + h


# --------------------------------------------------------------------------
@diagram
def d00_overview():
    d = Diagram("00-overview-host-target",
                "The PC builds the system; the Raspberry Pi runs it",
                "Three links connect them: the microSD card, the serial cable and the network", 486)
    d.container(24, 70, 236, 374, "Host PC (Ubuntu)", "host")
    d.container(500, 70, 236, 374, "Raspberry Pi 4", "target")
    repo = d.box(40, 108, 204, "Student git repo", ["br2-external/, src/,", "buildroot/ (submodule)"], "git")
    br = d.box(40, 199, 204, "Buildroot (make)", ["builds sdcard.img"], "host")
    term = d.box(40, 289, 204, "Serial terminal", ["PuTTY"], "host")
    code = d.box(40, 379, 204, "VS Code", ["cross-compile and debug"], "host")
    hw = d.box(516, 108, 204, "Raspberry Pi 4 Model B", ["BCM2711, 4 x Cortex-A72"], "hw")
    boot = d.box(516, 199, 204, "Boots from microSD", ["firmware, kernel, rootfs"], "target")
    cons = d.box(516, 289, 204, "Linux console", ["login as root"], "target")
    app = d.box(516, 379, 204, "Your application", ["runs under gdbserver"], "target")
    sd = d.box(296, 199, 168, "microSD card", ["written with dd"], "plain")
    ser = d.box(296, 289, 168, "USB-TTL cable", ["115200 baud"], "plain")
    net = d.box(296, 379, 168, "Ethernet / Wi-Fi", ["ssh, scp, gdbserver"], "plain")
    d.arrow([bottom(repo), top(br)])
    d.arrow([right(br), left(sd)])
    d.arrow([right(sd), left(boot)])
    d.arrow([right(term), left(ser)], both=True)
    d.arrow([right(ser), left(cons)], both=True)
    d.arrow([right(code), left(net)], both=True)
    d.arrow([right(net), left(app)], both=True)
    d.legend(468)
    return d


# --------------------------------------------------------------------------
@diagram
def d01_roadmap():
    d = Diagram("01-lab-roadmap",
                "Each lab adds one layer and ends with a git tag",
                "Labs 0-6 are the core of the course; the last box lists optional extensions", 396)
    labs = [
        ("Lab 0", ["Shell and git", "first commit, push"], "lab0", "git"),
        ("Lab 1", ["Sensor on Raspberry", "Pi OS, in C"], "lab1", "target"),
        ("Lab 2", ["First Buildroot", "image: build, boot"], "lab2", "host"),
        ("Lab 3", ["Make it yours:", "defconfig, Wi-Fi"], "lab3", "host"),
        ("Lab 4", ["Cross-compile and", "debug with VS Code"], "lab4", "host"),
        ("Lab 5", ["Package your app", "inside the image"], "lab5", "host"),
        ("Lab 6", ["Kernel config", "as a fragment"], "lab6", "host"),
        ("Optional", ["modules, overlays,", "NFS root, RPi 5"], None, "plain"),
    ]
    w, gap, x0 = 160, 24, 24
    boxes = []
    for i, (name, lines, tag, kind) in enumerate(labs):
        row, col = divmod(i, 4)
        x = x0 + col * (w + gap)
        y = 72 + row * 124
        body = lines + ([f"tag: {tag}"] if tag else ["no tag"])
        boxes.append(d.box(x, y, w, name, body, kind, dashed=tag is None))
    for i in range(3):
        d.arrow([right(boxes[i]), left(boxes[i + 1])])
        d.arrow([right(boxes[i + 4]), left(boxes[i + 5])], dashed=(i == 2))
    # row change: from Lab 3 down and back to Lab 4
    x3 = boxes[3][0] + w / 2
    x4 = boxes[4][0] + w / 2
    y_mid = 72 + 84 + 20
    d.arrow([(x3, 72 + 84), (x3, y_mid), (x4, y_mid), (x4, 196)])
    # git history line
    y = 352
    d.text(24, 326, "The student repo keeps every step: one commit per change, one tag per lab",
           size=12.5, color=MUTED)
    d.line(40, y, 720, y, color=KINDS["git"][1], width=2)
    xs = [56 + i * 104 for i in range(7)]
    for i, x in enumerate(xs):
        for k in (1, 2):
            if i < 6:
                d.circle(x + k * 35, y, 4, "#FFFFFF", KINDS["git"][1])
        d.circle(x, y, 8, KINDS["git"][0], KINDS["git"][1])
        d.text(x, y + 26, f"lab{i}", size=12, anchor="middle", mono=True, color=KINDS["git"][1], bold=True)
    d.text(720, y - 14, "time", size=11.5, color=MUTED, anchor="end")
    return d


# --------------------------------------------------------------------------
@diagram
def d02_git_basics():
    d = Diagram("02-git-basics",
                "Git saves your work in three steps: add, commit, push",
                "Lab 0: nothing reaches GitHub (and your instructor) until you push", 420)
    w, gap, x0, y0 = 168, 16, 20, 76
    specs = [
        ("Working directory", ["the files you edit", "(nano, VS Code)"], "host"),
        ("Staging area", ["changes chosen for", "the next commit"], "host"),
        ("Local repository", ["commits: snapshots", "with id and message"], "git"),
        ("GitHub", ["your course repo,", "seen by instructors"], "git"),
    ]
    b = [d.box(x0 + i * (w + gap), y0, w, t, l, k) for i, (t, l, k) in enumerate(specs)]
    cmds = ["git add", "git commit", "git push"]
    for i in range(3):
        x1 = b[i][0] + w / 2 + 30
        x2 = b[i + 1][0] + w / 2 - 30
        yb = y0 + b[i][3]
        d.arrow([(x1, yb), (x1, yb + 30), (x2, yb + 30), (x2, yb)])
        d.label((x1 + x2) / 2, yb + 50, cmds[i], mono=True, color=INK, size=12.5, bold=True)
    yb = y0 + b[0][3]
    xs, xe = b[3][0] + w / 2 + 30, b[0][0] + w / 2 - 30
    d.arrow([(xs, yb), (xs, yb + 82), (xe, yb + 82), (xe, yb)], dashed=True)
    d.label((xs + xe) / 2, yb + 102, "git clone (first time) / git pull (later)", mono=True, size=12)
    d.box(20, 284, 720, "Check before every commit", [
        "git status          what has changed?",
        "git diff            which lines changed?",
        "git log --oneline   the history of commits",
        "git tag lab0        mark the end of a lab   (git push --tags)",
    ], "plain", mono=True, align="left")
    return d


# --------------------------------------------------------------------------
@diagram
def d03_i2c_stack():
    d = Diagram("03-i2c-sensor-stack",
                "Your program reaches the sensor through the kernel's I2C drivers",
                "Lab 1: each layer only talks to the one below it", 590)
    d.container(24, 70, 440, 112, "User space", "target")
    d.container(24, 196, 440, 166, "Linux kernel", "target")
    d.container(24, 376, 440, 166, "Hardware", "hw")
    app = d.box(40, 104, 408, "accel-mpu (your C program)",
                ['open("/dev/i2c-1"), ioctl(I2C_SLAVE, 0x68)', "write register, read 6 bytes"],
                "target", mono=True)
    dev = d.box(40, 228, 408, "i2c-dev driver", ["exposes each I2C bus as /dev/i2c-N"], "target")
    drv = d.box(40, 298, 408, "i2c-bcm2835 driver", ["controls the I2C block inside the BCM2711"], "target")
    ctl = d.box(40, 408, 408, "I2C1 controller (BCM2711)", ["SDA = GPIO2 (pin 3), SCL = GPIO3 (pin 5)"], "hw")
    mpu = d.box(40, 478, 408, "MPU accelerometer", ["I2C address 0x68 (0x69 if AD0 is high)"], "hw")
    for a, b in ((app, dev), (dev, drv), (drv, ctl), (ctl, mpu)):
        d.arrow([bottom(a), top(b)], both=True)
    chk = d.box(488, 216, 248, "Check from the shell", ["i2cdetect -y 1", "→ 68 appears"], "plain", mono=True)
    dts = d.box(488, 298, 248, "Turned on in config.txt", ["dtparam=i2c_arm=on"], "plain", mono=True)
    wire = d.box(488, 408, 248, "Wiring", ["VCC to 3.3 V (pin 1)", "GND to pin 6"], "plain")
    d.arrow([left(chk), (448, left(chk)[1])], dashed=True)
    d.arrow([left(dts), (448, left(dts)[1])], dashed=True)
    d.arrow([left(wire), (448, left(wire)[1])], dashed=True)
    d.box(488, 104, 248, "Raspberry Pi OS", ["raspi-config enables both", "I2C settings for you"], "plain")
    d.legend(572)
    return d


# --------------------------------------------------------------------------
@diagram
def d04_pipeline():
    d = Diagram("04-buildroot-pipeline",
                "Buildroot turns a defconfig into a bootable SD card image",
                "Lab 2: one make command runs all eight steps in order", 600)
    stages = [
        ("Configure", "make upm_rpi4_defconfig"),
        ("Toolchain", "GCC 13 + glibc, built once"),
        ("Target packages", "BusyBox, openssh, ... → target/"),
        ("Linux kernel", "Image + device trees (DTB)"),
        ("Raspberry Pi firmware", "start4.elf, config.txt, overlays"),
        ("post-build.sh", "last changes to target/"),
        ("Root filesystem image", "target/ → rootfs.ext4"),
        ("post-image.sh", "genimage → sdcard.img"),
    ]
    sx, sw = 272, 228
    sb = []
    for i, (t, l) in enumerate(stages):
        y = 70 + i * 62
        sb.append(d.box(sx, y, sw, t, [l], "host"))
        d.step(sx - 14, y + 25, i + 1)
        if i:
            d.arrow([bottom(sb[i - 1]), top(sb[i])])
    ins = [
        (0, "upm_rpi4_defconfig", ["your saved choices"], "git", 50),
        (2, "buildroot/ (submodule)", ["pinned to 2025.02.20"], "git", 50),
        (3, "Internet → dl/", ["sources, hash-checked"], "file", 50),
        (5, "br2-external/board/", ["post-build.sh, overlay"], "git", 50),
    ]
    for i, t, l, k, h in ins:
        cy = sb[i][1] + 25
        b = d.box(24, cy - h / 2, 210, t, l, k)
        d.arrow([right(b), (sx - 28, cy)])
    outs = [
        (1, "output/host/", ["cross toolchain + SDK"], "file"),
        (3, "Image, *.dtb", ["in output/images/"], "file"),
        (4, "rpi-firmware/", ["in output/images/"], "file"),
        (6, "rootfs.ext4", ["in output/images/"], "file"),
        (7, "sdcard.img", ["write this to the card"], "file"),
    ]
    for i, t, l, k in outs:
        b = d.box(536, sb[i][1], 200, t, l, k, bold_border=(t == "sdcard.img"))
        d.arrow([right(sb[i]), left(b)])
    d.legend(584)
    return d


# --------------------------------------------------------------------------
@diagram
def d05_output_tree():
    d = Diagram("05-output-folders",
                "Everything Buildroot generates lives in output/",
                "Lab 2: output/ is never committed; the defconfig in git is enough to rebuild it", 540)
    rows = [
        ("output/", "all generated files", None, True),
        ("|-- build/", "one folder per package: its source and build", None, False),
        ("|-- host/", "programs for the PC: cross-compiler, gdb", "host", False),
        ("|   `-- environment-setup", "source it before cross-compiling (Lab 4)", "host", False),
        ("|-- staging/", "headers and libraries to link against", None, False),
        ("|-- target/", "the root filesystem, before it is packed", "target", False),
        ("`-- images/", "what you boot", "file", True),
        ("    |-- Image", "Linux kernel", "file", False),
        ("    |-- bcm2711-rpi-4-b.dtb", "device tree of the RPi 4 board", "file", False),
        ("    |-- rpi-firmware/", "start4.elf, config.txt, cmdline.txt, overlays/", "file", False),
        ("    |-- boot.vfat", "partition 1 (FAT32)", "file", False),
        ("    |-- rootfs.ext4", "partition 2 (ext4)", "file", False),
        ("    `-- sdcard.img", "both partitions: write this to the card", "file", True),
    ]
    y0, rh = 76, 28
    for i, (name, desc, kind, strong) in enumerate(rows):
        y = y0 + i * rh
        if kind:
            fill, stroke, _ = KINDS[kind]
            d.rect(24, y, 712, rh - 4, fill=fill, stroke=fill, rx=4)
            d._use_kind(kind)
        d.text(36, y + 17, name, size=13, mono=True, bold=strong)
        d.text(330, y + 17, desc, size=12.5, color=INK if strong else MUTED, bold=strong and kind == "file")
    d.box(24, y0 + len(rows) * rh + 8, 712, "Something broken?",
          ["make clean deletes output/; make rebuilds everything from your defconfig."], "plain", align="left")
    d.legend(524)
    return d


# --------------------------------------------------------------------------
@diagram
def d06_sdcard():
    d = Diagram("06-sdcard-layout",
                "sdcard.img holds two partitions: boot files and the root filesystem",
                "Lab 2: what is inside, what each side calls it, and how to write it safely", 650)
    d.text(24, 80, "sdcard.img (not to scale)", size=12.5, color=MUTED)
    p1 = d.box(24, 90, 230, "Partition 1: boot", ["FAT32, 32 MB"], "file")
    p2 = d.box(254, 90, 482, "Partition 2: rootfs", ["ext4, 400 MB in this course"], "file")
    c1 = d.box(24, 166, 230, "Read by the firmware", [
        "start4.elf fixup4.dat", "config.txt cmdline.txt", "Image", "bcm2711-rpi-4-b.dtb", "overlays/",
    ], "plain", mono=True, align="left")
    c2 = d.box(270, 166, 466, "Mounted by Linux as /", [
        "/bin /sbin /usr   BusyBox and programs",
        "/etc              configuration, init scripts",
        "/lib              C library, kernel modules",
        "/root             home of root: your tests",
    ], "plain", mono=True, align="left")
    d.arrow([bottom(p1), top(c1)])
    d.arrow([(503, 140), (503, 166)])
    d.box(24, 304, 712, "Same partitions, different names", [
        "                whole card     partition 1     partition 2",
        "On the host PC  /dev/sdX       /dev/sdX1       /dev/sdX2",
        "On the RPi      /dev/mmcblk0   /dev/mmcblk0p1  /dev/mmcblk0p2",
        "cmdline.txt tells the kernel: root=/dev/mmcblk0p2 rootwait",
    ], "plain", mono=True, align="left")
    d.text(24, 440, "Writing the card on the host PC", size=13.5, bold=True)
    s1 = d.box(24, 452, 224, "1. Find the card", ["lsblk", "(size = your card)"], "host", mono=True)
    s2 = d.box(268, 452, 224, "2. Unmount it", ["sudo umount /dev/sdX1", "sudo umount /dev/sdX2"], "host",
               mono=True)
    s3 = d.box(512, 452, 224, "3. Write the image", ["sudo dd if=sdcard.img", "of=/dev/sdX"], "host", mono=True)
    d.arrow([right(s1), left(s2)])
    d.arrow([right(s2), left(s3)])
    d.box(24, 540, 712, "/dev/sda is the PC's own disk",
          ["Writing sdcard.img there erases Ubuntu. On a lab PC it can also be /dev/nvme0n1: check with lsblk."], "warn")
    d.legend(632)
    return d


# --------------------------------------------------------------------------
@diagram
def d07_serial():
    d = Diagram("07-serial-console-wiring",
                "Cross the data lines: adapter TXD goes to the Pi's RXD",
                "Lab 2: three wires give you the Linux console before the network works", 520)
    black, orange, yellow = "#111827", "#E07012", "#C99A00"
    host = d.box(24, 78, 250, "Host PC", ["PuTTY, serial", "/dev/ttyUSB0, 115200"], "host", mono=True)
    d.rect(330, 78, 330, 80, fill=KINDS["hw"][0], stroke=KINDS["hw"][1], rx=8)
    d._use_kind("hw")
    d.text(346, 100, "USB-TTL adapter (3.3 V)", size=13.5, bold=True)
    term = {"GND": 400, "TXD": 500, "RXD": 580}
    cols = {"GND": black, "TXD": orange, "RXD": yellow}
    for name, x in term.items():
        d.text(x, 140, name, size=12, anchor="middle", mono=True, bold=True)
        d.circle(x, 158, 6, cols[name], cols[name])
    d.arrow([right(host), (330, right(host)[1])], both=True)
    d.label(302, right(host)[1] - 8, "USB")
    # header (first ten pins)
    d.rect(316, 248, 420, 104, fill=KINDS["target"][0], stroke=KINDS["target"][1], rx=10, width=1.5)
    d._use_kind("target")
    d.text(328, 342, "Raspberry Pi 4: first 10 pins of the 40-pin header", size=13, bold=True,
           color=KINDS["target"][1])
    pin_x = {2: 360, 4: 420, 6: 480, 8: 540, 10: 600, 1: 360, 3: 420, 5: 480, 7: 540, 9: 600}
    for p, x in pin_x.items():
        y = 274 if p % 2 == 0 else 306
        used = p in (6, 8, 10)
        fill = {6: black, 8: yellow, 10: orange}.get(p, "#FFFFFF")
        d.circle(x, y, 11, fill if used else "#FFFFFF", fill if used else EDGE)
        d.text(x, y + 4, str(p), size=10.5, anchor="middle", bold=True, color="#FFFFFF" if used else INK)
    d.text(640, 278, "even pins", size=11.5, color=MUTED)
    d.text(640, 310, "odd pins", size=11.5, color=MUTED)
    # wires: GND->6, TXD->10, RXD->8 (the crossing is the point)
    for x0, xp, ymid, c in ((400, 480, 196, black), (500, 600, 210, orange), (580, 540, 224, yellow)):
        d.parts.append(f'<path d="M{x0} 164 L{x0} {ymid} L{xp} {ymid} L{xp} 263" fill="none" '
                       f'stroke="{c}" stroke-width="3" stroke-linejoin="round"/>')
    d.box(316, 372, 420, "Pin by pin", [
        "pin 6   GND             ← adapter GND (black)",
        "pin 8   TXD, GPIO14     → adapter RXD (yellow)",
        "pin 10  RXD, GPIO15     ← adapter TXD (orange)",
        "pins 2, 4 are 5 V: never connect the adapter there",
    ], "plain", mono=True, align="left")
    d.box(24, 236, 260, "On the Pi", ["console=ttyAMA0,115200", "(in cmdline.txt)"], "target", mono=True)
    d.box(24, 320, 260, "On the PC, once", ["sudo usermod -aG", "dialout $USER"], "host", mono=True)
    d.text(24, 500, "Wire colours are those of the FTDI TTL-232R-3V3 cable used in the lab.",
           size=11.5, color=MUTED)
    return d


# --------------------------------------------------------------------------
@diagram
def d08_boot():
    d = Diagram("08-rpi4-boot-sequence",
                "The GPU firmware starts first, then hands over to Linux on the ARM cores",
                "Lab 2: what happens between power-on and the login prompt", 670)
    d.container(24, 66, 712, 246, "Closed firmware (VideoCore GPU)", "fw")
    d.container(24, 326, 712, 304, "Open source (ARM Cortex-A72)", "target", label_right=True)
    steps = [
        ("Boot ROM (inside the BCM2711)", "loads the bootloader from SPI EEPROM", "fw", 100),
        ("EEPROM bootloader", "finds the FAT boot partition (p1)", "fw", 166),
        ("start4.elf + fixup4.dat", "GPU firmware: reads config.txt", "fw", 232),
        ("Linux kernel (Image)", "starts drivers, mounts p2 as /", "target", 360),
        ("BusyBox init (/sbin/init)", "follows /etc/inittab", "target", 426),
        ("/etc/init.d/rcS", "runs every S* script in order", "target", 492),
        ("getty on ttyAMA0", "prints the login prompt", "target", 558),
    ]
    bx = []
    for i, (t, l, k, y) in enumerate(steps):
        bx.append(d.box(68, y, 360, t, [l], k))
        d.step(48, y + 25, i + 1, color=KINDS[k][1])
        if i:
            d.arrow([bottom(bx[i - 1]), top(bx[i])])
    d.label(258, 350, "hands over to the ARM cores", anchor="start", color=ACCENT)
    files = [
        (2, "Read from partition 1", ["config.txt", "cmdline.txt", "Image", "bcm2711-rpi-4-b.dtb"], 101),
        (3, "cmdline.txt says", ["root=/dev/mmcblk0p2", "console=ttyAMA0,115200"], 67),
        (5, "Init scripts (examples)", ["S01syslogd  S10mdev", "S40network  S50sshd"], 67),
        (6, "On the serial console", ["Welcome to Buildroot", "buildroot login:"], 67),
    ]
    for i, t, l, h in files:
        cy = bx[i][1] + 25
        y = max(cy - h / 2, 0)
        if i == 2:
            y = 196
        if i == 5:
            y = 474
        if i == 6:
            y = 552
        b = d.box(472, y, 248, t, l, "file", mono=True, align="left")
        d.arrow([(472, cy), (428, cy)], dashed=True)
    d.legend(652)
    return d


# --------------------------------------------------------------------------
@diagram
def d09_config_loop():
    d = Diagram("09-config-git-loop",
                "A menuconfig change only counts once it is saved and committed",
                "Lab 3: repeat these five steps for every change, one change per commit", 632)
    steps = [
        ("make menuconfig", ["change options in the menus"], "host"),
        ("make savedefconfig", ["keep only what you changed"], "host"),
        ("git diff", ["review the changed lines"], "host"),
        ("git commit", ["one change, one commit"], "git"),
        ("make", ["builds the image from output/.config"], "host"),
    ]
    arts = [
        (".config", ["output/.config: every option,", "regenerated, not in git"], "file"),
        ("upm_rpi4_defconfig", ["br2-external/configs/, in git"], "git"),
        ("What git diff shows", ['+BR2_TARGET_GENERIC_HOSTNAME="rpi01"'], "plain"),
        ("History", ["a1b2c3d lab3: set hostname"], "git"),
        ("sdcard.img", ["/etc/upm-build-info names", "the commit it was built from"], "file"),
    ]
    sb = []
    for i, ((t, l, k), (at, al, ak)) in enumerate(zip(steps, arts)):
        y = 76 + i * 76
        b = d.box(68, y, 290, t, l, k, title_mono=True)
        d.step(44, y + 25, i + 1)
        sb.append(b)
        a = d.box(400, y + 25 - (33 + 17 * len(al)) / 2, 336, at, al, ak,
                  mono=(ak == "plain" or at == "History"), title_mono=(at in (".config", "upm_rpi4_defconfig")))
        d.arrow([right(b), left(a)])
        if i:
            d.arrow([bottom(sb[i - 1]), top(b)])
    d.box(24, 462, 712, "Forgot step 2?", [
        "Your change is only in output/.config: git diff shows nothing, the image does not match git,",
        "and the change is lost when output/ is deleted. Run make savedefconfig after every menuconfig.",
    ], "warn", align="left")
    d.box(24, 546, 712, "Same idea for the kernel (Lab 6)", [
        "make linux-menuconfig  →  make linux-diff-config  →  copy the options to linux.fragment",
        "linux.fragment is written by hand: no make target generates it",
    ], "plain", mono=True, align="left")
    return d


# --------------------------------------------------------------------------
@diagram
def d10_network():
    d = Diagram("10-network-bring-up",
                "At boot, S40network brings up every interface in /etc/network/interfaces",
                "Lab 3: Ethernet only needs DHCP; Wi-Fi first needs firmware and wpa_supplicant", 692)
    s40 = d.box(230, 72, 300, "/etc/init.d/S40network", ["runs: ifup -a"], "target", title_mono=True)
    itf = d.box(230, 152, 300, "/etc/network/interfaces", ["from the rootfs overlay, in git"], "git",
                title_mono=True)
    d.arrow([bottom(s40), top(itf)])
    eth = d.box(40, 248, 300, "auto eth0", ["iface eth0 inet dhcp"], "target", mono=True, title_mono=True)
    wl = d.box(420, 248, 316, "auto wlan0", ["iface wlan0 inet dhcp", "pre-up wpa_supplicant ..."], "target",
               mono=True, title_mono=True)
    d.arrow([bottom(itf), (380, 222), (190, 222), top(eth)])
    d.arrow([bottom(itf), (380, 222), (578, 222), top(wl)])
    fw = d.box(420, 346, 316, "brcmfmac driver + firmware", ["package brcmfmac-sdio-firmware-rpi"], "target")
    wpa = d.box(420, 428, 316, "wpa_supplicant", ["joins the network listed in", "/etc/wpa_supplicant.conf"],
                "target")
    d.arrow([bottom(wl), top(fw)])
    d.arrow([bottom(fw), top(wpa)])
    ip = d.box(40, 520, 340, "udhcpc gets an IP address", ["check: ip addr, ping <PC address>"],
               "target")
    d.arrow([bottom(eth), (190, 520)])
    d.arrow([bottom(wpa), (578, 545), (380, 545)])
    d.box(24, 596, 712, "Wi-Fi password",
          ["wpa_supplicant.conf holds it: the file is in .gitignore, never commit it."], "warn", align="left")
    d.legend(674)
    return d


# --------------------------------------------------------------------------
@diagram
def d11_cross():
    d = Diagram("11-cross-development",
                "Build on the PC, run and debug on the Raspberry Pi",
                "Lab 4: VS Code tasks drive each arrow; the binary is for ARM64, not for the PC", 572)
    d.container(24, 66, 400, 402, "Host PC (Ubuntu)", "host")
    d.container(456, 66, 280, 402, "Raspberry Pi 4", "target")
    code = d.box(52, 104, 300, "VS Code", ["tasks.json: Build, Deploy", "launch.json: Debug"], "host")
    cc = d.box(52, 200, 300, "Cross compiler", ["source host/environment-setup", "make → ARM64 binary"], "host")
    binf = d.box(52, 296, 300, "accel-mpu", ["ELF for AArch64"], "file")
    gdb = d.box(52, 380, 300, "Host debugger", ["aarch64-linux-gdb"], "host")
    rf = d.box(472, 296, 248, "/root/accel-mpu", ["copied by scp"], "file", title_mono=True)
    gs = d.box(472, 380, 248, "gdbserver :2345", ["runs the program, waits"], "target", title_mono=True)
    d.arrow([bottom(code), top(cc)])
    d.label(210, 189, "Build", anchor="start")
    d.arrow([bottom(cc), top(binf)])
    d.arrow([right(binf), left(rf)])
    d.label(412, 312, "scp (Deploy)")
    d.arrow([bottom(rf), top(gs)])
    d.label(604, 370, "starts", anchor="start")
    d.arrow([right(gdb), left(gs)], both=True)
    d.label(412, 396, "TCP 2345")
    d.arrow([(52, 137), (36, 137), (36, 413), (52, 413)])
    d.label(46, 368, "Debug", anchor="start", size=11.5)
    d.box(472, 104, 248, "Your Buildroot image", ["with openssh and gdbserver"], "target")
    d.box(24, 484, 712, "Native alternative (Lab 1)",
          ["On Raspberry Pi OS, VS Code Remote-SSH compiles on the Pi itself: no cross compiler."],
          "plain", align="left")
    return d


# --------------------------------------------------------------------------
@diagram
def d12_package():
    d = Diagram("12-package-your-app",
                "A package recipe puts your program inside the image",
                "Lab 5: a recipe in br2-external turns src/accel-mpu into /usr/bin/accel-mpu", 616)
    src = d.box(24, 72, 236, "src/accel-mpu/", ["main.c, Makefile (Lab 1)"], "git", title_mono=True)
    cfg = d.box(24, 136, 236, "package/.../Config.in", ["adds the menu entry"], "git", title_mono=True)
    mk = d.box(24, 200, 236, "package/.../accel-mpu.mk", ["how to build, install"], "git",
               title_mono=True)
    dfc = d.box(24, 264, 236, "upm_rpi4_defconfig", ["BR2_PACKAGE_ACCEL_MPU=y"], "git", title_mono=True)
    bus = 280
    for b in (src, cfg, mk, dfc):
        d.line(260, left(b)[1], bus, left(b)[1], color=EDGE, width=1.5)
    d.line(bus, left(src)[1], bus, left(dfc)[1], color=EDGE, width=1.5)
    d.container(306, 72, 236, 242, "make", "host")
    m1 = d.box(318, 104, 212, "1. extract", ["copies src/ to build/"], "host")
    m2 = d.box(318, 174, 212, "2. build", ["your Makefile, with $CC"], "host")
    m3 = d.box(318, 244, 212, "3. install", ["into output/target/"], "host")
    d.arrow([(bus, 193), (306, 193)])
    d.arrow([bottom(m1), top(m2)])
    d.arrow([bottom(m2), top(m3)])
    tgt = d.box(566, 236, 170, "output/target/", ["/usr/bin/accel-mpu", "/etc/init.d/S99accel"], "file",
                title_mono=True)
    img = d.box(566, 104, 170, "sdcard.img", ["S99accel starts", "it at boot"], "file", bold_border=True)
    d.arrow([right(m3), (566, right(m3)[1])])
    d.arrow([top(tgt), bottom(img)])
    d.box(24, 336, 712, "accel-mpu.mk: the whole recipe", [
        "ACCEL_MPU_VERSION = 1.0",
        "ACCEL_MPU_SITE = $(BR2_EXTERNAL_UPM_RPI_PATH)/../src/accel-mpu",
        "ACCEL_MPU_SITE_METHOD = local",
        "define ACCEL_MPU_BUILD_CMDS",
        "    $(MAKE) $(TARGET_CONFIGURE_OPTS) -C $(@D)",
        "endef",
        "define ACCEL_MPU_INSTALL_TARGET_CMDS",
        "    $(INSTALL) -D -m 0755 $(@D)/accel-mpu $(TARGET_DIR)/usr/bin/accel-mpu",
        "    $(INSTALL) -D -m 0755 $(ACCEL_MPU_PKGDIR)/S99accel $(TARGET_DIR)/etc/init.d/S99accel",
        "endef",
        "$(eval $(generic-package))",
    ], "plain", mono=True, align="left")
    d.legend(598)
    return d


# --------------------------------------------------------------------------
@diagram
def d13_kernel():
    d = Diagram("13-kernel-config-fragment",
                "Kernel changes live in a small fragment, not in a full .config",
                "Lab 6: Buildroot merges your fragment on top of the Raspberry Pi defconfig", 728)
    base = d.box(24, 82, 220, "bcm2711_defconfig", ["in the RPi kernel source"], "file", title_mono=True)
    frag = d.box(24, 162, 220, "linux.fragment", ["only your changes, in git"], "git", title_mono=True)
    merge = d.box(286, 114, 200, "Buildroot merges", ["make linux-reconfigure"], "host")
    kcfg = d.box(528, 82, 208, "kernel .config", ["thousands of options,", "generated, not in git"], "file")
    build = d.box(528, 182, 208, "Kernel build", ["Image, DTBs, modules"], "host")
    img = d.box(528, 264, 208, "sdcard.img", ["make"], "file", bold_border=True)
    d.arrow([right(base), (265, right(base)[1]), (265, 132), (286, 132)])
    d.arrow([right(frag), (265, right(frag)[1]), (265, 150), (286, 150)])
    d.arrow([right(merge), (510, right(merge)[1]), (510, left(kcfg)[1]), left(kcfg)])
    d.arrow([bottom(kcfg), top(build)])
    d.arrow([bottom(build), top(img)])
    d.text(24, 368, "Your workflow", size=13.5, bold=True)
    w, gap = 166, 16
    specs = [
        ("1. Explore", ["make", "linux-menuconfig"]),
        ("2. Write it down", ["make linux-diff-config,", "copy by hand to", "linux.fragment"]),
        ("3. Apply", ["make", "linux-reconfigure"]),
        ("4. Commit", ["git add", "linux.fragment"]),
    ]
    sb = [d.box(24 + i * (w + gap), 380, w, t, l, "git" if i == 3 else "host", mono=(i != 1))
          for i, (t, l) in enumerate(specs)]
    for i in range(3):
        d.arrow([right(sb[i]), left(sb[i + 1])])
    d.box(24, 470, 712, "Changes made only in linux-menuconfig are lost",
          ["They live only in output/, not in git, and are replaced when linux.fragment changes or output/ is deleted."], "warn", align="left")
    d.box(24, 552, 712, "Example: the fragment and the defconfig line that uses it", [
        "# linux.fragment",
        "CONFIG_I2C_CHARDEV=y",
        "# upm_rpi4_defconfig (one line in the real file)",
        "BR2_LINUX_KERNEL_CONFIG_FRAGMENT_FILES=",
        '    "$(BR2_EXTERNAL_UPM_RPI_PATH)/board/upm-rpi4/linux.fragment"',
    ], "plain", mono=True, align="left")
    d.legend(710)
    return d


# --------------------------------------------------------------------------
@diagram
def d14_trace():
    d = Diagram("14-traceability",
                "From any SD card back to the exact commit that built it",
                "Lab 3 onwards: the image names its commit; the commit holds everything needed to rebuild", 600)
    pi = d.box(24, 74, 336, "On the Raspberry Pi",
               ["# cat /etc/upm-build-info", "UPM_BUILD=lab3-2-g1a2b3c4", "BUILDROOT=2025.02.20"], "target",
               mono=True)
    d.box(392, 66, 344, "Reading the version", [
        "lab3      last tag before this build",
        "2         commits made after that tag",
        "g1a2b3c4  the commit id (1a2b3c4)",
        "-dirty    uncommitted changes (not here)",
    ], "plain", mono=True, align="left")
    repo = d.box(24, 214, 336, "In the student repo",
                 ["git checkout 1a2b3c4", "git submodule update"], "git", mono=True)
    d.arrow([bottom(pi), top(repo)])
    d.label(200, 194, "the id tells you which commit", anchor="start")
    d.container(24, 312, 712, 168, "Commit 1a2b3c4 contains", "git")
    parts = [
        ("buildroot/ at 2025.02.20", ["exact Buildroot version"]),
        ("upm_rpi4_defconfig", ["every option you chose"]),
        ("board/: overlay, scripts", ["files added to the image"]),
        ("linux.fragment, src/", ["kernel changes, your code"]),
    ]
    for i, (t, l) in enumerate(parts):
        col, row = i % 2, i // 2
        d.box(40 + col * 348, 346 + row * 64, 332, t, l, "git")
    d.arrow([bottom(repo), (192, 312)])
    reb = d.box(24, 500, 712, "make rebuilds the same system",
                ["same Buildroot, same options, same sources (downloads are checked by hash)"], "host")
    d.arrow([(380, 480), (380, 500)])
    d.legend(582)
    return d


# --------------------------------------------------------------------------
@diagram
def d15_vscode_remote():
    d = Diagram("15-vscode-remote-ssh",
                "VS Code Remote-SSH: the window on the PC, everything else on the Pi",
                "Lab 1 with Raspberry Pi OS: files, compiler and debugger are on the Raspberry Pi", 612)
    d.container(24, 66, 272, 406, "Host PC (Ubuntu)", "host")
    d.container(344, 66, 392, 406, "Raspberry Pi 4", "target")
    code = d.box(40, 104, 232, "VS Code window", ["editor, file explorer,", "terminal and debug views"], "host")
    ext = d.box(40, 206, 232, "Remote - SSH extension", ["opens an SSH connection:", "ssh <user>@<ip>"], "host")
    d.box(40, 306, 232, "Nothing else on the PC", ["no compiler, no SDK:", "only VS Code"], "plain")
    d.box(360, 104, 360, "Raspberry Pi OS (64-bit)", ["SSH enabled, on the same network as the PC"], "target")
    srv = d.box(360, 206, 360, "VS Code Server",
                ["in ~/.vscode-server, installed on the first", "connection; runs the C/C++ extension"], "target")
    files = d.box(360, 306, 176, "Your files", ["~/hello-world/", "main.c, Makefile"], "target")
    tools = d.box(544, 306, 176, "gcc, make, gdb", ["native tools of", "Raspberry Pi OS"], "target")
    binf = d.box(360, 406, 360, "hello", ["ARM64 program: built, run and debugged on the Pi"], "file",
                 title_mono=True)
    d.arrow([bottom(code), top(ext)])
    d.arrow([right(ext), left(srv)], both=True)
    d.label(316, 230, "SSH, TCP 22")
    d.arrow([(448, 273), (448, 306)])
    d.arrow([(632, 273), (632, 306)])
    d.arrow([(448, 373), (448, 406)])
    d.arrow([(632, 373), (632, 406)])
    d.box(24, 488, 712, "Your code is on the Pi, not in your repository", [
        "Before you finish, copy the files to src/accel-mpu/ of your repository on the PC and commit them.",
    ], "warn", align="left")
    d.legend(570)
    return d


# --------------------------------------------------------------------------
@diagram
def d16_vscode_cross():
    d = Diagram("16-vscode-cross-debug",
                "VS Code with Buildroot: build on the PC, debug on the Pi",
                "Lab 4: four files in .vscode/ describe the chain; F5 runs it from build to debug", 600)
    d.text(24, 82, "Project files in .vscode/", size=13.5, bold=True)
    d.box(24, 94, 300, "settings.json", ["buildroot_build_dir: .../output", "target_ip, executable_file"],
          "git", title_mono=True)
    d.box(24, 177, 300, "tasks.json", ["Build, Deploy, Start GDBServer,", "Kill GDBServer on Target"],
          "git", title_mono=True)
    launch = d.box(24, 260, 300, "launch.json", ["Debug on Target: preLaunchTask", "runs steps 1 to 3, then gdb"],
                   "git", title_mono=True)
    d.box(24, 343, 300, "c_cpp_properties.json", ["IntelliSense with the headers", "of the Buildroot sysroot"],
          "git", title_mono=True)
    d.text(376, 82, "What happens when you press F5", size=13.5, bold=True)
    steps = [
        ("1. Build (tasks.json)", ["source output/host/environment-setup", "make → ARM64 binary with -g"], "host"),
        ("2. Deploy (tasks.json)", ["scp <binary> root@<ip>:/root/"], "host"),
        ("3. Start GDBServer (tasks.json)", ["ssh root@<ip>", "gdbserver :2345 /root/<binary>"], "target"),
        ("4. Debug (launch.json)", ["aarch64-linux-gdb connects to <ip>:2345;", "breakpoints and variables in VS Code"],
         "host"),
        ("5. Stop (tasks.json)", ["Kill GDBServer on Target"], "target"),
    ]
    y, prev = 94, None
    for t, l, k in steps:
        b = d.box(376, y, 360, t, l, k, mono=True)
        if prev:
            d.arrow([bottom(prev), top(b)])
        prev, y = b, y + b[3] + 16
    d.arrow([right(launch), (350, right(launch)[1]), (350, 127), (376, 127)])
    d.label(356, 200, "F5", anchor="start", bold=True)
    d.box(24, 480, 348, "Needed in the Buildroot image", [
        "openssh (ssh and scp) and gdbserver",
        "on the Pi; gdb for the host PC",
    ], "plain", align="left")
    d.box(388, 480, 348, "Compared with Remote-SSH", [
        "code, compiler and gdb stay on the PC;",
        "only the binary and gdbserver run on the Pi",
    ], "plain", align="left")
    d.legend(580)
    return d


def main():
    problems = []
    for fn in DIAGRAMS:
        dg = fn()
        path = dg.save(OUT)
        problems += dg.problems
        print("wrote", os.path.relpath(path))
    if problems:
        print("\nLayout problems:", *problems, sep="\n  ")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
