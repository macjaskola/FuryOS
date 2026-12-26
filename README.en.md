# FuryOS

[Po polsku](README.md) · [Download](https://github.com/macjaskola/FuryOS/releases)

![The FuryOS desktop with the menu open](zrzuty/pulpit.jpg)

FuryOS is an operating system for learning security and for everyday use, built on Debian 13. It runs from a USB stick or a disk, on 64-bit computers from about 2006 on. It speaks Polish and English. The screenshots show the Polish version. To start in English, pick "Start FuryOS in English" in the boot menu.

**This is a test version.** So far it has only run in virtual machines, so try it from a USB stick before you install it.

## Learning security

The menu has 70 pentesting tools sorted by topic. Clicking one opens a terminal with a short description and an example you can insert with the up arrow.

![A terminal with a description and example for Nmap](zrzuty/narzedzie.jpg)

You can practice on the Training Ground, an online shop with security holes left in on purpose. It runs only on your computer, so you're allowed to attack it.

![The Training Ground, OWASP Juice Shop, open in a browser](zrzuty/poligon.jpg)

Metasploit, Burp Suite, ZAP and Ghidra can be added from the menu. They need 15 GB of free space.

Test only your own equipment, the Training Ground, or systems whose owner has given you written permission.

## Everyday use

FuryOS comes with Firefox, LibreOffice, a video player and a software store. The "Install Brave" icon on the desktop downloads that browser straight from its makers.

The menu, taskbar and shortcuts are similar to Windows: Windows + E opens your files, Windows + L locks the screen, and Windows + left or right arrow snaps a window to half of the screen.

## Security

Fury Center shows what protects the computer in one window and lets you change most of it.

![Fury Center with the list of protections](zrzuty/centrum.jpg)

- There's one account with a password and no guest account. Direct root login is locked.
- The installer offers disk encryption (LUKS2) by default.
- The firewall drops incoming connections.
- Once installed on a disk, the system downloads fixes from Debian every day, and from Brave if you have it.
- FuryOS starts with Secure Boot turned on.

## Try it

1. [Download the `.iso` file](https://github.com/macjaskola/FuryOS/releases): `amd64` for a regular PC, `arm64` for a virtual machine on an Apple silicon Mac.
2. Write it to a USB stick of at least 4 GB with balenaEtcher. **This erases everything on the stick.**
3. Start the computer from the stick and set a password.

Nothing is saved when FuryOS runs from a stick, and the computer switches off as soon as you pull the stick out. To keep your files, click "Install on a disk" on the desktop. **"Erase disk" deletes everything on the disk you choose**, so copy your important files first.

You need a 64-bit processor, 1 GB of RAM (2 GB for comfortable browsing) and 12 GB of disk space.

## Build it

You need a Mac with Apple silicon and QEMU (`brew install qemu`).

    ./zbuduj.sh publiczny   # public version for PC and Mac: Firefox and the "Install Brave" icon
    ./zbuduj.sh             # personal version for PC and Mac: Brave built in
    ./zbuduj.sh szybko      # personal version, Mac only, for testing
    ./uruchom.sh            # open the personal version in a window

The public images end up in `wynik/do-pobrania/`, the personal ones in `wynik/`. File names and code comments are in Polish.

## Credits

FuryOS is an independent project. It isn't made or endorsed by Debian, Kali Linux or Brave. Programs come as built by Debian and Brave, and their source code is available from those projects. FuryOS changes settings, menu entries and some Polish translations, and leaves out most documentation and other languages to save space. The optional pentesting tools come from Kali Linux and run in a separate container.

The first sketch of the logo and the dragon wallpaper were made with Canva AI. The logo was then redrawn as a vector.

Made with love and free tokens with Claude Code. 

## Licence

The code in this repository is available under the [GNU GPL 3.0](LICENSE). Programs included in the images keep their own licences.
