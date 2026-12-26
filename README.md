# FuryOS

[Po polsku](CZYTAJ.md)

FuryOS is a Debian 13 system for learning security and for everyday use. It runs on 64-bit computers from about 2006 on. It comes with 70 pentesting tools, each with a short description and a ready example. Metasploit, Burp Suite, ZAP and Ghidra can be added from the menu.

Firefox is the default browser in the public version. An "Install Brave" icon on the desktop downloads Brave straight from its makers.

The system speaks Polish and English. To start it in English, pick "Start FuryOS in English" in the boot menu.

## Try it

There is no image to download yet, so [build one](#build-it) first.

1. Pick the `.iso` file: `amd64` for PCs, `arm64` for a virtual machine on an Apple silicon Mac.
2. Write it to a USB stick of at least 4 GB with balenaEtcher. This erases the stick.
3. Start the computer from the stick and set a password.

Nothing is saved when FuryOS runs from a stick. Pull the stick out and the computer switches off. To keep your files, use "Install on a disk" on the desktop. "Erase disk" in the installer deletes everything on the disk you choose.

So far FuryOS has only been tested in virtual machines.

## Security

- One account with a password, no guest account, direct root login locked
- Full disk encryption (LUKS2) offered by the installer
- Firewall that drops incoming connections
- Daily automatic updates from Debian after installation, and from Brave if you install it
- Works with Secure Boot turned on

Fury Center shows the state of these protections and lets you change most of them. Its main shield is green only when everything on the list works or you've chosen to ignore a warning.

Test only your own equipment, the built-in Training Ground, or systems whose owner has given you written permission.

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
